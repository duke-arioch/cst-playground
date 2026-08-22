"""Construct an exact rational stage-seven extension of the persistent mode.

The projective Bell-family census found a uniform-baseline stage-six profile
with two coefficients (+1,-1) in the image of the stage-seven linear solution
space.  This gate lifts that modular statement to Q, then checks every exact
read-locality and spacelike-sewing polynomial coefficient through stage seven.
"""

from __future__ import annotations

from collections import defaultdict
from fractions import Fraction
import json
import math
from pathlib import Path

import completion_location_harmonic_generator_gate as harmonic
import completion_location_transaction_law_gate as transaction
import completion_location_two_birth_sewing_gate as sewing

import joint_read_bell_family_no_go as bell


HERE = Path(__file__).resolve().parent
HORIZON = 7
TARGET_HORIZON = 6
PRIME = bell.PRIMES[0]


def uniform_problem():
    parent, old_edges, old_cycle, old_automorphisms, graph = bell.build_graph()
    parents = bell.unordered_parents(
        graph, old_edges, old_cycle, old_automorphisms
    )
    ledger = bell.occurrence_ledger(
        parents, parent, old_edges, old_cycle, old_automorphisms
    )
    baselines = transaction.one_birth_farther_baselines(
        harmonic.baseline_specs()
    )
    uniform = next(item for item in baselines if item["kind"] == "uniform")
    uniform_index = baselines.index(uniform)
    all_rows, _variables, _counts = bell.locality_rows(
        ledger["parents"], uniform
    )
    sewing_rows, _sewing_counts = bell.linear_sewing_rows(
        ledger, baselines, old_edges, old_cycle, old_automorphisms
    )
    locality = [
        coefficients for stage, coefficients in all_rows if stage <= HORIZON
    ]
    sequential = [
        coefficients
        for stage, baseline_index, coefficients in sewing_rows
        if stage <= HORIZON and baseline_index == uniform_index
    ]
    return {
        "old_edges": old_edges,
        "old_cycle": old_cycle,
        "old_automorphisms": old_automorphisms,
        "ledger": ledger,
        "uniform": uniform,
        "rows": locality + sequential,
        "locality_rows": locality,
        "sewing_rows": sequential,
    }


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
    return tuple(sorted(source, key=repr)), tuple(sorted(target, key=repr))


def persistent_target(rows, source, target, ledger):
    source_index = {key: index for index, key in enumerate(source)}
    target_indices = tuple(source_index[key] for key in target)
    reference_index = next(
        source_index[key] for key in target
        if ledger["class_minimum_stage"][key] == bell.OLD_COUNT
    )
    prime_profiles = []
    exact_support = None
    for prime in bell.PRIMES:
        vectors, rank = bell.modular_nullspace(rows, source, prime)
        gauged = []
        for vector in vectors:
            reference = vector.get(reference_index, 0)
            restricted = {
                target_position: (
                    vector.get(source_position, 0) - reference
                ) % prime
                for target_position, source_position in enumerate(target_indices)
            }
            restricted = {
                position: value for position, value in restricted.items()
                if value
            }
            if restricted:
                gauged.append(restricted)
        representative = gauged[0]
        pivot = min(representative)
        inverse = pow(representative[pivot], prime - 2, prime)
        representative = {
            position: value * inverse % prime
            for position, value in representative.items()
            if value * inverse % prime
        }
        prime_profiles.append((prime, rank, representative))
        support = set(representative)
        if exact_support is None:
            exact_support = support
        elif support != exact_support:
            raise AssertionError("persistent support disagreed between primes")

    fixed = {key: Fraction(0) for key in target}
    profile_rows = []
    for position in sorted(exact_support):
        residues = tuple(row[position] for _p, _r, row in prime_profiles)
        if residues == (1, 1):
            value = Fraction(1)
        elif residues == tuple(prime - 1 for prime in bell.PRIMES):
            value = Fraction(-1)
        else:
            raise AssertionError(
                f"persistent residue had no +/-1 lift: {residues}"
            )
        key = target[position]
        fixed[key] = value
        relation, _cycle, support, boundary = key
        profile_rows.append({
            "coefficient": str(value),
            "core_stage": int(math.isqrt(len(relation))),
            "support_size": support.bit_count(),
            "old_support_size": (
                support & ((1 << bell.OLD_COUNT) - 1)
            ).bit_count(),
            "boundary_incidence_counts": boundary,
            "read_pattern": next(iter(ledger["class_patterns"][key])),
        })
    return fixed, profile_rows, tuple(
        {
            "prime": prime,
            "source_rank": rank,
            "source_nullity": len(source) - rank,
        }
        for prime, rank, _row in prime_profiles
    )


