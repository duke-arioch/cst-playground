"""Three-birth functorial extension of persistent K2,2 feedback.

The two-birth gate leaves a four-dimensional affine family after all spacelike
responses are made persistent.  This script asks whether those four causal
coefficients extend through a third birth.

Natural labels of the first two newborns are quotiented by a canonical marked
state signature retaining exactly the old H1 line and completion event.  Third
transition effects are then constrained by

* conditional completeness and read locality;
* common-marked-state covariance across the first two birth orders;
* every adjacent spacelike exchange of the second and third births;
* the explicitly stronger persistent-response condition for a third birth
  that is spacelike to the second.

All calculations are exact rational affine ranks.
"""

from __future__ import annotations

from fractions import Fraction
import itertools
import json
import sys
from pathlib import Path

import numpy as np


HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import completion_location_persistent_read_gate as persistent  # noqa: E402
import completion_location_sequential_proliferation_gate as sequential  # noqa: E402
import completion_location_two_birth_sewing_gate as sewing  # noqa: E402
import local_kernel_group_scan as growth  # noqa: E402
import stage4_to5_cycle_support_orbit_census as census  # noqa: E402


MOD = 3
PERMUTATIONS_6 = tuple(itertools.permutations(range(6)))


def embedded_old_cycle(parent_mask, final_mask, final_count):
    parent_edges = census.hasse_edges(parent_mask, 4)
    parent_cycle = census.cycle_basis(parent_edges, 4)[0]
    final_edges = census.hasse_edges(final_mask, final_count)
    final_index = {edge: index for index, edge in enumerate(final_edges)}
    embedded = np.zeros(len(final_edges), dtype=int)
    for edge, coefficient in zip(parent_edges, parent_cycle):
        embedded[final_index[edge]] = coefficient
    return final_edges, embedded


def old_cycle_readable(mask, vertex_count, ideal, edges, cycle,
                       completion):
    if (ideal >> completion) & 1:
        return True
    incidence = census.unsigned_incidence(edges, vertex_count)
    vertices = tuple(
        vertex for vertex in range(vertex_count) if (ideal >> vertex) & 1
    )
    if not vertices:
        return False
    rows = np.asarray([incidence[vertex] for vertex in vertices], dtype=int)
    return census.modular_rank(rows) == census.modular_rank(
        np.vstack([rows, cycle])
    )


def marked_signature(mask, cycle_edges, cycle, completion, support=None):
    """Canonical marked six-event state, optionally with a next support."""
    cycle_matrix = np.zeros(36, dtype=int)
    for (source, target), coefficient in zip(cycle_edges, cycle):
        cycle_matrix[source * 6 + target] = coefficient % MOD
    best = None
    for permutation in PERMUTATIONS_6:
        relation = [0] * 36
        transformed_cycle = [0] * 36
        transformed_support = 0
        for source in range(6):
            for target in range(6):
                new_position = (
                    permutation[source] * 6 + permutation[target]
                )
                if sequential.relation(mask, 6, source, target):
                    relation[new_position] = 1
                coefficient = cycle_matrix[source * 6 + target]
                if coefficient:
                    transformed_cycle[new_position] = coefficient
        if support is not None:
            for vertex in range(6):
                if (support >> vertex) & 1:
                    transformed_support |= 1 << permutation[vertex]
        negative = tuple((-value) % MOD for value in transformed_cycle)
        cycle_line = min(tuple(transformed_cycle), negative)
        value = (
            tuple(relation), cycle_line, permutation[completion],
            transformed_support if support is not None else -1,
        )
        if best is None or value < best:
            best = value
    return best


