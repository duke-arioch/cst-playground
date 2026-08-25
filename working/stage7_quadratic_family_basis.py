"""Construct the exact three-direction quotient basis of the quadratic law.

Feature coefficients contain many identities on the finite class space.  This
gate quotients those parameter redundancies and returns directions defined by
their intrinsic class-function values.  It also checks the full affine family
against nonlinear sewing on a degree-three interpolation simplex.
"""

from __future__ import annotations

from collections import Counter
from fractions import Fraction
import itertools
import json
import math
from pathlib import Path

import stage7_intrinsic_formula_search as search
import stage7_persistent_extension_gate as extension


HERE = Path(__file__).resolve().parent


def feature_system(problem, source, fixed, descriptors):
    vectors = {
        key: search.feature_vector(descriptors[key], 2) for key in source
    }
    names = tuple(sorted(
        {name for vector in vectors.values() for name in vector},
        key=lambda name: ("*" in name, len(name), name),
    ))
    equations = []
    for row in problem["rows"]:
        coefficients = Counter()
        for key, weight in row.items():
            for name, value in vectors[key].items():
                coefficients[name] += weight * value
        equations.append((dict(coefficients), Fraction(0)))
    for key, value in fixed.items():
        equations.append((vectors[key], value))
    return vectors, names, equations


def affine_parameter_basis(equations, names):
    index = {name: column for column, name in enumerate(names)}
    pivots = {}
    for equation_number, (coefficients, right_hand_side) in enumerate(equations):
        row = {
            index[name]: Fraction(value)
            for name, value in coefficients.items() if value
        }
        rhs = Fraction(right_hand_side)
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
            raise AssertionError(
                f"quadratic family became inconsistent at {equation_number}"
            )
    free = tuple(column for column in range(len(names)) if column not in pivots)

    particular = {}
    for pivot in sorted(pivots, reverse=True):
        row, rhs = pivots[pivot]
        particular[pivot] = rhs - sum(
            value * particular.get(column, Fraction(0))
            for column, value in row.items() if column != pivot
        )

    null = []
    for free_column in free:
        vector = {free_column: Fraction(1)}
        for pivot in sorted(pivots, reverse=True):
            row, _rhs = pivots[pivot]
            value = -sum(
                coefficient * vector.get(column, Fraction(0))
                for column, coefficient in row.items() if column != pivot
            )
            if value:
                vector[pivot] = value
        null.append(vector)
    return particular, tuple(null), {
        "parameter_count": len(names),
        "pivot_count": len(pivots),
        "parameter_nullity": len(free),
    }


def evaluate_parameters(parameter_vector, names, feature_vectors):
    named = {
        names[column]: value for column, value in parameter_vector.items()
        if value
    }
    return {
        key: sum(
            named.get(name, Fraction(0)) * value
            for name, value in features.items()
        )
        for key, features in feature_vectors.items()
    }


def quotient_function_basis(parameter_null, names, feature_vectors, source):
    source_index = {key: position for position, key in enumerate(source)}
    pivots = {}
    selected = []
    for raw_parameter in parameter_null:
        function = evaluate_parameters(
            raw_parameter, names, feature_vectors
        )
        row = {
            source_index[key]: value for key, value in function.items() if value
        }
        parameter = dict(raw_parameter)
        while row:
            pivot = min(row)
            if pivot not in pivots:
                inverse = Fraction(1, 1) / row[pivot]
                row = {
                    column: value * inverse
                    for column, value in row.items() if value * inverse
                }
                parameter = {
                    column: value * inverse
                    for column, value in parameter.items() if value * inverse
                }
                pivots[pivot] = (row, parameter)
                selected.append((row, parameter))
                break
            base_row, base_parameter = pivots[pivot]
            factor = row[pivot]
            for column, value in base_row.items():
                updated = row.get(column, Fraction(0)) - factor * value
                if updated:
                    row[column] = updated
                elif column in row:
                    del row[column]
            for column, value in base_parameter.items():
                updated = parameter.get(column, Fraction(0)) - factor * value
                if updated:
                    parameter[column] = updated
                elif column in parameter:
                    del parameter[column]
    return tuple(selected)


