"""Arbitrary-weight fixed-activity obstruction and exact released-activity patch.

The patch covers one complete source row, every one-event successor row,
and all source native squares. It is not a global law. No fitted weights.
"""
from collections import Counter, defaultdict
from itertools import combinations
from pathlib import Path
import hashlib
import json
import sympy as sp
import support_seed_contact_birth_obstruction as prev

old, gate, cp, Q = prev.old, prev.gate, prev.cp, prev.Q
HERE = Path(__file__).resolve().parent


def aggregate_identity():
    mc,mu,f,x,y,ff,xx,yy,sc = sp.symbols('mc mu f x y ff xx yy sc',positive=True)
    before = f+x+y-mu
    after = ff+xx+yy-mu
    sqx = mc*(x-xx)
    sqy = mc*(y-yy)
    sqf = f*sc-mc*ff
    expression = sqf+mc*(after-before)+sqx+sqy
    assert sp.expand(expression-f*(sc-mc)) == 0
    return {'verified':True,'identity':'fork_square + mc*(row_after-row_before) + square_x + square_y = f*(sc-mc)',
            'conclusion':'All rows/squares zero and f>0 force sc=mc, contradicting the positive-contact star identity',
            'weights_frozen':False}


class ExactAlgebra:
    def __init__(self, system):
        self.p = sp.symbols('p0:'+str(system['m']))
        eqs = [sum(self.p[i] for i in row)-1 for row in system['rows']]
        eqs += [self.p[a]-2*self.p[b] for a,b in system['balances']]
        matrix,rhs = sp.linear_eq_to_matrix(eqs,self.p)
        reduced,pivots = matrix.row_join(rhs).rref()
        assert all(i < len(self.p) for i in pivots)
        self.sub = {self.p[pivot]:reduced[row,-1]-sum(reduced[row,j]*self.p[j]
                    for j in range(len(self.p)) if j not in pivots)
                    for row,pivot in enumerate(pivots)}
        self.parent = {}
        for a,b,c,d in system['squares']:
            u,v = self.root(tuple(sorted((a,b)))),self.root(tuple(sorted((c,d))))
            self.parent[u] = v

    def root(self,term):
        if term not in self.parent:
            self.parent[term] = term
        if self.parent[term] != term:
            self.parent[term] = self.root(self.parent[term])
        return self.parent[term]

    def row_zero(self,expr):
        return sp.expand(expr.xreplace(self.sub)) == 0

    def square_zero(self,expr):
        groups = defaultdict(lambda:sp.Integer(0))
        for powers,coeff in sp.Poly(sp.expand(expr),self.p).terms():
            monomial = tuple(i for i,k in enumerate(powers) for _ in range(k))
            groups[self.root(monomial)] += coeff
        return all(v == 0 for v in groups.values())


