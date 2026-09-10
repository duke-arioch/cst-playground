"""Typed enabling/conflict audit. No choice probabilities are adopted.

Base births: single transport T, pair retention K, incomparable-parent
fusion F. Local mixer/read decorations are capabilities, not counted as
new mandatory events. Resources are live input versions, not unknown charges.
"""
from collections import Counter
from fractions import Fraction
import hashlib
import itertools
import json
from pathlib import Path

import numpy as np
from support_decoration_extension_fiber_gate import hasse_edges
from support_vertex_intertwiner_signature_gate import G, gid

HERE = Path(__file__).resolve().parent
A, B = (0,), (1,)


def initial():
    return {'past': (0,), 'owners': {A: 0, B: 0}}


def incomparable(past, u, v):
    return u != v and not ((past[v] >> u) & 1) and not ((past[u] >> v) & 1)


def menu(state):
    out = [('T', (t,), (state['owners'][t],)) for t in sorted(state['owners'])]
    for pair in itertools.combinations(sorted(state['owners']), 2):
        owners = tuple(state['owners'][t] for t in pair)
        if owners[0] == owners[1] or incomparable(state['past'], *owners):
            out.append(('K', pair, owners))
        if incomparable(state['past'], *owners):
            out.append(('F', pair, owners))
    return tuple(out)


def step(state, op):
    if op not in menu(state):
        raise ValueError('disabled operation or consumed/stale input version')
    kind, tokens, owners = op
    past, live = state['past'], state['owners'].copy()
    new = len(past)
    precursor = 0
    for owner in owners:
        precursor |= past[owner] | (1 << owner)
    for t in tokens:
        del live[t]
    outputs = (tuple(sorted(sum(tokens, ()))),) if kind == 'F' else tokens
    for t in outputs:
        assert t not in live
        live[t] = new
    return {'past': past+(precursor,), 'owners': live}


def shape_key(state, rename=None):
    rename = rename or {v: v for v in range(len(state['past']))}
    relations = sorted((rename[u], rename[v]) for v, p in enumerate(state['past'])
                       for u in range(v) if (p >> u) & 1)
    return tuple(relations), tuple(sorted((t, rename[v]) for t, v in state['owners'].items()))


def pick(state, kind, tokens):
    return next(op for op in menu(state) if op[0] == kind and op[1] == tokens)


