"""Exact quadratic normalization on maximal-deletion cubes; no grade seven."""
from collections import Counter, defaultdict
from fractions import Fraction as Q
from itertools import combinations
from math import comb
from pathlib import Path
import hashlib
import json

import support_frontier_overlap_normal_form_gate as overlap

budget, graph, prior, ratios = overlap.budget, overlap.graph, overlap.prior, overlap.ratios
HERE = Path(__file__).resolve().parent


def signatures(state, marks, size):
    sig = [('base', i) for i in range(size)]
    for kind, tokens, owners in marks:
        sig.append(('event', kind, tokens, tuple(sorted(sig[u] for u in owners))))
    return sig


def cube_test(p, states, edges, levels, children, base, size, h, verify_next):
    state, marks = states[p]
    maximal = graph.maxima(state, size)
    m = len(maximal)
    assert m >= 3
    bit = {v: i for i, v in enumerate(maximal)}
    vertices = {}
    menus = {}
    for mask in range(1 << m):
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
        # Use stored representatives, so local child lookup uses their labels.
        s, tags = states[x]
        sig = signatures(s, tags, size)
        menus[mask] = {(a[0], tuple((t, sig[u]) for t, u in zip(a[1], a[2]))): a
                       for a in prior.menu(s)}
        assert len(menus[mask]) == len(prior.menu(s))
    top = (1 << m)-1
    assert vertices[top] == p
    chi_by_rank = defaultdict(set)
    for mask, x in vertices.items():
        absent = [i for i in range(m) if not (mask >> i & 1)]
        for i, j in combinations(absent, 2):
            xi, xj = vertices[mask | (1 << i)], vertices[mask | (1 << j)]
            y = vertices[mask | (1 << i) | (1 << j)]
            chi_by_rank[mask.bit_count()].add(h[x]*h[y]/(h[xi]*h[xj]))
    assert set(chi_by_rank) == set(range(m-1))
    assert all(len(v) == 1 for v in chi_by_rank.values())
    chis = [next(iter(chi_by_rank[r])) for r in range(m-1)]
    q = [Q(1)]
    for chi in chis:
        q.append(q[-1]/chi)
    # Each proper vertex has a known normalized row. Rescale probabilities
    # by q_rank to remove independent spectator rescalings.
    rates = defaultdict(set)
    masks_for = defaultdict(set)
    for mask, menu in menus.items():
        for key, a in menu.items():
            masks_for[key].add(mask)
            if mask != top:
                x = vertices[mask]
                child = children[x][a[:2]]
                rates[key].add(q[mask.bit_count()]*h[child]/h[x])
    assert set(rates) == set(masks_for)  # no action first appears only at top
    assert all(len(v) == 1 for v in rates.values())
    rate = {key: next(iter(v)) for key, v in rates.items()}
    assert min(rate.values()) > 0
    dependence = Counter()
    for key, masks in masks_for.items():
        changing = [i for i in range(m) if any((mask in masks) != ((mask ^ (1 << i)) in masks)
                                               for mask in range(1 << m))]
        assert len(changing) <= 2
        dependence[len(changing)] += 1
    totals = {mask: sum((rate[key] for key in menu), Q(0)) for mask, menu in menus.items()}
    assert all(totals[mask] == q[mask.bit_count()] for mask in range(top))
    quadratic = lambda r: Q(1)+r*(q[1]-1)+comb(r, 2)*(q[2]-2*q[1]+1)
    assert all(value == quadratic(mask.bit_count()) for mask, value in totals.items())
    qtop = totals[top]
    assert qtop > 0
    demanded_chi = q[-1]/qtop
    direct_load = Q(0)
    for key, a in menus[top].items():
        # Recover one direct deleted-context probability, without appending
        # an event beyond the saved horizon.
        choices = [top ^ (1 << i) for i in range(m) if key in menus[top ^ (1 << i)]]
        assert choices
        transferred = set()
        for mask in choices:
            x = vertices[mask]
            transferred.add(h[children[x][menus[mask][key][:2]]]/h[x])
        assert len(transferred) == 1
        direct_load += next(iter(transferred))
    assert direct_load == qtop/q[-1]
    if verify_next:
        assert p in children
        for key, a in menus[top].items():
            assert h[children[p][a[:2]]]/h[p] == rate[key]/qtop
    if m == 3:
        assert demanded_chi == 1/(3-3*chis[1]+chis[0]*chis[1])
    return {'maxima': m, 'chi_proper_ranks': list(map(str, chis)),
            'inverse_rescalings': list(map(str, q)), 'extrapolated_q_top': str(qtop),
            'forced_next_chi': str(demanded_chi), 'direct_load': str(direct_load),
            'quadratic_coefficients_binomial_basis': ['1', str(q[1]-1), str(q[2]-2*q[1]+1)],
            'potential_actions_by_number_of_toggled_birth_dependencies': dict(sorted(dependence.items())),
            'top_actions': len(menus[top]), 'next_row_actually_verified': verify_next,
            'bottom_state': vertices[0]}


