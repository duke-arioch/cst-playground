"""Diagnose why aggregate intrinsic features miss the second H^2 source."""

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
import stage7_intrinsic_formula_search as search
import stage8_h2_intrinsic_formula_gate as formula


HERE = Path(__file__).resolve().parent
PROBLEM_CACHE = HERE / "stage8_quadratic_problem_cache.pkl"
LIFT_CACHE = HERE / "stage8_exact_affine_line_lift_cache.pkl"
SOLUTION_CACHE = HERE / "stage8_h2_order3_solution_cache.pkl"
OUTPUT = HERE / "stage8_h2_feature_obstruction_diagnostic.json"


WITNESSES = (
    (2216439856764, 31, 63, "first_source_cluster"),
    (8826666620, 79, 95, "aggregate_feature_obstruction"),
)


def target_row(problem, f_lookup, mask, support_a, support_b):
    stage = 7
    ideals = tuple(
        support for support, _maxima in sewing.transition_ideals(mask, stage)
    )
    parent_classes = {
        support: bell.read_class(
            mask, stage, support, problem["old_edges"], problem["old_cycle"],
            problem["old_automorphisms"],
        )[0]
        for support in ideals
    }
    child_data = {}
    for support in (support_a, support_b):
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
        mean_f = sum(
            value * f_lookup[key] for key, value in mean_form.items()
        )
        child_data[support] = after, mean_form, mean_f

    after_a, mean_a, mean_f_a = child_data[support_a]
    after_b, mean_b, mean_f_b = child_data[support_b]
    left_f = (
        f_lookup[parent_classes[support_a]],
        f_lookup[after_a[support_b]], mean_f_b,
    )
    right_f = (
        f_lookup[parent_classes[support_b]],
        f_lookup[after_b[support_a]], mean_f_a,
    )
    row = defaultdict(Fraction)
    row[parent_classes[support_a]] += 1
    row[after_a[support_b]] += 1
    for key, value in mean_b.items():
        row[key] += value
    row[parent_classes[support_b]] -= 1
    row[after_b[support_a]] -= 1
    for key, value in mean_a.items():
        row[key] -= value
    row = {key: value for key, value in row.items() if value}
    source = (
        left_f[0] * left_f[1] + left_f[0] * left_f[2]
        + left_f[1] * left_f[2]
        - right_f[0] * right_f[1] - right_f[0] * right_f[2]
        - right_f[1] * right_f[2]
    )
    return row, -source


def scalar_descriptor(descriptor):
    return {
        key: value for key, value in descriptor.items()
        if key != "new_records" and isinstance(value, (bool, int))
    }


def signature(values):
    return tuple(sorted(values.items()))


def grouped_row(row, descriptions, selector):
    grouped = defaultdict(Fraction)
    for key, coefficient in row.items():
        grouped[signature(selector(descriptions[key]))] += coefficient
    return {
        repr(key): str(value) for key, value in grouped.items() if value
    }


def serializable_record(record):
    return {
        key: list(value) if isinstance(value, tuple) else value
        for key, value in record.items()
    }


def main():
    with PROBLEM_CACHE.open("rb") as handle:
        problem = pickle.load(handle)
    with LIFT_CACHE.open("rb") as handle:
        lifted = pickle.load(handle)
    with SOLUTION_CACHE.open("rb") as handle:
        solved = pickle.load(handle)
    f_lookup = lifted["full_base"]
    g_lookup = solved["g_lookup"]

    output_rows = []
    for mask, support_a, support_b, label in WITNESSES:
        row, rhs = target_row(
            problem, f_lookup, mask, support_a, support_b
        )
        descriptions = {
            key: search.descriptor(key, problem["ledger"]) for key in row
        }
        quadratic_vectors = {
            key: search.feature_vector(descriptions[key], 2) for key in row
        }
        quadratic_row = formula.transformed_row(row, quadratic_vectors)
        exact_value = sum(
            coefficient * g_lookup[key] for key, coefficient in row.items()
        )
        terms = []
        for key, coefficient in sorted(row.items(), key=lambda item: repr(item[0])):
            descriptor = descriptions[key]
            terms.append({
                "coefficient": str(coefficient),
                "f": str(f_lookup[key]),
                "g": str(g_lookup[key]),
                "minimum_stage": problem["ledger"]["class_minimum_stage"][key],
                "scalar_descriptor": scalar_descriptor(descriptor),
                "new_records": [
                    serializable_record(record)
                    for record in descriptor["new_records"]
                ],
            })
        output_rows.append({
            "label": label,
            "parent_mask": mask,
            "support_A": support_a,
            "support_B": support_b,
            "class_row_width": len(row),
            "required_right_hand_side": str(rhs),
            "exact_solution_left_hand_side": str(exact_value),
            "quadratic_feature_row_width": len(quadratic_row),
            "quadratic_feature_row": {
                name: str(value) for name, value in quadratic_row.items()
            },
            "grouped_by_current_base_descriptor": grouped_row(
                row, descriptions, search.base_feature_values
            ),
            "grouped_by_all_scalar_descriptor_fields": grouped_row(
                row, descriptions, scalar_descriptor
            ),
            "terms": terms,
        })
        print(label, output_rows[-1], flush=True)

    output = {
        "experiment": "feature blindness diagnostic for H^2 source",
        "witnesses": output_rows,
        "decision": {
            "current_aggregate_features_are_completely_blind_to_second_cluster": (
                not output_rows[1]["grouped_by_current_base_descriptor"]
            ),
            "all_scalar_descriptor_fields_are_completely_blind": (
                not output_rows[1]["grouped_by_all_scalar_descriptor_fields"]
            ),
            "higher_polynomial_degree_in_current_aggregates_can_help": bool(
                output_rows[1]["grouped_by_current_base_descriptor"]
            ),
        },
    }
    OUTPUT.write_text(json.dumps(output, indent=2), encoding="utf-8")


if __name__ == "__main__":
    main()
