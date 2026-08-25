"""Extract and classify the exact stage-8 left-cokernel obstruction.

The nonlinear Jacobian has an inconsistent right-hand side modulo the linear
extension rows.  Because its quotient rank is one, two original nonlinear
residual coefficients suffice to exhibit the contradiction.  This gate finds
that pair and restricts their full (not linearized) scalar combination to the
entire affine linear-extension space.
"""

from __future__ import annotations

from collections import Counter, defaultdict
from fractions import Fraction
import json
import math
import pickle
from pathlib import Path

import completion_location_harmonic_generator_gate as harmonic
import completion_location_two_birth_sewing_gate as sewing
import local_kernel_group_scan as growth

import joint_read_bell_family_no_go as bell
import stage8_exact_affine_line_lift as lift
import stage8_nonlinear_kernel_response_gate as response
import stage8_quadratic_projective_gate as stage8


HERE = Path(__file__).resolve().parent
PROBLEM_CACHE = HERE / "stage8_quadratic_problem_cache.pkl"
LIFT_CACHE = HERE / "stage8_exact_affine_line_lift_cache.pkl"
JACOBIAN_CACHE = HERE / "stage8_nonlinear_jacobian_cache.pkl"


def exact_linear_pivots(equations, variables):
    index = {key: column for column, key in enumerate(variables)}
    pivots = {}
    for equation_number, (coefficients, rhs) in enumerate(equations):
        if rhs:
            raise AssertionError("linear kernel equation had nonzero rhs")
        row = {
            index[key]: value for key, value in coefficients.items() if value
        }
        while row:
            pivot = min(row)
            if pivot not in pivots:
                inverse = Fraction(1, 1) / row[pivot]
                row = {
                    column: value * inverse
                    for column, value in row.items() if value * inverse
                }
                pivots[pivot] = row
                break
            factor = row[pivot]
            base = pivots[pivot]
            for column, value in base.items():
                updated = row.get(column, Fraction(0)) - factor * value
                if updated:
                    row[column] = updated
                elif column in row:
                    del row[column]
        if (equation_number + 1) % 25000 == 0:
            print(
                "linear quotient", equation_number + 1,
                "pivots", len(pivots), flush=True,
            )
    return index, pivots


def reduce_row(coefficients, index, pivots):
    row = {
        index[key]: value for key, value in coefficients.items() if value
    }
    while True:
        active_pivots = [column for column in row if column in pivots]
        if not active_pivots:
            break
        pivot = min(active_pivots)
        factor = row[pivot]
        for column, value in pivots[pivot].items():
            updated = row.get(column, Fraction(0)) - factor * value
            if updated:
                row[column] = updated
            elif column in row:
                del row[column]
    return row


def proportionality(row, reference):
    if not row:
        return Fraction(0)
    pivot = min(reference)
    if pivot not in row:
        raise AssertionError("Jacobian quotient exceeded rank one")
    factor = row[pivot] / reference[pivot]
    if any(
        row.get(column, Fraction(0))
        != factor * reference.get(column, Fraction(0))
        for column in set(row) | set(reference)
    ):
        raise AssertionError("Jacobian quotient rows were not proportional")
    return factor


def find_cokernel_pair(jacobian, index, pivots):
    reference_index = None
    reference_row = None
    reference_rhs = None
    for equation_index, (coefficients, rhs) in enumerate(jacobian):
        row = reduce_row(coefficients, index, pivots)
        if reference_row is None and row:
            reference_index = equation_index
            reference_row = row
            reference_rhs = rhs
            continue
        if reference_row is None:
            if rhs:
                return {
                    "reference_index": None,
                    "witness_index": equation_index,
                    "multiplier": Fraction(0),
                    "rhs_mismatch": rhs,
                }
            continue
        factor = proportionality(row, reference_row)
        mismatch = rhs - factor * reference_rhs
        if mismatch:
            return {
                "reference_index": reference_index,
                "witness_index": equation_index,
                "multiplier": factor,
                "rhs_mismatch": mismatch,
                "quotient_support_size": len(reference_row),
            }
    raise AssertionError("no cokernel inconsistency found")


