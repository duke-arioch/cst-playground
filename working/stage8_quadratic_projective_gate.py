"""Test projective extension of the stage-7 quadratic family to stage 8.

The primary gate is representation independent: new stage-8 class values are
unrestricted, and modular rank determines which combinations of the three
intrinsic stage-7 directions lie in the projective image.  A secondary gate
tests the natural continuation of their quadratic feature expressions.
"""

from __future__ import annotations

from collections import Counter
from fractions import Fraction
import json
import math
import pickle
from pathlib import Path

import completion_location_harmonic_generator_gate as harmonic
import completion_location_transaction_law_gate as transaction

import joint_read_bell_family_no_go as bell
import stage7_intrinsic_formula_search as search
import stage7_persistent_extension_gate as stage7
import stage7_quadratic_family_basis as quadratic_basis


HERE = Path(__file__).resolve().parent
HORIZON = 8
TARGET_HORIZON = 7
CACHE = HERE / "stage8_quadratic_problem_cache.pkl"


def stage8_problem():
    previous = bell.MAX_PARENT_STAGE
    bell.MAX_PARENT_STAGE = HORIZON
    try:
        print("building marked graph through stage 8", flush=True)
        parent, old_edges, old_cycle, old_automorphisms, graph = bell.build_graph()
        print(
            "marked states", {
                stage: len(states)
                for stage, states in graph["states_by_stage"].items()
            }, flush=True,
        )
        parents = bell.unordered_parents(
            graph, old_edges, old_cycle, old_automorphisms
        )
        print(
            "parent classes", {
                stage: len(rows) for stage, rows in parents.items()
            }, flush=True,
        )
        ledger = bell.occurrence_ledger(
            parents, parent, old_edges, old_cycle, old_automorphisms
        )
        print(
            "intrinsic classes", len(ledger["class_patterns"]), flush=True
        )
        baselines = transaction.one_birth_farther_baselines(
            harmonic.baseline_specs()
        )
        uniform = next(item for item in baselines if item["kind"] == "uniform")
        locality_all, _variables, locality_counts = bell.locality_rows(
            ledger["parents"], uniform
        )
        print("locality counts", dict(locality_counts), flush=True)
        sewing_all, sewing_counts = bell.linear_sewing_rows(
            ledger, (uniform,), old_edges, old_cycle, old_automorphisms
        )
        print("sewing counts", dict(sewing_counts), flush=True)
        rows = [
            coefficients for stage, coefficients in locality_all
            if stage == HORIZON
        ] + [
            coefficients for stage, baseline_index, coefficients in sewing_all
            if stage == HORIZON and baseline_index == 0
        ]
        return {
            "old_edges": old_edges,
            "old_cycle": old_cycle,
            "old_automorphisms": old_automorphisms,
            "ledger": ledger,
            "uniform": uniform,
            "rows": rows,
            "locality_row_count": locality_counts[HORIZON],
            "sewing_row_count": sewing_counts[HORIZON],
            "parent_counts": {
                stage: len(items) for stage, items in ledger["parents"].items()
            },
        }
    finally:
        bell.MAX_PARENT_STAGE = previous


def variable_sets(ledger):
    source = {
        outcome["class"]
        for stage, parents in ledger["parents"].items() if stage <= HORIZON
        for parent in parents for outcome in parent["outcomes"]
    }
    target = {
        outcome["class"]
        for stage, parents in ledger["parents"].items()
        if stage <= TARGET_HORIZON
        for parent in parents for outcome in parent["outcomes"]
    }
    new = source - target
    return (
        tuple(sorted(source, key=repr)),
        tuple(sorted(target, key=repr)),
        tuple(sorted(new, key=repr)),
    )


def stage7_family_values(source, ledger):
    basis_data = json.loads(
        (HERE / "stage7_quadratic_family_basis.json").read_text(
            encoding="utf-8"
        )
    )
    descriptors = {key: search.descriptor(key, ledger) for key in source}
    compact = {
        key: search.compact_incidence_formula(descriptors[key])
        for key in source
    }
    directions = []
    for direction in basis_data["directions"]:
        expression = {
            name: Fraction(value)
            for name, value in direction["feature_expression"].items()
        }
        directions.append({
            key: sum(
                expression.get(name, Fraction(0)) * value
                for name, value in search.feature_vector(
                    descriptors[key], 2
                ).items()
            )
            for key in source
        })
    return compact, tuple(directions), descriptors


