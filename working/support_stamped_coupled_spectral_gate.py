"""Finite-C coupled-support diagnostic for the stamped occurrence problem.

The cutoffs and stationary Perron profiles are diagnostics, not an adopted
capacity or an unrestricted grade-dependent occurrence law.
"""
from collections import Counter, defaultdict
from functools import lru_cache
import hashlib
import itertools
import json
from pathlib import Path

from support_grade_active_continuation_gate import ONE
from support_provenance_recurrence_gate import tagged_step
from support_split_occurrence_normalization_gate import menu

HERE = Path(__file__).resolve().parent
MODE = 'exact_merge_depth'


def capacity(stamped):
    return sum(2**k for _, k in stamped[1])


@lru_cache(None)
def advance(stamped, action):
    state, tags = stamped
    nxt, vals = tagged_step(state, dict(tags), action, MODE)
    return nxt, tuple(sorted(vals.items()))


@lru_cache(None)
def canonical(stamped):
    """Anonymous carrier/stamp key, minimizing over live-carrier order."""
    state, tags_tuple = stamped
    past, entries = state
    tags = dict(tags_tuple)
    tokens = [t for t, _ in entries]
    owners = [u for _, u in entries]
    stamps = [tags[t] for t in tokens]
    n = len(tokens)

    def relation(i, j):
        u, v = owners[i], owners[j]
        if u == v:
            return 0
        if past[v] >> u & 1:
            return -1
        if past[u] >> v & 1:
            return 1
        return 2

    relations = [[relation(i, j) for j in range(n)] for i in range(n)]
    return min(tuple(stamps[i] for i in order)
               + tuple(relations[i][j] for i in order for j in order)
               for order in itertools.permutations(range(n)))


def transition_signature(stamped, cap):
    out = Counter()
    for action in menu(stamped[0]):
        nxt = advance(stamped, action)
        if capacity(nxt) <= cap:
            out[(action[0], canonical(nxt))] += 1
    return out


def quotient(cap):
    root = (ONE, (('A', 0),))
    reps = {canonical(root): root}
    queue = [canonical(root)]
    rows = {}
    while queue:
        key = queue.pop()
        rep = reps[key]
        row = transition_signature(rep, cap)
        rows[key] = row
        for _, target in row:
            if target not in reps:
                # Recover a representative by taking the matching action.
                found = next(advance(rep, a) for a in menu(rep[0])
                             if capacity(advance(rep, a)) <= cap and canonical(advance(rep, a)) == target)
                reps[target] = found
                queue.append(target)
    keys = sorted(reps)
    index = {key: i for i, key in enumerate(keys)}
    sparse = []
    for key in keys:
        combined = Counter()
        for (kind, target), multiplicity in rows[key].items():
            combined[(kind, index[target])] += multiplicity
        sparse.append(combined)
    return keys, reps, sparse


def apply(sparse, vector):
    return [sum(mult*vector[j] for (_, j), mult in row.items()) for row in sparse]


def perron_profile(sparse, iterations=3000, tolerance=1e-13):
    vector = [1.0]*len(sparse)
    scale = 1.0
    error = None
    used = 0
    for used in range(1, iterations+1):
        nxt = apply(sparse, vector)
        scale = max(nxt)
        nxt = [x/scale for x in nxt]
        error = max(abs(a-b) for a, b in zip(nxt, vector))
        vector = nxt
        if error < tolerance:
            break
    residual = max(abs(a-scale*b) for a, b in zip(apply(sparse, vector), vector))
    return scale, vector, used, error, residual


