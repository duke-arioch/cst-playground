"""Search for an intrinsic law behind the exact stage-seven extension.

The sparse stage-seven lift is coordinate dependent, so the primary question
is not whether its 28 entries can be compressed.  We instead test structural
functions on every intrinsic read class and ask whether they satisfy the full
affine Bell/read-local/sewing system while retaining the fixed stage-six mode.
"""

from __future__ import annotations

from collections import Counter
from fractions import Fraction
import json
from pathlib import Path

import stage7_persistent_extension_gate as extension


HERE = Path(__file__).resolve().parent
OLD_COUNT = 4


def related(relation, count, source, target):
    return bool(relation[source * count + target])


def hasse_edges(relation, count):
    edges = []
    for source in range(count):
        for target in range(count):
            if not related(relation, count, source, target):
                continue
            if any(
                related(relation, count, source, middle)
                and related(relation, count, middle, target)
                for middle in range(count)
                if middle not in (source, target)
            ):
                continue
            edges.append((source, target))
    return tuple(edges)


def descriptor(key, ledger):
    relation, _cycle, support, boundary = key
    count = int(len(relation) ** 0.5)
    edges = hasse_edges(relation, count)
    new = tuple(range(OLD_COUNT, count))
    full = support == (1 << count) - 1
    pattern = next(iter(ledger["class_patterns"][key]))
    records = []
    for vertex in new:
        old_past = tuple(
            old for old in range(OLD_COUNT)
            if related(relation, count, old, vertex)
        )
        new_past = tuple(
            other for other in new
            if related(relation, count, other, vertex)
        )
        new_future = tuple(
            other for other in new
            if related(relation, count, vertex, other)
        )
        records.append({
            "vertex": vertex,
            "old_past": old_past,
            "joint_reader": 2 in old_past and 3 in old_past,
            "new_past": new_past,
            "new_future": new_future,
            "hasse_new_in": sum(
                (other, vertex) in edges for other in new
            ),
            "hasse_new_out": sum(
                (vertex, other) in edges for other in new
            ),
            "boundary": boundary[vertex],
        })
    readers = tuple(row for row in records if row["joint_reader"])
    nonreaders = tuple(row for row in records if not row["joint_reader"])
    edge_types = Counter()
    for source, target in edges:
        if source not in new or target not in new:
            continue
        source_reader = records[source - OLD_COUNT]["joint_reader"]
        target_reader = records[target - OLD_COUNT]["joint_reader"]
        edge_types[(source_reader, target_reader)] += 1
    return {
        "count": count,
        "full_support": full,
        "both_readable": pattern == (True, True),
        "boundary_total": sum(boundary),
        "boundary_old": sum(boundary[:OLD_COUNT]),
        "boundary_old_min": sum(boundary[:2]),
        "boundary_old_top": sum(boundary[2:OLD_COUNT]),
        "boundary_new": sum(boundary[OLD_COUNT:]),
        "new_relation_count": sum(
            related(relation, count, source, target)
            for source in new for target in new
        ),
        "new_hasse_count": sum(
            source in new and target in new for source, target in edges
        ),
        "joint_reader_count": len(readers),
        "reader_boundary": sum(row["boundary"] for row in readers),
        "reader_hasse_out": sum(row["hasse_new_out"] for row in readers),
        "reader_hasse_in": sum(row["hasse_new_in"] for row in readers),
        "nonreader_boundary": sum(row["boundary"] for row in nonreaders),
        "reader_boundary_square": sum(
            row["boundary"] ** 2 for row in readers
        ),
        "nonreader_boundary_square": sum(
            row["boundary"] ** 2 for row in nonreaders
        ),
        "reader_source_count": sum(
            row["hasse_new_in"] == 0 for row in readers
        ),
        "reader_sink_count": sum(
            row["hasse_new_out"] == 0 for row in readers
        ),
        "nonreader_old_past_total": sum(
            len(row["old_past"]) for row in nonreaders
        ),
        "nonreader_old_top_total": sum(
            sum(old in (2, 3) for old in row["old_past"])
            for row in nonreaders
        ),
        "edge_nonreader_reader": edge_types[(False, True)],
        "edge_reader_reader": edge_types[(True, True)],
        "edge_nonreader_nonreader": edge_types[(False, False)],
        "new_records": records,
    }