def equation_residual(coefficients, values):
    return sum(
        coefficient * values.get(key, Fraction(0))
        for key, coefficient in coefficients.items()
    )


def sparse_rational_affine_solve(rows, source, fixed):
    unknown = tuple(key for key in source if key not in fixed)
    index = {key: column for column, key in enumerate(unknown)}
    pivots = {}
    inconsistent_witness = None
    maximum_width = 0
    for row_number, coefficients in enumerate(rows):
        rhs = -sum(
            coefficient * fixed.get(key, Fraction(0))
            for key, coefficient in coefficients.items() if key in fixed
        )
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
            inconsistent_witness = {
                "row_number": row_number,
                "residual": str(rhs),
            }
            break

    if inconsistent_witness is not None:
        return None, {
            "consistent": False,
            "witness": inconsistent_witness,
        }

    free = tuple(
        column for column in range(len(unknown)) if column not in pivots
    )
    solution_by_column = {}
    for pivot in sorted(pivots, reverse=True):
        row, rhs = pivots[pivot]
        solution_by_column[pivot] = rhs - sum(
            value * solution_by_column.get(column, Fraction(0))
            for column, value in row.items() if column != pivot
        )
    solution = dict(fixed)
    solution.update({
        key: solution_by_column.get(column, Fraction(0))
        for key, column in index.items()
    })
    return solution, {
        "consistent": True,
        "unknown_variable_count": len(unknown),
        "pivot_count": len(pivots),
        "free_dimension": len(free),
        "maximum_pivot_row_width": maximum_width,
    }


def value_summary(solution):
    nonzero = {key: value for key, value in solution.items() if value}
    denominators = [value.denominator for value in nonzero.values()]
    numerators = [abs(value.numerator) for value in nonzero.values()]
    return {
        "nonzero_class_count": len(nonzero),
        "distinct_value_count": len(set(nonzero.values())),
        "maximum_absolute_numerator": max(numerators, default=0),
        "maximum_denominator": max(denominators, default=1),
        "value_histogram": {
            str(value): sum(item == value for item in nonzero.values())
            for value in sorted(set(nonzero.values()))
        },
    }


def active_class_ledger(solution, ledger):
    rows = []
    for key, value in solution.items():
        if not value:
            continue
        relation, _cycle, support, boundary = key
        occurrences = [
            (stage, parent["parent_mask"], outcome["support"])
            for stage, parents in ledger["parents"].items()
            for parent in parents for outcome in parent["outcomes"]
            if outcome["class"] == key
        ]
        rows.append({
            "coefficient": str(value),
            "minimum_occurrence_stage": ledger["class_minimum_stage"][key],
            "core_stage": int(math.isqrt(len(relation))),
            "support_size": support.bit_count(),
            "old_support_size": (
                support & ((1 << bell.OLD_COUNT) - 1)
            ).bit_count(),
            "boundary_incidence_total": sum(boundary),
            "boundary_incidence_counts": boundary,
            "read_pattern": next(iter(ledger["class_patterns"][key])),
            "occurrence_count": len(occurrences),
            "sample_occurrences": tuple(occurrences[:6]),
        })
    return sorted(
        rows,
        key=lambda row: (
            row["minimum_occurrence_stage"], row["core_stage"],
            row["boundary_incidence_total"], row["coefficient"],
        ),
    )


