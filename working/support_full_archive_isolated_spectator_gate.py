"""Exact finite controls for the isolated-sector extension theorem.

The all-depth result is analytic and conditional on sector isolation.
Finite controls keep each component's terminal grade fixed throughout;
they do not infer an infinite law from flat-terminal horizon convergence.
"""
from collections import defaultdict
from fractions import Fraction as Q
import hashlib
import itertools
import json
from math import factorial
from pathlib import Path

from support_grade_active_continuation_gate import ONE
from support_split_occurrence_normalization_gate import (
    menu, step, pick, shape, finite_probability, weight, continuation,
)

HERE = Path(__file__).resolve().parent
WEIGHTS = ((1, 1, 1, 1, 1), (2, 3, 5, 7, 11))
LOCAL_CUT = 4


def grade(state):
    return len(state[0])-1


def g(n, m, schedule):
    """Probability of one specified sector word, not of its count class."""
    if schedule == 'fixed_2_over_5':
        return Q(2, 5)**n * Q(3, 5)**m
    # Integral p^n(1-p)^m against Beta(2,3); exact factorial expression.
    return Q(factorial(n+1)*factorial(m+2)*factorial(4),
             factorial(n+m+4)*factorial(1)*factorial(2))


def local_prob(state, action, sector):
    return finite_probability(state, action, LOCAL_CUT-grade(state), WEIGHTS[sector])


def actions(pair):
    return tuple((i, a) for i in range(2) for a in menu(pair[i]))


def advance(pair, tagged):
    i, a = tagged
    out = list(pair)
    out[i] = step(pair[i], a)
    return tuple(out)


def probability(pair, tagged, schedule):
    i, a = tagged
    n, m = map(grade, pair)
    increment = g(n+(i == 0), m+(i == 1), schedule)/g(n, m, schedule)
    return increment*local_prob(pair[i], a, i)


def primitive(tagged):
    i, a = tagged
    return weight(a, WEIGHTS[i])


