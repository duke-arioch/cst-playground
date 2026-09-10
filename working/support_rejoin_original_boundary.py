"""Original-BASE C_r candidate: one transport-only side graft and rejoin.

Exact backward interface matching, finite native quotient closure, and full
marked fixture checks. Supplied scalar support law, not physical selection.
"""
from collections import Counter, deque
from fractions import Fraction as Q
from itertools import combinations
from pathlib import Path
import hashlib
import json

import support_three_carrier_rejoin as t
from support_asymmetric_boundary_matching import Law as BaseLaw, fixture_audit
from support_joint_release_resolvent import mv, resolvent
from support_split_occurrence_normalization_gate import menu, pick, step, shape
from support_pair_contact_sectors import BASE

HERE = Path(__file__).resolve().parent
INITIAL = ('D', 'C', None, 'A', 'B', None, False)


def pair_matrix(left, kc, ki, diag=Q(0)):
    rows = ((kc, 0, left, 1), (ki, left+1, 0, 0),
            (0, 1, left, 0), (0, left, 0, 1))
    return [[Q(x)+diag*Q(i == j) for j, x in enumerate(row)] for i, row in enumerate(rows)]


def pair_pull(h):
    return [h[i] for i in (2, 1, 2, 1)]


def triple_matrix(left, kc, ki, side, diag=Q(0)):
    out = [[Q(0)]*29 for _ in t.ORDERS]
    for q, i in t.INDEX.items():
        out[i][i] += diag
        for token, w in enumerate((left, Q(1), side)):
            out[i][t.INDEX[t.advance(q, (token,))]] += w
        r = t.relation(q, 0, 1)
        if r in (0, 1):
            out[i][t.INDEX[t.advance(q, (0, 1))]] += kc if r == 0 else ki
    return out


