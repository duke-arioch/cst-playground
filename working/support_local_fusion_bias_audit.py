"""Existing seam correlation: fusion bias, not a pressure-driven split law.

Exact operator identities and retained-state controls. No new dynamics,
measurement intervention, threshold, parameter fit or sampled trajectories.
"""
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from pathlib import Path
import hashlib
import json
import sys

import support_reunion_future_orders as old

HERE = Path(__file__).resolve().parent
base, cp = old.base, old.cp
PAIRS = tuple(product(range(9), repeat=2))


def M(q):
    return cp.g[q[0]]*cp.g[q[1]]


def moment(dist, power=1):
    return sum((p*M(q)**power for q, p in dist.items()), Q(0))


def posterior(dist, kind):
    weights = {q: p*cp.profile(kind, q, True) for q, p in dist.items()}
    z = sum(weights.values(), Q(0))
    return {q: p/z for q, p in weights.items()}


def fused_split(dist):
    conditioned = posterior(dist, 'F')
    out = Counter()
    for q, p in conditioned.items():
        for edges, fused, fw in cp.native('F', q):
            for records, daughters, sw in cp.native('S', fused):
                out[daughters] += p*fw*sw
    assert sum(out.values()) == 1
    return dict(out)


def live_pair_diagonal(u):
    names = u.units[0][1][0]
    assert len(names) == 2
    out = Counter()
    # Only diagonal observables are computed, without asserting absence of
    # off-diagonal terms in the reduced state or deleting global coherence.
    for (live, archive), component in u.vector.items():
        qs = dict(live)
        out[tuple(qs[n] for n in names)] += component.weight
    assert sum(out.values()) == 1
    return dict(out)


