"""Test the minimal algebra-closed second-order response channel at stage 8.

For one Hermitian archive generator H, replace the failed linear factor by

    W_s = w_s [I + epsilon f_s H + epsilon^2 g_s H^2].

At order epsilon^2, exact two-birth sewing is linear in g:

    Delta e_1(g) = - Delta e_2(f).

Unread-effect locality gives the same homogeneous mean equation for g that it
gave for f, because the first-order locality equation has already been imposed.
This gate asks whether the exact stage-8 source -Delta e_2(f) lies in the image
of those intrinsic, register-aware g equations.  It deliberately stops at
order two; orders three through six are a later gate if this one passes.
"""

from __future__ import annotations

from collections import Counter, defaultdict
from fractions import Fraction
import json
import pickle
from pathlib import Path

import completion_location_harmonic_generator_gate as harmonic
import completion_location_two_birth_sewing_gate as sewing
import local_kernel_group_scan as growth

import joint_read_bell_family_no_go as bell
import stage8_nonlinear_kernel_response_gate as response
import stage8_quadratic_projective_gate as stage8


HERE = Path(__file__).resolve().parent
PROBLEM_CACHE = HERE / "stage8_quadratic_problem_cache.pkl"
LIFT_CACHE = HERE / "stage8_exact_affine_line_lift_cache.pkl"
OUTPUT = HERE / "stage8_second_order_h2_channel_gate.json"
HORIZON = 8
CONSTANT_KEY = "__second_order_rhs"


def e2(values):
    a, b, c = values
    return a * b + a * c + b * c


def sewing_equations(problem, f_values):
    """Return (stage, coefficients, rhs, metadata) for order-two sewing."""
    equations = []
    source_histogram = Counter()
    nonzero_sources = []
    comparison_count = 0
    for base_stage in range(bell.OLD_COUNT, HORIZON):
        for parent in problem["ledger"]["parents"][base_stage]:
            mask = parent["parent_mask"]
            ideals = tuple(
                support for support, _maxima
                in sewing.transition_ideals(mask, base_stage)
            )
            parent_classes = {
                support: bell.read_class(
                    mask, base_stage, support, problem["old_edges"],
                    problem["old_cycle"], problem["old_automorphisms"],
                )[0]
                for support in ideals
            }
            child_data = {}
            for support in ideals:
                child = growth.child_mask(mask, base_stage, support)
                after = {
                    other: bell.read_class(
                        child, base_stage + 1, other,
                        problem["old_edges"], problem["old_cycle"],
                        problem["old_automorphisms"],
                    )[0]
                    for other in ideals
                }
                probabilities = harmonic.probabilities(
                    child, base_stage + 1, problem["uniform"]
                )
                mean_form = defaultdict(Fraction)
                for other, _maxima in sewing.transition_ideals(
                    child, base_stage + 1
                ):
                    key = bell.read_class(
                        child, base_stage + 1, other,
                        problem["old_edges"], problem["old_cycle"],
                        problem["old_automorphisms"],
                    )[0]
                    mean_form[key] += probabilities[other]
                mean_form = dict(mean_form)
                mean_value = sum(
                    coefficient * f_values[key]
                    for key, coefficient in mean_form.items()
                )
                child_data[support] = (after, mean_form, mean_value)

            for left_position, support_a in enumerate(ideals):
                after_a, mean_form_a, mean_a = child_data[support_a]
                for support_b in ideals[left_position + 1:]:
                    after_b, mean_form_b, mean_b = child_data[support_b]
                    left_f = (
                        f_values[parent_classes[support_a]],
                        f_values[after_a[support_b]],
                        mean_b,
                    )
                    right_f = (
                        f_values[parent_classes[support_b]],
                        f_values[after_b[support_a]],
                        mean_a,
                    )
                    source_residual = e2(left_f) - e2(right_f)
                    rhs = -source_residual
                    coefficients = defaultdict(Fraction)
                    coefficients[parent_classes[support_a]] += 1
                    coefficients[after_a[support_b]] += 1
                    for key, value in mean_form_b.items():
                        coefficients[key] += value
                    coefficients[parent_classes[support_b]] -= 1
                    coefficients[after_b[support_a]] -= 1
                    for key, value in mean_form_a.items():
                        coefficients[key] -= value
                    coefficients = {
                        key: value for key, value in coefficients.items()
                        if value
                    }
                    comparison_count += 1
                    source_histogram[str(source_residual)] += 1
                    metadata = {
                        "target_stage": base_stage + 1,
                        "parent_mask": mask,
                        "support_A": support_a,
                        "support_B": support_b,
                        "source_residual": str(source_residual),
                    }
                    if source_residual:
                        nonzero_sources.append(metadata)
                    equations.append((
                        base_stage + 1, coefficients, rhs, metadata
                    ))
    return tuple(equations), {
        "comparison_count": comparison_count,
        "source_residual_histogram": dict(source_histogram),
        "nonzero_source_count": len(nonzero_sources),
        "nonzero_sources": nonzero_sources,
    }


def modular_rank(equations, variables, prime, augmented=False):
    rows = []
    ordered = variables
    if augmented:
        ordered += (CONSTANT_KEY,)
    for coefficients, rhs in equations:
        row = dict(coefficients)
        if augmented and rhs:
            row[CONSTANT_KEY] = -rhs
        rows.append(row)
    return bell.modular_rank(tuple(rows), ordered, prime)


