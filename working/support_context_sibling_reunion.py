"""Conditional generative-context extension: co-owned singleton Kc reunion.

No chosen physical reunion probability. Symbolic identities cover 0<=p<=1;
finite exact fixtures check the implementation, not an all-depth extrapolation.
Old source/certificates are read only. Run without -O.
"""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, product
from pathlib import Path
import hashlib
import json
import sympy as sp
import support_generative_context_fission as birth

cp = birth.cp
HERE = Path(__file__).resolve().parent


def bundles(st, contexts):
    """Unique co-owned singleton pairs; native owner multiplicity is <=2."""
    owners = dict(st[1])
    assert max(Counter(owners.values()).values()) <= 2
    singles = [(g[0], m) for g, m in contexts if len(g) == 1]
    return [(a, ma, b, mb) for (a, ma), (b, mb) in combinations(singles, 2)
            if owners[a] == owners[b]]


def row(st, contexts, p):
    assert 0 <= p <= 1
    out = birth.row(st, contexts)
    for a, ma, b, mb in bundles(st, contexts):
        for name in (a, b):
            act = cp.pick(st, 'S', (name,))
            w, nxt = out[act]
            if p == 1:
                del out[act]
            else:
                out[act] = ((1-p)*w, nxt)
        if p:
            act = cp.pick(st, 'Kc', tuple(sorted((a, b))))
            rest = [(g, m) for g, m in contexts if g not in ((a,), (b,))]
            out[act] = (p*(ma+mb), birth.canonical(rest+[((a, b), ma+mb)]))
    return out


def audit(st, contexts, p, counts):
    rr = row(st, contexts, p)
    assert sum(w for w, _ in rr.values()) == 1
    assert all(w > 0 for w, _ in rr.values())
    for a, (_, nxt) in rr.items():
        birth.validate(cp.step(st, a), nxt)
        assert len(nxt)-len(contexts) == {'Ki': 1, 'Kc': -1}.get(a[0], 0)
        counts['positive_edges'] += 1
    # Operator identity: only active Ki/F have a nonidentity effect. Their
    # pairwise balance and native column orthogonality certify the full row.
    for g, m in contexts:
        if len(g) == 2 and birth.old.phase(st, g) == 'I':
            ki, f = (cp.pick(st, k, g) for k in ('Ki', 'F'))
            assert rr[ki][0] == 2*rr[f][0]
            for qs in product(range(9), repeat=2):
                assert sum(rr[a][0]*cp.profile(a[0], qs, True) for a in (ki, f)) == m
                counts['filtered_effect_columns'] += 1
    for a, b in combinations(cp.menu(st), 2):
        if set(a[1]) & set(b[1]):
            continue
        paths = []
        for x, y in ((a, b), (b, a)):
            if x not in rr:
                paths.append((Q(0), None))
                continue
            wx, cx = rr[x]
            sx = cp.step(st, x)
            wy, cy = row(sx, cx, p).get(y, (Q(0), None))
            paths.append((wx*wy, cy))
        assert paths[0][0] == paths[1][0], (st, contexts, p, a, b, paths)
        if paths[0][0]:
            assert paths[0][1] == paths[1][1]
            counts['positive_squares'] += 1
            if 'Kc' in (a[0], b[0]):
                counts['positive_reunion_squares'] += 1
            if set(a[2]) & set(b[2]):
                counts['positive_shared_owner_squares'] += 1
        else:
            counts['zero_squares'] += 1
        n = len(st[0]); rename = dict(enumerate(range(n+2)))
        rename[n], rename[n+1] = n+1, n
        assert cp.shape(cp.step(cp.step(st, a), b)) == cp.shape(cp.step(cp.step(st, b), a), rename)
        counts['native_squares'] += 1
    counts['fixtures'] += 1


def evolve(st, contexts, p, act, vector, tag):
    scalar, nxt = row(st, contexts, p)[act]
    kind, names, owners = act
    result = {}
    for (live0, archive), weight in vector.items():
        live = dict(live0); qs = tuple(live[n] for n in names)
        for edges, outputs, v2 in cp.native(kind, qs):
            nn = (tuple('S'+str(i)+'('+names[0]+')' for i in range(2)) if kind == 'S'
                  else ('F('+','.join(names)+')',) if kind == 'F' else names)
            nl = {n: q for n, q in live.items() if n not in names}
            nl.update(zip(nn, outputs))
            rec = tuple((tag, o, q) for o, q in zip(dict.fromkeys(owners), edges))
            dest = tuple(sorted(nl.items())), tuple(sorted(archive+rec))
            assert dest not in result  # Positive-root columns have no path collisions.
            result[dest] = weight*scalar*v2*cp.profile(kind, qs, kind in ('Ki', 'F'))
    return cp.step(st, act), nxt, result


