"""Test whether the stage-8 linear kernel can repair nonlinear sewing.

At the free-zero exact lift, five of 68,417 nonlinear comparisons fail.  This
gate differentiates every nonlinear residual with respect to the 281 new-stage
linear kernel directions plus the surviving line tangent, while retaining all
currently clean comparisons.  It then tests exact image membership and, when
consistent, constructs a rational Newton correction and audits it finitely.
"""

from __future__ import annotations

from collections import defaultdict
from fractions import Fraction
import json
import pickle
from pathlib import Path

import completion_location_harmonic_generator_gate as harmonic
import completion_location_two_birth_sewing_gate as sewing
import local_kernel_group_scan as growth

import joint_read_bell_family_no_go as bell
import stage7_persistent_extension_gate as stage7
import stage8_exact_affine_line_lift as lift
import stage8_quadratic_projective_gate as stage8


HERE = Path(__file__).resolve().parent
PROBLEM_CACHE = HERE / "stage8_quadratic_problem_cache.pkl"
LIFT_CACHE = HERE / "stage8_exact_affine_line_lift_cache.pkl"
JACOBIAN_CACHE = HERE / "stage8_nonlinear_jacobian_cache.pkl"
A_KEY = "__surviving_line_tangent"
CONSTANT_KEY = "__jacobian_rhs"


def add_scaled(target, source, scale):
    if not scale:
        return
    for key, value in source.items():
        updated = target.get(key, Fraction(0)) + scale * value
        if updated:
            target[key] = updated
        elif key in target:
            del target[key]


def derivative_elementary(values, forms):
    x, y, z = values
    dx, dy, dz = forms
    first = {}
    add_scaled(first, dx, 1)
    add_scaled(first, dy, 1)
    add_scaled(first, dz, 1)
    second = {}
    add_scaled(second, dx, y + z)
    add_scaled(second, dy, x + z)
    add_scaled(second, dz, x + y)
    third = {}
    add_scaled(third, dx, y * z)
    add_scaled(third, dy, x * z)
    add_scaled(third, dz, x * y)
    return first, second, third


def transformed_derivative(class_row, new_set, tangent):
    row = {
        key: value for key, value in class_row.items()
        if key in new_set and value
    }
    tangent_value = sum(
        value * tangent[key] for key, value in class_row.items()
    )
    if tangent_value:
        row[A_KEY] = tangent_value
    return row


def nonlinear_jacobian_equations(problem, base, tangent, new_set):
    equations = []
    comparison_count = 0
    raw_coefficient_count = 0
    nonzero_rhs_count = 0
    stage = 7
    parents = problem["ledger"]["parents"][stage]
    for parent_number, parent in enumerate(parents):
        mask = parent["parent_mask"]
        ideals = tuple(
            support for support, _maxima
            in sewing.transition_ideals(mask, stage)
        )
        class_at_parent = {
            support: bell.read_class(
                mask, stage, support, problem["old_edges"],
                problem["old_cycle"], problem["old_automorphisms"],
            )[0]
            for support in ideals
        }
        child_data = {}
        for support in ideals:
            child = growth.child_mask(mask, stage, support)
            after = {
                other: bell.read_class(
                    child, stage + 1, other, problem["old_edges"],
                    problem["old_cycle"], problem["old_automorphisms"],
                )[0]
                for other in ideals
            }
            probabilities = harmonic.probabilities(
                child, stage + 1, problem["uniform"]
            )
            mean_form = defaultdict(Fraction)
            for other, _maxima in sewing.transition_ideals(child, stage + 1):
                key = bell.read_class(
                    child, stage + 1, other, problem["old_edges"],
                    problem["old_cycle"], problem["old_automorphisms"],
                )[0]
                mean_form[key] += probabilities[other]
            mean_form = dict(mean_form)
            mean_value = sum(
                coefficient * base[key]
                for key, coefficient in mean_form.items()
            )
            child_data[support] = (after, mean_form, mean_value)
        for left_index, support_a in enumerate(ideals):
            after_a, mean_form_a, mean_a = child_data[support_a]
            for support_b in ideals[left_index + 1:]:
                after_b, mean_form_b, mean_b = child_data[support_b]
                left_values = (
                    base[class_at_parent[support_a]],
                    base[after_a[support_b]], mean_b,
                )
                right_values = (
                    base[class_at_parent[support_b]],
                    base[after_b[support_a]], mean_a,
                )
                left_forms = (
                    {class_at_parent[support_a]: Fraction(1)},
                    {after_a[support_b]: Fraction(1)}, mean_form_b,
                )
                right_forms = (
                    {class_at_parent[support_b]: Fraction(1)},
                    {after_b[support_a]: Fraction(1)}, mean_form_a,
                )
                base_left = bell.elementary_three(left_values)
                base_right = bell.elementary_three(right_values)
                derivative_left = derivative_elementary(
                    left_values, left_forms
                )
                derivative_right = derivative_elementary(
                    right_values, right_forms
                )
                comparison_count += 1
                for base_l, base_r, derivative_l, derivative_r in zip(
                    base_left, base_right, derivative_left, derivative_right
                ):
                    class_row = dict(derivative_l)
                    add_scaled(class_row, derivative_r, -1)
                    row = transformed_derivative(
                        class_row, new_set, tangent
                    )
                    rhs = -(base_l - base_r)
                    raw_coefficient_count += 1
                    nonzero_rhs_count += int(bool(rhs))
                    if row or rhs:
                        equations.append((row, rhs))
        if (parent_number + 1) % 25 == 0:
            print(
                "Jacobian parents", parent_number + 1,
                "of", len(parents), "rows", len(equations), flush=True,
            )
    return tuple(equations), {
        "comparison_count": comparison_count,
        "raw_polynomial_coefficient_count": raw_coefficient_count,
        "nontrivial_jacobian_equation_count": len(equations),
        "nonzero_obstruction_coefficient_count": nonzero_rhs_count,
    }


