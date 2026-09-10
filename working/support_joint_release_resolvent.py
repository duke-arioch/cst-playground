"""Joint central two-sided release from BASE; exact split-resolvent matching gate.

This is a supplied scalar supporting law, not a C_r construction or CP lift.
Only generated certificate output is written by this script.
"""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations
from pathlib import Path
import hashlib
import json

from support_split_occurrence_normalization_gate import menu, pick, step, shape, incomparable
from support_pair_contact_sectors import BASE, extension_orders, fingerprint

HERE = Path(__file__).resolve().parent
KINDS = ('U', 'C', 'I', 'L', 'R')
LAM = Q(5)
KAPPA = Q(3, 2)


def solve(a, b):
    rows = [list(map(Q, row)) + [Q(v)] for row, v in zip(a, b)]
    n = len(rows)
    for col in range(n):
        pivot = next(i for i in range(col, n) if rows[i][col])
        rows[col], rows[pivot] = rows[pivot], rows[col]
        d = rows[col][col]
        rows[col] = [v/d for v in rows[col]]
        for i in range(n):
            if i != col:
                d = rows[i][col]
                rows[i] = [v-d*w for v, w in zip(rows[i], rows[col])]
    return [row[-1] for row in rows]


def mv(a, v):
    return [sum(x*y for x, y in zip(row, v)) for row in a]


def resolvent(m, lam, v):
    return solve([[lam*(i == j)-m[i][j] for j in range(len(m))]
                  for i in range(len(m))], v)


def potentials():
    # U: unbranched C; C: co-owned; I: incomparable;
    # L/R: the named port is the upper owner. Matrix entries sum raw actions.
    m = [[Q(v) for v in row] for row in (
        (1, 1, 0, 0, 0),
        (0, KAPPA, 0, 1, 1),
        (0, KAPPA, 2, 0, 0),
        (0, 0, 1, 1, 0),
        (0, 0, 1, 0, 1))]
    # After the cross: left T has raw weight 2, right T 1, B T 1.
    x = [Q(0), Q(2, 3), Q(1), Q(1, 2), Q(2, 3)]
    source = [Q(0), x[3], x[2], x[3], x[2]]
    k = resolvent(m, LAM-1, source)  # B T contributes one diagonal unit.
    f = resolvent(m, LAM, k)        # F-output split has raw weight one.
    d = resolvent(m, LAM, [a+b for a, b in zip(k, f)])
    assert all(v > 0 for vec in (k, f, d) for v in vec)
    return m, {'D': d, 'F': f, 'K': k, 'X': x}, source


M, H, SOURCE = potentials()
# Data are recoverable logical names and phase, not extra physical records:
# (phase, current logical left, right or None, core A or fused, core B or None)
INITIAL = ('D', 'C', None, 'A', 'B')


def relation(state, data):
    _, left, right, _, _ = data
    if right is None:
        return 0
    live = dict(state[1]); u, v = live[left], live[right]
    if u == v:
        return 1
    if incomparable(state[0], u, v):
        return 2
    return 3 if state[0][u] >> v & 1 else 4


def potential(state, data):
    return H[data[0]][relation(state, data)]


def raw_row(state, data):
    phase, left, right, ca, cb = data
    out = {}

    def add(kind, names, weight, nxt=data):
        action = pick(state, kind, tuple(sorted(names)))
        assert action not in out
        out[action] = (Q(weight), nxt)

    add('T', (left,), 2 if phase == 'X' else 1)
    if right is None:
        add('S', (left,), 1, (phase, 'S0('+left+')', 'S1('+left+')', ca, cb))
    else:
        add('T', (right,), 1)
        rel = relation(state, data)
        if rel in (1, 2):
            add('Kc' if rel == 1 else 'Ki', (left, right), KAPPA)
    if phase == 'D':
        add('Ki', (ca, cb), 1, ('K', left, right, ca, cb))
        fused = 'F('+','.join(sorted((ca, cb)))+')'
        add('F', (ca, cb), 1, ('F', left, right, fused, None))
    elif phase == 'F':
        add('S', (ca,), 1, ('K', left, right, 'S0('+ca+')', 'S1('+ca+')'))
    elif phase == 'K':
        add('T', (cb,), 1)
        if right is not None:
            fused = 'F('+','.join(sorted((ca, left)))+')'
            add('F', (ca, left), 1, ('X', fused, right, None, cb))
    elif phase == 'X':
        add('T', (cb,), 1)
    else:
        raise AssertionError(phase)
    return out


