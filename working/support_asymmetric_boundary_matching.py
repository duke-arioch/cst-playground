"""Positive C_r example with two-sided Kc release and asymmetric continuations.

All arithmetic is exact. Parameters specify supporting measures, not physics.
"""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations
from pathlib import Path
import hashlib
import json

from support_split_occurrence_normalization_gate import menu, pick, step, shape
from support_pair_contact_sectors import BASE, extension_orders, fingerprint
from support_joint_release_resolvent import M, resolvent, relation, INITIAL, H as OLD_H

HERE = Path(__file__).resolve().parent
KINDS = ('U', 'C', 'I', 'L', 'R')


class Law:
    def __init__(self, r=Q(2), gamma=Q(1, 4), split=Q(1), tau=Q(2, 3)):
        assert r > 0 and 0 <= gamma < Q(1, 2)
        self.r, self.gamma, self.split, self.tau = r, gamma, split, tau
        self.lam = 5-gamma
        total = 3-gamma
        assert 0 < split < total
        self.left_y = total-split
        self.y_right = total/(4-gamma)
        offset = total/2+self.y_right
        assert tau > offset/self.lam
        self.kc_y, self.ki_y = self.lam-offset/tau, 1/tau
        x = [Q(0), Q(2, 3), Q(1), Q(1, 2), Q(2, 3)]
        y = [Q(0), tau, Q(1), Q(1, 2), self.y_right]
        self.source = [Q(0), x[3], x[2], x[3], x[2]]
        source_y = [Q(0), y[3], y[2], y[3], y[2]]
        assert source_y == self.source and y != x
        common = resolvent(M, self.lam-1, self.source)
        before = resolvent(M, self.lam, [(1+r)*v for v in common])
        self.h = {'D': before, 'K': common, 'F': common, 'X': x, 'Y': y}
        assert all(v > 0 for phase in ('D', 'K', 'F') for v in self.h[phase])
        assert max(map(sum, M))+1 < self.lam

    def potential(self, state, data):
        return self.h[data[0]][relation(state, data)]

    def raw(self, state, data):
        phase, left, right, ca, cb = data
        out = {}

        def add(kind, names, weight, nxt=data):
            if not weight:
                return
            action = pick(state, kind, tuple(sorted(names)))
            assert action not in out
            out[action] = (Q(weight), nxt)

        add('T', (left,), self.left_y if phase == 'Y' else 2 if phase == 'X' else 1)
        if right is None:
            assert phase not in ('X', 'Y')
            add('S', (left,), 1, (phase, 'S0('+left+')', 'S1('+left+')', ca, cb))
        else:
            add('T', (right,), 1)
            rel = relation(state, data)
            if rel in (1, 2):
                kind = 'Kc' if rel == 1 else 'Ki'
                weight = (self.kc_y if rel == 1 else self.ki_y) if phase == 'Y' else Q(3, 2)
                add(kind, (left, right), weight)
        if phase == 'D':
            add('Ki', (ca, cb), self.r, ('K', left, right, ca, cb))
            fused = 'F('+','.join(sorted((ca, cb)))+')'
            add('F', (ca, cb), 1, ('F', left, right, fused, None))
        elif phase in ('K', 'F'):
            if phase == 'K':
                add('T', (ca,), self.gamma)
                add('T', (cb,), 1-self.gamma)
            else:
                add('T', (ca,), 1)
            if right is not None:
                fused = 'F('+','.join(sorted((ca, left)))+')'
                add('F', (ca, left), 1, ('X' if phase == 'K' else 'Y', fused, right, None, cb))
        elif phase == 'Y':
            assert cb is None
            add('S', (left,), self.split,
                ('X', 'S0('+left+')', right, None, 'S1('+left+')'))
        elif phase == 'X':
            add('T', (cb,), 1-self.gamma)
        else:
            raise AssertionError(phase)
        return out

    def row(self, state, data):
        h = self.potential(state, data)
        result = {a: (w*self.potential(step(state, a), nd)/(self.lam*h), nd)
                  for a, (w, nd) in self.raw(state, data).items()}
        assert all(p > 0 for p, _ in result.values())
        assert sum(p for p, _ in result.values()) == 1, (data, relation(state, data), result)
        return result

    def run(self, word):
        state, data, mass, marks, raw = BASE, INITIAL, Q(1), (), Q(1)
        for kind, names in word:
            action = pick(state, kind, tuple(sorted(names)))
            choices = self.row(state, data)
            if action not in choices:
                return Q(0), state, data, marks
            raw *= self.raw(state, data)[action][0]
            p, data = choices[action]
            mass *= p; marks += (action,); state = step(state, action)
        assert mass == raw*self.potential(state, data)/(self.lam**len(word)*self.potential(BASE, INITIAL))
        return mass, state, data, marks