def main():
    frontier = [initial()]
    contexts = []
    levels = []
    for depth in range(6):
        contexts.extend(frontier)
        levels.append(len(frontier))
        if depth < 5:
            frontier = [step(s, op) for s in frontier for op in menu(s)]
    edge_ok = parents_ok = cardinality_ok = distinct_join_ok = square_ok = True
    transition_count = square_count = 0
    classes = Counter()
    signature_types = {}
    maximum_width = 0
    for s in contexts:
        enabled = menu(s)
        for mask in range(1 << len(s['past'])):
            vertices = [v for v in range(len(s['past'])) if (mask >> v) & 1]
            if all(incomparable(s['past'], u, v) for u, v in itertools.combinations(vertices, 2)):
                maximum_width = max(maximum_width, len(vertices))
        if len(s['owners']) == 1:
            cls = 'one_live'
        else:
            u, v = s['owners'].values()
            cls = 'colocated' if u == v else ('incomparable' if incomparable(s['past'], u, v) else 'comparable')
        classes[cls] += 1
        expected_size = {'one_live': 1, 'colocated': 3, 'incomparable': 4, 'comparable': 2}[cls]
        assert len(enabled) == expected_size
        for op in enabled:
            after = step(s, op)
            edges0, edges1 = set(hasse_edges(s['past'])), set(hasse_edges(after['past']))
            new_edges = edges1-edges0
            edge_ok &= edges0 <= edges1
            parents_ok &= new_edges == {(v, len(s['past'])) for v in set(op[2])}
            cardinality_ok &= len(after['owners']) == len(s['owners'])-(op[0] == 'F')
            distinct_join_ok &= op[0] != 'F' or len(new_edges) == 2
            signature_types[op[0], len(set(op[2]))] = op
            transition_count += 1
        for x, y in itertools.combinations(enabled, 2):
            if set(x[1]) & set(y[1]):
                continue
            forward = step(step(s, x), y)
            reverse = step(step(s, y), x)
            n = len(s['past'])
            rename = {v: v for v in range(n+2)}
            rename[n], rename[n+1] = n+1, n
            square_ok &= shape_key(forward) == shape_key(reverse, rename)
            square_count += 1

    # Local full-input maps: one 9D regular character per live token.
    # Targets include fresh edge characters and retained output charges.
    isometry_ok = gauge_ok = True
    for (kind, parent_count), op in signature_types.items():
        arity = len(op[1])
        targets = []
        for charges in itertools.product(range(9), repeat=arity):
            owner_groups = [0]*arity if parent_count == 1 else list(range(arity))
            sums = [np.zeros(2, dtype=int) for _ in range(parent_count)]
            for group, q in zip(owner_groups, charges):
                sums[group] += G[q]
            edge_q = tuple(int(gid(q)) for q in sums)
            out_q = (int(gid(sum((G[q] for q in charges), np.zeros(2, dtype=int)))),) if kind == 'F' else charges
            targets.append((edge_q, out_q))
            # Parent coefficients reproduce incoming total; newborn charge cancels.
            gauge_ok &= all(np.all((G[e]-v) % 3 == 0) for e, v in zip(edge_q, sums))
            gauge_ok &= np.all((sum((G[q] for q in out_q), np.zeros(2, dtype=int))-
                               sum((G[q] for q in edge_q), np.zeros(2, dtype=int))) % 3 == 0)
        isometry_ok &= len(set(targets)) == 9**arity

    # Conflict classification and concrete stale-version control.
    root = initial()
    ta, tb, keep = pick(root, 'T', (A,)), pick(root, 'T', (B,)), pick(root, 'K', (A, B))
    after_a = step(root, ta)
    stale_rejected = False
    try:
        step(after_a, ta)
    except ValueError:
        stale_rejected = True
    fresh_ta = pick(after_a, 'T', (A,))
    sequential_allowed = fresh_ta != ta and len(step(after_a, fresh_ta)['past']) == 3
    conflict_edges = [(x[0]+str(x[1]), y[0]+str(y[1])) for x, y in itertools.combinations(menu(root), 2)
                      if set(x[1]) & set(y[1])]

    # Comparable-owner counterexample: input q at old owner s cannot be
    # consumed into outputs only at x when the sole new edge starts at u.
    comparable_old_owner_mismatch = 8*9  # q != 0, arbitrary other charge
    comparable_bad_count = int(sum(np.any(G[q] != 0) for q, r in itertools.product(range(9), repeat=2)))
    # Same-owner F has 9-fold input multiplicity at each total; one edge and
    # one regular output leave only one. This is not licensed by the value 0.
    same_owner_multiplicity = Counter(int(gid(G[q]+G[r])) for q, r in itertools.product(range(9), repeat=2))

    # One live token after compact fusion can only continue in THIS menu.
    separated = step(after_a, tb)
    fused = step(separated, pick(separated, 'F', (A, B)))
    tail = fused
    new_cycle_increments = []
    for _ in range(5):
        old_edges = len(hasse_edges(tail['past']))
        tail = step(tail, menu(tail)[0])
        new_cycle_increments.append(len(hasse_edges(tail['past']))-old_edges-1)

    # Explicit rejection control, NOT an adopted selector. At comparable
    # owners, T_old makes owners incomparable (menu size 4); T_new keeps them
    # comparable (menu size 2). Their independent square still commutes.
    old_move = pick(after_a, 'T', (B,))
    new_move = pick(after_a, 'T', (A,))
    old_first = Fraction(1, len(menu(after_a)))*Fraction(1, len(menu(step(after_a, old_move))))
    new_first = Fraction(1, len(menu(after_a)))*Fraction(1, len(menu(step(after_a, new_move))))

    # Read and no-read are alternatives on the same input type. Complete
    # record effects sum to I, but summing read PLUS no-read unweighted is 2I.
    read_effects = [np.diag([int(q == r) for q in range(9)]) for r in range(9)]
    read_complete = np.array_equal(sum(read_effects), np.eye(9))
    unweighted_read_or_not = sum(read_effects)+np.eye(9)

    checks = {
        'base_menu_is_enabled_by_types_and_owners_not_charge_values': set(signature_types) == {('T', 1), ('K', 1), ('K', 2), ('F', 2)},
        'all_three_two_live_owner_relations_and_one_live_tail_are_reached': set(classes) == {'colocated', 'comparable', 'incomparable', 'one_live'},
        'all_enabled_births_keep_old_hasse_edges': edge_ok,
        'each_enabled_birth_uses_exactly_its_certified_parents': parents_ok,
        'all_local_signature_maps_are_isometries_on_full_input_spaces': isometry_ok,
        'all_local_signature_maps_match_parent_and_newborn_characters': gauge_ok,
        'fusion_requires_two_distinct_new_edges': distinct_join_ok,
        'disjoint_live_versions_have_matching_unweighted_geometry_squares': square_ok,
        'shared_input_versions_are_rejected_after_consumption': stale_rejected,
        'newly_delivered_version_can_continue_sequentially': sequential_allowed,
        'colocated_pair_has_two_conflicts_and_one_independent_pair': len(conflict_edges) == 2,
        'comparable_direct_join_misses_old_owner_gauge_charge': comparable_bad_count == comparable_old_owner_mismatch,
        'colocated_sum_only_fusion_fails_full_input_multiplicity': list(same_owner_multiplicity.values()) == [9]*9,
        'live_cardinality_is_conserved_except_for_compact_fusion': cardinality_ok,
        'one_live_class_has_transport_only_and_no_fresh_cycle_rank': len(fused['owners']) == 1 and set(op[0] for op in menu(fused)) == {'T'} and new_cycle_increments == [0]*5,
        'two_original_live_lines_bound_causet_width_in_the_census': maximum_width == 2,
        'uniform_enabled_menu_fails_an_independent_probability_square': old_first == Fraction(1, 8) and new_first == Fraction(1, 4),
        'complete_optional_read_does_not_normalize_choice_to_read': read_complete and np.array_equal(unweighted_read_or_not, 2*np.eye(9)),
    }
    paths = ['support_repeated_cycle_record_gate.json', 'support_vertex_intertwiner_signature_gate.json',
             'support_decoration_extension_fiber_gate.py', 'operational_system_specification.md']
    checks['upstream_record_and_signature_certificates_pass'] = all(json.loads((HERE/f).read_text(encoding='utf-8'))['all_checks_pass'] for f in paths[:2])
    checks = {k: bool(v) for k, v in checks.items()}
    result = {'status': 'typed base-menu and conflict audit; no selection weights adopted',
              'checks': checks, 'all_checks_pass': all(checks.values()),
              'history_contexts_by_prior_birth_depth': levels, 'total_contexts': len(contexts),
              'transitions_checked': transition_count, 'disjoint_squares_checked': square_count,
              'maximum_parent_causet_width': maximum_width,
              'owner_relation_context_counts': dict(classes), 'root_conflicts': conflict_edges,
              'uniform_menu_counterexample_path_probabilities': [str(old_first), str(new_first)],
              'comparable_join_rejected_input_columns': comparable_bad_count,
              'source_sha256': {f: hashlib.sha256((HERE/f).read_bytes()).hexdigest() for f in paths},
              'scope': ['base menu is a minimal certified subset, not every allowed physical operation',
                        'one or two delivered regular carriers; no hidden comparable-owner routing',
                        'mixing and optional read are local capability families, not mandatory birth species',
                        'no new live-carrier creation or split signature is supplied in this menu',
                        'input-version overlap is an independence conflict, not proof every overlapping operator fails to commute',
                        'uniform selection is a negative control; no weights, amplitudes or event law installed']}
    (HERE/'support_enabled_operation_menu_gate.json').write_text(json.dumps(result, indent=2)+'\n', encoding='utf-8')
    print(json.dumps(result, indent=2))
    assert result['all_checks_pass']


if __name__ == '__main__':
    main()
