"""Exact no-extension certificate for seed contact with frozen developed-unit weights.

Arbitrary positive scalar seed rates are allowed. No contact-pool ansatz or
numerical optimizer. The positive cohort control is not a growing law.
"""
from collections import Counter, deque
from itertools import combinations
from pathlib import Path
import hashlib
import json
import sympy as sp
import support_cross_unit_exchange_gate as gate

old, cp, Q = gate.old, gate.cp, gate.Q
HERE = Path(__file__).resolve().parent


def seeds(units):
    return {old.names(u)[0]:u[2] for u in units if u[0] == 'seed'}


def native_square(st,units,a,b,row):
    rr = row(st,units); nu = rr[a][1]
    ab = row(cp.step(st,a),nu)[b]
    nv = rr[b][1]; ba = row(cp.step(st,b),nv)[a]
    n = len(st[0]); rename = dict(enumerate(range(n+2)))
    rename[n],rename[n+1] = n+1,n
    assert ab[1] == ba[1]
    assert cp.shape(cp.step(cp.step(st,a),b)) == cp.shape(cp.step(cp.step(st,b),a),rename)
    return rr[a][0]*ab[0],rr[b][0]*ba[0]


def symbolic_certificate():
    mc,ma,mb = sp.symbols('mc ma mb',positive=True)
    sc,sa,sb,x,y,u,v,za,zb,qa,qb = sp.symbols('sc sa sb x y u v za zb qa qb',positive=True)
    # qa is contact weight after preparing a; qb after preparing b.
    fork = sc-mc
    pair_a_row = x+y+qa-mc-mb
    pair_a_square = x*mb-y*mc
    pair_b_row = u+v+qb-mc-ma
    pair_b_square = u*ma-v*mc
    da = mc*pair_a_row+pair_a_square
    db = mc*pair_b_row+pair_b_square
    prep_a = sa*x-sc*ma
    prep_b = sb*u-sc*mb
    star_row = sc+sa+sb+za+zb-mc-ma-mb
    positive = za+zb+sa*qa/(mc+mb)+sb*qb/(mc+ma)
    combination = (star_row-prep_a/mc-prep_b/mc + sa*da/(mc*(mc+mb))
                   + sb*db/(mc*(mc+ma))-fork*(1+(ma+mb)/mc))
    assert sp.cancel(combination-positive) == 0
    return {'verified_exact_symbolic_identity':True,
            'forced_zero_positive_sum':str(positive),
            'without_frozen_fork':'sc/mc = 1 - (za + zb + sa*qa/(mc+mb) + sb*qb/(mc+ma))/(mc+ma+mb)',
            'required_fork_ratio':'fork_after_remote_preparation/fork_before_remote_preparation = sc/mc < 1',
            'identity_combination':str(combination),
            'row_and_square_residuals':{k:str(vv) for k,vv in
                [('fork',fork),('pair_a_row',pair_a_row),('pair_a_square',pair_a_square),
                 ('pair_b_row',pair_b_row),('pair_b_square',pair_b_square),
                 ('prep_a',prep_a),('prep_b',prep_b),('star_row',star_row)]},
            'interpretation':'All residuals zero force a sum of nonnegative terms to zero; positive source contact is impossible'}


