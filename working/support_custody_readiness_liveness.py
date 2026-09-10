"""Certified positive noncontact probability for custody-readiness completion.

Safe cycles: both holder wait types occur before the next marked split.
Analytical tail bound plus outward-rounded rational dynamic programming.
No Monte Carlo and no changes to the candidate law.
"""
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from pathlib import Path
import hashlib
import json
import math

import support_custody_readiness_completion as law

HERE = Path(__file__).resolve().parent
GRID = 1 << 80


def coupon_probability(p, mass):
    s = (1-p)*mass
    return p*p/((p+s)*(p+2*s))


def down(value):
    return value.numerator // value.denominator


def up(value):
    return -((-value.numerator) // value.denominator)


def safe_interval(p, depth=80):
    # Integers represent enclosing multiples of 2^-80. Every edge is rounded
    # outwards using exact integers, not floating point arithmetic.
    weights = {(0, 0): (GRID, GRID)}
    for _ in range(depth):
        nxt = {}
        for (i, j), (lo, hi) in weights.items():
            a, b = Q(1, 4*(1 << i)), Q(1, 4*(1 << j))
            q = coupon_probability(p, a+b)
            for target, chance in (((i+1, j), q*a/(a+b)), ((i, j+1), q*b/(a+b))):
                l0, h0 = nxt.get(target, (0, 0))
                nxt[target] = l0 + down(lo*chance), h0 + up(hi*chance)
        weights = nxt
    lower, upper = 0, sum(hi for _, hi in weights.values())
    for (i, j), (lo, _) in weights.items():
        mass = Q(1, 4*(1 << i)) + Q(1, 4*(1 << j))
        # E[sum future M_n] <= 4M. A union bound gives tail failure <=
        # 12(1-p)M/p. This is conditional on the split-count endpoint only.
        survival = max(Q(0), 1-12*(1-p)*mass/p)
        lower += down(lo*survival)
    return Q(lower, GRID), Q(upper, GRID)


def exact_prefix(p, depth):
    weights = {(0, 0): Q(1)}
    for _ in range(depth):
        nxt = {}
        for (i, j), weight in weights.items():
            a, b = Q(1, 4*(1 << i)), Q(1, 4*(1 << j))
            q = coupon_probability(p, a+b)
            for target, chance in (((i+1, j), q*a/(a+b)), ((i, j+1), q*b/(a+b))):
                nxt[target] = nxt.get(target, Q(0)) + weight*chance
        weights = nxt
    lower = sum(w*max(Q(0), 1-12*(1-p)*(Q(1, 4*(1 << i))+Q(1, 4*(1 << j)))/p)
                for (i, j), w in weights.items())
    return lower, sum(weights.values())


def check_safe_cycle(data, p, counts):
    if data[2] == law.previous.EMPTY or law.previous.ready(data[:6]):
        return
    counts['not_ready_fixtures'] += 1
    # Any finite wait word containing both labels: before a split, separated
    # waits preserve current holders in site reader frontiers; colocated waits
    # preserve comparability plus the required custody read dependency.
    for length in (2, 3, 4):
        for word in product((0, 1), repeat=length):
            if len(set(word)) < 2:
                continue
            waited = data
            for index in word:
                event = law.pick(waited, 'T', (waited[2][index],), p=p)
                waited = law.step(waited, event, p)
                assert not law.previous.ready(waited[:6])
            for index, child in product((0, 1), repeat=2):
                event = law.pick(waited, 'S', (waited[2][index],), child, p)
                nxt = law.step(waited, event, p)
                assert not law.previous.ready(nxt[:6])
                counts['safe_cycle_probes'] += 1


def main():
    checks, counts = {}, Counter()
    def check(name, value):
        checks[name] = bool(value)
        assert value, name
    old = json.loads((HERE/'support_custody_readiness_completion.json').read_text(encoding='utf-8'))
    check('candidate_certificate_and_sources_preserved', old['all_checks_pass'] and all(
        hashlib.sha256((HERE/f).read_bytes()).hexdigest() == h for f, h in old['source_sha256'].items()))
    for p in (Q(1, 3), Q(1, 2), Q(3, 4)):
        frontier = [law.initial()]
        for depth in range(3):
            fresh = {}
            for data in frontier:
                check_safe_cycle(data, p, counts)
                if depth < 2:
                    for event in law.menu(data, p):
                        nxt = law.step(data, event, p)
                        fresh[law.key(nxt)] = nxt
            frontier = list(fresh.values())
    check('both_wait_types_then_any_single_holder_split_remains_not_ready', counts['safe_cycle_probes'] > 0)
    # The sufficient condition cannot be weakened to one arbitrary wait:
    # a separated local advance may have no published remote occupancy read.
    p, data = Q(1, 2), law.initial()
    data = law.step(data, law.pick(data, 'S', ('A',), 0), p)
    data = law.step(data, law.pick(data, 'T', ('C',)), p)
    data = law.step(data, law.pick(data, 'S', ('C',), 1), p)
    check('one_wait_only_negative_control_can_reach_readiness', law.previous.ready(data[:6]))
    for p in (Q(1, 3), Q(1, 2), Q(3, 4)):
        for i, j in product(range(9), repeat=2):
            a, b = Q(1, 4*(1 << i)), Q(1, 4*(1 << j))
            mass, s = a+b, (1-p)*(a+b)
            q = coupon_probability(p, mass)
            assert q == p/(p+s)*(p/2)/(p/2+s)
            assert 0 < q < 1 and 1-q <= 3*s/p
            mean_next = a/mass*(a/2+b)+b/mass*(a+b/2)
            assert mean_next == mass-(a*a+b*b)/(2*mass)
            assert mean_next <= Q(3, 4)*mass
    check('coupon_race_tail_and_mass_contraction_identities', True)
    intervals = {}
    for p in (Q(1, 3), Q(1, 2), Q(3, 4)):
        for depth in (1, 4, 8):
            exact_lo, exact_hi = exact_prefix(p, depth)
            rounded_lo, rounded_hi = safe_interval(p, depth)
            assert rounded_lo <= exact_lo <= exact_hi <= rounded_hi
        lo, hi = safe_interval(p)
        assert 0 < lo < hi < 1 and hi-lo < Q(1, 10**9)
        intervals[str(p)] = dict(lower_exact=str(lo), upper_exact=str(hi),
                                 decimal_display=[float(lo), float(hi)],
                                 independent_contact_lower=str(p*(1-p)**2/64),
                                 jensen_lower_formula='exp(-6*(1-p)/p)',
                                 jensen_lower_display=math.exp(-6*float((1-p)/p)))
    check('outward_rounding_encloses_exact_small_prefixes', True)
    check('positive_infinite_safe_event_bounds_for_three_parameters', True)
    check('positive_contact_and_noncontact_bounds_coexist', all(
        0 < Q(item['lower_exact']) < Q(item['upper_exact']) < 1-Q(item['independent_contact_lower'])
        for item in intervals.values()))
    out = dict(status='Almost-sure contact fails: an infinite wait-dominated safe event has certified positive probability',
               all_checks_pass=all(checks.values()), checks=checks, counts=dict(counts),
               safe_event_intervals=intervals,
               analytical_bound='P(no contact ever) >= exp(-12*(1-p)*M0/p); M0=1/2',
               method=dict(split_depth=80, rounding_grid='2^-80', tail_failure_bound='min(1,12*(1-p)*M/p)'),
               scope=['Same supplied prepared boundary and candidate event law; no rate or eligibility changes.',
                      'Infinite safe event: both holder T types before every next marked S; unmarked S ignored only in probability calculation.',
                      'Coarse weights are charge independent before readiness; quantum records remain retained.',
                      'Bounds concern the defined safe event, a subset of all noncontact histories; not exact total contact probability.',
                      'Full-state probes validate the analytical invariant on a finite domain; all-depth claim uses the stated proof.',
                      'Contact time is infinite with positive probability, hence its unconditional extended mean is infinite.',
                      'No physical time, all-depth covariance result, fairness repair, or baseline adoption.'],
               source_sha256={f: hashlib.sha256((HERE/f).read_bytes()).hexdigest() for f in (
                   'support_custody_readiness_liveness.py', 'support_custody_readiness_completion.py',
                   'support_custody_readiness_completion.json', 'support_stable_occupancy_readiness_gate.py')})
    (HERE/'support_custody_readiness_liveness.json').write_text(json.dumps(out, indent=2)+'\n', encoding='utf-8')
    print(json.dumps(out, indent=2))


if __name__ == '__main__':
    main()