def main():
    data = budget.setup()
    states, edges, levels = graph.build(data['base'], depth=6)
    source = HERE/'support_frontier_joint_earlier_gate.json'
    raw = source.read_bytes()
    saved = json.loads(raw)
    h = dict(data['h'])
    for grade, field in [(4, 'fourth_H'), (5, 'fifth_H'), (6, 'sixth_H')]:
        h.update(zip(levels[grade], map(Q, saved['candidate_test'][field])))
    links = {n: ratios.ratio_graph(states, edges, levels, n, data['size'])[2] for n in range(2, 7)}
    overlap.passport.verify(h, edges, levels, links, 6)
    children = {p: {a[:2]: y for a, y in row} for p, row in edges.items()}
    counts = Counter()
    examples = {}
    top_actions_verified = 0
    for grade in range(4, 7):
        selected = [(i, p) for i, p in enumerate(levels[grade])
                    if len(graph.maxima(states[p][0], data['size'])) >= (4 if grade == 6 else 3)]
        for i, p in selected:
            result = cube_test(p, states, edges, levels, children, data['base'], data['size'], h, grade < 6)
            result.pop('bottom_state')
            counts[grade, result['maxima']] += 1
            examples.setdefault(f'grade_{grade}_maxima_{result["maxima"]}', {'parent_index': i, **result})
            if grade < 6:
                top_actions_verified += result['top_actions']
        print('CUBES CHECKED', grade, len(selected), flush=True)
    assert counts[6, 4] > 0
    # Local recurrence is not global gluing: the previously valid original
    # fifth prefix gives different demands in one common sixth component.
    oldsource = HERE/'support_three_front_extension_gate.json'
    oldraw = oldsource.read_bytes()
    old = json.loads(oldraw)['exact_witness']
    assert old['terminal_index_sha256'] == hashlib.sha256(repr(levels[5]).encode()).hexdigest()
    oldh = dict(data['h'])
    oldh.update(zip(levels[5], map(Q, old['terminal_H'])))
    overlap.passport.verify(oldh, edges, levels, links, 5)
    control = []
    for pi in (311, 12578):
        result = cube_test(levels[5][pi], states, edges, levels, children, data['base'], data['size'], oldh, False)
        result.pop('bottom_state')
        control.append({'parent_index': pi, **result})
    t, it, ls = ratios.ratio_graph(states, edges, levels, 6, data['size'])
    comp, scales, parts, conflicts = ratios.scales_for(t, ls, oldh)
    assert not conflicts
    cs = {comp[it[y]] for pi in (311, 12578) for a, y in edges[levels[5][pi]]}
    assert len(cs) == 1
    assert control[0]['forced_next_chi'] != control[1]['forced_next_chi']
    # Verify that the discrepancy is also present in the independent original
    # component-scale convention (the absolute numbers need not match chi).
    original_demands = [oldh[levels[5][pi]]/sum(scales[it[y]] for a, y in edges[levels[5][pi]])
                        for pi in (311, 12578)]
    assert original_demands[0] != original_demands[1]
    assert Q(control[0]['forced_next_chi'])/Q(control[1]['forced_next_chi']) == original_demands[0]/original_demands[1]
    repaired_control = []
    for pi in (311, 12578):
        item = cube_test(levels[5][pi], states, edges, levels, children, data['base'], data['size'], h, True)
        item.pop('bottom_state')
        repaired_control.append({'parent_index': pi, **item})
    assert control[0]['chi_proper_ranks'][1] == control[1]['chi_proper_ranks'][1]
    assert control[0]['chi_proper_ranks'][0] != control[1]['chi_proper_ranks'][0]
    assert repaired_control[0]['chi_proper_ranks'] == repaired_control[1]['chi_proper_ranks']
    assert repaired_control[0]['forced_next_chi'] == repaired_control[1]['forced_next_chi']
    output = {'source_sha256': hashlib.sha256(raw).hexdigest(),
              'negative_control_source_sha256': hashlib.sha256(oldraw).hexdigest(),
              'cube_census': [{'top_grade': g, 'maxima': m, 'cubes': count} for (g, m), count in sorted(counts.items())],
              'top_action_probabilities_verified_against_saved_next_layer': top_actions_verified,
              'examples': examples, 'local_recurrence_not_global_gluing': {'cubes': control,
                  'same_original_ratio_component': next(iter(cs)),
                  'original_scale_demands': list(map(str, original_demands)),
                  'unequal_local_chi_demands': True,
                  'repaired_pair': repaired_control,
                  'shared_chi1_turns_conflict_into_unequal_chi0': True},
              'checks': {'all_source_equations_reverified': True,
                         'radial_chi_on_every_proper_cube_rank': True,
                         'all_rescaled_action_rates_spectator_independent': True,
                         'each_potential_action_depends_on_at_most_two_cube_bits': True,
                         'all_cube_totals_exactly_quadratic': True,
                         'quadratic_top_matches_direct_deletion_load': True,
                         'all_available_next_rows_match_predicted_distribution': True,
                         'four_maximum_cubes_checked_without_seventh_endpoints': True,
                         'old_conflict_survives_local_recurrence': True,
                         'repaired_pair_matches_both_recurrence_inputs': True,
                         'no_seventh_grade': len(levels) == 7,
                         'sources_unchanged': raw == source.read_bytes() and oldraw == oldsource.read_bytes()},
              'script_sha256': hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
    assert all(output['checks'].values())
    (HERE/'support_frontier_quadratic_cube_gate.json').write_text(json.dumps(output, indent=2)+'\n', encoding='utf-8')
    print('RESULT', output, flush=True)


if __name__ == '__main__':
    main()