def linear_kernel_equations(problem, new_set):
    equations = []
    for coefficients in problem["rows"]:
        row = {
            key: value for key, value in coefficients.items()
            if key in new_set and value
        }
        if row:
            equations.append((row, Fraction(0)))
    return tuple(equations)


def modular_rank_equations(equations, variables, prime, augmented=False):
    rows = []
    ordered = variables
    if augmented:
        ordered = variables + (CONSTANT_KEY,)
    for coefficients, rhs in equations:
        row = dict(coefficients)
        if augmented and rhs:
            row[CONSTANT_KEY] = -rhs
        rows.append(row)
    return bell.modular_rank(tuple(rows), ordered, prime)


def sparse_particular_solve(equations, variables):
    index = {key: column for column, key in enumerate(variables)}
    pivots = {}
    maximum_width = 0
    for equation_number, (coefficients, right_hand_side) in enumerate(equations):
        row = {
            index[key]: value for key, value in coefficients.items() if value
        }
        rhs = right_hand_side
        while row:
            pivot = min(row)
            if pivot not in pivots:
                inverse = Fraction(1, 1) / row[pivot]
                row = {
                    column: value * inverse
                    for column, value in row.items() if value * inverse
                }
                rhs *= inverse
                pivots[pivot] = (row, rhs)
                maximum_width = max(maximum_width, len(row))
                break
            base, base_rhs = pivots[pivot]
            factor = row[pivot]
            for column, value in base.items():
                updated = row.get(column, Fraction(0)) - factor * value
                if updated:
                    row[column] = updated
                elif column in row:
                    del row[column]
            rhs -= factor * base_rhs
        if not row and rhs:
            return None, {
                "consistent": False,
                "equation_number": equation_number,
                "residual": str(rhs),
            }
        if (equation_number + 1) % 25000 == 0:
            print(
                "exact Jacobian elimination", equation_number + 1,
                "pivots", len(pivots), "max width", maximum_width,
                flush=True,
            )
    solution = {}
    for pivot in sorted(pivots, reverse=True):
        row, rhs = pivots[pivot]
        value = rhs - sum(
            coefficient * solution.get(column, Fraction(0))
            for column, coefficient in row.items() if column != pivot
        )
        if value:
            solution[pivot] = value
    return {
        key: solution.get(column, Fraction(0))
        for key, column in index.items()
    }, {
        "consistent": True,
        "variable_count": len(variables),
        "pivot_count": len(pivots),
        "free_dimension": len(variables) - len(pivots),
        "maximum_pivot_row_width": maximum_width,
    }