def main():
    checks = {}
    def check(k,v):
        checks[k] = bool(v); assert v,k
    prior = json.loads((HERE/'support_seed_contact_birth_obstruction.json').read_text())
    check('prior_exact_obstruction_and_sources_preserved',prior['all_diagnostic_checks_pass'] and all(
          hashlib.sha256((HERE/f).read_bytes()).hexdigest() == h for f,h in prior['source_sha256'].items()))
    system = old.law.system(); lift = old.Lift(system); alg = ExactAlgebra(system)
    candidate = gate.Candidate(lift,'seed_only')
    hist = [(k,tuple(ns)) for k,ns in prior['witness']['baseline_history_before_fork']]
    s,us = gate.replay(lift,hist); c = prior['witness']['remote_seed']
    a = cp.pick(s,'Ki',tuple(prior['witness']['fork'][1]))
    # Charge-profile cancellation must not be a vacuous test on unfiltered rows.
    spectator = next(u for u in us if u[0] == 'exchange' and not set(a[1]) <= set(old.names(u)))
    word = old.find_word(old.project(s,old.names(spectator)),spectator[1],
                         lambda st,r,e:e[0] == 'Ki' and old.model.base.active(r,e))
    for kind,inputs in word[:-1]:
        e = cp.pick(s,kind,inputs)
        us = lift.row(s,us)[e][2]; s = cp.step(s,e); hist.append((kind,inputs))
    check('charged_spectator_history_replays_from_one_seed',gate.replay(lift,hist) == (s,us))
    a = cp.pick(s,'Ki',tuple(prior['witness']['fork'][1])); b = cp.pick(s,'S',(c,))
    rr = lift.row(s,us); target = next(u for u in us if set(a[1]) <= set(old.names(u)))
    menu_u = [e for e in rr if set(e[1]) <= set(old.names(target))]
    check('whole_fork_unit_has_exactly_three_unfiltered_actions',
          len(menu_u) == 3 and sorted(e[0] for e in menu_u) == ['Ki','S','S']
          and all(not rr[e][3] for e in menu_u))
    check('all_three_actions_disjoint_from_remote_preparation',all(not set(e[1]) & set(b[1]) for e in menu_u))
    for e in menu_u:
        ns,nu = cp.step(s,e),rr[e][2]
        check('nonfork_keeps_single_seed_'+str(menu_u.index(e)),
              e == a or (len(prev.seeds(nu)) == 1 and not candidate.cross(ns,nu)))
    ident = aggregate_identity(); check('arbitrary_weight_activity_certificate',ident['verified'])
    sf,uf = cp.step(s,a),rr[a][2]
    cohort,cohort_row = prev.cohort_control(lift,sf,uf,candidate)
    mc = Q(prior['witness']['seed_budgets'][c]); ratio = cohort_row(sf,uf)[b][0]/mc
    check('positive_cohort_ratio_strictly_between_zero_and_one',0 < ratio < 1)
    p = alg.p; f = sp.Rational(rr[a][0])*p[rr[a][1]]
    delta = (1-sp.Rational(ratio))*f
    sb,ub = cp.step(s,b),rr[b][2]
    newborn = next(u for u in ub if 'S0('+c+')' in old.names(u))

    def base_row(st,units):
        return {e:(sp.Rational(m)*(1 if w is None else p[w]),nu,active)
                for e,(m,w,nu,active,mode) in lift.row(st,units).items()}

    def patch_row(st,units):
        out = base_row(st,units)
        if (st,units) == (sb,ub):
            w,nu,active = out[a]
            out[a] = sp.Rational(ratio)*w,nu,active
            for e,(w,nu,active) in list(out.items()):
                if set(e[1]) <= set(old.names(newborn)):
                    out[e] = (1+delta/sp.Rational(mc))*w,nu,active
        elif (st,units) == (sf,uf):
            for e,(w,nu) in cohort_row(st,units).items():
                out[e] = sp.Rational(w),nu,False
        return out

    fixtures = [(s,us)]+[(cp.step(s,e),v[2]) for e,v in rr.items()]
    counts = Counter()
    for st,units in fixtures:
        row = patch_row(st,units)
        check('normalized_complete_row_'+str(counts['rows']),alg.row_zero(sum(v[0] for v in row.values())-1))
        # Independent charge-profile functions of distinct core pairs must cancel.
        for u in units:
            if u[0] != 'exchange':
                continue
            active = {e[0]:w for e,(w,nu,act) in row.items() if act and set(e[1]) <= set(old.names(u))}
            if active:
                assert set(active) == {'Ki','F'}
                assert alg.row_zero(active['Ki']-2*active['F'])
                counts['active_profile_pairs'] += 1
        assert set(row) == set(candidate.row(st,units))
        for e,(w,nu,active) in row.items():
            lift.validate(cp.step(st,e),nu)
        counts['rows'] += 1; counts['positive_branches'] += len(row)
    # Positivity is analytic: old certified p>0, 0<ratio<1, delta>0.
    check('patch_positivity_preserves_old_positive_factors',sp.expand(delta-(1-sp.Rational(ratio))*f) == 0 and ratio < 1)
    source = patch_row(s,us)
    for x,y in combinations(cp.menu(s),2):
        if set(x[1]) & set(y[1]):
            continue
        paths = []
        for first,second in ((x,y),(y,x)):
            if first not in source:
                paths.append((sp.Integer(0),None)); continue
            w,nu,active = source[first]
            after = patch_row(cp.step(s,first),nu)
            if second not in after:
                paths.append((sp.Integer(0),None)); continue
            ww,nnu,aa = after[second]
            assert second in source and source[second][2] == aa
            paths.append((sp.expand(w*ww),nnu))
        assert alg.square_zero(paths[0][0]-paths[1][0]),(x,y,paths)
        if paths[0][0] != 0:
            assert paths[0][1] == paths[1][1]
            counts['positive_source_squares'] += 1
        else:
            counts['zero_source_squares'] += 1
        n = len(s[0]); rename = dict(enumerate(range(n+2)))
        rename[n],rename[n+1] = n+1,n
        assert cp.shape(cp.step(cp.step(s,x),y)) == cp.shape(cp.step(cp.step(s,y),x),rename)
        counts['native_source_squares'] += 1
    check('complete_source_native_squares_pass',counts['positive_source_squares'] > 0 and counts['zero_source_squares'] > 0)
    check('charged_profile_tests_nonvacuous',counts['active_profile_pairs'] > 0)
    check('target_activity_changes_by_minus_delta',alg.row_zero(
          sum(w for e,(w,nu,ac) in patch_row(sb,ub).items() if set(e[1]) <= set(old.names(target)))-sp.Rational(target[2])+delta))
    check('newly_prepared_unit_gains_exactly_delta',alg.row_zero(
          sum(w for e,(w,nu,ac) in patch_row(sb,ub).items() if set(e[1]) <= set(old.names(newborn)))-sp.Rational(mc)-delta))
    check('nominal_unit_labels_not_silently_changed',patch_row(s,us)[b][1] == ub)
    # Deliberately undo the compensating activity increase: normalization detects it.
    broken = sum(v[0] for v in base_row(sb,ub).values())-delta
    check('uncompensated_fork_edit_fails_normalization',alg.row_zero(broken-1+delta) and not alg.row_zero(broken-1))
    # All-state sufficient parametrization: positive endpoint potential h.
    mass,pf,h0,hk,hf,M = sp.symbols('mass pf h0 hk hf M',positive=True)
    combined = mass*pf*(2*hk*(1+M/4)+hf*(1-M/2))/h0
    charged_coefficient = sp.expand(combined).coeff(M)
    check('continuation_profile_balance_identity',sp.simplify(
          charged_coefficient-mass*pf*(hk-hf)/(2*h0)) == 0)
    wa,wb,wc,wd,ha,hb,hab = sp.symbols('wa wb wc wd ha hb hab',positive=True)
    telescoped = (wa*ha/h0)*(wb*hab/ha)-(wc*hb/h0)*(wd*hab/hb)
    check('continuation_square_telescoping_identity',sp.simplify(telescoped-(wa*wb-wc*wd)*hab/h0) == 0)
    out = {'status':'Fixed per-unit activity obstructs even arbitrary developed weights; released-activity birth neighborhood passes',
           'all_diagnostic_checks_pass':all(checks.values()),'checks':checks,'counts':dict(counts),
           'aggregate_certificate':ident,
           'patch':{'source_history':hist,'fork':a,'remote_preparation':b,
                    'fork_ratio':str(ratio),'old_fork_weight':str(f),'activity_transfer':str(delta),
                    'target_activity_after_remote_preparation':str(sp.Rational(target[2])-delta),
                    'newly_prepared_activity':str(sp.Rational(mc)+delta),
                    'nominal_budgets':'Unchanged structural labels; effective row contributions vary',
                    'scope':'One source, all immediate successor complete rows, all native source squares; not a globally assigned law'},
           'cohort_control':cohort,
           'all_state_sufficient_family':{
               'reference':'Old scalar weights plus positive seed-contact coefficients kappa*mi*mj; reference rows are not normalized',
               'new_weights':'W(s,a)*h(s_a)/h(s), with h>0 invariant under native endpoint relabeling',
               'linear_scalar_row':'sum_a W(s,a)*h(s_a) = h(s)',
               'linear_charge_balance':'h(s_Ki)=h(s_F) for every active core Ki/F pair',
               'status':'Sufficient all-state linear formulation; no global positive h constructed and exhaustiveness not claimed'},
           'scope':['No frozen individual-weight assumption in the obstruction',
                    'Fixed per-unit total effects remain an assumption, not physical charge conservation',
                    'The released-activity patch retains native maps, profiles, records, support and unit routing',
                    'No consistency assertion for all squares based at successors or deeper histories',
                    'No global coupled law, first-principles rate selection, Bell-causality, geometry or QG claim'],
           'source_sha256':{name:hashlib.sha256((HERE/name).read_bytes()).hexdigest() for name in
                            ('support_coupled_activity_gate.py','support_seed_contact_birth_obstruction.py',
                             'support_seed_contact_birth_obstruction.json','support_atomic_exchange_branching.py')}}
    (HERE/'support_coupled_activity_gate.json').write_text(json.dumps(out,indent=2,default=str)+'\n')
    print(json.dumps({'status':out['status'],'all_pass':out['all_diagnostic_checks_pass'],
                      'checks':len(checks),'counts':out['counts'],'patch':{k:v for k,v in out['patch'].items()
                       if k not in ('source_history','fork','remote_preparation')}},indent=2))


if __name__ == '__main__':
    main()
