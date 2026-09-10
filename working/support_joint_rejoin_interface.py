"""Exact matched side-rejoin interface; not an original-BASE growth extension.

One synchronization coefficient is solved, not fitted. A native countercontrol
rejects attaching this local law by an incomparable-side readiness switch.
"""
from collections import Counter
from fractions import Fraction as Q
from pathlib import Path
import hashlib
import json

from support_side_rejoin_transfer import (
    Rejoin, OLD, LAM, DELTA, BETA, LEFT, RIGHT, SIDE,
    audit, rel, orders_after_cut, local_fingerprint,
)
from support_joint_release_resolvent import mv, resolvent
from support_split_occurrence_normalization_gate import pick, step, incomparable

HERE = Path(__file__).resolve().parent


def pull(h):
    return [h[i] for i in (2, 1, 2, 1)]


class MatchedRejoin(Rejoin):
    def __init__(self, rate):
        super().__init__(rate)
        a = 3-DELTA
        self.right = (2-DELTA+rate)/(a+rate)
        self.correction = rate/4-Q(3, 2)*rate/(a*(a+rate))
        self.kc = OLD.kc_x+self.correction
        assert self.correction > 0 and self.kc > 0
        self.a[0][0] += self.correction
        self.pair[0][0] += self.correction
        self.before = [Q(2, 3), Q(1), Q(1, 2), self.right]
        source = [rate*x for x in pull(self.after)]
        assert resolvent(self.a, LAM, source) == self.before
        assert [x+y for x, y in zip(mv(self.a, self.before), source)] == [LAM*x for x in self.before]
        ratios = [x/(LAM*y) for x, y in zip(mv(self.a, self.before), self.before)]
        self.contraction = max(ratios)
        assert 0 <= self.contraction < 1
        assert pull(self.before) == pull(OLD.h['X'][1:]) == pull(self.after)

    def raw(self, state, data):
        out = super().raw(state, data)
        if not data[1] and rel(state, data[0]) == 0:
            action = pick(state, 'Kc', tuple(sorted((data[0], RIGHT))))
            out[action] = (self.kc, out[action][1])
        return out


def upstream_algebra(law):
    """Reduced harmonic/entry equations only, NOT a native attachment audit."""
    def pair(t, kc, ki, h):
        c, i, l, r = h
        return [kc*c+t*l+r, ki*c+(t+1)*i, t*l+i, r+t*i]
    source_x = pull(law.before)
    source_y = pull(OLD.h['Y'][1:])
    assert source_x == source_y
    for phase in ('D', 'K', 'F', 'Y'):
        h = OLD.h[phase][1:]
        if phase == 'Y':
            lhs = pair(OLD.base.left_y-DELTA, OLD.kc_y, OLD.ki_y, h)
        else:
            lhs = pair(1-DELTA, OLD.kc_pre, OLD.ki_pre, h)
        lhs = [v+DELTA*x for v, x in zip(lhs, h)]
        if phase == 'D':
            lhs = [v+(1+OLD.r)*x for v, x in zip(lhs, OLD.h['K'][1:])]
        elif phase in ('K', 'F'):
            src = source_x if phase == 'K' else source_y
            lhs = [v+x+g for v, x, g in zip(lhs, h, src)]
        else:
            lhs = [v+OLD.base.split*g for v, g in zip(lhs, source_x)]
        assert lhs == [LAM*x for x in h], phase
    assert OLD.h['K'] == OLD.h['F']
    assert law.before[1:3] == OLD.base.h['X'][2:4]
    return 16


def readiness_countercontrol(rate):
    # Both D and primary L are above the original R owner, but incomparable
    # to each other. Transporting R is disjoint from F(L,D) and changes
    # whether D is incomparable to R. Thus that predicate cannot simply
    # switch fusion on while leaving R's transport raw weight unchanged.
    word = (('S', ('C',)), ('S', ('S0(C)',)),
            ('T', ('S0(S0(C))',)), ('T', (SIDE,)),
            ('Ki', ('A', 'B')), ('F', ('A', 'S0(S0(C))')))
    mass, state, _, _ = OLD.run(word)
    assert mass > 0
    live = dict(state[1])
    assert incomparable(state[0], live[LEFT], live[SIDE])
    fusion = pick(state, 'F', tuple(sorted((LEFT, SIDE))))
    transport = pick(state, 'T', (RIGHT,))
    assert not set(fusion[1]) & set(transport[1])
    def ready(s):
        owners = dict(s[1])
        return incomparable(s[0], owners[SIDE], owners[RIGHT])
    assert not ready(state) and ready(step(state, transport))
    # Both physical orders exist, even though the proposed switch rejects one.
    step(step(state, fusion), transport)
    step(step(state, transport), fusion)
    forward = rate*ready(state)  # R transport has raw weight one.
    reverse = rate*ready(step(state, transport))
    assert forward == 0 < reverse == rate
    return {'fusion_then_R_raw_product': str(forward),
            'R_then_fusion_raw_product': str(reverse),
            'preparation_births': len(word),
            'fusion_is_native_legal_before_switch': True}


