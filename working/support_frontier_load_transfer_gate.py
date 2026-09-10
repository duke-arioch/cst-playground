"""Deletion-transfer loads and bounded-degree extension tests, exact through six.

No new horizon, optimizer, or proposed physical allocation rule.
"""
from collections import Counter, defaultdict
from fractions import Fraction as Q
from itertools import combinations
from pathlib import Path
import hashlib
import json

import support_frontier_overlap_normal_form_gate as overlap

budget, graph, prior, ratios = overlap.budget, overlap.graph, overlap.prior, overlap.ratios
HERE = Path(__file__).resolve().parent


def evaluate(form, values):
    return sum((v * values[i] for i, v in form.items()), Q(0))


def pack(form):
    return [[i, str(c)] for i, c in sorted(form.items()) if c]


def compile_layer(states, edges, levels, children, n, h, size):
    """Return linear transferred-load forms in H at grade n-1.

    Multiple maximal deletions are checked at the witness; the proof gives
    equality on the entire earlier spectator-compatible affine slice.
    """
    bases = [x for x in levels[n-2] if len(states[x][0][1]) >= 2]
    ib = {x: i for i, x in enumerate(bases)}
    cube_edges = set()
    if n >= 3:
        for z in levels[n-3]:
            acts = [a for a, y in edges[z]]
            for triple in combinations(acts, 3):
                if all(prior.independent(a, b) for a, b in combinations(triple, 2)):
                    successors = [children[z][a[:2]] for a in triple]
                    cube_edges.update(tuple(sorted((ib[x], ib[y]))) for x, y in combinations(successors, 2))
    parts = overlap.components(len(bases), cube_edges)
    component = {bases[i]: c for c, part in enumerate(parts) for i in part}
    # A shared endpoint, a parent, and a legal deletion witness for that edge.
    tags, transfers = {}, {}
    deletion_checks = 0
    for x in bases:
        for (a, xa), (b, xb) in combinations(edges[x], 2):
            if not prior.independent(a, b):
                continue
            y = children[xa][b[:2]]
            assert y == children[xb][a[:2]]
            assert y not in tags or tags[y] == component[x]
            tags[y] = component[x]
            for p, other in [(xa, xb), (xb, xa)]:
                key = (p, y)
                if key in transfers:
                    oldx, oldother = transfers[key]
                    assert h[oldother] / h[oldx] == h[other] / h[x]
                    deletion_checks += 1
                else:
                    transfers[key] = (x, other)
    ip = {x: i for i, x in enumerate(levels[n-1])}
    values = [h[x] for x in levels[n-1]]
    forms, core, outside, shared_counts = {}, {}, [], Counter()
    maxima_counts = {}
    for pi, p in enumerate(levels[n-1]):
        row = defaultdict(lambda: defaultdict(Q))
        private = 0
        for a, y in edges[p]:
            if y not in tags:
                private += 1
                assert len(graph.maxima(states[y][0], size)) == 1
                continue
            x, other = transfers[p, y]
            row[tags[y]][ip[other]] += 1 / h[x]
        forms[pi] = {c: dict(form) for c, form in row.items()}
        m = len(graph.maxima(states[p][0], size))
        maxima_counts[pi] = m
        assert bool(private) == (m <= 2)
        # Every shared edge is indexed by deleting an untouched old maximum.
        assert len(row) <= m
        if private:
            assert len(row) <= 2
            outside.append(pi)
            shared_counts[len(row)] += 1
        else:
            assert len(row) == 1
            c = next(iter(row))
            core[pi] = c
    representatives = {}
    for pi, c in core.items():
        representatives.setdefault(c, pi)
    loads = {c: evaluate(forms[pi][c], values) for c, pi in representatives.items()}
    assert all(evaluate(forms[pi][c], values) == loads[c] for pi, c in core.items())
    forced_counts = Counter()
    margins = {}
    quadratic_control = None
    # Compare with the full original next-layer ratio reduction independently.
    terminal, it, links = ratios.ratio_graph(states, edges, levels, n, size)
    oldcomp, scale, oldparts, conflicts = ratios.scales_for(terminal, links, h)
    assert not conflicts
    original_amplitudes = {}
    for pi in core:
        p = levels[n-1][pi]
        cs = {oldcomp[it[y]] for a, y in edges[p]}
        assert len(cs) == 1
        c = next(iter(cs))
        demanded = h[p] / sum(scale[it[y]] for a, y in edges[p])
        assert c not in original_amplitudes or original_amplitudes[c] == demanded
        original_amplitudes[c] = demanded
    for pi in outside:
        active = sorted(set(forms[pi]) & set(loads))
        forced_counts[len(active)] += 1
        used = {c: evaluate(forms[pi][c], values) for c in active}
        margin = 1 - sum((used[c] / loads[c] for c in active), Q(0))
        margins[pi] = margin
        assert margin > 0
        p = levels[n-1][pi]
        original = 1 - sum((scale[it[y]] * original_amplitudes[oldcomp[it[y]]]
                            for a, y in edges[p] if oldcomp[it[y]] in original_amplitudes), Q(0)) / h[p]
        assert original == margin
        if len(active) == 2:
            c, d = active
            numerator = loads[c]*loads[d] - used[c]*loads[d] - used[d]*loads[c]
            assert numerator / (loads[c]*loads[d]) == margin
            if quadratic_control is None:
                quadratic_control = {'parent': pi, 'components': active,
                                     'loads': [str(loads[c]), str(loads[d])],
                                     'transferred_sums': [str(used[c]), str(used[d])],
                                     'numerator': str(numerator), 'residual_fraction': str(margin)}
    summary = {'terminal_grade': n, 'parent_rows': len(values), 'core_rows': len(core),
               'shared_components': len(parts), 'forced_components': len(loads),
               'outside_rows_by_shared_component_count': dict(sorted(shared_counts.items())),
               'outside_rows_by_forced_component_count': dict(sorted(forced_counts.items())),
               'core_loads': [{'component': c, 'representative_parent': representatives[c],
                               'load': str(v), 'forced_chi': str(1/v)} for c, v in sorted(loads.items())],
               'multiple_deletion_checks': deletion_checks,
               'minimum_residual_fraction': str(min(margins.values())),
               'two_forced_component_control': quadratic_control,
               'all_loads_and_budgets_match_original_ratio_graph': True}
    return {'summary': summary, 'forms': forms, 'core': core, 'outside': outside,
            'representatives': representatives, 'loads': loads, 'values': values}


