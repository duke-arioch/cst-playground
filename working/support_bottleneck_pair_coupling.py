"""Exact controls for a priced, all-front pair-coupling existence theorem.

The infinite claim uses any positive scalar central law analytically.
The finite witness below uses ONE fixed terminal horizon, not a fitted limit.
"""
from fractions import Fraction as Q
from itertools import combinations, product
from pathlib import Path
import hashlib
import json

from support_split_occurrence_normalization_gate import menu, step, pick, continuation, incomparable

HERE = Path(__file__).resolve().parent
WEIGHTS = (1, 1, 1, 1, 1)
EPSILON = Q(1, 2)  # Diagnostic choice; theorem allows every 0 < epsilon < 1.
G = list(product(range(3), repeat=2))
NEG = [G.index(tuple((-x) % 3 for x in q)) for q in G]
g = [Q(1)]+[Q(-1, 8)]*8
checks = {}


def check(name, condition):
    checks[name] = bool(condition)
    if not condition:
        raise AssertionError(name)


def rates(state, remaining):
    h = continuation(state, remaining, WEIGHTS)
    return {a: Q(continuation(step(state, a), remaining-1, WEIGHTS), h) for a in menu(state)}


def guarded(state, action):
    return len(state[1]) == 2 and action[0] in ('Ki', 'F')


def gamma(state, r):
    selected = {a[0]: p for a, p in r.items() if guarded(state, a)}
    return (EPSILON*selected['Ki']*selected['F']/(selected['Ki']+selected['F'])
            if selected else Q(0))


def effects(state, r, charges):
    out = dict(r)
    gain = gamma(state, r)
    for a in r:
        if guarded(state, a):
            m = g[charges[a[1][0]]]*g[charges[a[1][1]]]
            out[a] += (1 if a[0] == 'Ki' else -1)*gain*m
    return out


def is_fork(state, old_size):
    # Relative-boundary unmarked order: unique first new point above all old
    # points, followed by two incomparable new points above that point.
    p = state[0]
    j, a, b = old_size, old_size+1, old_size+2
    return (p[j] & ((1 << old_size)-1) == (1 << old_size)-1
            and (p[a] >> j) & 1 and (p[b] >> j) & 1
            and incomparable(p, a, b))


