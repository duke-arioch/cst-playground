"""Exact remaining-budget test over the existing finite boundary family."""
from collections import defaultdict, Counter
from fractions import Fraction as Q
from pathlib import Path
import hashlib
import json
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import coo_matrix

import support_frontier_integrability_gate as alg
prev, graph, prior = alg.prev, alg.graph, alg.prior
HERE = Path(__file__).resolve().parent


def setup():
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
    fourth, i4, l4 = prev.ratio_graph(states, edges, levels, 4, size)
    c4, s4, parts4, bad4 = prev.scales_for(fourth, l4, h)
    assert not bad4
    hm = {x: (s4[i], ((c4[i], 1),)) for i, x in enumerate(fourth)}
    fifth, i5, l5 = prev.ratio_graph(states, edges, levels, 5, size)
    c5, s5, parts5, bad5 = alg.symbolic_scales(fifth, l5, hm)
    assert not bad5
    incidence = defaultdict(set)
    for pi, parent in enumerate(fourth):
        for _, child in edges[parent]:
            incidence[c5[i5[child]]].add(pi)
    private_rows = {next(iter(rows)) for rows in incidence.values() if len(rows) == 1}
    core = [pi for pi in range(len(fourth)) if pi not in private_rows]
    assert len(core) == 16
    rigid = c5[i5[edges[fourth[core[0]]][0][1]]]
    assert {c5[i5[child]] for pi in core for _, child in edges[fourth[pi]]} == {rigid}
    affected = sorted(incidence[rigid]-set(core))
    e = defaultdict(Q)
    for _, child in edges[fourth[core[0]]]:
        coefficient, exponent = alg.div(s5[i5[child]], hm[fourth[core[0]]])
        e[exponent] += coefficient
    earlier_rows = []
    for parent in levels[3]:
        row = defaultdict(Q)
        row[-1] = -h[parent]
        for _, child in edges[parent]:
            row[c4[i4[child]]] += s4[i4[child]]
        earlier_rows.append(dict(row))
    reducers, echelon, provenance = alg.affine_reducers(earlier_rows)
    return locals()


