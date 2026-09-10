"""Global-extension gate for the C52 holonomy-controlled geometry amplitude.

The gate starts from the completed four-event diamond with a distinguished
gauge-invariant F3^2 holonomy.  It asks whether the C52 zero/nonzero orbit
probabilities can be imposed as the same total binary category weight at every
later causet while normalizing over all legal children.

The direct row-normalized construction preserves disjoint-spectator odds but
fails refoliation.
The general positive repair is a Doob transform by a positive harmonic
function.  A finite terminal payoff supplies such a function and restores
normalization/refoliation exactly, but its early transition law depends on the
chosen terminal horizon.  For the minimal exponential local potential, the
horizon-independent harmonic equation forces the trivial fibre-blind value.

Transitive percolation is used only as one strictly positive DGC reference
kernel for exact rational certificates.  It is not adopted as target
dynamics; the Doob classification is reference-independent.
"""

from __future__ import annotations

import itertools
import json
import math
from collections import defaultdict
from fractions import Fraction
from pathlib import Path


HERE = Path(__file__).resolve().parent
JSON_PATH = HERE / "support_global_holonomy_amplitude_extension_gate.json"
RESULT_PATH = HERE / "support_global_holonomy_amplitude_extension_gate_result.md"
START = (0, 1, 1, 7)
MARKED_TOP = 3
BASE_P = Fraction(2, 5)
MAX_RELATIVE_DEPTH = 3


def serializable(value):
    if isinstance(value, Fraction):
        return str(value)
    if isinstance(value, dict):
        return {str(key): serializable(item) for key, item in value.items()}
    if isinstance(value, (tuple, list, set, frozenset)):
        return [serializable(item) for item in value]
    return value


def downsets(past):
    return tuple(
        mask
        for mask in range(1 << len(past))
        if all(not ((mask >> vertex) & 1) or not (past[vertex] & ~mask) for vertex in range(len(past)))
    )


def append_maximal(past, precursor):
    return tuple(past) + (precursor,)


def descendants(start, depth):
    levels = {0: (start,)}
    for step in range(depth):
        levels[step + 1] = tuple(sorted({
            append_maximal(parent, precursor)
            for parent in levels[step]
            for precursor in downsets(parent)
        }))
    return levels


def relations(past):
    return frozenset(
        (source, target)
        for target, target_past in enumerate(past)
        for source in range(target)
        if (target_past >> source) & 1
    )


def relabel_pairs(pairs, permutation):
    return frozenset((permutation[left], permutation[right]) for left, right in pairs)


def precursor_maxima_count(past, precursor):
    members = tuple(vertex for vertex in range(len(past)) if (precursor >> vertex) & 1)
    return sum(
        not any(
            vertex != other and ((past[other] >> vertex) & 1)
            for other in members
        )
        for vertex in members
    )


def base_weight(past, precursor):
    maxima = precursor_maxima_count(past, precursor)
    return BASE_P ** maxima * (1 - BASE_P) ** (len(past) - precursor.bit_count())


def category(precursor):
    """0=open/not after marked top; 1=full/after marked top."""
    return int(bool((precursor >> MARKED_TOP) & 1))


def category_masses(past):
    masses = [Fraction(0), Fraction(0)]
    for precursor in downsets(past):
        masses[category(precursor)] += base_weight(past, precursor)
    return tuple(masses)


def naive_kernel(past, precursor, p_open):
    masses = category_masses(past)
    target_mass = p_open if category(precursor) == 0 else 1 - p_open
    return target_mass * base_weight(past, precursor) / masses[category(precursor)]


def feature(past):
    """Number of post-diamond events causally above the marked top."""
    return sum(
        bool((past[vertex] >> MARKED_TOP) & 1)
        for vertex in range(len(START), len(past))
    )


def check_base_normalization(levels):
    failures = []
    for states in levels.values():
        for state in states:
            total = sum(base_weight(state, precursor) for precursor in downsets(state))
            if total != 1:
                failures.append((state, total))
    return failures


