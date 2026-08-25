"""Lift the surviving stage-8 affine line exactly over the rationals.

The modular projective gate selected

    f_target(a) = f_compact + 2 d2 - 2 d3 + a d1.

This script solves the stage-8 equations for the base and tangent right-hand
sides simultaneously, sets the 281 genuinely new free coordinates to zero,
and audits nonlinear sewing across the candidate selector a=-1 and controls.
"""

from __future__ import annotations

from fractions import Fraction
import json
import pickle
from pathlib import Path

import sympy as sp

import completion_location_harmonic_generator_gate as harmonic
import completion_location_two_birth_sewing_gate as sewing
import local_kernel_group_scan as growth

import joint_read_bell_family_no_go as bell
import stage7_persistent_extension_gate as stage7
import stage8_quadratic_projective_gate as stage8


HERE = Path(__file__).resolve().parent
CACHE = HERE / "stage8_quadratic_problem_cache.pkl"
LIFT_CACHE = HERE / "stage8_exact_affine_line_lift_cache.pkl"


def multi_rhs_sparse_solve(rows, unknown, target_base, target_direction):
    index = {key: column for column, key in enumerate(unknown)}
    pivots = {}
    maximum_width = 0
    for row_number, coefficients in enumerate(rows):
        right_hand_sides = [
            -sum(
                coefficient * target.get(key, Fraction(0))
                for key, coefficient in coefficients.items()
                if key not in index
            )
            for target in (target_base, target_direction)
        ]
        row = {
            index[key]: coefficient
            for key, coefficient in coefficients.items()
            if key in index and coefficient
        }
        while row:
            pivot = min(row)
            if pivot not in pivots:
                inverse = Fraction(1, 1) / row[pivot]
                row = {
                    column: value * inverse
                    for column, value in row.items() if value * inverse
                }
                right_hand_sides = [
                    value * inverse for value in right_hand_sides
                ]
                pivots[pivot] = (row, tuple(right_hand_sides))
                maximum_width = max(maximum_width, len(row))
                break
            base_row, base_right = pivots[pivot]
            factor = row[pivot]
            for column, value in base_row.items():
                updated = row.get(column, Fraction(0)) - factor * value
                if updated:
                    row[column] = updated
                elif column in row:
                    del row[column]
            right_hand_sides = [
                value - factor * base_value
                for value, base_value in zip(
                    right_hand_sides, base_right
                )
            ]
        if not row and any(right_hand_sides):
            return None, {
                "consistent": False,
                "row_number": row_number,
                "residuals": tuple(str(value) for value in right_hand_sides),
            }
        if (row_number + 1) % 10000 == 0:
            print(
                "elimination", row_number + 1, "pivots", len(pivots),
                "max width", maximum_width, flush=True,
            )

    solutions = ({}, {})
    for pivot in sorted(pivots, reverse=True):
        row, right_hand_sides = pivots[pivot]
        for solution, right_hand_side in zip(solutions, right_hand_sides):
            value = right_hand_side - sum(
                coefficient * solution.get(column, Fraction(0))
                for column, coefficient in row.items() if column != pivot
            )
            if value:
                solution[pivot] = value
    result = []
    for solution in solutions:
        result.append({
            key: solution.get(column, Fraction(0))
            for key, column in index.items()
        })
    return tuple(result), {
        "consistent": True,
        "unknown_count": len(unknown),
        "pivot_count": len(pivots),
        "free_dimension": len(unknown) - len(pivots),
        "maximum_pivot_row_width": maximum_width,
    }


def combine(base, direction, parameter):
    return {
        key: base[key] + parameter * direction[key] for key in base
    }


def solution_summary(values, ledger, target_set):
    new_nonzero = {
        key: value for key, value in values.items()
        if key not in target_set and value
    }
    all_nonzero = [value for value in values.values() if value]
    return {
        "nonzero_class_count": len(all_nonzero),
        "nonzero_new_stage8_class_count": len(new_nonzero),
        "maximum_absolute_value": str(
            max((abs(value) for value in all_nonzero), default=0)
        ),
        "maximum_numerator_bits": max(
            (abs(value.numerator).bit_length() for value in all_nonzero),
            default=0,
        ),
        "maximum_denominator_bits": max(
            (value.denominator.bit_length() for value in all_nonzero),
            default=0,
        ),
        "new_minimum_stage_histogram": {
            str(stage): sum(
                ledger["class_minimum_stage"][key] == stage
                for key in new_nonzero
            )
            for stage in sorted({
                ledger["class_minimum_stage"][key] for key in new_nonzero
            })
        },
    }


