"""Cut consistency and spectators: a priced capped control and an obstruction.

No cap, sector isolation, or selector is adopted. Exact rational diagnostics.
"""
from collections import Counter
from fractions import Fraction
import hashlib
import itertools
import json
from pathlib import Path

from support_split_occurrence_normalization_gate import (
    menu, step, pick, shape, incomparable, weight,
)

HERE = Path(__file__).resolve().parent
ONE = ((0,), (('A', 0),))
WEIGHTS = (1, 1, 1, 1, 2)
PHI = {'one': 1, 'colocated': 2, 'comparable': 2, 'incomparable': 4}
LAMBDA = 3
CLASSES = tuple(PHI)


def active_class(state):
    owners = [u for _, u in state[1]]
    if len(owners) == 1:
        return 'one'
    assert len(owners) == 2
    if owners[0] == owners[1]:
        return 'colocated'
    return 'incomparable' if incomparable(state[0], *owners) else 'comparable'


def capped_menu(state):
    return tuple(a for a in menu(state) if a[0] != 'S' or len(state[1]) < 2)


def phi(state):
    return PHI[active_class(state)]


def probability(state, action):
    assert action in capped_menu(state)
    return Fraction(weight(action, WEIGHTS)*phi(step(state, action)), LAMBDA*phi(state))


def product_menu(pair):
    return tuple((i, a) for i in (0, 1) for a in capped_menu(pair[i]))


def product_step(pair, action):
    i, a = action
    assert action in product_menu(pair)
    result = list(pair)
    result[i] = step(pair[i], a)
    return tuple(result)


def product_probability(pair, action):
    i, a = action
    return probability(pair[i], a)/2


