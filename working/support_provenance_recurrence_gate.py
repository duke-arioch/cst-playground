"""Provenance requirements and candidate-tag controls, not adopted dynamics.

The finite-tag theorem is analytic. Max-depth tags are only a priced
interface candidate; complete neutral-register maps are audited separately.
"""
from collections import defaultdict
import hashlib
import itertools
import json
from pathlib import Path

import numpy as np
from support_split_occurrence_normalization_gate import menu, step, pick, shape
from support_grade_active_continuation_gate import ONE, active_signature, self_action

HERE = Path(__file__).resolve().parent
TOL = 1e-10


def fusion_tag(a, b, mode):
    if mode == 'fusion_flag':
        return 1
    if mode == 'saturated_depth_3':
        return min(2, 1+max(a, b))
    if mode == 'cyclic_stamp_3':
        return (1+max(a, b)) % 3
    assert mode == 'exact_merge_depth'
    return 1+max(a, b)


def tagged_step(state, tags, action, mode):
    nxt = step(state, action)
    out = {t: value for t, value in tags.items() if t not in action[1]}
    kind, tokens, _ = action
    if kind in ('T', 'Kc', 'Ki'):
        out.update({t: tags[t] for t in tokens})
    elif kind == 'S':
        out[f'S0({tokens[0]})'] = tags[tokens[0]]
        out[f'S1({tokens[0]})'] = tags[tokens[0]]
    else:
        new = next(t for t, _ in nxt[1] if t not in out)
        out[new] = fusion_tag(*(tags[t] for t in tokens), mode)
    assert set(out) == {t for t, _ in nxt[1]}
    return nxt, out


def run_cycle(state, tags, mode):
    token = state[1][0][0]
    state, tags = tagged_step(state, tags, pick(state, 'S', [token]), mode)
    for t, _ in list(state[1]):
        state, tags = tagged_step(state, tags, pick(state, 'T', [t]), mode)
    return tagged_step(state, tags, pick(state, 'F', [t for t, _ in state[1]]), mode)


def merge_tree(n, balanced):
    state, tags = ONE, {'A': 0}
    for _ in range(n-1):
        state, tags = tagged_step(state, tags, pick(state, 'S', [state[1][0][0]]), 'exact_merge_depth')
    for t, _ in list(state[1]):
        state, tags = tagged_step(state, tags, pick(state, 'T', [t]), 'exact_merge_depth')
    while len(tags) > 1:
        ordered = sorted(tags, key=lambda t: (tags[t], t))
        pair = ordered[:2] if balanced else [ordered[0], ordered[-1]]
        pair.sort()
        state, tags = tagged_step(state, tags, pick(state, 'F', pair), 'exact_merge_depth')
    return next(iter(tags.values()))