class Law:
    def __init__(self, r=Q(2), rate=Q(1, 8), graft=Q(1, 4)):
        assert r > 0 and 0 < graft < 1
        self.r, self.j, self.graft = r, rate, graft
        self.lam, self.delta, self.beta = t.LAM, t.DELTA, t.BETA
        self.d = self.delta-rate
        self.base = BaseLaw(r=r)
        self.x = t.ThreeLaw(rate)
        entry_data = t.native_entries(self.x)
        allowed = {tuple(row['pre_signature_LR_LD_RD']) for row in entry_data['entries']}
        self.allowed_graft = {q for q in t.ORDERS if t.signature(q) in allowed}
        self.matrices = {}
        self.h = {('X', 'g'): self.x.v,
                  ('X', 'done'): self.base.h['X'][1:],
                  ('Y', 'done'): self.base.h['Y'][1:]}
        self.matrices['Y_done'] = pair_matrix(self.base.left_y, self.base.kc_y, self.base.ki_y)
        z = [Q(x) for x in t.compressed_interface(self.x, entry_data)['unreleased_potential_C_I_L_R']]
        # Y's delayed split creates B after the original F branch. Match
        # both active and L-only side-release entry fibers, not only I/L.
        self.yg_left = Q(3, 2)  # together with split 1: total 5/2
        yg_right = (Q(5, 2)+rate)/(Q(7, 2)+rate)
        zg_right = (Q(5, 2)*z[1]+self.d*yg_right)/(self.lam-1)
        self.yg_c = (Q(5, 2)*z[2]+zg_right-Q(3, 2)*z[0]*((Q(5, 2)+rate)/2+yg_right)) / (self.d*(Q(3, 2)*z[0]-1))
        self.yg_ki = 1/self.yg_c
        self.yg_kc = self.lam-self.d-((Q(5, 2)+rate)/2+yg_right)/self.yg_c
        assert min(self.yg_c, self.yg_ki, self.yg_kc) > 0
        my = triple_matrix(self.yg_left, self.yg_kc, self.yg_ki, self.d)
        source = []
        for q in t.ORDERS:
            value = self.x.v[t.INDEX[t.advance(q, (0,))]]  # native delayed S
            if t.relation(q, 0, 2) == 1:
                value += rate*self.h[('Y', 'done')][t.relation(t.advance(q, (0, 2)), 0, 1)]
            source.append(value)
        self.h[('Y', 'g')] = resolvent(my, self.lam, source)
        self.matrices['Y_g'] = my
        assert all(self.h[('Y', 'g')][t.INDEX[t.advance(q, (0,))]] == self.x.v[t.INDEX[t.advance(q, (0,))]]
                   for q in self.allowed_graft)
        # The ungrafted X has an actual optional graft, with the new
        # neither-advanced output weights; its old potential is not reused.
        def graft_source(h):
            by_sig = {t.signature(q): h[t.INDEX[q]] for q in t.ORDERS}
            return [by_sig[(2, 0, 3)], by_sig[(1, 0, 1)],
                    by_sig[(2, 0, 3)], by_sig[(1, 0, 1)]]
        mxu = pair_matrix(2-graft, Q(3, 2), Q(3, 2), self.beta)
        xu = resolvent(mxu, self.lam, [graft*x for x in graft_source(self.x.v)])
        self.h[('X', 'u')] = xu
        self.matrices['X_u'] = mxu
        a, b = xu[1:3]
        # One supplied normalization choice for Y_u's C value remains;
        # the other coefficients below are forced by matching/harmonicity.
        self.yu_c = Q(2, 3)*a
        total = self.lam-a/b
        self.yu_left = total-1
        yu_right = total*a/(self.lam-1)
        self.yu_ki = (a/b-1)*a/self.yu_c
        self.yu_kc = self.lam-(total*b+yu_right)/self.yu_c
        assert min(self.yu_left, self.yu_ki, self.yu_kc) > 0
        yu = [self.yu_c, a, b, yu_right]
        myu = pair_matrix(self.yu_left, self.yu_kc, self.yu_ki)
        assert [x+y for x, y in zip(mv(myu, yu), pair_pull(xu))] == [self.lam*x for x in yu]
        self.h[('Y', 'u')] = yu
        self.matrices['Y_u'] = myu
        # Before the core cross, K and F have the same spectator operator
        # and total core transport weight, but different actual core carriers.
        mg = triple_matrix(1-self.delta, Q(3, 2), Q(3, 2), self.d)
        mkg = [[x+Q(i == j) for j, x in enumerate(row)] for i, row in enumerate(mg)]
        cross_source = [self.x.v[t.INDEX[t.advance(q, (0,))]] for q in t.ORDERS]
        common_g = resolvent(mkg, self.lam, cross_source)
        dg = resolvent(mg, self.lam, [(1+r)*x for x in common_g])
        self.h[('K', 'g')] = self.h[('F', 'g')] = common_g
        self.h[('D', 'g')] = dg
        self.matrices.update(KF_g=mkg, D_g=mg)
        # The extra unbranched U state has T_C and the original S_C.
        mu = [[Q(0)]*5 for _ in range(5)]
        mu[0][0] = mu[0][1] = Q(1)
        for i, row in enumerate(pair_matrix(1-graft, Q(3, 2), Q(3, 2))):
            mu[i+1][1:] = row
        mku = [[x+Q(i == j) for j, x in enumerate(row)] for i, row in enumerate(mu)]
        csource = [Q(0)]+pair_pull(xu)
        gsource = [Q(0)]+[graft*x for x in graft_source(common_g)]
        common_u = resolvent(mku, self.lam, [x+y for x, y in zip(csource, gsource)])
        dgsource = [Q(0)]+[graft*x for x in graft_source(dg)]
        du = resolvent(mu, self.lam, [(1+r)*x+y for x, y in zip(common_u, dgsource)])
        self.h[('K', 'u')] = self.h[('F', 'u')] = common_u
        self.h[('D', 'u')] = du
        self.matrices.update(KF_u=mku, D_u=mu)
        assert all(x > 0 for h in self.h.values() for x in h)
        # Every nonterminal block has a strict exact supersolution. This
        # is an all-depth transience certificate, not a finite-horizon fit.
        self.contractions = {}
        for name, matrix in self.matrices.items():
            w = resolvent(matrix, self.lam, [Q(1)]*len(matrix))
            assert all(x > 0 for x in w)
            assert mv(matrix, w) == [self.lam*x-1 for x in w]
            bound = max(x/(self.lam*y) for x, y in zip(mv(matrix, w), w))
            assert bound < 1
            self.contractions[name] = bound
        self.contractions['X_g'] = self.x.contraction

    def status(self, data):
        return 'g' if data[5] is not None else 'done' if data[6] else 'u'

    def potential(self, state, data):
        phase, left, right, ca, cb, side, used = data
        status = self.status(data)
        if side is not None:
            q = t.extract(state, (left, right, side))
            assert q in self.allowed_graft
            return self.h[(phase, status)][t.INDEX[q]]
        idx = 0 if right is None else 1+t.relation(t.extract(state, (left, right, right)), 0, 1)
        if phase in ('X', 'Y'):
            idx -= 1
        return self.h[(phase, status)][idx]

    def raw(self, state, data):
        phase, left, right, ca, cb, side, used = data
        status = self.status(data)
        out = {}
        def add(kind, names, weight, nxt=data):
            action = pick(state, kind, tuple(sorted(names)))
            assert action not in out
            out[action] = (Q(weight), nxt)
        if phase in ('D', 'K', 'F'):
            tl = Q(1) if right is None else 1-self.delta if side is not None else 1-self.graft
            kc = ki = Q(3, 2)
        elif phase == 'X':
            tl = 2-self.delta if status == 'g' else Q(2) if status == 'done' else 2-self.graft
            kc, ki = (self.x.kc if status == 'g' else Q(3, 2)), Q(3, 2)
        else:
            if status == 'g':
                tl, kc, ki = self.yg_left, self.yg_kc, self.yg_ki
            elif status == 'u':
                tl, kc, ki = self.yu_left, self.yu_kc, self.yu_ki
            else:
                tl, kc, ki = self.base.left_y, self.base.kc_y, self.base.ki_y
        add('T', (left,), tl)
        if right is None:
            add('S', (left,), 1, (phase, 'S0('+left+')', 'S1('+left+')', ca, cb, side, used))
        else:
            add('T', (right,), 1)
            relation = t.relation(t.extract(state, (left, right, right)), 0, 1)
            if relation in (0, 1):
                add('Kc' if relation == 0 else 'Ki', (left, right), kc if relation == 0 else ki)
        if phase == 'D':
            add('Ki', (ca, cb), self.r, ('K', left, right, ca, cb, side, used))
            fused = 'F('+','.join(sorted((ca, cb)))+')'
            add('F', (ca, cb), 1, ('F', left, right, fused, None, side, used))
        elif phase in ('K', 'F'):
            if phase == 'K':
                add('T', (ca,), Q(1, 4)); add('T', (cb,), self.beta)
            else:
                add('T', (ca,), 1)
            if right is not None:
                fused = 'F('+','.join(sorted((ca, left)))+')'
                add('F', (ca, left), 1, ('X' if phase == 'K' else 'Y', fused, right, None, cb, side, used))
        elif phase == 'Y':
            add('S', (left,), 1, ('X', 'S0('+left+')', right, None, 'S1('+left+')', side, used))
        else:
            add('T', (cb,), self.beta)
        if not used and right is not None and phase in ('D', 'K', 'F', 'X'):
            add('S', (left,), self.graft,
                (phase, 'S0('+left+')', right, ca, cb, 'S1('+left+')', True))
        if side is not None:
            add('T', (side,), self.d)
            if phase in ('X', 'Y') and t.relation(t.extract(state, (left, right, side)), 0, 2) == 1:
                fused = 'F('+','.join(sorted((left, side)))+')'
                add('F', (left, side), self.j, (phase, fused, right, ca, cb, None, True))
        return out

    def row(self, state, data):
        h = self.potential(state, data)
        row = {a: (w*self.potential(step(state, a), nd)/(self.lam*h), nd)
               for a, (w, nd) in self.raw(state, data).items()}
        assert all(p > 0 for p, _ in row.values())
        assert sum(p for p, _ in row.values()) == 1, (data, sum(p for p, _ in row.values()))
        return row

    def run(self, word):
        state, data, mass, raw, marks = BASE, INITIAL, Q(1), Q(1), ()
        for kind, names in word:
            action = pick(state, kind, tuple(sorted(names)))
            row = self.row(state, data)
            if action not in row:
                return Q(0), state, data, marks
            raw *= self.raw(state, data)[action][0]
            p, data = row[action]; mass *= p
            marks += (action,); state = step(state, action)
        assert mass == raw*self.potential(state, data)/(self.lam**len(word)*self.potential(BASE, INITIAL))
        return mass, state, data, marks


