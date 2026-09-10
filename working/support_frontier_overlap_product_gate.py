"""Core-overlap products and narrow budgets, exact fixed-horizon audit."""
from collections import Counter, defaultdict
from fractions import Fraction as Q
from itertools import combinations
from pathlib import Path
import hashlib
import json

import support_frontier_quadratic_cube_gate as cube
import support_frontier_load_transfer_gate as transfer

budget, graph, prior, ratios = cube.budget, cube.graph, cube.prior, cube.ratios
HERE = Path(__file__).resolve().parent


def product_network(groups):
    """Classify positive solutions of core product equalities alone.

    Input groups contain (coordinate, rational coefficient). Older harmonic
    equations and outside budgets are deliberately not solved here.
    """
    adjacency = defaultdict(list)
    for entries in groups:
        for j, a in entries:
            adjacency[j]
        nonzero = [(j, a) for j, a in entries if a]
        if not nonzero:
            continue
        if len(nonzero) != len(entries):
            return {'consistent': False, 'reason': 'zero_nonzero_product'}
        j, a = entries[0]
        for k, b in entries[1:]:
            ratio = a/b
            if ratio <= 0:
                return {'consistent': False, 'reason': 'opposite_sign_products'}
            adjacency[j].append((k, ratio))
            adjacency[k].append((j, 1/ratio))
    scales, components = {}, 0
    for root in adjacency:
        if root in scales:
            continue
        components += 1
        scales[root] = Q(1)
        pending = [root]
        while pending:
            j = pending.pop()
            for k, ratio in adjacency[j]:
                required = scales[j]*ratio
                if k in scales:
                    if scales[k] != required:
                        return {'consistent': False, 'reason': 'multiplicative_cycle_or_self_loop'}
                else:
                    scales[k] = required
                    pending.append(k)
    return {'consistent': True, 'involved_coordinates': len(scales),
            'free_positive_scales_for_core_subsystem': components,
            'relative_scales': {str(j): str(v) for j, v in scales.items()}}


def coefficient(p, chosen, states, children, base, size, h):
    """d_P uses only data strictly below P. Audit the three-max cube identity."""
    state, marks = states[p]
    bit = {v: i for i, v in enumerate(chosen)}
    vertices, menus = {}, {}
    for mask in range(8):
        s, tags = base, ()
        for v, a in enumerate(marks, size):
            if v in bit and not (mask >> bit[v] & 1):
                continue
            actual = prior.pick(s, a[0], a[1])
            s = prior.step(s, actual)
            tags += (actual,)
        x = graph.key(s, tags, size)
        assert x in states
        vertices[mask] = x
        s, tags = states[x]
        sig = cube.signatures(s, tags, size)
        menus[mask] = {(a[0], tuple((t, sig[u]) for t, u in zip(a[1], a[2]))): a for a in prior.menu(s)}
    assert vertices[7] == p
    at = lambda mask: h[vertices[mask]]
    alpha = at(0)*at(3)/(at(1)*at(2))
    k = at(1)/(at(3)*at(5))
    assert k == at(2)/(at(3)*at(6)) == at(4)/(at(5)*at(6))
    assert alpha == at(0)*at(5)/(at(1)*at(4)) == at(0)*at(6)/(at(2)*at(4))
    d = (3-alpha)*k
    direct = Q(0)
    for key in menus[7]:
        values = []
        for mask in (3, 5, 6):
            if key in menus[mask]:
                x = vertices[mask]
                values.append(h[children[x][menus[mask][key][:2]]]/h[x])
        assert values and len(set(values)) == 1
        direct += values[0]
    assert direct == 3-d*h[p] > 0
    return d, alpha, k, direct


