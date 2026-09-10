"""A deterministic positive extension rule and its next-stage closure test.

Diagnostic only: half of each uncommitted row budget is reserved. Component
coordinates are normalized by minimum endpoint weight, not traversal roots.
No LP or earlier-boundary refitting is used.
"""
from collections import defaultdict
from fractions import Fraction as Q
from pathlib import Path
import hashlib
import json

import support_frontier_positive_budget_gate as budget
alg, prev, graph = budget.alg, budget.prev, budget.graph
HERE = Path(__file__).resolve().parent


def extend(states, edges, levels, grade, size, h, reserve=Q(1, 2)):
    assert 0 < reserve < 1
    terminal, index, links = prev.ratio_graph(states, edges, levels, grade, size)
    component, scales, parts, conflicts = prev.scales_for(terminal, links, h)
    summary = {'grade': grade, 'terminal_count': len(terminal), 'ratio_generators': len(links),
               'ratio_components': len(parts), 'ratio_conflicts': conflicts}
    if conflicts:
        return None, dict(summary, status='ratio_inconsistent')
    minima = [min(scales[i] for i in part) for part in parts]
    factor = [s/minima[component[i]] for i, s in enumerate(scales)]
    rows, incidence = [], defaultdict(set)
    for pi, parent in enumerate(levels[grade-1]):
        row = defaultdict(Q)
        for _, child in edges[parent]:
            i = index[child]
            row[component[i]] += factor[i]
        rows.append(dict(row))
        for ci in row:
            incidence[ci].add(pi)
    private = defaultdict(list)
    for ci, parents in incidence.items():
        if len(parents) == 1:
            private[next(iter(parents))].append(ci)
    core = [pi for pi in range(len(rows)) if not private[pi]]
    assert core == [pi for pi, p in enumerate(levels[grade-1])
                    if len(graph.maxima(states[p][0], size)) >= 3]
    fixed, fixed_by, clashes = {}, {}, []
    for pi in core:
        row = rows[pi]
        assert len(row) == 1, 'Structural connectivity must hold for every core row.'
        ci, coefficient = next(iter(row.items()))
        demanded = h[levels[grade-1][pi]]/coefficient
        if ci in fixed and fixed[ci] != demanded:
            clashes.append({'parents': [fixed_by[ci], pi],
                            'demands': [str(fixed[ci]), str(demanded)]})
        else:
            fixed[ci] = demanded; fixed_by.setdefault(ci, pi)
    summary.update(core_rows=len(core), fixed_components=len(fixed),
                   private_components=sum(map(len, private.values())), core_clashes=clashes)
    if clashes:
        return None, dict(summary, status='core_inconsistent')
    outside = [pi for pi in range(len(rows)) if private[pi]]
    residual = {pi: h[levels[grade-1][pi]]-sum(v*fixed[ci] for ci, v in rows[pi].items() if ci in fixed)
                for pi in outside}
    failures = [pi for pi in outside if residual[pi] <= 0]
    summary.update(minimum_budget_fraction=str(min(residual[pi]/h[levels[grade-1][pi]] for pi in outside)),
                   nonpositive_budget_rows=len(failures))
    if failures:
        pi = min(failures, key=lambda i: residual[i]/h[levels[grade-1][i]])
        parent = levels[grade-1][pi]
        state, marks = states[parent]
        return None, dict(summary, status='budget_failure', witness={
            'parent_index': pi, 'parent_H': str(h[parent]), 'remaining_H': str(residual[pi]),
            'forced_probability_mass': str(1-residual[pi]/h[parent]),
            'parent_marks': marks, 'live_entries': state[1],
            'fixed_component_demands': [{'component': ci, 'core_parent_index': fixed_by[ci],
                                        'amplitude': str(fixed[ci]), 'row_coefficient': str(rows[pi][ci])}
                                       for ci in rows[pi] if ci in fixed]})
    free_shared = [ci for ci in incidence if len(incidence[ci]) > 1 and ci not in fixed]
    free_set = set(free_shared)
    shared_sums = {pi: sum(v for ci, v in rows[pi].items() if ci in free_set) for pi in outside}
    epsilon = min(((1-reserve)*residual[pi]/s for pi, s in shared_sums.items() if s), default=Q(1))
    z = dict(fixed)
    z.update({ci: epsilon for ci in free_shared})
    margins = []
    for pi in outside:
        remain = residual[pi]-shared_sums[pi]*epsilon
        assert remain >= reserve*residual[pi] > 0
        margins.append(remain/residual[pi])
        amplitude = remain/sum(rows[pi][ci] for ci in private[pi])
        z.update({ci: amplitude for ci in private[pi]})
    values = {x: factor[i]*z[component[i]] for i, x in enumerate(terminal)}
    assert min(values.values()) > 0
    assert all(sum(values[x] for _, x in edges[p]) == h[p] for p in levels[grade-1])
    assert all(values[terminal[v]]*h[xa] == values[terminal[u]]*h[xb] for u, v, xa, xb in links)
    summary.update(status='positive_extension', free_shared_components=len(free_shared),
                   epsilon=str(epsilon), minimum_private_fraction_of_residual=str(min(margins)),
                   minimum_terminal_H=str(min(values.values())),
                   all_rows_and_ratio_generators_exact=True,
                   terminal_index_sha256=hashlib.sha256(repr(terminal).encode()).hexdigest())
    return values, summary