def interface_key(state, data):
    # The potential needs only the spectator summary, but the native audit
    # retains ALL live-owner relations, including the core and the surviving
    # B carrier. This also exhausts legal zero-menu squares involving them.
    names = tuple(name for name, _ in state[1])
    return data, names, t.extract(state, names)


def audit(law):
    counts = Counter(); seen = {interface_key(BASE, INITIAL)}
    todo = deque([(BASE, INITIAL)])
    while todo:
        state, data = todo.popleft()
        row = law.row(state, data); counts['reachable_native_interface_rows'] += 1
        if data[0] == 'D':
            k, f = pick(state, 'Ki', ('A', 'B')), pick(state, 'F', ('A', 'B'))
            assert row[k][0] == law.r*row[f][0] > 0
            counts['protected_ratio_contexts'] += 1
            counts['protected_grafted_contexts'] += data[5] is not None
        for x, y in combinations(menu(state), 2):
            if set(x[1]) & set(y[1]):
                continue
            probs, raws, metas = [], [], []
            for a, b in ((x, y), (y, x)):
                if a not in row:
                    probs.append(Q(0)); raws.append(Q(0)); metas.append(None)
                    continue
                pa, da = row[a]; sa = step(state, a)
                pb, db = law.row(sa, da).get(b, (Q(0), None))
                probs.append(pa*pb); metas.append(db)
                raws.append(law.raw(state, data)[a][0]*law.raw(sa, da).get(b, (Q(0), None))[0])
            assert probs[0] == probs[1] and raws[0] == raws[1], (data, x, y, probs, raws)
            if probs[0]:
                assert metas[0] == metas[1]
            n = len(state[0]); ren = dict(enumerate(range(n+2))); ren[n], ren[n+1] = n+1, n
            assert shape(step(step(state, x), y)) == shape(step(step(state, y), x), ren)
            counts['native_squares'] += 1; counts['zero_squares'] += probs[0] == 0
        for a, (_, nd) in row.items():
            ns = step(state, a); key = interface_key(ns, nd)
            if key not in seen:
                seen.add(key); todo.append((ns, nd))
    return counts