def geometry_response_audit(solution, ledger, baseline):
    epsilon = Fraction(1, 4)
    state_expectation = Fraction(-1, 2)
    maximum_absolute = Fraction(0)
    maximum_relative = Fraction(0)
    unread_leakage = Fraction(0)
    normalization_residual = Fraction(0)
    responding_outcomes = 0
    responding_parents = 0
    first_response = None
    for stage, parents in ledger["parents"].items():
        for parent in parents:
            probabilities = harmonic.probabilities(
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
                    if first_response is None:
                        first_response = {
                            "stage": stage,
                            "parent_mask": parent["parent_mask"],
                            "support": outcome["support"],
                            "baseline_probability": str(scalar),
                            "response_probability": str(value),
                            "shift": str(shift),
                        }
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
        "first_response": first_response,
    }


def main():
    problem = uniform_problem()
    source, target = variable_sets(problem["ledger"])
    fixed, profile, prime_rows = persistent_target(
        problem["rows"], source, target, problem["ledger"]
    )

    zero_extension = dict(fixed)
    zero_extension.update({
        key: Fraction(0) for key in source if key not in zero_extension
    })
    zero_residuals = [
        equation_residual(row, zero_extension) for row in problem["rows"]
    ]
    zero_witness = next(
        ({"row": index, "residual": str(value)}
         for index, value in enumerate(zero_residuals) if value),
        None,
    )
    print(
        "zero extension violations", sum(bool(value) for value in zero_residuals),
        "witness", zero_witness, flush=True,
    )

    solution, solve_audit = sparse_rational_affine_solve(
        problem["rows"], source, fixed
    )
    if solution is None:
        raise AssertionError("modular extension had no rational lift")
    linear_residuals = [
        equation_residual(row, solution) for row in problem["rows"]
    ]
    if any(linear_residuals):
        raise AssertionError("rational affine solution failed its rows")
    print("rational solve", solve_audit, value_summary(solution), flush=True)

    polynomial = bell.stage_six_sewing_audit(
        problem["ledger"], (problem["uniform"],), solution,
        problem["old_edges"], problem["old_cycle"],
        problem["old_automorphisms"],
        base_stages=(bell.OLD_COUNT, bell.OLD_COUNT + 1, bell.OLD_COUNT + 2),
    )
    print("polynomial audit", polynomial, flush=True)

    maximum = max((abs(value) for value in solution.values()), default=0)
    positivity_radius = Fraction(1, 1) / maximum if maximum else None
    active_ledger = active_class_ledger(solution, problem["ledger"])
    geometry_response = geometry_response_audit(
        solution, problem["ledger"], problem["uniform"]
    )
    output = {
        "experiment": "exact rational stage-seven extension of persistent joint-read response",
        "baseline": sewing.serializable_baseline(problem["uniform"]),
        "source_horizon": HORIZON,
        "target_horizon": TARGET_HORIZON,
        "source_variable_count": len(source),
        "fixed_target_variable_count": len(target),
        "persistent_target_profile": profile,
        "modular_source_rows": prime_rows,
        "zero_new_class_extension": {
            "linear_violation_count": sum(bool(value) for value in zero_residuals),
            "first_witness": zero_witness,
        },
        "rational_affine_solve": solve_audit,
        "rational_solution_summary": value_summary(solution),
        "active_extension_class_ledger": active_ledger,
        "maximum_absolute_potential": str(maximum),
        "strict_factor_positivity_radius": (
            str(positivity_radius) if positivity_radius is not None else None
        ),
        "exact_polynomial_sewing_audit": polynomial,
        "geometry_response_audit": geometry_response,
        "decision": {
            "exact_rational_linear_extension_exists": True,
            "read_locality_and_linear_sewing_pass": not any(linear_residuals),
            "quadratic_and_cubic_sewing_pass": polynomial[
                "unique_stage_six_direction_passes_sequential_sewing"
            ],
            "positive_interval_nonempty": bool(
                positivity_radius is not None and positivity_radius > 0
            ),
            "all_stage_law_proved": False,
        },
    }
    (HERE / "stage7_persistent_extension_gate.json").write_text(
        json.dumps(output, indent=2), encoding="utf-8"
    )


if __name__ == "__main__":
    main()