def main():
    checks = {}
    def check(name, value):
        checks[name] = bool(value)
        assert value, name
    previous = json.loads((HERE/'support_mediated_contact_opportunity.json').read_text())
    check('prior_contact_result_and_dependency_hashes_current', previous['all_checks_pass'] and all(
        hashlib.sha256((HERE.parent/p).read_bytes()).hexdigest() == h
        for p, h in previous['source_sha256'].items()))
    lift, center, radius = old.runtime.context()
    cp.local_audit()
    check('native_charge_record_and_column_audits_pass', all(cp.checks.values()))
    spectrum = Counter(M(q) for q in PAIRS)
    check('seam_observable_spectrum', spectrum == {Q(1): 1, Q(-1, 8): 16, Q(1, 64): 64})
    check('active_effects_and_constant_combined_sector', all(
        cp.profile('Ki', q, True) == 1+M(q)/4 and
        cp.profile('F', q, True) == 1-M(q)/2 and
        2*cp.profile('Ki', q, True)+cp.profile('F', q, True) == 3 for q in PAIRS))
    inventory = Counter()
    active_sources = set()
    for i, (st, roles, prefix) in enumerate(lift.system['reps']):
        units = base.canonical([('exchange', roles, Q(1))])
        row = lift.row(st, units)
        actives = []
        for a, (mass, wid, nxt, active, mode) in row.items():
            inventory[a[0]] += 1
            inventory['active' if active else 'unfiltered'] += 1
            if active:
                assert a[0] in ('Ki', 'F') and set(a[1]) == set(roles[0])
                actives.append((a, wid))
                active_sources.add(i)
            else:
                assert all(cp.profile(a[0], q, False) == 1
                           for q in product(range(9), repeat=len(a[1])))
            if a[0] == 'S' or mode == 'fork':
                assert not active
                inventory['state_blind_S_or_fork'] += 1
            ns = cp.step(st, a)
            delta_live = len(ns[1])-len(st[1])
            assert delta_live == (1 if a[0] == 'S' else -1 if a[0] == 'F' else 0)
            delta_units = len(nxt)-1
            assert delta_units == int(mode == 'fork')
            if active:
                assert (delta_live, delta_units) == ((-1, 0) if a[0] == 'F' else (0, 0))
        if actives:
            ids = {a[0]: wid for a, wid in actives}
            assert set(ids) == {'Ki', 'F'}
            assert (ids['Ki'], ids['F']) in lift.system['balances']
    check('all_205_effects_classified_only_core_Ki_F_state_sensitive',
          inventory['active']+inventory['unfiltered'] == 205)
    check('every_split_and_whole_unit_fork_has_identity_profile', inventory['state_blind_S_or_fork'] > 1)
    check('state_sensitive_live_count_drift_is_fusion_suppression_not_extra_splitting',
          inventory['active'] == 2*len(active_sources))
    check('conditional_fusion_range_has_no_threshold',
          min(cp.profile('F', q, True)/3 for q in PAIRS) == Q(1, 6) and
          max(cp.profile('F', q, True)/3 for q in PAIRS) == Q(17, 48))
    # The already written charge pair determines M. Pooling the two event
    # types gives an unbiased input-diagonal record statistic at a fixed row.
    check('fresh_records_contain_seam_observable_without_added_register', all(
        cp.native(kind, q)[0][0] == q for kind in ('Ki', 'F') for q in PAIRS))
    check('pooled_binary_sector_record_statistic_unbiased', all(
        (2*cp.profile('Ki', q, True)+cp.profile('F', q, True))*M(q)/3 == M(q) for q in PAIRS))
    uniform = {q: Q(1, 81) for q in PAIRS}
    correlated = {(q, q): Q(1, 9) for q in range(9)}
    def marginals(dist):
        ans = [Counter(), Counter(), Counter()]
        for (a, b), p in dist.items():
            ans[0][a] += p
            ans[1][b] += p
            ans[2][cp.add(a, b)] += p
        return ans
    check('same_individual_states_and_same_total_charge_distribution_do_not_determine_bias',
          marginals(uniform) == marginals(correlated) and
          moment(uniform) == 0 and moment(correlated) == Q(1, 8))
    examples = {'uniform': uniform, 'correlated': correlated,
                'both_zero': {(0, 0): Q(1)}, 'one_zero': {(0, 1): Q(1)},
                'both_nonzero': {(1, 1): Q(1)},
                'same_mean_mixture': {(0, 0): Q(1, 8), (0, 1): Q(7, 8)}}
    controls = {}
    for name, dist in examples.items():
        chi, second = moment(dist), moment(dist, 2)
        variance = second-chi**2
        kmean = moment(posterior(dist, 'Ki'))
        f_record_mean = moment(posterior(dist, 'F'))
        assert kmean-chi == variance/(4+chi) >= 0
        assert f_record_mean-chi == -variance/(2-chi) <= 0
        assert ((4+chi)*kmean+(2-chi)*f_record_mean)/6 == chi
        fsmean = moment(fused_split(dist))
        controls[name] = {'chi': chi, 'second_moment': second, 'Ki_conditional_chi': kmean,
                          'F_conditioned_input_record_chi': f_record_mean,
                          'F_then_S_daughter_chi': fsmean,
                          'conditional_F_probability': Q(1, 3)-chi/6}
    check('exact_Ki_and_F_conditioning_variance_identities', len(controls) == 6)
    check('pooling_Ki_and_F_outcomes_preserves_mean_input_record_bias', len(controls) == 6)
    check('same_bias_does_not_determine_its_next_update',
          controls['both_nonzero']['chi'] == controls['same_mean_mixture']['chi'] and
          controls['both_nonzero']['Ki_conditional_chi'] != controls['same_mean_mixture']['Ki_conditional_chi'])
    # This basis check proves the daughter expectation for arbitrary incoming
    # states: F leaves input charges in orthogonal retained record slots.
    h = {}
    for q in range(9):
        h[q] = sum((w*M(out) for edges, out, w in cp.native('S', (q,))), Q(0))
    check('split_daughter_bias_depends_on_conserved_input_charge',
          h == {q: (Q(1, 8) if q == 0 else Q(-1, 64)) for q in range(9)})
    check('fusion_then_split_is_not_a_universal_relaxation',
          controls['both_zero']['F_then_S_daughter_chi'] < controls['both_zero']['chi'] and
          controls['one_zero']['F_then_S_daughter_chi'] > controls['one_zero']['chi'])
    # Actual neutral-seed histories: repeated Ki is selected/conditioned,
    # not a simulated spontaneous accumulation process.
    u = old.runtime.Universe(max_terms=100000)
    u.apply(cp.pick(u.structure, 'S', ('R',)), tag='birth')
    for role in (0, 1):
        u.apply(cp.pick(u.structure, 'S', u.units[0][1][role]), tag=f'split-role-{role}')
    core = u.units[0][1][0]
    for i, n in enumerate(core):
        u.apply(cp.pick(u.structure, 'T', (n,)), tag=f'initial-advance-{i}')
    check('actual_neutral_seed_prepares_uniform_core_diagonal', live_pair_diagonal(u) == uniform)
    import copy
    actual = []
    structural_keys = []
    for k in range(9):
        dist = live_pair_diagonal(u)
        predicted = {q: Q(1, 81)*cp.profile('Ki', q, True)**k for q in PAIRS}
        z = sum(predicted.values())
        predicted = {q: p/z for q, p in predicted.items()}
        assert dist == predicted
        chi = moment(dist)
        rows = {r['action'][0]: r for r in u.menu() if r['active']}
        assert set(rows) == {'Ki', 'F'}
        assert rows['Ki']['effect'] == 1+chi/4 and rows['F']['effect'] == 1-chi/2
        structural_keys.append(base.model.raw.key(u.structure, u.units[0][1]))
        record = {'repeat_count': k, 'chi': chi, 'chi_decimal': float(chi),
                  'conditional_F_probability': Q(1, 3)-chi/6,
                  'F_weight_id': rows['F']['index'], 'live_count': len(u.structure[1])}
        if k in (0, 2, 8):
            v = copy.copy(u)
            v.log = list(u.log)
            v.apply(rows['F']['action'], tag=f'release-F-{k}')
            v.apply(cp.pick(v.structure, 'S', v.units[0][1][0]), tag=f'release-S-{k}')
            assert live_pair_diagonal(v) == fused_split(dist)
            record['actual_F_then_S_daughter_chi'] = moment(live_pair_diagonal(v))
        actual.append(record)
        if k < 8:
            u.apply(rows['Ki']['action'], tag=f'condition-Ki-{k}')
            for i, n in enumerate(core):
                u.apply(cp.pick(u.structure, 'T', (n,)), tag=f'advance-{k}-{i}')
    check('all_nine_full_retained_state_histories_match_exact_conditioning_formula', len(actual) == 9)
    check('actual_bias_accumulates_on_conditioned_Ki_histories',
          all(a['chi'] < b['chi'] for a, b in zip(actual, actual[1:])))
    check('conditioning_does_not_change_the_current_structural_interface_or_F_weight',
          all(s == structural_keys[0] for s in structural_keys) and len({r['F_weight_id'] for r in actual}) == 1)
    check('continued_interaction_probability_uniformly_below_one',
          max(Q(2, 3)+M(q)/6 for q in PAIRS) == Q(5, 6))
    check('three_actual_F_S_controls_match_native_channel_prediction',
          sum('actual_F_then_S_daughter_chi' in r for r in actual) == 3)
    paths = sorted({Path(m.__file__).resolve() for m in list(sys.modules.values())
                    if getattr(m, '__file__', None) and Path(m.__file__).resolve().parent in
                    {HERE, HERE.parent/'tiny_universe'}} | {Path(__file__).resolve(),
                    HERE/'support_mediated_contact_opportunity.json', base.interval.CERT})
    out = {'all_checks_pass': all(checks.values()), 'checks': checks,
           'effect_inventory': dict(inventory), 'active_interface_count': len(active_sources),
           'spectrum': {str(k): v for k, v in spectrum.items()}, 'state_controls': controls,
           'actual_conditioned_histories': actual,
           'interpretation': 'Dimensionless two-input fusion bias, not mechanical pressure, an autonomous scalar state, or a split trigger.',
           'scope': ['Fixed-interface split and whole-front fork probabilities are payload-independent.',
                     'No claim of spontaneous buildup; repeated Ki histories are conditioned.',
                     'Fresh records encode M after the event; no nondisturbing pre-event observer read is supplied.',
                     'Arbitrary-state controls are not all claimed reachable from the chosen neutral seed.',
                     'Full retained quantum state is not replaced by its diagonal in runtime controls.'],
           'source_sha256': {str(p.relative_to(HERE.parent)): hashlib.sha256(p.read_bytes()).hexdigest() for p in paths}}
    def serialize(value):
        if isinstance(value, Q):
            return str(value)
        raise TypeError(type(value).__name__)
    (HERE/'support_local_fusion_bias_audit.json').write_text(json.dumps(out, indent=2, default=serialize)+'\n')
    print(json.dumps({k: out[k] for k in ('all_checks_pass', 'checks', 'effect_inventory',
                                        'state_controls', 'actual_conditioned_histories')}, indent=2, default=serialize))


if __name__ == '__main__':
    main()
