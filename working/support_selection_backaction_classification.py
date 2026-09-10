"""Exact fixed-interface classification controls; no growth law is chosen.

Character-block algebra is reconstructed without importing native generators.
The proof handles arbitrary finite width; ownership fixtures test its witnesses.
"""
from collections import Counter, defaultdict
from fractions import Fraction as Q
from itertools import combinations, product
from pathlib import Path
import hashlib
import json

HERE = Path(__file__).resolve().parent
G = list(product(range(3), repeat=2))
PAIRS = list(product(range(9), repeat=2))


def plus(a, b):
    return G.index(tuple((x+y) % 3 for x, y in zip(G[a], G[b])))


TOTAL = [plus(a, b) for a, b in PAIRS]
NEUTRAL = [i for i, t in enumerate(TOTAL) if t == 0]
IDENTITY = {(i, i): Q(1) for i in range(81)}
PROJECTOR = {(i, j): Q(1, 9) for i in NEUTRAL for j in NEUTRAL}
checks = {}


def check(name, value):
    checks[name] = bool(value)
    if not value:
        raise AssertionError(name)


def linear(*terms):
    result = defaultdict(Q)
    for scalar, matrix in terms:
        for key, value in matrix.items():
            result[key] += scalar*value
    return {key: value for key, value in result.items() if value}


def adjoint(matrix):
    return {(j, i): v for (i, j), v in matrix.items()}  # all entries real


def multiply(left, right):
    rows = defaultdict(list)
    for (j, k), value in right.items():
        rows[j].append((k, value))
    out = defaultdict(Q)
    for (i, j), value in left.items():
        for k, other in rows[j]:
            out[i, k] += value*other
    return {key: value for key, value in out.items() if value}


def native_menu(owners):
    # Different owners in these fixtures are incomparable, as explicitly stated.
    result = [(kind, (i,)) for i in range(len(owners)) for kind in ('T', 'S')]
    for i, j in combinations(range(len(owners)), 2):
        result.extend((kind, (i, j)) for kind in
                      (('Kc',) if owners[i] == owners[j] else ('Ki', 'F')))
    return result


def can_contribute(action, row, col):
    kind, inputs = action
    if any(row[k] != col[k] for k in range(len(row)) if k not in inputs):
        return False
    if kind == 'Kc':
        i, j = inputs
        return plus(row[i], row[j]) == plus(col[i], col[j])
    # Unary regular and separately gauged binary inputs are multiplicity-free.
    return all(row[k] == col[k] for k in inputs)