def row(state, data):
    h = potential(state, data)
    result = {a: (w*potential(step(state, a), nd)/(LAM*h), nd)
              for a, (w, nd) in raw_row(state, data).items()}
    assert all(p > 0 for p, _ in result.values())
    assert sum(p for p, _ in result.values()) == 1, (data, relation(state, data), result)
    return result


def run(word):
    state, data, mass, marks, raw = BASE, INITIAL, Q(1), (), Q(1)
    for kind, names in word:
        action = pick(state, kind, tuple(sorted(names)))
        choices = row(state, data)
        if action not in choices:
            return Q(0), state, data, marks, raw
        w, _ = raw_row(state, data)[action]
        p, data = choices[action]
        mass *= p; raw *= w; marks += (action,)
        state = step(state, action)
    assert mass == raw*potential(state, data)/(LAM**len(word)*potential(BASE, INITIAL))
    return mass, state, data, marks, raw


def main():
    counts = Counter()
    frontier = [(BASE, INITIAL)]
    for depth in range(6):
        following = []
        for state, data in frontier:
            choices = row(state, data)
            counts['normalized_rows'] += 1
            for x, y in combinations(menu(state), 2):
                if set(x[1]) & set(y[1]):
                    continue
                masses, products, ends = [], [], []
                for a, c in ((x, y), (y, x)):
                    if a not in choices:
                        masses.append(Q(0)); products.append(Q(0)); ends.append(None)
                        continue
                    pa, da = choices[a]; sa = step(state, a)
                    pc, dc = row(sa, da).get(c, (Q(0), None))
                    masses.append(pa*pc); ends.append(dc)
                    wa = raw_row(state, data)[a][0]
                    wc = raw_row(sa, da).get(c, (Q(0), None))[0]
                    products.append(wa*wc)
                assert masses[0] == masses[1], (depth, data, x, y, masses)
                assert products[0] == products[1]
                if masses[0]:
                    assert ends[0] == ends[1]
                n = len(state[0]); rename = dict(enumerate(range(n+2)))
                rename[n], rename[n+1] = n+1, n
                assert shape(step(step(state, x), y)) == shape(step(step(state, y), x), rename)
                counts['native_disjoint_squares'] += 1
                counts['zero_squares'] += masses[0] == 0
            following += [(step(state, a), nd) for a, (_, nd) in choices.items()]
        frontier = following
    left, right = 'S0(C)', 'S1(C)'
    merged = 'F(A,S0(C))'
    word = (('S', ('C',)), ('Kc', (left, right)), ('T', (left,)),
            ('T', (right,)), ('Ki', ('A', 'B')), ('F', ('A', left)),
            ('T', ('B',)), ('Ki', (merged, right)), ('Kc', (merged, right)))
    mass, state, data, marks, _ = run(word)
    assert mass > 0
    expected = fingerprint(state, marks, tuple(range(len(marks))))
    orders = extension_orders(state[0])
    for order in orders:
        mr, sr, dr, ar, _ = run(tuple(marks[j][:2] for j in order))
        assert mr == mass and dr == data
        assert fingerprint(sr, ar, order) == expected
    # An explicit former activation square, now from the original boundary.
    pre = (('S', ('C',)),)
    square = [run(pre+(('Ki', ('A', 'B')), ('T', (left,))))[0],
              run(pre+(('T', (left,)), ('Ki', ('A', 'B'))))[0]]
    assert square[0] == square[1] > 0
    contexts = [(), pre, pre+(('T', (left,)),),
                pre+(('T', (right,)),), pre+(('T', (left,)), ('T', (right,)))]
    ratios = []
    for prefix in contexts:
        hk = run(prefix+(('Ki', ('A', 'B')),))[0]
        hf = run(prefix+(('F', ('A', 'B')),))[0]
        assert hk > 0 and hf > 0
        ratios.append({'outside_prefix': prefix, 'Ki_over_F': str(hk/hf)})
    kv = H['K']; fv = H['F']; mk = mv(M, kv)
    eigen_ratios = [x/y for x, y in zip(mk, kv)]
    assert len(set(eigen_ratios)) > 1
    assert len({z['Ki_over_F'] for z in ratios}) > 1
    assert all(LAM*fv[i]-mv(M, fv)[i] == kv[i] for i in range(5))
    # Positive matching control: an eigenvector of M. M has eigenvalue 3.
    eigen = [Q(1, 3), Q(2, 3), Q(1), Q(1, 2), Q(1, 2)]
    assert mv(M, eigen) == [3*x for x in eigen]
    inserted = resolvent(M, LAM, eigen)
    assert inserted == [x/2 for x in eigen]
    # Family-level common-eigenvector obstruction on the four split states:
    # U_L fixes I,L and sends R to I. A positive U_L eigenvector must have
    # eigenvalue 1 and h_R=h_I. The R row of M then forces eigenvalue u+v;
    # the I row forces kappa*h_C=0. Positive kappa and h_C contradict this.
    family_controls = []
    for u, v, kappa in ((Q(1), Q(1), Q(3, 2)),
                        (Q(2), Q(3), Q(2, 7)), (Q(2), Q(3), Q(0))):
        forced_from_R = u+v
        required_excess_at_I = kappa  # h_C=1 illustrates the exact residual.
        family_controls.append({'u': str(u), 'v': str(v), 'kappa': str(kappa),
                                'forced_spectator_eigenvalue': str(forced_from_R),
                                'incomparable_row_residual_at_unit_h': str(required_excess_at_I)})
        if not kappa:
            m4 = ((0, 0, u, v), (0, u+v, 0, 0),
                  (0, v, u, 0), (0, u, 0, v))
            assert mv(m4, [Q(1)]*4) == [u+v]*4
    cross_rates = {KINDS[i]: SOURCE[i]/(LAM*kv[i]) for i in range(1, 5)}
    assert len(set(cross_rates.values())) > 1
    # A row-sum upper bound below lambda proves the transient resolvents
    # are convergent positive series, independently of the finite census.
    assert max(map(sum, M))+1 == Q(9, 2) < LAM
    checks = {
        'positive_potentials_solve_joint_rows': True,
        'all_native_raw_and_normalized_disjoint_squares_pass': counts['native_disjoint_squares'] > 0,
        'zero_support_squares_checked': counts['zero_squares'] > 0,
        'original_boundary_release_cross_and_rejoin_positive': mass > 0,
        'all_full_endpoint_presentations_equal_from_original_BASE': len(orders) > 1,
        'earlier_join_transport_activation_defect_removed': square[0] == square[1] > 0,
        'strict_transient_resolvent_bound': max(map(sum, M))+1 < LAM,
        'inserted_split_resolvent_identity': True,
        'constant_Ki_F_matching_rejected_for_this_family': len(set(eigen_ratios)) > 1,
        'eigenvector_matching_positive_control': inserted == [x/2 for x in eigen],
        'cross_contact_total_is_state_dependent': len(set(cross_rates.values())) > 1,
        'common_eigenvector_obstruction_and_zero_synchronization_control': True,
    }
    result = {
        'status': 'joint original-boundary central law passes; fixed-coefficient split partner fails C_r',
        'checks': checks, 'all_checks_pass': all(checks.values()), 'counts': dict(counts),
        'lambda': str(LAM), 'spectator_raw_matrix': [[str(x) for x in row] for row in M],
        'potentials': {name: dict(zip(KINDS, map(str, vec))) for name, vec in H.items()},
        'release_cross_fixture': {'births': len(word), 'presentations': len(orders), 'each_history_mass': str(mass)},
        'original_boundary_Ki_transport_square': list(map(str, square)),
        'protected_context_ratios': ratios,
        'spectator_eigenvector_test_Mv_over_v': dict(zip(KINDS, map(str, eigen_ratios))),
        'cross_rates_after_split': {k: str(v) for k, v in cross_rates.items()},
        'family_common_eigenvector_controls': family_controls,
        'scope': ['normalized nonnegative central scalar law from unchanged original BASE',
                  'finite logical relation quotient used only for a supplied supporting example',
                  'cross target, raw weights, restricted menu and harmonic boundary data are choices',
                  'does not belong to any C_r with constant core coefficients; no full-support or CP/QG claim',
                  'family no-go: one-way left-channel conversion, fixed raw coefficients, F then obligatory S into the identical K continuation',
                  'zero-synchronization common-eigenvector control concerns the split block, not the original-boundary full model',
                  'all-depth proof is harmonic telescoping and positive resolvents, not depth extrapolation'],
        'source_sha256': {f: hashlib.sha256((HERE/f).read_bytes()).hexdigest() for f in
            ('support_joint_release_resolvent.py', 'support_pair_contact_sectors.py',
             'support_split_occurrence_normalization_gate.py')},
    }
    (HERE/'support_joint_release_resolvent.json').write_text(json.dumps(result, indent=2)+'\n')
    print(json.dumps(result, indent=2))


if __name__ == '__main__':
    main()