def audit(law, depth, counts):
    frontier = [(BASE, INITIAL)]
    for _ in range(depth):
        following = []
        for state, data in frontier:
            choices = law.row(state, data)
            counts['normalized_rows'] += 1
            if data[0] == 'D':
                ki, ff = pick(state, 'Ki', ('A', 'B')), pick(state, 'F', ('A', 'B'))
                assert choices[ki][0] == law.r*choices[ff][0] > 0
                sk, sf = step(state, ki), step(state, ff)
                dk, df = choices[ki][1], choices[ff][1]
                for a in choices:
                    if not set(a[1]) & {'A', 'B'}:
                        assert law.row(sk, dk)[a][0] == law.row(sf, df)[a][0]
                        counts['matched_outside_subkernel_actions'] += 1
                counts['protected_ratio_contexts'] += 1
            for x, y in combinations(menu(state), 2):
                if set(x[1]) & set(y[1]):
                    continue
                masses, products, ends = [], [], []
                for a, c in ((x, y), (y, x)):
                    if a not in choices:
                        masses.append(Q(0)); products.append(Q(0)); ends.append(None)
                        continue
                    pa, da = choices[a]; sa = step(state, a)
                    pc, dc = law.row(sa, da).get(c, (Q(0), None))
                    masses.append(pa*pc); ends.append(dc)
                    products.append(law.raw(state, data)[a][0]*law.raw(sa, da).get(c, (Q(0), None))[0])
                assert masses[0] == masses[1], (data, x, y, masses)
                assert products[0] == products[1]
                if masses[0]:
                    assert ends[0] == ends[1]
                n = len(state[0]); rename = dict(enumerate(range(n+2)))
                rename[n], rename[n+1] = n+1, n
                assert shape(step(step(state, x), y)) == shape(step(step(state, y), x), rename)
                counts['native_squares'] += 1
                counts['zero_squares'] += masses[0] == 0
            following += [(step(state, a), nd) for a, (_, nd) in choices.items()]
        frontier = following


def fixture_audit(law, word):
    mass, state, data, marks = law.run(word)
    assert mass > 0
    expected = fingerprint(state, marks, tuple(range(len(marks))))
    orders = extension_orders(state[0])
    for order in orders:
        mr, sr, dr, ar = law.run(tuple(marks[j][:2] for j in order))
        assert mr == mass and dr == data
        assert fingerprint(sr, ar, order) == expected
    return {'births': len(word), 'presentations': len(orders), 'each_history_mass': str(mass)}


