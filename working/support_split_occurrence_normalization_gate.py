"""Exact occurrence-weight audit on an exploratory T/S/K/F menu.

Fixed local weights are a rejected ansatz. Backward continuation weights
are a finite-horizon control, not an adopted infinite growth law.
"""
from collections import Counter
from fractions import Fraction
from functools import lru_cache
import hashlib
import itertools
import json
from pathlib import Path

from support_decoration_extension_fiber_gate import hasse_edges

HERE = Path(__file__).resolve().parent
KINDS = ('T', 'S', 'Kc', 'Ki', 'F')
ROOT = ((0,), (('A', 0), ('B', 0)))


def incomparable(past, u, v):
    return u != v and not (past[u] >> v & 1) and not (past[v] >> u & 1)


@lru_cache(None)
def menu(state):
    past, entries = state
    out = [(k, (t,), (u,)) for t, u in entries for k in ('T', 'S')]
    for (a, u), (b, v) in itertools.combinations(entries, 2):
        if u == v:
            out.append(('Kc', (a, b), (u, v)))
        elif incomparable(past, u, v):
            out.extend((k, (a, b), (u, v)) for k in ('Ki', 'F'))
    return tuple(out)


@lru_cache(None)
def step(state, action):
    if action not in menu(state):
        raise ValueError('disabled operation or stale input version')
    past, entries = state
    live = dict(entries)
    kind, tokens, owners = action
    new = len(past)
    precursor = 0
    for u in owners:
        precursor |= past[u] | (1 << u)
    for t in tokens:
        del live[t]
    if kind == 'S':
        outputs = (f'S0({tokens[0]})', f'S1({tokens[0]})')
    elif kind == 'F':
        outputs = (f'F({tokens[0]},{tokens[1]})',)
    else:
        outputs = tokens
    assert not set(outputs) & set(live)
    for t in outputs:
        live[t] = new
    return past+(precursor,), tuple(sorted(live.items()))


def shape(state, rename=None):
    past, entries = state
    rename = rename or dict(enumerate(range(len(past))))
    relations = tuple(sorted((rename[u], rename[v]) for v, p in enumerate(past)
                             for u in range(len(past)) if p >> u & 1))
    return relations, tuple(sorted((t, rename[u]) for t, u in entries))


def pick(state, kind, tokens):
    return next(a for a in menu(state) if a[:2] == (kind, tuple(tokens)))


def counts(state):
    c = Counter(a[0] for a in menu(state))
    return tuple(c[k] for k in KINDS)


def weight(action, weights):
    return weights[KINDS.index(action[0])]


def local_probability(state, action, weights):
    return Fraction(weight(action, weights), sum(weight(a, weights) for a in menu(state)))


@lru_cache(None)
def continuation(state, remaining, weights):
    if remaining == 0:
        return 1  # explicit flat terminal weight on each ordered path endpoint
    return sum(weight(a, weights)*continuation(step(state, a), remaining-1, weights)
               for a in menu(state))


def finite_probability(state, action, remaining, weights):
    assert remaining > 0
    return Fraction(weight(action, weights)*continuation(step(state, action), remaining-1, weights),
                    continuation(state, remaining, weights))