def residual_specs(problem, base, tangent, new_set, wanted_indices):
    wanted = set(index for index in wanted_indices if index is not None)
    found = {}
    equation_index = 0
    stage = 7
    for parent in problem["ledger"]["parents"][stage]:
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
        for left_position, support_a in enumerate(ideals):
            after_a, mean_form_a, mean_a = child_data[support_a]
            for support_b in ideals[left_position + 1:]:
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
                derivative_left = response.derivative_elementary(
                    left_values, left_forms
                )
                derivative_right = response.derivative_elementary(
                    right_values, right_forms
                )
                for component, (
                    base_l, base_r, derivative_l, derivative_r
                ) in enumerate(zip(
                    base_left, base_right, derivative_left, derivative_right
                )):
                    class_row = dict(derivative_l)
                    response.add_scaled(class_row, derivative_r, -1)
                    row = response.transformed_derivative(
                        class_row, new_set, tangent
                    )
                    rhs = -(base_l - base_r)
                    if row or rhs:
                        if equation_index in wanted:
                            found[equation_index] = {
                                "equation_index": equation_index,
                                "parent_mask": mask,
                                "support_A": support_a,
                                "support_B": support_b,
                                "component": component,
                                "left_values": left_values,
                                "right_values": right_values,
                                "left_forms": left_forms,
                                "right_forms": right_forms,
                                "rhs": rhs,
                                "derivative_row": row,
                            }
                        equation_index += 1
        if wanted <= set(found):
            break
    if wanted != set(found):
        raise AssertionError(
            f"failed to recover residual specs: {wanted - set(found)}"
        )
    return found


def transform_class_form(class_form, new_set, tangent, index, pivots):
    variable_row = response.transformed_derivative(
        class_form, new_set, tangent
    )
    return reduce_row(variable_row, index, pivots)


def polynomial_add(target, source, scale=Fraction(1)):
    for monomial, value in source.items():
        updated = target.get(monomial, Fraction(0)) + scale * value
        if updated:
            target[monomial] = updated
        elif monomial in target:
            del target[monomial]


def polynomial_multiply(left, right):
    result = {}
    for left_monomial, left_value in left.items():
        for right_monomial, right_value in right.items():
            monomial = tuple(sorted(left_monomial + right_monomial))
            result[monomial] = result.get(monomial, Fraction(0)) + (
                left_value * right_value
            )
    return {key: value for key, value in result.items() if value}


def affine_factor(base_value, free_form):
    result = {}
    if base_value:
        result[()] = base_value
    for column, value in free_form.items():
        if value:
            result[(column,)] = value
    return result


def elementary_component_polynomial(base_values, free_forms, component):
    factors = tuple(
        affine_factor(base_value, free_form)
        for base_value, free_form in zip(base_values, free_forms)
    )
    result = {}
    if component == 0:
        for factor in factors:
            polynomial_add(result, factor)
    elif component == 1:
        for left, right in ((0, 1), (0, 2), (1, 2)):
            polynomial_add(
                result, polynomial_multiply(factors[left], factors[right])
            )
    elif component == 2:
        polynomial_add(
            result,
            polynomial_multiply(
                polynomial_multiply(factors[0], factors[1]), factors[2]
            ),
        )
    else:
        raise AssertionError(f"unknown elementary component {component}")
    return result


def restricted_residual_polynomial(spec, new_set, tangent, index, pivots):
    left_free = tuple(
        transform_class_form(form, new_set, tangent, index, pivots)
        for form in spec["left_forms"]
    )
    right_free = tuple(
        transform_class_form(form, new_set, tangent, index, pivots)
        for form in spec["right_forms"]
    )
    left = elementary_component_polynomial(
        spec["left_values"], left_free, spec["component"]
    )
    right = elementary_component_polynomial(
        spec["right_values"], right_free, spec["component"]
    )
    polynomial_add(left, right, -1)
    return left


def is_rational_square(value):
    if value < 0:
        return False
    return (
        math.isqrt(value.numerator) ** 2 == value.numerator
        and math.isqrt(value.denominator) ** 2 == value.denominator
    )