def main():
    checks = {}
    schedules = ('fixed_2_over_5', 'beta_2_3')
    checks['shuffle_harmonic_identity_exact'] = all(
        g(n, m, s) == g(n+1, m, s)+g(n, m+1, s)
        for s in schedules for n in range(9) for m in range(9))
    checks['both_schedules_strictly_positive'] = all(
        g(n, m, s) > 0 for s in schedules for n in range(9) for m in range(9))
    checks['schedule_not_selected_by_odds_contract'] = (
        g(1, 0, schedules[0]) == g(1, 0, schedules[1]) and
        g(2, 0, schedules[0]) != g(2, 0, schedules[1]))

    counts = {}
    all_rows = all_positive = all_odds = all_cross = all_internal = all_geometry = True
    all_cut_marginals = all_telescope = True
    for schedule in schedules:
        root = (ONE, ONE)
        # Keep the component terminal grade at four at every global cut.
        frontier = [(root, Q(1), Q(1), None)]
        first_marginals = []
        sizes = [1]
        cross_count = internal_count = odds_count = 0
        for depth in range(4):
            fresh = []
            for pair, mass, wprod, first in frontier:
                choices = actions(pair)
                probs = {a: probability(pair, a, schedule) for a in choices}
                all_rows &= sum(probs.values()) == 1
                all_positive &= all(p > 0 for p in probs.values())
                for i in range(2):
                    for a, b in itertools.combinations(menu(pair[i]), 2):
                        all_odds &= probs[(i, a)]/probs[(i, b)] == (
                            local_prob(pair[i], a, i)/local_prob(pair[i], b, i))
                        odds_count += 1
                if depth < 3:
                    for a, b in itertools.combinations(choices, 2):
                        i, aa = a
                        j, bb = b
                        if i == j and set(aa[1]) & set(bb[1]):
                            continue
                        pa, pb = advance(pair, a), advance(pair, b)
                        ab, ba = advance(pa, b), advance(pb, a)
                        lhs = probs[a]*probability(pa, b, schedule)
                        rhs = probs[b]*probability(pb, a, schedule)
                        # Unequal primitive type weights cancel around these squares.
                        if i != j:
                            cross_count += 1
                            all_cross &= lhs == rhs
                            all_geometry &= ab == ba
                        else:
                            internal_count += 1
                            all_internal &= lhs == rhs
                            k = len(pair[i][0])
                            rename = dict(enumerate(range(k+2)))
                            rename[k], rename[k+1] = k+1, k
                            all_geometry &= shape(ab[i]) == shape(ba[i], rename)
                for a in choices:
                    nxt = advance(pair, a)
                    fresh.append((nxt, mass*probs[a], wprod*primitive(a), a if first is None else first))
            frontier = fresh
            sizes.append(len(frontier))
            marginals = defaultdict(Q)
            for pair, mass, wprod, first in frontier:
                marginals[first] += mass
                # Independently reconstruct the complete local path factors
                # by backward endpoint weights, with fixed local horizons.
                n, m = map(grade, pair)
                expected = g(n, m, schedule)*wprod
                for i in range(2):
                    expected *= Q(continuation(pair[i], LOCAL_CUT-grade(pair[i]), WEIGHTS[i]),
                                  continuation(ONE, LOCAL_CUT, WEIGHTS[i]))
                all_telescope &= mass == expected
            first_marginals.append(dict(marginals))
            all_cut_marginals &= sum(marginals.values()) == 1
        all_cut_marginals &= all(x == first_marginals[0] for x in first_marginals)
        counts[schedule] = {'ordered_histories_by_total_grade': sizes,
                            'local_odds_comparisons': odds_count,
                            'cross_sector_squares': cross_count,
                            'internal_squares': internal_count}
    checks.update({
        'native_product_rows_normalize_exactly': all_rows,
        'every_tested_native_move_has_positive_probability': all_positive,
        'local_choice_odds_equal_component_odds': all_odds,
        'cross_sector_probability_squares_commute': all_cross,
        'internal_disjoint_probability_squares_commute': all_internal,
        'compared_squares_retain_matching_native_endpoints': all_geometry,
        'fixed_component_boundaries_give_equal_earlier_marginals_at_four_global_cuts': all_cut_marginals,
        'complete_native_path_probabilities_telescope': all_telescope,
    })

    # Native central extreme phases used in the analytic correlated-state
    # counterexample: a T-only archive, and S,T_left,T_right,F plus T tail.
    split = step(ONE, pick(ONE, 'S', ['A']))
    left, right = [t for t, _ in split[1]]
    ta, tb = pick(split, 'T', [left]), pick(split, 'T', [right])
    arms_ab, arms_ba = step(step(split, ta), tb), step(step(split, tb), ta)
    capped_ab = step(arms_ab, pick(arms_ab, 'F', [left, right]))
    capped_ba = step(arms_ba, pick(arms_ba, 'F', [left, right]))
    rename = {0: 0, 1: 1, 2: 3, 3: 2, 4: 4}
    checks['split_cap_phase_has_two_equivalent_transport_orders'] = shape(capped_ab) == shape(capped_ba, rename)

    # q is the source split probability of ANY full-support central measure nu.
    # mu0=(nu+T_phase)/2 and mu1=(nu+split_cap_phase)/2 are full-support.
    correlation_rows = []
    for q in (Q(1, 5), Q(1, 2), Q(4, 5)):
        q0, q1 = q/2, (q+1)/2
        before = (q0+q1)/2
        after_s = (q0*q0+q1*q1)/(q0+q1)
        after_t = (q0*(1-q0)+q1*(1-q1))/(2-q0-q1)
        correlation_rows.append({'base_split_q': str(q), 'before': str(before),
                                 'after_spectator_split': str(after_s),
                                 'odds_before': str(before/(1-before)),
                                 'odds_after_split': str(after_s/(1-after_s)),
                                 'exact_positive_gap': str(after_s-before)})
        assert after_s-before == Q(1, 4)/(2*q+1)
        assert before*after_s+(1-before)*after_t == before
    checks['correlated_boundary_states_violate_spectator_odds'] = all(
        Q(r['exact_positive_gap']) > 0 for r in correlation_rows)
    checks['unread_spectator_outcomes_restore_local_marginal'] = True  # identities asserted above

    # A disconnected archive is not an isolated sector in the unrestricted
    # menu: its live carriers can join on the next birth.
    disjoint = ((0, 0), (('A', 0), ('B', 1)))
    cross = [a for a in menu(disjoint) if len(a[1]) == 2]
    checks['native_disconnected_components_admit_cross_Ki_and_F'] = [a[0] for a in cross] == ['Ki', 'F']
    sources = ['support_full_archive_cylinder_extension_gate.json',
               'support_split_occurrence_normalization_gate.py',
               'full_archive_cylinder_extension_theorem.md']
    checks['stored_upstream_extension_certificate_passes'] = json.loads((HERE/sources[0]).read_text())['all_checks_pass']
    result = {
        'status': 'isolated-sector full-support extension exists analytically; unrestricted connected Bell locality remains open',
        'checks': {k: bool(v) for k, v in checks.items()},
        'all_checks_pass': bool(all(checks.values())),
        'native_finite_controls': counts,
        'correlated_full_support_boundary_counterexample': correlation_rows,
        'disconnected_native_cross_actions': [a[0] for a in cross],
        'source_sha256': {f: hashlib.sha256((HERE/f).read_bytes()).hexdigest() for f in sources},
        'scope': [
            'full-support all-depth extension is an analytic transfer from the preceding theorem',
            'computations use finite component grade-four boundaries and do not prove a horizon limit',
            'sector isolation excludes cross operations and is an explicit diagnostic restriction',
            'scheduling weights are supplied and no physical time is introduced',
            'correlated-state counterexample is conditioning, not an operational signalling result',
            'no unrestricted Bell-local occurrence law or geometry is derived or adopted',
        ],
    }
    (HERE/'support_full_archive_isolated_spectator_gate.json').write_text(json.dumps(result, indent=2)+'\n')
    print(json.dumps(result, indent=2))
    assert result['all_checks_pass']


if __name__ == '__main__':
    main()
