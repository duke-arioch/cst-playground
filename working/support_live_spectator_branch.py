"""One live spectator graft plus an unbounded unary side forest inside C_r.

The side forest is active but cannot rejoin the interacting pair. No full
support, physical dynamics selection, or finite-summary theorem is claimed.
"""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations
from pathlib import Path
import hashlib
import json

from support_asymmetric_boundary_matching import Law
from support_joint_release_resolvent import INITIAL, relation
from support_split_occurrence_normalization_gate import menu, pick, step, shape
from support_pair_contact_sectors import BASE, extension_orders, fingerprint

HERE = Path(__file__).resolve().parent
START = (INITIAL, False, ())


class BranchLaw:
    def __init__(self, r=Q(2), delta=Q(1, 4), graft=Q(1, 4), transport=Q(1, 2)):
        assert r > 0 and 0 < delta < 1 and 0 < graft < 1 and 0 < transport < 1
        self.base = Law(r=r)
        self.r, self.delta, self.graft, self.transport = r, delta, graft, transport
        self.lam = self.base.lam
        effective = self.lam-delta; t = 1-delta
        v = self.base.h['K']; d = [x/(1+r) for x in self.base.h['D']]
        vr = (t*v[2]+1)/(effective-2)
        dr = (t*d[2]+vr)/(effective-1)
        contact = t*v[3]+vr+Q(1, 2)
        scale = (t*d[3]+dr-d[1]*contact/v[1])/(d[1]-v[1])
        self.scale = scale
        self.kc_pre = effective-1-contact/(scale*v[1])
        self.ki_pre = Q(3, 2)/scale
        new_v = [Q(0), scale*v[1], v[2], v[3], vr]
        new_d = [Q(0), scale*d[1], d[2], d[3], dr]
        xc = Q(2, 3); xr = (2-delta)/(3-delta)
        self.kc_x = 4-delta-((2-delta)/2+xr)/xc
        self.ki_x = 1/xc
        yc = self.base.tau
        yz = 3-self.base.gamma-delta
        yr = yz/(4-self.base.gamma-delta)
        self.kc_y = effective-(yz/2+yr)/yc
        self.ki_y = 1/yc
        self.h = {'D': [(1+r)*x for x in new_d], 'K': new_v, 'F': new_v,
                  'X': [Q(0), xc, Q(1), Q(1, 2), xr],
                  'Y': [Q(0), yc, Q(1), Q(1, 2), yr]}
        assert scale > 0 and all(x > 0 for x in
            (self.kc_pre, self.ki_pre, self.kc_x, self.ki_x, self.kc_y, self.ki_y))
        assert all(x > 0 for vec in self.h.values() for x in vec[1:])
        # These are the two states a graft can create in the primary pair.
        assert all(self.h[p][i] == self.base.h[p][i]
                   for p in ('D', 'K', 'F', 'X') for i in (2, 3))

    def potential(self, state, data):
        bd, grafted, forest = data
        if grafted:
            assert bd[2] is not None and sum(m for _, m in forest) == self.delta
            return self.h[bd[0]][relation(state, bd)]
        assert not forest
        return self.base.potential(state, bd)

    def raw(self, state, data):
        bd, grafted, forest = data
        phase, left, right, ca, cb = bd
        original = self.base.raw(state, bd)
        out = {a: (w, (nd, grafted, forest)) for a, (w, nd) in original.items()}
        if not grafted:
            # Y already uses the physical S_left for its own delayed split.
            # Do not introduce ambiguous hidden roles for that same action.
            if right is not None and phase in ('D', 'K', 'F', 'X'):
                tl = pick(state, 'T', (left,))
                w, nd = out[tl]; out[tl] = (w-self.graft, nd)
                split = pick(state, 'S', (left,))
                assert split not in out
                next_bd = (phase, 'S0('+left+')', right, ca, cb)
                out[split] = (self.graft, (next_bd, True, (('S1('+left+')', self.delta),)))
            return out
        # Active pair continuation after the graft. The auxiliary raw total
        # delta is balanced jointly with these pair weights and potentials.
        tl = pick(state, 'T', (left,))
        w, nd = out[tl]; out[tl] = (w-self.delta, nd)
        rel = relation(state, bd)
        if rel in (1, 2):
            kind = 'Kc' if rel == 1 else 'Ki'
            a = pick(state, kind, tuple(sorted((left, right))))
            if phase in ('D', 'K', 'F'):
                weight = self.kc_pre if rel == 1 else self.ki_pre
            elif phase == 'X':
                weight = self.kc_x if rel == 1 else self.ki_x
            else:
                weight = self.kc_y if rel == 1 else self.ki_y
            out[a] = (weight, out[a][1])
        for leaf, mass in forest:
            ta = pick(state, 'T', (leaf,)); sa = pick(state, 'S', (leaf,))
            assert ta not in out and sa not in out
            out[ta] = (self.transport*mass, data)
            new_forest = tuple(sorted([(name, m) for name, m in forest if name != leaf]
                + [('S0('+leaf+')', mass/2), ('S1('+leaf+')', mass/2)]))
            out[sa] = ((1-self.transport)*mass, (bd, True, new_forest))
        return out

    def row(self, state, data):
        h = self.potential(state, data)
        out = {a: (w*self.potential(step(state, a), nd)/(self.lam*h), nd)
               for a, (w, nd) in self.raw(state, data).items()}
        assert all(p > 0 for p, _ in out.values())
        assert sum(p for p, _ in out.values()) == 1, (data, relation(state, data[0]), out)
        return out

    def run(self, word):
        state, data, mass, marks, raw = BASE, START, Q(1), (), Q(1)
        for kind, names in word:
            a = pick(state, kind, tuple(sorted(names)))
            choices = self.row(state, data)
            if a not in choices:
                return Q(0), state, data, marks
            raw *= self.raw(state, data)[a][0]
            p, data = choices[a]
            mass *= p; marks += (a,); state = step(state, a)
        assert mass == raw*self.potential(state, data)/(self.lam**len(word)*self.potential(BASE, START))
        return mass, state, data, marks


