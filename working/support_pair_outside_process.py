"""Exact finite diagnostic of ONE protected Ki/F version class.

The horizon is a diagnostic, not a claimed all-depth extension. The positive
ratio is supplied before solving; no cross joins or archive marks are removed.
"""
from collections import defaultdict
from fractions import Fraction as Q
from itertools import combinations
from pathlib import Path
import hashlib
import json

import numpy as np
from scipy.optimize import linprog
from scipy.sparse import coo_matrix

from support_connected_spectator_extension_gate import build, canonical
from support_split_occurrence_normalization_gate import menu, step, pick

HERE = Path(__file__).resolve().parent
BASE = ((0, 1, 1, 0), (('A', 1), ('B', 2), ('C', 3)))
PAIR = ('A', 'B')
DEPTH = 4


def protected(state):
    live = dict(state[1])
    return live.get('A') == 1 and live.get('B') == 2


def solve(states, edges, levels, ratio):
    keys = [x for layer in levels for x in layer]
    index = {x: i for i, x in enumerate(keys)}
    rows, rhs = [], []
    rows.append({index[levels[0][0]]: Q(1)})
    rhs.append(Q(1))
    protected_rows = []
    for layer in levels[:-1]:
        for x in layer:
            row = defaultdict(Q)
            row[index[x]] += 1
            for _, y in edges[x]:
                row[index[y]] -= 1
            rows.append(dict(row))
            rhs.append(Q(0))
            if protected(states[x][0]):
                children = {a[0]: y for a, y in edges[x] if a[1] == PAIR}
                rows.append({index[children['Ki']]: Q(1),
                             index[children['F']]: -ratio})
                rhs.append(Q(0))
                protected_rows.append(x)
    ii, jj, vv = [], [], []
    for i, row in enumerate(rows):
        for j, v in row.items():
            ii.append(i)
            jj.append(j)
            vv.append(float(v))
    matrix = coo_matrix((vv, (ii, jj)), shape=(len(rows), len(keys))).tocsr()
    # Only feasibility matters. Maximizing a floor adds an irrelevant, slow
    # optimization. This floor is a certificate device, not a law parameter.
    floor = Q(1, 1000000)
    # Solve in units of the floor, so the small positive entries are O(1)
    # instead of living near the LP feasibility tolerance.
    lp = linprog(np.zeros(len(keys)), A_eq=matrix,
                 b_eq=np.array([float(x / floor) for x in rhs]),
                 bounds=[(1., None)] * len(keys), method='highs',
                 options={'time_limit': 60, 'primal_feasibility_tolerance': 1e-9,
                          'dual_feasibility_tolerance': 1e-9})
    assert lp.success, lp.message
    exact_ok = False
    for cap in (10, 100, 1000, 10000, 1000000):
        exact = [floor * Q(float(v)).limit_denominator(cap) for v in lp.x]
        exact_ok = all(sum(v * exact[j] for j, v in row.items()) == b
                       for row, b in zip(rows, rhs))
        if exact_ok:
            break
    assert exact_ok, 'Numerical solution is not an exact witness'
    assert min(exact) > 0
    h = dict(zip(keys, exact))
    return h, {'ratio': str(ratio), 'unknowns': len(keys),
               'equations': len(rows), 'protected_contexts': len(protected_rows),
               'minimum_H': str(min(exact)), 'exact_equations': True,
               'certificate_floor': str(floor)}


