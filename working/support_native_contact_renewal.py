"""Separate candidate: native branch emission with recurrent internal contacts.

Not a replenishment of the preceding inter-context matching prior. Context
ownership remains closed. All contexts obey the same rule, including emitted
children. Endpoint activity budgets, not whole-context clock order, determine
the budget of each emitted child. No old certified file is changed.
"""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, product
from pathlib import Path
import hashlib
import json
import sympy as sp
import support_generative_context_fission as old

cp = old.cp
HERE = Path(__file__).resolve().parent


def canonical(contexts):
    return tuple(sorted(tuple(sorted((n,Q(m)) for n,m in group)) for group in contexts))


def validate(st, contexts, eta):
    assert 0 < eta < 1
    names = [n for g in contexts for n,m in g]
    assert sorted(names) == [n for n,o in st[1]] and len(names) == len(set(names))
    assert all(1 <= len(g) <= 2 and all(m > 0 for n,m in g) for g in contexts)
    assert sum(m for g in contexts for n,m in g) == 1
    for g in contexts:
        if len(g) == 1:
            continue
        ns = tuple(n for n,m in g); a,b = (m for n,m in g)
        ph = old.old.phase(st,ns)
        if ph in ('C','I'):
            assert a == b
        elif ph == 'L':  # first owner is above second
            assert a == eta*b
        else:
            assert b == eta*a


def row(st, contexts, eta=Q(1,2)):
    validate(st,contexts,eta); out = {}
    for g in contexts:
        names = tuple(n for n,m in g); budgets = dict(g); mass = sum(budgets.values())
        for a,p in old.old.component_row(st,names,True).items():
            budgets = dict(g)  # Alternatives must not mutate each other's source.
            kind,inputs,_ = a
            # Logical arm advance is now a physical S, not a hidden T.
            if kind == 'T':
                a = cp.pick(st,'S',inputs); kind = 'S'
            rest = [h for h in contexts if h != g]
            if kind == 'S':
                n = inputs[0]; n0,n1 = 'S0('+n+')','S1('+n+')'
                if len(g) == 1:
                    rest.append(((n0,mass/2),(n1,mass/2)))
                else:
                    b = budgets.pop(n)
                    budgets[n0] = eta*b
                    rest.extend((tuple(budgets.items()),((n1,(1-eta)*b),)))
            elif kind == 'F':
                rest.append((('F('+','.join(inputs)+')',mass),))
            else:
                assert kind == 'Ki'; rest.append(g)
            out[a] = mass*p,canonical(rest)
    return out


