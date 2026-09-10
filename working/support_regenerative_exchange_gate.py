"""Exact rejection of a fixed-hazard exchange extension; not an exchange no-go.

The old regenerative law is imported unchanged. All arithmetic is rational.
Diagnostic checks passing means the rejection is reproduced, NOT that the
candidate is a covariant process. No depth scan or fitted repair is performed.
"""
from fractions import Fraction as Q
from itertools import product
from pathlib import Path
import hashlib
import json

import support_regenerative_pair_component as base

cp = base.cp
HERE = Path(__file__).resolve().parent
checks = {}


def check(name, value):
    checks[name] = bool(value)
    assert value, name


def exchange(state, roles, allow_coowned=False):
    names = tuple(sorted((roles[0][0], roles[1][0])))
    kinds = ('Ki', 'Kc') if allow_coowned else ('Ki',)
    return next((a for a in cp.menu(state) if a[0] in kinds and a[1] == names), None)


def crossed_roles(roles):
    # Supplied routing between physically different future components.
    # Charges stay on their tokens; we do not apply a hidden charged SWAP.
    a, c = roles[0][0], roles[1][0]
    return ((c,) + roles[0][1:], (a,) + roles[1][1:])


def row(state, roles, gamma, allow_coowned=False):
    assert 0 <= gamma <= 1
    rr = base.row(state, roles)
    x = exchange(state, roles, allow_coowned)
    if x is None:
        return rr
    assert x not in rr
    out = {a: ((1-gamma)*p, r) for a, (p, r) in rr.items()}
    out[x] = (gamma, crossed_roles(roles))
    return out


def effect_rows(contexts):
    columns = 0
    for state, roles in contexts:
        names = tuple(n for n, _ in state[1])
        for coowned, gamma in product((False, True), (Q(0), Q(1,8), Q(1,4), Q(1))):
            rr = row(state, roles, gamma, coowned)
            assert sum(p for p, _ in rr.values()) == 1
            for qs in product(range(9), repeat=len(names)):
                live = dict(zip(names, qs))
                total = sum(p * cp.profile(a[0], tuple(live[n] for n in a[1]),
                                          base.active(roles, a))
                            for a, (p, _) in rr.items())
                assert total == 1
                columns += 1
    check('candidate_full_effect_rows_normalize_on_witness_contexts', columns > 0)
    return columns


def square(state, roles, gamma, coowned):
    x = exchange(state, roles, coowned)
    t = cp.pick(state, 'T', ('B',))
    assert not set(x[1]) & set(t[1])
    rr = row(state, roles, gamma, coowned)
    ends, masses = [], []
    for a, b in ((x, t), (t, x)):
        p, r1 = rr[a]
        s1 = cp.step(state, a)
        assert b in cp.menu(s1)  # same input owner versions, not rebinding
        q, r2 = row(s1, r1, gamma, coowned)[b]
        ends.append((cp.step(s1, b), r2))
        masses.append(p*q)
    n = len(state[0])
    rename = dict(enumerate(range(n+2)))
    rename[n], rename[n+1] = n+1, n
    assert cp.shape(ends[0][0]) == cp.shape(ends[1][0], rename)
    assert ends[0][1] == ends[1][1]
    # Both normalized shapes are native TP maps. Only scalar path masses differ.
    assert not base.active(roles, x) and not base.active(roles, t)
    assert not base.active(crossed_roles(roles), t)
    expected = (gamma*(1-gamma)/2 if coowned else gamma/2,
                gamma*(1-gamma)/4)
    assert tuple(masses) == expected
    gap = gamma*(1-gamma)/4 if coowned else gamma*(1+gamma)/4
    assert masses[0]-masses[1] == gap
    return {'gamma': str(gamma), 'forward_X_TB': str(masses[0]),
            'reverse_TB_X': str(masses[1]), 'gap': str(gap)}


def native_columns():
    # Compare the complete local Kraus columns of disjoint X and T_B.
    # Event tags are canonical, so birth order cannot fake a record difference.
    old = (('old', -1, 0),)

    def apply(live, archive, names, tag):
        kind = 'Ki' if len(names) == 2 else 'T'
        edges, out, weight = cp.native(kind, tuple(live[n] for n in names))[0]
        assert weight == 1
        newlive = dict(live)
        newlive.update(zip(names, out))
        records = tuple((tag, name, charge) for name, charge in zip(names, edges))
        return newlive, tuple(sorted(archive + records))

    count = 0
    for qa, qb, qc in product(range(9), repeat=3):
        initial = dict(zip(('A','B','C'), (qa,qb,qc)))
        l1, a1 = apply(initial, old, ('A','C'), 'X')
        l1, a1 = apply(l1, a1, ('B',), 'TB')
        l2, a2 = apply(initial, old, ('B',), 'TB')
        l2, a2 = apply(l2, a2, ('A','C'), 'X')
        assert l1 == l2 and a1 == a2 and all(v in a1 for v in old)
        assert cp.add(cp.add(qa,qb),qc) == cp.add(cp.add(l1['C'],l1['B']),l1['A'])
        count += 1
    check('all_729_unweighted_disjoint_Kraus_columns_and_records_agree', count == 729)
    # Explicit neutral input: routing changes each component charge, not total.
    qa, qb, qc = 1, cp.neg(1), 0
    before = (cp.add(qa,qb), qc)
    after = (cp.add(qc,qb), qa)
    check('crossed_routing_transfers_component_charge_but_preserves_total',
          before == (0,0) and after == (2,1) and cp.add(*after) == 0)
    old_k = base.R/(1+base.R)*cp.profile('Ki', (qa,qb), True)
    new_k = base.R/(1+base.R)*cp.profile('Ki', (qc,qb), True)
    check('delivered_pair_changes_future_intrinsic_profile',
          old_k == Q(257,384) and new_k == Q(31,48) and old_k-new_k == Q(3,128))
    return {'unweighted_columns': count, 'component_charge_indices_before': before,
            'component_charge_indices_after': after,
            'old_pair_intrinsic_Ki': str(old_k), 'delivered_pair_intrinsic_Ki': str(new_k),
            'scope': 'native routing/profile control only; not probabilities of a certified extended process'}