def audit_layer(n, states, edges, levels, children, base, size, h):
    current, ic, lc = ratios.ratio_graph(states, edges, levels, n-1, size)
    comp0, scale0, parts0, conflicts = ratios.scales_for(current, lc, h)
    assert not conflicts
    future, it, lt = ratios.ratio_graph(states, edges, levels, n, size)
    comp1, scale1, parts1, conflicts = ratios.scales_for(future, lt, h)
    assert not conflicts
    groups = defaultdict(list)
    coefficients = {}
    for pi, p in enumerate(current):
        maxima = graph.maxima(states[p][0], size)
        if len(maxima) < 3:
            continue
        found = [coefficient(p, chosen, states, children, base, size, h) for chosen in combinations(maxima, 3)]
        assert len({v[0] for v in found}) == 1
        d, alpha, k, load = found[0]
        coefficients[pi] = d
        cs = {comp1[it[y]] for a, y in edges[p]}
        assert len(cs) == 1
        c = next(iter(cs))
        old = comp0[pi]
        z = h[p]/scale0[pi]
        a = d*scale0[pi]
        assert a*z == 3-load
        groups[c].append({'parent': pi, 'prior_component': old,
                          'coefficient_d': str(d), 'chi0': str(alpha), 'k': str(k),
                          'coordinate_coefficient_a': str(a), 'coordinate_z': str(z),
                          'overlap_product': str(a*z), 'load': str(load)})
    summaries = []
    for c, rows in sorted(groups.items()):
        variables = defaultdict(set)
        for r in rows:
            variables[r['prior_component']].add(r['coordinate_coefficient_a'])
        failures = {str(j): sorted(values) for j, values in variables.items() if len(values) > 1}
        products = sorted({r['overlap_product'] for r in rows})
        summaries.append({'next_component': c, 'core_rows': len(rows),
                          'prior_components': sorted(variables), 'prior_component_count': len(variables),
                          'repeated_coordinate_coefficient_conflicts': failures,
                          'distinct_products': products, 'compatible_at_supplied_prefix': len(products) == 1,
                          'coefficient_signs': dict(Counter('zero' if Q(r['coordinate_coefficient_a']) == 0 else
                                                          'positive' if Q(r['coordinate_coefficient_a']) > 0 else 'negative'
                                                          for r in rows))})
    network = product_network([[(r['prior_component'], Q(r['coordinate_coefficient_a'])) for r in rows]
                               for rows in groups.values()])
    return {'n': n, 'groups': dict(groups), 'summaries': summaries, 'coefficients': coefficients,
            'core_product_network': network}