def residual_audit(equations, solution):
    violations = []
    maximum = Fraction(0)
    for equation_number, (coefficients, rhs) in enumerate(equations):
        residual = sum(
            value * solution.get(key, Fraction(0))
            for key, value in coefficients.items()
        ) - rhs
        if residual:
            maximum = max(maximum, abs(residual))
            if len(violations) < 10:
                violations.append({
                    "equation_number": equation_number,
                    "residual": str(residual),
                })
    return {
        "equation_count": len(equations),
        "violation_count": sum(
            bool(sum(
                value * solution.get(key, Fraction(0))
                for key, value in coefficients.items()
            ) - rhs)
            for coefficients, rhs in equations
        ),
        "maximum_absolute_residual": str(maximum),
        "sample_violations": violations,
    }


def main():
    with PROBLEM_CACHE.open("rb") as handle:
        problem = pickle.load(handle)
    with LIFT_CACHE.open("rb") as handle:
        cached_lift = pickle.load(handle)
    f_values = cached_lift["full_base"]
    source, _target, _new = stage8.variable_sets(problem["ledger"])

    locality_rows, locality_variables, locality_counts = bell.locality_rows(
        problem["ledger"]["parents"], problem["uniform"]
    )
    locality = tuple(
        (coefficients, Fraction(0))
        for stage, coefficients in locality_rows if stage <= HORIZON
    )
    second_order_rows, source_audit = sewing_equations(problem, f_values)
    second_order = tuple(
        (coefficients, rhs)
        for stage, coefficients, rhs, _metadata in second_order_rows
        if stage <= HORIZON
    )
    equations = locality + second_order
    print(
        "system", len(source), "variables", len(locality), "locality",
        len(second_order), "order-two sewing", flush=True,
    )
    print(
        "source", source_audit["nonzero_source_count"],
        source_audit["source_residual_histogram"], flush=True,
    )

    rank_audit = []
    for prime in bell.PRIMES:
        coefficient_rank = modular_rank(
            equations, source, prime, augmented=False
        )
        augmented_rank = modular_rank(
            equations, source, prime, augmented=True
        )
        row = {
            "prime": prime,
            "coefficient_rank": coefficient_rank,
            "augmented_rank": augmented_rank,
            "source_in_image": coefficient_rank == augmented_rank,
            "solution_dimension_if_consistent": len(source) - coefficient_rank,
        }
        rank_audit.append(row)
        print("rank", row, flush=True)

    exact_solution = None
    exact_audit = None
    solution_audit = None
    if all(row["source_in_image"] for row in rank_audit):
        exact_solution, exact_audit = response.sparse_particular_solve(
            equations, source
        )
        print("exact solve", exact_audit, flush=True)
        if exact_solution is not None:
            solution_audit = residual_audit(equations, exact_solution)
            nonzero = {
                key: value for key, value in exact_solution.items() if value
            }
            solution_audit.update({
                "nonzero_g_class_count": len(nonzero),
                "maximum_absolute_g": str(max(
                    (abs(value) for value in nonzero.values()), default=0
                )),
                "active_stage_histogram": dict(Counter(
                    problem["ledger"]["class_minimum_stage"].get(key, -1)
                    for key in nonzero
                )),
            })
            print("solution", solution_audit, flush=True)

    output = {
        "experiment": "stage-8 algebra-closed H^2 response image gate",
        "ansatz": "W_s=w_s[I+epsilon f_s H+epsilon^2 g_s H^2]",
        "operator_algebra_note": (
            "The traceless part of H^2 alone cannot cancel Delta e2(f), "
            "because its identity component separately forces Delta e1(g)=0. "
            "H^2, or equivalently tied scalar and traceless channels, is minimal."
        ),
        "scope": (
            "necessary order-epsilon^2 gate only; passing does not establish "
            "the order-three-through-six sewing equations or positivity"
        ),
        "variable_count": len(source),
        "locality_variable_count": len(locality_variables),
        "locality_equation_count": len(locality),
        "locality_counts_by_stage": {
            str(stage): count for stage, count in sorted(locality_counts.items())
        },
        "second_order_sewing_equation_count": len(second_order),
        "source_audit": source_audit,
        "modular_rank_audit": rank_audit,
        "exact_solve": exact_audit,
        "exact_solution_audit": solution_audit,
        "decision": {
            "prime_results_agree": len({
                row["source_in_image"] for row in rank_audit
            }) == 1,
            "second_order_source_in_intrinsic_response_image": all(
                row["source_in_image"] for row in rank_audit
            ),
            "exact_second_order_solution_constructed": bool(
                solution_audit is not None
                and solution_audit["violation_count"] == 0
            ),
            "full_second_order_model_established": False,
        },
        "premortem": {
            "analytical_test_first": "clean: exact finite image membership",
            "observable_well_defined": "clean: operator sewing coefficient",
            "smuggled_assumption": (
                "flagged and isolated: algebra closure selects H^2, but CST "
                "does not yet uniquely derive the coefficient function g"
            ),
            "algorithm_artifact": "clean: exact rational equations",
            "effect_size": "clean: the source obstruction is exactly nonzero",
            "simplest_alternative": (
                "tested: traceless H^2 alone is analytically insufficient"
            ),
            "falsifier": "source absent from the locality/sewing image",
        },
    }
    OUTPUT.write_text(json.dumps(output, indent=2), encoding="utf-8")


if __name__ == "__main__":
    main()
