"""Search the exact stage-8 H^2 solution family for a compact intrinsic law.

The through-order-three equations define a 286-dimensional affine family in
15,934 class values g_s.  Coordinate sparsity of one eliminated representative
is not an invariant selection principle.  This gate instead substitutes nested
intrinsic reader/incidence feature models directly into the exact affine
equations and performs rational elimination in feature space.
"""

from __future__ import annotations

from collections import Counter
from fractions import Fraction
import json
import pickle
from pathlib import Path

import joint_read_bell_family_no_go as bell
import stage7_intrinsic_formula_search as search
import stage8_h2_higher_order_gate as higher
import stage8_quadratic_projective_gate as stage8


HERE = Path(__file__).resolve().parent
PROBLEM_CACHE = HERE / "stage8_quadratic_problem_cache.pkl"
LIFT_CACHE = HERE / "stage8_exact_affine_line_lift_cache.pkl"
OUTPUT = HERE / "stage8_h2_intrinsic_formula_gate.json"
HORIZON = 8


def gate_active(descriptor):
    return descriptor["both_readable"] and descriptor["full_support"]


def nested_vectors(source, descriptors, f_lookup):
    models = {
        "gate_only": {},
        "linear_incidence": {},
        "quadratic_incidence": {},
        "quadratic_plus_generated": {},
    }
    for key in source:
        descriptor = descriptors[key]
        active = gate_active(descriptor)
        gate = {"gate": Fraction(1)} if active else {}
        models["gate_only"][key] = gate
        if not active:
            for name in (
                "linear_incidence", "quadratic_incidence",
                "quadratic_plus_generated",
            ):
                models[name][key] = {}
            continue
        base = search.base_feature_values(descriptor)
        linear = dict(gate)
        for name in search.BASE_FEATURES:
            value = Fraction(base[name])
            if value:
                linear[name] = value
        models["linear_incidence"][key] = linear
        quadratic = search.feature_vector(descriptor, 2)
        models["quadratic_incidence"][key] = quadratic
        generated = dict(quadratic)
        f_value = f_lookup[key]
        if f_value * f_value:
            generated["generated:f^2"] = f_value * f_value
        for name in search.BASE_FEATURES:
            value = f_value * Fraction(base[name])
            if value:
                generated[f"generated:f*{name}"] = value
        models["quadratic_plus_generated"][key] = generated
    return models


def parameter_names(vectors):
    names = {name for vector in vectors.values() for name in vector}
    return tuple(sorted(
        names,
        key=lambda name: (
            name.startswith("generated:"), "*" in name,
            len(name), name,
        ),
    ))


def transformed_row(class_row, vectors):
    result = Counter()
    for key, class_weight in class_row.items():
        for name, feature_value in vectors[key].items():
            result[name] += class_weight * feature_value
    return {name: value for name, value in result.items() if value}