def main():
    data = budget.setup()
    states, edges, levels = data['states'], data['edges'], data['levels']
    h5, first = extend(states, edges, levels, 5, data['size'], data['h'])
    assert h5 is not None
    print('FIRST CONSTRUCTIVE STEP', first, flush=True)
    extended_h = dict(data['h']); extended_h.update(h5)
    # Exactly one forward-closure challenge, without changing reserve or H.
    states6, edges6, levels6 = graph.build(data['base'], depth=6)
    assert levels6[:6] == levels
    h6, second = extend(states6, edges6, levels6, 6, data['size'], extended_h)
    print('NEXT-STAGE CLOSURE TEST', second, flush=True)
    out = {'source_sha256': hashlib.sha256(data['raw']).hexdigest(),
           'reserve_fraction': '1/2', 'fifth_grade': first, 'sixth_grade': second,
           'fifth_grade_H': [str(h5[x]) for x in levels[5]],
           'script_sha256': hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
    if second['status'] == 'core_inconsistent':
        out['symbolic_origin_audit'] = symbolic_origin(states6, edges6, levels6, data['size'], data['h'], second['core_clashes'][0]['parents'])
        out['previous_fifth_witness_control'] = old_witness_control(states6, edges6, levels6, data['size'], data['h'], second['core_clashes'][0]['parents'])
    if h6 is not None:
        out['sixth_grade_H'] = [str(h6[x]) for x in levels6[6]]
    out['checks'] = {
        'optimizer_free_positive_fifth_extension': first['status'] == 'positive_extension',
        'half_of_each_residual_reserved': Q(first['minimum_private_fraction_of_residual']) >= Q(1,2),
        'earlier_endpoint_levels_unchanged': levels6[:6] == levels,
        'sixth_ratio_loops_consistent': second['ratio_conflicts'] == 0,
        'sixth_core_conflict_exhibited': second['status'] == 'core_inconsistent',
        'symbolic_sixth_loops_vanish_over_all_fifth_ratio_variables': out['symbolic_origin_audit']['sixth_symbolic_loop_residuals'] == 0,
        'constant_nonzero_obstruction': out['symbolic_origin_audit']['reduced_numerator'] == [['-1/297792', ()]],
        'seven_row_identity_reconstructed': out['symbolic_origin_audit']['identity_reconstructed_from_original_rows'],
        'previous_fifth_witness_independent_numeric_control': out['previous_fifth_witness_control']['same_sixth_core_incompatibility'],
        'saved_fourth_boundary_file_unchanged': data['source'].read_bytes() == data['raw'],
    }
    assert all(out['checks'].values())
    (HERE/'support_frontier_reserved_slack_gate.json').write_text(json.dumps(out, indent=2)+'\n', encoding='utf-8')


def symbolic_origin(states, edges, levels, size, h, parents):
    """Is the clash adjustable by changing the entire fifth-grade boundary?"""
    terminal5, i5, links5 = prev.ratio_graph(states, edges, levels, 5, size)
    c5, s5, parts5, bad5 = prev.scales_for(terminal5, links5, h)
    assert not bad5
    hm = {x: (s5[i], ((c5[i], 1),)) for i, x in enumerate(terminal5)}
    terminal6, i6, links6 = prev.ratio_graph(states, edges, levels, 6, size)
    c6, s6, parts6, bad6 = alg.symbolic_scales(terminal6, links6, hm)
    print('SYMBOLIC SIXTH LOOP RESIDUALS', len(bad6), flush=True)
    assert not bad6
    norms = []
    for pi in parents:
        p = terminal5[pi]
        assert len({c6[i6[x]] for _, x in edges[p]}) == 1
        row = defaultdict(Q)
        for _, x in edges[p]:
            v, exponent = alg.div(s6[i6[x]], hm[p])
            row[exponent] += v
        norms.append(dict(row))
    assert len({c6[i6[x]] for pi in parents for _, x in edges[terminal5[pi]]}) == 1
    difference = defaultdict(Q, norms[0])
    for exp, v in norms[1].items():
        difference[exp] -= v
    numerator, denominator = alg.clear_denominator(alg.clean(difference))
    old_rows = []
    for p in levels[4]:
        row = defaultdict(Q); row[-1] = -h[p]
        for _, x in edges[p]:
            row[c5[i5[x]]] += s5[i5[x]]
        old_rows.append(dict(row))
    reducers, echelon, provenance = alg.affine_reducers(old_rows)
    reduced = alg.reduce_polynomial(numerator, reducers)
    assert reduced == {(): Q(-1, 297792)}
    to_reconstruct = defaultdict(Q, numerator)
    for exp, v in reduced.items():
        to_reconstruct[exp] -= v
    proof = alg.linear_certificate(alg.clean(to_reconstruct), reducers, echelon, provenance, old_rows)
    print('SYMBOLIC CORE CLASH', 'raw terms', len(numerator), 'degree', max(sum(v for _,v in exp) for exp in numerator),
          'old normalization rank', len(reducers), 'reduced', reduced, flush=True)
    return {'parents': parents, 'fifth_ratio_components': len(parts5), 'sixth_ratio_components': len(parts6),
            'sixth_symbolic_loop_residuals': len(bad6), 'fifth_normalization_rank': len(reducers),
            'fifth_boundary_affine_dimension': len(parts5)-len(reducers),
            'fifth_index_sha256': hashlib.sha256(repr(terminal5).encode()).hexdigest(),
            'sixth_index_sha256': hashlib.sha256(repr(terminal6).encode()).hexdigest(),
            'earlier_row_combination_for_numerator_minus_constant': proof,
            'identity_reconstructed_from_original_rows': True,
            'all_positive_fifth_boundaries_over_saved_fourth_table_excluded': True,
            'parent_contexts': [{'index': pi, 'marks': states[terminal5[pi]][1],
                                 'maximal_new_events': graph.maxima(states[terminal5[pi]][0], size),
                                 'action_count': len(edges[terminal5[pi]])} for pi in parents],
            'denominator': denominator,
            'numerator': [[str(v), exp] for exp, v in numerator.items()],
            'reduced_numerator': [[str(v), exp] for exp, v in reduced.items()]}


def old_witness_control(states, edges, levels, size, h, parents):
    source = HERE/'support_three_front_extension_gate.json'
    raw = source.read_bytes()
    saved = json.loads(raw)['exact_witness']
    assert saved['terminal_index_sha256'] == hashlib.sha256(repr(levels[5]).encode()).hexdigest()
    old = dict(h); old.update(zip(levels[5], map(Q, saved['terminal_H'])))
    assert min(old.values()) > 0
    assert all(old[p] == sum(old[x] for _, x in edges[p]) for level in levels[:5] for p in level)
    _, _, links5 = prev.ratio_graph(states, edges, levels, 5, size)
    assert all(old[levels[5][v]]*old[xa] == old[levels[5][u]]*old[xb] for u,v,xa,xb in links5)
    terminal, index, links = prev.ratio_graph(states, edges, levels, 6, size)
    comp, scales, _, bad = prev.scales_for(terminal, links, old)
    assert not bad
    assert len({comp[index[x]] for pi in parents for _,x in edges[levels[5][pi]]}) == 1
    demands = [old[levels[5][pi]]/sum(scales[index[x]] for _,x in edges[levels[5][pi]]) for pi in parents]
    assert demands[0] != demands[1]
    print('PREVIOUS EXACT FIFTH WITNESS ALSO FAILS THE SAME CORE PAIR', list(map(str, demands)), flush=True)
    return {'source_sha256': hashlib.sha256(raw).hexdigest(),
            'all_old_rows_and_ratio_generators_exact': True,
            'sixth_ratio_conflicts': bad, 'core_pair': parents, 'root_scale_demands': list(map(str, demands)),
            'demand_ratio': str(demands[0]/demands[1]), 'same_sixth_core_incompatibility': True}


if __name__ == '__main__':
    main()