def fixtures(law):
    left, right = 'S0(C)', 'S1(C)'
    child, side = 'S0('+left+')', 'S1('+left+')'
    def fuse(a, b):
        return 'F('+','.join(sorted((a, b)))+')'
    cross = fuse('A', child); rejoin = fuse(cross, side)
    first = (('S', ('C',)), ('S', (left,)), ('Ki', ('A', 'B')),
             ('F', ('A', child)), ('T', (side,)), ('F', (cross, side)),
             ('T', (right,)), ('Ki', (rejoin, right)), ('Kc', (rejoin, right)), ('T', ('B',)))
    cross2 = fuse('A', left); child2, side2 = 'S0('+cross2+')', 'S1('+cross2+')'
    rejoin2 = fuse(child2, side2)
    second = (('S', ('C',)), ('Ki', ('A', 'B')), ('F', ('A', left)), ('S', (cross2,)),
              ('T', (child2,)), ('T', (side2,)), ('F', (child2, side2)), ('T', (right,)),
              ('Ki', (rejoin2, right)), ('Kc', (rejoin2, right)), ('T', ('B',)))
    core = 'F(A,B)'; fy = fuse(core, child); yr = fuse(fy, side)
    yl, yb = 'S0('+yr+')', 'S1('+yr+')'
    third = (('S', ('C',)), ('S', (left,)), ('F', ('A', 'B')), ('F', (core, child)),
             ('T', (side,)), ('F', (fy, side)), ('S', (yr,)), ('T', (right,)),
             ('Ki', (yl, right)), ('Kc', (yl, right)), ('T', (yb,)))
    sl, sb = 'S0('+fy+')', 'S1('+fy+')'; rr = fuse(sl, side)
    fourth = (('S', ('C',)), ('S', (left,)), ('F', ('A', 'B')), ('F', (core, child)),
              ('S', (fy,)), ('T', (side,)), ('F', (sl, side)), ('T', (right,)),
              ('Ki', (rr, right)), ('Kc', (rr, right)), ('T', (sb,)))
    return {name: fixture_audit(law, word) for name, word in
            (('Ki_graft_before_cross', first), ('Ki_graft_after_cross', second),
             ('F_side_rejoin_before_delayed_split', third), ('F_side_rejoin_after_delayed_split', fourth))}


def unmatched_partner_control(law):
    # Retain active I/L matching but omit the release-aware C normalization.
    # This is a positive Y continuation, not an unnormalized fake counterexample.
    c = Q(2, 3)
    right = (Q(5, 2)+law.j)/(Q(7, 2)+law.j)
    kc = law.lam-law.d-((Q(5, 2)+law.j)/2+right)/c
    wrong_matrix = triple_matrix(law.yg_left, kc, 1/c, law.d)
    source = [law.lam*x-y for x, y in zip(law.h[('Y', 'g')], mv(law.matrices['Y_g'], law.h[('Y', 'g')]))]
    wrong_y = resolvent(wrong_matrix, law.lam, source)
    w = resolvent(wrong_matrix, law.lam, [Q(1)]*29)
    assert min(wrong_y) > 0 and min(w) > 0
    active = {q for q in law.allowed_graft if t.relation(q, 0, 2) == t.relation(q, 1, 2) == 1}
    assert all(wrong_y[t.INDEX[q]] == law.x.v[t.INDEX[q]]
               for q in active if t.relation(q, 0, 1) in (1, 2))
    wrong_cross = [wrong_y[t.INDEX[t.advance(q, (0,))]] for q in t.ORDERS]
    wrong_f = resolvent(law.matrices['KF_g'], law.lam, wrong_cross)
    assert min(wrong_f) > 0
    witness = []
    for q in sorted(law.allowed_graft):
        i = t.INDEX[q]
        witness.append({'signature': t.signature(q),
                        'K_over_unmatched_F_potential': str(law.h[('K', 'g')][i]/wrong_f[i])})
    assert len({x['K_over_unmatched_F_potential'] for x in witness}) > 1
    return {'wrong_Y_C': str(c), 'active_I_L_still_match': True,
            'wrong_Y_and_F_potentials_strictly_positive': True,
            'constant_boundary_ratio_fails': True, 'ratios': witness}