def audit(law, depth, counts):
    frontier = [(BASE, START)]
    for _ in range(depth):
        following = []
        for state, data in frontier:
            row = law.row(state, data); counts['rows'] += 1
            bd, grafted, forest = data
            if bd[0] == 'D':
                k, f = pick(state, 'Ki', ('A', 'B')), pick(state, 'F', ('A', 'B'))
                assert row[k][0] == law.r*row[f][0] > 0
                counts['protected_contexts'] += 1
                counts['grafted_protected_contexts'] += grafted
            if grafted:
                total = Q(0)
                for leaf, m in forest:
                    p = sum(row[pick(state, kind, (leaf,))][0] for kind in ('T', 'S'))
                    assert p == m/law.lam
                    total += p
                assert total == law.delta/law.lam
                counts['live_forest_rows'] += 1
            for x, y in combinations(menu(state), 2):
                if set(x[1]) & set(y[1]):
                    continue
                probs, products, ends = [], [], []
                for a, b in ((x, y), (y, x)):
                    if a not in row:
                        probs.append(Q(0)); products.append(Q(0)); ends.append(None)
                        continue
                    pa, da = row[a]; sa = step(state, a)
                    pb, db = law.row(sa, da).get(b, (Q(0), None))
                    probs.append(pa*pb); ends.append(db)
                    products.append(law.raw(state, data)[a][0]*law.raw(sa, da).get(b, (Q(0), None))[0])
                assert probs[0] == probs[1] and products[0] == products[1], (data, x, y, probs, products)
                if probs[0]:
                    assert ends[0] == ends[1]
                n = len(state[0]); ren = dict(enumerate(range(n+2)))
                ren[n], ren[n+1] = n+1, n
                assert shape(step(step(state, x), y)) == shape(step(step(state, y), x), ren)
                counts['native_squares'] += 1; counts['zero_squares'] += probs[0] == 0
            following += [(step(state, a), nd) for a, (_, nd) in row.items()]
        frontier = following


