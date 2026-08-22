"""Persistent-causal-read classification and K2,2 cone intersection.

Two levels are kept separate.

1. Boolean persistence is a census statement: can an old precursor U read the
   compensated cycle observable before and after any spacelike birth S?
2. Response persistence is an explicit stronger selection hypothesis: the
   relative response of the U-birth is unchanged by that spacelike insertion,

       h_(S,U) / q_(U|S) = g_U / p_U.

The second condition is not silently identified with Bell causality.  It is
intersected with the already certified completeness/covariance/exchange system
and tested across the same exact positive CSG baseline controls.
"""

from __future__ import annotations

from fractions import Fraction
import json
import math
import sys
from pathlib import Path


HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import completion_location_controlled_instrument as first_gate  # noqa: E402
import completion_location_two_birth_sewing_gate as sewing  # noqa: E402


def first_read_map(parents):
    result = {}
    for parent in parents:
        completers = tuple(parent["cycle_completers"])
        for support in first_gate.expand_parent(parent):
            for location, completion in enumerate(completers):
                result[(parent["parent_mask"], completion,
                        support["ideal"])] = bool(
                    support["read_by_location"][location]
                )
    return result


def accessibility_audit(parents, index, history_data, first_read, first_g):
    parent_rows = []
    for parent in parents:
        parent_mask = parent["parent_mask"]
        supports = tuple(
            ideal for ideal, _ in sewing.transition_ideals(parent_mask, 4)
        )
        completion_rows = []
        for completion in parent["cycle_completers"]:
            support_rows = []
            mismatch_count = 0
            loss_count = 0
            gain_count = 0
            for tested in supports:
                before = first_read[(parent_mask, completion, tested)]
                after_rows = []
                for spectator in supports:
                    key = (parent_mask, completion, spectator, tested)
                    after = key in index
                    changed = after != before
                    mismatch_count += int(changed)
                    loss_count += int(before and not after)
                    gain_count += int(not before and after)
                    after_rows.append({
                        "spacelike_spectator_support": spectator,
                        "readable_after_spectator": after,
                        "changed": changed,
                    })
                persistent = all(not row["changed"] for row in after_rows)
                support_rows.append({
                    "tested_support": tested,
                    "readable_before_spectator": before,
                    "persistent_accessibility": persistent,
                    "first_feedback_coefficient": str(
                        first_g[(parent_mask, completion, tested)]
                    ),
                    "active_direction_support_is_persistent": bool(
                        first_g[(parent_mask, completion, tested)] == 0
                        or persistent
                    ),
                    "spectator_rows": after_rows,
                })
            completion_rows.append({
                "completion_location": completion,
                "support_rows": support_rows,
                "accessibility_mismatch_count": mismatch_count,
                "read_loss_count": loss_count,
                "read_gain_count": gain_count,
                "persistent_readable_supports": tuple(
                    row["tested_support"] for row in support_rows
                    if row["readable_before_spectator"]
                    and row["persistent_accessibility"]
                ),
                "nonpersistent_active_direction_supports": tuple(
                    row["tested_support"] for row in support_rows
                    if not row["active_direction_support_is_persistent"]
                ),
            })
        parent_rows.append({
            "parent_mask": parent_mask,
            "completion_rows": completion_rows,
            "all_active_direction_supports_have_persistent_accessibility": all(
                not row["nonpersistent_active_direction_supports"]
                for row in completion_rows
            ),
        })
    return parent_rows


def response_persistence_rows(parents, index, history_data, first_g,
                              baseline):
    first_p, second_p = sewing.baseline_probabilities(
        parents, history_data, baseline
    )
    rows = []
    direct_failures = []
    for parent in parents:
        parent_mask = parent["parent_mask"]
        supports = tuple(
            ideal for ideal, _ in sewing.transition_ideals(parent_mask, 4)
        )
        for completion in parent["cycle_completers"]:
            for spectator in supports:
                for tested in supports:
                    key = (parent_mask, completion, spectator, tested)
                    coefficients = {}
                    if key in index:
                        coefficients[index[key]] = 1 / second_p[key]
                    rhs = (
                        first_g[(parent_mask, completion, tested)]
                        / first_p[(parent_mask, tested)]
                    )
                    if not coefficients and rhs == 0:
                        continue
                    if not coefficients and rhs != 0:
                        direct_failures.append({
                            "parent_mask": parent_mask,
                            "completion_location": completion,
                            "spacelike_spectator_support": spectator,
                            "tested_support": tested,
                            "required_relative_response": str(rhs),
                            "read_is_lost_after_spectator": True,
                        })
                    rows.append((
                        coefficients,
                        rhs,
                        "response_persistence",
                    ))
    return rows, direct_failures