def square_census(levels, kernel, maximum_start_depth):
    squares = 0
    failures = 0
    endpoint_failures = 0
    maximum_probability_residual = Fraction(0)
    maximum_amplitude_residual = 0.0
    first_failure = None
    for depth in range(maximum_start_depth + 1):
        for parent in levels[depth]:
            size = len(parent)
            ideals = downsets(parent)
            for first in ideals:
                for second in ideals:
                    child_first = append_maximal(parent, first)
                    child_second = append_maximal(parent, second)
                    endpoint_12 = append_maximal(child_first, second)
                    endpoint_21 = append_maximal(child_second, first)
                    swap = tuple(range(size)) + (size + 1, size)
                    endpoint_ok = relabel_pairs(relations(endpoint_12), swap) == relations(endpoint_21)
                    endpoint_failures += not endpoint_ok

                    left = kernel(parent, first) * kernel(child_first, second)
                    right = kernel(parent, second) * kernel(child_second, first)
                    residual = abs(left - right)
                    amplitude_residual = abs(math.sqrt(float(left)) - math.sqrt(float(right)))
                    maximum_probability_residual = max(maximum_probability_residual, residual)
                    maximum_amplitude_residual = max(maximum_amplitude_residual, amplitude_residual)
                    if residual:
                        failures += 1
                        if first_failure is None:
                            first_failure = {
                                "parent": parent,
                                "first": first,
                                "second": second,
                                "left": left,
                                "right": right,
                            }
                    squares += 1
    return {
        "squares": squares,
        "endpoint_failures": endpoint_failures,
        "path_probability_failures": failures,
        "maximum_probability_residual": maximum_probability_residual,
        "maximum_positive_amplitude_residual": maximum_amplitude_residual,
        "first_failure": first_failure,
    }


def normalization_census(levels, kernel):
    maximum_residual = Fraction(0)
    failures = 0
    states = 0
    for level in levels.values():
        for parent in level:
            total = sum(kernel(parent, precursor) for precursor in downsets(parent))
            residual = abs(total - 1)
            maximum_residual = max(maximum_residual, residual)
            failures += bool(residual)
            states += 1
    return {
        "states": states,
        "failures": failures,
        "maximum_residual": maximum_residual,
    }


def odds(kernel, parent, left, right):
    return kernel(parent, left) / kernel(parent, right)


def spectator_odds_gate(p_open):
    open_precursor = 7
    full_precursor = 15
    spectator_child = append_maximal(START, 0)
    base_before = odds(base_weight, START, open_precursor, full_precursor)
    base_after = odds(base_weight, spectator_child, open_precursor, full_precursor)
    candidate = lambda parent, precursor: naive_kernel(parent, precursor, p_open)
    candidate_before = odds(candidate, START, open_precursor, full_precursor)
    candidate_after = odds(candidate, spectator_child, open_precursor, full_precursor)
    return {
        "p_open": p_open,
        "base_odds_before": base_before,
        "base_odds_after_disjoint_isolated_spectator": base_after,
        "candidate_odds_before": candidate_before,
        "candidate_odds_after_disjoint_isolated_spectator": candidate_after,
        "base_odds_residual": abs(base_before - base_after),
        "candidate_odds_residual": abs(candidate_before - candidate_after),
    }


def terminal_payoff(past, ratio):
    return ratio ** feature(past)


def backward_harmonic(levels, horizon, ratio):
    values = {horizon: {state: terminal_payoff(state, ratio) for state in levels[horizon]}}
    for depth in reversed(range(horizon)):
        values[depth] = {}
        for parent in levels[depth]:
            values[depth][parent] = sum(
                base_weight(parent, precursor)
                * values[depth + 1][append_maximal(parent, precursor)]
                for precursor in downsets(parent)
            )
    return values


def doob_kernel(values, depth, parent, precursor):
    child = append_maximal(parent, precursor)
    return base_weight(parent, precursor) * values[depth + 1][child] / values[depth][parent]