def fixture(law, word):
    p, state, data, marks = law.run(word)
    assert p > 0
    fp = fingerprint(state, marks, tuple(range(len(marks))))
    orders = extension_orders(state[0])
    for order in orders:
        pp, ss, dd, aa = law.run(tuple(marks[i][:2] for i in order))
        assert pp == p and dd == data
        assert fingerprint(ss, aa, order) == fp
    return {'births': len(word), 'presentations': len(orders), 'each_history_mass': str(p)}


def interface_audit(law):
    # Independent four-row harmonic certificate, including phase/relation
    # cases not guaranteed to occur in the shallow full-prefix census.
    def pair(t, kc, ki, h):
        c, i, l, r = h
        return [kc*c+t*l+r, ki*c+(t+1)*i, t*l+i, r+t*i]
    rows = 0
    for phase in ('D', 'K', 'F', 'X', 'Y'):
        h = law.h[phase][1:]
        if phase in ('D', 'K', 'F'):
            lhs = pair(1-law.delta, law.kc_pre, law.ki_pre, h)
        elif phase == 'X':
            lhs = pair(2-law.delta, law.kc_x, law.ki_x, h)
        else:
            lhs = pair(law.base.left_y-law.delta, law.kc_y, law.ki_y, h)
        lhs = [v+law.delta*x for v, x in zip(lhs, h)]
        if phase == 'D':
            lhs = [v+(1+law.r)*x for v, x in zip(lhs, law.h['K'][1:])]
        elif phase in ('K', 'F'):
            lhs = [v+x+g for v, x, g in zip(lhs, h, (Q(1, 2), Q(1), Q(1, 2), Q(1)))]
        elif phase == 'X':
            lhs = [v+(1-law.base.gamma)*x for v, x in zip(lhs, h)]
        else:
            lhs = [v+law.base.split*g for v, g in zip(lhs, (Q(1, 2), Q(1), Q(1, 2), Q(1)))]
        assert lhs == [law.lam*x for x in h], phase
        rows += len(h)
    return rows