def main():
    data = budget.setup()
    states, edges, levels = graph.build(data['base'], depth=6)
    assert levels[:6] == data['levels']
    source = HERE/'support_frontier_joint_earlier_gate.json'
    raw = source.read_bytes()
    saved = json.loads(raw)
    h = dict(data['h'])
    for grade, field in [(4, 'fourth_H'), (5, 'fifth_H'), (6, 'sixth_H')]:
        h.update(zip(levels[grade], map(Q, saved['candidate_test'][field])))
    links = {n: ratios.ratio_graph(states, edges, levels, n, data['size'])[2] for n in range(2, 7)}
    overlap.passport.verify(h, edges, levels, links, 6)
    children = {p: {a[:2]: y for a, y in row} for p, row in edges.items()}
    assert all(len(children[p]) == len(row) for p, row in edges.items())
    summaries = []
    for n in range(2, 7):
        layer = compile_layer(states, edges, levels, children, n, h, data['size'])
        summaries.append(layer['summary'])
        print('TRANSFER', layer['summary'], flush=True)
    # Same H4, two positive normalized H5s; one has failed sixth budgets.
    oldvalues = list(map(Q, saved['pre_fifth_reallocation_candidate']['fifth_H']))
    oldh = dict(h)
    oldh.update(zip(levels[5], oldvalues))
    overlap.passport.verify(oldh, edges, levels, links, 5)
    newvalues = layer['values']
    forms, loads = layer['forms'], layer['loads']
    oldloads = {c: evaluate(forms[pi][c], oldvalues) for c, pi in layer['representatives'].items()}
    # Test rather than assume the tempting fixed-load simplification.
    fixed_loads = oldloads == loads
    assert all(evaluate(forms[pi][c], oldvalues) == oldloads[c] for pi, c in layer['core'].items())
    worst = Q(0)
    limiting = None
    failed = []
    for pi in layer['outside']:
        active = sorted(set(forms[pi]) & set(loads))
        assert len(active) <= 1  # Finite census fact, not the all-size bound.
        if not active:
            continue
        c = active[0]
        loadform = forms[layer['representatives'][c]][c]
        numerator = {j: loadform.get(j, Q(0))-forms[pi][c].get(j, Q(0))
                     for j in set(loadform) | set(forms[pi][c])}
        s0, s1 = evaluate(numerator, oldvalues), evaluate(numerator, newvalues)
        assert s1 > 0
        if s0 <= 0:
            failed.append(pi)
            crossing = -s0/(s1-s0)
            if crossing >= worst:
                worst = crossing
                limiting = {'parent': pi, 'initial_budget_numerator': str(s0), 'final_budget_numerator': str(s1),
                            'initial_residual_fraction': str(s0/oldloads[c]),
                            'final_residual_fraction': str(s1/loads[c]),
                            'forced_components': active,
                            'linear_budget_numerator': pack(numerator)}
    assert failed and Q(0) < worst < Q(1)
    sample_t = (worst+1)/2
    sample = [(1-sample_t)*a+sample_t*b for a, b in zip(oldvalues, newvalues)]
    sampleh = dict(h)
    sampleh.update(zip(levels[5], sample))
    overlap.passport.verify(sampleh, edges, levels, links, 5)
    sampleloads = {c: evaluate(forms[pi][c], sample) for c, pi in layer['representatives'].items()}
    assert all(evaluate(forms[pi][c], sample) == sampleloads[c] for pi, c in layer['core'].items())
    assert all(1-sum((evaluate(form, sample)/sampleloads[c] for c, form in forms[pi].items() if c in loads), Q(0)) > 0
               for pi in layer['outside'])
    # Exact tight boundary: the limiting row has zero remaining private mass.
    boundary = [(1-worst)*a+worst*b for a, b in zip(oldvalues, newvalues)]
    assert evaluate(dict((i, Q(c)) for i, c in limiting['linear_budget_numerator']), boundary) == 0
    result = {'source_sha256': hashlib.sha256(raw).hexdigest(), 'layers': summaries,
              'allocation_segment_control': {'same_H_through_grade': 4, 'both_fifth_prefixes_verified': True,
                                     'core_loads_identical_at_both_endpoints': fixed_loads,
                                     'initial_core_loads': {str(c): str(v) for c, v in oldloads.items()},
                                     'final_core_loads': {str(c): str(v) for c, v in loads.items()},
                                     'initial_failed_sixth_budgets': len(failed),
                                     'parameterization': 'H5(t)=(1-t)*pre_reallocation+t*final',
                                     'strictly_extendable_part_of_segment': {'lower_exclusive': str(worst), 'upper_inclusive': '1'},
                                     'limiting_row': limiting, 'interior_test_t': str(sample_t),
                                     'interior_positive_prefix_and_extension_criterion_verified': True,
                                     'boundary_has_exactly_zero_limiting_residual': True},
              'checks': {'all_source_witness_equations_reverified': True,
                         'all_shared_transfers_are_linear_in_last_layer': True,
                         'deletion_choices_agree_at_saved_witness': True,
                         'outside_rows_touch_at_most_two_shared_components': True,
                         'budgets_equal_independent_original_graph_computation': True,
                         'all_core_load_equalities_exact': True,
                         'line_preserves_core_agreement_but_not_all_budgets': True,
                         'fixed_load_shortcut_tested_not_assumed': True,
                         'no_seventh_grade': len(levels) == 7,
                         'source_unchanged': raw == source.read_bytes()},
              'script_sha256': hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
    assert all(result['checks'].values())
    (HERE/'support_frontier_load_transfer_gate.json').write_text(json.dumps(result, indent=2)+'\n', encoding='utf-8')
    print('ALLOCATION SEGMENT CONTROL', result['allocation_segment_control'], flush=True)


if __name__ == '__main__':
    main()
