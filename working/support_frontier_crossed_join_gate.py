"""Finite symbolic obstruction to the derived wide-sector rate contract.

Construct 21 named parent contexts, not a new full horizon. Integer row
combination + native spectator identifications gives a positive sum = 0.
No LP, fitted probabilities, selected state, or modified native menu.
"""
from collections import Counter, defaultdict
from fractions import Fraction as Q
from itertools import combinations
from math import comb
from pathlib import Path
import hashlib
import json

import support_three_front_extension_gate as graph

prior = graph.prior
HERE = Path(__file__).resolve().parent


def signature(state, marks, action, size):
    sig = [('base', i) for i in range(size)]
    for kind, tokens, owners in marks:
        sig.append(('event', kind, tokens, tuple(sorted(sig[u] for u in owners))))
    return action[0], tuple((t, sig[u]) for t, u in zip(action[1], action[2]))


def main():
    split = prior.step(prior.ONE, prior.pick(prior.ONE, 'S', ['A']))
    l, r = [t for t, _ in split[1]]
    base = prior.step(prior.step(split, prior.pick(split, 'T', [l])),
                      prior.pick(split, 'T', [r]))
    size = len(base[0])
    state, marks = base, ()
    a = prior.pick(state, 'S', [l])
    left_owner = len(state[0]); state = prior.step(state, a); marks += (a,)
    left = tuple(t for t, u in state[1] if u == left_owner)
    a = prior.pick(state, 'S', [r])
    right_owner = len(state[0]); state = prior.step(state, a); marks += (a,)
    right = tuple(t for t, u in state[1] if u == right_owner)
    entrance = (state, marks)
    assert len(left) == len(right) == 2 and len(state[1]) == 4

    states, names = {}, defaultdict(list)

    def add(st, ms, name):
        key = graph.key(st, ms, size)
        states.setdefault(key, (st, ms))
        names[key].append(name)
        return key

    def append(st, ms, kind, tokens):
        act = prior.pick(st, kind, sorted(tokens))
        return prior.step(st, act), ms+(act,)

    grid = {}
    for i in range(3):
        for j in range(3):
            st, ms = entrance
            for _ in range(i):
                st, ms = append(st, ms, 'Kc', left)
            for _ in range(j):
                st, ms = append(st, ms, 'Kc', right)
            grid[i, j] = add(st, ms, f'grid_{i}_{j}')

    caps = []
    for corner in ((0, 0), (2, 2)):
        p = grid[corner]; st, ms = states[p]
        for matching in range(2):
            aa = tuple(sorted((left[0], right[matching])))
            bb = tuple(sorted((left[1], right[1-matching])))
            sa, ma = append(st, ms, 'Ki', aa)
            sb, mb = append(st, ms, 'Ki', bb)
            sab, mab = append(sa, ma, 'Ki', bb)
            sba, mba = append(sb, mb, 'Ki', aa)
            assert graph.key(sab, mab, size) == graph.key(sba, mba, size)
            tag = f'cap_{corner[0]}_{corner[1]}_{matching}'
            xa = add(sa, ma, tag+'_a'); xb = add(sb, mb, tag+'_b')
            top = add(sab, mab, tag+'_ab')
            caps.append({'base': p, 'a': xa, 'b': xb, 'top': top,
                         'group_a': aa, 'group_b': bb, 'matching': matching,
                         'corner': corner})
    assert len(states) == 21
    assert all(len(st[1]) == 4 for st, _ in states.values())
    keys = list(states); index = {p: i for i, p in enumerate(keys)}
    grade = {p: len(states[p][1])-2 for p in keys}
    menus = {p: prior.menu(states[p][0]) for p in keys}
    nodes = [(p, a) for p in keys for a in menus[p]]
    node_id = {(p, a[:2]): i for i, (p, a) in enumerate(nodes)}
    parent = list(range(len(nodes)))

    def root(i):
        while parent[i] != i:
            parent[i] = parent[parent[i]]; i = parent[i]
        return i

    def union(i, j):
        i, j = root(i), root(j)
        if i != j:
            parent[max(i, j)] = min(i, j)

    spectator_edges, native_edges = [], []
    for p in keys:
        st, ms = states[p]
        for a in menus[p]:
            nxt = prior.step(st, a)
            child = graph.key(nxt, ms+(a,), size)
            if child not in states:
                continue
            native_edges.append([index[p], index[child], a[0], list(a[1])])
            for b in menus[p]:
                if not prior.independent(a, b):
                    continue
                new_b = prior.pick(states[child][0], b[0], b[1])
                assert signature(st, ms, b, size) == signature(*states[child], new_b, size)
                i, j = node_id[p, b[:2]], node_id[child, new_b[:2]]
                union(i, j); spectator_edges.append((i, j))
    comp = [root(i) for i in range(len(nodes))]
    rows = {p: Counter(comp[node_id[p, a[:2]]] for a in menus[p]) for p in keys}

    def cross(p, aa, bb):
        terms = Counter()
        for u in aa:
            for v in bb:
                acts = [a for a in menus[p] if a[1] == tuple(sorted((u, v)))]
                assert [a[0] for a in acts] == ['Ki', 'F']
                for a in acts:
                    terms[comp[node_id[p, a[:2]]]] += 1
        return terms

    def internal(p):
        terms = Counter()
        for pair in (left, right):
            a = prior.pick(states[p][0], 'Kc', pair)
            terms[comp[node_id[p, a[:2]]]] += 1
        return terms

    def add_form(out, source, scale=1):
        for key, value in source.items():
            out[key] += scale*value

    def clean(form):
        return {i: c for i, c in form.items() if c}

    # Grid: Q00+Q22-Q20-Q02 = D00+D22-D20-D02 = 4C.
    grid_form, grid_expected = defaultdict(int), defaultdict(int)
    for ij, sign in [((0, 0), 1), ((2, 2), 1), ((2, 0), -1), ((0, 2), -1)]:
        add_form(grid_form, rows[grid[ij]], sign)
        add_form(grid_expected, cross(grid[ij], left, right), sign)
    assert clean(grid_form) == clean(grid_expected)

    cap_certificates = []
    row_weights = Counter()
    for cap in caps:
        p, xa, xb, top = [cap[k] for k in ('base', 'a', 'b', 'top')]
        aa, bb = cap['group_a'], cap['group_b']
        for middle in (xa, xb):
            assert not any(a[1] == tuple(sorted((u, v)))
                           for u in aa for v in bb for a in menus[middle])
        actual, expected = defaultdict(int), defaultdict(int)
        for state_key, sign in [(top, 1), (xa, -1), (xb, -1), (p, 1)]:
            add_form(actual, rows[state_key], sign)
            row_weights[state_key] += sign
        # At 00 cross-pairs include two Kc and two incomparable pairs.
        old = Counter()
        for u in aa:
            for v in bb:
                pair = tuple(sorted((u, v)))
                for act in menus[p]:
                    if act[1] == pair:
                        old[comp[node_id[p, act[:2]]]] += 1
        new = cross(top, aa, bb)
        add_form(expected, old); add_form(expected, new)
        assert clean(actual) == clean(expected)
        cap_certificates.append({'base': index[p], 'a': index[xa], 'b': index[xb],
                                  'top': index[top], 'old_cross': sorted(old.items()),
                                  'new_cross': sorted(new.items()),
                                  'mixed_comparable_pair_actions': 0})
    for ij, sign in [((0, 0), -1), ((2, 2), -1), ((2, 0), 1), ((0, 2), 1)]:
        row_weights[grid[ij]] += sign

    residual, expected = defaultdict(int), defaultdict(int)
    for p, c in row_weights.items():
        add_form(residual, rows[p], c)
    for ij in ((2, 0), (0, 2)):
        add_form(expected, cross(grid[ij], left, right))
    for ij in ((0, 0), (2, 2)):
        add_form(expected, internal(grid[ij]), 2)
    for cap in caps:
        add_form(expected, cross(cap['top'], cap['group_a'], cap['group_b']))
    residual = clean(residual)
    assert residual == clean(expected)
    assert residual and all(v > 0 for v in residual.values())
    polynomial_balance = [sum(c*basis(grade[p]) for p, c in row_weights.items())
                          for basis in (lambda n: 1, lambda n: n, lambda n: comb(n, 2))]
    assert polynomial_balance == [0, 0, 0]
    grade_weights = defaultdict(int)
    for p, c in row_weights.items():
        grade_weights[grade[p]] += c

    # Controls: normalization alone has positive solutions; no independent
    # action-context variables may be identified without the spectator rule.
    q = lambda n: Q(1+n+comb(n, 2))
    uniform = {i: q(grade[p])/len(menus[p]) for i, (p, a) in enumerate(nodes)}
    assert all(sum(uniform[node_id[p, a[:2]]] for a in menus[p]) == q(grade[p]) for p in keys)
    failures = sum(uniform[i] != uniform[j] for i, j in spectator_edges)
    assert failures > 0
    unquotiented = {node_id[p, a[:2]]: c for p, c in row_weights.items() if c for a in menus[p]}
    assert min(unquotiented.values()) < 0 < max(unquotiented.values())
    exponential_balance = sum(c*2**grade[p] for p, c in row_weights.items())
    assert exponential_balance != 0

    result = {
        'result': 'strictly positive wide-sector native rate realization is impossible',
        'construction': {'parents': len(states), 'action_nodes': len(nodes),
                          'spectator_identifications': len(spectator_edges),
                          'rate_classes': len(set(comp)),
                          'all_parent_widths': [4],
                          'relative_parent_grade_max': max(grade.values()),
                          'entrance_grade_above_prepared_boundary': 2,
                          'native_H_horizon_sufficient_for_the_derived_quadratic': 9,
                          'no_full_horizon_enumerated': True},
        'parents': [{'id': index[p], 'names': names[p], 'relative_grade': grade[p],
                     'marks': states[p][1], 'menu': menus[p]} for p in keys],
        'native_edges': native_edges,
        'action_nodes': [{'id': i, 'parent': index[p], 'action': a, 'class': comp[i]}
                         for i, (p, a) in enumerate(nodes)],
        'spectator_edges': spectator_edges,
        'grid_cross_terms': {f'{i}_{j}': sorted(cross(grid[i, j], left, right).items())
                             for i, j in ((0, 0), (2, 0), (0, 2), (2, 2))},
        'crossed_cap_identities': cap_certificates,
        'row_combination': [[index[p], c] for p, c in row_weights.items() if c],
        'row_combination_by_grade': sorted(clean(grade_weights).items()),
        'polynomial_rhs_coefficients_constant_linear_quadratic': polynomial_balance,
        'positive_zero_sum': {'terms': sorted(residual.items()),
                              'distinct_rate_classes': len(residual),
                              'total_integer_coefficient': sum(residual.values()),
                              'minimum_coefficient': min(residual.values()),
                              'identity': 'D20+D02+2 I00+2 I22+E00+E22 = 0'},
        'controls': {'uniform_positive_normalized_rows_exist_without_spectator_rule': True,
                      'uniform_row_spectator_failures': failures,
                      'without_spectator_quotient_combination_has_both_signs': True,
                      'nonquadratic_2_power_n_rhs': exponential_balance,
                      'nonquadratic_control_is_not_an_escape_from_the_native_theorem': True},
        'checks': {'all_selected_contexts_native_and_wide': True,
                   'four_crossed_diamonds_commute_as_full_marked_archives': True,
                   'all_spectator_edges_preserve_input_version_provenance': True,
                   'grid_cancellation_exact': True,
                   'all_crossed_cap_cancellations_exact': True,
                   'all_three_normalizer_coefficients_cancel': True,
                   'remaining_rate_combination_is_nonempty_and_strictly_positive': True},
        'scope': {'conditional_on_derived_wide_normalizer_lemma': True,
                  'full_support_scalar_native_contract_excluded': True,
                  'not_a_no_go_for_CST_or_decorations_or_quantum_growth': True,
                  'zero_support_requires_separate_odds_definition': True,
                  'no_model_assumption_changed': True},
        'script_sha256': hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
    (HERE/'support_frontier_crossed_join_gate.json').write_text(json.dumps(result, indent=2)+'\n', encoding='utf-8')
    print('EXACT POSITIVE-ZERO CERTIFICATE', result['construction'], flush=True)
    print('POSITIVE TERMS', result['positive_zero_sum'], flush=True)
    print('CONTROLS', result['controls'], flush=True)


if __name__ == '__main__':
    main()