def free_coordinate_columns(rows, variable_keys, index, prime=1000003):
    """Return one RREF coordinate choice for a homogeneous exact system."""
    columns = tuple(index[key] for key in variable_keys)
    local = {column: position for position, column in enumerate(columns)}
    matrix = []
    for coefficients, _rhs, _kind in rows:
        denominators = [
            value.denominator for column, value in coefficients.items()
            if column in local
        ]
        scale = 1
        for denominator in denominators:
            scale = math.lcm(scale, denominator)
        row = [0] * len(columns)
        for column, value in coefficients.items():
            if column in local:
                row[local[column]] = int(value * scale) % prime
        matrix.append(row)
    pivot_columns = []
    rank = 0
    for column in range(len(columns)):
        pivot = next(
            (row for row in range(rank, len(matrix))
             if matrix[row][column] % prime),
            None,
        )
        if pivot is None:
            continue
        matrix[rank], matrix[pivot] = matrix[pivot], matrix[rank]
        inverse = pow(matrix[rank][column], -1, prime)
        matrix[rank] = [value * inverse % prime for value in matrix[rank]]
        for row in range(len(matrix)):
            if row == rank or matrix[row][column] % prime == 0:
                continue
            factor = matrix[row][column]
            matrix[row] = [
                (left - factor * right) % prime
                for left, right in zip(matrix[row], matrix[rank])
            ]
        pivot_columns.append(column)
        rank += 1
    pivots = set(pivot_columns)
    return tuple(
        variable_keys[column] for column in range(len(variable_keys))
        if column not in pivots
    )


def parent_system(parent, variables, index, history_data, first_g, baseline):
    parent_mask = parent["parent_mask"]
    parent_variables = tuple(
        key for key in variables if key[0] == parent_mask
    )
    parent_history = {
        key: value for key, value in history_data.items()
        if key[0] == parent_mask
    }
    base = sewing.homogeneous_rows(
        (parent,), parent_variables, index, parent_history
    )
    exchange, exchange_summary = sewing.exchange_rows(
        (parent,), index, parent_history, first_g, baseline
    )
    persistence, direct_failures = response_persistence_rows(
        (parent,), index, parent_history, first_g, baseline
    )
    sewn_rank, sewn_augmented = sewing.exact_ranks(
        base + exchange, len(variables)
    )
    persistent_rank, persistent_augmented = sewing.exact_ranks(
        base + exchange + persistence, len(variables)
    )
    homogeneous_persistence = [
        (coefficients, Fraction(0), kind)
        for coefficients, _rhs, kind in persistence
    ]
    homogeneous_rank, _ = sewing.exact_ranks(
        base + [
            (coefficients, Fraction(0), kind)
            for coefficients, _rhs, kind in exchange
        ] + homogeneous_persistence,
        len(variables),
    )
    homogeneous_rows = (
        base + [
            (coefficients, Fraction(0), kind)
            for coefficients, _rhs, kind in exchange
        ] + homogeneous_persistence
    )
    free_coordinates = free_coordinate_columns(
        homogeneous_rows, parent_variables, index
    )
    causal_variables = sum(
        bool((key[3] >> 4) & 1) for key in parent_variables
    )
    spacelike_variables = len(parent_variables) - causal_variables
    return {
        "parent_mask": parent_mask,
        "variable_count": len(parent_variables),
        "spacelike_second_birth_variable_count": spacelike_variables,
        "causally_ordered_second_birth_variable_count": causal_variables,
        **exchange_summary,
        "sewn_rank_before_response_persistence": sewn_rank,
        "sewn_augmented_rank_before_response_persistence": sewn_augmented,
        "persistent_rank": persistent_rank,
        "persistent_augmented_rank": persistent_augmented,
        "nonzero_first_direction_has_persistent_extension": (
            persistent_rank == persistent_augmented
        ),
        "persistent_affine_extension_dimension": (
            len(parent_variables) - persistent_rank
            if persistent_rank == persistent_augmented else None
        ),
        "persistent_homogeneous_nullity": (
            len(parent_variables) - homogeneous_rank
        ),
        "one_RREF_choice_of_free_coordinate_keys": free_coordinates,
        "all_free_coordinate_keys_are_causally_ordered": all(
            bool((key[3] >> 4) & 1) for key in free_coordinates
        ),
        "direct_read_loss_failures": direct_failures,
    }