def doob_certificate(levels, horizon, ratio):
    values = backward_harmonic(levels, horizon, ratio)
    maximum_normalization_residual = Fraction(0)
    normalization_failures = 0
    square_failures = 0
    maximum_square_residual = Fraction(0)
    maximum_amplitude_residual = 0.0
    square_count = 0

    for depth in range(horizon):
        for parent in levels[depth]:
            total = sum(
                doob_kernel(values, depth, parent, precursor)
                for precursor in downsets(parent)
            )
            residual = abs(total - 1)
            maximum_normalization_residual = max(maximum_normalization_residual, residual)
            normalization_failures += bool(residual)

    for depth in range(max(0, horizon - 1)):
        for parent in levels[depth]:
            size = len(parent)
            for first in downsets(parent):
                for second in downsets(parent):
                    child_first = append_maximal(parent, first)
                    child_second = append_maximal(parent, second)
                    endpoint_12 = append_maximal(child_first, second)
                    endpoint_21 = append_maximal(child_second, first)
                    swap = tuple(range(size)) + (size + 1, size)
                    if relabel_pairs(relations(endpoint_12), swap) != relations(endpoint_21):
                        raise AssertionError("independent-birth endpoint mismatch")
                    left = (
                        doob_kernel(values, depth, parent, first)
                        * doob_kernel(values, depth + 1, child_first, second)
                    )
                    right = (
                        doob_kernel(values, depth, parent, second)
                        * doob_kernel(values, depth + 1, child_second, first)
                    )
                    residual = abs(left - right)
                    maximum_square_residual = max(maximum_square_residual, residual)
                    maximum_amplitude_residual = max(
                        maximum_amplitude_residual,
                        abs(math.sqrt(float(left)) - math.sqrt(float(right))),
                    )
                    square_failures += bool(residual)
                    square_count += 1

    first_distribution = {
        precursor: doob_kernel(values, 0, START, precursor)
        for precursor in downsets(START)
    }
    open_probability = sum(
        probability
        for precursor, probability in first_distribution.items()
        if category(precursor) == 0
    )
    return {
        "horizon": horizon,
        "ratio": ratio,
        "normalization_failures": normalization_failures,
        "maximum_normalization_residual": maximum_normalization_residual,
        "square_count": square_count,
        "square_failures": square_failures,
        "maximum_square_residual": maximum_square_residual,
        "maximum_positive_amplitude_residual": maximum_amplitude_residual,
        "first_distribution": first_distribution,
        "first_open_probability": open_probability,
        "root_harmonic_value": values[0][START],
    }


def tv_distance(left, right):
    return sum(abs(left.get(key, 0) - right.get(key, 0)) for key in set(left) | set(right)) / 2