def solve_parameters(equations, parameter_names):
    index = {name: column for column, name in enumerate(parameter_names)}
    pivots = {}
    maximum_width = 0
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
    free = tuple(
        column for column in range(len(parameter_names))
        if column not in pivots
    )
    values = {}
    for pivot in sorted(pivots, reverse=True):
        row, rhs = pivots[pivot]
        values[pivot] = rhs - sum(
            coefficient * values.get(column, Fraction(0))
            for column, coefficient in row.items() if column != pivot
        )
    return {
        name: values.get(column, Fraction(0))
        for name, column in index.items()
    }, {
        "consistent": True,
        "parameter_count": len(parameter_names),
        "pivot_count": len(pivots),
        "free_dimension": len(free),
        "maximum_pivot_row_width": maximum_width,
    }


BASE_FEATURES = (
    "new_count", "joint_reader_count", "nonreader_count",
    "boundary_total", "boundary_old_min", "boundary_old_top",
    "reader_boundary", "nonreader_boundary",
    "reader_boundary_square", "nonreader_boundary_square",
    "reader_hasse_in", "reader_hasse_out",
    "reader_source_count", "reader_sink_count",
    "nonreader_old_past_total", "nonreader_old_top_total",
    "edge_nonreader_reader", "edge_reader_reader",
    "edge_nonreader_nonreader",
)


def base_feature_values(row):
    return {
        "new_count": row["count"] - OLD_COUNT,
        "joint_reader_count": row["joint_reader_count"],
        "nonreader_count": row["count"] - OLD_COUNT - row["joint_reader_count"],
        "boundary_total": row["boundary_total"],
        "boundary_old_min": row["boundary_old_min"],
        "boundary_old_top": row["boundary_old_top"],
        "reader_boundary": row["reader_boundary"],
        "nonreader_boundary": row["nonreader_boundary"],
        "reader_boundary_square": row["reader_boundary_square"],
        "nonreader_boundary_square": row["nonreader_boundary_square"],
        "reader_hasse_in": row["reader_hasse_in"],
        "reader_hasse_out": row["reader_hasse_out"],
        "reader_source_count": row["reader_source_count"],
        "reader_sink_count": row["reader_sink_count"],
        "nonreader_old_past_total": row["nonreader_old_past_total"],
        "nonreader_old_top_total": row["nonreader_old_top_total"],
        "edge_nonreader_reader": row["edge_nonreader_reader"],
        "edge_reader_reader": row["edge_reader_reader"],
        "edge_nonreader_nonreader": row["edge_nonreader_nonreader"],
    }


def feature_vector(row, degree):
    if not (row["both_readable"] and row["full_support"]):
        return {}
    base = base_feature_values(row)
    values = {"gate": Fraction(1)}
    for name in BASE_FEATURES:
        values[name] = Fraction(base[name])
    if degree >= 2:
        for left_index, left in enumerate(BASE_FEATURES):
            for right in BASE_FEATURES[left_index:]:
                values[f"{left}*{right}"] = Fraction(
                    base[left] * base[right]
                )
    return {name: value for name, value in values.items() if value}