def main():
    law = Law(); counts = audit(law); fs = fixtures(law)
    counter = unmatched_partner_control(law)
    controls = []
    for ratio, rate in ((Q(1), Q(1, 16)), (Q(7, 3), Q(1, 5))):
        other = Law(ratio, rate)
        c = audit(other)
        controls.append({'r': str(ratio), 'j': str(rate), 'counts': dict(c),
                         'Y_g_C': str(other.yg_c), 'Y_g_Kc': str(other.yg_kc)})
    unsupported = (('S', ('C',)), ('S', ('S0(C)',)), ('S', ('S1(S0(C))',)))
    assert law.run(unsupported)[0] == 0
    checks = {
        'positive_matched_Y_partner_in_both_release_sectors': True,
        'old_graft_entry_weights_recomputed_not_reused': law.h[('X', 'u')] != law.h[('X', 'done')],
        'all_nonterminal_blocks_have_strict_exact_transience_certificates': all(x < 1 for x in law.contractions.values()),
        'original_protected_ratio_exact_before_and_after_graft': counts['protected_grafted_contexts'] > 0,
        'finite_native_interface_closed_without_depth_cutoff': counts['reachable_native_interface_rows'] > 0,
        'all_native_squares_including_zero_support_pass': counts['zero_squares'] > 0,
        'full_marked_fixtures_equal_from_original_BASE': all(x['presentations'] > 1 for x in fs.values()),
        'both_graft_placements_and_both_F_rejoin_orders_positive': len(fs) == 4,
        'additional_r_and_j_controls_pass': len(controls) == 2,
        'positive_unmatched_F_partner_rejected_by_nonconstant_ratios': counter['constant_boundary_ratio_fails'],
        'side_splitting_legal_zero_retained': law.run(unsupported)[0] == 0,
    }
    result = {'status': 'original-BASE C_r supporting law with one transport-only side graft and rejoin',
              'all_checks_pass': all(checks.values()), 'checks': checks, 'counts': dict(counts),
              'parameters': {'r': str(law.r), 'j': str(law.j), 'graft': str(law.graft), 'lambda': str(law.lam)},
              'matched_Y_coefficients': {k: str(getattr(law, k)) for k in
                  ('yg_c', 'yg_left', 'yg_kc', 'yg_ki', 'yu_c', 'yu_left', 'yu_kc', 'yu_ki')},
              'ungrafted_X_potential': list(map(str, law.h[('X', 'u')])),
              'contraction_bounds': {k: str(x) for k, x in law.contractions.items()},
              'fixtures': fs, 'controls': controls,
              'unmatched_partner_countercontrol': counter,
              'scope': ['original BASE, protected original A/B input versions, full marked archives retained',
                        'one supplied scalar supporting law; no preservation of all old prefix probabilities',
                        'one optional side graft, transport-only side, fusion only after the core cross',
                        'Y has a real delayed split; side fusion may precede or follow it',
                        'finite interface proof and transience, not finite-horizon extrapolation',
                        'no full support, arbitrary side forest, unique physical dynamics, CP lift or QG claim']}
    files = ('support_rejoin_original_boundary.py', 'support_three_carrier_rejoin.py',
             'support_joint_rejoin_interface.py', 'support_side_rejoin_transfer.py',
             'support_live_spectator_branch.py', 'support_asymmetric_boundary_matching.py',
             'support_joint_release_resolvent.py', 'support_split_occurrence_normalization_gate.py',
             'support_pair_contact_sectors.py')
    result['source_sha256'] = {f: hashlib.sha256((HERE/f).read_bytes()).hexdigest() for f in files}
    assert result['all_checks_pass']
    (HERE/'support_rejoin_original_boundary.json').write_text(json.dumps(result, indent=2)+'\n')
    print(json.dumps(result, indent=2))


if __name__ == '__main__':
    main()