def main():
    with PROBLEM_CACHE.open("rb") as handle:
        problem = pickle.load(handle)
    with LIFT_CACHE.open("rb") as handle:
        cached_lift = pickle.load(handle)
    base = cached_lift["full_base"]
    tangent = cached_lift["full_direction"]
    _source, _target, new = stage8.variable_sets(problem["ledger"])
    new_set = set(new)
    variables = new + (A_KEY,)

    if JACOBIAN_CACHE.exists():
        print("loading cached nonlinear Jacobian", flush=True)
        with JACOBIAN_CACHE.open("rb") as handle:
            cached = pickle.load(handle)
        jacobian = cached["equations"]
        jacobian_audit = cached["audit"]
    else:
        jacobian, jacobian_audit = nonlinear_jacobian_equations(
            problem, base, tangent, new_set
        )
        with JACOBIAN_CACHE.open("wb") as handle:
            pickle.dump(
                {"equations": jacobian, "audit": jacobian_audit},
                handle, protocol=pickle.HIGHEST_PROTOCOL,
            )
    linear = linear_kernel_equations(problem, new_set)
    combined = linear + jacobian
    print(
        "equations", len(linear), len(jacobian), len(combined),
        jacobian_audit, flush=True,
    )

    rank_rows = []
    for prime in bell.PRIMES:
        linear_rank = modular_rank_equations(
            linear, variables, prime
        )
        combined_rank = modular_rank_equations(
            combined, variables, prime
        )
        augmented_rank = modular_rank_equations(
            combined, variables, prime, augmented=True
        )
        row = {
            "prime": prime,
            "linear_kernel_constraint_rank": linear_rank,
            "combined_jacobian_rank": combined_rank,
            "augmented_obstruction_rank": augmented_rank,
            "obstruction_in_jacobian_image": (
                combined_rank == augmented_rank
            ),
            "jacobian_repair_dimension": len(variables) - combined_rank,
            "new_independent_nonlinear_linearizations": (
                combined_rank - linear_rank
            ),
        }
        rank_rows.append(row)
        print("Jacobian rank", row, flush=True)

    exact_solution = None
    exact_audit = None
    finite_audit = None
    exact_solution, exact_audit = sparse_particular_solve(
        combined, variables
    )
    print("exact Jacobian solve", exact_audit, flush=True)
    if exact_solution is not None:
        corrected = {
            key: base[key]
            + exact_solution.get(A_KEY, Fraction(0)) * tangent[key]
            + exact_solution.get(key, Fraction(0))
            for key in base
        }
        zero_direction = {key: Fraction(0) for key in corrected}
        finite_audit = lift.optimized_nonlinear_line_audit(
            problem, corrected, zero_direction, (0,)
        )[0]
        finite_audit["selected_line_coordinate_shift"] = str(
            exact_solution.get(A_KEY, Fraction(0))
        )
        finite_audit["nonzero_new_kernel_coordinates"] = sum(
            bool(exact_solution.get(key, Fraction(0))) for key in new
        )
        finite_audit["maximum_absolute_kernel_coordinate"] = str(
            max(
                (abs(exact_solution.get(key, Fraction(0))) for key in new),
                default=0,
            )
        )
        print("finite corrected audit", finite_audit, flush=True)

    output = {
        "experiment": "stage-8 nonlinear response of exact linear kernel",
        "jacobian_construction": jacobian_audit,
        "linear_kernel_equation_count": len(linear),
        "combined_equation_count": len(combined),
        "modular_rank_audit": rank_rows,
        "exact_jacobian_solve": exact_audit,
        "finite_newton_corrected_audit": finite_audit,
        "decision": {
            "prime_results_agree": len({
                (
                    row["obstruction_in_jacobian_image"],
                    row["jacobian_repair_dimension"],
                ) for row in rank_rows
            }) == 1,
            "local_kernel_repair_exists": all(
                row["obstruction_in_jacobian_image"] for row in rank_rows
            ),
            "finite_exact_repair_achieved": bool(
                finite_audit is not None
                and finite_audit["violation_count"] == 0
            ),
            "global_nonlinear_no_go_proved": False,
        },
    }
    (HERE / "stage8_nonlinear_kernel_response_gate.json").write_text(
        json.dumps(output, indent=2), encoding="utf-8"
    )


if __name__ == "__main__":
    main()