def main():
    law = BranchLaw(); counts = Counter()
    counts['independent_interface_rows'] += interface_audit(law)
    audit(law, 5, counts)
    other = BranchLaw(r=Q(7, 3), delta=Q(1, 3), graft=Q(1, 3), transport=Q(2, 3))
    counts['independent_interface_rows'] += interface_audit(other)
    audit(other, 4, counts)
    left, right = 'S0(C)', 'S1(C)'
    child, side = 'S0(S0(C))', 'S1(S0(C))'
    start = (('S', ('C',)), ('S', (left,)))
    pure = start+(('T', (child,)), ('T', (side,)), ('Ki', ('A', 'B')), ('T', ('A',)), ('T', ('B',)))
    merged = 'F(A,'+child+')'
    cross = (('S', ('C',)), ('Kc', (left, right)), ('S', (left,)),
             ('T', (child,)), ('T', (side,)), ('T', (right,)), ('Ki', ('A', 'B')),
             ('F', ('A', child)), ('T', ('B',)), ('Ki', (merged, right)), ('Kc', (merged, right)))
    fc = 'F(A,B)'; fy = 'F('+fc+','+child+')'
    fl, fb = 'S0('+fy+')', 'S1('+fy+')'
    ff = start+(('T', (right,)), ('F', ('A', 'B')), ('F', (fc, child)),
                ('S', (fy,)), ('T', (fb,)), ('T', (side,)), ('Ki', (fl, right)), ('Kc', (fl, right)))
    forest = start+(('S', (side,)), ('T', ('S0('+side+')',)), ('T', ('S1('+side+')',)),
                    ('T', (child,)), ('T', (right,)), ('Ki', ('A', 'B')))
    fixtures = {name: fixture(law, word) for name, word in
                (('both_children_then_pure_core_fork', pure), ('graft_cross_reconvergence', cross),
                 ('grafted_F_delayed_split', ff), ('side_forest_children_active', forest))}
    _, st, data, _ = law.run(start)
    side_activity = sum(law.row(st, data)[pick(st, kind, (side,))][0] for kind in ('T', 'S'))
    assert side_activity == Q(1, 19)
    # The new S and the reduced original T are different physical exits;
    # their aggregate potential contribution, not each exit, is preserved.
    _, before, _, _ = law.run(start[:1])
    base_data = ('D', left, right, 'A', 'B')
    old_p = law.base.row(before, base_data)[pick(before, 'T', (left,))][0]
    new_row = law.row(before, (base_data, False, ()))
    new_p = [new_row[pick(before, k, (left,))][0] for k in ('T', 'S')]
    assert sum(new_p) == old_p and new_p[0] != old_p
    # Naively adding a live auxiliary channel to the unchanged base kernel
    # over-normalizes by delta/Lambda. Zero auxiliary weight is dormant.
    naive_total = 1+law.delta/law.lam
    assert naive_total == Q(20, 19)
    unsupported_split = start+(('S', (child,)),)
    unsupported_rejoin = start+(('Ki', ('A', 'B')), ('F', ('A', side)))
    assert law.run(unsupported_split)[0] == law.run(unsupported_rejoin)[0] == 0
    checks = {
        'graft_pullbacks_match_in_all_entry_phases': True,
        'joint_normalization_and_positive_supported_weights': True,
        'native_mixed_squares_including_zero_support_pass': counts['native_squares'] > 0,
        'original_Ki_F_matching_survives_grafted_contexts': counts['grafted_protected_contexts'] > 0,
        'both_new_children_have_positive_native_activity': True,
        'side_forest_total_budget_preserved': counts['live_forest_rows'] > 0,
        'individual_leaf_activity_is_mass_over_lambda': True,
        'pure_fork_cross_reconvergence_and_F_branch_fixtures_pass': True,
        'full_marked_fixture_presentations_equal': True,
        'only_aggregate_old_T_new_T_plus_S_is_preserved': sum(new_p) == old_p and new_p[0] != old_p,
        'naive_unchanged_live_channel_addition_rejected': naive_total != 1,
        'full_support_and_side_rejoining_not_claimed': True,
        'all_grafted_phase_relation_harmonic_rows_independently_verified': counts['independent_interface_rows'] == 40,
    }
    result = {
        'status': 'one live spectator graft and unbounded unary side forest pass inside C_r',
        'checks': checks, 'all_checks_pass': all(checks.values()), 'counts': dict(counts),
        'main_parameters': {'r': str(law.r), 'delta': str(law.delta), 'graft': str(law.graft),
                            'forest_transport_fraction': str(law.transport), 'lambda': str(law.lam)},
        'grafted_sync_raw_weights': {k: str(getattr(law, k)) for k in
            ('scale', 'kc_pre', 'ki_pre', 'kc_x', 'ki_x', 'kc_y', 'ki_y')},
        'grafted_potentials': {p: list(map(str, v)) for p, v in law.h.items()},
        'fixtures': fixtures, 'new_side_leaf_activity': str(side_activity),
        'naive_unnormalized_row_total': str(naive_total),
        'old_T_and_new_resolved_exit_probabilities': {'old_T': str(old_p), 'new_T': str(new_p[0]), 'new_S': str(new_p[1])},
        'scope': ['original BASE and exact original protected Ki/F contract',
                  'one additional interacting-lineage graft; side descendants have arbitrary unary T/S',
                  'side leaves act almost surely but cannot rejoin or cross into the primary pair',
                  'positive budget masses are supplied bookkeeping, not conserved physical charges',
                  'no finite-interface theorem for arbitrary forests is assumed; raw sums and native squares are proved directly',
                  'no full native support, unique dynamics, CP lift, geometry or QG claim'],
        'source_sha256': {f: hashlib.sha256((HERE/f).read_bytes()).hexdigest() for f in
            ('support_live_spectator_branch.py', 'support_asymmetric_boundary_matching.py',
             'support_joint_release_resolvent.py', 'support_pair_contact_sectors.py',
             'support_split_occurrence_normalization_gate.py')},
    }
    (HERE/'support_live_spectator_branch.json').write_text(json.dumps(result, indent=2)+'\n')
    print(json.dumps(result, indent=2))


if __name__ == '__main__':
    main()