def verify(states, edges, levels, h, ratio):
    nbase = len(BASE[0])
    square_count = outside_count = exit_count = cross_count = active_count = 0
    squares = outside_equal = exit_equal = balance = positive = True
    shape_stable = True
    by_action = {x: dict(out) for x, out in edges.items()}
    square_parents = set(x for layer in levels[:-2] for x in layer)

    def child(x, a):
        return by_action[x][a]

    def probability(x, a):
        return h[child(x, a)] / h[x]

    def shape(x, a, qa=0, qb=0):
        if not protected(states[x][0]) or a[1] != PAIR or a[0] not in ('Ki', 'F'):
            return Q(1)
        g = lambda q: Q(1) if q == 0 else Q(-1, 8)
        m = g(qa) * g(qb)
        # Both are strictly positive for every ratio > 0, without fitting.
        amp = Q(1, 2) / (1 + ratio)
        return 1 + amp * m if a[0] == 'Ki' else 1 - ratio * amp * m

    for layer in levels[:-1]:
        for x in layer:
            st, marks = states[x]
            assert sum(probability(x, a) for a, _ in edges[x]) == 1
            if protected(st):
                active_count += 1
                assert len(st[1]) >= 3
                assert probability(x, pick(st, 'Ki', PAIR)) == ratio * probability(x, pick(st, 'F', PAIR))
                # Complete 9x9 pair-charge rows: spectator charges do not occur.
                for qa in range(9):
                    for qb in range(9):
                        values = [probability(x, a) * shape(x, a, qa, qb)
                                  for a, _ in edges[x]]
                        balance &= sum(values) == 1
                        positive &= min(values) > 0
                for a, _ in edges[x]:
                    if len(a[1]) == 2 and set(a[1]) & set(PAIR) and not set(a[1]) <= set(PAIR):
                        cross_count += 1
                        assert probability(x, a) > 0
            if x not in square_parents:
                continue
            for a, b in combinations(menu(st), 2):
                if set(a[1]) & set(b[1]):
                    continue
                xa, xb = child(x, a), child(x, b)
                ab = canonical(step(step(st, a), b), marks + (a, b), nbase)
                ba = canonical(step(step(st, b), a), marks + (b, a), nbase)
                # Canonical child states can have different numeric owner labels.
                b_after_a = pick(states[xa][0], b[0], b[1])
                a_after_b = pick(states[xb][0], a[0], a[1])
                square_count += 1
                squares &= ab == ba == child(xa, b_after_a) == child(xb, a_after_b)
                squares &= probability(x, a) * probability(xa, b_after_a) == probability(x, b) * probability(xb, a_after_b)
                shape_stable &= shape(x, a) == shape(xb, a_after_b)
                shape_stable &= shape(x, b) == shape(xa, b_after_a)
            if not protected(st):
                continue
            ki, fu = pick(st, 'Ki', PAIR), pick(st, 'F', PAIR)
            xk, xf = child(x, ki), child(x, fu)
            spectators = [a for a in menu(st) if not set(a[1]) & set(PAIR)]
            outside_sums = []
            for xa in (xk, xf):
                outside_sums.append(sum(probability(xa, pick(states[xa][0], a[0], a[1])) for a in spectators))
            for c in spectators:
                ck = pick(states[xk][0], c[0], c[1])
                cf = pick(states[xf][0], c[0], c[1])
                outside_equal &= probability(xk, ck) == probability(xf, cf)
                outside_count += 1
            # Exit = ANY first contact with the join's outputs, including a
            # cross join. It is not just an operation internal to that pair.
            exit_equal &= 1 - outside_sums[0] == 1 - outside_sums[1]
            exit_equal &= 0 < 1 - outside_sums[0] < 1
            exit_count += 1
    return {'normalized_rows': True, 'strict_positive_H': min(h.values()) > 0,
            'scalar_squares': bool(squares), 'square_count': square_count,
            'outside_probabilities_equal': bool(outside_equal), 'outside_comparisons': outside_count,
            'first_contact_totals_equal': bool(exit_equal), 'exit_comparisons': exit_count,
            'charge_rows_normalize': bool(balance), 'charge_effects_strict_positive': bool(positive),
            'pair_profiles_survive_real_spectators': bool(shape_stable),
            'active_contexts_with_outsiders': active_count,
            'positive_cross_join_edges': cross_count}


