"""Exact four-class retention boundary phase on the full stamped graph.

The nonnegative stationary H has zero support outside C<=2, stamp zero.
It certifies Kc/Ki extendibility, not a strictly positive occurrence law.
"""
from collections import Counter
import hashlib
import json
from pathlib import Path

import numpy as np

from support_grade_active_continuation_gate import ONE
from support_provenance_recurrence_gate import tagged_step
from support_split_occurrence_normalization_gate import menu, pick, incomparable
from support_stamped_coupled_spectral_gate import canonical, quotient

HERE = Path(__file__).resolve().parent
MODE = 'exact_merge_depth'


def advance(stamped, action):
    state, tags = stamped
    nxt, vals = tagged_step(state, dict(tags), action, MODE)
    return nxt, tuple(sorted(vals.items()))


def take(stamped, kind, names):
    return advance(stamped, pick(stamped[0], kind, sorted(names)))


def cls(stamped):
    if any(k != 0 for _, k in stamped[1]) or len(stamped[1]) > 2:
        return None
    if len(stamped[1]) == 1:
        return 'O'
    past, entries = stamped[0]
    (_, u), (_, v) = entries
    if u == v:
        return 'C'
    return 'I' if incomparable(past, u, v) else 'P'


def main():
    root = (ONE, (('A', 0),))
    keys, reps, sparse = quotient(2)
    zero_reps = {cls(rep): rep for rep in reps.values() if cls(rep) is not None}
    order = ('O', 'C', 'P', 'I')
    matrix = np.zeros((4, 4))
    typed_rows = {}
    outside_actions = Counter()
    for i, name in enumerate(order):
        row = Counter()
        for action in menu(zero_reps[name][0]):
            target = advance(zero_reps[name], action)
            target_class = cls(target)
            if target_class is not None:
                matrix[i, order.index(target_class)] += 1
                row[(action[0], target_class)] += 1
            else:
                outside_actions[action[0]] += 1
        typed_rows[name] = {f'{kind}->{target}': n for (kind, target), n in row.items()}
    expected = np.array([[1, 1, 0, 0],
                         [0, 1, 2, 0],
                         [0, 0, 1, 1],
                         [0, 1, 0, 2]], dtype=float)

    roots = np.roots([1, -4, 5, -4])
    rho = float(max(root.real for root in roots if abs(root.imag) < 1e-12))
    phi = np.array([1, rho-1, (rho-1)**2/2, (rho-1)**3/2])
    residual = float(np.max(abs(matrix @ phi-rho*phi)))

    # Specific prefixes, with individual T choices retained rather than
    # quotient multiplicities.
    s = take(root, 'S', ['A'])
    children = [t for t, _ in s[0][1]]
    kc = pick(s[0], 'Kc', sorted(children))
    kc_prefix = [pick(root[0], 'S', ['A']), kc]

    sep1 = take(s, 'T', [children[0]])
    sep2 = take(sep1, 'T', [children[1]])
    ki = pick(sep2[0], 'Ki', sorted(children))

    def probability(stamped, actions):
        value = 1.0
        current = stamped
        for action in actions:
            target = advance(current, action)
            value *= phi[order.index(cls(target))]/(rho*phi[order.index(cls(current))])
            current = target
        return value

    p_kc = probability(root, kc_prefix)
    p_ki = probability(root, [pick(root[0], 'S', ['A']),
                              pick(s[0], 'T', [children[0]]),
                              pick(sep1[0], 'T', [children[1]]), ki])
    expected_kc = (rho-1)/rho**2
    expected_ki = (rho-1)/rho**4

    # Verify the zero-extended eigen-equation on every ordered-history state
    # through five births. Analytic closure follows from monotone C/stamps.
    raw = [root]
    extension_residual = 0.0
    zero_states_with_positive_rhs = 0
    for _ in range(6):
        fresh = []
        for stamped in raw:
            name = cls(stamped)
            left = rho*(phi[order.index(name)] if name is not None else 0.0)
            right = 0.0
            for action in menu(stamped[0]):
                target = advance(stamped, action)
                target_name = cls(target)
                right += phi[order.index(target_name)] if target_name is not None else 0.0
                fresh.append(target)
            extension_residual = max(extension_residual, abs(left-right))
            zero_states_with_positive_rhs += name is None and right > 1e-12
        raw = fresh

    # Compare the finite entrance envelopes with the exact infinite values.
    entrance = json.loads((HERE/'support_stamped_entrance_cone_gate.json').read_text())
    kc_rows = entrance['prefix_envelopes']['split_then_colocated_retention']
    ki_rows = entrance['prefix_envelopes']['split_separate_then_incomparable_retention']
    last_kc = kc_rows[-1]['maximum_cylinder_probability_float']
    last_ki = ki_rows[-1]['maximum_cylinder_probability_float']

    checks = {
        'actual_C2_zero_stamp_quotient_has_four_classes': set(zero_reps) == set(order),
        'typed_transition_rows_match_expected_retention_phase': np.array_equal(matrix, expected),
        'spectral_radius_is_largest_real_root_of_cubic': abs(rho**3-4*rho**2+5*rho-4) < 1e-12 and rho > 2,
        'closed_form_positive_profile_solves_eigen_equation': min(phi) > 0 and residual < 1e-12,
        'zero_extension_solves_full_graph_equation_in_census': extension_residual < 1e-12 and zero_states_with_positive_rhs == 0,
        'Kc_prefix_probability_matches_closed_form_and_is_positive': abs(p_kc-expected_kc) < 1e-12 and p_kc > 0,
        'Ki_prefix_probability_matches_closed_form_and_is_positive': abs(p_ki-expected_ki) < 1e-12 and p_ki > 0,
        'finite_Kc_and_Ki_envelopes_remain_above_constructed_limits': last_kc >= p_kc and last_ki >= p_ki,
        'fusion_and_capacity_crossing_moves_exit_profile_support': outside_actions == Counter({'S': 6, 'F': 1}),
    }
    sources = ['support_stamped_entrance_cone_gate.json', 'support_stamped_coupled_spectral_gate.json',
               'support_provenance_recurrence_gate.py', 'support_split_occurrence_normalization_gate.py']
    checks['upstream_entrance_and_spectral_certificates_pass'] = all(json.loads((HERE/f).read_text())['all_checks_pass'] for f in sources[:2])
    result = {
        'status': 'Kc and Ki cylinders have positive all-depth central boundary support; strict full support remains unresolved',
        'checks': {k: bool(v) for k, v in checks.items()}, 'all_checks_pass': bool(all(checks.values())),
        'class_order': order, 'typed_transition_rows': typed_rows,
        'actions_exiting_profile_support': dict(outside_actions),
        'transition_matrix': matrix.astype(int).tolist(), 'spectral_cubic': 'rho^3-4 rho^2+5 rho-4=0',
        'rho': rho, 'profile_O_C_P_I': phi.tolist(), 'profile_residual': residual,
        'Kc_ordered_prefix_probability': p_kc,
        'Kc_ordered_prefix_probability_formula': '(rho-1)/rho^2',
        'Ki_ordered_prefix_probability': p_ki,
        'Ki_ordered_prefix_probability_formula': '(rho-1)/rho^4',
        'last_finite_envelopes': {'Kc_depth_7': last_kc, 'Ki_depth_7': last_ki},
        'zero_extension_census_depth': 5, 'zero_extension_final_history_count': len(raw),
        'zero_extension_max_residual': extension_residual,
        'source_sha256': {f: hashlib.sha256((HERE/f).read_bytes()).hexdigest() for f in sources},
        'scope': [
            'the C<=2 zero-stamp sector is support of a boundary state, not an adopted physical cap',
            'unit primitive weights are used; positive nonunit weights are not classified by this certificate',
            'the constructed measure supports the named Kc and Ki cylinders but has zero support on fusion and capacity-crossing splits',
            'mixing with the fusion phase covers representative operation types, not every finite cylinder',
            'strict full support, spectator consistency, coherent quantum boundary data and uniqueness remain open',
            'no boundary state, occurrence rule, support restriction or geometry prediction is adopted',
        ],
    }
    (HERE/'support_retention_boundary_phase_gate.json').write_text(json.dumps(result, indent=2)+'\n')
    print(json.dumps(result, indent=2))
    assert result['all_checks_pass']


if __name__ == '__main__':
    main()
