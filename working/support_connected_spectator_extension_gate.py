"""Connected scalar spectator patch and its next-layer extension audit.

Full operation-marked archives are quotiented only by relabeling NEW events.
The prepared old boundary is fixed pointwise. No cross joins are disabled.
"""
from fractions import Fraction as Q
from itertools import combinations, permutations
from collections import defaultdict, Counter
from pathlib import Path
import hashlib
import json

import numpy as np
from scipy.optimize import linprog

from support_grade_active_continuation_gate import ONE
from support_split_occurrence_normalization_gate import menu, step, pick, weight

HERE = Path(__file__).resolve().parent


def canonical(state, marks, base_size):
    """Keep full input provenance and event kinds, with fixed prepared base."""
    past, live = state
    n = len(past)
    variants = []
    for image in permutations(range(base_size, n)):
        rename = tuple(range(base_size))+image
        rows = [None]*len(marks)
        for old, (kind, tokens, owners) in enumerate(marks, base_size):
            rows[rename[old]-base_size] = (kind, tokens, tuple(sorted(rename[u] for u in owners)))
        relations = tuple(sorted((rename[u], rename[v]) for v, p in enumerate(past)
                                 for u in range(n) if p >> u & 1))
        variants.append((relations, tuple(rows), tuple(sorted((t, rename[u]) for t, u in live))))
    return min(variants)


def build(base, depth):
    states, edges, levels = {}, {}, [[] for _ in range(depth+1)]
    size = len(base[0])
    key = canonical(base, (), size)
    states[key] = (base, ())
    levels[0] = [key]
    for d in range(depth):
        next_keys = set()
        for parent in levels[d]:
            state, marks = states[parent]
            out = []
            for action in menu(state):
                nxt, tags = step(state, action), marks+(action,)
                child = canonical(nxt, tags, size)
                states.setdefault(child, (nxt, tags))
                out.append((action, child))
                next_keys.add(child)
            edges[parent] = out
        levels[d+1] = sorted(next_keys)
    return states, edges, levels


def independent(a, b):
    return not set(a[1]) & set(b[1])


def input_view(state, marks, action):
    """Restricted causal archive and the designated live input versions.

    This scalar graph omits edge charge amplitudes; their operator locality
    is inherited, not independently certified by this view.
    """
    past, live = state
    precursor = 0
    for u in action[2]:
        precursor |= past[u] | (1 << u)
    base_size = len(past)-len(marks)
    return (tuple((t, dict(live)[t]) for t in action[1]),
            tuple((v, past[v]) for v in range(len(past)) if precursor >> v & 1),
            tuple((v, mark) for v, mark in enumerate(marks, base_size) if precursor >> v & 1))


def after_two(states, parent, a, c, size):
    state, marks = states[parent]
    return canonical(step(step(state, a), c), marks+(a, c), size)


def equations_at(states, edges, parents, h, size):
    """Linear next-layer equations when the current layer h is fixed."""
    equations = set()
    comparisons = 0
    for parent in parents:
        for c, _ in edges[parent]:
            alternatives = [(a, child) for a, child in edges[parent] if independent(a, c)]
            for (a, xa), (b, xb) in combinations(alternatives, 2):
                ac = after_two(states, parent, a, c, size)
                bc = after_two(states, parent, b, c, size)
                terms = ((ac, h[xb]), (bc, -h[xa]))
                # Canonical scale and sign remove redundant comparisons.
                terms = tuple(sorted(terms))
                leading = terms[0][1]
                equations.add(tuple((k, v/leading) for k, v in terms))
                comparisons += 1
    return sorted(equations), comparisons