def cohort_control(lift,st,units,candidate):
    # Exact positive control on this three-seed cohort and its preparation/contact
    # descendants, with no new seed arrivals. The declared kappa is diagnostic.
    kappa = Q(1,8)
    def h(s,us):
        ms = seeds(us)
        return Q(1)+sum((kappa/(ms[a[1][0]]+ms[a[1][1]])
                         for a in candidate.cross(s,us)),Q(0))
    def row(s,us):
        mass = seeds(us); hs = h(s,us); rr = {}
        for a,val in lift.row(s,us).items():
            if a[0] == 'S' and a[1][0] in mass:
                rr[a] = mass[a[1][0]]*h(cp.step(s,a),val[2])/hs,val[2]
        for a,nu in candidate.cross(s,us).items():
            rr[a] = kappa*h(cp.step(s,a),nu)/hs,nu
        # Other units continue to contribute their frozen normalized budgets.
        assert sum(p for p,nu in rr.values())+1-sum(mass.values()) == 1
        return rr
    todo = deque([(st,units)]); counts = Counter()
    while todo:
        s,us = todo.popleft(); rr = row(s,us); counts['history_boundaries'] += 1
        for a,(p,nu) in rr.items():
            assert p > 0
            if a[0] == 'Ki':
                assert not candidate.cross(cp.step(s,a),nu)
            todo.append((cp.step(s,a),nu)); counts['positive_edges'] += 1
        for a,b in combinations(rr,2):
            if set(a[1]) & set(b[1]):
                continue
            lhs,rhs = native_square(s,us,a,b,row)
            assert lhs == rhs
            counts['positive_native_squares'] += 1
    rr = row(st,units)
    return {'counts':dict(counts),'kappa':str(kappa),'initial_h':str(h(st,units)),
            'initial_rates':[{'action':a,'weight':str(p)} for a,(p,nu) in rr.items()],
            'scope':'Exact cohort normalization and preparation/contact squares only; no new seed arrivals or growing-law certificate'}, row