def main():
    counts = Counter()
    controls = ((Q(2), Q(1, 4), Q(1), Q(2, 3)),
                (Q(1), Q(0), Q(1, 2), Q(3, 4)),
                (Q(7, 3), Q(1, 3), Q(2), Q(1)))
    for params in controls:
        audit(Law(*params), 6, counts)
    law = Law()
    left, right = 'S0(C)', 'S1(C)'
    cross_left = 'F(A,S0(C))'
    prep = (('S', ('C',)), ('Kc', (left, right)), ('T', (left,)), ('T', (right,)))
    ki = prep+(('Ki', ('A', 'B')), ('F', ('A', left)), ('T', ('B',)),
               ('Ki', (cross_left, right)), ('Kc', (cross_left, right)))
    pure_fork = prep+(('Ki', ('A', 'B')), ('T', ('A',)), ('T', ('B',)))
    late_cross = pure_fork+(('F', ('A', left)), ('Ki', (cross_left, right)))
    fused = 'F(A,B)'; fy = 'F(F(A,B),S0(C))'
    fresh_left, fresh_b = 'S0('+fy+')', 'S1('+fy+')'
    ff = prep+(('F', ('A', 'B')), ('T', (fused,)), ('F', (fused, left)),
               ('S', (fy,)), ('T', (fresh_b,)), ('Ki', (fresh_left, right)),
               ('Kc', (fresh_left, right)))
    fixtures = {name: fixture_audit(law, word) for name, word in
                (('Ki_early_cross', ki), ('two_sided_pure_fork', pure_fork),
                 ('Ki_late_cross', late_cross), ('F_delayed_split', ff))}
    # The Y C/R values differ from X but their cross pullbacks coincide.
    x, y = law.h['X'], law.h['Y']
    assert x != y and [x[i] for i in (3, 2, 3, 2)] == [y[i] for i in (3, 2, 3, 2)]
    # Countercontrol: pullback equality alone does NOT certify normalization.
    # Reusing X's potential at Y with the actual Y kernel breaks its R row.
    wrong_y_R_residual = law.lam*x[4] - (x[4]+law.left_y*x[2]+law.split*x[2])
    assert wrong_y_R_residual != 0
    # The older mandatory pre-cross split still gives nonconstant ratios.
    old_ratios = [OLD_H['K'][i]/OLD_H['F'][i] for i in range(5)]
    assert len(set(old_ratios)) > 1
    # Strict full support is not asserted: a second spectator split is legal
    # but has zero probability in this component.
    unsupported = (('S', ('C',)), ('S', (left,)))
    assert law.run(unsupported)[0] == 0
    # Matching does not choose the post-cross continuation. Change both
    # Y parameters at fixed r,gamma: the entire K law and F pre-cross
    # boundary weights stay the same, but the next Y split probability changes.
    alternative = Law(law.r, law.gamma, Q(1, 2), Q(3, 4))
    assert all(law.h[p] == alternative.h[p] for p in ('D', 'K', 'F', 'X'))
    assert law.run(ki)[0] == alternative.run(ki)[0]
    until_y = (('S', ('C',)), ('F', ('A', 'B')), ('F', (fused, left)))
    my, sy, dy, _ = law.run(until_y)
    assert my == alternative.run(until_y)[0] > 0
    split_action = pick(sy, 'S', (fy,))
    split_probabilities = [obj.row(sy, dy)[split_action][0] for obj in (law, alternative)]
    assert split_probabilities == [Q(4, 19), Q(2, 19)]
    # Equal K/F aggregate first-contact rates, despite different operations.
    contact_rates = {KINDS[i]: (law.h['K'][i]+law.source[i])/(law.lam*law.h['K'][i])
                     for i in range(5)}
    checks = {
        'all_joint_rows_positive_on_support_and_normalized': True,
        'all_raw_and_normalized_native_squares_pass': counts['native_squares'] > 0,
        'zero_weight_native_squares_included': counts['zero_squares'] > 0,
        'protected_Ki_F_ratios_exact_for_three_supplied_r_values': counts['protected_ratio_contexts'] > 0,
        'outside_subkernels_match_without_identical_futures': counts['matched_outside_subkernel_actions'] > 0,
        'two_sided_pure_fork_supported_from_original_BASE': Q(fixtures['two_sided_pure_fork']['each_history_mass']) > 0,
        'early_and_late_cross_supported': True,
        'F_delayed_split_is_native_and_all_presentations_equal': True,
        'distinct_continuations_have_equal_cross_pullbacks': True,
        'pullback_only_wrong_potential_control_fails_normalization': wrong_y_R_residual != 0,
        'older_identical_split_matching_failure_retained': len(set(old_ratios)) > 1,
        'full_support_counterexample_retained': law.run(unsupported)[0] == 0,
        'distinct_future_probabilities_survive_identical_matching_data': split_probabilities[0] != split_probabilities[1],
    }
    result = {
        'status': 'positive all-depth C_r supporting family with two-sided release, forks and cross-contact',
        'checks': checks, 'all_checks_pass': all(checks.values()), 'counts': dict(counts),
        'parameter_controls_r_gamma_split_tau': [[str(x) for x in p] for p in controls],
        'main_parameters': {'r': str(law.r), 'gamma': str(law.gamma), 'split': str(law.split),
                            'tau': str(law.tau), 'lambda': str(law.lam),
                            'Y_left_T': str(law.left_y), 'Y_Kc': str(law.kc_y), 'Y_Ki': str(law.ki_y)},
        'potentials': {p: dict(zip(KINDS, map(str, v))) for p, v in law.h.items()},
        'fixtures': fixtures, 'first_contact_rates': {k: str(v) for k, v in contact_rates.items()},
        'wrong_Y_R_harmonic_residual': str(wrong_y_R_residual),
        'same_boundary_different_Y_split_probabilities': list(map(str, split_probabilities)),
        'scope': ['unchanged original BASE, actual protected A/B versions, full marked archives',
                  'all-depth proof uses native raw-square closure, harmonic telescoping and positive resolvents',
                  'positive family of supplied supporting measures, not selected dynamics or full native support',
                  'different Ki/F futures are permitted by C_r; no weakening of that matching equation',
                  'new F-side output is born in a real post-cross S event, not erased or hidden',
                  'no CP lift, physical parameter choice, geometry or QG claim'],
        'source_sha256': {f: hashlib.sha256((HERE/f).read_bytes()).hexdigest() for f in
            ('support_asymmetric_boundary_matching.py', 'support_joint_release_resolvent.py',
             'support_pair_contact_sectors.py', 'support_split_occurrence_normalization_gate.py')},
    }
    (HERE/'support_asymmetric_boundary_matching.json').write_text(json.dumps(result, indent=2)+'\n')
    print(json.dumps(result, indent=2))


if __name__ == '__main__':
    main()
