"""Exact symbolic propagation audit at the existing five-grade horizon.

Grade-three and earlier H are fixed. Every grade-four ratio component gets
an independent positive variable: no boundary is selected or refitted.
"""
from collections import defaultdict, deque, Counter
from fractions import Fraction as Q
from pathlib import Path
import hashlib
import json

import support_frontier_rigidity_structure_gate as prev
prior = prev.prior
graph = prev.prev
HERE = Path(__file__).resolve().parent


def add_exp(a, b, sign=1):
    c = dict(a)
    for j, v in b:
        c[j] = c.get(j, 0) + sign*v
        if not c[j]:
            del c[j]
    return tuple(sorted(c.items()))


def mul(a, b):
    return a[0]*b[0], add_exp(a[1], b[1])


def div(a, b):
    return a[0]/b[0], add_exp(a[1], b[1], -1)


def clean(p):
    return {e: c for e, c in p.items() if c}


def multiply_polynomial(a, b):
    out = defaultdict(Q)
    for ea, ca in a.items():
        for eb, cb in b.items():
            out[add_exp(ea, eb)] += ca*cb
    return clean(out)


def clear_denominator(p):
    lower = defaultdict(int)
    for exponent in p:
        for j, v in exponent:
            lower[j] = min(lower[j], v)
    multiplier = tuple(sorted((j, -v) for j, v in lower.items() if v))
    return {add_exp(e, multiplier): c for e, c in p.items()}, multiplier


def affine_reducers(rows):
    """Exact linear echelon system, preferring sparse/private pivots.

    Rows are polynomials constant + sum coefficient*z_j = 0. Sequential
    substitution into the resulting triangular rules is a linear-ideal test.
    """
    frequency = Counter(j for row in rows for j in row if j != -1)
    order = sorted(frequency, key=lambda j: (frequency[j], -j))
    rank = {j: i for i, j in enumerate(order)}
    echelon, provenance = {}, {}
    for row_index, source in enumerate(rows):
        row = dict(source)
        combination = {row_index: Q(1)}
        while any(j != -1 for j in row):
            pivot = min((j for j in row if j != -1), key=rank.get)
            factor = row[pivot]
            if pivot not in echelon:
                echelon[pivot] = {j: c/factor for j, c in row.items()}
                provenance[pivot] = {i: c/factor for i, c in combination.items()}
                break
            for j, c in echelon[pivot].items():
                row[j] = row.get(j, Q(0))-factor*c
                if not row[j]:
                    del row[j]
            for i, c in provenance[pivot].items():
                combination[i] = combination.get(i, Q(0))-factor*c
                if not combination[i]:
                    del combination[i]
        else:
            assert not row, ('inconsistent earlier normalization', row)
    reducers = [(pivot, {(() if j == -1 else ((j, 1),)): -c
                     for j, c in row.items() if j != pivot})
            for pivot, row in sorted(echelon.items(), key=lambda item: rank[item[0]])]
    return reducers, echelon, provenance


def linear_certificate(polynomial, reducers, echelon, provenance, rows):
    """Return coefficients whose weighted earlier rows equal the numerator.

    The final equality is reconstructed directly from the original rows,
    independently of the polynomial-substitution reduction above.
    """
    original = {}
    for exponent, value in polynomial.items():
        assert exponent == () or (len(exponent) == 1 and exponent[0][1] == 1)
        original[-1 if not exponent else exponent[0][0]] = value
    remaining, combination = dict(original), defaultdict(Q)
    for pivot, _ in reducers:
        factor = remaining.get(pivot, Q(0))
        for j, value in echelon[pivot].items():
            remaining[j] = remaining.get(j, Q(0))-factor*value
        remaining = clean(remaining)
        for i, value in provenance[pivot].items():
            combination[i] += factor*value
    assert not remaining
    reconstructed = defaultdict(Q)
    for i, coefficient in combination.items():
        for j, value in rows[i].items():
            reconstructed[j] += coefficient*value
    assert clean(reconstructed) == original
    return {str(i): str(c) for i, c in combination.items() if c}