def main():
    checks = {}
    def check(k,v):
        checks[k] = bool(v); assert v,k
    prior = json.loads((HERE/'support_cross_unit_exchange_gate.json').read_text())
    check('previous_sources_unchanged',all(hashlib.sha256((HERE/f).read_bytes()).hexdigest() == h
          for f,h in prior['source_sha256'].items()))
    lift = old.Lift(old.law.system()); candidate = gate.Candidate(lift,'seed_only')
    history = [(k,tuple(ns)) for k,ns in prior['seed_whole_front_control']['single_seed_history']]
    st,units = gate.replay(lift,history)
    c,target = next(iter(candidate.cross(st,units)))[1]
    original_seeds = tuple(seeds(units))
    def take(k,ns):
        nonlocal st,units
        a = cp.pick(st,k,tuple(ns)); units = lift.row(st,units)[a][2]
        st = cp.step(st,a); history.append((k,tuple(ns)))
    for n in original_seeds:
        if n != c:
            take('S',(n,))
    u = next(u for u in units if 'S0('+target+')' in old.names(u))
    word = old.find_word(old.project(st,old.names(u)),u[1],lambda s,r,a:old.is_fork(r,a))
    for k,ns in word[:-1]:
        take(k,ns)
    fork = cp.pick(st,word[-1][0],word[-1][1]); prep = cp.pick(st,'S',(c,))
    before_st,before_units = st,units
    rr = lift.row(st,units); fm,fw,fu,active,mode = rr[fork]
    check('fork_and_single_seed_preparation_are_disjoint',mode == 'fork' and not set(fork[1]) & set(prep[1]))
    check('remote_seed_owner_incomparable_with_both_fork_input_owners',all(
          not old.model.le(st,c,n) and not old.model.le(st,n,c) for n in fork[1]))
    check('only_one_seed_before_fork',tuple(seeds(units)) == (c,) and not candidate.cross(st,units))
    check('fork_is_unfiltered_and_old_weight_is_unchanged_by_remote_preparation',
          not active and lift.row(cp.step(st,prep),rr[prep][2])[fork][:2] == (fm,fw))
    check('full_single_seed_history_replayed',gate.replay(lift,history) == (st,units))
    st,units = cp.step(st,fork),fu
    ms = seeds(units); children = tuple(n for n in ms if n != c); a,b = children
    contacts = candidate.cross(st,units)
    check('birth_creates_exact_three_seed_star',len(ms) == 3 and
          {frozenset(x[1]) for x in contacts} == {frozenset((a,c)),frozenset((b,c))})
    check('all_witness_seed_budgets_positive',all(m > 0 for m in ms.values()))
    sc = cp.pick(st,'S',(c,)); sa = cp.pick(st,'S',(a,)); sb = cp.pick(st,'S',(b,))
    for x in (sc,sa,sb):
        ns = cp.step(st,x); nu = lift.row(st,units)[x][2]
        k = len(candidate.cross(ns,nu))
        check('pair_contact_count_after_'+('c' if x == sc else 'a' if x == sa else 'b'),k == (0 if x == sc else 1))
        ss = tuple(cp.pick(ns,'S',(n,)) for n in seeds(nu))
        for y in ss:
            nnu = lift.row(ns,nu)[y][2]
            check('single_seed_row_after_'+('c' if x == sc else 'a' if x == sa else 'b')+'_'+str(ss.index(y)),
                  len(seeds(nnu)) == 1 and not candidate.cross(cp.step(ns,y),nnu))
        # Compare every required prep square with actual native support/endpoints.
        def shape_row(s,us):
            return {x:(Q(1),v) for x,v in candidate.row(s,us).items()}
        check('native_pair_prep_square_after_'+('c' if x == sc else 'a' if x == sa else 'b'),
              native_square(ns,nu,*ss,shape_row) == (1,1))
    for x in (sa,sb):
        check('native_star_prep_square_'+str((sa,sb).index(x)),native_square(st,units,sc,x,shape_row) == (1,1))
    check('native_fork_preparation_square',native_square(before_st,before_units,fork,prep,shape_row) == (1,1))
    cert = symbolic_certificate(); check('exact_positive_sum_certificate',cert['verified_exact_symbolic_identity'])
    control,row = cohort_control(lift,st,units,candidate)
    check('positive_cohort_control_nonvacuous',control['counts']['positive_native_squares'] > 0)
    s_after = row(st,units)[sc][0]; mc = ms[c]
    expected_ratio = 1/(1+Q(control['kappa'])/(mc+ms[a])+Q(control['kappa'])/(mc+ms[b]))
    check('cohort_control_fails_birth_square_by_exact_factor',s_after/mc == expected_ratio < 1)
    out = {'status':'NO strictly positive scalar seed-contact extension with frozen developed-unit event weights',
           'all_diagnostic_checks_pass':all(checks.values()),'checks':checks,
           'witness':{'baseline_history_before_fork':history,'before_state':before_st,'before_units':before_units,
                      'fork':fork,'remote_seed':c,'children':children,'seed_budgets':{n:str(m) for n,m in ms.items()},
                      'old_fork_budget':str(fm),'old_fork_weight_index':fw,
                      'after_state':st,'after_units':units,'source_contacts':list(contacts)},
           'certificate':cert,'positive_cohort_control':control,
           'control_birth_defect':{'cohort_seed_preparation_after_birth':str(s_after),
                                  'preparation_forced_before_birth':str(mc),'forward_over_reverse':str(expected_ratio)},
           'assumptions':['Same native support, maps, retained records and seed/unit routing as the seed-contact candidate',
                          'Seed preparation and contact coefficients are arbitrary nonnegative scalars on full structural classical histories, not charge-dependent operator filters',
                          'Required preparation paths and seed-contact edges are strictly positive',
                          'Every developed-unit action retains its old budget times certified root coefficient',
                          'Exact normalized rows and the standing disjoint-event CP-map equalities'],
           'scope':['No seed-count or owner-interface ansatz, uniform pool, smooth perturbation or rate fit',
                    'The proof only needs developed-unit total effects mI plus an unchanged spectator-independent fork coefficient; frozen individual weights are sufficient, not necessary',
                    'Does not exclude changed developed-unit weights or more general operator-valued instruments',
                    'The prior branching baseline is preserved; no new global inter-unit law is accepted'],
           'source_sha256':{f:hashlib.sha256((HERE/f).read_bytes()).hexdigest() for f in
                            ('support_seed_contact_birth_obstruction.py','support_cross_unit_exchange_gate.py',
                             'support_cross_unit_exchange_gate.json','support_atomic_exchange_branching.py')}}
    (HERE/'support_seed_contact_birth_obstruction.json').write_text(json.dumps(out,indent=2,default=str)+'\n')
    print(json.dumps({'status':out['status'],'checks':len(checks),'all_pass':out['all_diagnostic_checks_pass'],
                      'cohort_counts':control['counts'],'birth_defect':out['control_birth_defect']},indent=2))


if __name__ == '__main__':
    main()