def main():
    data = setup()
    if '--verify-only' in __import__('sys').argv:
        certificate = json.loads((HERE/'support_frontier_positive_budget_gate.json').read_text(encoding='utf-8'))
        assert certificate['source_sha256'] == hashlib.sha256(data['raw']).hexdigest()
        witness = certificate['counterexample']
        assert witness['grade4_index_sha256'] == hashlib.sha256(repr(data['fourth']).encode()).hexdigest()
        h = dict(data['h'])
        h.update(zip(data['fourth'], map(Q, witness['grade4_H'])))
        verified = direct_budget_check(data, h, witness['grade4_parent_index'])
        assert str(verified['mass']) == witness['rigid_component_probability_mass']
        assert verified['mass'] > 1
        print('OPTIMIZER-FREE EXACT VERIFICATION PASSED', verified['pair_counts'], 'forced mass', verified['mass'], flush=True)
        return
    edges, fourth, i5, c5, s5, hm, e, rigid, affected, reducers = (
        data[k] for k in ('edges', 'fourth', 'i5', 'c5', 's5', 'hm', 'e', 'rigid', 'affected', 'reducers'))
    en, ed = alg.clear_denominator(e)
    er = alg.reduce_polynomial(en, reducers)
    print('E denominator', ed, 'reduced numerator', er, flush=True)
    results, categories = [], Counter()
    z0 = [data['h'][fourth[part[0]]]/data['s4'][part[0]] for part in data['parts4']]
    rr, cc, vv = [], [], []
    for i, row in enumerate(data['earlier_rows']):
        for j, value in row.items():
            if j >= 0:
                rr.append(i); cc.append(j); vv.append(float(value*z0[j]/(-row[-1])))
    mat = coo_matrix((vv, (rr, cc)), shape=(len(data['earlier_rows']), len(z0))).tocsr()
    certificates = {}
    counterexample = None
    for pi in affected:
        parent = fourth[pi]
        p = dict(e)
        for _, child in edges[parent]:
            if c5[i5[child]] == rigid:
                coefficient, exp = alg.div(s5[i5[child]], hm[parent])
                p[exp] = p.get(exp, Q(0))-coefficient
        numerator, denominator = alg.clear_denominator(alg.clean(p))
        reduced = alg.reduce_polynomial(numerator, reducers)
        stamp = tuple(sorted(reduced.items()))
        if stamp not in certificates:
            assert all(not exp or (len(exp) == 1 and exp[0][1] == 1) for exp in reduced)
            objective = np.zeros(len(z0))
            c0 = reduced.get((), Q(0))
            for exp, val in reduced.items():
                if exp:
                    objective[exp[0][0]] = float(val*z0[exp[0][0]])
            objective_scale = max(float(abs(c0)), np.max(abs(objective)))
            lp = linprog(objective/objective_scale, A_eq=mat, b_eq=np.ones(mat.shape[0]),
                         bounds=(0, None), method='highs')
            assert lp.success
            y = {i: Q(float(v*objective_scale/float(-data['earlier_rows'][i][-1]))).limit_denominator(10**7)
                 for i, v in enumerate(lp.eqlin.marginals) if abs(v) > 1e-12}
            residual = {(-1 if not exp else exp[0][0]): v for exp, v in reduced.items()}
            for i, factor in y.items():
                for j, val in data['earlier_rows'][i].items():
                    residual[j] = residual.get(j, Q(0))-factor*val
            residual = alg.clean(residual)
            certified = bool(residual) and all(v >= 0 for v in residual.values())
            certificates[stamp] = {'id': len(certificates), 'minimum_float': float(lp.fun*objective_scale+float(c0)),
                                    'positive_certificate': certified,
                                    'row_combination': {str(i): str(v) for i, v in y.items()},
                                    'affine_residual': {str(j): str(v) for j, v in residual.items()}}
            if not certified:
                print('Candidate without positive certificate', pi, certificates[stamp], flush=True)
            if float(lp.fun*objective_scale+float(c0)) < -1e-8:
                vertex = [Q(float(v)).limit_denominator(10**8)*old for v, old in zip(lp.x, z0)]
                # Back-substitution imposes every earlier affine equation
                # exactly. No floating residual is accepted as a certificate.
                for pivot, replacement in reversed(reducers):
                    vertex[pivot] = alg.polynomial_value(replacement, vertex)
                assert all(sum(c*(Q(1) if j == -1 else vertex[j]) for j, c in row.items()) == 0
                           for row in data['earlier_rows'])
                for theta in (Q(1,2), Q(3,4), Q(7,8), Q(15,16), Q(31,32), Q(63,64), Q(127,128), Q(255,256)):
                    z = [(1-theta)*a+theta*b for a, b in zip(z0, vertex)]
                    if min(z) > 0 and alg.polynomial_value(reduced, z) < 0:
                        counterexample = verify_counterexample(data, z, pi, theta, vertex, numerator, reduced, denominator)
                        break
                assert counterexample is not None, 'Negative optimizer candidate needs a certified positive witness.'
        certificate = certificates[stamp]
        category = 'exact_counterexample' if counterexample is not None else ('strictly_positive' if certificate['positive_certificate'] else 'unresolved')
        categories[category] += 1
        results.append({'parent': pi, 'denominator': denominator,
                        'reduced': [[str(c), exponent] for exponent, c in reduced.items()],
                        'category': category, 'certificate_id': certificate['id']})
        if counterexample is not None:
            break
        if len(results) % 200 == 0:
            print('processed', len(results), dict(categories), flush=True)
    print('budget categories', dict(categories), flush=True)
    for row in [r for r in results if r['category'] != 'strictly_positive'][:3]:
        print('nontrivial row', row, flush=True)
    result = {'categories': dict(categories), 'certificates': list(certificates.values()), 'rows': results,
              'scan_stopped_at_first_exact_counterexample': counterexample is not None,
              'counterexample': counterexample,
              'controls': saved_positive_controls(data),
              'full_affine_admissibility_census': affine_census(data),
              'remaining_budget_rows_total': len(affected), 'budget_rows_examined_before_stop': len(results),
              'source_sha256': hashlib.sha256(data['raw']).hexdigest(),
              'script_sha256': hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
    (HERE/'support_frontier_positive_budget_gate.json').write_text(json.dumps(result, indent=2)+'\n', encoding='utf-8')


def affine_census(data):
    """Compile every budget into an exact affine inequality; no optimization.

    Each conversion includes a directly reconstructed old-row combination.
    This describes the finite admissibility region without claiming every
    individual inequality is independent or facet-defining.
    """
    rows, unique, counts = [], {}, Counter()
    for pi in data['affected']:
        parent = data['fourth'][pi]
        p = dict(data['e'])
        for _, child in data['edges'][parent]:
            if data['c5'][data['i5'][child]] == data['rigid']:
                c, exponent = alg.div(data['s5'][data['i5'][child]], data['hm'][parent])
                p[exponent] = p.get(exponent, Q(0))-c
        numerator, denominator = alg.clear_denominator(alg.clean(p))
        assert all(not exp or (len(exp) == 1 and exp[0][1] == 1) for exp in numerator)
        reduced = alg.reduce_polynomial(numerator, data['reducers'])
        difference = defaultdict(Q, numerator)
        for exp, c in reduced.items():
            difference[exp] -= c
        proof = alg.linear_certificate(alg.clean(difference), data['reducers'], data['echelon'], data['provenance'], data['earlier_rows'])
        assert all(not exp or (len(exp) == 1 and exp[0][1] == 1) for exp in reduced)
        stamp = tuple(sorted(reduced.items()))
        if stamp not in unique:
            unique[stamp] = len(unique)
        rows.append({'parent': pi, 'inequality_id': unique[stamp], 'positive_denominator': denominator,
                     'earlier_row_combination': proof})
        counts[len(reduced)] += 1
    print('ALL BUDGETS ARE AFFINE MODULO EARLIER ROWS:', len(rows), 'rows,', len(unique), 'distinct forms', flush=True)
    return {'all_1188_affine': len(rows) == 1188, 'all_row_combination_certificates_reconstructed': True,
            'distinct_affine_forms_not_claimed_irredundant': len(unique),
            'rows': rows,
            'inequalities': [{'id': index, 'coefficients': [[str(c), exp] for exp, c in stamp]} for stamp, index in unique.items()]}


def verify_counterexample(data, z, pi, theta, vertex, numerator, reduced, denominator):
    h = dict(data['h'])
    fourth, edges = data['fourth'], data['edges']
    h.update({x: alg.evaluate(data['hm'][x], z) for x in fourth})
    assert min(h.values()) > 0
    assert all(h[p] == sum(h[x] for _, x in edges[p]) for level in data['levels'][:4] for p in level)
    assert all(h[data['fourth'][v]]/h[data['fourth'][u]] == h[xb]/h[xa]
               for u, v, xa, xb in data['l4'])
    c5, s5, parts5, bad5 = prev.scales_for(data['fifth'], data['l5'], h)
    assert not bad5 and c5 == data['c5']
    assert all(alg.evaluate(m, z) == s for m, s in zip(data['s5'], s5))
    i5, core = data['i5'], data['core']
    demanded = [h[fourth[q]]/sum(s5[i5[x]] for _, x in edges[fourth[q]]) for q in core]
    assert len(set(demanded)) == 1 and demanded[0] > 0
    parent = fourth[pi]
    rigid_edges = [(a, x) for a, x in edges[parent] if c5[i5[x]] == data['rigid']]
    required = sum(s5[i5[x]]*demanded[0] for _, x in rigid_edges)
    available = h[parent]
    assert required > available
    normalized_slack = Q(1)-required/available
    e_value = alg.polynomial_value(data['e'], z)
    symbolic_numerator = alg.polynomial_value(numerator, z)
    assert symbolic_numerator == alg.polynomial_value(reduced, z)
    multiplier = alg.evaluate((Q(1), denominator), z)
    assert symbolic_numerator/multiplier/e_value == normalized_slack
    state, marks = data['states'][parent]
    direct = direct_budget_check(data, h, pi)
    assert direct['mass'] == required/available
    original_z = [data['h'][fourth[part[0]]]/data['s4'][part[0]] for part in data['parts4']]
    original_n = alg.polynomial_value(reduced, original_z)
    vertex_n = alg.polynomial_value(reduced, vertex)
    crossing = original_n/(original_n-vertex_n)
    assert Q(0) < crossing < theta < Q(1)
    assert alg.polynomial_value(reduced, [(1-crossing)*a+crossing*b for a,b in zip(original_z, vertex)]) == 0
    out = {'grade4_parent_index': pi, 'mixing_fraction': str(theta),
           'minimum_component_value': str(min(z)), 'minimum_grade4_H': str(min(h[x] for x in fourth)),
           'vertex_minimum_component': str(min(vertex)),
           'vertex_reduced_numerator': str(alg.polynomial_value(reduced, vertex)),
           'positive_point_reduced_numerator': str(symbolic_numerator),
           'original_reduced_numerator': str(original_n),
           'this_row_ray_crossing_not_global_threshold': str(crossing),
           'inequality_coordinate_values': {str(j): str(z[j]) for j in (16, 669, 57, 811, 162)},
           'parent_H': str(available), 'rigid_component_required_H': str(required),
           'rigid_component_probability_mass': str(required/available),
           'normalized_remaining_budget': str(normalized_slack),
           'core_component_amplitude': str(demanded[0]),
           'parent_marks': marks, 'parent_live_entries': state[1],
           'parent_maximal_new_events': graph.maxima(state, data['size']),
           'all_parent_actions': [a for a, _ in edges[parent]],
           'rigid_parent_actions': [a for a, _ in rigid_edges],
           'grade4_index_sha256': hashlib.sha256(repr(fourth).encode()).hexdigest(),
           'grade4_H': [str(h[x]) for x in fourth],
           'pairwise_comparison_counts': direct['pair_counts'],
           'checks': {'strictly_positive_prior_data': True, 'all_prior_harmonic_rows_exact': True,
                      'all_prior_ratio_generators_exact': True, 'new_ratio_loops_consistent': True,
                      'sixteen_core_demands_agree': True, 'numeric_and_symbolic_scales_agree': True,
                      'exact_required_mass_exceeds_one': True, 'symbolic_and_direct_budget_agree': True}}
    print('EXACT POSITIVE COUNTEREXAMPLE', {k: out[k] for k in ('grade4_parent_index', 'mixing_fraction', 'minimum_grade4_H', 'rigid_component_probability_mass', 'normalized_remaining_budget')}, flush=True)
    return out


def direct_budget_check(data, h, pi):
    """Verify using numeric rational ratios, with no symbolic reduction or LP."""
    from itertools import combinations
    levels, states, edges, size = (data[k] for k in ('levels', 'states', 'edges', 'size'))
    assert min(h.values()) > 0
    assert all(h[x] == data['h'][x] for level in levels[:4] for x in level)
    assert all(h[p] == sum(h[x] for _, x in edges[p]) for level in levels[:4] for p in level)
    component, scales, _, bad = prev.scales_for(data['fifth'], data['l5'], h)
    assert not bad
    pair_counts = {}
    for grade in (4, 5):
        count = 0
        for parent in levels[grade-2]:
            state, marks = states[parent]
            for c, _ in edges[parent]:
                candidates = [(a, x) for a, x in edges[parent] if prior.independent(a, c)]
                for (a, xa), (b, xb) in combinations(candidates, 2):
                    ac = graph.key(prior.step(prior.step(state, a), c), marks+(a,c), size)
                    bc = graph.key(prior.step(prior.step(state, b), c), marks+(b,c), size)
                    if grade == 4:
                        assert h[bc]*h[xa] == h[ac]*h[xb]
                    else:
                        u, v = data['i5'][ac], data['i5'][bc]
                        assert component[u] == component[v]
                        assert scales[v]*h[xa] == scales[u]*h[xb]
                    count += 1
        pair_counts[str(grade)] = count
    demanded = []
    for qi in data['core']:
        q = data['fourth'][qi]
        assert {component[data['i5'][x]] for _, x in edges[q]} == {data['rigid']}
        demanded.append(h[q]/sum(scales[data['i5'][x]] for _, x in edges[q]))
    assert len(set(demanded)) == 1
    parent = data['fourth'][pi]
    required = sum(scales[data['i5'][x]]*demanded[0] for _, x in edges[parent]
                   if component[data['i5'][x]] == data['rigid'])
    return {'mass': required/h[parent], 'pair_counts': pair_counts}


def saved_positive_controls(data):
    alternate_path = HERE/'support_frontier_rigidity_structure_gate.json'
    alternate_bytes = alternate_path.read_bytes()
    alternate = json.loads(alternate_bytes)['alternate_fifth_grade_completion']
    ha = dict(data['h'])
    for i, value in zip(alternate['changed_grade4_indices'], alternate['changed_H_values']):
        ha[data['fourth'][i]] = Q(value)
    result = {'alternate_source_sha256': hashlib.sha256(alternate_bytes).hexdigest(), 'boundaries': []}
    for label, h in [('original', data['h']), ('previous_alternate', ha)]:
        comp, scales, _, bad = prev.scales_for(data['fifth'], data['l5'], h)
        assert not bad
        core_parent = data['fourth'][data['core'][0]]
        amplitude = h[core_parent]/sum(scales[data['i5'][x]] for _, x in data['edges'][core_parent])
        budgets = []
        for pi in data['affected']:
            p = data['fourth'][pi]
            used = sum(scales[data['i5'][x]]*amplitude for _, x in data['edges'][p]
                       if comp[data['i5'][x]] == data['rigid'])
            budgets.append(Q(1)-used/h[p])
        assert min(budgets) > 0
        result['boundaries'].append({'name': label, 'all_1188_budgets_positive': True,
                                    'minimum_fractional_budget': str(min(budgets))})
    return result


if __name__ == '__main__':
    main()