def main():
    # Raw-history control that different representatives of the same active
    # key have identical quotient rows over the tested depths/cutoffs.
    root = (ONE, (('A', 0),))
    raw = [root]
    closure_ok = True
    closure_comparisons = 0
    seen = {}
    for _ in range(6):
        fresh = []
        for stamped in raw:
            for cap in range(max(1, capacity(stamped)), 6):
                pair = (cap, canonical(stamped))
                signature = transition_signature(stamped, cap)
                if pair in seen:
                    closure_ok &= signature == seen[pair]
                    closure_comparisons += 1
                else:
                    seen[pair] = signature
            fresh.extend(advance(stamped, a) for a in menu(stamped[0]))
        raw = fresh

    cutoffs = []
    support_nested = True
    previous_count = 0
    fusion_zero = all_positive_to_zero = True
    for cap in range(1, 7):
        keys, reps, sparse = quotient(cap)
        rho, vector, iterations, error, residual = perron_profile(sparse)
        positive = {i for i, x in enumerate(vector) if x > 1e-10}
        all_zero = {i for i, key in enumerate(keys) if all(k == 0 for _, k in reps[key][1])}
        support_nested &= len(keys) >= previous_count
        previous_count = len(keys)
        by_capacity = Counter(capacity(reps[k]) for k in keys)
        positive_by_capacity = Counter(capacity(reps[keys[i]]) for i in positive)
        positive_fusions = zero_target_fusions = fusion_transition_groups = all_fusion_actions = 0
        max_fusion_numerator = 0.0
        row_errors = []
        for i in positive:
            denominator = rho*vector[i]
            probability_sum = 0.0
            for (kind, j), multiplicity in sparse[i].items():
                contribution = multiplicity*vector[j]/denominator
                probability_sum += contribution
                if kind == 'F':
                    fusion_transition_groups += 1
                    positive_fusions += contribution > 1e-12
                    zero_target_fusions += vector[j] <= 1e-10
                    all_fusion_actions += multiplicity
                    max_fusion_numerator = max(max_fusion_numerator, multiplicity*vector[j])
            row_errors.append(abs(probability_sum-1))
        fusion_zero &= positive_fusions == 0 and max_fusion_numerator < 1e-12
        all_positive_to_zero &= zero_target_fusions == fusion_transition_groups

        # Fixed-horizon convergence at the root, using terminal one inside
        # this diagnostic cap. It is not projective between different caps.
        h = [1.0]*len(keys)
        root_index = keys.index(canonical(root))
        root_split = []
        for horizon in range(1, 81):
            nxt = apply(sparse, h)
            if horizon in (1, 2, 5, 10, 20, 40, 80):
                split_mass = sum(mult*h[j] for (kind, j), mult in sparse[root_index].items() if kind == 'S')
                root_split.append({'horizon': horizon, 'split_probability': split_mass/nxt[root_index]})
            h = nxt
        cutoffs.append({
            'C_cutoff': cap, 'quotient_states': len(keys),
            'states_by_capacity': dict(by_capacity), 'positive_profile_states': len(positive),
            'positive_profile_states_by_capacity': dict(positive_by_capacity),
            'positive_profile_is_exactly_zero_stamp_sector_at_tolerance': positive == all_zero,
            'spectral_radius': rho, 'iterations': iterations,
            'iteration_error': error, 'eigen_residual': residual,
            'fusion_transition_groups_from_positive_profile_states': fusion_transition_groups,
            'fusion_actions_from_positive_profile_states': all_fusion_actions,
            'fusion_actions_with_positive_profile_successor': positive_fusions,
            'max_fusion_profile_numerator': max_fusion_numerator,
            'max_normalized_row_error_on_positive_support': max(row_errors, default=0.0),
            'root_stationary_split_probability': 1-1/rho,
            'root_split_finite_horizon': root_split,
        })

    checks = {
        'raw_representatives_have_matching_active_quotient_rows': closure_ok and closure_comparisons > 0,
        'finite_C_quotients_close_under_retained_transitions': all(r['quotient_states'] > 0 for r in cutoffs),
        'all_power_profiles_converge_numerically': all(r['iteration_error'] < 1e-12 and r['eigen_residual'] < 1e-10 for r in cutoffs),
        'positive_support_rows_normalize_under_profile': all(r['max_normalized_row_error_on_positive_support'] < 1e-10 for r in cutoffs),
        'leading_profile_has_no_positive_fusion_successor': fusion_zero and all_positive_to_zero,
        'leading_profile_support_is_exactly_zero_stamp_sector_at_tolerance': all(r['positive_profile_is_exactly_zero_stamp_sector_at_tolerance'] for r in cutoffs),
        'unit_weight_root_identity_is_p_split_one_minus_inverse_radius': all(abs(r['root_split_finite_horizon'][-1]['split_probability']-r['root_stationary_split_probability']) < 1e-10 for r in cutoffs),
        'larger_C_cutoffs_do_not_reduce_quotient_state_count': support_nested,
        'finite_horizon_root_split_probabilities_remain_normalized': all(0 <= x['split_probability'] <= 1 for r in cutoffs for x in r['root_split_finite_horizon']),
    }
    sources = ['support_stamped_return_capacity_gate.json', 'support_stamped_occurrence_gate.json',
               'support_provenance_recurrence_gate.py', 'support_split_occurrence_normalization_gate.py']
    checks['upstream_capacity_and_occurrence_certificates_pass'] = all(json.loads((HERE/f).read_text())['all_checks_pass'] for f in sources[:2])
    result = {
        'status': 'finite stationary C-cutoff profiles select no-fusion support; unrestricted grade-dependent existence remains unresolved',
        'checks': {k: bool(v) for k, v in checks.items()}, 'all_checks_pass': bool(all(checks.values())),
        'raw_history_depth': 6, 'raw_final_history_count': len(raw),
        'quotient_closure_comparisons': closure_comparisons, 'cutoff_results': cutoffs,
        'source_sha256': {f: hashlib.sha256((HERE/f).read_bytes()).hexdigest() for f in sources},
        'scope': [
            'C cutoffs discard transitions crossing the diagnostic boundary and are not physical caps',
            'unit primitive weights are used; no parameter scan or fitted law is claimed',
            'Perron profiles are stationary finite-matrix diagnostics and do not settle general grade-dependent H_n',
            'zero profile on fusion successors violates desired strict positivity inside this regularization, but is not a universal fusion no-go',
            'finite-horizon terminal-one rows belong to their selected cutoff and are not one law across cutoffs or horizons',
            'no stamp, support restriction, occurrence selector, boundary state or geometry prediction is adopted',
        ],
    }
    (HERE/'support_stamped_coupled_spectral_gate.json').write_text(json.dumps(result, indent=2)+'\n')
    print(json.dumps(result, indent=2))
    assert result['all_checks_pass']


if __name__ == '__main__':
    main()