def main():
    uniform = (1, 1, 1, 1, 1)
    asymmetric = (2, 3, 5, 7, 11)
    sa, tb = pick(ROOT, 'S', ['A']), pick(ROOT, 'T', ['B'])
    after_s, after_t = step(ROOT, sa), step(ROOT, tb)
    count_difference = tuple(a-b for a, b in zip(counts(after_s), counts(after_t)))
    local_paths = [local_probability(ROOT, sa, uniform)*local_probability(after_s, tb, uniform),
                   local_probability(ROOT, tb, uniform)*local_probability(after_t, sa, uniform)]
    # The older two-transport obstruction still exists with S in the menu.
    comparable = step(ROOT, pick(ROOT, 'T', ['A']))
    old = pick(comparable, 'T', ['B'])
    new = pick(comparable, 'T', ['A'])
    old_difference = tuple(a-b for a, b in zip(counts(step(comparable, old)), counts(step(comparable, new))))

    horizon = 4
    levels = [[ROOT]]
    for depth in range(horizon):
        levels.append([step(s, a) for s in levels[-1] for a in menu(s)])
    all_geometry = all_resources = True
    for level in levels[:-1]:
        for state in level:
            for action in menu(state):
                nxt = step(state, action)
                before_edges, after_edges = set(hasse_edges(state[0])), set(hasse_edges(nxt[0]))
                all_geometry &= before_edges <= after_edges and after_edges-before_edges == {(u, len(state[0])) for u in set(action[2])}
                all_resources &= len(nxt[1])-len(state[1]) == (1 if action[0] == 'S' else -1 if action[0] == 'F' else 0)

    finite = {}
    square_geometry = True
    for weights in (uniform, asymmetric):
        normalized = positive = square_equal = True
        square_count = local_failures = 0
        for depth, level in enumerate(levels[:-1]):
            remaining = horizon-depth
            for state in level:
                probs = [finite_probability(state, a, remaining, weights) for a in menu(state)]
                normalized &= sum(probs) == 1
                positive &= all(p > 0 for p in probs)
                if remaining < 2:
                    continue
                for a, b in itertools.combinations(menu(state), 2):
                    if set(a[1]) & set(b[1]):
                        continue
                    ab, ba = step(step(state, a), b), step(step(state, b), a)
                    n = len(state[0])
                    rename = dict(enumerate(range(n+2)))
                    rename[n], rename[n+1] = n+1, n
                    square_geometry &= shape(ab) == shape(ba, rename)
                    pa = finite_probability(state, a, remaining, weights)*finite_probability(step(state, a), b, remaining-1, weights)
                    pb = finite_probability(state, b, remaining, weights)*finite_probability(step(state, b), a, remaining-1, weights)
                    square_equal &= pa == pb
                    local_failures += local_probability(state, a, weights)*local_probability(step(state, a), b, weights) != local_probability(state, b, weights)*local_probability(step(state, b), a, weights)
                    square_count += 1
        # Independently enumerate all depth-four histories and telescope weights.
        frontier = [(ROOT, Fraction(1), 1)]
        telescope = True
        for depth in range(horizon):
            fresh = []
            for state, probability, product in frontier:
                for action in menu(state):
                    fresh.append((step(state, action), probability*finite_probability(state, action, horizon-depth, weights), product*weight(action, weights)))
            frontier = fresh
        z = continuation(ROOT, horizon, weights)
        for _, probability, product in frontier:
            telescope &= probability == Fraction(product, z)
        finite[str(weights)] = {'row_normalization': normalized, 'strict_positivity': positive,
                               'all_independent_squares_equal': square_equal, 'square_count': square_count,
                               'locally_normalized_failed_squares': local_failures,
                               'partition': z, 'complete_path_count': len(frontier),
                               'path_mass': str(sum(p for _, p, _ in frontier)), 'telescoping': telescope}

    horizon_rows = [{'remaining_births': n, 'partition': continuation(ROOT, n, uniform),
                     'split_A_probability': str(finite_probability(ROOT, sa, n, uniform)),
                     'transport_B_probability': str(finite_probability(ROOT, tb, n, uniform))}
                    for n in range(1, 5)]
    finite_two_paths = [finite_probability(ROOT, sa, 2, uniform)*finite_probability(after_s, tb, 1, uniform),
                        finite_probability(ROOT, tb, 2, uniform)*finite_probability(after_t, sa, 1, uniform)]
    # Terminal-one finite measures are not one projectively consistent family:
    # marginalizing the H=2 measure changes the H=1 first-event distribution.
    marginal_sa = sum(finite_probability(ROOT, sa, 2, uniform)*finite_probability(after_s, b, 1, uniform)
                      for b in menu(after_s))
    one_step_sa = finite_probability(ROOT, sa, 1, uniform)
    # Transport-only positive control: fixed N=2 gives constant 1/2 per move.
    transport_only = (1, 0, 0, 0, 0)
    ta = pick(ROOT, 'T', ['A'])
    transport_square = local_probability(ROOT, ta, transport_only)*local_probability(step(ROOT, ta), tb, transport_only) == local_probability(ROOT, tb, transport_only)*local_probability(step(ROOT, tb), ta, transport_only)

    checks = {
        'root_and_successor_menu_counts_match_analytic_witness': counts(ROOT) == (2, 2, 1, 0, 0) and counts(after_s) == (3, 3, 1, 0, 0) and counts(after_t) == (2, 2, 0, 0, 0),
        'split_transport_denominator_difference_is_T_plus_S_plus_Kc': count_difference == (1, 1, 1, 0, 0),
        'uniform_split_transport_paths_are_1_over_35_and_1_over_20': local_paths == [Fraction(1, 35), Fraction(1, 20)],
        'comparable_transport_denominator_difference_is_Ki_plus_F': old_difference == (0, 0, 0, 1, 1),
        'all_censused_births_preserve_old_hasse_edges_and_exact_parents': all_geometry,
        'live_count_changes_only_by_priced_split_and_fusion': all_resources,
        'disjoint_squares_have_same_marked_endpoint_after_newborn_swap': square_geometry,
        'finite_horizon_rows_normalize_exactly': all(r['row_normalization'] for r in finite.values()),
        'finite_horizon_every_enabled_operation_has_positive_probability': all(r['strict_positivity'] for r in finite.values()),
        'finite_horizon_independent_probability_squares_match_exactly': all(r['all_independent_squares_equal'] for r in finite.values()),
        'locally_normalized_control_fails_in_both_weight_families': all(r['locally_normalized_failed_squares'] > 0 for r in finite.values()),
        'full_path_probabilities_telescope_and_sum_to_one': all(r['telescoping'] and r['path_mass'] == '1' for r in finite.values()),
        'two_birth_corrected_witness_has_equal_paths_1_over_27': finite_two_paths == [Fraction(1, 27)]*2,
        'flat_terminal_horizon_family_is_not_projectively_consistent': marginal_sa == Fraction(7, 27) and one_step_sa == Fraction(1, 5) and marginal_sa != one_step_sa,
        'transport_only_control_has_no_normalization_square_obstruction': transport_square,
    }
    paths = ['support_split_composition_gate.json', 'support_enabled_operation_menu_gate.json',
             'support_split_composition_gate.py', 'support_enabled_operation_menu_gate.py',
             'support_decoration_extension_fiber_gate.py']
    checks['upstream_composition_and_menu_certificates_pass'] = all(json.loads((HERE/f).read_text())['all_checks_pass'] for f in paths[:2])
    result = {'status': 'fixed local normalized weights rejected; finite-horizon continuation control passes but is not projectively consistent',
              'checks': {k: bool(v) for k, v in checks.items()}, 'all_checks_pass': bool(all(checks.values())),
              'weight_kind_order': KINDS, 'history_counts_by_birth_depth': [len(x) for x in levels],
              'local_split_transport_path_probabilities': list(map(str, local_paths)),
              'finite_two_birth_path_probabilities': list(map(str, finite_two_paths)),
              'finite_horizon_tests': finite, 'uniform_horizon_dependence': horizon_rows,
              'first_split_marginal_gap_H2_minus_H1': str(marginal_sa-one_step_sa),
              'source_sha256': {f: hashlib.sha256((HERE/f).read_bytes()).hexdigest() for f in paths},
              'scope': ['positive fixed type weights, not all state-dependent or history-dependent selectors, are ruled out by the analytic witness',
                        'finite-horizon correction uses a declared future boundary and counts ordered continuations',
                        'independent-order squares are not a complete Bell-causality, locality, or unlabeled-causet measure certificate',
                        'no infinite-horizon limit, harmonic boundary law, continuum, or occurrence mechanism is derived',
                        'split coefficients remain fixed supplied isometries and do not enter scalar row normalization']}
    (HERE/'support_split_occurrence_normalization_gate.json').write_text(json.dumps(result, indent=2)+'\n')
    print(json.dumps(result, indent=2))
    assert result['all_checks_pass']


if __name__ == '__main__':
    main()