def exact_stream_solve(equations, vectors, names, label):
    index = {name: column for column, name in enumerate(names)}
    pivots = {}
    maximum_width = 0
    processed = 0
    for equation_number, (class_row, right_hand_side) in enumerate(equations):
        feature_row = transformed_row(class_row, vectors)
        row = {
            index[name]: value for name, value in feature_row.items() if value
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
                pivots[pivot] = row, rhs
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
        processed = equation_number + 1
        if not row and rhs:
            return None, {
                "consistent": False,
                "parameter_count": len(names),
                "pivot_count_at_failure": len(pivots),
                "first_inconsistent_equation": equation_number,
                "residual": str(rhs),
                "processed_equation_count": processed,
                "maximum_pivot_row_width": maximum_width,
            }
        if processed % 50000 == 0:
            print(
                label, "equations", processed, "pivots", len(pivots),
                "max width", maximum_width, flush=True,
            )
    values = {}
    for pivot in sorted(pivots, reverse=True):
        row, rhs = pivots[pivot]
        values[pivot] = rhs - sum(
            coefficient * values.get(column, Fraction(0))
            for column, coefficient in row.items() if column != pivot
        )
    solution = {
        name: values.get(column, Fraction(0))
        for name, column in index.items()
    }
    return solution, {
        "consistent": True,
        "parameter_count": len(names),
        "pivot_count": len(pivots),
        "free_parameter_dimension": len(names) - len(pivots),
        "processed_equation_count": processed,
        "maximum_pivot_row_width": maximum_width,
    }


def evaluate_formula(source, vectors, parameters):
    return {
        key: sum(
            parameters.get(name, Fraction(0)) * value
            for name, value in vectors[key].items()
        )
        for key in source
    }


def equation_audit(equations, lookup):
    violations = 0
    maximum = Fraction(0)
    for coefficients, rhs in equations:
        residual = sum(
            value * lookup[key] for key, value in coefficients.items()
        ) - rhs
        if residual:
            violations += 1
            maximum = max(maximum, abs(residual))
    return {
        "equation_count": len(equations),
        "violation_count": violations,
        "maximum_absolute_residual": str(maximum),
    }


def main():
    with PROBLEM_CACHE.open("rb") as handle:
        problem = pickle.load(handle)
    with LIFT_CACHE.open("rb") as handle:
        cached_lift = pickle.load(handle)
    f_lookup = cached_lift["full_base"]
    source, _target, _new = stage8.variable_sets(problem["ledger"])

    print("descriptors", len(source), flush=True)
    descriptors = {
        key: search.descriptor(key, problem["ledger"]) for key in source
    }
    models = nested_vectors(source, descriptors, f_lookup)

    locality_rows, _variables, _counts = bell.locality_rows(
        problem["ledger"]["parents"], problem["uniform"]
    )
    locality = tuple(
        (coefficients, Fraction(0))
        for stage, coefficients in locality_rows if stage <= HORIZON
    )
    order_two, order_three, source_audit = higher.sewing_equations(
        problem, f_lookup
    )
    equations = locality + order_two + order_three
    print(
        "exact affine equations", len(equations),
        "source audit", source_audit, flush=True,
    )

    results = []
    first_solution = None
    for label in (
        "gate_only", "linear_incidence", "quadratic_incidence",
        "quadratic_plus_generated",
    ):
        vectors = models[label]
        names = parameter_names(vectors)
        print("model", label, "parameters", len(names), flush=True)
        parameters, solve_audit = exact_stream_solve(
            equations, vectors, names, label
        )
        row = {
            "model": label,
            "parameter_count": len(names),
            "solve_audit": solve_audit,
            "exact_equation_audit": None,
            "full_order_one_through_six_audit": None,
            "nonzero_parameters": None,
            "value_census": None,
        }
        if parameters is not None:
            g_lookup = evaluate_formula(source, vectors, parameters)
            row["exact_equation_audit"] = equation_audit(
                equations, g_lookup
            )
            row["full_order_one_through_six_audit"] = higher.full_audit(
                problem, f_lookup, g_lookup
            )
            row["nonzero_parameters"] = {
                name: str(value) for name, value in parameters.items() if value
            }
            row["value_census"] = {
                "nonzero_class_count": sum(bool(v) for v in g_lookup.values()),
                "distinct_value_count": len(set(g_lookup.values())),
                "maximum_absolute_value": str(max(
                    (abs(value) for value in g_lookup.values()), default=0
                )),
            }
            if first_solution is None:
                first_solution = label
        results.append(row)
        print("model result", row, flush=True)

    output = {
        "experiment": "compact intrinsic formula search inside exact H^2 family",
        "affine_class_dimension": 286,
        "class_variable_count": len(source),
        "exact_affine_equation_count": len(equations),
        "nested_feature_models": results,
        "first_exact_feature_model": first_solution,
        "decision": {
            "compact_formula_found": first_solution is not None,
            "quadratic_or_simpler_formula_found": any(
                row["model"] != "quadratic_plus_generated"
                and row["solve_audit"]["consistent"]
                for row in results
            ),
            "algebra_augmented_formula_found": bool(
                results[-1]["solve_audit"]["consistent"]
            ),
            "feature_vocabulary_exhaustive": False,
        },
        "scope_note": (
            "Failure rejects only these invariant feature vocabularies; it "
            "does not reject the exact 286-dimensional stage-8 family."
        ),
        "premortem": {
            "analytical_test_first": "exact feature-space image membership",
            "observable_well_defined": "intrinsic read/incidence descriptors",
            "smuggled_assumption": (
                "feature vocabulary is explicit and tested in nested families"
            ),
            "algorithm_artifact": (
                "formula is substituted into original exact equations"
            ),
            "effect_size": "exact rational residuals",
            "simplest_alternative": (
                "coordinate sparsity is not used as evidence of compactness"
            ),
            "falsifier": "no intersection with each declared feature family",
        },
    }
    OUTPUT.write_text(json.dumps(output, indent=2), encoding="utf-8")


if __name__ == "__main__":
    main()