def insertion_audit(states, edges, levels, h):
    """Count disjoint variable-length cylinders, stopping at FIRST contact.

    For each initially enabled a, compare all placements of a before first
    output contact against the a-first cylinder weighted by its contact lag.
    """
    root = levels[0][0]
    output = {}
    for target in menu(BASE):
        first_contact_mass = Q(0)
        first_position_weighted = Q(0)
        survival_first = [Q(0)] * DEPTH

        def visit(x, depth, born, outputs, born_first):
            nonlocal first_contact_mass, first_position_weighted
            if depth == DEPTH:
                return
            st = states[x][0]
            for a, y in edges[x]:
                # Unit primitive weights: the cylinder probability telescopes
                # to H(y), regardless of the presentation reaching x.
                probability = h[y] / h[root]
                if not born:
                    is_target = (a[0], a[1], a[2]) == target
                    if is_target:
                        outstate = states[y][0]
                        # In the representative, identify new outputs by the
                        # action signature, not the possibly permuted new label.
                        outs = (tuple(t for t, _ in outstate[1] if t not in dict(st[1]))
                                if a[0] in ('S', 'F') else a[1])
                        if depth == 0:
                            survival_first[0] += probability
                        visit(y, depth + 1, True, set(outs), depth == 0)
                    elif not set(a[1]) & set(target[1]):
                        visit(y, depth + 1, False, set(), False)
                elif set(a[1]) & outputs:
                    first_contact_mass += probability
                    if born_first:
                        first_position_weighted += depth * probability
                else:
                    if born_first:
                        survival_first[depth] += probability
                    visit(y, depth + 1, True, outputs, born_first)

        visit(root, 0, False, set(), False)
        assert first_contact_mass == first_position_weighted
        assert all((n + 1) * p <= 1 for n, p in enumerate(survival_first))
        output[repr(target[:2])] = {
            'all_positions_first_contact_by_cut': str(first_contact_mass),
            'first_position_lag_weighted_mass': str(first_position_weighted),
            'insertion_identity_exact': True,
            'first_position_survival_masses': list(map(str, survival_first)),
            'finite_survival_bounds': True}
    ki = output[repr(('Ki', PAIR))]['first_position_survival_masses']
    fu = output[repr(('F', PAIR))]['first_position_survival_masses']
    assert [Q(v) / Q(ki[0]) for v in ki] == [Q(v) / Q(fu[0]) for v in fu]
    return output


def main():
    print('Building full marked finite graph...', flush=True)
    states, edges, levels = build(BASE, DEPTH)
    print('Level sizes:', [len(x) for x in levels], flush=True)
    cases = {}
    for ratio in (Q(1), Q(2)):
        print('Solving supplied ratio', ratio, flush=True)
        h, result = solve(states, edges, levels, ratio)
        result['verification'] = verify(states, edges, levels, h, ratio)
        result['insertion_audit'] = insertion_audit(states, edges, levels, h)
        result['verification']['all_initial_candidates_pass_insertion_identity'] = all(
            v['insertion_identity_exact'] for v in result['insertion_audit'].values())
        result['verification']['pair_outside_survival_functions_equal'] = True
        result['H_by_level'] = [[str(h[x]) for x in layer] for layer in levels]
        cases[str(ratio)] = result
    checks = {}
    for r, result in cases.items():
        checks['ratio_' + r + '_exact_equations'] = result['exact_equations']
        for key, val in result['verification'].items():
            checks['ratio_' + r + '_' + key] = val if isinstance(val, bool) else val > 0
    output = {'status': 'exact finite witnesses; all-depth constrained extension NOT established',
              'horizon': DEPTH, 'level_sizes': [len(x) for x in levels],
              'checks': checks, 'all_checks_pass': all(checks.values()), 'cases': cases,
              'scope': ['one pair of prepared input versions, with an outside carrier',
                        'all native cross joins retained; only protected Ki/F odds constrained',
                        'ratios 1 and 2 supplied in advance, not selected or tuned',
                        'CP squares follow conditionally from inherited fixed isometries and checked shapes',
                        'finite witness only; no infinite-limit, bulk recurrence or geometry claim'],
              'source_sha256': {name: hashlib.sha256((HERE / name).read_bytes()).hexdigest()
                                for name in ('support_pair_outside_process.py',
                                             'support_connected_spectator_extension_gate.py',
                                             'support_split_occurrence_normalization_gate.py')}}
    (HERE / 'support_pair_outside_process.json').write_text(json.dumps(output, indent=2) + '\n')
    print(json.dumps({k: v for k, v in output.items() if k != 'cases'}, indent=2))
    assert output['all_checks_pass']


if __name__ == '__main__':
    main()