def direct_square(st, contexts, p, actions):
    a, b = (cp.pick(st, k, ns) for k, ns in actions)
    names = tuple(n for n, _ in st[1]); counts = Counter()
    for qs in product(range(9), repeat=len(names)):
        vec = {(tuple(zip(names, qs)), (('old', -1, 0),)): Q(1)}
        sx, cx, vx = evolve(st, contexts, p, a, vec, 'a')
        _, _, ab = evolve(sx, cx, p, b, vx, 'b')
        sx, cx, vx = evolve(st, contexts, p, b, vec, 'b')
        _, _, ba = evolve(sx, cx, p, a, vx, 'a')
        assert ab == ba
        assert all(('old', -1, 0) in ar for _, ar in ab)
        counts['columns'] += 1; counts['entries'] += len(ab)
    return dict(counts)


def pair_contact_row(st, contexts, kappa):
    """Countercontrol ONLY: all incomparable singleton pairs get kappa*a*b.

    Divert half each pair's total coefficient from each endpoint S. Cross Ki
    reunites to a paired context; cross F to a singleton. Both carry summed
    budget, and the old balanced charge instrument is retained. This recipe
    normalizes on the witness but is EXPECTED to fail a disjoint square.
    """
    out = birth.row(st, contexts)
    singles = [(g[0],m) for g,m in contexts if len(g) == 1]
    for (a, ma), (b, mb) in combinations(singles,2):
        if birth.old.phase(st,(a,b)) != 'I':
            continue
        c = kappa*ma*mb
        for name in (a,b):
            act = cp.pick(st,'S',(name,)); w,nxt = out[act]
            out[act] = (w-c/2,nxt)
        rest = [(g,m) for g,m in contexts if g not in ((a,),(b,))]
        ns = tuple(sorted((a,b)))
        for kind, local in (('Ki',Q(2,3)),('F',Q(1,3))):
            group = ns if kind == 'Ki' else ('F('+','.join(ns)+')',)
            out[cp.pick(st,kind,ns)] = (c*local,birth.canonical(rest+[(group,ma+mb)]))
    assert sum(w for w,_ in out.values()) == 1
    assert all(w > 0 for w,_ in out.values())
    return out