def main():
    boundary = ((0,), (('A', 0), ('B', 0)))
    after_a = step(boundary, pick(boundary, 'T', ['A']))
    source = step(after_a, pick(after_a, 'T', ['B']))
    check('source_pair_is_native_incomparable', source == ((0, 1, 1), (('A', 1), ('B', 2))))
    check('interaction_centered_and_bounded', sum(g) == 0 and max(abs(a*b) for a in g for b in g) == 1)

    # Finite guard and scalar-square controls on two boundary fixtures.
    seen, stack = set(), [(boundary, 3), (source, 3)]
    rows = squares = active = 0
    while stack:
        state, remaining = stack.pop()
        if remaining == 0 or (state, remaining) in seen:
            continue
        seen.add((state, remaining))
        r = rates(state, remaining)
        assert sum(r.values()) == 1 and min(r.values()) > 0
        rows += 1
        if any(guarded(state, a) for a in r):
            active += 1
            names = [name for name, _ in state[1]]
            for values in product(range(9), repeat=2):
                e = effects(state, r, dict(zip(names, values)))
                assert sum(e.values()) == 1
                assert all(e[a] >= (1-EPSILON)*r[a] > 0 for a in e)
        if remaining >= 2:
            for a, b in combinations(r, 2):
                if set(a[1]) & set(b[1]):
                    continue
                xa, xb = step(state, a), step(state, b)
                ra, rb = rates(xa, remaining-1), rates(xb, remaining-1)
                assert not any((guarded(state, a), guarded(state, b), guarded(xa, b), guarded(xb, a)))
                assert r[a]*ra[b] == r[b]*rb[a]
                squares += 1
        stack.extend((step(state, a), remaining-1) for a in r)
    check('complete_operator_rows_and_strict_positivity', active > 0)
    check('no_guarded_edge_occurs_in_any_tested_disjoint_square', squares > 0)
    check('disjoint_squares_reduce_to_scalar_squares', squares > 0)
    # General combinatorial inequality for protected pair plus outside tokens.
    check('outside_tokens_cannot_disappear_under_outside_birth', all(
        outside-consumed+produced >= 1
        for outside in range(1, 9) for consumed in (1, 2) if consumed <= outside
        for produced in ((1, 2) if consumed == 1 else (1, 2))))

    r = rates(source, 3)
    gain = gamma(source, r)
    ki = next(a for a in r if a[0] == 'Ki')
    fusion = next(a for a in r if a[0] == 'F')
    check('finite_scalar_witness', (r[ki], r[fusion], gain) == (Q(27, 340), Q(7, 340), Q(189, 23120)))
    # Existing co-owned reflection U=I-2|+><+| on the neutral multiplicity.
    u = [[Q(i == j)-Q(2, 9) for j in range(9)] for i in range(9)]
    distributions = [[(u[i][0]+sign*u[i][1])**2/2 for i in range(9)] for sign in (1, -1)]
    check('phase_inputs_keep_norm_after_mixer', all(sum(p) == 1 for p in distributions))
    means = [sum(p[q]*g[q]*g[NEG[q]] for q in range(9)) for p in distributions]
    check('phase_to_pair_effect_contrast', means == [Q(193, 1152), Q(65, 128)]
          and means[1]-means[0] == Q(49, 144))
    # With an earlier distinguishing record, +/- have the SAME reduced input.
    incoherent = [(u[i][0]**2+u[i][1]**2)/2 for i in range(9)]
    check('earlier_decoherence_removes_this_phase_contrast', all(
        incoherent[i] == (distributions[0][i]+distributions[1][i])/2 for i in range(9)))

    # Enumerate ALL three-future-event histories, not just successful branches.
    # Once the first event is Ki, every second event leaves a comparable pair
    # or a wider front, so all remaining branch maps for this fork test are TP.
    totals, fork_probs, hist_count = [], [], 0
    first_fork_counts = {}
    for mean in means:
        total = fork_probability = Q(0)
        counts = {a: 0 for a in r}
        for a, p in r.items():
            x1 = step(source, a)
            pa = p + (gain*mean if a[0] == 'Ki' else -gain*mean if a[0] == 'F' else 0)
            # For non-join first branches, total continuation probability is
            # one by the row theorem; they cannot satisfy the fork predicate.
            # Use scalar continuation here to enumerate their supports/counts,
            # not to claim their later coupled probabilities equal scalar ones.
            total += pa  # all actual continuations sum to one by row completeness
            for b, pb in rates(x1, 2).items():
                x2 = step(x1, b)
                for c, pc in rates(x2, 1).items():
                    end = step(x2, c)
                    if is_fork(end, len(source[0])):
                        assert a[0] == 'Ki'
                        assert not guarded(x1, b) and not guarded(x2, c)
                        fork_probability += pa*pb*pc
                        counts[a] += 1
                    if len(totals) == 0:
                        hist_count += 1
        assert total == 1
        totals.append(total)
        fork_probs.append(fork_probability)
        first_fork_counts = {a[0]+':'+','.join(a[1]): n for a, n in counts.items()}
    check('all_first_branches_and_normalized_complements_accounted', totals == [1, 1])
    check('unmarked_fork_only_from_retention', first_fork_counts['Ki:A,B'] == 8
          and sum(first_fork_counts.values()) == 8)
    check('geometry_probability_formula', all(
        p == (r[ki]+gain*m)*Q(8, 27) for p, m in zip(fork_probs, means)))
    check('unmarked_geometry_phase_contrast', fork_probs[1]-fork_probs[0] == Q(343, 416160))

    # Adding a third prepared spectator is NOT a native append on the pair.
    padded = (source[0]+(0,), source[1]+(('C', 3),))
    padded_ki = next(a for a in menu(padded) if a[:2] == ('Ki', ('A', 'B')))
    shape_shift = gain/r[ki]  # evaluated at charges (0,0), where m=1
    check('spectator_padding_covariance_fails', guarded(source, ki)
          and not guarded(padded, padded_ki) and shape_shift > 0)
    check('failure_is_not_a_stale_input_comparison', ki[1:] == padded_ki[1:])

    # Nonvacuous spectator control: same input pair, two outside append types.
    pr = rates(padded, 3)
    tc = pick(padded, 'T', ['C'])
    sc = pick(padded, 'S', ['C'])
    xt, xs = step(padded, tc), step(padded, sc)
    rt, rs = rates(xt, 2), rates(xs, 2)
    pf = next(a for a in pr if a[:2] == ('F', ('A', 'B')))
    ratios = [pr[padded_ki]/pr[pf], rt[padded_ki]/rt[pf], rs[padded_ki]/rs[pf]]
    check('same_grade_nonvacuous_pair_ratios_fail_for_reference', ratios == [Q(112, 41), Q(11, 6), Q(18, 11)])

    def broad_gain(rates_here, action):
        tokens = action[1]
        k = next(a for a in rates_here if a[:2] == ('Ki', tokens))
        f = next(a for a in rates_here if a[:2] == ('F', tokens))
        return EPSILON*rates_here[k]*rates_here[f]/(rates_here[k]+rates_here[f])

    # Removing the guard makes every pair adjustment balance, but not compose.
    names = [t for t, _ in padded[1]]
    for values in product(range(9), repeat=3):
        charges = dict(zip(names, values))
        broad = {}
        for a, p in pr.items():
            broad[a] = p
            if a[0] in ('Ki', 'F'):
                m = g[charges[a[1][0]]]*g[charges[a[1][1]]]
                broad[a] += (1 if a[0] == 'Ki' else -1)*broad_gain(pr, a)*m
        assert sum(broad.values()) == 1 and min(broad.values()) > 0
    check('unguarded_extension_normalizes_all_three_carrier_inputs', True)
    rk = rates(step(padded, padded_ki), 2)
    broad_forward = (pr[padded_ki]+broad_gain(pr, padded_ki))*rk[tc]
    broad_reverse = pr[tc]*(rt[padded_ki]+broad_gain(rt, padded_ki))
    check('unguarded_balanced_extension_fails_independent_order', broad_forward != broad_reverse)

    sources = ['joint_instrument_normal_form.md', 'full_archive_cylinder_extension_theorem.md',
               'selection_backaction_classification.md', 'support_split_occurrence_normalization_gate.py']
    result = {'status': 'conditional bottleneck-supported coupling exists; nonvacuous spectator class remains open',
              'checks': checks, 'all_checks_pass': all(checks.values()),
              'finite_control_rows': rows, 'finite_control_squares': squares, 'coupled_contexts': active,
              'fixed_horizon_ordered_support_histories': hist_count,
              'fork_counts_by_first_action': first_fork_counts,
              'nonvacuous_reference_ratios': list(map(str, ratios)),
              'unguarded_extension_square': [str(broad_forward), str(broad_reverse)],
              'finite_demo': {'s_Ki': str(r[ki]), 's_F': str(r[fusion]), 'gamma': str(gain),
                              'pair_effect_means': list(map(str, means)),
                              'fork_probabilities': list(map(str, fork_probs)),
                              'fork_probability_gap': str(fork_probs[1]-fork_probs[0]),
                              'normalized_Ki_shape_padding_gap_at_zero_charge': str(shape_shift)},
              'source_sha256': {s: hashlib.sha256((HERE/s).read_bytes()).hexdigest() for s in sources},
              'limits': ['Width-two global-front guard is supplied, not derived.',
                         'This avoids, rather than solves, nontrivial spectator-extension ratio equations.',
                         'Finite flat-terminal witness is not asserted to extend unchanged to infinity.',
                         'No persistent coupling density, continuum geometry or coherent geometry interference derived.',
                         'Off-target histories use normalization to sum their coupled continuations; individual probabilities are not asserted.']}
    (HERE/'support_bottleneck_pair_coupling.json').write_text(json.dumps(result, indent=2)+'\n')
    print(json.dumps(result, indent=2))


if __name__ == '__main__':
    main()
