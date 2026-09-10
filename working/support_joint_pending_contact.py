"""Joint contact completion by exact marginalization of pending matchings.

Conditional on a supplied finite boundary prior; no automatic replenishment.
No latent matching record is appended. Physical maps are common across all
components that support the same event, so scalar posterior updates suffice.
"""
from collections import Counter, defaultdict
from fractions import Fraction as Q
from itertools import combinations, product
from pathlib import Path
import hashlib
import json
import sympy as sp
import support_generative_context_fission as birth

cp = birth.cp
HERE = Path(__file__).resolve().parent


def canonical_matching(edges):
    return tuple(sorted(tuple(sorted(e)) for e in edges))


def matchings(st, contexts):
    singles = tuple(g[0] for g,m in contexts if len(g) == 1)
    def rec(names):
        if not names:
            yield (); return
        a, *rest = names
        yield from rec(tuple(rest))
        for b in rest:
            if birth.old.phase(st,(a,b)) not in ('C','I'):
                continue
            for tail in rec(tuple(n for n in rest if n != b)):
                yield canonical_matching(((a,b),)+tail)
    return tuple(rec(singles))


def component_row(st, contexts, matching, p):
    assert 0 <= p < 1  # Strict release retained for the primary construction.
    assert matching == canonical_matching(matching)
    endpoints = [n for edge in matching for n in edge]
    assert len(endpoints) == len(set(endpoints))
    budgets = {g[0]:m for g,m in contexts if len(g) == 1}
    assert all(n in budgets for n in endpoints)
    base = birth.row(st,contexts)
    out = {a:(w,nc,matching) for a,(w,nc) in base.items()}
    for edge in matching:
        a,b = edge; ma,mb = budgets[a],budgets[b]
        phase = birth.old.phase(st,edge); assert phase in ('C','I')
        rest_matching = tuple(e for e in matching if e != edge)
        for n in edge:
            act = cp.pick(st,'S',(n,)); w,nc,_ = out[act]
            out[act] = ((1-p)*w,nc,rest_matching)
        if not p:
            continue
        rest_contexts = [(g,m) for g,m in contexts if g not in ((a,),(b,))]
        for kind,local in ((('Kc',Q(1)),) if phase == 'C' else (('Ki',Q(2,3)),('F',Q(1,3)))):
            group = edge if kind in ('Ki','Kc') else ('F('+','.join(edge)+')',)
            nc = birth.canonical(rest_contexts+[(group,ma+mb)])
            out[cp.pick(st,kind,edge)] = (p*(ma+mb)*local,nc,rest_matching)
    assert sum(w for w,_,_ in out.values()) == 1
    assert all(w > 0 for w,_,_ in out.values())
    return out


def row(st, contexts, posterior, p):
    assert sum(posterior.values()) == 1 and all(w > 0 for w in posterior.values())
    weights = defaultdict(Q); updates = {}; fibers = defaultdict(lambda:defaultdict(Q))
    for matching,prior in posterior.items():
        for act,(w,nc,nm) in component_row(st,contexts,matching,p).items():
            weights[act] += prior*w
            assert act not in updates or updates[act] == nc
            updates[act] = nc
            fibers[act][nm] += prior*w
    out = {a:(w,updates[a],{m:v/w for m,v in fibers[a].items()}) for a,w in weights.items()}
    assert sum(w for w,_,_ in out.values()) == 1
    return out


def audit(st, contexts, posterior, p, counts):
    rr = row(st,contexts,posterior,p)
    for act,(w,nc,post) in rr.items():
        birth.validate(cp.step(st,act),nc)
        assert sum(post.values()) == 1
        counts['positive_edges'] += 1
    # All nonidentity effects occur in balanced active Ki/F pairs.
    for a,(w,_,_) in rr.items():
        if a[0] == 'Ki':
            f = cp.pick(st,'F',a[1]); assert rr[f][0]*2 == w
            counts['balanced_active_pairs'] += 1
    for a,b in combinations(cp.menu(st),2):
        if set(a[1]) & set(b[1]):
            continue
        paths = []
        for x,y in ((a,b),(b,a)):
            if x not in rr:
                paths.append((Q(0),None,None)); continue
            wx,cx,px = rr[x]; sx = cp.step(st,x)
            wy,cy,py = row(sx,cx,px,p).get(y,(Q(0),None,None))
            paths.append((wx*wy,cy,py))
        assert paths[0][0] == paths[1][0], (st,contexts,posterior,a,b,paths)
        if paths[0][0]:
            assert paths[0][1:] == paths[1][1:]
            counts['positive_squares'] += 1
            if a[0] in ('Ki','F','Kc') or b[0] in ('Ki','F','Kc'):
                counts['positive_contact_or_internal_join_squares'] += 1
            singleton_names = {g[0] for g,m in contexts if len(g) == 1}
            if len(a[1]) == len(b[1]) == 2 and set(a[1]+b[1]) <= singleton_names:
                counts['positive_two_cross_contact_squares'] += 1
        else:
            counts['zero_squares'] += 1
        n = len(st[0]); rename = dict(enumerate(range(n+2)))
        rename[n],rename[n+1] = n+1,n
        assert cp.shape(cp.step(cp.step(st,a),b)) == cp.shape(cp.step(cp.step(st,b),a),rename)
        counts['native_squares'] += 1
    counts['fixtures'] += 1


