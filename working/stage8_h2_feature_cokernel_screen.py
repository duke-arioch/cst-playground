"""Extract the exact compact-feature obstruction and screen cubic columns.

This is a column-generation diagnostic, not a blind cubic fit.  It eliminates
the 230-dimensional quadratic-plus-generated feature model while carrying the
signed measure on intrinsic descriptor types.  At the first contradiction it
evaluates every cubic monomial on that one exact cokernel measure and reports
the simplest columns that can couple to the missed source.
"""

from __future__ import annotations

from collections import Counter
from fractions import Fraction
import itertools
import json
import pickle
from pathlib import Path

import joint_read_bell_family_no_go as bell
import stage7_intrinsic_formula_search as search
import stage8_h2_higher_order_gate as higher
import stage8_h2_intrinsic_formula_gate as formula
import stage8_quadratic_projective_gate as stage8


HERE = Path(__file__).resolve().parent
PROBLEM_CACHE = HERE / "stage8_quadratic_problem_cache.pkl"
LIFT_CACHE = HERE / "stage8_exact_affine_line_lift_cache.pkl"
OUTPUT = HERE / "stage8_h2_feature_cokernel_screen.json"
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


def descriptor_signature(descriptor):
    base = search.base_feature_values(descriptor)
    return tuple(base[name] for name in search.BASE_FEATURES)


def class_measure(class_row, class_type):
    result = Counter()
    for key, value in class_row.items():
        type_index = class_type.get(key)
        if type_index is not None:
            result[type_index] += value
    return {key: value for key, value in result.items() if value}


def eliminate_with_measure(equations, vectors, names, class_type):
    index = {name: column for column, name in enumerate(names)}
    pivots = {}
    maximum_feature_width = 0
    maximum_measure_width = 0
    for equation_number, (class_row, right_hand_side) in enumerate(equations):
        transformed = formula.transformed_row(class_row, vectors)
        row = {
            index[name]: value for name, value in transformed.items() if value
        }
        measure = class_measure(class_row, class_type)
        rhs = right_hand_side
        while row:
            pivot = min(row)
            if pivot not in pivots:
                inverse = Fraction(1, 1) / row[pivot]
                row = {
                    column: value * inverse
                    for column, value in row.items() if value * inverse
                }
                measure = {
                    key: value * inverse
                    for key, value in measure.items() if value * inverse
                }
                rhs *= inverse
                pivots[pivot] = row, rhs, measure
                maximum_feature_width = max(maximum_feature_width, len(row))
                maximum_measure_width = max(maximum_measure_width, len(measure))
                break
            base, base_rhs, base_measure = pivots[pivot]
            factor = row[pivot]
            for column, value in base.items():
                updated = row.get(column, Fraction(0)) - factor * value
                if updated:
                    row[column] = updated
                elif column in row:
                    del row[column]
            rhs -= factor * base_rhs
            add_scaled(measure, base_measure, -factor)
        if not row and rhs:
            return measure, rhs, {
                "first_inconsistent_equation": equation_number,
                "pivot_count": len(pivots),
                "feature_parameter_count": len(names),
                "cokernel_descriptor_type_support": len(measure),
                "maximum_feature_pivot_width": maximum_feature_width,
                "maximum_measure_pivot_width": maximum_measure_width,
            }
        if (equation_number + 1) % 25000 == 0:
            print(
                "cokernel equations", equation_number + 1,
                "pivots", len(pivots),
                "measure width", maximum_measure_width, flush=True,
            )
    raise AssertionError("feature model was unexpectedly consistent")


def cubic_screen(measure, signatures):
    rows = []
    for left, middle, right in itertools.combinations_with_replacement(
        range(len(search.BASE_FEATURES)), 3
    ):
        value = sum(
            coefficient * signatures[type_index][left]
            * signatures[type_index][middle]
            * signatures[type_index][right]
            for type_index, coefficient in measure.items()
        )
        if not value:
            continue
        names = (
            search.BASE_FEATURES[left], search.BASE_FEATURES[middle],
            search.BASE_FEATURES[right],
        )
        rows.append({
            "monomial": "*".join(names),
            "distinct_factor_count": len(set(names)),
            "cokernel_coupling": str(value),
        })
    rows.sort(key=lambda row: (
        row["distinct_factor_count"], len(row["monomial"]), row["monomial"]
    ))
    return rows


def main():
    with PROBLEM_CACHE.open("rb") as handle:
        problem = pickle.load(handle)
    with LIFT_CACHE.open("rb") as handle:
        lifted = pickle.load(handle)
    f_lookup = lifted["full_base"]
    source, _target, _new = stage8.variable_sets(problem["ledger"])

    descriptors = {
        key: search.descriptor(key, problem["ledger"]) for key in source
    }
    models = formula.nested_vectors(source, descriptors, f_lookup)
    vectors = models["quadratic_plus_generated"]
    names = formula.parameter_names(vectors)

    signatures = []
    signature_index = {}
    class_type = {}
    for key in source:
        if not formula.gate_active(descriptors[key]):
            continue
        signature = descriptor_signature(descriptors[key])
        if signature not in signature_index:
            signature_index[signature] = len(signatures)
            signatures.append(signature)
        class_type[key] = signature_index[signature]

    locality_rows, _variables, _counts = bell.locality_rows(
        problem["ledger"]["parents"], problem["uniform"]
    )
    locality = tuple(
        (coefficients, Fraction(0))
        for stage, coefficients in locality_rows if stage <= HORIZON
    )
    order_two, order_three, _source_audit = higher.sewing_equations(
        problem, f_lookup
    )
    equations = locality + order_two + order_three
    print(
        "column screen", len(equations), "equations", len(names),
        "features", len(signatures), "descriptor types", flush=True,
    )
    measure, rhs, elimination_audit = eliminate_with_measure(
        equations, vectors, names, class_type
    )
    print("cokernel", rhs, elimination_audit, flush=True)
    cubics = cubic_screen(measure, signatures)
    print("nonzero cubic columns", len(cubics), "top", cubics[:20], flush=True)

    output = {
        "experiment": "exact feature cokernel cubic-column screen",
        "base_feature_count": len(search.BASE_FEATURES),
        "existing_feature_parameter_count": len(names),
        "active_descriptor_type_count": len(signatures),
        "elimination_audit": elimination_audit,
        "cokernel_right_hand_side": str(rhs),
        "cubic_monomial_count": len(tuple(
            itertools.combinations_with_replacement(
                range(len(search.BASE_FEATURES)), 3
            )
        )),
        "nonzero_cubic_coupling_count": len(cubics),
        "simplest_nonzero_cubic_columns": cubics[:50],
        "decision": {
            "some_cubic_aggregate_can_couple_to_obstruction": bool(cubics),
            "all_cubic_aggregates_are_blind": not cubics,
            "complete_cubic_formula_established": False,
        },
        "scope_note": (
            "A nonzero cokernel coupling identifies a column capable of "
            "breaking the first feature obstruction; it does not prove that "
            "adding that column makes the full formula system consistent."
        ),
    }
    OUTPUT.write_text(json.dumps(output, indent=2), encoding="utf-8")


if __name__ == "__main__":
    main()