def extended_baselines():
    return (
        {"name": "uniform_support_control", "kind": "uniform"},
        {
            "name": "transitive_percolation_t_1_over_2",
            "kind": "csg",
            "couplings": tuple(Fraction(1, 2) ** k for k in range(7)),
        },
        {
            "name": "transitive_percolation_t_1",
            "kind": "csg",
            "couplings": tuple(Fraction(1) for _k in range(7)),
        },
        {
            "name": "transitive_percolation_t_2",
            "kind": "csg",
            "couplings": tuple(Fraction(2) ** k for k in range(7)),
        },
        {
            "name": "generic_positive_1_2_3_5_7_11_13",
            "kind": "csg",
            "couplings": tuple(
                map(Fraction, (1, 2, 3, 5, 7, 11, 13))
            ),
        },
        {
            "name": "generic_positive_3_1_4_1_5_9_2",
            "kind": "csg",
            "couplings": tuple(
                map(Fraction, (3, 1, 4, 1, 5, 9, 2))
            ),
        },
    )


def remap_rows(rows, old_variables, old_index, new_index):
    inverse = {column: key for key, column in old_index.items()}
    result = []
    allowed = set(old_variables)
    for coefficients, rhs, kind in rows:
        mapped = {}
        for column, value in coefficients.items():
            key = inverse[column]
            if key not in allowed:
                continue
            mapped[new_index[key]] = (
                mapped.get(new_index[key], Fraction(0)) + value
            )
        result.append((mapped, rhs, kind))
    return result


def two_birth_system(parent, global_variables, global_index,
                     global_history, first_g, baseline, local_index):
    parent_mask = parent["parent_mask"]
    h_keys = tuple(
        key for key in global_variables if key[0] == parent_mask
    )
    history = {
        key: value for key, value in global_history.items()
        if key[0] == parent_mask
    }
    base = sewing.homogeneous_rows(
        (parent,), h_keys, global_index, history
    )
    exchange, _summary = sewing.exchange_rows(
        (parent,), global_index, history, first_g, baseline
    )
    persistence_rows, failures = persistent.response_persistence_rows(
        (parent,), global_index, history, first_g, baseline
    )
    if failures:
        raise AssertionError("K2,2 unexpectedly lost a persistent read")
    rows = base + exchange + persistence_rows
    return h_keys, history, remap_rows(
        rows, h_keys, global_index, local_index
    )


def enumerate_two_birth_histories(parent):
    parent_mask = parent["parent_mask"]
    histories = []
    for completion in parent["cycle_completers"]:
        for first_support, _ in sewing.transition_ideals(parent_mask, 4):
            child5 = growth.child_mask(parent_mask, 4, first_support)
            for second_support, _ in sewing.transition_ideals(child5, 5):
                child6 = growth.child_mask(child5, 5, second_support)
                edges, cycle = embedded_old_cycle(
                    parent_mask, child6, 6
                )
                state_signature = marked_signature(
                    child6, edges, cycle, completion
                )
                histories.append({
                    "completion": completion,
                    "first_support": first_support,
                    "second_support": second_support,
                    "child5_mask": child5,
                    "child6_mask": child6,
                    "cycle_edges": edges,
                    "cycle": cycle,
                    "state_signature": state_signature,
                    "third_ideals": tuple(
                        ideal for ideal, _ in
                        sewing.transition_ideals(child6, 6)
                    ),
                })
    return histories


def build_third_variables(histories):
    signature_to_key = {}
    raw_to_key = {}
    key_to_raw = {}
    state_signatures = set()
    for history in histories:
        state_signatures.add(history["state_signature"])
        for support in history["third_ideals"]:
            if not old_cycle_readable(
                history["child6_mask"], 6, support,
                history["cycle_edges"], history["cycle"],
                history["completion"],
            ):
                continue
            signature = marked_signature(
                history["child6_mask"], history["cycle_edges"],
                history["cycle"], history["completion"], support
            )
            key = signature_to_key.setdefault(
                signature, ("k", len(signature_to_key))
            )
            raw = (
                history["completion"], history["first_support"],
                history["second_support"], support,
            )
            raw_to_key[raw] = key
            key_to_raw.setdefault(key, []).append(raw)
    keys = tuple(sorted(signature_to_key.values(), key=lambda item: item[1]))
    return keys, raw_to_key, key_to_raw, len(state_signatures)


