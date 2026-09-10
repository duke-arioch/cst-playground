"""Side transport-to-fusion conversion: positive local law, failed old interface.

Starts at a fixed post-cross cut with a transported side leaf incomparable
to both primary owners. This is NOT an original-boundary C_r extension.
"""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations
from pathlib import Path
import hashlib
import json

from support_live_spectator_branch import BranchLaw
from support_joint_release_resolvent import resolvent, mv
from support_split_occurrence_normalization_gate import menu, pick, step, shape, incomparable
from support_pair_contact_sectors import BASE, NB, fingerprint

HERE = Path(__file__).resolve().parent
OLD = BranchLaw()
LAM, DELTA, BETA = OLD.lam, OLD.delta, 1-OLD.base.gamma
RIGHT, SIDE, CORE_B = 'S1(C)', 'S1(S0(C))', 'B'
LEFT = 'F(A,S0(S0(C)))'
PREP_WORD = (('S', ('C',)), ('S', ('S0(C)',)), ('T', ('S0(S0(C))',)),
             ('T', (RIGHT,)), ('T', (SIDE,)), ('Ki', ('A', 'B')),
             ('F', ('A', 'S0(S0(C))')))
_, PREP, _, PREP_MARKS = OLD.run(PREP_WORD)
CUT = len(PREP[0])


def rel(state, left):
    live = dict(state[1]); l, r = live[left], live[RIGHT]
    if l == r:
        return 0
    if incomparable(state[0], l, r):
        return 1
    return 2 if state[0][l] >> r & 1 else 3


class Rejoin:
    def __init__(self, rate):
        assert 0 < rate < DELTA
        self.rate = rate
        u = 2-DELTA
        kco, kin = OLD.kc_x, OLD.ki_x
        self.pair = [[Q(v) for v in row] for row in (
            (kco, 0, u, 1), (kin, u+1, 0, 0),
            (0, 1, u, 0), (0, u, 0, 1))]
        self.a = [[v+(BETA+DELTA-rate)*Q(i == j) for j, v in enumerate(row)]
                  for i, row in enumerate(self.pair)]
        self.after = [Q(2, 3), Q(1), Q(1, 2), Q(2, 3)]
        source = [rate*v for v in (Q(1, 2), Q(1), Q(1, 2), Q(1))]
        self.before = resolvent(self.a, LAM, source)
        assert all(v > 0 for v in self.before)
        old = OLD.h['X'][1:]
        assert mv(self.a, old) == [(LAM-rate)*v for v in old]

    def h(self, state, data):
        left, fused = data
        return (self.after if fused else self.before)[rel(state, left)]

    def raw(self, state, data):
        left, fused = data
        out = {}
        def add(kind, names, w, nxt=data):
            action = pick(state, kind, tuple(sorted(names)))
            assert action not in out
            out[action] = (Q(w), nxt)
        add('T', (left,), 2 if fused else 2-DELTA)
        add('T', (RIGHT,), 1)
        add('T', (CORE_B,), BETA)
        q = rel(state, left)
        if q in (0, 1):
            w = Q(3, 2) if fused else OLD.kc_x if q == 0 else OLD.ki_x
            add('Kc' if q == 0 else 'Ki', (left, RIGHT), w)
        if not fused:
            live = dict(state[1])
            assert incomparable(state[0], live[SIDE], live[left])
            assert incomparable(state[0], live[SIDE], live[RIGHT])
            add('T', (SIDE,), DELTA-self.rate)
            joined = 'F('+','.join(sorted((left, SIDE)))+')'
            add('F', (left, SIDE), self.rate, (joined, True))
        return out

    def row(self, state, data):
        h = self.h(state, data)
        out = {a: (w*self.h(step(state, a), nd)/(LAM*h), nd)
               for a, (w, nd) in self.raw(state, data).items()}
        assert sum(p for p, _ in out.values()) == 1
        assert all(p > 0 for p, _ in out.values())
        return out

    def run(self, word):
        state, data, mass, marks, raw = PREP, (LEFT, False), Q(1), (), Q(1)
        for kind, names in word:
            action = pick(state, kind, tuple(sorted(names)))
            choices = self.row(state, data)
            if action not in choices:
                return Q(0), state, data, marks
            raw *= self.raw(state, data)[action][0]
            p, data = choices[action]
            mass *= p; marks += (action,); state = step(state, action)
        assert mass == raw*self.h(state, data)/(LAM**len(word)*self.h(PREP, (LEFT, False)))
        return mass, state, data, marks


def audit(law, counts):
    frontier = [(PREP, (LEFT, False))]
    for _ in range(4):
        following = []
        for state, data in frontier:
            row = law.row(state, data); counts['rows'] += 1
            for x, y in combinations(menu(state), 2):
                if set(x[1]) & set(y[1]):
                    continue
                values, products, ends = [], [], []
                for a, b in ((x, y), (y, x)):
                    if a not in row:
                        values.append(Q(0)); products.append(Q(0)); ends.append(None)
                        continue
                    pa, da = row[a]; sa = step(state, a)
                    pb, db = law.row(sa, da).get(b, (Q(0), None))
                    values.append(pa*pb); ends.append(db)
                    products.append(law.raw(state, data)[a][0]*law.raw(sa, da).get(b, (Q(0), None))[0])
                assert values[0] == values[1] and products[0] == products[1]
                if values[0]:
                    assert ends[0] == ends[1]
                n = len(state[0]); rename = dict(enumerate(range(n+2)))
                rename[n], rename[n+1] = n+1, n
                assert shape(step(step(state, x), y)) == shape(step(step(state, y), x), rename)
                counts['squares'] += 1; counts['zero_squares'] += values[0] == 0
            following += [(step(state, a), nd) for a, (_, nd) in row.items()]
        frontier = following