def evaluate(monomial, values):
    coefficient, exponent = monomial
    for j, power in exponent:
        coefficient *= values[j]**power
    return coefficient


def polynomial_value(p, values):
    return sum((evaluate((c, e), values) for e, c in p.items()), Q(0))


def reduce_polynomial(p, reducers):
    for pivot, replacement in reducers:
        out = defaultdict(Q)
        powers = {0: {(): Q(1)}, 1: replacement}
        for exponent, coefficient in p.items():
            power = dict(exponent).get(pivot, 0)
            assert power >= 0
            if power not in powers:
                powers[power] = {(): Q(1)}
                for _ in range(power):
                    powers[power] = multiply_polynomial(powers[power], replacement)
            rest = tuple((j, v) for j, v in exponent if j != pivot)
            for e, c in powers[power].items():
                out[add_exp(rest, e)] += coefficient*c
        p = clean(out)
    return p


def symbolic_scales(terminal, links, hmono):
    adj = [[] for _ in terminal]
    for u, v, xa, xb in links:
        r = div(hmono[xb], hmono[xa])
        adj[u].append((v, r)); adj[v].append((u, div((Q(1), ()), r)))
    comp, scale, parts = [-1]*len(terminal), [None]*len(terminal), []
    residuals = Counter()
    for start in range(len(terminal)):
        if comp[start] >= 0:
            continue
        ci = len(parts)
        comp[start], scale[start] = ci, (Q(1), ())
        todo, nodes = deque([start]), []
        while todo:
            u = todo.popleft(); nodes.append(u)
            for v, r in adj[u]:
                want = mul(scale[u], r)
                if comp[v] < 0:
                    comp[v], scale[v] = ci, want
                    todo.append(v)
                elif scale[v] != want:
                    residuals[div(want, scale[v])] += 1
        parts.append(nodes)
    return comp, scale, parts, residuals