def main():
    modes = ('fusion_flag', 'saturated_depth_3', 'cyclic_stamp_3', 'exact_merge_depth')
    sequences = {}
    census = {}
    self_ok = squares_ok = unchanged_menu = True
    for mode in modes:
        state, tags = ONE, {'A': 0}
        seq = [0]
        for _ in range(10):
            state, tags = run_cycle(state, tags, mode)
            seq.append(next(iter(tags.values())))
        sequences[mode] = seq
        frontier = [(ONE, {'A': 0})]
        count = square_count = 0
        for depth in range(4):
            fresh = []
            for state, tags in frontier:
                count += 1
                nxt, next_tags = tagged_step(state, tags, self_action(state), mode)
                self_ok &= active_signature(nxt) == active_signature(state) and next_tags == tags
                # Candidate records are passive here; they do not gate operations.
                unchanged_menu &= all(t in tags for a in menu(state) for t in a[1])
                for a, b in itertools.combinations(menu(state), 2):
                    if set(a[1]) & set(b[1]):
                        continue
                    sa, ma = tagged_step(state, tags, a, mode)
                    sb, mb = tagged_step(state, tags, b, mode)
                    sab, mab = tagged_step(sa, ma, b, mode)
                    sba, mba = tagged_step(sb, mb, a, mode)
                    n = len(state[0])
                    rename = dict(enumerate(range(n+2)))
                    rename[n], rename[n+1] = n+1, n
                    squares_ok &= mab == mba and shape(sab) == shape(sba, rename)
                    square_count += 1
                fresh.extend(tagged_step(state, tags, a, mode) for a in menu(state))
            frontier = fresh
        census[mode] = {'contexts': count, 'disjoint_squares': square_count}

    trees = [{'leaves': n, 'balanced_depth': merge_tree(n, True), 'comb_depth': merge_tree(n, False)}
             for n in range(2, 17)]
    quantum = []
    for k in (2, 3, 4, 8):
        fibers = defaultdict(list)
        for a, b in itertools.product(range(k), repeat=2):
            fibers[1+max(a, b)].append((a, b))
        naive = np.zeros((k+1, k*k))
        lifted = np.zeros(((k+1)*(2*k-1), k*k))
        targets = set()
        for m, pairs in fibers.items():
            for rank, (a, b) in enumerate(pairs):
                col = k*a+b
                naive[m, col] = 1
                lifted[m*(2*k-1)+rank, col] = 1
                targets.add((m, rank))
        iso_error = float(np.max(abs(lifted.T @ lifted-np.eye(k*k))))
        bad_error = float(np.max(abs(naive.T @ naive-np.eye(k*k))))
        witness = np.zeros(k*k)
        witness[1], witness[k] = 1/np.sqrt(2), -1/np.sqrt(2)
        copy = np.zeros((k*k, k))
        for a in range(k):
            copy[k*a+a, a] = 1
        plus_pair = (copy @ (np.ones(k)/np.sqrt(k))).reshape(k, k)
        child_rho = plus_pair @ plus_pair.T
        rng = np.random.default_rng(9042600+k)
        reference = rng.normal(size=(3, k*k))+1j*rng.normal(size=(3, k*k))
        reference /= np.linalg.norm(reference)
        recovered = (reference @ lifted.T) @ lifted
        quantum.append({'input_alphabet_size': k, 'fiber_sizes_by_output_m': {str(m): len(v) for m, v in fibers.items()},
                        'max_fiber_and_min_environment_dimension': max(map(len, fibers.values())),
                        'naive_map_gram_error': bad_error,
                        'naive_map_destroys_antisymmetric_input_norm': float(np.linalg.norm(naive @ witness)),
                        'lifted_isometry_error': iso_error,
                        'full_reference_recovery_error': float(np.max(abs(recovered-reference))),
                        'injective_lifted_output_count': len(targets),
                        'copy_isometry_error': float(np.max(abs(copy.T @ copy-np.eye(k)))),
                        'copied_superposition_child_purity': float(np.trace(child_rho @ child_rho)),
                        'split_input_live_dimension': 9*k, 'split_output_live_dimension': 81*k*k})

    checks = {
        'finite_fusion_flag_saturates_after_first_return': sequences['fusion_flag'] == [0]+[1]*10,
        'saturated_depth_tag_eventually_repeats': sequences['saturated_depth_3'] == [0, 1]+[2]*9,
        'cyclic_stamp_repeats_after_three_returns': sequences['cyclic_stamp_3'] == [i % 3 for i in range(11)],
        'exact_merge_depth_increases_on_every_two_child_return': sequences['exact_merge_depth'] == list(range(11)),
        'transport_and_retention_preserve_all_candidate_tags': self_ok,
        'candidate_tags_do_not_remove_enabled_operations': unchanged_menu,
        'disjoint_tag_updates_have_matching_complete_marked_endpoints': squares_ok,
        'exact_depth_cannot_compress_arbitrary_merge_tree_to_bounded_stamp': all(2**r['balanced_depth'] >= r['leaves'] and 2**(r['balanced_depth']-1) < r['leaves'] for r in trees),
        'merge_depth_is_not_total_fusion_count': trees[2]['leaves'] == 4 and trees[2]['balanced_depth'] == 2 and trees[2]['comb_depth'] == 3,
        'max_update_fibers_have_sizes_two_m_minus_one': all(all(size == 2*int(m)-1 for m, size in r['fiber_sizes_by_output_m'].items()) for r in quantum),
        'bare_max_update_is_not_a_full_input_isometry': all(r['naive_map_gram_error'] == 1 and r['naive_map_destroys_antisymmetric_input_norm'] < TOL for r in quantum),
        'explicit_fiber_environment_restores_isometry_and_reference': all(r['lifted_isometry_error'] < TOL and r['full_reference_recovery_error'] < TOL and r['injective_lifted_output_count'] == r['input_alphabet_size']**2 for r in quantum),
        'minimal_environment_dimension_matches_largest_fiber': all(r['max_fiber_and_min_environment_dimension'] == 2*r['input_alphabet_size']-1 for r in quantum),
        'basis_stamp_copy_is_isometric_not_arbitrary_state_cloning': all(r['copy_isometry_error'] < TOL and abs(r['copied_superposition_child_purity']-1/r['input_alphabet_size']) < TOL for r in quantum),
    }
    paths = ['support_return_memory_access_gate.json', 'support_grade_active_continuation_gate.json',
             'support_split_occurrence_normalization_gate.py', 'support_grade_active_continuation_gate.py']
    checks['upstream_access_and_obstruction_certificates_pass'] = all(json.loads((HERE/f).read_text())['all_checks_pass'] for f in paths[:2])
    result = {'status': 'finite transport-invariant classical tags remain obstructed; unbounded merge-depth is a priced candidate, not a selected repair',
              'checks': {k: bool(v) for k, v in checks.items()}, 'all_checks_pass': bool(all(checks.values())),
              'repeated_return_tag_sequences': sequences, 'tag_update_census': census,
              'merge_tree_controls': trees, 'neutral_register_quantum_controls': quantum,
              'source_sha256': {f: hashlib.sha256((HERE/f).read_bytes()).hexdigest() for f in paths},
              'scope': ['finite-tag obstruction is analytic and assumes finite classical alphabets preserved by T/K, unchanged uncapped enabling and fixed positive weights',
                        'no claim excludes all finite-dimensional coherent quantum memory or all state-dependent occurrence laws',
                        'max-depth update is chosen, not derived; no provenance register has been installed in the programme',
                        'finite alphabet sizes in quantum checks price full-input maps, not a fundamental carrier cap',
                        'a fresh neutral fiber environment is explicit in the isometric lift; it is not an existing native charge edge',
                        'removing the finite-return obstruction does not establish an all-depth normalized occurrence law']}
    (HERE/'support_provenance_recurrence_gate.json').write_text(json.dumps(result, indent=2)+'\n')
    print(json.dumps(result, indent=2))
    assert result['all_checks_pass']


if __name__ == '__main__':
    main()