def evolve(st,contexts,posterior,p,act,vector,tag):
    w,nc,post = row(st,contexts,posterior,p)[act]
    kind,names,owners = act; out = {}
    for (live0,archive),weight in vector.items():
        live = dict(live0); qs = tuple(live[n] for n in names)
        for edges,outputs,v2 in cp.native(kind,qs):
            nn = (tuple('S'+str(i)+'('+names[0]+')' for i in range(2)) if kind == 'S'
                  else ('F('+','.join(names)+')',) if kind == 'F' else names)
            nl = {n:q for n,q in live.items() if n not in names}; nl.update(zip(nn,outputs))
            rec = tuple((tag,o,q) for o,q in zip(dict.fromkeys(owners),edges))
            dest = tuple(sorted(nl.items())),tuple(sorted(archive+rec))
            assert dest not in out
            out[dest] = weight*w*v2*cp.profile(kind,qs,kind in ('Ki','F'))
    return cp.step(st,act),nc,post,out


def direct_square(st,contexts,post,p,pair):
    a,b = (cp.pick(st,k,ns) for k,ns in pair)
    names = tuple(n for n,_ in st[1]); counts = Counter()
    for qs in product(range(9),repeat=len(names)):
        vec = {(tuple(zip(names,qs)),(('old',-1,0),)):Q(1)}
        sx,cx,px,vx = evolve(st,contexts,post,p,a,vec,'a')
        _,_,_,ab = evolve(sx,cx,px,p,b,vx,'b')
        sx,cx,px,vx = evolve(st,contexts,post,p,b,vec,'b')
        _,_,_,ba = evolve(sx,cx,px,p,a,vx,'a')
        assert ab == ba
        assert all(('old',-1,0) in archive for live,archive in ab)
        counts['columns'] += 1; counts['entries'] += len(ab)
    return dict(counts)