def main():
    counts = Counter(); controls = []
    for rate in (Q(1, 100), Q(1, 16), Q(1, 8), Q(1, 5)):
        law = MatchedRejoin(rate)
        counts['upstream_reduced_harmonic_rows'] += upstream_algebra(law)
        controls.append({'rate': str(rate), 'kc': str(law.kc),
                         'kc_correction': str(law.correction),
                         'potential': list(map(str, law.before)),
                         'contraction_bound': str(law.contraction),
                         'Kc_probability_change_at_C': str(law.correction/LAM)})
        # Without changing kc, the C harmonic row fails by exactly this amount.
        bad = [row[:] for row in law.a]
        bad[0][0] -= law.correction
        residual = LAM*law.before[0]-mv(bad, law.before)[0]-rate*pull(law.after)[0]
        assert residual == Q(2, 3)*law.correction > 0
        # Matching downstream scale is fixed by the L equation, not a repair knob.
        assert (2+rate)*Q(1, 2)-1 == rate/2
    law = MatchedRejoin(Q(1, 8))
    audit(law, counts)
    joined = 'F('+','.join(sorted((LEFT, SIDE)))+')'
    word = (('T', (SIDE,)), ('T', (LEFT,)), ('F', (LEFT, SIDE)),
            ('T', (RIGHT,)), ('Ki', (joined, RIGHT)), ('Kc', (joined, RIGHT)), ('T', ('B',)))
    mass, state, data, marks = law.run(word)
    orders = orders_after_cut(state[0])
    expected = local_fingerprint(state, marks, tuple(range(len(marks))))
    for order in orders:
        p, s, d, a = law.run(tuple(marks[i][:2] for i in order))
        assert p == mass > 0 and d == data
        assert local_fingerprint(s, a, order) == expected
    counter = readiness_countercontrol(law.rate)
    checks = {
        'exact_matched_positive_interface_for_four_controls': True,
        'unique_kc_repair_with_other_named_coefficients_fixed': True,
        'strict_weighted_transience': law.contraction < 1,
        'native_fixed_cut_rows_and_squares': counts['squares'] > 0,
        'fixed_cut_fusion_and_reconvergence_presentations': len(orders) > 1,
        'upstream_reduced_harmonic_equations_and_equal_K_F_preserved': counts['upstream_reduced_harmonic_rows'] == 64,
        'unchanged_kc_wrong_row_control_detected': True,
        'readiness_switch_native_zero_square_obstruction_detected': counter['fusion_then_R_raw_product'] != counter['R_then_fusion_raw_product'],
    }
    files = ('support_joint_rejoin_interface.py', 'support_side_rejoin_transfer.py',
             'support_live_spectator_branch.py', 'support_asymmetric_boundary_matching.py',
             'support_joint_release_resolvent.py', 'support_pair_contact_sectors.py',
             'support_split_occurrence_normalization_gate.py')
    result = {'status': 'matched positive local interface; naive native readiness attachment rejected',
              'checks': checks, 'all_checks_pass': all(checks.values()),
              'counts': dict(counts), 'rate_controls': controls,
              'fixture': {'births_after_fixed_cut': len(word), 'presentations': len(orders),
                          'each_conditional_history_mass': str(mass)},
              'readiness_switch_countercontrol': counter,
              'scope': ['fixed-cut transport-only side carrier, incomparable to both primary owners',
                        'all-rate formula changes the pre-fusion primary Kc raw coefficient',
                        'upstream equations checked on reduced transfer data, not all native entry configurations',
                        'readiness countercontrol is a different, rejected attachment proposal',
                        'no original-BASE C_r extension, arbitrary-forest rejoining, or physical law selection'],
              'source_sha256': {f: hashlib.sha256((HERE/f).read_bytes()).hexdigest() for f in files}}
    (HERE/'support_joint_rejoin_interface.json').write_text(json.dumps(result, indent=2)+'\n')
    print(json.dumps(result, indent=2))


if __name__ == '__main__':
    main()