def optimized_nonlinear_line_audit(problem, base, direction, parameters):
    potentials = tuple(
        combine(base, direction, Fraction(parameter))
        for parameter in parameters
    )
    audits = [
        {
            "a": parameter,
            "comparison_count": 0,
            "violation_count": 0,
            "maximum_residual_numerator": 0,
            "first_witness": None,
        }
        for parameter in parameters
    ]
    stage = 7
    for parent_number, parent in enumerate(problem["ledger"]["parents"][stage]):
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
            mean_terms = tuple(
                (
                    bell.read_class(
                        child, stage + 1, other,
                        problem["old_edges"], problem["old_cycle"],
                        problem["old_automorphisms"],
                    )[0],
                    probabilities[other],
                )
                for other, _maxima in sewing.transition_ideals(
                    child, stage + 1
                )
            )
            means = tuple(
                sum(probability * potential[key]
                    for key, probability in mean_terms)
                for potential in potentials
            )
            child_data[support] = (after, means)
        for left_index, support_a in enumerate(ideals):
            after_a, means_a = child_data[support_a]
            for support_b in ideals[left_index + 1:]:
                after_b, means_b = child_data[support_b]
                for audit, potential, mean_a, mean_b in zip(
                    audits, potentials, means_a, means_b
                ):
                    left = bell.elementary_three((
                        potential[class_at_parent[support_a]],
                        potential[after_a[support_b]], mean_b,
                    ))
                    right = bell.elementary_three((
                        potential[class_at_parent[support_b]],
                        potential[after_b[support_a]], mean_a,
                    ))
                    residual = tuple(
                        left_value - right_value
                        for left_value, right_value in zip(left, right)
                    )
                    audit["comparison_count"] += 1
                    if any(residual):
                        audit["violation_count"] += 1
                        audit["maximum_residual_numerator"] = max(
                            audit["maximum_residual_numerator"],
                            *(abs(value.numerator) for value in residual),
                        )
                        if audit["first_witness"] is None:
                            audit["first_witness"] = {
                                "parent_mask": mask,
                                "support_A": support_a,
                                "support_B": support_b,
                                "residual": tuple(str(value) for value in residual),
                            }
        if (parent_number + 1) % 25 == 0:
            print(
                "nonlinear parents", parent_number + 1,
                "of", len(problem["ledger"]["parents"][stage]),
                flush=True,
            )
    return tuple(audits)


def elementary_three_affine(base_values, direction_values):
    a, b, c = base_values
    da, db, dc = direction_values
    return (
        (a + b + c, da + db + dc, Fraction(0), Fraction(0)),
        (
            a*b + a*c + b*c,
            da*b + a*db + da*c + a*dc + db*c + b*dc,
            da*db + da*dc + db*dc,
            Fraction(0),
        ),
        (
            a*b*c,
            da*b*c + a*db*c + a*b*dc,
            da*db*c + da*b*dc + a*db*dc,
            da*db*dc,
        ),
    )


def optimized_symbolic_line_audit(problem, base, direction):
    polynomials = []
    comparisons = 0
    polynomial_comparisons = 0
    first_witness = None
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
            mean_terms = tuple(
                (
                    bell.read_class(
                        child, stage + 1, other,
                        problem["old_edges"], problem["old_cycle"],
                        problem["old_automorphisms"],
                    )[0],
                    probabilities[other],
                )
                for other, _maxima in sewing.transition_ideals(
                    child, stage + 1
                )
            )
            means = tuple(
                sum(probability * potential[key]
                    for key, probability in mean_terms)
                for potential in (base, direction)
            )
            child_data[support] = (after, means)
        for left_index, support_a in enumerate(ideals):
            after_a, (base_mean_a, direction_mean_a) = child_data[support_a]
            for support_b in ideals[left_index + 1:]:
                after_b, (base_mean_b, direction_mean_b) = child_data[support_b]
                left = elementary_three_affine(
                    (
                        base[class_at_parent[support_a]],
                        base[after_a[support_b]], base_mean_b,
                    ),
                    (
                        direction[class_at_parent[support_a]],
                        direction[after_a[support_b]], direction_mean_b,
                    ),
                )
                right = elementary_three_affine(
                    (
                        base[class_at_parent[support_b]],
                        base[after_b[support_a]], base_mean_a,
                    ),
                    (
                        direction[class_at_parent[support_b]],
                        direction[after_b[support_a]], direction_mean_a,
                    ),
                )
                residuals = tuple(
                    tuple(
                        left_value - right_value
                        for left_value, right_value in zip(
                            left_polynomial, right_polynomial
                        )
                    )
                    for left_polynomial, right_polynomial in zip(left, right)
                )
                comparisons += 1
                nonzero = tuple(
                    polynomial for polynomial in residuals
                    if any(polynomial)
                )
                if nonzero:
                    polynomial_comparisons += 1
                    polynomials.extend(nonzero)
                    if first_witness is None:
                        first_witness = {
                            "parent_mask": mask,
                            "support_A": support_a,
                            "support_B": support_b,
                            "residual_coefficient_rows": tuple(
                                tuple(str(value) for value in polynomial)
                                for polynomial in residuals
                            ),
                        }
        if (parent_number + 1) % 50 == 0:
            print(
                "symbolic nonlinear parents", parent_number + 1,
                "of", len(parents), flush=True,
            )
    symbol = sp.Symbol("a")
    sympy_polynomials = []
    for coefficients in polynomials:
        expression = sum(
            sp.Rational(value.numerator, value.denominator) * symbol**degree
            for degree, value in enumerate(coefficients)
        )
        if expression:
            sympy_polynomials.append(sp.Poly(expression, symbol, domain=sp.QQ))
    common = sympy_polynomials[0]
    for polynomial in sympy_polynomials[1:]:
        common = sp.gcd(common, polynomial)
    degree_histogram = {
        str(degree): sum(poly.degree() == degree for poly in sympy_polynomials)
        for degree in sorted({poly.degree() for poly in sympy_polynomials})
    }
    return {
        "comparison_count": comparisons,
        "nonzero_polynomial_comparison_count": polynomial_comparisons,
        "nonzero_residual_polynomial_count": len(sympy_polynomials),
        "residual_degree_histogram": degree_histogram,
        "common_polynomial_gcd": str(common.as_expr()),
        "common_root_exists": common.degree() > 0,
        "first_witness": first_witness,
    }
