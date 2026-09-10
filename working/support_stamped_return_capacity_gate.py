"""Exact witnesses for stamped return capacity and a necessary H-ratio bound.

The all-history and all-depth statements are analytic in the companion note.
No positive occurrence family is constructed or rejected in full generality.
"""
from collections import Counter
from fractions import Fraction
import hashlib
import itertools
import json
from pathlib import Path

from support_grade_active_continuation_gate import ONE, active_signature, self_action
from support_provenance_recurrence_gate import tagged_step
from support_split_occurrence_normalization_gate import menu, pick, incomparable

HERE = Path(__file__).resolve().parent
MODE = 'exact_merge_depth'


def capacity(tags):
    return sum(2**k for k in tags.values())


def move(state, tags, kind, names):
    return tagged_step(state, tags, pick(state, kind, sorted(names)), MODE)


def delta_formula(tags, action):
    kind, tokens, _ = action
    if kind in ('T', 'Kc', 'Ki'):
        return 0
    if kind == 'S':
        return 2**tags[tokens[0]]
    a, b = (tags[t] for t in tokens)
    return 2**max(a, b)-2**min(a, b)


def excursion(n, balanced=True, dwell=0):
    state, tags = ONE, {'A': 0}
    trace = [{'live': 1, 'capacity': 1, 'kind': 'source'}]

    def take(kind, names):
        nonlocal state, tags
        state, tags = move(state, tags, kind, names)
        trace.append({'live': len(tags), 'capacity': capacity(tags), 'kind': kind})

    for _ in range(n-1):
        take('S', [state[1][0][0]])
    for token, _ in list(state[1]):
        take('T', [token])
    middle = state, dict(tags)
    for d in range(dwell):
        take('T', [state[1][d % n][0]])
    while len(tags) > 1:
        ordered = sorted(tags, key=lambda t: (tags[t], t))
        pair = ordered[:2] if balanced else [ordered[0], ordered[-1]]
        take('F', pair)
    middle_state, middle_tags = middle
    transports = [a for a in menu(middle_state) if a[0] == 'T']
    self_transports = all(
        active_signature(tagged_step(middle_state, middle_tags, a, MODE)[0]) == active_signature(middle_state)
        and tagged_step(middle_state, middle_tags, a, MODE)[1] == middle_tags
        for a in transports
    )
    owners = [u for _, u in middle_state[1]]
    return {
        'leaves': n, 'balanced': balanced, 'dwell': dwell,
        'births': len(trace)-1, 'final_stamp': next(iter(tags.values())),
        'peak_live': max(r['live'] for r in trace), 'final_capacity': capacity(tags),
        'trace_capacity_nondecreasing': all(a['capacity'] <= b['capacity'] for a, b in zip(trace, trace[1:])),
        'all_fronts_bounded_by_final_capacity': all(r['live'] <= capacity(tags) for r in trace),
        'transport_choices_at_peak': len(transports),
        'all_peak_transports_preserve_stamped_active_pattern': self_transports,
        'peak_owners_incomparable': all(incomparable(middle_state[0], u, v) for u, v in itertools.combinations(owners, 2)),
        'fusion_capacity_increases': [b['capacity']-a['capacity'] for a, b in zip(trace, trace[1:]) if b['kind'] == 'F'],
    }