def feature_model(problem, source, fixed, descriptors, degree):
    vectors = {
        key: feature_vector(descriptors[key], degree) for key in source
    }
    parameter_names = tuple(sorted(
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
    parameters, audit = solve_parameters(equations, parameter_names)
    if parameters is None:
        return None, audit
    evaluation_ranks = tuple(
        extension.bell.modular_rank(
            tuple(vectors.values()), parameter_names, prime
        )
        for prime in extension.bell.PRIMES
    )
    audit["feature_evaluation_modular_ranks"] = evaluation_ranks
    audit["induced_affine_function_dimensions"] = tuple(
        rank - audit["pivot_count"] for rank in evaluation_ranks
    )
    solution = {
        key: sum(
            parameters[name] * value for name, value in vector.items()
        )
        for key, vector in vectors.items()
    }
    audit["nonzero_parameter_count"] = sum(bool(v) for v in parameters.values())
    audit["nonzero_parameters"] = {
        name: str(value) for name, value in parameters.items() if value
    }
    audit["linear_residual_count"] = sum(
        bool(extension.equation_residual(row, solution))
        for row in problem["rows"]
    )
    audit["fixed_residual_count"] = sum(
        solution[key] != value for key, value in fixed.items()
    )
    return solution, audit


def compact_incidence_formula(row):
    """Quadratic reader-current law found by the exact feature search."""
    if not (row["both_readable"] and row["full_support"]):
        return Fraction(0)
    reader_count = row["joint_reader_count"]
    reader_sinks = row["reader_sink_count"]
    reader_boundary = row["reader_boundary"]
    nonreader_boundary = row["nonreader_boundary"]
    reader_in = row["reader_hasse_in"]
    reader_out = row["reader_hasse_out"]
    return Fraction(
        4 * (reader_sinks - reader_count)
        + reader_out * (reader_in + 2)
        + reader_boundary * (
            3 - reader_in - 2 * reader_boundary
            - 2 * nonreader_boundary
        )
    )


def geometry_response_audit(solution, ledger, baseline):
    epsilon = Fraction(1, 8)
    state_expectation = Fraction(-1, 2)
    maximum_absolute = Fraction(0)
    maximum_relative = Fraction(0)
    unread_leakage = Fraction(0)
    normalization_residual = Fraction(0)
    responding_outcomes = 0
    responding_parents = 0
    for stage, parents in ledger["parents"].items():
        for parent in parents:
            probabilities = extension.harmonic.probabilities(
                parent["parent_mask"], stage, baseline
            )
            mean = sum(
                probabilities[outcome["support"]]
                * solution[outcome["class"]]
                for outcome in parent["outcomes"]
            )
            denominator = 1 + epsilon * mean * state_expectation
            total = Fraction(0)
            parent_responds = False
            for outcome in parent["outcomes"]:
                scalar = probabilities[outcome["support"]]
                value = scalar * (
                    1 + epsilon * solution[outcome["class"]]
                    * state_expectation
                ) / denominator
                total += value
                shift = value - scalar
                maximum_absolute = max(maximum_absolute, abs(shift))
                maximum_relative = max(
                    maximum_relative, abs(shift) / scalar
                )
                if not outcome["both_readable"]:
                    unread_leakage = max(unread_leakage, abs(shift))
                if shift:
                    responding_outcomes += 1
                    parent_responds = True
            responding_parents += int(parent_responds)
            normalization_residual = max(
                normalization_residual, abs(total - 1)
            )
    return {
        "epsilon": str(epsilon),
        "selected_qutrit_mode_expectation": str(state_expectation),
        "responding_parent_count": responding_parents,
        "responding_outcome_count": responding_outcomes,
        "maximum_absolute_geometry_probability_shift": str(maximum_absolute),
        "maximum_relative_geometry_probability_shift": str(maximum_relative),
        "maximum_unread_outcome_leakage": str(unread_leakage),
        "maximum_probability_normalization_residual": str(
            normalization_residual
        ),
    }


def main():
    problem = extension.uniform_problem()
    source, target = extension.variable_sets(problem["ledger"])
    fixed, _profile, _prime_rows = extension.persistent_target(
        problem["rows"], source, target, problem["ledger"]
    )
    sparse, solve = extension.sparse_rational_affine_solve(
        problem["rows"], source, fixed
    )
    if sparse is None:
        raise AssertionError("stage-seven affine family disappeared")

    descriptors = {
        key: descriptor(key, problem["ledger"]) for key in source
    }

    # First test the smallest coordinate-independent support principle visible
    # in the lift: a response is allowed only on a joint-readable birth whose
    # intrinsic core precursor is full.  If this slice is a singleton, the
    # formerly coordinate-dependent free-zero representative has acquired an
    # intrinsic characterization.
    structural_fixed = dict(fixed)
    for key in source:
        row = descriptors[key]
        if not (row["both_readable"] and row["full_support"]):
            structural_fixed[key] = Fraction(0)
    structural, structural_solve = extension.sparse_rational_affine_solve(
        problem["rows"], source, structural_fixed
    )
    structural_consistent = structural is not None
    structural_matches_sparse = bool(
        structural_consistent
        and all(structural[key] == sparse[key] for key in source)
    )
    structural_residual_count = (
        sum(
            bool(extension.equation_residual(row, structural))
            for row in problem["rows"]
        )
        if structural_consistent else None
    )
    print(
        "full joint-read slice", structural_solve,
        "matches sparse", structural_matches_sparse,
        "residuals", structural_residual_count,
        flush=True,
    )

    model_audits = {}
    model_solutions = {}
    for degree in (1, 2):
        model, audit = feature_model(
            problem, source, fixed, descriptors, degree
        )
        label = f"degree_{degree}_local_incidence"
        if model is not None:
            audit["matches_sparse_representative"] = all(
                model[key] == sparse[key] for key in source
            )
            audit["solution_summary"] = extension.value_summary(model)
            model_solutions[label] = model
        model_audits[label] = audit
        print(label, audit, flush=True)

    polynomial_audits = {}
    for label, model in model_solutions.items():
        polynomial_audits[label] = extension.bell.stage_six_sewing_audit(
            problem["ledger"], (problem["uniform"],), model,
            problem["old_edges"], problem["old_cycle"],
            problem["old_automorphisms"],
            base_stages=(4, 5, 6),
        )
        print(label, "polynomial", polynomial_audits[label], flush=True)

    compact = {
        key: compact_incidence_formula(descriptors[key]) for key in source
    }
    compact_maximum = max(abs(value) for value in compact.values())
    compact_audit = {
        "formula": (
            "G[4(S-R)+O(I+2)+B(3-I-2B-2N)], where G is the "
            "joint-read/full-core gate, R is reader count, S reader-sink "
            "count, I/O reader Hasse in/out incidence, B reader-boundary "
            "incidence, and N nonreader-boundary incidence"
        ),
        "linear_residual_count": sum(
            bool(extension.equation_residual(row, compact))
            for row in problem["rows"]
        ),
        "fixed_residual_count": sum(
            compact[key] != value for key, value in fixed.items()
        ),
        "matches_degree_two_feature_solution": bool(
            "degree_2_local_incidence" in model_solutions
            and all(
                compact[key]
                == model_solutions["degree_2_local_incidence"][key]
                for key in source
            )
        ),
        "solution_summary": extension.value_summary(compact),
        "maximum_absolute_potential": str(compact_maximum),
        "strict_positivity_radius": str(
            Fraction(1, 1) / compact_maximum
        ),
        "geometry_response_audit": geometry_response_audit(
            compact, problem["ledger"], problem["uniform"]
        ),
    }
    compact_audit["polynomial_sewing_audit"] = (
        polynomial_audits["degree_2_local_incidence"]
        if compact_audit["matches_degree_two_feature_solution"]
        else extension.bell.stage_six_sewing_audit(
            problem["ledger"], (problem["uniform"],), compact,
            problem["old_edges"], problem["old_cycle"],
            problem["old_automorphisms"], base_stages=(4, 5, 6),
        )
    )
    print("compact incidence law", compact_audit, flush=True)

    active = []
    for key, value in sparse.items():
        if not value:
            continue
        row = descriptors[key]
        row["coefficient"] = str(value)
        row["minimum_stage"] = problem["ledger"]["class_minimum_stage"][key]
        active.append(row)

    signatures = Counter(
        (
            row["coefficient"], row["count"], row["boundary_old"],
            row["boundary_new"], row["new_relation_count"],
            row["joint_reader_count"], row["reader_boundary"],
            row["reader_hasse_in"], row["reader_hasse_out"],
        )
        for row in active
    )
    output = {
        "experiment": "intrinsic formula search for stage-seven persistent mode",
        "premortem_control": (
            "fit the full affine constraint system, not the coordinate-dependent "
            "28-class representative"
        ),
        "affine_family": solve,
        "coordinate_independent_support_gate": {
            "rule": (
                "f(class)=0 unless the class is jointly readable and its "
                "intrinsic core support is full"
            ),
            "forced_zero_class_count": sum(
                key in structural_fixed and key not in fixed for key in source
            ),
            "solve": structural_solve,
            "consistent": structural_consistent,
            "linear_residual_count": structural_residual_count,
            "matches_free_zero_sparse_representative": structural_matches_sparse,
        },
        "intrinsic_feature_models": model_audits,
        "intrinsic_feature_polynomial_audits": polynomial_audits,
        "compact_intrinsic_incidence_law": compact_audit,
        "active_sparse_descriptor_signatures": [
            {"signature": list(signature), "multiplicity": multiplicity}
            for signature, multiplicity in sorted(signatures.items())
        ],
        "active_sparse_classes": active,
    }
    (HERE / "stage7_intrinsic_formula_search.json").write_text(
        json.dumps(output, indent=2), encoding="utf-8"
    )
    print("active descriptor signatures", len(signatures))
    for signature, multiplicity in sorted(signatures.items()):
        print(multiplicity, signature)


if __name__ == "__main__":
    main()