def patch(base, weights, first_profile, extension_depth=3):
    states, edges, levels = build(base, extension_depth)
    size = len(base[0])
    root = levels[0][0]
    h = {child: Q(first_profile[a[0]]) for a, child in edges[root]}
    h[root] = sum(weight(a, weights)*h[child] for a, child in edges[root])
    eta = 1/(2*h[root])
    incoming = defaultdict(set)
    for x in levels[1]:
        for _, y in edges[x]:
            incoming[y].add(x)
    consistent = True
    private_min = None
    for a, xa in edges[root]:
        shared = {after_two(states, root, a, c, size): (c, xc)
                  for c, xc in edges[root] if independent(a, c)}
        shared_sum = sum(weight(c, weights)*h[xc] for c, xc in shared.values())
        private_weight = sum(weight(b, weights) for b, y in edges[xa] if y not in shared)
        assert private_weight > 0
        private_value = h[xa]*(1-eta*shared_sum)/private_weight
        private_min = private_value if private_min is None else min(private_min, private_value)
        for b, y in edges[xa]:
            value = eta*h[xa]*h[shared[y][1]] if y in shared else private_value
            consistent &= y not in h or h[y] == value
            h[y] = value
            assert (len(incoming[y]) == 2) if y in shared else (len(incoming[y]) == 1)
    eq, comparisons = equations_at(states, edges, levels[0], h, size)
    rows_exact = all(h[x] == sum(weight(a, weights)*h[y] for a, y in edges[x])
                     for x in levels[0]+levels[1])
    odds_exact = all(sum(v*h[k] for k, v in row) == 0 for row in eq)

    # Controls at the same prepared parent and fixed two-birth terminal cut.
    flat_h = {x: Q(1) for x in levels[2]}
    for x in levels[1]:
        flat_h[x] = sum(weight(a, weights)*flat_h[y] for a, y in edges[x])
    flat_eq, _ = equations_at(states, edges, levels[0], flat_h, size)
    flat_fail = sum(sum(v*flat_h[k] for k, v in row) != 0 for row in flat_eq)

    extensions = []
    for target in range(3, extension_depth+1):
        terminal = levels[target]
        index = {x: i for i, x in enumerate(terminal)}
        rational_rows, rhs = [], []
        for x in levels[target-1]:
            row = defaultdict(Q)
            for a, y in edges[x]:
                row[index[y]] += weight(a, weights)
            rational_rows.append(dict(row))
            rhs.append(h[x])
        odds, count = equations_at(states, edges, levels[target-2], h, size)
        for terms in odds:
            row = defaultdict(Q)
            for k, v in terms:
                row[index[k]] += v
            rational_rows.append(dict(row))
            rhs.append(Q(0))
        A = np.zeros((len(rhs), len(terminal)))
        for i, row in enumerate(rational_rows):
            for j, v in row.items():
                A[i, j] = float(v)
        b = np.array(list(map(float, rhs)))
        # Maximize a shared strict-positivity floor for all terminal values.
        objective = np.r_[np.zeros(len(terminal)), -1.]
        lp = linprog(objective,
                     A_ub=np.c_[-np.eye(len(terminal)), np.ones(len(terminal))],
                     b_ub=np.zeros(len(terminal)),
                     A_eq=np.c_[A, np.zeros(len(rhs))], b_eq=b,
                     bounds=[(0, None)]*(len(terminal)+1), method='highs')
        record = {'terminal_grade': target, 'unknowns': len(terminal),
                  'equations': len(rhs), 'odds_comparisons': count,
                  'solver_status': int(lp.status), 'solver_message': lp.message}
        if lp.success:
            exact = [Q(float(v)).limit_denominator(10**9) for v in lp.x[:-1]]
            exact_ok = all(sum(v*exact[j] for j, v in row.items()) == r
                           for row, r in zip(rational_rows, rhs))
            record.update({'strict_floor_numeric': float(lp.x[-1]),
                           'rational_solution_verified': exact_ok,
                           'minimum_rational_value': str(min(exact)),
                           'numeric_residual': float(np.max(abs(A@lp.x[:-1]-b)))})
            if not exact_ok or min(exact) <= 0:
                extensions.append(record)
                break
            h.update(zip(terminal, exact))
        else:
            # Farkas witness: A^T y >= 0 and b^T y = -1 rules out x >= 0.
            dual = linprog(np.zeros(len(rhs)), A_ub=-A.T,
                           b_ub=np.zeros(len(terminal)), A_eq=b.reshape(1, -1),
                           b_eq=[-1.], bounds=[(None, None)]*len(rhs), method='highs')
            if dual.success:
                y = [Q(float(v)).limit_denominator(10**9) for v in dual.x]
                columns = [sum(row.get(j, 0)*v for row, v in zip(rational_rows, y))
                           for j in range(len(terminal))]
                dot = sum(r*v for r, v in zip(rhs, y))
                record.update({'rational_farkas_verified': min(columns) >= 0 and dot < 0,
                               'farkas_rhs': str(dot), 'farkas_min_column': str(min(columns)),
                               'farkas_nonzero_multipliers': {str(i): str(v) for i, v in enumerate(y) if v}})
            extensions.append(record)
            break
        extensions.append(record)
    # Independently verify the assembled h table, not the solver status.
    verified_depth = max(d for d, level in enumerate(levels) if all(x in h for x in level))
    assembled_rows = all(h[x] == sum(weight(a, weights)*h[y] for a, y in edges[x])
                         for level in levels[:verified_depth] for x in level)
    input_ok = square_ok = odds_ok = probability_ok = response_ok = True
    square_count = spectator_count = join_alternative_count = 0
    join_counts = Counter()
    for d, level in enumerate(levels[:verified_depth]):
        for parent in level:
            state, marks = states[parent]
            for a, child in edges[parent]:
                probability_ok &= weight(a, weights)*h[child]/h[parent] > 0
                if a[0] in ('Ki', 'F'):
                    join_counts[a[0]] += 1
            if d+2 > verified_depth:
                continue
            for (a, xa), (c, xc) in combinations(edges[parent], 2):
                if not independent(a, c):
                    continue
                ac = after_two(states, parent, a, c, size)
                ca = after_two(states, parent, c, a, size)
                square_ok &= ac == ca
                square_ok &= (weight(a, weights)*h[xa]/h[parent])*(weight(c, weights)*h[ac]/h[xa]) == (
                    weight(c, weights)*h[xc]/h[parent])*(weight(a, weights)*h[ca]/h[xc])
                input_ok &= input_view(state, marks, a) == input_view(step(state, c), marks+(c,), a)
                input_ok &= input_view(state, marks, c) == input_view(step(state, a), marks+(a,), c)
                square_count += 1
            odds, count = equations_at(states, edges, [parent], h, size)
            odds_ok &= all(sum(v*h[k] for k, v in row) == 0 for row in odds)
            spectator_count += count
            for c, _ in edges[parent]:
                alternatives = [(a, child) for a, child in edges[parent] if independent(a, c)]
                for (a, xa), (b, xb) in combinations(alternatives, 2):
                    ac = after_two(states, parent, a, c, size)
                    bc = after_two(states, parent, b, c, size)
                    response_ok &= weight(c, weights)*h[ac]/h[xa] == weight(c, weights)*h[bc]/h[xb]
                    join_alternative_count += {a[0], b[0]} == {'Ki', 'F'} and a[1] == b[1]
    # Every future level is indexed by the full canonical endpoint ordering.
    # Save the exact h values so the witness can be verified without trusting LP.
    witness = {'weights': weights,
               'endpoint_level_sha256': [hashlib.sha256(repr(level).encode()).hexdigest()
                                         for level in levels[:verified_depth+1]],
               'h_values_by_level': [[str(h[x]) for x in level] for level in levels[:verified_depth+1]]}
    frontier_maxima = Counter()
    for key in levels[verified_depth]:
        state, _ = states[key]
        past = state[0]
        maxima = sum(not any(p >> v & 1 for p in past) for v in range(size, len(past)))
        frontier_maxima[maxima] += 1
    return {'levels': list(map(len, levels)), 'root_menu': dict(Counter(a[0] for a, _ in edges[root])),
            'two_layer_patch': {'rows_exact': rows_exact, 'odds_exact': odds_exact,
                                'shared_endpoint_consistency': consistent,
                                'strictly_positive': min(h[x] for x in levels[0]+levels[1]+levels[2]) > 0,
                                'eta': str(eta), 'minimum_private_terminal': str(private_min),
                                'odds_comparisons': comparisons,
                                'flat_terminal_odds_failures': flat_fail},
            'extensions': extensions,
            'assembled_verification': {'verified_depth': verified_depth,
                                      'all_rows_exact': assembled_rows,
                                      'all_transition_probabilities_positive': probability_ok,
                                      'restricted_input_views_preserved': input_ok,
                                      'all_independent_squares_exact': square_ok,
                                      'all_spectator_odds_exact': odds_ok,
                                      'spectator_probability_equal_after_local_alternatives': response_ok,
                                      'independent_squares': square_count,
                                      'spectator_comparisons': spectator_count,
                                      'Ki_versus_F_spectator_comparisons': join_alternative_count,
                                      'positive_join_edges': dict(join_counts)},
            'terminal_new_maxima_counts': dict(frontier_maxima),
            'exact_witness': witness}, (states, edges, levels, h)


