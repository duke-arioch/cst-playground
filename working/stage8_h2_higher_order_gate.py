"""Continue the stage-8 H^2 channel through sewing orders three to six.

The order-two gate found a 289-dimensional affine space of intrinsic g values
for

    q_s(t) = 1 + f_s t + g_s t^2,  t = epsilon H.

This script first imposes the coefficient of t^3, which is still linear in g.
If consistent, it constructs an exact rational representative and audits the
remaining t^4, t^5 and t^6 coefficients.  A representative failure is not
reported as a global no-go unless the affine freedom has been exhausted.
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
import stage8_second_order_h2_channel_gate as second


HERE = Path(__file__).resolve().parent
PROBLEM_CACHE = HERE / "stage8_quadratic_problem_cache.pkl"
LIFT_CACHE = HERE / "stage8_exact_affine_line_lift_cache.pkl"
SOLUTION_CACHE = HERE / "stage8_h2_order3_solution_cache.pkl"
OUTPUT = HERE / "stage8_h2_higher_order_gate.json"
HORIZON = 8


def add_scaled(target, source, scale):
    if not scale:
        return
    for key, value in source.items():
        updated = target.get(key, Fraction(0)) + scale * value
        if updated:
            target[key] = updated
        elif key in target:
            del target[key]


def singleton(key):
    return {key: Fraction(1)}


def order_three_form(f_values, g_forms):
    """Coefficient of t^3 in product_i(1+f_i t+g_i t^2)."""
    result = {}
    for index, form in enumerate(g_forms):
        scale = sum(
            f_values[other] for other in range(3) if other != index
        )
        add_scaled(result, form, scale)
    constant = f_values[0] * f_values[1] * f_values[2]
    return result, constant


def comparison_data(problem, f_lookup):
    """Generate intrinsic f values and g forms for every two-birth diamond."""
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
                mean_f = sum(
                    value * f_lookup[key]
                    for key, value in mean_form.items()
                )
                child_data[support] = after, mean_form, mean_f

            for left_position, support_a in enumerate(ideals):
                after_a, mean_form_a, mean_a = child_data[support_a]
                for support_b in ideals[left_position + 1:]:
                    after_b, mean_form_b, mean_b = child_data[support_b]
                    left_keys = (
                        parent_classes[support_a], after_a[support_b]
                    )
                    right_keys = (
                        parent_classes[support_b], after_b[support_a]
                    )
                    yield {
                        "target_stage": base_stage + 1,
                        "parent_mask": mask,
                        "support_A": support_a,
                        "support_B": support_b,
                        "left_f": (
                            f_lookup[left_keys[0]], f_lookup[left_keys[1]],
                            mean_b,
                        ),
                        "right_f": (
                            f_lookup[right_keys[0]], f_lookup[right_keys[1]],
                            mean_a,
                        ),
                        "left_g_forms": (
                            singleton(left_keys[0]), singleton(left_keys[1]),
                            mean_form_b,
                        ),
                        "right_g_forms": (
                            singleton(right_keys[0]), singleton(right_keys[1]),
                            mean_form_a,
                        ),
                    }


def sewing_equations(problem, f_lookup):
    order_two = []
    order_three = []
    source_histograms = {2: Counter(), 3: Counter()}
    nonzero_sources = {2: [], 3: []}
    for number, item in enumerate(comparison_data(problem, f_lookup)):
        left_two = second.e2(item["left_f"])
        right_two = second.e2(item["right_f"])
        residual_two = left_two - right_two
        row_two = {}
        for form in item["left_g_forms"]:
            add_scaled(row_two, form, 1)
        for form in item["right_g_forms"]:
            add_scaled(row_two, form, -1)
        order_two.append((row_two, -residual_two))

        left_three, left_constant = order_three_form(
            item["left_f"], item["left_g_forms"]
        )
        right_three, right_constant = order_three_form(
            item["right_f"], item["right_g_forms"]
        )
        row_three = dict(left_three)
        add_scaled(row_three, right_three, -1)
        residual_three = left_constant - right_constant
        order_three.append((row_three, -residual_three))

        for order, residual in (
            (2, residual_two), (3, residual_three)
        ):
            source_histograms[order][str(residual)] += 1
            if residual:
                nonzero_sources[order].append({
                    "comparison_number": number,
                    "target_stage": item["target_stage"],
                    "parent_mask": item["parent_mask"],
                    "support_A": item["support_A"],
                    "support_B": item["support_B"],
                    "source_residual": str(residual),
                })
    audit = {
        str(order): {
            "source_residual_histogram": dict(source_histograms[order]),
            "nonzero_source_count": len(nonzero_sources[order]),
            "nonzero_sources": nonzero_sources[order][:20],
        }
        for order in (2, 3)
    }
    return tuple(order_two), tuple(order_three), audit


def polynomial_product_coefficients(f_values, g_values):
    coefficients = [Fraction(1)]
    for f_value, g_value in zip(f_values, g_values):
        updated = [Fraction(0)] * (len(coefficients) + 2)
        for degree, value in enumerate(coefficients):
            updated[degree] += value
            updated[degree + 1] += value * f_value
            updated[degree + 2] += value * g_value
        coefficients = updated
    return tuple(coefficients)


def evaluate_form(form, lookup):
    return sum(value * lookup.get(key, Fraction(0)) for key, value in form.items())


def full_audit(problem, f_lookup, g_lookup):
    violation_counts = Counter()
    maximum_residual = defaultdict(Fraction)
    samples = {order: [] for order in range(1, 7)}
    comparison_count = 0
    for item in comparison_data(problem, f_lookup):
        left_g = tuple(
            evaluate_form(form, g_lookup) for form in item["left_g_forms"]
        )
        right_g = tuple(
            evaluate_form(form, g_lookup) for form in item["right_g_forms"]
        )
        left = polynomial_product_coefficients(item["left_f"], left_g)
        right = polynomial_product_coefficients(item["right_f"], right_g)
        comparison_count += 1
        for order in range(1, 7):
            residual = left[order] - right[order]
            if not residual:
                continue
            violation_counts[order] += 1
            maximum_residual[order] = max(
                maximum_residual[order], abs(residual)
            )
            if len(samples[order]) < 5:
                samples[order].append({
                    "target_stage": item["target_stage"],
                    "parent_mask": item["parent_mask"],
                    "support_A": item["support_A"],
                    "support_B": item["support_B"],
                    "residual": str(residual),
                })
    return {
        "comparison_count": comparison_count,
        "per_order": {
            str(order): {
                "violation_count": violation_counts[order],
                "maximum_absolute_residual": str(maximum_residual[order]),
                "sample_violations": samples[order],
            }
            for order in range(1, 7)
        },
        "all_orders_pass": not violation_counts,
    }


def main():
    with PROBLEM_CACHE.open("rb") as handle:
        problem = pickle.load(handle)
    with LIFT_CACHE.open("rb") as handle:
        cached_lift = pickle.load(handle)
    f_lookup = cached_lift["full_base"]
    variables, _target, _new = stage8.variable_sets(problem["ledger"])

    locality_rows, _locality_variables, _locality_counts = bell.locality_rows(
        problem["ledger"]["parents"], problem["uniform"]
    )
    locality = tuple(
        (coefficients, Fraction(0))
        for stage, coefficients in locality_rows if stage <= HORIZON
    )
    order_two, order_three, source_audit = sewing_equations(problem, f_lookup)
    through_two = locality + order_two
    through_three = through_two + order_three
    print(
        "equations", len(locality), len(order_two), len(order_three),
        "variables", len(variables), flush=True,
    )
    print("sources", source_audit, flush=True)

    rank_audit = []
    for prime in bell.PRIMES:
        rank_two = second.modular_rank(
            through_two, variables, prime, augmented=False
        )
        rank_three = second.modular_rank(
            through_three, variables, prime, augmented=False
        )
        augmented_three = second.modular_rank(
            through_three, variables, prime, augmented=True
        )
        row = {
            "prime": prime,
            "rank_through_order_two": rank_two,
            "rank_through_order_three": rank_three,
            "augmented_rank_through_order_three": augmented_three,
            "order_three_consistent": rank_three == augmented_three,
            "affine_dimension_through_order_three": (
                len(variables) - rank_three
            ),
            "new_order_three_rank": rank_three - rank_two,
        }
        rank_audit.append(row)
        print("rank", row, flush=True)

    exact_solution = None
    exact_audit = None
    higher_audit = None
    if all(row["order_three_consistent"] for row in rank_audit):
        exact_solution, exact_audit = response.sparse_particular_solve(
            through_three, variables
        )
        print("exact", exact_audit, flush=True)
        if exact_solution is not None:
            with SOLUTION_CACHE.open("wb") as handle:
                pickle.dump({
                    "f_lookup": f_lookup,
                    "g_lookup": exact_solution,
                    "exact_audit": exact_audit,
                }, handle, protocol=pickle.HIGHEST_PROTOCOL)
            higher_audit = full_audit(
                problem, f_lookup, exact_solution
            )
            print("higher audit", higher_audit, flush=True)

    output = {
        "experiment": "stage-8 H^2 sewing through polynomial order six",
        "ansatz": "q_s(t)=1+f_s t+g_s t^2, t=epsilon H",
        "variable_count": len(variables),
        "locality_equation_count": len(locality),
        "order_two_equation_count": len(order_two),
        "order_three_equation_count": len(order_three),
        "source_audit": source_audit,
        "modular_rank_audit": rank_audit,
        "exact_order_three_solve": exact_audit,
        "free_zero_full_sewing_audit": higher_audit,
        "decision": {
            "prime_results_agree": len({
                (
                    row["order_three_consistent"],
                    row["affine_dimension_through_order_three"],
                ) for row in rank_audit
            }) == 1,
            "order_three_exactly_consistent": bool(
                exact_solution is not None
            ),
            "free_zero_representative_passes_orders_four_to_six": bool(
                higher_audit is not None and higher_audit["all_orders_pass"]
            ),
            "global_higher_order_no_go_proved": bool(
                exact_audit is not None
                and exact_audit.get("free_dimension") == 0
                and higher_audit is not None
                and not higher_audit["all_orders_pass"]
            ),
        },
        "scope_note": (
            "If affine freedom remains after order three, failure of the "
            "free-zero representative at orders four to six is diagnostic "
            "only and must be followed by a kernel-response gate."
        ),
    }
    OUTPUT.write_text(json.dumps(output, indent=2), encoding="utf-8")


if __name__ == "__main__":
    main()