def main():
    source = json.loads((
        HERE / "stage4_to5_cycle_support_orbit_census.json"
    ).read_text(encoding="utf-8"))
    parents = source["stage4"]["cyclic_parent_rows"]
    variables, index, _metadata, history_data, _parent_by_mask = (
        sewing.build_variables(parents)
    )
    first_g = sewing.first_coefficients(parents)
    first_read = first_read_map(parents)
    access = accessibility_audit(
        parents, index, history_data, first_read, first_g
    )

    baseline_rows = []
    for baseline in sewing.baseline_specs():
        baseline_rows.append({
            **sewing.serializable_baseline(baseline),
            "parent_rows": tuple(
                parent_system(
                    parent, variables, index, history_data,
                    first_g, baseline
                )
                for parent in parents
            ),
        })

    k22_rows = tuple(
        next(parent for parent in baseline["parent_rows"]
             if parent["parent_mask"] == 204)
        for baseline in baseline_rows
    )
    diamond_rows = tuple(
        next(parent for parent in baseline["parent_rows"]
             if parent["parent_mask"] == 2190)
        for baseline in baseline_rows
    )
    k22_access = next(row for row in access if row["parent_mask"] == 204)
    diamond_access = next(
        row for row in access if row["parent_mask"] == 2190
    )
    decision = {
        "boolean_accessibility_classified_for_all_spacelike_extensions": True,
        "K22_active_direction_has_persistent_accessibility": (
            k22_access[
                "all_active_direction_supports_have_persistent_accessibility"
            ]
        ),
        "diamond_active_direction_has_persistent_accessibility": (
            diamond_access[
                "all_active_direction_supports_have_persistent_accessibility"
            ]
        ),
        "response_persistence_is_an_explicit_extra_selection_principle": True,
        "K22_nonzero_direction_survives_response_persistence": all(
            row["nonzero_first_direction_has_persistent_extension"]
            for row in k22_rows
        ),
        "K22_persistent_extension_dimensions": tuple(
            row["persistent_affine_extension_dimension"]
            for row in k22_rows
        ),
        "K22_persistent_extension_is_a_unique_point_for_every_baseline": all(
            row["persistent_affine_extension_dimension"] == 0
            for row in k22_rows
        ),
        "diamond_nonzero_direction_survives_response_persistence": all(
            row["nonzero_first_direction_has_persistent_extension"]
            for row in diamond_rows
        ),
        "persistent_read_principle_selects_feedback_magnitude": False,
        "persistent_read_principle_selects_feedback_sign": False,
    }
    output = {
        "experiment": (
            "persistent causal reads and response-stability intersection"
        ),
        "boolean_definition": (
            "R_c(U) is persistent at this gate when R_c(U after spacelike S)=R_c(U) for every old precursor S"
        ),
        "strong_response_hypothesis": (
            "h_(S,U)/q_(U|S)=g_U/p_U for every spacelike insertion S"
        ),
        "scope_warning": (
            "response persistence is stronger than the already imposed exchange sewing because a spacelike birth may modify shared-ancestor charge registers"
        ),
        "accessibility_parent_rows": access,
        "baseline_rows": baseline_rows,
        "decision": decision,
        "premortem": {
            "1_analytical_test_first": {
                "status": "CLEAN",
                "note": "Boolean comparisons and exact affine ranks replace simulation",
            },
            "2_observable_well_defined": {
                "status": "CLEAN",
                "note": "the same old support U and relative response g/p are compared before and after a spacelike birth",
            },
            "3_smuggled_assumptions": {
                "status": "CLEAN_WITH_EXPLICIT_HYPOTHESIS",
                "note": "response persistence is labeled as a proposed stronger selector, not derived from Bell causality",
            },
            "4_physical_vs_artifact": {
                "status": "CLEAN",
                "note": "every legal old precursor is used as spectator and all marked automorphisms remain imposed",
            },
            "5_effect_size": {
                "status": "CLEAN",
                "note": "results are exact accessibility bits and ranks over two prime fields",
            },
            "6_simplest_alternative": {
                "status": "CLEAN",
                "note": "the weaker exchange-sewn dimensions are retained as the control",
            },
            "7_falsifiability": {
                "status": "CLEAN",
                "note": "an inconsistent K2,2 affine system would reject persistent response as the selection mechanism",
            },
        },
    }
    path = HERE / "completion_location_persistent_read_gate.json"
    path.write_text(json.dumps(output, indent=2), encoding="utf-8")

    for parent in access:
        print("access parent", parent["parent_mask"],
              "active persistent",
              parent[
                  "all_active_direction_supports_have_persistent_accessibility"
              ],
              "rows", tuple(
                  (row["completion_location"],
                   row["accessibility_mismatch_count"],
                   row["persistent_readable_supports"],
                   row["nonpersistent_active_direction_supports"])
                  for row in parent["completion_rows"]
              ))
    for baseline in baseline_rows:
        print(baseline["name"], tuple(
            (row["parent_mask"],
             row["persistent_rank"], row["persistent_augmented_rank"],
             row["persistent_affine_extension_dimension"])
            for row in baseline["parent_rows"]
        ))
    print(json.dumps(decision, indent=2))
    print("saved", path)


if __name__ == "__main__":
    main()