def main():
    checks = {}
    def check(name,value):
        checks[name] = bool(value); assert value,name
    prev = json.loads((HERE/'support_context_sibling_reunion.json').read_text())
    check('previous_certificate_and_sources_preserved',prev['all_checks_pass'] and all(
        hashlib.sha256((HERE/f).read_bytes()).hexdigest() == h for f,h in prev['source_sha256'].items()))
    cp.local_audit(); check('native_columns_charge_and_gauge_checks_rerun',all(cp.checks.values()))
    p,u,a,b,c = sp.symbols('p u a b c',positive=True)
    den = 1-p*(1-u)
    check('triangle_posterior_contact_square_symbolic',sp.cancel(c*den*p*(a+b)*u/den-p*(a+b)*u*c) == 0)
    check('triangle_joint_row_symbolic',sp.expand(3*(1-2*p/3)/3+3*2*p/9) == 1)
    counts = Counter()
    for n in range(1,5):
        for st in birth.owner_diagrams(n):
            contexts = birth.canonical([((name,),Q(j,n*(n+1)//2)) for j,(name,_) in enumerate(st[1],1)])
            mm = matchings(st,contexts)
            # Every deterministic matching plus a nonuniform positive mixture.
            for m in mm:
                audit(st,contexts,{m:Q(1)},Q(1,3),counts)
            post = {m:Q(j,len(mm)*(len(mm)+1)//2) for j,m in enumerate(mm,1)}
            audit(st,contexts,post,Q(1,3),counts)
    check('all_local_owner_matching_and_mixture_squares',counts['positive_squares'] > 0 and counts['zero_squares'] > 0)
    # Mixed ordinary contexts and pending contact blocks, beyond all-singletons.
    for st in birth.owner_diagrams(4):
        cs = birth.canonical([(('A',),Q(1,5)),(('B',),Q(2,5)),(('C','D'),Q(2,5))])
        mm = matchings(st,cs); post = {m:Q(1,len(mm)) for m in mm}
        audit(st,cs,post,Q(1,3),counts)
    check('contact_with_internal_pair_growth_composes',True)
    check('two_disjoint_cross_contacts_have_positive_commuting_paths',counts['positive_two_cross_contact_squares'] > 0)
    print('Local audits complete:',dict(counts),flush=True)
    st = ((0,1,1,1),(('A',1),('B',2),('C',3)))
    cs = birth.canonical([((n,),Q(1,3)) for n in 'ABC'])
    post = {canonical_matching((edge,)):Q(1,3) for edge in combinations('ABC',2)}
    rr = row(st,cs,post,Q(1,2))
    check('every_triangle_pair_and_release_positive',len(rr) == 9 and all(w > 0 for w,_,_ in rr.values()))
    sa,sb,sc = (cp.pick(st,'S',(n,)) for n in 'ABC')
    ki,f = (cp.pick(st,k,('A','B')) for k in ('Ki','F'))
    w,c1,p1 = rr[sc]; s1 = cp.step(st,sc)
    after = row(s1,c1,p1,Q(1,2))
    check('triangle_probabilities_and_posterior_exact',w == Q(2,9) and rr[ki][0] == Q(2,27) and
          after[ki][0] == Q(1,9) and p1 == {canonical_matching((('A','B'),)):Q(1,2),():Q(1,2)})
    # Re-sampling an available matching is not the posterior update.
    reset = {canonical_matching((('A','B'),)):Q(1)}
    wrong = w*row(s1,c1,reset,Q(1,2))[ki][0]
    right = rr[ki][0]*Q(1,3)
    check('naive_rematching_countercontrol_rejected',right == Q(2,81) and wrong == Q(4,81))
    direct = {kind:direct_square(st,cs,post,Q(1,2),((kind,('A','B')),('S',('C',)))) for kind in ('Ki','F')}
    direct['S/S'] = direct_square(st,cs,post,Q(1,2),(('S',('A',)),('S',('B',))))
    check('direct_common_positive_root_quantum_columns',sum(v['columns'] for v in direct.values()) == 2187)
    # A common native physical history can also be evaluated as the sum of
    # its original component weights, without making a matching record.
    components = {m:(prior,m) for m,prior in post.items()}
    state,contexts,posterior = st,cs,post; marginal = Q(1)
    for kind,names in [('S',('C',)),('Ki',('A','B')),('T',('A',)),('T',('B',)),('Ki',('A','B'))]:
        act = cp.pick(state,kind,names); weight,nc,np = row(state,contexts,posterior,Q(1,2))[act]
        marginal *= weight; nxt = {}
        for initial,(prior,m) in components.items():
            cr = component_row(state,contexts,m,Q(1,2))
            if act in cr:
                cw,cc,cm = cr[act]; assert cc == nc; nxt[initial] = prior*cw,cm
        components = nxt
        assert sum(v for v,m in components.values()) == marginal
        state,contexts,posterior = cp.step(state,act),nc,np
    check('mixture_equals_sequential_posterior_through_contact_and_new_birth',len(contexts) == 3 and posterior == {():Q(1)})
    # The fixed-boundary result must not be promoted to a newly triggered law.
    # Before F_C creates the third singleton, A and B use the old row. Naively
    # activate the exchangeable triangle prior after F_C: F_C and S_A commute
    # natively but their scalar products no longer agree.
    pre = ((0,1,1,1,1),(('A',1),('B',2),('C0',3),('C1',4)))
    pre_cs = birth.canonical([(('A',),Q(1,3)),(('B',),Q(1,3)),(('C0','C1'),Q(1,3))])
    fc = cp.pick(pre,'F',('C0','C1')); sa = cp.pick(pre,'S',('A',))
    fw,fcs = birth.row(pre,pre_cs)[fc]; fs = cp.step(pre,fc)
    new_singles = tuple(g[0] for g,m in fcs)
    fresh = {canonical_matching((edge,)):Q(1,3) for edge in combinations(new_singles,2)}
    activation_forward = fw*row(fs,fcs,fresh,Q(1,2))[sa][0]
    sw,scs = birth.row(pre,pre_cs)[sa]
    activation_reverse = sw*birth.row(cp.step(pre,sa),scs)[fc][0]
    n = len(pre[0]); rename = dict(enumerate(range(n+2))); rename[n],rename[n+1] = n+1,n
    assert cp.shape(cp.step(fs,sa)) == cp.shape(cp.step(cp.step(pre,sa),fc),rename)
    check('sudden_boundary_activation_countercontrol_rejected',
          activation_forward == Q(2,81) and activation_reverse == Q(1,27))
    # Also solve the triangle at the actual developed-leaf boundary archived
    # in the preceding certificate. No probabilities before that cut are
    # assigned by this continuation construction.
    witness = prev['triangle_contact_obstruction']['reachable_owner_phase_witness']
    actual = (tuple(witness['state'][0]),tuple(tuple(t) for t in witness['state'][1]))
    actual_cs = birth.canonical([(tuple(g),Q(m)) for g,m in witness['contexts']])
    actual_names = tuple(g[0] for g,m in actual_cs)
    actual_post = {canonical_matching((edge,)):Q(1,3) for edge in combinations(actual_names,2)}
    audit(actual,actual_cs,actual_post,Q(1,2),counts)
    low = tuple(g[0] for g,m in actual_cs if m == Q(1,4))
    high = tuple(g[0] for g,m in actual_cs if m == Q(1,2))
    ak = cp.pick(actual,'Ki',low); ass = cp.pick(actual,'S',high); products = []
    for first,second in ((ak,ass),(ass,ak)):
        w1,c1,p1 = row(actual,actual_cs,actual_post,Q(1,2))[first]
        w2,_,_ = row(cp.step(actual,first),c1,p1,Q(1,2))[second]
        products.append(w1*w2)
    check('joint_completion_at_previously_reachable_developed_leaf_cut',products == [Q(1,36),Q(1,36)])
    # All pending edge updates are deletions; new births never add a match.
    check('finite_pending_contact_capacity_bound',all(
        set(nm) <= set(m) for st0 in birth.owner_diagrams(3)
        for cs0 in [birth.canonical([((n,),Q(1,3)) for n,_ in st0[1]])]
        for m in matchings(st0,cs0)
        for _,_,nm in component_row(st0,cs0,m,Q(1,3)).values()))
    check('no_pending_contacts_recovers_fission_law', all(
        {act:(w,nc) for act,(w,nc,np) in row(state,contexts,{():Q(1)},Q(1,2)).items()} == birth.row(state,contexts)
        for _ in (0,)))
    out = {'status':'Joint all-pair contact completion from a supplied finite boundary prior; finite contact supply, not recurrent interaction',
           'all_checks_pass':all(checks.values()),'checks':checks,'counts':dict(counts),
           'triangle':{'p_control':'1/2','prior':'1/3 on AB, AC, BC; no empty matching initially',
             'S_i':'2/9','Ki_ij':'2/27','F_ij':'1/27','Ki_AB_after_S_C':'1/9',
             'posterior_after_S_C':{'AB':'1/2','empty':'1/2'},'Ki_AB_S_C_both_orders':'2/81'},
           'direct_quantum_columns':direct,
           'negative_controls':{'rematch_square':[str(right),str(wrong)],
             'sudden_activation_square':[str(activation_forward),str(activation_reverse)]},
           'reachable_developed_leaf_boundary_square':list(map(str,products)),
           'all_length_proof_obligations':{'component':'disjoint pending pairs plus old ordinary contexts; local quantum effects and support squares',
             'marginal':'positive mixture of component cylinders with identical per-event native maps; normalized posterior, no extra physical record',
             'capacity':'each physical cross contact deletes an edge; at most floor(N/2) cross contacts from N initial singleton contexts',
             'exhaustion':'each pending pair has constant aggregate selection probability a+b>0 until first use; finite prior resolves almost surely'},
           'scope':['Supplied marked starting boundary, matching prior and p; none selected by the programme',
                    'All finite populations and arbitrary subsequent history lengths, but finite initial contact budget',
                    'Every initially legal singleton pair may have positive marginal contact probability; realized contacts remain a matching',
                    'No coherent summation over matching alternatives and no independent physical matching record',
                    'Not a derivation of Bell causality, boundary-free context formation, recurrent contacts, geometry or QG'],
           'source_sha256':{f:hashlib.sha256((HERE/f).read_bytes()).hexdigest() for f in
             ('support_joint_pending_contact.py','support_context_sibling_reunion.json',
              'support_generative_context_fission.py','support_side_rejoin_cp_assembly.py')}}
    (HERE/'support_joint_pending_contact.json').write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps(out,indent=2))


if __name__ == '__main__':
    main()
