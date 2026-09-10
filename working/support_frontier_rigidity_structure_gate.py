"""State-free frontier connectivity and state-dependent ratio audit.

No deeper horizon is added. Synthetic wider fronts test the analytic path
construction; finite boundary perturbations remain at the existing grades.
"""
from collections import defaultdict, deque, Counter
from fractions import Fraction as Q
from itertools import combinations
from pathlib import Path
import hashlib
import json
import numpy as np
import sympy as sy
from scipy.optimize import linprog
from scipy.sparse import coo_matrix, eye, hstack, vstack

import support_three_front_extension_gate as prev
prior = prev.prior
HERE = Path(__file__).resolve().parent


def remove_maximal(base, state, marks, event):
    """Replay all other marked births; the removed event must be maximal."""
    size = len(base[0])
    assert event in prev.maxima(state, size)
    current, kept = base, []
    for v, old in enumerate(marks, size):
        if v == event:
            continue
        a = prior.pick(current, old[0], old[1])
        current = prior.step(current, a)
        kept.append(a)
    c = prior.pick(current, marks[event-size][0], marks[event-size][1])
    rebuilt = prior.step(current, c)
    assert prev.key(rebuilt, tuple(kept)+(c,), size) == prev.key(state, marks, size)
    return current, tuple(kept), c


def wide_front(n, double):
    base = prior.ONE
    state, marks = base, []
    for _ in range(n-1):
        a = prior.pick(state, 'S', [state[1][0][0]])
        state = prior.step(state, a); marks.append(a)
    tokens = [t for t, _ in state[1]]
    for t in tokens:
        a = prior.pick(state, 'S' if double else 'T', [t])
        state = prior.step(state, a); marks.append(a)
    return base, state, tuple(marks)


def path_check(base, state, marks):
    size = len(base[0])
    maximal = prev.maxima(state, size)
    assert len(maximal) >= 3
    actions = prior.menu(state)
    removals = {c: remove_maximal(base, state, marks, c) for c in maximal}
    paired = bridge_edges = 0
    verified = set()
    for a, b in combinations(actions, 2):
        ta = prior.pick(state, 'T', [a[1][0]])
        tb = prior.pick(state, 'T', [b[1][0]])
        path = [a, ta, tb, b]
        paired += 1
        for u, v in zip(path, path[1:]):
            if u == v:
                continue
            untouched = next(c for c in maximal if c not in set(u[2]) | set(v[2]))
            stamp = (u, v, untouched)
            if stamp in verified:
                continue
            verified.add(stamp)
            x, xm, c = removals[untouched]
            au = prior.pick(x, u[0], u[1])
            av = prior.pick(x, v[0], v[1])
            assert prior.independent(au, c) and prior.independent(av, c)
            # Inputs and restricted archive are unchanged across spectator c.
            assert prior.input_view(x, xm, au) == prior.input_view(prior.step(x, c), xm+(c,), au)
            for old, action in ((u, au), (v, av)):
                xc_a = prior.step(prior.step(x, c), action)
                xa_c = prior.step(prior.step(x, action), c)
                expected = prev.key(prior.step(state, old), marks+(old,), size)
                assert prev.key(xc_a, xm+(c, action), size) == expected
                assert prev.key(xa_c, xm+(action, c), size) == expected
            bridge_edges += 1
    return {'maximal_new_events': len(maximal), 'live_carriers': len(state[1]),
            'enabled_actions': len(actions), 'action_pairs_connected_with_at_most_three_edges': paired,
            'distinct_spectator_edges_verified': bridge_edges}


def ratio_graph(states, edges, levels, grade, base_size):
    terminal = levels[grade]
    index = {x: i for i, x in enumerate(terminal)}
    links = []
    for parent in levels[grade-2]:
        state, marks = states[parent]
        for c, _ in edges[parent]:
            candidates = [(a, xa) for a, xa in edges[parent] if prior.independent(a, c)]
            if len(candidates) < 2:
                continue
            a, xa = candidates[0]
            ac = prev.key(prior.step(prior.step(state, a), c), marks+(a, c), base_size)
            for b, xb in candidates[1:]:
                bc = prev.key(prior.step(prior.step(state, b), c), marks+(b, c), base_size)
                links.append((index[ac], index[bc], xa, xb))
    return terminal, index, links


def scales_for(terminal, links, h):
    adj = [[] for _ in terminal]
    for u, v, xa, xb in links:
        r = h[xb]/h[xa]
        adj[u].append((v, r)); adj[v].append((u, 1/r))
    component, scales, components = [-1]*len(terminal), [None]*len(terminal), []
    conflicts = 0
    for start in range(len(terminal)):
        if component[start] >= 0:
            continue
        ci = len(components)
        component[start], scales[start] = ci, Q(1)
        nodes, todo = [], deque([start])
        while todo:
            u = todo.popleft(); nodes.append(u)
            for v, r in adj[u]:
                if component[v] < 0:
                    component[v], scales[v] = ci, scales[u]*r; todo.append(v)
                elif scales[v] != scales[u]*r:
                    conflicts += 1
        components.append(nodes)
    return component, scales, components, conflicts