def main():
    frontier = [(ONE, {'A': 0}, 1)]
    histories = [1]
    edges = 0
    kinds = Counter()
    formula_ok = monotone = front_bound = self_ok = True
    one_returns = 0
    peak_by_final_stamp = {}
    for _ in range(5):
        fresh = []
        for state, tags, peak in frontier:
            same, same_tags = tagged_step(state, tags, self_action(state), MODE)
            self_ok &= same_tags == tags and active_signature(same) == active_signature(state)
            for action in menu(state):
                nxt, vals = tagged_step(state, tags, action, MODE)
                delta = capacity(vals)-capacity(tags)
                formula_ok &= delta == delta_formula(tags, action)
                monotone &= delta >= 0
                new_peak = max(peak, len(vals))
                front_bound &= new_peak <= capacity(vals)
                if len(vals) == 1:
                    j = next(iter(vals.values()))
                    one_returns += 1
                    peak_by_final_stamp[j] = max(peak_by_final_stamp.get(j, 0), new_peak)
                fresh.append((nxt, vals, new_peak))
                kinds[action[0]] += 1
                edges += 1
        frontier = fresh
        histories.append(len(frontier))

    # Full-input stamp controls use the actual step on a legal incomparable
    # owner pair. Assigned values are input windows, not enumerated histories.
    pair_state, pair_tags = move(ONE, {'A': 0}, 'S', ['A'])
    pair_names = [t for t, _ in pair_state[1]]
    for name in pair_names:
        pair_state, pair_tags = move(pair_state, pair_tags, 'T', [name])
    local_formula = True
    strict_unequal = True
    for a, b in itertools.product(range(7), repeat=2):
        vals = dict(zip(pair_names, (a, b)))
        _, merged = move(pair_state, vals, 'F', pair_names)
        difference = capacity(merged)-capacity(vals)
        local_formula &= difference == 2**max(a, b)-2**min(a, b)
        strict_unequal &= (difference > 0) == (a != b)
    split_deltas = []
    for k in range(7):
        _, split_tags = move(ONE, {'A': k}, 'S', ['A'])
        split_deltas.append(capacity(split_tags)-2**k)

    tight = [excursion(2**j) for j in range(6)]
    padded = [excursion(2**j, dwell=7) for j in range(4)]
    unbalanced = [excursion(n, balanced=False) for n in range(3, 9)]
    ratios = [{'stamp': j, 'sharp_return_front_capacity': 2**j,
               'necessary_H_ratio_lower_bound_tau_1': 2**j,
               'necessary_H_ratio_lower_bound_tau_2': 2**(j+1),
               'one_carrier_transport_probability_upper_bound': str(Fraction(1, 2**j)),
               'one_carrier_split_probability_lower_bound': str(1-Fraction(1, 2**j))} for j in range(6)]

    # A fixed endpoint j=3 has capacity 8. Any hypothetical R<8 is
    # overwhelmed by transport dwell, independently of positive prefactor.
    amplification = []
    for prefactor in (Fraction(1), Fraction(1, 10**6)):
        bound, dwell = prefactor, 0
        while bound <= 1:
            bound *= Fraction(8, 5)
            dwell += 1
        amplification.append({'hypothetical_R_3': 5, 'positive_prefactor': str(prefactor),
                              'dwell_to_exceed_one': dwell, 'bound_exceeds_one': bound > 1})

    # Rejection control: meeting the ratio bounds and log-convexity is not
    # enough. The trial H_n(x)=capacity(x)^(-n) fails the source recursion.
    source_rhs = sum(Fraction(1, capacity(tagged_step(ONE, {'A': 0}, a, MODE)[1])) for a in menu(ONE))
    # Minimal exponential base test: equal-input F decreases sum b^k if b<2.
    base_counterexample = Fraction(3, 2)-2
    checks = {
        'actual_census_step_deltas_match_analytic_formula': formula_ok,
        'capacity_nondecreasing_on_every_censused_history': monotone,
        'every_censused_prior_live_front_bounded_by_current_capacity': front_bound,
        'all_five_operation_types_are_exercised': set(kinds) == {'T', 'S', 'Kc', 'Ki', 'F'},
        'stamped_maximal_owner_self_birth_survives': self_ok,
        'full_input_fusion_delta_formula_and_strict_unequal_increase': local_formula and strict_unequal,
        'split_strictly_increases_capacity_so_this_is_not_a_conservation_law': split_deltas == [2**k for k in range(7)],
        'base_below_two_fails_equal_stamp_fusion_monotonicity': base_counterexample < 0,
        'balanced_returns_saturate_two_to_stamp_front_bound': all(r['final_stamp'] == j and r['peak_live'] == r['final_capacity'] == 2**j for j, r in enumerate(tight)),
        'tight_excursions_have_three_N_minus_two_births': all(r['births'] == 3*r['leaves']-2 for r in tight),
        'tight_peak_has_N_incomparable_stamp_preserving_transports': all(r['transport_choices_at_peak'] == r['leaves'] and r['all_peak_transports_preserve_stamped_active_pattern'] and r['peak_owners_incomparable'] for r in tight),
        'dwell_changes_birth_grade_not_return_stamp_or_peak_capacity': all(r['final_stamp'] == j and r['peak_live'] == 2**j and r['births'] == 3*(2**j)-2+7 for j, r in enumerate(padded)),
        'unequal_fusion_reachable_controls_are_monotone_and_can_be_loose': all(r['trace_capacity_nondecreasing'] and r['all_fronts_bounded_by_final_capacity'] and r['final_capacity'] > r['peak_live'] and any(d > 0 for d in r['fusion_capacity_increases']) for r in unbalanced),
        'subcapacity_ratio_hypotheses_have_exact_dwell_amplification': all(r['bound_exceeds_one'] for r in amplification),
        'transport_weight_cancels_from_conditional_one_carrier_probability_bound': all(Fraction(tau, tau*2**j) == Fraction(1, 2**j) for tau in (1, 2, 7) for j in range(6)),
        'ratio_satisfying_trial_is_rejected_by_full_source_recursion': source_rhs == Fraction(3, 2) and source_rhs != 1,
    }
    sources = ['support_stamped_occurrence_gate.json', 'support_grade_active_continuation_gate.json',
               'support_provenance_recurrence_gate.py', 'support_split_occurrence_normalization_gate.py']
    checks['stored_upstream_occurrence_and_logconvexity_certificates_pass'] = all(json.loads((HERE/f).read_text())['all_checks_pass'] for f in sources[:2])
    result = {
        'status': 'sharp stamped return-capacity theorem and necessary exponential H-ratio bound; general occurrence existence unresolved',
        'checks': {k: bool(v) for k, v in checks.items()}, 'all_checks_pass': bool(all(checks.values())),
        'history_counts_by_depth': histories, 'censused_edges': edges,
        'operation_counts': dict(kinds), 'one_carrier_return_histories': one_returns,
        'census_peak_live_by_one_carrier_final_stamp': peak_by_final_stamp,
        'full_input_stamp_window': list(range(7)), 'full_input_fusion_pairs': 49,
        'tight_return_witnesses': tight, 'dwell_padding_witnesses': padded,
        'unequal_fusion_controls': unbalanced, 'necessary_ratio_bounds': ratios,
        'hypothetical_ratio_amplification_controls': amplification,
        'ratio_satisfying_trial_source_recursion': {'left': '1', 'right': str(source_rhs)},
        'source_sha256': {f: hashlib.sha256((HERE/f).read_bytes()).hexdigest() for f in sources},
        'scope': [
            'capacity is a diagnostic monotone fixed by the candidate stamp update, not energy, conserved charge, a physical clock or an adopted cap',
            'the sharp all-history bound and all-depth ratio inequality are analytic, not conclusions extrapolated from this finite census',
            'ratio bound assumes positive fixed weights and strictly positive all-depth continuation on grade, active ownership pattern and stamps',
            'no theorem here supplies or excludes all such continuation families; spectator consistency remains untested for any actual infinite law',
            'no archive or genealogy is reset; no quantum instruments are reclassified; no new occurrence rule is installed',
        ],
    }
    (HERE/'support_stamped_return_capacity_gate.json').write_text(json.dumps(result, indent=2)+'\n')
    print(json.dumps(result, indent=2))
    assert result['all_checks_pass']


if __name__ == '__main__':
    main()