def orders_after_cut(past):
    deps = [v >> CUT for v in past[CUT:]]
    def walk(done, order):
        if len(order) == len(deps):
            yield order
        for i, need in enumerate(deps):
            if not done >> i & 1 and need & ~done == 0:
                yield from walk(done | 1 << i, order+(i,))
    return list(walk(0, ()))


def local_fingerprint(state, marks, order):
    fixed = tuple(range(CUT-NB))
    return fingerprint(state, PREP_MARKS+marks, fixed+tuple(CUT-NB+i for i in order))


def main():
    counts = Counter(); controls = []
    for rate in (Q(1, 100), Q(1, 16), Q(1, 8), Q(1, 5)):
        law = Rejoin(rate)
        audit(law, counts)
        # Allow an arbitrary overall downstream harmonic scale. Aligning
        # entry I then leaves entry L unequal to its required old value.
        scaled_L = law.before[2]/law.before[1]
        assert scaled_L != Q(1, 2)
        controls.append({'rate': str(rate), 'potential': list(map(str, law.before)),
                         'L_entry_after_I_alignment': str(scaled_L),
                         'L_entry_residual': str(scaled_L-Q(1, 2)),
                         'transient_contraction': str((LAM-rate)/LAM)})
    law = Rejoin(Q(1, 8))
    joined = 'F('+','.join(sorted((LEFT, SIDE)))+')'
    word = (('T', (SIDE,)), ('T', (LEFT,)), ('F', (LEFT, SIDE)),
            ('T', (RIGHT,)), ('Ki', (joined, RIGHT)), ('Kc', (joined, RIGHT)), ('T', ('B',)))
    mass, state, data, marks = law.run(word)
    assert mass > 0
    expected = local_fingerprint(state, marks, tuple(range(len(marks))))
    orders = orders_after_cut(state[0])
    for order in orders:
        mr, sr, dr, ar = law.run(tuple(marks[j][:2] for j in order))
        assert mr == mass and dr == data
        assert local_fingerprint(sr, ar, order) == expected
    # Analytic interface elimination. Matching I and L forces downstream
    # scale 1; the I row fixes C=2/3, and the remaining C,R rows require
    # (11/4)(11/4+rate)=6, hence rate=-25/44.
    a = Q(11, 4)
    forced = Q(6)/a-a
    assert forced == Q(-25, 44)
    assert (Q(7, 4)+forced)/(a+forced)-Q(7, 11) == forced/6
    # Zero rejoin is the old closed harmonic component, not an invertible
    # positive-source completion at rate zero.
    old = OLD.h['X'][1:]
    a0 = [[v+law.rate*Q(i == j) for j, v in enumerate(row)] for i, row in enumerate(law.a)]
    assert mv(a0, old) == [LAM*v for v in old]
    # Transport-only side branch for this candidate: its total old raw
    # budget was delta. Side splitting is deliberately excluded here.
    checks = {
        'positive_transient_completion_for_all_four_rate_controls': True,
        'local_native_rows_and_squares_pass': counts['squares'] > 0,
        'zero_support_squares_included': counts['zero_squares'] > 0,
        'actual_side_fusion_and_subsequent_primary_reconvergence_positive': mass > 0,
        'all_fixed_cut_fixture_presentations_equal': len(orders) > 1,
        'old_two_entry_pullback_fails_even_after_scalar_alignment': True,
        'all_positive_rates_excluded_by_exact_negative_forced_rate': forced < 0,
        'zero_rate_closed_component_control': True,
    }
    result = {
        'status': 'positive fixed-cut side fusion; transport-budget replacement fails unchanged original interface',
        'checks': checks, 'all_checks_pass': all(checks.values()), 'counts': dict(counts),
        'rate_controls': controls, 'forced_rate_for_exact_old_interface': str(forced),
        'fixture': {'births_after_fixed_cut': len(word), 'fixed_prepared_births': CUT-NB,
                    'presentations_after_fixed_cut': len(orders), 'each_history_mass': str(mass)},
        'scope': ['transport-only single side carrier, initially incomparable to both primary owners',
                  'local cut fixes the original Ki, spectator graft, and core/primary cross',
                  'primary raw kernel fixed; rejoin trades side T weight delta for T delta-rate and F rate',
                  'post-fusion primary continuation fixed up to its overall positive harmonic scale',
                  'no-go is for preserving the named old entry pullback within this replacement family',
                  'no original-boundary C_r extension, arbitrary forest rejoin, or general rejoin no-go proved'],
        'source_sha256': {f: hashlib.sha256((HERE/f).read_bytes()).hexdigest() for f in
            ('support_side_rejoin_transfer.py', 'support_live_spectator_branch.py',
             'support_asymmetric_boundary_matching.py', 'support_joint_release_resolvent.py',
             'support_pair_contact_sectors.py', 'support_split_occurrence_normalization_gate.py')},
    }
    (HERE/'support_side_rejoin_transfer.json').write_text(json.dumps(result, indent=2)+'\n')
    print(json.dumps(result, indent=2))


if __name__ == '__main__':
    main()