def free_coordinate_summary(free_keys, key_to_raw):
    rows = []
    for key in free_keys:
        if key[0] != "k":
            rows.append({
                "variable_kind": "two_birth_h",
                "key": key,
            })
            continue
        raw_rows = tuple(sorted(key_to_raw[key]))
        rows.append({
            "variable_kind": "canonical_third_effect_k",
            "key": key,
            "representative_raw_key": raw_rows[0],
            "raw_occurrence_count": len(raw_rows),
            "all_representatives_include_second_newborn": all(
                bool((raw[3] >> 5) & 1) for raw in raw_rows
            ),
            "all_representatives_use_full_six_event_support": all(
                raw[3] == 63 for raw in raw_rows
            ),
            "third_support_cardinalities": tuple(sorted({
                raw[3].bit_count() for raw in raw_rows
            })),
        })
    return rows


def third_probabilities(history, baseline):
    if baseline["kind"] == "uniform":
        return sewing.uniform_probabilities(history["child6_mask"], 6)
    return sewing.csg_probabilities(
        history["child6_mask"], 6, baseline["couplings"]
    )


def build_three_birth_rows(parent, histories, raw_to_k, h_index, full_index,
                           h_history, baseline):
    rows = []
    completeness_count = 0
    exchange_count = 0
    persistence_count = 0
    state_equation_signatures = set()

    # Second-step scalar probabilities are needed for relative h responses.
    _first_p, second_p = sewing.baseline_probabilities(
        (parent,), h_history, baseline
    )

    for history in histories:
        completion = history["completion"]
        first_support = history["first_support"]
        second_support = history["second_support"]
        history2 = (parent["parent_mask"], completion, first_support)
        third_p = third_probabilities(history, baseline)

        # Completeness equations from histories with the same marked state are
        # duplicates after canonical transition identification; retain one
        # exact row per distinct coefficient pattern.
        coefficients = {}
        for third_support in history["third_ideals"]:
            raw = (
                completion, first_support, second_support, third_support
            )
            if raw not in raw_to_k:
                continue
            column = full_index[raw_to_k[raw]]
            coefficients[column] = coefficients.get(
                column, Fraction(0)
            ) + 1
        signature = tuple(sorted(coefficients.items()))
        if signature not in state_equation_signatures:
            state_equation_signatures.add(signature)
            rows.append((coefficients, Fraction(0), "third_completeness"))
            completeness_count += 1

        for third_support in history["third_ideals"]:
            # A third event is spacelike to the second exactly when it omits
            # the second newborn vertex 5.
            if (third_support >> 5) & 1:
                continue
            raw_forward = (
                completion, first_support, second_support, third_support
            )
            h_forward_key = (
                parent["parent_mask"], completion,
                first_support, second_support,
            )
            h_persistent_key = (
                parent["parent_mask"], completion,
                first_support, third_support,
            )

            # Strong persistence: the third response equals the response of
            # the same support when it is born second.
            coefficients = {}
            if raw_forward in raw_to_k:
                column = full_index[raw_to_k[raw_forward]]
                coefficients[column] = 1 / third_p[third_support]
            if h_persistent_key in h_index:
                column = full_index[h_persistent_key]
                coefficients[column] = coefficients.get(
                    column, Fraction(0)
                ) - 1 / second_p[h_persistent_key]
            if coefficients:
                rows.append((
                    coefficients, Fraction(0), "third_response_persistence"
                ))
                persistence_count += 1

            # Adjacent exchange of the second and third births.
            reverse_second = third_support
            reverse_third = second_support
            raw_reverse = (
                completion, first_support, reverse_second, reverse_third
            )
            h_reverse_key = (
                parent["parent_mask"], completion,
                first_support, reverse_second,
            )
            coefficients = {}
            if h_forward_key in h_index:
                column = full_index[h_forward_key]
                coefficients[column] = (
                    coefficients.get(column, Fraction(0))
                    + 1 / second_p[h_forward_key]
                )
            if raw_forward in raw_to_k:
                column = full_index[raw_to_k[raw_forward]]
                coefficients[column] = (
                    coefficients.get(column, Fraction(0))
                    + 1 / third_p[third_support]
                )
            if h_reverse_key in h_index:
                column = full_index[h_reverse_key]
                coefficients[column] = (
                    coefficients.get(column, Fraction(0))
                    - 1 / second_p[h_reverse_key]
                )
            reverse_history = next(
                item for item in histories
                if item["completion"] == completion
                and item["first_support"] == first_support
                and item["second_support"] == reverse_second
            )
            reverse_p = third_probabilities(reverse_history, baseline)
            if raw_reverse in raw_to_k:
                column = full_index[raw_to_k[raw_reverse]]
                coefficients[column] = (
                    coefficients.get(column, Fraction(0))
                    - 1 / reverse_p[reverse_third]
                )
            rows.append((coefficients, Fraction(0), "second_third_exchange"))
            exchange_count += 1
    return rows, {
        "distinct_third_completeness_equations": completeness_count,
        "third_response_persistence_equations": persistence_count,
        "second_third_exchange_equations": exchange_count,
    }