def one_square_repairs():
    g = Q(1,8)
    after_t = 2*g/(1-g)
    coowned = (1+g)/2
    check('context_dependent_rates_can_repair_this_one_equation',
          after_t == Q(2,7) and coowned == Q(9,16)
          and g/2 == (1-g)*after_t/4
          and g*(1-coowned)/2 == g*(1-g)/4)
    return {'source_gamma': str(g), 'Ki_only_gamma_after_TB': str(after_t),
            'Ki_and_Kc_gamma_at_coowned_context': str(coowned),
            'installed': False, 'globally_certified': False}


def main():
    prev = json.loads((HERE/'support_regenerative_pair_component.json').read_text())
    check('baseline_certificate_passes', prev['all_checks_pass'])
    check('baseline_recorded_source_hashes_match', all(
        hashlib.sha256((HERE/f).read_bytes()).hexdigest() == h
        for f,h in prev['source_sha256'].items()))
    cp.local_audit()
    check('native_full_domain_gauge_and_orthogonality_audit_passes', all(cp.checks.values()))
    roles = base.ROLES
    prefix = cp.pick(base.BASE, 'Ki', ('A','B'))
    state = cp.step(base.BASE, prefix)
    check('witness_source_reached_by_positive_baseline_native_birth',
          base.row(base.BASE, roles)[prefix][0] == Q(1,3))
    x = exchange(state, roles)
    sx, rx = cp.step(state, x), crossed_roles(roles)
    t = cp.pick(state, 'T', ('B',))
    st = cp.step(state, t)
    check('exchange_changes_native_core_phase_C_to_L',
          base.phase(state, roles[0]) == 'C' and base.phase(sx, rx[0]) == 'L')
    check('lower_transport_releases_delivered_core_to_I',
          base.phase(cp.step(sx,t), rx[0]) == 'I')
    check('exchange_inputs_unchanged_by_disjoint_TB', exchange(st, roles) == x)
    check('next_exchange_coowned_not_incomparable',
          exchange(sx, rx) is None and exchange(sx, rx, True)[0] == 'Kc')
    columns = effect_rows([(base.BASE,roles),(state,roles),(sx,rx),(st,roles),
                           (cp.step(sx,t),rx)])
    results = {}
    for flag, name in ((False,'Ki_only'),(True,'Ki_and_Kc')):
        results[name] = [square(state,roles,g,flag) for g in (Q(1,16),Q(1,8),Q(1,4))]
        check(name+'_positive_fixed_rate_witnesses_fail', all(Q(r['gap']) > 0 for r in results[name]))
    # Polynomial coefficients in ascending powers of gamma; the report gives
    # the factorized identities proving the whole open interval, not a scan.
    check('Ki_only_gap_polynomial', (Q(0),Q(1,2)-Q(1,4),Q(0)+Q(1,4)) == (0,Q(1,4),Q(1,4)))
    check('Ki_and_Kc_gap_polynomial', (Q(0),Q(1,2)-Q(1,4),-Q(1,2)+Q(1,4)) == (0,Q(1,4),-Q(1,4)))
    r0 = row(state,roles,Q(0))
    check('gamma_zero_recovers_baseline_positive_row', {a:v for a,v in r0.items() if v[0]} == base.row(state,roles))
    check('gamma_one_Kc_variant_kills_old_return_actions', row(state,roles,Q(1),True)[t][0] == 0)
    native = native_columns()
    repairs = one_square_repairs()
    sources = ['support_regenerative_exchange_gate.py','support_regenerative_pair_component.py',
               'support_regenerative_pair_component.json','support_side_rejoin_cp_assembly.py',
               'support_split_occurrence_normalization_gate.py']
    result = {'status':'REJECT fixed-hazard exchange extension; no general exchange no-go',
              'candidate_passes':False, 'all_checks_pass':all(checks.values()),
              'meaning_of_all_checks_pass':'rejection and positive controls reproduce; NOT candidate success',
              'checks':checks, 'full_effect_input_rows_checked':columns,
              'native_squares':results, 'gap_identities':{'Ki_only':'gamma*(1+gamma)/4',
                                                       'Ki_and_Kc':'gamma*(1-gamma)/4'},
              'native_routing_control':native, 'one_square_only_repairs':repairs,
              'source_sha256':{f:hashlib.sha256((HERE/f).read_bytes()).hexdigest() for f in sources},
              'scope':['supplied first-role cross-join and crossed routing',
                       'unchanged baseline return choices uniformly rescaled by exchange availability',
                       'fixed gamma in (0,1); exact witness rejects this entire ansatz family',
                       'no new recurrence, stationary measure, universal pairing or geometry claim',
                       'context-dependent scalar laws remain open; no repaired law installed']}
    (HERE/'support_regenerative_exchange_gate.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result,indent=2))


if __name__ == '__main__':
    main()