def fixture_contexts(st, sizes, eta):
    names = tuple(n for n,o in st[1]); off = 0; groups = []
    for j,size in enumerate(sizes,1):
        ns = names[off:off+size]; off += size
        mass = Q(j,len(sizes)*(len(sizes)+1)//2)
        if size == 1:
            groups.append(((ns[0],mass),)); continue
        ph = old.old.phase(st,ns)
        if ph in ('C','I'):
            aa = bb = mass/2
        elif ph == 'L':
            aa,bb = mass*eta/(1+eta),mass/(1+eta)
        else:
            aa,bb = mass/(1+eta),mass*eta/(1+eta)
        groups.append(tuple(zip(ns,(aa,bb))))
    return canonical(groups)


def audit(st,contexts,eta,counts):
    rr = row(st,contexts,eta)
    assert sum(w for w,nc in rr.values()) == 1
    for a,(w,nc) in rr.items():
        assert w > 0
        validate(cp.step(st,a),nc,eta)
        source = next(g for g in contexts if set(a[1]) <= {n for n,m in g})
        assert len(nc)-len(contexts) == int(a[0] == 'S' and len(source) == 2)
        counts['positive_edges'] += 1
    for g in contexts:
        ns = tuple(n for n,m in g)
        if len(g) == 2 and old.old.phase(st,ns) == 'I':
            ki,f = (cp.pick(st,k,ns) for k in ('Ki','F'))
            for qs in product(range(9),repeat=2):
                assert sum(rr[a][0]*cp.profile(a[0],qs,True) for a in (ki,f)) == sum(m for n,m in g)
                counts['active_effect_columns'] += 1
    for a,b in combinations(cp.menu(st),2):
        if set(a[1]) & set(b[1]):
            continue
        paths = []
        for x,y in ((a,b),(b,a)):
            if x not in rr:
                paths.append((Q(0),None)); continue
            wx,cx = rr[x]
            wy,cy = row(cp.step(st,x),cx,eta).get(y,(Q(0),None))
            paths.append((wx*wy,cy))
        assert paths[0][0] == paths[1][0],(st,contexts,eta,a,b,paths)
        if paths[0][0]:
            assert paths[0][1] == paths[1][1],(a,b,paths)
            counts['positive_squares'] += 1
            if set(a[2]) & set(b[2]):
                counts['positive_shared_owner_squares'] += 1
        else:
            counts['zero_squares'] += 1
        n = len(st[0]); rename = dict(enumerate(range(n+2))); rename[n],rename[n+1] = n+1,n
        assert cp.shape(cp.step(cp.step(st,a),b)) == cp.shape(cp.step(cp.step(st,b),a),rename)
        counts['native_squares'] += 1
    counts['fixtures'] += 1


def evolve(st,contexts,eta,act,vector,tag):
    weight,nc = row(st,contexts,eta)[act]; kind,names,owners = act; result = {}
    for (live0,archive),w in vector.items():
        live = dict(live0); qs = tuple(live[n] for n in names)
        for edges,outputs,v2 in cp.native(kind,qs):
            nn = (tuple('S'+str(i)+'('+names[0]+')' for i in range(2)) if kind == 'S'
                  else ('F('+','.join(names)+')',) if kind == 'F' else names)
            nl = {n:q for n,q in live.items() if n not in names}; nl.update(zip(nn,outputs))
            rec = tuple((tag,o,q) for o,q in zip(dict.fromkeys(owners),edges))
            dest = tuple(sorted(nl.items())),tuple(sorted(archive+rec))
            assert dest not in result
            result[dest] = w*weight*v2*cp.profile(kind,qs,kind in ('Ki','F'))
    return cp.step(st,act),nc,result


def direct_square(st,contexts,eta,actions):
    a,b = (cp.pick(st,k,ns) for k,ns in actions); counts = Counter()
    names = tuple(n for n,o in st[1])
    for qs in product(range(9),repeat=len(names)):
        vec = {(tuple(zip(names,qs)),(('old',-1,0),)):Q(1)}
        sx,cx,vx = evolve(st,contexts,eta,a,vec,'a')
        _,_,ab = evolve(sx,cx,eta,b,vx,'b')
        sx,cx,vx = evolve(st,contexts,eta,b,vec,'b')
        _,_,ba = evolve(sx,cx,eta,a,vx,'a')
        assert ab == ba and all(('old',-1,0) in ar for live,ar in ab)
        counts['columns'] += 1; counts['entries'] += len(ab)
    return dict(counts)


def main():
    checks = {}
    def check(name,value):
        checks[name] = bool(value); assert value,name
    prev = json.loads((HERE/'support_joint_pending_contact.json').read_text())
    check('previous_matching_sources_and_certificate_preserved',prev['all_checks_pass'] and all(
        hashlib.sha256((HERE/f).read_bytes()).hexdigest() == h for f,h in prev['source_sha256'].items()))
    cp.local_audit(); check('native_quantum_columns_charge_and_gauge_rerun',all(cp.checks.values()))
    e,m = sp.symbols('eta m',positive=True)
    check('endpoint_budget_order_independence_symbolic',sp.expand(e*m+2*(1-e)*m/2) == m)
    check('same_context_two_split_weight_symbolic',sp.expand(m/2*(m/2+e*m/2)-(1+e)*m*m/4) == 0)
    check('whole_context_budget_splitting_countercontrol',sp.factor((1-e)*m-e*(1-e)*m) == m*(e-1)**2)
    sizes = ((1,),(2,),(1,1),(1,2),(2,1),(2,2))
    diagrams = {n:list(old.owner_diagrams(n)) for n in range(1,5)}; counts = Counter()
    for eta in (Q(1,2),Q(1,3)):
        for sz in sizes:
            for st in diagrams[sum(sz)]:
                audit(st,fixture_contexts(st,sz,eta),eta,counts)
    check('all_local_owner_budget_fixtures_close',counts['fixtures'] == 814)
    check('native_zero_positive_and_shared_owner_squares',all(counts[k] > 0 for k in
          ('positive_squares','zero_squares','positive_shared_owner_squares')))
    print('Local renewal audit complete:',dict(counts),flush=True)
    seed = ((0,),(('R',0),)); contexts = canonical([(('R',Q(1)),)])
    st = seed; cs = contexts; history = []
    def take(kind,names):
        nonlocal st,cs
        act = cp.pick(st,kind,tuple(sorted(names))); w,nc = row(st,cs)[act]
        st,cs = cp.step(st,act),nc
        history.append({'kind':kind,'inputs':names,'scalar':str(w),'contexts':cs})
    take('S',('R',)); a,b = 'S0(R)','S1(R)'
    take('S',(a,)); take('S',(b,))
    aa,bb = 'S0('+a+')','S0('+b+')'
    check('single_seed_births_two_ordinary_child_contexts',len(cs) == 3)
    missing = cp.pick(st,'Ki',(aa,'S1('+b+')'))
    check('established_context_partner_change_still_legal_zero',missing not in row(st,cs))
    take('Ki',(aa,bb))
    check('parent_contact_is_recreated_on_fresh_native_versions',history[-1]['scalar'] == '1/3')
    child = 'S1('+a+')'
    take('S',(child,)); ca,cb = 'S0('+child+')','S1('+child+')'
    take('S',(ca,)); take('S',(cb,)); take('F',('S0('+ca+')','S0('+cb+')'))
    check('newborn_context_creates_and_executes_its_own_contact',len(cs) == 5 and history[-1]['kind'] == 'F')
    pair = ((0,),(('A',0),('B',0)))
    pair_cs = canonical([(('A',Q(1,2)),('B',Q(1,2)))])
    direct = {'paired_S/S':direct_square(pair,pair_cs,Q(1,2),(('S',('A',)),('S',('B',))))}
    # Test birth against an actually offered event in its newly active child,
    # at a cut after that child has been born (no invalid swap before birth).
    sa = cp.pick(pair,'S',('A',)); _,after_cs = row(pair,pair_cs)[sa]; after_st = cp.step(pair,sa)
    direct['remaining_parent_S/newborn_S'] = direct_square(after_st,after_cs,Q(1,2),
        (('S',('B',)),('S',('S1(A)',))))
    check('direct_new_birth_and_continuation_quantum_columns',sum(v['columns'] for v in direct.values()) == 810)
    ki_min = min(Q(2,3)*cp.profile('Ki',qs,True) for qs in product(range(9),repeat=2))
    f_min = min(Q(1,3)*cp.profile('F',qs,True) for qs in product(range(9),repeat=2))
    check('uniform_conditional_contact_branch_bounds',ki_min == Q(31,48) and f_min == Q(1,6))
    # Parent context charge is allowed to flow into the child. Only total
    # live charge is conserved; zero input can split into x and -x.
    check('emission_does_not_fake_separate_context_charge_conservation',any(
        outs[0] != 0 and cp.add(*outs) == 0 for edges,outs,w in cp.native('S',(0,))))
    out = {'status':'Native contact renewal and unbounded context birth coexist from one seed; inter-context partner exchange remains absent',
           'all_checks_pass':all(checks.values()),'checks':checks,'counts':dict(counts),
           'direct_quantum_columns':direct,'single_seed_witness':history,'missing_legal_cross_contact':missing,
           'parameters':{'eta':'any 0<eta<1; controls 1/2 and 1/3, not fitted',
             'inherited_Ki_F_coefficients':'2/3,1/3','continued_output':'S0; supplied routing convention'},
           'all_length_claims':{'local':'complete quantum rows, budget/state closure and native disjoint swaps',
             'cycle':'from singleton or co-owned pair of mass M, two arm emissions and one contact in at most four own selections',
             'cycle_budget':'retained parent eta*M; two emitted contexts (1-eta)*M/2 each',
             'expected_cycle_event_bound':'4/(eta*M)',
             'renewal':'each born context completes infinitely many contact cycles almost surely; context count diverges',
             'limitation':'no generation/cycle-uniform event-time bound; no continuum limit'},
           'scope':['Separate candidate, not an unchanged extension of the pending-contact mixture or frozen exchange law',
                    'Paired T is replaced by real native S; internal Ki retains the pair; S0 continues and S1 founds a new context',
                    'Endpoint activity budgets and their split fraction are supplied scheduler data, not physical charges',
                    'Every actual binary contact is internal to an inherited context; fresh contacts do not imply fresh partners',
                    'No new physical record, prepared contact list, rematching or activation at a later boundary',
                    'No derived dynamics, all-pair interaction, Bell-causality theorem, geometry or QG'],
           'source_sha256':{f:hashlib.sha256((HERE/f).read_bytes()).hexdigest() for f in
             ('support_native_contact_renewal.py','support_joint_pending_contact.json',
              'support_generative_context_fission.py','support_regenerative_pair_component.py','support_side_rejoin_cp_assembly.py')}}
    (HERE/'support_native_contact_renewal.json').write_text(json.dumps(out,indent=2,default=str)+'\n')
    print(json.dumps(out,indent=2,default=str))


if __name__ == '__main__':
    main()