def complete_once(edges, parents, terminal, index, component, scales, components, hp):
    """Exact positive completion for one altered boundary, at the same depth."""
    minima = [min(scales[i] for i in part) for part in components]
    factors = [scales[i]/minima[component[i]] for i in range(len(terminal))]
    rows = []
    incidence = defaultdict(list)
    for q in parents:
        row = defaultdict(Q)
        for _, child in edges[q]:
            i = index[child]; row[component[i]] += factors[i]
        rows.append(dict(row))
    for i, row in enumerate(rows):
        for j in row:
            incidence[j].append(i)
    private = defaultdict(list)
    shared = []
    for j in range(len(components)):
        if len(incidence[j]) == 1:
            private[incidence[j][0]].append(j)
        else:
            shared.append(j)
    core = [i for i in range(len(rows)) if not private[i]]
    outside = [i for i in range(len(rows)) if private[i]]
    ix = {j: k for k, j in enumerate(shared)}
    rhs = [hp[q] for q in parents]
    scale0 = min(rhs)
    rr, cc, vv = [], [], []
    for i, row in enumerate(rows):
        for j, v in row.items():
            if j in ix:
                rr.append(i); cc.append(ix[j]); vv.append(float(v))
    A = coo_matrix((vv, (rr, cc)), shape=(len(rows), len(shared))).tocsr()
    b = np.array([float(v/scale0) for v in rhs])
    ps = np.array([float(sum(rows[i][j] for j in private[i])) for i in outside])
    m = len(shared)
    lp = linprog(np.r_[np.zeros(m), -1.],
                 A_ub=vstack([hstack([A[outside], ps[:, None]]), hstack([-eye(m), np.ones((m, 1))])], format='csr'),
                 b_ub=np.r_[b[outside], np.zeros(m)],
                 A_eq=hstack([A[core], np.zeros((len(core), 1))], format='csr'), b_eq=b[core],
                 bounds=[(0, None)]*(m+1), method='highs',
                 options={'primal_feasibility_tolerance': 1e-9, 'dual_feasibility_tolerance': 1e-9})
    assert lp.success
    shared_values = [Q(float(v)).limit_denominator(10**10)*scale0 for v in lp.x[:-1]]
    matrix = sy.Matrix([[sy.Rational(rows[i].get(j, 0)) for j in shared] for i in core])
    _, pivots = matrix.rref()
    residual = sy.Matrix([sy.Rational(rhs[i]) for i in core])-matrix*sy.Matrix(list(map(sy.Rational, shared_values)))
    correction = matrix[:, list(pivots)].gauss_jordan_solve(residual)[0]
    for j, v in zip(pivots, correction):
        shared_values[j] += Q(v)
    z = [Q(0)]*len(components)
    for j, value in zip(shared, shared_values):
        z[j] = value
    for i in outside:
        remain = rhs[i]-sum(value*z[j] for j, value in rows[i].items() if j in ix)
        v = remain/sum(rows[i][j] for j in private[i])
        for j in private[i]:
            z[j] = v
    assert all(sum(v*z[j] for j, v in row.items()) == rhs[i] for i, row in enumerate(rows))
    terminal_values = [factors[i]*z[component[i]] for i in range(len(terminal))]
    assert min(terminal_values) > 0
    return terminal_values