def main():
    checks = {}
    # Exact positive eigenfunction for a declared two-carrier cap.
    expected_matrix = [[1, 1, 0, 0], [0, 1, 2, 0], [0, 0, 1, 1], [2, 1, 0, 2]]
    checks['four_class_positive_eigenfunction_identity_is_exact'] = all(
        sum(row[j]*PHI[c] for j, c in enumerate(CLASSES)) == LAMBDA*PHI[CLASSES[i]]
        for i, row in enumerate(expected_matrix))
    levels = [[(ONE, Fraction(1), 1)]]
    closure = normalization = positivity = squares = telescope = True
    square_count = 0
    class_rows = {}
    for depth in range(6):
        fresh = []
        for state, mass, raw in levels[-1]:
            actions = capped_menu(state)
            normalization &= sum(probability(state, a) for a in actions) == 1
            positivity &= all(probability(state, a) > 0 for a in actions)
            row = Counter()
            for a in actions:
                nxt = step(state, a)
                row[active_class(nxt)] += weight(a, WEIGHTS)
                fresh.append((nxt, mass*probability(state, a), raw*weight(a, WEIGHTS)))
            actual = [row[c] for c in CLASSES]
            closure &= actual == expected_matrix[CLASSES.index(active_class(state))]
            class_rows[active_class(state)] = actual
            for a, b in itertools.combinations(actions, 2):
                if set(a[1]) & set(b[1]):
                    continue
                ab, ba = step(step(state, a), b), step(step(state, b), a)
                n = len(state[0])
                rename = dict(enumerate(range(n+2)))
                rename[n], rename[n+1] = n+1, n
                squares &= shape(ab) == shape(ba, rename)
                squares &= probability(state, a)*probability(step(state, a), b) == probability(state, b)*probability(step(state, b), a)
                square_count += 1
        levels.append(fresh)
        telescope &= sum(m for _, m, _ in fresh) == 1
        telescope &= sum(raw*phi(s) for s, _, raw in fresh) == LAMBDA**(depth+1)*phi(ONE)
        telescope &= all(m == Fraction(raw*phi(s), LAMBDA**(depth+1)*phi(ONE)) for s, m, raw in fresh)
    checks['capped_active_classes_close_under_every_censused_action'] = closure and len(class_rows) == 4
    checks['capped_rows_are_strictly_positive_and_normalized'] = normalization and positivity
    checks['capped_independent_squares_match'] = squares and square_count > 0
    checks['compatible_terminal_weights_telescope_at_all_six_cuts'] = telescope

    sa, ta = pick(ONE, 'S', ['A']), pick(ONE, 'T', ['A'])
    first_split = []
    # Track the first event explicitly; do not infer marginals from names.
    for horizon in range(1, 7):
        tail = [(step(ONE, sa), weight(sa, WEIGHTS))]
        for _ in range(horizon-1):
            tail = [(step(s, a), raw*weight(a, WEIGHTS)) for s, raw in tail for a in capped_menu(s)]
        first_split.append(Fraction(sum(raw*phi(s) for s, raw in tail), LAMBDA**horizon*phi(ONE)))
    checks['first_split_marginal_is_two_thirds_at_every_tested_cut'] = first_split == [Fraction(2, 3)]*6

    # Two explicitly isolated capped sectors: no cross-sector join capability.
    product_levels = [[((ONE, ONE), Fraction(1))]]
    product_normalization = product_squares = spectator_odds = product_mass = True
    cross_count = internal_count = 0
    for depth in range(4):
        fresh = []
        for pair, mass in product_levels[-1]:
            actions = product_menu(pair)
            product_normalization &= sum(product_probability(pair, a) for a in actions) == 1
            for i in (0, 1):
                local = capped_menu(pair[i])
                for a, b in itertools.combinations(local, 2):
                    spectator_odds &= product_probability(pair, (i, a))/product_probability(pair, (i, b)) == probability(pair[i], a)/probability(pair[i], b)
            for a, b in itertools.combinations(actions, 2):
                if a[0] == b[0] and set(a[1][1]) & set(b[1][1]):
                    continue
                pa, pb = product_step(pair, a), product_step(pair, b)
                product_squares &= product_probability(pair, a)*product_probability(pa, b) == product_probability(pair, b)*product_probability(pb, a)
                if a[0] != b[0]:
                    cross_count += 1
                    product_squares &= product_step(pa, b) == product_step(pb, a)
                else:
                    internal_count += 1
            for a in actions:
                fresh.append((product_step(pair, a), mass*product_probability(pair, a)))
        product_levels.append(fresh)
        product_mass &= sum(m for _, m in fresh) == 1
        product_mass &= all(m > 0 for _, m in fresh)
    checks['isolated_product_rows_and_finite_path_masses_normalize'] = product_normalization and product_mass
    checks['isolated_product_internal_and_cross_sector_squares_pass'] = product_squares and cross_count > 0 and internal_count > 0
    checks['isolated_spectator_preserves_all_local_choice_odds'] = spectator_odds
    checks['spectator_reduces_absolute_choice_probability_not_local_odds'] = product_probability((ONE, ONE), (0, sa)) == Fraction(1, 3) and probability(ONE, sa) == Fraction(2, 3)

    # Uncapped flat-terminal control: genuinely noninteracting deterministic
    # transport clock contributes one choice but no cross-sector operations.
    uniform = (1, 1, 1, 1, 1)
    total = lambda s: sum(weight(a, uniform) for a in menu(s))
    z_split, z_transport = total(step(ONE, sa)), total(step(ONE, ta))
    isolated_flat_odds = Fraction(z_split, z_transport)
    spectator_flat_odds = Fraction(z_split+1, z_transport+1)
    checks['uncapped_flat_terminal_odds_change_under_isolated_clock_spectator'] = isolated_flat_odds == Fraction(5, 2) and spectator_flat_odds == 2

    # In the uncapped menu, arbitrary N pairwise incomparable live owners
    # can be reached. Each T preserves the complete active owner relation
    # and carrier lineage identities, though it changes the native archive.
    witnesses = []
    for n in range(1, 9):
        s = ONE
        for _ in range(n-1):
            s = step(s, pick(s, 'S', [s[1][0][0]]))
        for token, _ in list(s[1]):
            s = step(s, pick(s, 'T', [token]))
        owners = [u for _, u in s[1]]
        is_antichain = all(incomparable(s[0], u, v) for u, v in itertools.combinations(owners, 2))
        self_transports = 0
        for a in menu(s):
            if a[0] == 'T':
                nxt = step(s, a)
                next_owners = [u for _, u in nxt[1]]
                self_transports += (tuple(t for t, _ in s[1]) == tuple(t for t, _ in nxt[1]) and
                                    all(incomparable(nxt[0], u, v) for u, v in itertools.combinations(next_owners, 2)))
        witnesses.append({'live_count': n, 'antichain': is_antichain, 'active_self_transports': self_transports,
                          'split_choices': sum(a[0] == 'S' for a in menu(s))})
    checks['uncapped_antichain_witnesses_have_N_active_self_transports'] = all(r['antichain'] and r['active_self_transports'] == r['live_count'] for r in witnesses)
    checks['uncapped_witnesses_also_have_positive_split_successors'] = all(r['split_choices'] == r['live_count'] for r in witnesses)
    # Explicit guard: the positive example deletes S when two are live.
    capped_after_split = step(ONE, sa)
    checks['positive_control_explicitly_excludes_uncapped_two_live_splits'] = len(menu(capped_after_split))-len(capped_menu(capped_after_split)) == 2

    paths = ['support_split_occurrence_normalization_gate.json', 'support_split_occurrence_normalization_gate.py']
    checks['upstream_occurrence_certificate_passes'] = json.loads((HERE/paths[0]).read_text())['all_checks_pass']
    result = {'status': 'cut-consistent spectator-compatible capped control; no stationary active-front eigenfunction for unbounded full-positive menu',
              'checks': {k: bool(v) for k, v in checks.items()}, 'all_checks_pass': bool(all(checks.values())),
              'capped_weights_T_S_Kc_Ki_F': WEIGHTS, 'class_order': CLASSES, 'transfer_matrix': expected_matrix,
              'positive_eigenvector': PHI, 'eigenvalue': LAMBDA,
              'capped_history_counts': [len(x) for x in levels], 'capped_square_count': square_count,
              'first_split_marginals_at_cuts_1_to_6': list(map(str, first_split)),
              'isolated_product_history_counts': [len(x) for x in product_levels],
              'product_cross_sector_squares': cross_count, 'product_internal_squares': internal_count,
              'flat_terminal_S_over_T_odds_without_and_with_clock': [str(isolated_flat_odds), str(spectator_flat_odds)],
              'uncapped_antichain_controls': witnesses,
              'source_sha256': {f: hashlib.sha256((HERE/f).read_bytes()).hexdigest() for f in paths},
              'scope': ['cap of two live carriers per sector and cross-sector isolation are supplied diagnostic restrictions, not adopted programme rules',
                        'weights and compatible boundary eigenvector are supplied, not uniquely selected',
                        'uncapped obstruction assumes H_n=lambda^(-n) phi(active context), finite constant lambda, positive constant T weight and positive phi',
                        'birth-grade-dependent or archive-dependent continuation families are not excluded',
                        'spectator odds test on explicitly isolated sectors is not full Bell causality on the unrestricted menu',
                        'an event-count law is not a derived physical-time, geometry, or quantum-gravity model']}
    (HERE/'support_cut_spectator_continuation_gate.json').write_text(json.dumps(result, indent=2)+'\n')
    print(json.dumps(result, indent=2))
    assert result['all_checks_pass']


if __name__ == '__main__':
    main()