def main():
    split = step(ONE, pick(ONE, 'S', ['A']))
    left, right = [t for t, _ in split[1]]
    arms = step(step(split, pick(split, 'T', [left])), pick(split, 'T', [right]))
    cases = {}
    for label, base in [('colocated', split), ('incomparable', arms)]:
        for label_w, weights in [('unit', (1, 1, 1, 1, 1)), ('unequal', (2, 3, 5, 7, 11))]:
            depth = 4 if label == 'incomparable' and label_w == 'unit' else 3
            result, _ = patch(base, weights, {k: 1 for k in ('T', 'S', 'Kc', 'Ki', 'F')}, depth)
            cases[label+'_'+label_w] = result
    checks = {
        'all_two_layer_patches_are_strictly_positive_and_consistent': all(
            all(r['two_layer_patch'][k] for k in ('rows_exact', 'odds_exact', 'shared_endpoint_consistency', 'strictly_positive'))
            for r in cases.values()),
        'flat_terminal_control_fails_connected_spectator_odds': all(r['two_layer_patch']['flat_terminal_odds_failures'] > 0 for r in cases.values()),
        'every_extension_has_exact_rational_positive_witness': all(
            e.get('rational_solution_verified', False) and Q(e['minimum_rational_value']) > 0
            for r in cases.values() for e in r['extensions']),
        'assembled_rows_normalize_exactly': all(r['assembled_verification']['all_rows_exact'] for r in cases.values()),
        'assembled_transitions_have_full_finite_support': all(r['assembled_verification']['all_transition_probabilities_positive'] for r in cases.values()),
        'spectators_preserve_restricted_inputs_and_live_versions': all(r['assembled_verification']['restricted_input_views_preserved'] for r in cases.values()),
        'all_independent_squares_have_equal_complete_marked_endpoints_and_probabilities': all(r['assembled_verification']['all_independent_squares_exact'] for r in cases.values()),
        'all_connected_spectator_odds_equal_exactly': all(r['assembled_verification']['all_spectator_odds_exact'] for r in cases.values()),
        'spectator_response_equality_follows_exactly': all(r['assembled_verification']['spectator_probability_equal_after_local_alternatives'] for r in cases.values()),
        'local_retention_versus_fusion_odds_are_tested_with_a_spectator': cases['incomparable_unit']['assembled_verification']['Ki_versus_F_spectator_comparisons'] > 0,
        'both_Ki_and_F_remain_positive_in_every_case': all(set(r['assembled_verification']['positive_join_edges']) == {'Ki', 'F'} for r in cases.values()),
        'incomparable_unit_witness_extends_fixed_earlier_values_to_grade_four': cases['incomparable_unit']['assembled_verification']['verified_depth'] == 4,
        'three_maximal_new_event_contexts_are_reached': cases['incomparable_unit']['terminal_new_maxima_counts'].get(3, 0) > 0,
    }
    sources = ['support_full_archive_isolated_spectator_gate.json', 'support_split_occurrence_normalization_gate.py']
    checks['stored_upstream_isolated_certificate_passes'] = json.loads((HERE/sources[0]).read_text())['all_checks_pass']
    output = {'status': 'connected resource-matched spectator conditions admit exact finite extensions with every native join retained; infinite extension remains open',
              'checks': {k: bool(v) for k, v in checks.items()}, 'all_checks_pass': bool(all(checks.values())),
              'cases': cases,
              'source_sha256': {f: hashlib.sha256((HERE/f).read_bytes()).hexdigest() for f in sources},
              'scope': ['full operation-marked histories with pointwise fixed prepared base',
                        'scalar occurrence probabilities, not a new quantum instrument audit',
                        'two-layer patch analytic; higher-layer feasibility certified by exact rational witnesses',
                        'old continuation values are held fixed during extension; no resetting terminal data',
                        'no all-depth connected law, arbitrary-causet Bell theorem or state selection is claimed']}
    (HERE/'support_connected_spectator_extension_gate.json').write_text(json.dumps(output, indent=2)+'\n')
    print(json.dumps({**output, 'cases': {name: {k: v for k, v in case.items() if k != 'exact_witness'}
                                         for name, case in cases.items()}}, indent=2))
    assert output['all_checks_pass']


if __name__ == '__main__':
    main()