def main():
    source = HERE/'support_connected_spectator_extension_gate.json'
    raw = source.read_bytes()
    saved = json.loads(raw)['cases']['incomparable_unit']['exact_witness']
    assert saved['weights'] == [1]*5
    split = prior.step(prior.ONE, prior.pick(prior.ONE, 'S', ['A']))
    a, b = [t for t, _ in split[1]]
    base = prior.step(prior.step(split, prior.pick(split, 'T', [a])), prior.pick(split, 'T', [b]))
    size = len(base[0])
    states, edges, levels = graph.build(base)
    h = {}
    for d in range(5):
        ordered = sorted((prior.canonical(*states[x], size), x) for x in levels[d])
        assert hashlib.sha256(repr([old for old, _ in ordered]).encode()).hexdigest() == saved['endpoint_level_sha256'][d]
        h.update((x, Q(v)) for (_, x), v in zip(ordered, saved['h_values_by_level'][d]))
    assert all(h[parent] == sum(h[child] for _, child in edges[parent])
               for level in levels[:4] for parent in level)
    fourth, i4, l4 = prev.ratio_graph(states, edges, levels, 4, size)
    c4, s4, parts4, bad4 = prev.scales_for(fourth, l4, h)
    assert not bad4
    hm = {x: (s4[i], ((c4[i], 1),)) for i, x in enumerate(fourth)}
    fifth, i5, l5 = prev.ratio_graph(states, edges, levels, 5, size)
    c5, s5, parts5, bad5 = symbolic_scales(fifth, l5, hm)
    assert not bad5
    print('symbolic loop audit', len(parts4), len(parts5), 'distinct residuals', len(bad5), 'directed conflicts', sum(bad5.values()), flush=True)
    for r, count in list(bad5.items())[:5]:
        print('residual', r, count, flush=True)
    incidence = defaultdict(set)
    for pi, parent in enumerate(fourth):
        for _, child in edges[parent]:
            incidence[c5[i5[child]]].add(pi)
    private_rows = {next(iter(rows)) for rows in incidence.values() if len(rows) == 1}
    core = [pi for pi in range(len(fourth)) if pi not in private_rows]
    assert core == [pi for pi, parent in enumerate(fourth)
                    if len(graph.maxima(states[parent][0], size)) >= 3]
    assert len({c5[i5[child]] for pi in core for _, child in edges[fourth[pi]]}) == 1
    rigid_component = c5[i5[edges[fourth[core[0]]][0][1]]]
    affected_outside = sorted(incidence[rigid_component]-set(core))
    normalized = []
    for pi in core:
        parent = fourth[pi]
        row = defaultdict(Q)
        assert len({c5[i5[child]] for _, child in edges[parent]}) == 1
        for _, child in edges[parent]:
            coefficient, exponents = div(s5[i5[child]], hm[parent])
            row[exponents] += coefficient
        normalized.append(dict(row))
    differences = []
    for row in normalized[1:]:
        diff = dict(row)
        for exponents, coefficient in normalized[0].items():
            diff[exponents] = diff.get(exponents, Q(0))-coefficient
            if not diff[exponents]:
                del diff[exponents]
        differences.append(diff)
    print('core', len(core), 'normalized terms', [len(p) for p in normalized], flush=True)
    print('difference terms', [len(p) for p in differences], flush=True)
    earlier_rows = []
    for parent in levels[3]:
        row = defaultdict(Q)
        row[-1] = -h[parent]
        for _, child in edges[parent]:
            i = i4[child]
            row[c4[i]] += s4[i]
        earlier_rows.append(dict(row))
    reducers, echelon, provenance = affine_reducers(earlier_rows)
    normal_tests = []
    for diff in differences:
        numerator, denominator = clear_denominator(diff)
        reduced = reduce_polynomial(numerator, reducers)
        assert not reduced
        certificate = linear_certificate(numerator, reducers, echelon, provenance, earlier_rows)
        normal_tests.append({'numerator_terms': len(numerator),
                             'degree': max((sum(v for _, v in e) for e in numerator), default=0),
                             'denominator_exponents': denominator,
                             'remainder_terms': len(reduced),
                             'earlier_row_combination': certificate})
        print('normalization reduction:', len(numerator), 'terms;', len(certificate), 'earlier rows;', len(reduced), 'remainder terms', flush=True)

    # Check all pairwise comparisons, not only the star generators.
    from itertools import combinations
    pair_count = 0
    for parent in levels[3]:
        state, marks = states[parent]
        for c, _ in edges[parent]:
            candidates = [(a, x) for a, x in edges[parent] if prior.independent(a, c)]
            for (a, xa), (b, xb) in combinations(candidates, 2):
                ac = graph.key(prior.step(prior.step(state, a), c), marks+(a, c), size)
                bc = graph.key(prior.step(prior.step(state, b), c), marks+(b, c), size)
                u, v = i5[ac], i5[bc]
                assert c5[u] == c5[v]
                assert div(s5[v], s5[u]) == div(hm[xb], hm[xa])
                pair_count += 1

    # Prior odds alone do not imply shared-parent normalization: every old
    # component can be positive while the older harmonic equations fail.
    arbitrary = [Q(j+1) for j in range(len(parts4))]
    arbitrary_rows = [polynomial_value(row, arbitrary) for row in normalized]
    harmonic_violations = sum(sum(value*(Q(1) if j == -1 else arbitrary[j])
                                  for j, value in row.items()) != 0 for row in earlier_rows)
    assert harmonic_violations > 0 and len(set(arbitrary_rows)) > 1
    # With the old odds removed, fifth-level loop cancellation is not an
    # identity. This control is explicitly NOT a valid prior boundary.
    unconstrained = {x: (Q(1), ((i, 1),)) for i, x in enumerate(fourth)}
    _, _, _, unconstrained_bad = symbolic_scales(fifth, l5, unconstrained)
    assert unconstrained_bad

    # Re-evaluate both previously certified boundaries without modifying
    # their source artifacts; the second boundary is not fitted here.
    alt_path = HERE/'support_frontier_rigidity_structure_gate.json'
    alt_raw = alt_path.read_bytes()
    alt = json.loads(alt_raw)['alternate_fifth_grade_completion']
    h_alt = dict(h)
    for i, value in zip(alt['changed_grade4_indices'], alt['changed_H_values']):
        h_alt[fourth[i]] = Q(value)
    evaluations = []
    for label, values in [('original', h), ('previous_alternate', h_alt)]:
        z = [values[fourth[part[0]]]/s4[part[0]] for part in parts4]
        assert all(evaluate(hm[x], z) == values[x] for x in fourth)
        assert all(sum(v*(Q(1) if j == -1 else z[j]) for j, v in row.items()) == 0 for row in earlier_rows)
        core_values = [polynomial_value(row, z) for row in normalized]
        assert len(set(core_values)) == 1 and min(core_values) > 0
        numerical_comp, numerical_scale, _, conflicts = prev.scales_for(fifth, l5, values)
        assert not conflicts and numerical_comp == c5
        assert all(evaluate(m, z) == v for m, v in zip(s5, numerical_scale))
        evaluations.append({'boundary': label, 'common_normalized_core_coefficient': str(core_values[0]),
                            'all_symbolic_scales_match_exact_numeric_scales': True})
    result = {'source_sha256': hashlib.sha256(raw).hexdigest(),
              'level_counts': list(map(len, levels)),
              'grade4_components': len(parts4), 'grade5_components': len(parts5),
              'prior_normalization_rank': len(reducers),
              'relative_open_positive_boundary_dimension': len(parts4)-len(reducers),
              'remaining_budget_problem': {
                  'rigid_component': rigid_component,
                  'outside_parents_meeting_rigid_component': affected_outside,
                  'free_shared_components': sum(len(rows) > 1 for rows in incidence.values())-1,
                  'private_components': sum(len(rows) == 1 for rows in incidence.values()),
                  'universal_strict_budget_positivity_tested': False},
              'core_parent_indices': core, 'normalization_identity_tests': normal_tests,
              'alternate_source_sha256': hashlib.sha256(alt_raw).hexdigest(),
              'script_sha256': hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
              'terminal_index_sha256': hashlib.sha256(repr(fifth).encode()).hexdigest(),
              'ratio_generators': len(l5), 'all_pair_comparisons_verified': pair_count,
              'controls': {'without_old_odds_directed_symbolic_conflicts': sum(unconstrained_bad.values()),
                           'old_odds_only_harmonic_violations': harmonic_violations,
                           'old_odds_only_distinct_core_coefficients': len(set(arbitrary_rows))},
              'saved_boundary_evaluations': evaluations,
              'checks': {'prior_hashes_and_harmonic_rows': True,
                         'symbolic_loops_zero_for_all_old_ratio_component_values': not bad5,
                         'all_pairwise_spectator_comparisons_symbolic': pair_count == 51918,
                         'core_exactly_three_maximal_fronts': len(core) == 16,
                         'all_core_parents_share_one_component': True,
                         'all_normalization_remainders_zero': all(t['remainder_terms'] == 0 for t in normal_tests),
                         'normalization_certificates_reconstructed_from_original_rows': True,
                         'old_odds_removed_control_fails_loops': bool(unconstrained_bad),
                         'old_harmonic_removed_control_fails_normalization': len(set(arbitrary_rows)) > 1,
                         'two_saved_boundaries_match_symbolic_predictions': len(evaluations) == 2},
              'symbolic_ratio_residuals': [{'coefficient': str(r[0]), 'exponents': r[1], 'directed_count': n} for r, n in bad5.items()]}
    assert all(result['checks'].values())
    (HERE/'support_frontier_integrability_gate.json').write_text(json.dumps(result, indent=2)+'\n', encoding='utf-8')
    print(json.dumps({'checks': result['checks'], 'free_dimension': len(parts4)-len(reducers), 'controls': result['controls']}, indent=2), flush=True)


if __name__ == '__main__':
    main()