def main():
    if not CACHE.exists():
        raise FileNotFoundError("run stage8_quadratic_projective_gate.py first")
    print("loading cached stage-8 problem", flush=True)
    with CACHE.open("rb") as handle:
        problem = pickle.load(handle)
    source, target, new = stage8.variable_sets(problem["ledger"])
    if LIFT_CACHE.exists():
        print("loading cached exact affine-line lift", flush=True)
        with LIFT_CACHE.open("rb") as handle:
            lift = pickle.load(handle)
        full_base = lift["full_base"]
        full_direction = lift["full_direction"]
        solve_audit = lift["solve_audit"]
    else:
        compact, directions, _descriptors = stage8.stage7_family_values(
            target, problem["ledger"]
        )
        target_base = {
            key: compact[key] + 2 * directions[1][key]
            - 2 * directions[2][key]
            for key in target
        }
        target_direction = dict(directions[0])
        print(
            "solving", len(problem["rows"]), "rows", len(new),
            "unknown classes", flush=True,
        )
        solved, solve_audit = multi_rhs_sparse_solve(
            problem["rows"], new, target_base, target_direction
        )
        if solved is None:
            raise AssertionError(f"rational affine line failed: {solve_audit}")
        new_base, new_direction = solved
        full_base = dict(target_base)
        full_base.update(new_base)
        full_direction = dict(target_direction)
        full_direction.update(new_direction)
        with LIFT_CACHE.open("wb") as handle:
            pickle.dump({
                "full_base": full_base,
                "full_direction": full_direction,
                "solve_audit": solve_audit,
            }, handle, protocol=pickle.HIGHEST_PROTOCOL)
    linear_audit = {
        "base_residual_count": sum(
            bool(stage7.equation_residual(row, full_base))
            for row in problem["rows"]
        ),
        "direction_residual_count": sum(
            bool(stage7.equation_residual(row, full_direction))
            for row in problem["rows"]
        ),
    }
    print("exact solve", solve_audit, linear_audit, flush=True)

    interpolation = list(optimized_nonlinear_line_audit(
        problem, full_base, full_direction, (-1, 0, 1, 2, 3)
    ))
    for row in interpolation:
        print("nonlinear interpolation", row, flush=True)
    symbolic_line = optimized_symbolic_line_audit(
        problem, full_base, full_direction
    )
    print("symbolic nonlinear line", symbolic_line, flush=True)

    target_set = set(target)
    output = {
        "experiment": "exact rational lift of stage-8 surviving affine line",
        "target_line": "f_compact + 2 d2 - 2 d3 + a d1",
        "solve": solve_audit,
        "linear_audit": linear_audit,
        "base_solution_summary": solution_summary(
            full_base, problem["ledger"], target_set
        ),
        "direction_solution_summary": solution_summary(
            full_direction, problem["ledger"], target_set
        ),
        "nonlinear_degree_three_interpolation": {
            "points": interpolation,
            "passing_parameter_values": [
                row["a"] for row in interpolation
                if row["violation_count"] == 0
            ],
            "all_points_pass": not any(
                row["violation_count"] for row in interpolation
            ),
        },
        "symbolic_nonlinear_line_audit": symbolic_line,
        "decision": {
            "exact_rational_affine_line_lift_exists": True,
            "all_linear_rows_pass": not any(linear_audit.values()),
            "entire_line_passes_nonlinear_sewing": not any(
                row["violation_count"] for row in interpolation
            ),
            "free_zero_lift_has_selected_nonlinear_point": any(
                row["violation_count"] == 0 for row in interpolation
            ),
            "all_depth_law_proved": False,
        },
    }
    (HERE / "stage8_exact_affine_line_lift.json").write_text(
        json.dumps(output, indent=2), encoding="utf-8"
    )


if __name__ == "__main__":
    main()