def main():
    controls = {
        'consistent_cycle': [[(0,Q(2)),(1,Q(1))],[(1,Q(3)),(2,Q(1))],[(2,Q(1)),(0,Q(6))]],
        'inconsistent_cycle': [[(0,Q(2)),(1,Q(1))],[(1,Q(3)),(2,Q(1))],[(2,Q(1)),(0,Q(7))]],
        'negative_consistent': [[(0,Q(-2)),(1,Q(-1))]],
        'opposite_signs': [[(0,Q(1)),(1,Q(-1))]],
        'all_zero': [[(0,Q(0)),(1,Q(0))]],
        'mixed_zero': [[(0,Q(0)),(1,Q(1))]],
        'self_conflict': [[(0,Q(2)),(0,Q(3))]],
    }
    network_controls = {name: product_network(groups) for name, groups in controls.items()}
    assert {name for name, result in network_controls.items() if result['consistent']} == {
        'consistent_cycle', 'negative_consistent', 'all_zero'}
    data = budget.setup()
    states, edges, levels = graph.build(data['base'], depth=6)
    source = HERE/'support_frontier_joint_earlier_gate.json'
    raw = source.read_bytes()
    saved = json.loads(raw)
    h = dict(data['h'])
    for grade, field in [(4, 'fourth_H'), (5, 'fifth_H'), (6, 'sixth_H')]:
        h.update(zip(levels[grade], map(Q, saved['candidate_test'][field])))
    links = {n: ratios.ratio_graph(states, edges, levels, n, data['size'])[2] for n in range(2, 7)}
    cube.overlap.passport.verify(h, edges, levels, links, 6)
    children = {p: {a[:2]: y for a, y in row} for p, row in edges.items()}
    audits = []
    for n in (5, 6):
        audit = audit_layer(n, states, edges, levels, children, data['base'], data['size'], h)
        assert all(s['compatible_at_supplied_prefix'] for s in audit['summaries'])
        assert audit['core_product_network']['consistent']
        audits.append(audit)
        print('PRODUCT GROUPS', n, audit['summaries'], flush=True)
    # Four removable maxima: all four choices of three must yield the same d.
    four_count = 0
    four_example = None
    for pi, p in enumerate(levels[6]):
        maxima = graph.maxima(states[p][0], data['size'])
        if len(maxima) != 4:
            continue
        values = [coefficient(p, chosen, states, children, data['base'], data['size'], h)
                  for chosen in combinations(maxima, 3)]
        assert len({v[0] for v in values}) == 1
        four_count += 1
        if four_example is None:
            four_example = {'parent': pi, 'd': str(values[0][0]), 'load': str(values[0][3]),
                            'choices_of_three': len(values)}
    assert four_count == 80
    # Old fixture: repeat the entire core census, without assuming it passes.
    oldsource = HERE/'support_three_front_extension_gate.json'
    oldraw = oldsource.read_bytes()
    oldsaved = json.loads(oldraw)['exact_witness']
    assert oldsaved['terminal_index_sha256'] == hashlib.sha256(repr(levels[5]).encode()).hexdigest()
    oldh = dict(data['h'])
    oldh.update(zip(levels[5], map(Q, oldsaved['terminal_H'])))
    cube.overlap.passport.verify(oldh, edges, levels, links, 5)
    old = audit_layer(6, states, edges, levels, children, data['base'], data['size'], oldh)
    oldpair = [r for rows in old['groups'].values() for r in rows if r['parent'] in (311, 12578)]
    assert len(oldpair) == 2 and len({r['prior_component'] for r in oldpair}) == 1
    assert len({r['coordinate_coefficient_a'] for r in oldpair}) == 2
    assert not old['core_product_network']['consistent']
    print('OLD PRODUCT GROUPS', old['summaries'], flush=True)
    # On the saved fixed-H4 line, d is fixed but the shared product can move.
    preh = dict(h)
    preh.update(zip(levels[5], map(Q, saved['pre_fifth_reallocation_candidate']['fifth_H'])))
    cube.overlap.passport.verify(preh, edges, levels, links, 5)
    pre = audit_layer(6, states, edges, levels, children, data['base'], data['size'], preh)
    assert pre['coefficients'] == audits[-1]['coefficients']
    assert all(s['compatible_at_supplied_prefix'] for s in pre['summaries'])
    # Reuse the independently compiled transferred sums to verify narrow gates.
    layer = transfer.compile_layer(states, edges, levels, children, 6, h, data['size'])
    budget_results = []
    for label, table in [('pre_reallocation', preh), ('final', h)]:
        vals = [table[p] for p in levels[5]]
        loads = {c: transfer.evaluate(layer['forms'][pi][c], vals) for c, pi in layer['representatives'].items()}
        defects = {c: 3-load for c, load in loads.items()}
        bad = 0
        minimum = None
        for pi in layer['outside']:
            active = set(layer['forms'][pi]) & set(loads)
            assert len(active) <= 1
            if not active:
                continue
            c = next(iter(active))
            S = transfer.evaluate(layer['forms'][pi][c], vals)
            margin = 3-defects[c]-S
            assert margin/loads[c] == 1-S/loads[c]
            bad += margin <= 0
            minimum = margin if minimum is None else min(minimum, margin)
        budget_results.append({'allocation': label, 'core_products_agree': True,
                               'failed_narrow_budgets': bad, 'minimum_budget_numerator': str(minimum),
                               'overlap_products_in_square_component_convention': {str(c): str(v) for c, v in defects.items()}})
    assert [r['failed_narrow_budgets'] for r in budget_results] == [24, 0]
    result = {'source_sha256': hashlib.sha256(raw).hexdigest(),
              'negative_control_source_sha256': hashlib.sha256(oldraw).hexdigest(),
              'positive_layer_groups': [{'target_grade': a['n'], 'groups': a['summaries'],
                                        'core_product_network': a['core_product_network']} for a in audits],
              'old_layer_groups': old['summaries'], 'old_core_product_network': old['core_product_network'],
              'old_same_coordinate_obstruction': oldpair, 'abstract_network_controls_not_native_witnesses': network_controls,
              'four_maximum_triple_choice_control': {'parents': four_count, 'triple_choices_checked': 4*four_count,
                                                    'example': four_example},
              'same_older_prefix_budget_control': budget_results,
              'checks': {'all_saved_prefix_equations_reverified': True,
                         'every_core_load_equals_three_minus_d_times_own_H': True,
                         'd_uses_only_older_cube_vertices': True,
                         'all_four_maximum_triple_choices_agree': True,
                         'old_conflict_is_same_positive_coordinate_with_unequal_coefficients': True,
                         'fixed_older_prefix_keeps_d_fixed_under_reallocation': True,
                         'agreement_alone_does_not_ensure_narrow_budgets': True,
                         'positive_product_network_checks_signs_zeros_and_cycles': True,
                         'no_seventh_grade': len(levels) == 7,
                         'sources_unchanged': raw == source.read_bytes() and oldraw == oldsource.read_bytes()},
              'script_sha256': hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
    assert all(result['checks'].values())
    (HERE/'support_frontier_overlap_product_gate.json').write_text(json.dumps(result, indent=2)+'\n', encoding='utf-8')
    print('BUDGET CONTROLS', budget_results, flush=True)
    print('OLD PAIR', oldpair, flush=True)


if __name__ == '__main__':
    main()