def residual(coefficients, values):
    return sum(
        coefficient * values.get(key, Fraction(0))
        for key, coefficient in coefficients.items()
    )


def augmented_rows(rows, target_set, compact, directions):
    parameter_keys = ("__direction_1", "__direction_2", "__direction_3")
    constant_key = "__compact_constant"
    new_only = []
    with_compact = []
    with_parameters = []
    full = []
    for coefficients in rows:
        new_row = {
            key: value for key, value in coefficients.items()
            if key not in target_set and value
        }
        compact_value = sum(
            value * compact[key] for key, value in coefficients.items()
            if key in target_set
        )
        parameter_values = tuple(
            sum(
                value * direction[key]
                for key, value in coefficients.items() if key in target_set
            )
            for direction in directions
        )
        new_only.append(new_row)
        compact_row = dict(new_row)
        if compact_value:
            compact_row[constant_key] = compact_value
        with_compact.append(compact_row)
        parameter_row = dict(new_row)
        for key, value in zip(parameter_keys, parameter_values):
            if value:
                parameter_row[key] = value
        with_parameters.append(parameter_row)
        full_row = dict(parameter_row)
        if compact_value:
            full_row[constant_key] = compact_value
        full.append(full_row)
    return {
        "new": tuple(new_only),
        "new_compact": tuple(with_compact),
        "new_parameters": tuple(with_parameters),
        "full": tuple(full),
        "parameter_keys": parameter_keys,
        "constant_key": constant_key,
    }


def rank_audit(augmented, new_variables):
    results = []
    for prime in bell.PRIMES:
        rank_new = bell.modular_rank(
            augmented["new"], new_variables, prime
        )
        rank_new_compact = bell.modular_rank(
            augmented["new_compact"],
            new_variables + (augmented["constant_key"],), prime,
        )
        rank_parameters = bell.modular_rank(
            augmented["new_parameters"],
            new_variables + augmented["parameter_keys"], prime,
        )
        rank_full = bell.modular_rank(
            augmented["full"],
            new_variables + augmented["parameter_keys"]
            + (augmented["constant_key"],), prime,
        )
        row = {
            "prime": prime,
            "new_class_rank": rank_new,
            "new_plus_compact_rank": rank_new_compact,
            "new_plus_direction_rank": rank_parameters,
            "fully_augmented_rank": rank_full,
            "compact_formula_extends": rank_new == rank_new_compact,
            "some_quadratic_family_point_extends": (
                rank_parameters == rank_full
            ),
            "projective_direction_dimension": (
                3 - (rank_parameters - rank_new)
            ),
        }
        results.append(row)
        print("rank", row, flush=True)
    return tuple(results)