def polynomial_summary(polynomial, variables):
    degree_histogram = Counter(len(monomial) for monomial in polynomial)
    active_columns = sorted({
        column for monomial in polynomial for column in monomial
    })
    constant = polynomial.get((), Fraction(0))
    linear_count = sum(len(monomial) == 1 for monomial in polynomial)
    root_witness = None
    if not linear_count and constant:
        quadratic = {
            monomial: value for monomial, value in polynomial.items()
            if len(monomial) == 2
        }
        for column in active_columns:
            coefficient = quadratic.get((column, column), Fraction(0))
            if coefficient and constant * coefficient < 0:
                root_squared = -constant / coefficient
                root_witness = {
                    "kind": "single_free_coordinate",
                    "variable": repr(variables[column]),
                    "root_squared": str(root_squared),
                    "rational_root": is_rational_square(root_squared),
                }
                break
        if root_witness is None:
            for left_position, left in enumerate(active_columns):
                for right in active_columns[left_position + 1:]:
                    coefficient = (
                        quadratic.get((left, left), Fraction(0))
                        + quadratic.get((left, right), Fraction(0))
                        + quadratic.get((right, right), Fraction(0))
                    )
                    if coefficient and constant * coefficient < 0:
                        root_squared = -constant / coefficient
                        root_witness = {
                            "kind": "equal_two_coordinate_ray",
                            "variables": (
                                repr(variables[left]), repr(variables[right])
                            ),
                            "root_squared": str(root_squared),
                            "rational_root": is_rational_square(root_squared),
                        }
                        break
                if root_witness is not None:
                    break
    return {
        "constant": str(constant),
        "term_count": len(polynomial),
        "degree_histogram": {
            str(degree): count
            for degree, count in sorted(degree_histogram.items())
        },
        "active_free_variable_count": len(active_columns),
        "linear_term_count": linear_count,
        "maximum_degree": max(degree_histogram, default=0),
        "is_nonzero_constant": bool(
            polynomial and set(polynomial) == {()}
        ),
        "opposite_sign_quadratic_ray": root_witness,
        "sample_terms": [
            {
                "monomial": tuple(repr(variables[column]) for column in monomial),
                "coefficient": str(value),
            }
            for monomial, value in sorted(
                polynomial.items(), key=lambda item: (len(item[0]), item[0])
            )[:20]
        ],
    }


def serializable_spec(spec):
    return {
        "equation_index": spec["equation_index"],
        "parent_mask": spec["parent_mask"],
        "support_A": spec["support_A"],
        "support_B": spec["support_B"],
        "elementary_symmetric_component": spec["component"] + 1,
        "base_residual": str(-spec["rhs"]),
    }


def main():
    with PROBLEM_CACHE.open("rb") as handle:
        problem = pickle.load(handle)
    with LIFT_CACHE.open("rb") as handle:
        cached_lift = pickle.load(handle)
    with JACOBIAN_CACHE.open("rb") as handle:
        cached_jacobian = pickle.load(handle)
    base = cached_lift["full_base"]
    tangent = cached_lift["full_direction"]
    jacobian = cached_jacobian["equations"]
    _source, _target, new = stage8.variable_sets(problem["ledger"])
    new_set = set(new)
    variables = new + (response.A_KEY,)
    linear = response.linear_kernel_equations(problem, new_set)

    index, pivots = exact_linear_pivots(linear, variables)
    witness = find_cokernel_pair(jacobian, index, pivots)
    print("cokernel pair", witness, flush=True)
    wanted = (witness["reference_index"], witness["witness_index"])
    specs = residual_specs(
        problem, base, tangent, new_set, wanted
    )
    for equation_index in wanted:
        cached_row, cached_rhs = jacobian[equation_index]
        spec = specs[equation_index]
        if cached_row != spec["derivative_row"] or cached_rhs != spec["rhs"]:
            raise AssertionError("reconstructed residual metadata disagreed")

    witness_polynomial = restricted_residual_polynomial(
        specs[witness["witness_index"]], new_set, tangent, index, pivots
    )
    if witness["reference_index"] is not None:
        reference_polynomial = restricted_residual_polynomial(
            specs[witness["reference_index"]], new_set, tangent,
            index, pivots,
        )
        polynomial_add(
            witness_polynomial, reference_polynomial,
            -witness["multiplier"],
        )
    summary = polynomial_summary(witness_polynomial, variables)
    print("restricted obstruction", summary, flush=True)

    output = {
        "experiment": "full nonlinear restriction of exact left-cokernel obstruction",
        "linear_pivot_count": len(pivots),
        "affine_free_dimension": len(variables) - len(pivots),
        "cokernel_pair": {
            **{
                key: str(value) if isinstance(value, Fraction) else value
                for key, value in witness.items()
            },
            "reference_residual": (
                serializable_spec(specs[witness["reference_index"]])
                if witness["reference_index"] is not None else None
            ),
            "witness_residual": serializable_spec(
                specs[witness["witness_index"]]
            ),
        },
        "restricted_obstruction_polynomial": summary,
        "decision": {
            "global_constant_no_go_proved": summary["is_nonzero_constant"],
            "higher_order_kernel_dependence_exists": (
                summary["maximum_degree"] >= 2
            ),
            "disconnected_solution_ruled_out": summary[
                "is_nonzero_constant"
            ],
        },
    }
    (HERE / "stage8_left_cokernel_obstruction_gate.json").write_text(
        json.dumps(output, indent=2), encoding="utf-8"
    )


if __name__ == "__main__":
    main()