def main():
    checks = {}
    def check(name, value):
        checks[name] = bool(value)
        assert value, name
    previous = json.loads((HERE/'support_generative_context_fission.json').read_text())
    check('fission_candidate_certificate_and_sources_preserved', previous['all_checks_pass'] and all(
        hashlib.sha256((HERE/f).read_bytes()).hexdigest() == h for f, h in previous['source_sha256'].items()))
    check('native_columns_charge_and_character_checks_rerun', all(cp.local_audit().values()) and all(cp.checks.values()))
    a, b, p, x, y, z = sp.symbols('a b p x y z', real=True)
    # Classify the local three-outcome scalar menu if, after either S, the
    # other singleton resumes its old budget and remote shares are unchanged.
    sol = sp.solve([x*b-y*a, x+y+z-a-b], [x, y])
    check('three_outcome_menu_classified_with_fixed_restoration',
          sp.simplify(sol[x]-a*(1-z/(a+b))) == 0 and
          sp.simplify(sol[y]-b*(1-z/(a+b))) == 0)
    check('symbolic_row_normalization_for_all_p', sp.expand((1-p)*(a+b)+p*(a+b)) == a+b)
    check('symbolic_two_sided_release_square_for_all_p', sp.expand((1-p)*a*b-(1-p)*b*a) == 0)
    check('asymmetric_release_countercontrol_rejected', Q(1,3)*Q(3,5) != Q(1,5)*Q(2,5))
    # Exact positivity is p in [0,1] for a,b>0; no selected value.
    counts = Counter()
    sizes = ((1,), (2,), (1,1), (1,2), (2,1), (1,1,1), (2,2),
             (1,1,2), (1,2,1), (2,1,1), (1,1,1,1))
    diagrams = {n: list(birth.owner_diagrams(n)) for n in range(1,5)}
    for sz in sizes:
        for st in diagrams[sum(sz)]:
            names = tuple(n for n, _ in st[1]); groups = []; off = 0
            den = sum(range(1,len(sz)+1))
            for j, n in enumerate(sz, 1):
                groups.append((names[off:off+n], Q(j,den))); off += n
            contexts = birth.canonical(groups)
            assert row(st, contexts, Q(0)) == birth.row(st, contexts)
            for prob in (Q(1,3), Q(1)):
                audit(st, contexts, prob, counts)
    check('zero_reunion_recovers_old_row_on_all_fixtures', True)
    check('local_normalization_successors_and_all_native_squares', counts['fixtures'] > 3000)
    check('nonvacuous_reunion_shared_owner_and_zero_squares', all(counts[k] > 0 for k in
          ('positive_reunion_squares','positive_shared_owner_squares','zero_squares')))
    print('Local owner/partition audit complete.', dict(counts), flush=True)
    pair = ((0,), (('A',0), ('B',0)))
    singles = birth.canonical([(('A',),Q(2,5)),(('B',),Q(3,5))])
    direct = {'release_release': direct_square(pair, singles, Q(1,3),
              (('S',('A',)), ('S',('B',)))),
              'reunion_remote_split': direct_square(((0,1),(('A',0),('B',0),('C',1))),
              birth.canonical([(('A',),Q(1,5)),(('B',),Q(2,5)),(('C',),Q(2,5))]),
              Q(1,3), (('Kc',('A','B')), ('S',('C',))))}
    check('positive_root_record_columns_agree_for_new_square_classes', all(v['columns'] for v in direct.values()))
    st = pair; contexts = birth.canonical([(('A','B'),Q(1))]); witness = []
    for k, ns in [('T',('A',)),('T',('B',)),('Ki',('A','B')),('Kc',('A','B'))]:
        act = cp.pick(st,k,ns); w, contexts = row(st,contexts,Q(1,3))[act]
        st = cp.step(st,act); witness.append({'kind':k,'scalar':str(w),'contexts':contexts})
    check('native_fission_then_actual_intercontext_reunion', len(contexts) == 1 and witness[2]['contexts'] ==
          birth.canonical([(('A',),Q(1,2)),(('B',),Q(1,2))]))
    # Replay the alternate branch from the same real fission, then expose
    # a legal excluded inter-clade Ki/F. This is not a full-support result.
    st = pair; contexts = birth.canonical([(('A','B'),Q(1))])
    for k, ns in [('T',('A',)),('T',('B',)),('Ki',('A','B')),('S',('A',)),('S',('B',))]:
        act = cp.pick(st,k,ns); _, contexts = row(st,contexts,Q(1,3))[act]; st = cp.step(st,act)
    missing = [cp.pick(st,k,('S0(A)','S0(B)')) for k in ('Ki','F')]
    check('independently_evolved_branch_reconnection_is_still_legal_zero', all(a not in row(st,contexts,Q(1,3)) for a in missing))
    check('p_one_blocks_both_release_orders_without_one_sided_zero',
          list(row(pair,singles,Q(1)))[0][0] == 'Kc' and len(row(pair,singles,Q(1))) == 1)
    check('uniform_conditional_fission_lower_bound_unchanged', min(Q(2,3)*cp.profile('Ki',q,True)
          for q in product(range(9), repeat=2)) == Q(31,48))
    check('uniform_permanent_split_time_bound_algebra', Q(192,31)+1 == Q(223,31))
    # Stronger target: all three independently developed singleton contexts
    # can contact. Partner-local positive cross Ki plus restoration of the
    # isolated third singleton forces each initial S_i coefficient to m_i.
    u,v,w,cab,cac,cbc = sp.symbols('u v w cab cac cbc', positive=True)
    ra,rb,rc = sp.symbols('ra rb rc', real=True)
    forced = sp.solve([cab*(w-rc),cac*(v-rb),cbc*(u-ra)], [ra,rb,rc])
    residual = sp.expand((ra+rb+rc+cab+cac+cbc-u-v-w).subs(forced))
    check('triangle_partner_local_contact_obstruction_symbolic',
          forced == {ra:u,rb:v,rc:w} and residual == cab+cac+cbc)
    tri = ((0,1,1,1),(('A',1),('B',2),('C',3)))
    tc = birth.canonical([((n,),Q(1,3)) for n in 'ABC'])
    ki = cp.pick(tri,'Ki',('A','B')); sc = cp.pick(tri,'S',('C',))
    products = []
    for first,second in ((ki,sc),(sc,ki)):
        w1,c1 = pair_contact_row(tri,tc,Q(1,2))[first]
        s1 = cp.step(tri,first)
        w2,c2 = pair_contact_row(s1,c1,Q(1,2))[second]
        products.append(w1*w2)
    check('normalized_positive_pair_contact_recipe_fails_native_square', products == [Q(1,81),Q(5,486)])
    # The obstruction's owner phase is reachable, not merely supplied:
    # make three leaf contexts and let each separately complete S/T/T/F.
    rs = pair; cs = birth.canonical([(('A','B'),Q(1))]); word = []
    def take(k, ns):
        nonlocal rs,cs
        act = cp.pick(rs,k,tuple(sorted(ns)))
        weight,cs = row(rs,cs,Q(1,3))[act]
        assert weight > 0
        rs = cp.step(rs,act); word.append((k,ns))
    take('T',('A',)); take('T',('B',)); take('Ki',('A','B'))
    take('S',('A',)); take('T',('S0(A)',)); take('T',('S1(A)',))
    take('Ki',('S0(A)','S1(A)'))
    for name in ('S0(A)','S1(A)','B'):
        take('S',(name,)); children = ('S0('+name+')','S1('+name+')')
        take('T',(children[0],)); take('T',(children[1],)); take('F',children)
    check('three_incomparable_singletons_reachable_from_one_seed',
          len(cs) == 3 and all(len(g) == 1 for g,m in cs) and
          all(birth.old.phase(rs,(g[0],h[0])) == 'I' for (g,m),(h,n) in combinations(cs,2)))
    low = tuple(g[0] for g,m in cs if m == Q(1,4))
    high = tuple(g[0] for g,m in cs if m == Q(1,2))
    ka = cp.pick(rs,'Ki',low); sb = cp.pick(rs,'S',high); reachable_products = []
    for first,second in ((ka,sb),(sb,ka)):
        w1,c1 = pair_contact_row(rs,cs,Q(1,2))[first]
        w2,_ = pair_contact_row(cp.step(rs,first),c1,Q(1,2))[second]
        reachable_products.append(w1*w2)
    check('contact_square_failure_also_at_reachable_dyadic_budgets', reachable_products == [Q(1,96),Q(7,768)])
    out = {'status':'Conditional sibling reunion plus fission passes; developed-clade reconnection still excluded',
           'all_checks_pass':all(checks.values()),'checks':checks,'counts':dict(counts),
           'direct_positive_root_columns':direct,'native_reunion_witness':witness,
           'parameter_classification':{'range':'0 <= p <= 1, supplied and unselected',
             'S_a':'(1-p)*a','S_b':'(1-p)*b','Kc':'p*(a+b)',
             'uniqueness_scope':'only these three outcomes; original singleton weights restored after release; remote shares unchanged'},
           'all_length_results':{'0<p<1':'Reunion and escape positive; context count tends to infinity almost surely from one seed context',
             'p=0':'Original fission candidate', 'p=1':'No permanent split; at most two contexts from one seed context',
             'bound':'E[global events until next permanent split of intact clade of mass M] <= 223/[31*M*(1-p)]',
             'scope':'Analytic retry/locality proof; not a physical-time bound, critical exponent or simulation estimate'},
           'missing_legal_actions':missing,
           'triangle_contact_obstruction':{'hypotheses':[
                'three mutually incomparable singleton contexts, all three pairs positive',
                'cross Ki joins two singletons to one paired context; cross F joins to one singleton',
                'positive cross Ki coefficient is unchanged by the third singleton S',
                'after cross Ki the isolated third singleton resumes its old budget',
                'only singleton S and balanced cross Ki/F, with normalized total budget one'],
             'forced':'S_i = m_i for every i, hence normalization forces sum(pair_contact_coefficients)=0',
             'scope':'No-go for this endpoint-local/restoration ansatz, not reconnection in general',
             'normalized_countercontrol_path_weights':list(map(str,products)),
             'reachable_countercontrol_path_weights':list(map(str,reachable_products)),
             'reachable_owner_phase_witness':{'word':word,'contexts':cs,'state':rs},
             'escape_routes':['joint context-dependent weights beyond partner-local contact',
                              'restricted dynamically consistent contact eligibility',
                              'different post-contact routing or restored budgets/instruments']},
           'source_sha256':{f:hashlib.sha256((HERE/f).read_bytes()).hexdigest() for f in
             ('support_context_sibling_reunion.py','support_generative_context_fission.py',
              'support_generative_context_fission.json','support_side_rejoin_cp_assembly.py')},
           'scope':['Supplied scalar reunion rule; no new native charge map or fitted parameter',
                    'Native factor-disjoint marked-history covariance, not an additional Bell-causality theorem',
                    'Positive-root fixed native maps; no arbitrary phase choices introduced',
                    'Contexts can reunite only before separate development; no interacting clade network or emergent geometry',
                    'All-length and parameter claims rest on analytic proof; finite fixtures are implementation checks']}
    (HERE/'support_context_sibling_reunion.json').write_text(json.dumps(out,indent=2,default=str)+'\n')
    print(json.dumps(out,indent=2,default=str))


if __name__ == '__main__':
    main()
