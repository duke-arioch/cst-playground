"""Extend the saved connected four-grade witness, with exact ratio reduction.

The fast endpoint key is checked against the prior exhaustive permutation
key on every shared grade; no preceding H values are reoptimized.
"""
from collections import defaultdict, deque, Counter
from fractions import Fraction as Q
from pathlib import Path
import hashlib
import json
from math import comb

import numpy as np
from scipy.optimize import linprog
from scipy.sparse import coo_matrix, eye, hstack
import sympy as sp

import support_connected_spectator_extension_gate as prior

HERE = Path(__file__).resolve().parent
SOURCE = HERE/'support_connected_spectator_extension_gate.json'


def key(state, marks, base_size):
    """Full recursively marked ancestry, with prepared vertices fixed."""
    signatures = [('base', i) for i in range(base_size)]
    for kind, tokens, owners in marks:
        signatures.append(('event', kind, tokens, tuple(sorted(signatures[u] for u in owners))))
    # Distinct native marked events have distinct structural signatures in
    # this census. Never silently collapse multiplicity if that changes.
    assert len(set(signatures)) == len(signatures)
    return (tuple(sorted(signatures[base_size:])),
            tuple(sorted((t, signatures[u]) for t, u in state[1])))


def build(base, depth=5):
    size = len(base[0])
    root = key(base, (), size)
    states, edges, levels = {root: (base, ())}, {}, [[root]]
    for d in range(depth):
        fresh = set()
        for parent in levels[d]:
            state, marks = states[parent]
            row = []
            for a in prior.menu(state):
                nxt, tags = prior.step(state, a), marks+(a,)
                child = key(nxt, tags, size)
                states.setdefault(child, (nxt, tags))
                row.append((a, child))
                fresh.add(child)
            edges[parent] = row
        levels.append(sorted(fresh))
        print(f'constructed grade {d+1}: {len(fresh)} endpoints', flush=True)
    return states, edges, levels


def maxima(state, base_size):
    past = state[0]
    return tuple(v for v in range(base_size, len(past)) if not any(p >> v & 1 for p in past))


