"""Audit a structural wide-sector lemma on an EXISTING finite witness.

No new horizon, optimization, state repair, or infinite-growth certificate.
The accompanying proof supplies the all-size conditional statement.
"""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations
from pathlib import Path
import hashlib
import json

import sympy as sy
import support_three_front_extension_gate as graph
import support_frontier_rigidity_structure_gate as ratios

prior = graph.prior
HERE = Path(__file__).resolve().parent


def polynomial(a, c, n):
    return 1 + a*n + c*n*(n-1)/2


def main():
    paths = [HERE/'support_connected_spectator_extension_gate.json',
             HERE/'support_frontier_joint_earlier_gate.json']
    raw = [path.read_bytes() for path in paths]
    seed = json.loads(raw[0])['cases']['incomparable_unit']['exact_witness']
    saved = json.loads(raw[1])
    split = prior.step(prior.ONE, prior.pick(prior.ONE, 'S', ['A']))
    left, right = [t for t, _ in split[1]]
    base = prior.step(prior.step(split, prior.pick(split, 'T', [left])),
                      prior.pick(split, 'T', [right]))
    size = len(base[0])
    states, edges, levels = graph.build(base, depth=6)
    loc = {x: (d, i) for d, level in enumerate(levels) for i, x in enumerate(level)}
    h = {}
    for d in range(4):
        ordered = sorted((prior.canonical(*states[x], size), x) for x in levels[d])
        assert hashlib.sha256(repr([k for k, _ in ordered]).encode()).hexdigest() == seed['endpoint_level_sha256'][d]
        h.update((x, Q(v)) for (_, x), v in zip(ordered, seed['h_values_by_level'][d]))
    for d, field in [(4, 'fourth_H'), (5, 'fifth_H'), (6, 'sixth_H')]:
        values = list(map(Q, saved['candidate_test'][field]))
        assert len(values) == len(levels[d])
        h.update(zip(levels[d], values))
    assert min(h.values()) > 0
    assert all(sum(h[y] for _, y in row) == h[x] for x, row in edges.items())
    ratio_count = 0
    for d in range(2, 7):
        terminals, _, links = ratios.ratio_graph(states, edges, levels, d, size)
        assert all(h[terminals[v]]*h[xa] == h[terminals[u]]*h[xb]
                   for u, v, xa, xb in links)
        ratio_count += len(links)
    print('EXISTING PREFIX REVERIFIED', ratio_count, 'RATIO GENERATORS', flush=True)
    children = {p: {a[:2]: y for a, y in row} for p, row in edges.items()}
    width = lambda x: len(states[x][0][1])
    chi = {}
    for level in levels[:5]:
        for x in level:
            if width(x) < 2:
                continue
            a, b = next((a, b) for (a, _), (b, _) in combinations(edges[x], 2)
                        if prior.independent(a, b))
            xa, xb = children[x][a[:2]], children[x][b[:2]]
            xab = children[xa][b[:2]]
            assert xab == children[xb][a[:2]]
            chi[x] = h[x]*h[xab]/(h[xa]*h[xb])

    # Edges used in the induction must have a common endpoint INSIDE W.
    # In particular two F births at width five need not give such an edge.
    diamonds = rows = dropped_double_f = 0
    narrow_control = None
    for level in levels[:4]:
        for x in level:
            if width(x) == 3 and narrow_control is None:
                values = [(a, chi[y]) for a, y in edges[x]]
                if len({v for _, v in values}) > 1:
                    narrow_control = {'parent': loc[x], 'width': 3,
                                      'child_chi': [[a[0], list(a[1]), str(v)] for a, v in values]}
            if width(x) < 4:
                continue
            assert len({chi[y] for _, y in edges[x]}) == 1
            row = [(a, y) for a, y in edges[x] if width(y) >= 4]
            adj = [set() for _ in row]
            for i, j in combinations(range(len(row)), 2):
                a, xa = row[i]; b, xb = row[j]
                if not prior.independent(a, b):
                    continue
                y = children[xa][b[:2]]
                assert y == children[xb][a[:2]]
                if width(y) < 4:
                    assert width(x) == 5 and a[0] == b[0] == 'F'
                    dropped_double_f += 1
                    continue
                adj[i].add(j); adj[j].add(i); diamonds += 1
            seen, todo = {0}, [0]
            while todo:
                for j in adj[todo.pop()] - seen:
                    seen.add(j); todo.append(j)
            assert len(seen) == len(row)
            rows += 1
    assert narrow_control is not None

    cones, comparisons, birth_kinds = [], 0, Counter()
    for d, level in enumerate(levels[:4]):
        for root in level:
            if width(root) < 4:
                continue
            layer, chis, counts = {root}, [], []
            for r in range(5-d):
                vals = {chi[x] for x in layer}
                assert len(vals) == 1
                chis.append(next(iter(vals))); counts.append(len(layer))
                comparisons += len(layer)
                if r < 4-d:
                    nxt = set()
                    for x in layer:
                        for a, y in edges[x]:
                            if width(y) >= 4:
                                nxt.add(y); birth_kinds[a[0]] += 1
                    layer = nxt
            qs = [Q(1)]
            for value in chis:
                qs.append(qs[-1]/value)
            a = qs[1]-1
            c = qs[2]-2*qs[1]+1
            assert all(q == polynomial(a, c, r) for r, q in enumerate(qs))
            cones.append({'root': loc[root], 'width': width(root),
                          'state_counts_by_relative_grade': counts,
                          'chi': list(map(str, chis)), 'q': list(map(str, qs)),
                          'A': str(a), 'C': str(c)})
    assert all(birth_kinds[k] > 0 for k in ('T', 'S', 'Kc', 'Ki', 'F'))

    # Mixed difference on a co-owned pair: Kc at 00, nothing at 10/01,
    # Ki and F at 11. Every other prospective action cancels.
    curvature = []
    for level in levels[:4]:
        for x in level:
            if width(x) < 4:
                continue
            for a, _ in edges[x]:
                if a[0] != 'Kc':
                    continue
                u, v = a[1]
                tu = prior.pick(states[x][0], 'T', [u])
                tv = prior.pick(states[x][0], 'T', [v])
                xu, xv = children[x][tu[:2]], children[x][tv[:2]]
                top = children[xu][tv[:2]]
                assert top == children[xv][tu[:2]]
                assert chi[xu] == chi[xv]
                q1 = 1/chi[x]; q2 = q1/chi[xu]
                qs = {x: Q(1), xu: q1, xv: q1, top: q2}
                pair_terms = {}
                for y in (x, xu, xv, top):
                    terms = [(b[0], qs[y]*h[z]/h[y]) for b, z in edges[y]
                             if b[1] == a[1]]
                    pair_terms[y] = terms
                assert [k for k, _ in pair_terms[x]] == ['Kc']
                assert not pair_terms[xu] and not pair_terms[xv]
                assert [k for k, _ in pair_terms[top]] == ['Ki', 'F']
                c = q2-2*q1+1
                terms = pair_terms[x] + pair_terms[top]
                assert all(v > 0 for _, v in terms)
                assert c == sum(v for _, v in terms) > 0
                curvature.append({'parent': loc[x], 'tokens': list(a[1]),
                                  'C': str(c), 'positive_terms': [[k, str(v)] for k, v in terms]})
    assert curvature

    # Formal normalizer identities, NOT realizations of native action rates.
    a, c, n, k = sy.symbols('A C n k')
    q = lambda r: 1+a*r+c*r*(r-1)/2
    ap, cp = (a+c)/(1+a), c/(1+a)
    assert sy.factor(q(n+1)/q(1) - (1+ap*n+cp*n*(n-1)/2)) == 0
    assert sy.factor(q(k+n)/q(k) - (1+(a+k*c)*n/q(k)+c*n*(n-1)/(2*q(k)))) == 0
    assert sy.factor(q(n+3)-3*q(n+2)+3*q(n+1)-q(n)) == 0
    assert sy.factor(1/(3-3*q(n+1)/q(n+2)+q(n)/q(n+2))-q(n+2)/q(n+3)) == 0
    invariant = lambda aa, cc: (aa/cc-sy.Rational(1, 2))**2-2/cc
    assert sy.factor(invariant(ap, cp)-invariant(a, c)) == 0

    # A positive curvature by itself does not imply q(n)>0 at all n.
    ac, cc = Q(-9, 10), Q(1, 100)
    assert polynomial(ac, cc, 1) > 0 and polynomial(ac, cc, 2) < 0
    output = {
        'result': 'wide-sector necessary normalizer form; no native preservation theorem',
        'sources': [{'path': p.name, 'sha256': hashlib.sha256(b).hexdigest()} for p, b in zip(paths, raw)],
        'existing_prefix': {'endpoint_counts': list(map(len, levels)),
                            'ratio_generators_reverified': ratio_count,
                            'all_harmonic_rows_exact': True, 'all_H_strictly_positive': True,
                            'fixture_is_older_positive_sixth_not_latest_seventh_lookahead': True},
        'wide_diamond_connectivity': {'parents': rows, 'internal_commuting_pairs': diamonds,
                                      'excluded_double_F_pairs': dropped_double_f},
        'wide_radial_cones': cones,
        'radial_state_comparisons': comparisons,
        'wide_cone_actions_by_kind': dict(birth_kinds),
        'coowned_curvature': {'patches': len(curvature), 'examples': curvature[:4],
                              'all_positive_term_identities_exact': True},
        'three_carrier_nonradial_control': narrow_control,
        'positive_curvature_not_sufficient_control': {'A': str(ac), 'C': str(cc),
                                                      'q1': str(polynomial(ac, cc, 1)),
                                                      'q2': str(polynomial(ac, cc, 2))},
        'checks': {'native_wide_internal_diamond_graphs_connected': rows > 0,
                   'all_tested_wide_cones_radial': bool(cones),
                   'all_tested_q_sequences_quadratic': True,
                   'all_five_native_kinds_in_cones': len(birth_kinds) == 5,
                   'coowned_join_identity_strictly_positive': bool(curvature),
                   'symbolic_shift_recurrence_and_discriminant_identities': True,
                   'three_carrier_threshold_not_silently_removed': narrow_control is not None,
                   'no_new_horizon': len(levels) == 7,
                   'sources_unchanged': all(b == p.read_bytes() for p, b in zip(paths, raw))},
        'scope': {'all_depth_native_solution_constructed': False,
                  'normalizer_is_not_an_action_allocation': True,
                  'narrow_excursions_and_reentry_not_solved': True,
                  'no_preferred_state_or_physical_clock_selected': True},
        'script_sha256': hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
    assert all(output['checks'].values())
    (HERE/'support_frontier_wide_sector_gate.json').write_text(json.dumps(output, indent=2)+'\n', encoding='utf-8')
    print('WIDE SECTOR PASS', {'cones': len(cones), 'comparisons': comparisons,
                              'curvature_patches': len(curvature), 'diamond_rows': rows}, flush=True)
    print('EXAMPLE', cones[0], flush=True)
    print('CURVATURE EXAMPLE', curvature[0], flush=True)


if __name__ == '__main__':
    main()