def main():
    synthetic = [path_check(*wide_front(n, double)) for n in (3, 4, 6) for double in (False, True)]
    narrow_base, narrow, narrow_marks = wide_front(2, False)
    narrow_maxima = set(prev.maxima(narrow, len(narrow_base[0])))
    narrow_actions = prior.menu(narrow)
    f = next(a for a in narrow_actions if a[0] == 'F')
    narrow_neighbors = [b for b in narrow_actions if b != f and narrow_maxima-set(f[2])-set(b[2])]
    assert not narrow_neighbors
    saved_bytes = (HERE/'support_connected_spectator_extension_gate.json').read_bytes()
    saved = json.loads(saved_bytes)['cases']['incomparable_unit']['exact_witness']
    split = prior.step(prior.ONE, prior.pick(prior.ONE, 'S', ['A']))
    a, b = [t for t, _ in split[1]]
    base = prior.step(prior.step(split, prior.pick(split, 'T', [a])), prior.pick(split, 'T', [b]))
    size = len(base[0])
    states, edges, levels = prev.build(base)
    h = {}
    for d in range(5):
        ordered = sorted((prior.canonical(*states[x], size), x) for x in levels[d])
        assert hashlib.sha256(repr([old for old, _ in ordered]).encode()).hexdigest() == saved['endpoint_level_sha256'][d]
        h.update((x, Q(value)) for (_, x), value in zip(ordered, saved['h_values_by_level'][d]))
    target, index, links = ratio_graph(states, edges, levels, 5, size)
    comp, scale, components, bad = scales_for(target, links, h)
    assert bad == 0
    cores = [x for x in levels[4] if len(prev.maxima(states[x][0], size)) >= 3]
    census = [path_check(base, *states[x]) for x in cores]
    component_counts = Counter(len({comp[index[y]] for _, y in edges[x]}) for x in cores)

    # Structural connectivity does not establish consistency of edge ratios:
    # deliberately unconstrained positive data is a negative control only.
    _, _, _, arbitrary_conflicts = scales_for(target, links, {x: Q(i+1) for i, x in enumerate(levels[4])})

    # Genuine earlier-feasible perturbations: two singleton grade-four ratio
    # components private to the same grade-three row can exchange mass.
    fourth, i4, l4 = ratio_graph(states, edges, levels, 4, size)
    c4, _, comps4, b4 = scales_for(fourth, l4, h)
    assert b4 == 0
    incoming = defaultdict(set)
    for parent in levels[3]:
        for _, child in edges[parent]:
            incoming[child].add(parent)
    proposals = []
    for pi, parent in enumerate(levels[3]):
        candidates = [(a, x) for a, x in edges[parent] if len(comps4[c4[i4[x]]]) == 1 and len(incoming[x]) == 1]
        if len(candidates) < 2:
            continue
        # Prefer Ki/F at a shared cap when present; otherwise use first pair.
        pair = next((((a, x), (b, y)) for a, x in candidates for b, y in candidates
                     if a[0] == 'Ki' and b[0] == 'F' and a[1] == b[1]), tuple(candidates[:2]))
        proposals.append((pi, parent, pair))
    # Fixed spread through the eligible rows; no optimization/tuning of inputs.
    chosen = [proposals[i] for i in sorted({0, len(proposals)//4, len(proposals)//2, 3*len(proposals)//4, len(proposals)-1})]
    core_component = comp[index[edges[cores[0]][0][1]]]
    relevant_h = {x for u, v, xa, xb in links if comp[u] == core_component for x in (xa, xb)}
    relevant_proposals = [p for p in proposals if any(x in relevant_h for _, x in p[2])]
    for proposal in relevant_proposals[:3]:
        if proposal not in chosen:
            chosen.append(proposal)
    core_successors = {index[y] for q in cores for _, y in edges[q]}
    direct_h = {x for u, v, xa, xb in links if u in core_successors or v in core_successors for x in (xa, xb)}
    direct_proposals = [p for p in proposals if any(x in direct_h for _, x in p[2])]
    for proposal in direct_proposals[:2]:
        if proposal not in chosen:
            chosen.append(proposal)
    core_incidence = defaultdict(set)
    for qi, q in enumerate(cores):
        for _, y in edges[q]:
            core_incidence[index[y]].add(qi)
    effective_h = {x for u, v, xa, xb in links if core_incidence[u] & core_incidence[v] for x in (xa, xb)}
    effective_proposals = []
    for pi, parent in enumerate(levels[3]):
        candidates = [(a, x) for a, x in edges[parent] if len(comps4[c4[i4[x]]]) == 1 and len(incoming[x]) == 1]
        hit = next(((a, x) for a, x in candidates if x in effective_h), None)
        if hit and len(candidates) >= 2:
            other = next(pair for pair in candidates if pair != hit)
            effective_proposals.append((pi, parent, (hit, other)))
    for proposal in effective_proposals[:2]:
        if proposal not in chosen:
            chosen.append(proposal)
    perturbations = []
    alternate_completion = None
    baseline = {x: [scale[index[y]]/sum(scale[index[z]] for _, z in edges[x]) for _, y in edges[x]] for x in cores}
    for pi, parent, ((a, x), (b, y)) in chosen:
        for sign in (-1, 1):
            hp = dict(h)
            delta = sign*min(h[x], h[y])/4
            hp[x] += delta; hp[y] -= delta
            row_ok = all(hp[q] == sum(hp[z] for _, z in edges[q]) for q in levels[3])
            old_odds_ok = all(hp[fourth[v]]*hp[xa] == hp[fourth[u]]*hp[xb] for u, v, xa, xb in l4)
            assert row_ok and old_odds_ok and min(hp.values()) > 0
            cp, sp, _, conflicts = scales_for(target, links, hp)
            assert cp == comp
            amplitudes = []
            changed = 0
            first_change = None
            for q in cores:
                denominator = sum(sp[index[z]] for _, z in edges[q])
                amplitudes.append(hp[q]/denominator)
                profile = [sp[index[z]]/denominator for _, z in edges[q]]
                differs = profile != baseline[q]
                changed += differs
                if differs and first_change is None:
                    first_change = {'grade4_parent_index': levels[4].index(q),
                                    'changed_options': [{'kind': a[0], 'tokens': a[1], 'before': str(old), 'after': str(new)}
                                                        for (a, _), old, new in zip(edges[q], baseline[q], profile) if old != new]}
            if changed and sign == 1 and alternate_completion is None:
                values = complete_once(edges, levels[4], target, index, cp, sp, components, hp)
                assert all(values[v]*hp[xa] == values[u]*hp[xb] for u, v, xa, xb in links)
                alternate_completion = {'perturbed_grade3_parent_index': pi,
                                        'changed_grade4_indices': [levels[4].index(x), levels[4].index(y)],
                                        'changed_H_values': [str(hp[x]), str(hp[y])], 'delta': str(delta),
                                        'all_fifth_grade_rows_and_ratios_exact': True,
                                        'minimum_fifth_grade_H': str(min(values)),
                                        'terminal_index_sha256': hashlib.sha256(repr(target).encode()).hexdigest(),
                                        'terminal_H': list(map(str, values))}
            perturbations.append({'parent_grade3_index': pi, 'types': [a[0], b[0]],
                                  'delta': str(delta), 'old_rows_and_odds_exact': row_ok and old_odds_ok,
                                  'ratio_conflicts': conflicts,
                                  'core_normalization_compatible': len(set(amplitudes)) == 1,
                                  'core_distributions_changed': changed, 'first_change': first_change})
    checks = {
        'all_synthetic_front_pairs_have_three_edge_paths_with_matched_inputs': all(r['action_pairs_connected_with_at_most_three_edges'] > 0 for r in synthetic),
        'all_sixteen_original_fronts_have_the_constructive_paths': len(census) == 16,
        'two_front_fusion_control_has_no_untouched_maximal_spectator': not narrow_neighbors,
        'every_original_front_has_one_successor_ratio_component': dict(component_counts) == {1: 16},
        'unconstrained_positive_boundary_control_has_inconsistent_ratios': arbitrary_conflicts > 0,
        'all_declared_perturbations_preserve_earlier_rows_and_odds': all(r['old_rows_and_odds_exact'] for r in perturbations),
        'all_tested_perturbations_keep_ratio_cycles_consistent': all(r['ratio_conflicts'] == 0 for r in perturbations),
        'all_tested_perturbations_keep_core_normalization_compatible': all(r['core_normalization_compatible'] for r in perturbations),
        'some_valid_boundary_perturbations_change_forced_core_probabilities': any(r['core_distributions_changed'] > 0 for r in perturbations),
        'one_changed_boundary_has_a_full_positive_exact_fifth_level_completion': alternate_completion is not None and alternate_completion['all_fifth_grade_rows_and_ratios_exact'] and Q(alternate_completion['minimum_fifth_grade_H']) > 0,
    }
    result = {'status': 'three-front successor connectivity is structural; forced numerical probabilities remain state dependent',
              'synthetic_fronts': synthetic, 'saved_three_front_census': census,
              'two_front_countercontrol': {'maximal_events': 2, 'fusion_spectator_neighbors': len(narrow_neighbors)},
              'core_successor_component_count_histogram': dict(component_counts),
              'arbitrary_positive_boundary_ratio_conflicts': arbitrary_conflicts,
              'core_relevant_private_perturbation_rows': len(relevant_proposals),
              'core_direct_private_perturbation_rows': len(direct_proposals),
              'core_odds_effective_private_perturbation_rows': len(effective_proposals),
              'earlier_feasible_perturbations': perturbations,
              'alternate_fifth_grade_completion': alternate_completion,
              'checks': checks, 'all_checks_pass': bool(all(checks.values())),
              'scope': ['connectivity theorem assumes at least three removable maximal new events, unary transports and at most binary inputs',
                        'connectivity does not imply consistency of ratio values or existence of a positive extension',
                        'conditional uniqueness requires fixed positive earlier data and the stated spectator/refoliation contracts',
                        'two different positive fifth-level witnesses establish finite state dependence, not infinite extension',
                        'marked preparation and scalar occurrence layer retain prior scope'],
              'source_sha256': hashlib.sha256(saved_bytes).hexdigest()}
    (HERE/'support_frontier_rigidity_structure_gate.json').write_text(json.dumps(result, indent=2)+'\n')
    printable = dict(result)
    printable['alternate_fifth_grade_completion'] = {k: v for k, v in alternate_completion.items() if k != 'terminal_H'} if alternate_completion else None
    print(json.dumps(printable, indent=2))
    assert result['all_checks_pass']


if __name__ == '__main__':
    main()