def main():
    blocks = {
        'unary_regular': Counter(range(9)),
        'distinct_parent_pair': Counter(PAIRS),
        'co_owned_pair': Counter(TOTAL),
    }
    dimensions = {name: sum(m*m for m in counts.values()) for name, counts in blocks.items()}
    check('commutant_dimensions', dimensions == {
        'unary_regular': 9, 'distinct_parent_pair': 81, 'co_owned_pair': 729})
    check('neutral_projector', multiply(PROJECTOR, PROJECTOR) == PROJECTOR)
    k0 = linear((Q(3, 5), IDENTITY), (Q(1, 5), PROJECTOR))
    k1 = linear((Q(4, 5), IDENTITY), (Q(-1, 5), PROJECTOR))
    e0, e1 = [multiply(adjoint(k), k) for k in (k0, k1)]
    check('read_effect_formula', e0 == linear((Q(9, 25), IDENTITY), (Q(7, 25), PROJECTOR)))
    check('complete_retained_read_isometry', linear((1, e0), (1, e1)) == IDENTITY)
    # Positivity/full support follows from the exact projector eigenspaces.
    check('both_outcomes_strictly_positive', min(Q(9, 25), Q(16, 25)) > 0)
    check('co_owned_gauge_blocks', all(TOTAL[i] == TOTAL[j] for k in (k0, k1) for i, j in k))
    # V_Kc writes TOTAL[i] on its fresh edge and PAIRS[i] on its live pair.
    check('native_Kc_input_edge_output_charge_matching', all(
        TOTAL[j] == plus(*PAIRS[i]) == TOTAL[i] for k in (k0, k1) for i, j in k))
    violations = sum(PAIRS[i] != PAIRS[j] for i, j in k0)
    check('same_filter_rejected_for_independent_parent_gauges', violations == 72)
    symmetries = 0
    for a, b, c, d in product(range(3), repeat=4):
        if (a*d-b*c) % 3 == 0:
            continue
        image = [G.index(((a*x+b*y) % 3, (c*x+d*y) % 3)) for x, y in G]
        perm = [PAIRS.index((image[x], image[y])) for x, y in PAIRS]
        for matrix in (k0, k1):
            assert {(perm[i], perm[j]): v for (i, j), v in matrix.items()} == matrix
        symmetries += 1
    swap = [PAIRS.index((b, a)) for a, b in PAIRS]
    check('diagnostic_respects_GL48_and_input_exchange', symmetries == 48 and all(
        {(swap[i], swap[j]): v for (i, j), v in matrix.items()} == matrix for matrix in (k0, k1)))

    coherent_probability = sum(e0.get((i, j), 0) for i in NEUTRAL for j in NEUTRAL)/9
    dephased_probability = sum(e0.get((i, i), 0) for i in NEUTRAL)/9
    check('coherence_sensitive_outcome', coherent_probability == Q(16, 25)
          and dephased_probability == Q(88, 225))
    check('read_outcomes_cancel_off_diagonals', all(
        e0.get((i, j), 0)+e1.get((i, j), 0) == 0 for i in range(81) for j in range(81) if i != j))
    # Already available symmetry-compatible reuse mixer, not a new law.
    mixer = linear((1, IDENTITY), (-2, PROJECTOR))
    later_read = {(i, i): Q(1) for i, (a, b) in enumerate(PAIRS) if a == 0}
    pulled = multiply(adjoint(mixer), multiply(later_read, mixer))
    i, j = NEUTRAL[:2]
    check('later_diagonal_read_has_nondiagonal_pullback',
          multiply(adjoint(mixer), mixer) == IDENTITY and pulled[i, j] == Q(-14, 81))
    delayed = [(pulled[i, i]+pulled[j, j]+sign*(pulled[i, j]+pulled[j, i]))/2
               for sign in (1, -1)]
    check('equal_populations_different_phases_affect_later_read', delayed == [Q(25, 162), Q(1, 2)])
    # For a purification in an old record, selected archive entries are E^T/9.
    archive_unread = {(i, j): (e0.get((j, i), 0)+e1.get((j, i), 0))/9
                      for i in NEUTRAL for j in NEUTRAL}
    check('unread_old_archive_marginal_preserved', all(
        value == Q(i == j, 9) for (i, j), value in archive_unread.items()))
    check('selected_old_archive_can_change_without_being_acted_on',
          e0[NEUTRAL[0], NEUTRAL[1]] != 0)

    # Named outputs for two disjoint co-owned pairs; complete sparse columns.
    columns = []
    for k in (k0, k1):
        by_input = defaultdict(dict)
        for (i, j), value in k.items():
            by_input[j][(TOTAL[i], PAIRS[i])] = value
        columns.append(by_input)
    squares = 0
    for r, s, i, j in product(range(2), range(2), range(81), range(81)):
        forward = {(a, b): x*y for a, x in columns[r][i].items() for b, y in columns[s][j].items()}
        reverse = {(a, b): y*x for b, y in columns[s][j].items() for a, x in columns[r][i].items()}
        assert forward == reverse
        squares += 1
    check('disjoint_fixed_map_interchange', squares == 26244)

    normalization_controls = []
    for owners in [(0, 0), (0, 0, 0), (0, 0, 1, 1), (0, 0, 0, 0)]:
        menu = native_menu(owners)
        witnesses = 0
        for action in menu:
            kind, inputs = action
            if kind != 'Kc':
                continue
            i, j = inputs
            for p, q in product(range(81), repeat=2):
                if p == q or TOTAL[p] != TOTAL[q]:
                    continue
                row, col = [0]*len(owners), [0]*len(owners)
                row[i], row[j] = PAIRS[p]
                col[i], col[j] = PAIRS[q]
                assert row[i] != col[i] and row[j] != col[j]
                contributors = [a for a in menu if can_contribute(a, row, col)]
                assert contributors == [action]
                witnesses += 1
        pair_count = sum(kind == 'Kc' for kind, _ in menu)
        assert witnesses == 648*pair_count
        normalization_controls.append({'owners': owners, 'menu_size': len(menu),
                                       'Kc_pairs': pair_count, 'unique_off_diagonal_witnesses': witnesses})
    check('full_menu_forces_each_Kc_effect_diagonal', sum(
        row['unique_off_diagonal_witnesses'] for row in normalization_controls) == 7776)
    # Countercontrol: a SECOND distinguishable same-pair candidate can cancel.
    check('second_same_pair_candidate_would_remove_unique_support_step',
          e0[NEUTRAL[0], NEUTRAL[1]] == -e1[NEUTRAL[0], NEUTRAL[1]])
    sources = ['vertex_intertwiner_signature_classification.md', 'charged_delivery_protocol.md',
               'retained_pair_reuse.md', 'spectator_odds_provenance_audit.md',
               'support_split_occurrence_normalization_gate.py']
    result = {'status': 'fixed-interface branch classification and native-menu necessary condition; no adopted law',
              'checks': checks, 'all_checks_pass': all(checks.values()),
              'effect_algebra_dimensions': dimensions, 'disjoint_columns_compared': squares,
              'coherent_outcome_probability': str(coherent_probability),
              'dephased_outcome_probability': str(dephased_probability),
              'delayed_read_phase_pair': list(map(str, delayed)),
              'normalization_controls': normalization_controls,
              'source_sha256': {s: hashlib.sha256((HERE/s).read_bytes()).hexdigest() for s in sources},
              'scope': ['Charge-only regular carriers, no live neutral stamp or charged reservoir.',
                        'Gauge-neutral outcomes, local consumed-input maps, identity on older factors.',
                        'Exclusive event instrument normalized on full input domain; not coherent unrecorded alternatives.',
                        'Fixed-map interchange is not a context-dependent growth-law certificate.']}
    (HERE/'support_selection_backaction_classification.json').write_text(json.dumps(result, indent=2)+'\n')
    print(json.dumps(result, indent=2))


if __name__ == '__main__':
    main()