def rational_reconstruct(residue, modulus):
    residue %= modulus
    bound = math.isqrt(modulus // 2)
    old_remainder, remainder = modulus, residue
    old_denominator, denominator = 0, 1
    while abs(remainder) > bound:
        quotient = old_remainder // remainder
        old_remainder, remainder = (
            remainder, old_remainder - quotient * remainder
        )
        old_denominator, denominator = (
            denominator, old_denominator - quotient * denominator
        )
    if denominator == 0 or abs(denominator) > bound:
        raise AssertionError("rational reconstruction denominator overflow")
    if denominator < 0:
        remainder, denominator = -remainder, -denominator
    if math.gcd(abs(remainder), denominator) != 1:
        raise AssertionError("rational reconstruction was not reduced")
    if (remainder - residue * denominator) % modulus:
        raise AssertionError("rational reconstruction congruence failed")
    return Fraction(remainder, denominator)


def modular_tail_constraints(augmented, new_variables, prime):
    tail_keys = augmented["parameter_keys"] + (augmented["constant_key"],)
    ordered = new_variables + tail_keys
    index = {key: column for column, key in enumerate(ordered)}
    new_count = len(new_variables)
    new_pivots = {}
    tail_rows = []
    for coefficients in augmented["full"]:
        row = {}
        for key, value in coefficients.items():
            residue = (
                value.numerator
                * pow(value.denominator % prime, prime - 2, prime)
            ) % prime
            if residue:
                row[index[key]] = residue
        while True:
            active_new = [column for column in row if column < new_count]
            if not active_new:
                if row:
                    tail_rows.append(row)
                break
            pivot = min(active_new)
            if pivot not in new_pivots:
                inverse = pow(row[pivot], prime - 2, prime)
                row = {
                    column: value * inverse % prime
                    for column, value in row.items()
                    if value * inverse % prime
                }
                new_pivots[pivot] = row
                break
            factor = row[pivot]
            base = new_pivots[pivot]
            for column, value in base.items():
                updated = (row.get(column, 0) - factor * value) % prime
                if updated:
                    row[column] = updated
                elif column in row:
                    del row[column]

    tail_pivots = {}
    for source in tail_rows:
        row = dict(source)
        while row:
            pivot = min(row)
            if pivot not in tail_pivots:
                inverse = pow(row[pivot], prime - 2, prime)
                row = {
                    column: value * inverse % prime
                    for column, value in row.items()
                    if value * inverse % prime
                }
                tail_pivots[pivot] = row
                break
            factor = row[pivot]
            base = tail_pivots[pivot]
            for column, value in base.items():
                updated = (row.get(column, 0) - factor * value) % prime
                if updated:
                    row[column] = updated
                elif column in row:
                    del row[column]
    for pivot in sorted(tail_pivots, reverse=True):
        base = tail_pivots[pivot]
        for earlier in sorted(column for column in tail_pivots if column < pivot):
            row = tail_pivots[earlier]
            factor = row.get(pivot, 0)
            if not factor:
                continue
            for column, value in base.items():
                updated = (row.get(column, 0) - factor * value) % prime
                if updated:
                    row[column] = updated
                elif column in row:
                    del row[column]
    constraints = []
    for pivot in sorted(tail_pivots):
        row = tail_pivots[pivot]
        constraints.append({
            ordered[column]: str(rational_reconstruct(value, prime))
            for column, value in sorted(row.items())
        })
    result = {
        "prime": prime,
        "new_pivot_count": len(new_pivots),
        "tail_constraint_rank": len(tail_pivots),
        "rationally_reconstructed_constraints": constraints,
    }
    print("tail constraints", result, flush=True)
    return result


def affine_line(constraints, parameter_keys, constant_key):
    equations = []
    for row in constraints:
        parsed = {key: Fraction(value) for key, value in row.items()}
        equations.append((
            {
                key: parsed.get(key, Fraction(0))
                for key in parameter_keys if parsed.get(key, Fraction(0))
            },
            -parsed.get(constant_key, Fraction(0)),
        ))
    particular, null, audit = quadratic_basis.affine_parameter_basis(
        equations, parameter_keys
    )
    if len(null) != 1:
        raise AssertionError(f"expected affine line, found nullity {len(null)}")
    return {
        "solve": audit,
        "particular": {
            parameter_keys[column]: str(value)
            for column, value in particular.items() if value
        },
        "direction": {
            parameter_keys[column]: str(value)
            for column, value in null[0].items() if value
        },
    }


def main():
    if CACHE.exists():
        print("loading cached stage-8 problem", flush=True)
        with CACHE.open("rb") as handle:
            problem = pickle.load(handle)
    else:
        problem = stage8_problem()
        print("writing stage-8 problem cache", flush=True)
        with CACHE.open("wb") as handle:
            pickle.dump(problem, handle, protocol=pickle.HIGHEST_PROTOCOL)
    source, target, new = variable_sets(problem["ledger"])
    print(
        "class split", len(source), len(target), len(new), flush=True
    )
    compact, directions, _descriptors = stage7_family_values(
        source, problem["ledger"]
    )
    target_set = set(target)

    formula_residuals = {
        "compact": tuple(residual(row, compact) for row in problem["rows"]),
        **{
            f"direction_{index}": tuple(
                residual(row, direction) for row in problem["rows"]
            )
            for index, direction in enumerate(directions, start=1)
        },
    }
    formula_audit = {
        name: {
            "violation_count": sum(bool(value) for value in values),
            "maximum_absolute_residual": str(
                max((abs(value) for value in values), default=0)
            ),
        }
        for name, values in formula_residuals.items()
    }
    print("natural formula continuation", formula_audit, flush=True)

    line_base_residuals = tuple(
        compact_value + 2 * direction_2 - 2 * direction_3
        for compact_value, direction_2, direction_3 in zip(
            formula_residuals["compact"],
            formula_residuals["direction_2"],
            formula_residuals["direction_3"],
        )
    )
    required_a = set()
    natural_line_inconsistent_rows = 0
    for base_value, slope in zip(
        line_base_residuals, formula_residuals["direction_1"]
    ):
        if slope:
            required_a.add(-base_value / slope)
        elif base_value:
            natural_line_inconsistent_rows += 1
    natural_line_a = (
        next(iter(required_a))
        if len(required_a) == 1 and not natural_line_inconsistent_rows
        else None
    )
    natural_line_audit = {
        "candidate_a_value_count": len(required_a),
        "candidate_a_values_sample": tuple(
            str(value) for value in sorted(required_a)[:12]
        ),
        "zero_slope_inconsistent_row_count": natural_line_inconsistent_rows,
        "unchanged_quadratic_formula_extension_exists": (
            natural_line_a is not None
        ),
        "selected_a": (
            str(natural_line_a) if natural_line_a is not None else None
        ),
    }
    print("natural surviving-line continuation", natural_line_audit, flush=True)

    augmented = augmented_rows(
        problem["rows"], target_set, compact, directions
    )
    # Only stage-8 variables that actually occur can affect the rank.
    occurring_new = {
        key for row in augmented["new"] for key in row
    }
    active_new = tuple(key for key in new if key in occurring_new)
    ranks = rank_audit(augmented, active_new)
    tail_constraints = tuple(
        modular_tail_constraints(augmented, active_new, prime)
        for prime in bell.PRIMES
    )
    reconstructed = tuple(
        row["rationally_reconstructed_constraints"]
        for row in tail_constraints
    )
    constraints_agree = len({json.dumps(row, sort_keys=True) for row in reconstructed}) == 1
    line = (
        affine_line(
            reconstructed[0], augmented["parameter_keys"],
            augmented["constant_key"],
        ) if constraints_agree else None
    )
    output = {
        "experiment": "stage-8 projective extension of quadratic reader-current family",
        "parent_counts": problem["parent_counts"],
        "source_class_count": len(source),
        "target_stage7_class_count": len(target),
        "new_stage8_class_count": len(new),
        "active_new_stage8_class_count": len(active_new),
        "stage8_locality_row_count": problem["locality_row_count"],
        "stage8_linear_sewing_row_count": problem["sewing_row_count"],
        "natural_formula_continuation": formula_audit,
        "natural_surviving_line_continuation": natural_line_audit,
        "modular_projective_rank_audit": ranks,
        "modular_tail_constraints": tail_constraints,
        "reconstructed_constraints_agree": constraints_agree,
        "stage8_surviving_affine_line": line,
        "decision": {
            "prime_results_agree": len({
                (
                    row["compact_formula_extends"],
                    row["some_quadratic_family_point_extends"],
                    row["projective_direction_dimension"],
                ) for row in ranks
            }) == 1,
            "compact_formula_extends": all(
                row["compact_formula_extends"] for row in ranks
            ),
            "some_quadratic_family_point_extends": all(
                row["some_quadratic_family_point_extends"] for row in ranks
            ),
            "projective_direction_dimension": ranks[0][
                "projective_direction_dimension"
            ],
            "all_depth_law_proved": False,
        },
    }
    (HERE / "stage8_quadratic_projective_gate.json").write_text(
        json.dumps(output, indent=2), encoding="utf-8"
    )


if __name__ == "__main__":
    main()