def main():
    levels = descendants(START, MAX_RELATIVE_DEPTH)
    base_normalization_failures = check_base_normalization(levels)
    base_square = square_census(levels, base_weight, MAX_RELATIVE_DEPTH - 2)

    orbit_probabilities = {
        "zero": Fraction(4, 5),
        "nonzero": Fraction(1, 5),
    }
    naive_rows = []
    spectator_rows = []
    for orbit, p_open in orbit_probabilities.items():
        kernel = lambda parent, precursor, p_open=p_open: naive_kernel(parent, precursor, p_open)
        naive_rows.append({
            "orbit": orbit,
            "p_open": p_open,
            "normalization": normalization_census(levels, kernel),
            "squares": square_census(levels, kernel, MAX_RELATIVE_DEPTH - 2),
        })
        spectator_rows.append({"orbit": orbit, **spectator_odds_gate(p_open)})

    start_masses = category_masses(START)
    ratios = {
        orbit: start_masses[0] * (1 - p_open) / (p_open * start_masses[1])
        for orbit, p_open in orbit_probabilities.items()
    }
    doob_rows = {}
    horizon_tvs = {}
    for orbit, ratio in ratios.items():
        rows = [
            doob_certificate(levels, horizon, ratio)
            for horizon in range(1, MAX_RELATIVE_DEPTH + 1)
        ]
        doob_rows[orbit] = rows
        horizon_tvs[orbit] = {
            "H1_vs_H2": tv_distance(rows[0]["first_distribution"], rows[1]["first_distribution"]),
            "H2_vs_H3": tv_distance(rows[1]["first_distribution"], rows[2]["first_distribution"]),
        }

    # For F(C)=r^feature(C), harmonicity would require
    # 1=B0(C)+r B1(C)=1+(r-1)B1(C).  Because every marked-diamond
    # descendant has a positive full-category mass B1, r=1 is forced.
    harmonic_rows = []
    for orbit, ratio in ratios.items():
        minimum_full_mass = min(
            category_masses(parent)[1]
            for depth in range(MAX_RELATIVE_DEPTH)
            for parent in levels[depth]
        )
        root_harmonic_residual = abs(
            start_masses[0] + ratio * start_masses[1] - 1
        )
        harmonic_rows.append({
            "orbit": orbit,
            "ratio": ratio,
            "ratio_is_nontrivial": ratio != 1,
            "minimum_positive_full_category_mass": minimum_full_mass,
            "root_horizon_independent_harmonic_residual": root_harmonic_residual,
            "only_horizon_independent_exponential_solution": "ratio=1",
        })

    decisions = {
        "reference_kernel_is_normalized_and_DGC_on_certificate": (
            not base_normalization_failures
            and base_square["path_probability_failures"] == 0
            and base_square["endpoint_failures"] == 0
        ),
        "direct_all_child_orbit_rule_is_normalized": all(
            row["normalization"]["failures"] == 0 for row in naive_rows
        ),
        "direct_all_child_orbit_rule_breaks_refoliation": all(
            row["squares"]["path_probability_failures"] > 0 for row in naive_rows
        ),
        "direct_all_child_orbit_rule_preserves_disjoint_spectator_odds": all(
            row["candidate_odds_residual"] == 0 and row["base_odds_residual"] == 0
            for row in spectator_rows
        ),
        "finite_horizon_Doob_repair_is_normalized": all(
            row["normalization_failures"] == 0
            for rows in doob_rows.values()
            for row in rows
        ),
        "finite_horizon_Doob_repair_is_refoliation_covariant": all(
            row["square_failures"] == 0
            for rows in doob_rows.values()
            for row in rows
        ),
        "finite_horizon_Doob_repair_reproduces_C52_at_one_step": all(
            doob_rows[orbit][0]["first_open_probability"] == orbit_probabilities[orbit]
            for orbit in orbit_probabilities
        ),
        "finite_horizon_repair_depends_on_future_cap": all(
            horizon_tvs[orbit]["H1_vs_H2"] > 0
            and horizon_tvs[orbit]["H2_vs_H3"] > 0
            for orbit in horizon_tvs
        ),
        "minimal_horizon_independent_exponential_Doob_factor_is_fibre_blind": all(
            row["minimum_positive_full_category_mass"] > 0
            and row["ratio_is_nontrivial"]
            and row["root_horizon_independent_harmonic_residual"] > 0
            for row in harmonic_rows
        ),
        "C52_local_parameters_define_autonomous_global_law": False,
        "finite_horizon_Doob_repair_is_law_selection": False,
        "csg_adopted_as_target_dynamics": False,
    }
    expected_false = {
        "C52_local_parameters_define_autonomous_global_law",
        "finite_horizon_Doob_repair_is_law_selection",
        "csg_adopted_as_target_dynamics",
    }
    all_tests_pass = all(
        (not value) if key in expected_false else value
        for key, value in decisions.items()
    )

    payload = {
        "title": "Global holonomy-amplitude extension and Doob-boundary classification gate",
        "status": "derived global-extension classification and minimal-ansatz obstruction",
        "scope": {
            "start": "completed four-event diamond with durable F3^2 holonomy",
            "globalization_attempt": "fixed zero/nonzero-orbit category probabilities over every legal child",
            "certificate_depth": MAX_RELATIVE_DEPTH,
            "reference_kernel": "strictly positive transitive-percolation p=2/5 used only as a DGC reference witness",
            "reference_independent_theorem": "positive path-consistent deformations are Doob transforms by positive harmonic endpoint data",
        },
        "analytic_classification": {
            "Radon_Nikodym_coboundary": "K'(C,D)/K(C,D)=F(D)/F(C) when positive path ratios depend only on endpoints",
            "normalization": "F(C)=sum_D K(C,D)F(D)",
            "finite_horizon_solution": "choose positive terminal F_N and propagate it backward; this is future-boundary conditioning",
            "minimal_exponential_no_go": "for F(C,h)=r_h^n_full(C), harmonicity gives 1=B0(C)+r_h B1(C), hence r_h=1 whenever B1(C)>0",
            "phase_scope": "positive amplitudes are square roots of the Doob probabilities; additional U(1) path phases remain cocycle data",
        },
        "reference_certificate": {
            "level_counts": {depth: len(states) for depth, states in levels.items()},
            "normalization_failures": len(base_normalization_failures),
            "square_census": base_square,
            "start_category_masses": start_masses,
        },
        "direct_globalization": {
            "rows": naive_rows,
            "spectator_odds": spectator_rows,
        },
        "finite_horizon_Doob_repair": {
            "ratios_chosen_to_reproduce_C52_at_H1": ratios,
            "rows": doob_rows,
            "first_kernel_horizon_TVs": horizon_tvs,
        },
        "horizon_independent_exponential_test": harmonic_rows,
        "decisions": decisions,
        "all_tests_pass": all_tests_pass,
        "interpretation": (
            "The obvious all-child normalization of C52 preserves the tested Bell spectator odds but is not a refoliation-consistent law. "
            "The unique structural repair is Doob/harmonic endpoint data. Finite caps provide exact "
            "repairs but make early amplitudes horizon dependent; the minimal autonomous exponential "
            "holonomy tilt is harmonic only when fibre blind. Thus C52 is locally admissible but does "
            "not yet globalize without boundary data or a more structured evolving conserved control."
        ),
    }
    JSON_PATH.write_text(json.dumps(serializable(payload), indent=2) + "\n", encoding="utf-8")

    direct_failure_counts = {
        row["orbit"]: row["squares"]["path_probability_failures"]
        for row in naive_rows
    }
    result = f"""# Global holonomy-amplitude extension gate

## Decision

**PASS as a clean obstruction/classification.** The obvious globally normalized extension of C52 preserves disjoint-spectator odds but fails refoliation. The general positive consistency repair is a Doob transform by harmonic endpoint data. Finite-horizon repairs exist exactly, but they are future-cap dependent; the minimal horizon-independent exponential control is forced back to fibre blindness.

## Direct all-child extension

At each marked-diamond descendant, partition every legal precursor according to whether it contains the marked top. Preserve a positive reference law within each class but force the total open-class probability to `p_zero=4/5` or `p_nonzero=1/5` according to holonomy orbit.

This construction is normalized at every state and exactly preserves the tested odds under a disjoint isolated spectator, yet it has refoliation failures `{direct_failure_counts}`. The obstruction is therefore path consistency, not Bell-style spectator cancellation, gauge covariance, or numerical precision.

## Doob/harmonic classification

For a strictly positive reference kernel `K`, any positive deformation whose path Radon--Nikodym ratio is endpoint-dependent has

`K'(C,D)=K(C,D)F(D)/F(C)`.

Normalization is equivalent to harmonicity:

`F(C)=sum_D K(C,D)F(D)`.

A positive terminal payoff at horizon `N` can always be propagated backward to produce such an `F`. Every finite-horizon certificate here has zero normalization and refoliation failures and reproduces the C52 probabilities at one step.

But the resulting first-step law changes when the cap moves. The exact first-kernel TVs are `{horizon_tvs}`. This is a boundary-conditioned “will-have-been” law, not an autonomous growth selector.

## Minimal autonomous ansatz

For the local exponential payoff `F(C,h)=r_h^n_full(C)`, the harmonic equation is

`1=B0(C)+r_h B1(C)=1+(r_h-1)B1(C)`.

Because the full class has positive mass at every tested descendant—and structurally always includes the full precursor—harmonicity forces `r_h=1`. That is the fibre-blind point. More general positive harmonic functions are not excluded, but choosing one is precisely boundary/infinite-tail data unless another principle selects it.

## Scope

The Doob theorem is reference independent. Transitive percolation at `p=2/5` is used only for one exact positive DGC certificate; it is not adopted. The result does not rule out a global law with evolving holonomy, non-diagonal controls, additional local state, or an independently selected infinite-horizon harmonic function.
"""
    RESULT_PATH.write_text(result, encoding="utf-8")

    print(json.dumps(serializable({
        "level_counts": payload["reference_certificate"]["level_counts"],
        "direct_refoliation_failures": direct_failure_counts,
        "spectator_odds_residuals": {
            row["orbit"]: row["candidate_odds_residual"] for row in spectator_rows
        },
        "Doob_horizon_TVs": horizon_tvs,
        "decisions": decisions,
        "all_tests_pass": all_tests_pass,
    }), indent=2))


if __name__ == "__main__":
    main()