def primitive_direction(row, parameter, source, names):
    denominator = 1
    for value in itertools.chain(row.values(), parameter.values()):
        denominator = math.lcm(denominator, value.denominator)
    integers = [int(value * denominator) for value in row.values()]
    divisor = 0
    for value in integers:
        divisor = math.gcd(divisor, abs(value))
    scale = Fraction(denominator, divisor or 1)
    if row[min(row)] < 0:
        scale = -scale
    function = {
        source[column]: value * scale for column, value in row.items()
    }
    parameters = {
        names[column]: value * scale
        for column, value in parameter.items() if value * scale
    }
    return function, parameters


def add_functions(base, directions, coefficients):
    return {
        key: base[key] + sum(
            coefficient * direction.get(key, Fraction(0))
            for coefficient, direction in zip(coefficients, directions)
        )
        for key in base
    }


def serializable_direction(index, function, parameters, ledger):
    nonzero = {key: value for key, value in function.items() if value}
    stages = Counter(
        ledger["class_minimum_stage"][key] for key in nonzero
    )
    return {
        "direction": index,
        "nonzero_class_count": len(nonzero),
        "maximum_absolute_value": str(max(abs(v) for v in nonzero.values())),
        "value_histogram": {
            str(value): sum(item == value for item in nonzero.values())
            for value in sorted(set(nonzero.values()))
        },
        "minimum_stage_histogram": {
            str(stage): count for stage, count in sorted(stages.items())
        },
        "feature_expression": {
            name: str(value) for name, value in parameters.items()
        },
    }


def main():
    problem = extension.uniform_problem()
    source, target = extension.variable_sets(problem["ledger"])
    fixed, _profile, _prime = extension.persistent_target(
        problem["rows"], source, target, problem["ledger"]
    )
    descriptors = {
        key: search.descriptor(key, problem["ledger"]) for key in source
    }
    features, names, equations = feature_system(
        problem, source, fixed, descriptors
    )
    _particular, parameter_null, parameter_audit = affine_parameter_basis(
        equations, names
    )
    quotient = quotient_function_basis(
        parameter_null, names, features, source
    )
    directions = []
    direction_rows = []
    for index, (row, parameter) in enumerate(quotient, start=1):
        function, expression = primitive_direction(
            row, parameter, source, names
        )
        directions.append(function)
        direction_rows.append(serializable_direction(
            index, function, expression, problem["ledger"]
        ))
    if len(directions) != 3:
        raise AssertionError(
            f"expected three induced directions, found {len(directions)}"
        )

    zero = {key: Fraction(0) for key in source}
    direction_linear_audit = []
    for direction in directions:
        values = dict(zero)
        values.update(direction)
        direction_linear_audit.append({
            "linear_residual_count": sum(
                bool(extension.equation_residual(row, values))
                for row in problem["rows"]
            ),
            "target_residual_count": sum(
                bool(values[key]) for key in target
            ),
        })

    compact = {
        key: search.compact_incidence_formula(descriptors[key])
        for key in source
    }
    interpolation_points = tuple(
        point for point in itertools.product(range(4), repeat=3)
        if sum(point) <= 3
    )
    interpolation_audits = []
    for point in interpolation_points:
        solution = add_functions(compact, directions, point)
        audit = extension.bell.stage_six_sewing_audit(
            problem["ledger"], (problem["uniform"],), solution,
            problem["old_edges"], problem["old_cycle"],
            problem["old_automorphisms"], base_stages=(4, 5, 6),
        )
        interpolation_audits.append({
            "point": point,
            "violation_count": audit["exact_polynomial_violation_count"],
            "maximum_residual_numerator": audit["maximum_residual_numerator"],
        })
        print("interpolation", point, interpolation_audits[-1], flush=True)

    output = {
        "experiment": "exact quotient basis of quadratic stage-seven family",
        "source_class_count": len(source),
        "target_class_count": len(target),
        "parameter_space": parameter_audit,
        "induced_function_dimension": len(directions),
        "directions": direction_rows,
        "direction_linear_audits": direction_linear_audit,
        "nonlinear_interpolation": {
            "maximum_total_parameter_degree": 3,
            "simplex_point_count": len(interpolation_points),
            "all_points_pass": not any(
                row["violation_count"] for row in interpolation_audits
            ),
            "audits": interpolation_audits,
        },
    }
    (HERE / "stage7_quadratic_family_basis.json").write_text(
        json.dumps(output, indent=2), encoding="utf-8"
    )
    print("quotient dimension", len(directions), flush=True)
    print("directions", direction_rows, flush=True)


if __name__ == "__main__":
    main()