def main():
    source = json.loads((
        HERE / "stage4_to5_cycle_support_orbit_census.json"
    ).read_text(encoding="utf-8"))
    parent = next(
        row for row in source["stage4"]["cyclic_parent_rows"]
        if row["parent_mask"] == 204
    )
    all_parents = source["stage4"]["cyclic_parent_rows"]
    global_variables, global_index, _metadata, global_history, _by_mask = (
        sewing.build_variables(all_parents)
    )
    first_g = sewing.first_coefficients(all_parents)
    h_keys = tuple(key for key in global_variables if key[0] == 204)
    histories = enumerate_two_birth_histories(parent)
    k_keys, raw_to_k, key_to_raw, marked_state_count = build_third_variables(
        histories
    )
    all_keys = h_keys + k_keys
    full_index = {key: position for position, key in enumerate(all_keys)}
    h_index = {key: full_index[key] for key in h_keys}

    baseline_rows = []
    for baseline in extended_baselines():
        h_keys_check, h_history, two_rows = two_birth_system(
            parent, global_variables, global_index, global_history,
            first_g, baseline, full_index
        )
        if h_keys_check != h_keys:
            raise AssertionError("two-birth key order changed")
        three_rows, counts = build_three_birth_rows(
            parent, histories, raw_to_k, h_index, full_index,
            h_history, baseline
        )
        all_rows = two_rows + three_rows
        rank, augmented = sewing.exact_ranks(all_rows, len(all_keys))
        homogeneous = [
            (coefficients, Fraction(0), kind)
            for coefficients, _rhs, kind in all_rows
        ]
        homogeneous_rank, _ = sewing.exact_ranks(
            homogeneous, len(all_keys)
        )
        free_keys = persistent.free_coordinate_columns(
            homogeneous, all_keys, full_index
        )
        free_summary = free_coordinate_summary(free_keys, key_to_raw)
        baseline_rows.append({
            **sewing.serializable_baseline(baseline),
            **counts,
            "coefficient_rank": rank,
            "augmented_rank": augmented,
            "nonzero_K22_direction_has_three_birth_extension": (
                rank == augmented
            ),
            "three_birth_affine_extension_dimension": (
                len(all_keys) - rank if rank == augmented else None
            ),
            "three_birth_homogeneous_nullity": (
                len(all_keys) - homogeneous_rank
            ),
            "one_RREF_free_coordinate_summary": free_summary,
            "all_RREF_free_coordinates_are_third_effects": all(
                key[0] == "k" for key in free_keys
            ),
            "RREF_propagated_nonfull_support_coordinates": sum(
                row["variable_kind"] == "canonical_third_effect_k"
                and not row["all_representatives_use_full_six_event_support"]
                for row in free_summary
            ),
            "RREF_new_full_six_event_support_coordinates": sum(
                row["variable_kind"] == "canonical_third_effect_k"
                and row["all_representatives_use_full_six_event_support"]
                for row in free_summary
            ),
        })

    dimensions = tuple(
        row["three_birth_affine_extension_dimension"]
        for row in baseline_rows
    )
    decision = {
        "ordered_two_birth_history_count": len(histories),
        "marked_six_event_parent_count": marked_state_count,
        "two_birth_h_variable_count": len(h_keys),
        "canonical_third_effect_variable_count": len(k_keys),
        "common_final_state_covariance_imposed": True,
        "all_adjacent_second_third_spacelike_exchanges_imposed": True,
        "third_step_response_persistence_imposed_as_strong_selector": True,
        "nonzero_K22_direction_extends_for_every_baseline": all(
            row["nonzero_K22_direction_has_three_birth_extension"]
            for row in baseline_rows
        ),
        "three_birth_affine_extension_dimensions": dimensions,
        "three_birth_functoriality_selects_unique_extension": all(
            dimension == 0 for dimension in dimensions
        ),
        "feedback_magnitude_selected": False,
        "feedback_sign_selected": False,
    }
    output = {
        "experiment": "three-birth functorial extension of persistent K2,2 feedback",
        "counts": {
            "ordered_two_birth_histories": len(histories),
            "marked_six_event_parents": marked_state_count,
            "two_birth_h_variables": len(h_keys),
            "canonical_third_effect_variables": len(k_keys),
            "total_affine_variables": len(all_keys),
        },
        "baseline_rows": baseline_rows,
        "decision": decision,
        "scope": (
            "the old H1 line and completion event are retained, natural labels of the first two newborns are quotiented, and the strong persistent-response hypothesis is propagated one stage"
        ),
        "premortem": {
            "1_analytical_test_first": {
                "status": "CLEAN",
                "note": "finite exact affine ranks over the complete three-birth cylinder census",
            },
            "2_observable_well_defined": {
                "status": "CLEAN",
                "note": "relative responses are compared on canonically marked states retaining c and the old H1 line",
            },
            "3_smuggled_assumptions": {
                "status": "CLEAN_WITH_EXPLICIT_STRONG_SELECTOR",
                "note": "third-step response persistence remains labeled stronger than exchange sewing",
            },
            "4_physical_vs_artifact": {
                "status": "CLEAN",
                "note": "natural birth labels are quotiented and all adjacent spacelike swaps are imposed",
            },
            "5_effect_size": {
                "status": "CLEAN",
                "note": "consistency and dimension are exact ranks, not fitted drifts",
            },
            "6_simplest_alternative": {
                "status": "CLEAN",
                "note": "homogeneous nullity and the zero-feedback control are reported",
            },
            "7_falsifiability": {
                "status": "CLEAN",
                "note": "a rank gap rejects extension; positive dimension rejects unique kinematic selection",
            },
        },
    }
    path = HERE / "completion_location_three_birth_functorial_gate.json"
    path.write_text(json.dumps(output, indent=2), encoding="utf-8")

    print("histories / marked states", len(histories), marked_state_count)
    print("h / k / total variables", len(h_keys), len(k_keys), len(all_keys))
    for row in baseline_rows:
        print(row["name"], "rank/aug", row["coefficient_rank"],
              row["augmented_rank"], "dimension",
              row["three_birth_affine_extension_dimension"],
              "homogeneous", row["three_birth_homogeneous_nullity"])
    print(json.dumps(decision, indent=2))
    print("saved", path)


if __name__ == "__main__":
    main()