def main():
    source_bytes = SOURCE.read_bytes()
    saved = json.loads(source_bytes)
    witness = saved['cases']['incomparable_unit']['exact_witness']
    assert witness['weights'] == [1]*5
    split = prior.step(prior.ONE, prior.pick(prior.ONE, 'S', ['A']))
    left, right = [t for t, _ in split[1]]
    base = prior.step(prior.step(split, prior.pick(split, 'T', [left])), prior.pick(split, 'T', [right]))
    size = len(base[0])
    states, edges, levels = build(base)
    h, key_checks = {}, []
    for d in range(5):
        by_old = {}
        for x in levels[d]:
            state, marks = states[x]
            old = prior.canonical(state, marks, size)
            assert old not in by_old
            by_old[old] = x
        ordered = sorted(by_old)
        digest = hashlib.sha256(repr(ordered).encode()).hexdigest()
        assert digest == witness['endpoint_level_sha256'][d]
        assert len(ordered) == len(witness['h_values_by_level'][d])
        for old, value in zip(ordered, witness['h_values_by_level'][d]):
            h[by_old[old]] = Q(value)
        key_checks.append({'grade': d, 'count': len(ordered), 'old_index_hash_matches': True})
    inherited_rows = all(h[x] == sum(h[y] for _, y in edges[x]) for level in levels[:4] for x in level)

    terminal = levels[5]
    index = {x: i for i, x in enumerate(terminal)}
    adjacency = [[] for _ in terminal]
    ratio_edges = []
    comparisons = join_comparisons = 0
    input_ok = True
    for parent_index, parent in enumerate(levels[3]):
        state, marks = states[parent]
        for c, _ in edges[parent]:
            alternatives = [(a, xa) for a, xa in edges[parent] if prior.independent(a, c)]
            comparisons += comb(len(alternatives), 2)
            join_comparisons += sum(a[1] == b[1] and {a[0], b[0]} == {'Ki', 'F'}
                                    for pos, (a, _) in enumerate(alternatives) for b, _ in alternatives[pos+1:])
            if len(alternatives) < 2:
                continue
            a, xa = alternatives[0]
            ac = key(prior.step(prior.step(state, a), c), marks+(a, c), size)
            ca = key(prior.step(prior.step(state, c), a), marks+(c, a), size)
            assert ac == ca
            u = index[ac]
            for b, xb in alternatives[1:]:
                bc = key(prior.step(prior.step(state, b), c), marks+(b, c), size)
                cb = key(prior.step(prior.step(state, c), b), marks+(c, b), size)
                assert bc == cb
                input_ok &= prior.input_view(state, marks, b) == prior.input_view(prior.step(state, c), marks+(c,), b)
                v = index[bc]
                ratio = h[xb]/h[xa]  # x_v = ratio * x_u
                edge_id = len(ratio_edges)
                ratio_edges.append({'u': u, 'v': v, 'ratio_v_over_u': str(ratio),
                                    'grade3_parent_index': parent_index,
                                    'a': a, 'b': b, 'c': c,
                                    'H_Xa': str(h[xa]), 'H_Xb': str(h[xb])})
                adjacency[u].append((v, ratio, edge_id))
                adjacency[v].append((u, 1/ratio, edge_id))
    print(f'ratio graph: {len(terminal)} unknowns, {len(ratio_edges)} edges, {comparisons} comparisons', flush=True)
    component = [-1]*len(terminal)
    scale = [None]*len(terminal)
    tree_parent = [None]*len(terminal)
    components, bad_edges = [], []
    for seed in range(len(terminal)):
        if component[seed] >= 0:
            continue
        ci = len(components)
        vertices = []
        component[seed], scale[seed] = ci, Q(1)
        queue = deque([seed])
        while queue:
            u = queue.popleft()
            vertices.append(u)
            for v, ratio, edge_id in adjacency[u]:
                if component[v] < 0:
                    component[v], scale[v] = ci, ratio*scale[u]
                    tree_parent[v] = (u, edge_id)
                    queue.append(v)
                elif scale[v] != ratio*scale[u]:
                    bad_edges.append((u, v, ratio, edge_id))
        components.append(vertices)
    print(f'ratio components: {len(components)}; inconsistent directed edges: {len(bad_edges)}', flush=True)

    result = {'status': 'pending exact interpretation',
              'source_sha256': hashlib.sha256(source_bytes).hexdigest(),
              'endpoint_counts': list(map(len, levels)), 'prior_key_crosschecks': key_checks,
              'inherited_rows_exact': inherited_rows, 'input_views_preserved': bool(input_ok),
              'spectator_comparisons': comparisons, 'Ki_F_comparisons': join_comparisons,
              'ratio_edges': len(ratio_edges), 'ratio_components': len(components),
              'inconsistent_directed_edges': len(bad_edges),
              'three_maxima_grade4_parents': sum(len(maxima(states[x][0], size)) == 3 for x in levels[4])}
    core, pivots, contradictions = [], [], []
    if bad_edges:
        u, v, ratio, edge_id = bad_edges[0]
        def root_path(x):
            path = []
            while tree_parent[x] is not None:
                parent, eid = tree_parent[x]
                path.append({'from': parent, 'to': x, 'edge_id': eid,
                             'ratio_to_over_from': str(scale[x]/scale[parent])})
                x = parent
            return list(reversed(path))
        pu, pv = root_path(u), root_path(v)
        used = sorted({e['edge_id'] for e in pu+pv} | {edge_id})
        result['status'] = 'saved four-grade witness has no strictly positive fifth-grade spectator extension'
        result['obstruction'] = {'u': u, 'v': v,
                                 'tree_ratio_v_over_u': str(scale[v]/scale[u]),
                                 'required_ratio_v_over_u': str(ratio),
                                 'loop_multiplier': str(ratio*scale[u]/scale[v]),
                                 'root_to_u': pu, 'root_to_v': pv,
                                 'closing_edge_id': edge_id,
                                 'equations': {str(i): ratio_edges[i] for i in used}}
    else:
        # Each component is one positive free variable. Scale it by its
        # smallest vertex coefficient, so all component coefficients >= 1.
        minima = [min(scale[i] for i in vertices) for vertices in components]
        factors = [scale[i]/minima[component[i]] for i in range(len(terminal))]
        rows = []
        rhs = []
        for x in levels[4]:
            row = defaultdict(Q)
            for _, y in edges[x]:
                i = index[y]
                row[component[i]] += factors[i]
            rows.append(dict(row))
            rhs.append(h[x])
        incidence = defaultdict(list)
        for i, row in enumerate(rows):
            for j in row:
                incidence[j].append(i)
        private = defaultdict(list)
        shared = []
        for j in range(len(components)):
            if len(incidence[j]) == 1:
                private[incidence[j][0]].append(j)
            else:
                shared.append(j)
        core = [i for i in range(len(rows)) if not private[i]]
        outside = [i for i in range(len(rows)) if private[i]]
        core_matrix = sp.Matrix([[sp.Rational(rows[i].get(j, 0)) for j in shared] for i in core])
        core_rhs = sp.Matrix([sp.Rational(rhs[i]) for i in core])
        reduced, pivots = core_matrix.rref()
        contradictions = [(v, (v.T*core_rhs)[0]) for v in core_matrix.T.nullspace()
                          if (v.T*core_rhs)[0] != 0]
        result['reduced_normalization'] = {'rows': len(rows), 'columns': len(components),
                                            'private_columns': sum(map(len, private.values())),
                                            'shared_columns': len(shared), 'core_rows': len(core),
                                            'core_rank': len(pivots),
                                            'core_equations_exactly_consistent': not contradictions}
        normalized_core = [tuple(sp.Rational(v)/core_rhs[i] for v in core_matrix.row(i))
                           for i in range(len(core))]
        result['normalization_core'] = {
            'all_rows_divided_by_old_H_are_identical': len(set(normalized_core)) == 1,
            'core_shared_component_count': sum(any(row[j] for row in normalized_core) for j in range(len(shared))),
            'parents': [{'grade4_index': i, 'old_H': str(rhs[i]),
                         'live_carriers': len(states[levels[4][i]][0][1]),
                         'new_maxima': len(maxima(states[levels[4][i]][0], size)),
                         'operation_types': [a[0] for a in states[levels[4][i]][1]],
                         'enabled_actions': len(edges[levels[4][i]])} for i in core],
            'common_normalized_row': {str(shared[j]): str(v) for j, v in enumerate(normalized_core[0]) if v}
        }
        core_components = [{component[index[y]] for _, y in edges[levels[4][i]]} for i in core]
        result['normalization_core']['every_core_parent_has_one_successor_ratio_component'] = all(len(c) == 1 for c in core_components)
        print(f'normalization core: {len(core)} rows, rank {len(pivots)}, {len(shared)} shared columns', flush=True)
        if contradictions:
            vector, dot = contradictions[0]
            result['status'] = 'saved four-grade witness fails exact normalization compatibility at fifth grade'
            result['core_obstruction'] = {'multipliers': {str(core[i]): str(v) for i, v in enumerate(vector) if v},
                                          'nonzero_rhs': str(dot)}
            lp = None
        else:
            # All variables are measured in units of the smallest old H to
            # keep the strict floor above absolute LP tolerance. Core rows
            # are equalities; private rows only require enough leftover mass.
            shared_index = {j: k for k, j in enumerate(shared)}
            s = len(shared)
            rr, cc, vv = [], [], []
            for i, row in enumerate(rows):
                for j, value in row.items():
                    if j in shared_index:
                        rr.append(i); cc.append(shared_index[j]); vv.append(float(value))
            A = coo_matrix((vv, (rr, cc)), shape=(len(rows), s)).tocsr()
            bscale = min(rhs)
            b = np.array([float(v/bscale) for v in rhs])
            private_sums = np.array([float(sum(rows[i][j] for j in private[i])) for i in outside])
            from scipy.sparse import vstack
            bounds_matrix = vstack([
                hstack([A[outside], private_sums.reshape(-1, 1)]),
                hstack([-eye(s), np.ones((s, 1))])], format='csr')
            lp = linprog(np.r_[np.zeros(s), -1.], A_ub=bounds_matrix,
                         b_ub=np.r_[b[outside], np.zeros(s)],
                         A_eq=hstack([A[core], np.zeros((len(core), 1))], format='csr'),
                         b_eq=b[core], bounds=[(0, None)]*(s+1), method='highs',
                         options={'primal_feasibility_tolerance': 1e-9,
                                  'dual_feasibility_tolerance': 1e-9})
            result['reduced_normalization'].update({'solver_status': int(lp.status), 'message': lp.message})
        if lp is not None and lp.success:
            # Rationalize the shared variables, then correct ONLY the small
            # independent core over Q. Private variables absorb row residuals.
            approximate = [Q(float(x)).limit_denominator(10**10)*bscale for x in lp.x[:-1]]
            residual = core_rhs-core_matrix*sp.Matrix(list(map(sp.Rational, approximate)))
            pivot_matrix = core_matrix[:, list(pivots)]
            correction = list(pivot_matrix.gauss_jordan_solve(residual)[0])
            for k, v in zip(pivots, correction):
                approximate[k] += Q(v)
            z = [Q(0)]*len(components)
            for j, v in zip(shared, approximate):
                z[j] = v
            for i in outside:
                remaining = rhs[i]-sum(value*z[j] for j, value in rows[i].items() if j in shared_index)
                # Equal values for every private component in this row.
                private_value = remaining/sum(rows[i][j] for j in private[i])
                for j in private[i]:
                    z[j] = private_value
            exact = all(sum(value*z[j] for j, value in row.items()) == r for row, r in zip(rows, rhs))
            values = [factors[i]*z[component[i]] for i in range(len(terminal))]
            ratio_ok = all(values[e['v']] == Q(e['ratio_v_over_u'])*values[e['u']] for e in ratio_edges)
            result['reduced_normalization'].update({'exact_rows': exact, 'exact_ratios': ratio_ok,
                                                   'minimum_terminal_value': str(min(values)),
                                                   'numeric_floor_in_original_units': float(lp.x[-1])*float(bscale),
                                                   'max_rational_core_correction': str(max(map(abs, correction), default=0))})
            if exact and ratio_ok and min(values) > 0:
                result['status'] = 'saved four-grade witness extends strictly positively through the three-front fifth grade'
                result['exact_witness'] = {'terminal_index_sha256': hashlib.sha256(repr(terminal).encode()).hexdigest(),
                                           'terminal_H': list(map(str, values))}
                # Validate all original pair comparisons, not only the star
                # generating set used to form the ratio graph.
                full_odds = full_inputs = squares = True
                square_count = 0
                for parent in levels[3]:
                    state, marks = states[parent]
                    for c, _ in edges[parent]:
                        normalized = []
                        for a, xa in edges[parent]:
                            if not prior.independent(a, c):
                                continue
                            ac = key(prior.step(prior.step(state, a), c), marks+(a, c), size)
                            ca = key(prior.step(prior.step(state, c), a), marks+(c, a), size)
                            squares &= ac == ca
                            square_count += 1
                            full_inputs &= prior.input_view(state, marks, a) == prior.input_view(prior.step(state, c), marks+(c,), a)
                            normalized.append(values[index[ac]]/h[xa])
                        full_odds &= len(set(normalized)) <= 1
                join_counts = Counter(a[0] for x in levels[4] for a, _ in edges[x] if a[0] in ('Ki', 'F'))
                # Structural key collision controls at grade five: sample
                # whole marked endpoints against exhaustive label quotients.
                samples = sorted(set(range(0, len(terminal), max(1, len(terminal)//24))))
                slow_keys = [prior.canonical(*states[terminal[i]], size) for i in samples]
                sampled_keys_injective = len(set(slow_keys)) == len(samples)
                result['final_verification'] = {'all_original_odds_exact': bool(full_odds),
                                                 'all_restricted_inputs_preserved': bool(full_inputs),
                                                 'complete_disjoint_endpoints_match': bool(squares),
                                                 'directed_square_comparisons': square_count,
                                                 'positive_new_join_edges': dict(join_counts),
                                                 'grade5_exhaustive_key_samples': len(samples),
                                                 'sampled_slow_keys_distinct': sampled_keys_injective}
                core_predictions = []
                for i in core:
                    parent = levels[4][i]
                    probabilities = [values[index[y]]/h[parent] for _, y in edges[parent]]
                    assert sum(probabilities) == 1
                    coefficients = [factors[index[y]] for _, y in edges[parent]]
                    assert probabilities == [v/sum(coefficients) for v in coefficients]
                    core_predictions.append({'grade4_index': i,
                                             'actions': [a for a, _ in edges[parent]],
                                             'uniquely_fixed_probabilities': list(map(str, probabilities))})
                result['conditional_core_predictions'] = core_predictions
        elif lp is not None:
            result['status'] = 'numerical reduced feasibility failed; no exact obstruction certified'
    result['checks'] = {
        'saved_source_certificate_passes': saved['all_checks_pass'],
        'all_saved_endpoint_index_hashes_match': all(r['old_index_hash_matches'] for r in key_checks),
        'all_inherited_rows_are_exact': inherited_rows,
        'all_ratio_cycles_are_consistent': not bad_edges,
        'core_rows_are_exactly_the_sixteen_three_maxima_parents': len(core) == 16 and all(len(maxima(states[levels[4][i]][0], size)) == 3 for i in core),
        'normalization_core_has_rank_one_and_compatible_rhs': len(pivots) == 1 and not contradictions,
        'normalized_core_rows_are_identical': result.get('normalization_core', {}).get('all_rows_divided_by_old_H_are_identical', False),
        'every_core_exit_probability_is_fixed_by_ratios_and_normalization': result.get('normalization_core', {}).get('every_core_parent_has_one_successor_ratio_component', False) and len(result.get('conditional_core_predictions', [])) == 16,
        'all_fifth_grade_rows_and_ratios_verified_exactly': result.get('reduced_normalization', {}).get('exact_rows', False) and result.get('reduced_normalization', {}).get('exact_ratios', False),
        'all_new_terminal_weights_strictly_positive': Q(result.get('reduced_normalization', {}).get('minimum_terminal_value', '0')) > 0,
        'original_odds_input_and_endpoint_checks_pass': all(result.get('final_verification', {}).get(k, False) for k in ('all_original_odds_exact', 'all_restricted_inputs_preserved', 'complete_disjoint_endpoints_match')),
        'new_Ki_and_F_edges_remain_positive': set(result.get('final_verification', {}).get('positive_new_join_edges', {})) == {'Ki', 'F'},
    }
    result['all_checks_pass'] = bool(all(result['checks'].values()))
    result['scope'] = ['extends only the saved unit-weight incomparable-parent witness',
                       'all prior H values are imported without reoptimization',
                       'normalization rank one is exact for this finite witness, not an all-depth theorem',
                       'prepared boundary and carrier provenance remain marked',
                       'scalar spectator odds do not establish arbitrary-causet Bell causality or operational no-signalling',
                       'no growth law, state selection or geometry prediction is adopted']
    (HERE/'support_three_front_extension_gate.json').write_text(json.dumps(result, indent=2)+'\n')
    print(json.dumps({k: v for k, v in result.items() if k not in ('exact_witness', 'conditional_core_predictions')}, indent=2))
    assert result['all_checks_pass']


if __name__ == '__main__':
    main()
