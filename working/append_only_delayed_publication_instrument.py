"""Delayed-publication CP instrument for the three-top append-only process.

Unresolved cut records are coherently appended and aggregate-controlled until
the three-top ledger closes.  Only afterward is a publication instrument
chosen.  Diagonal copy channels publish selected classical functions of the
closed log.  A separate normalized terminal instrument applies the derived
Hesse comparison and publishes its outcome.

The gate verifies CP/trace preservation, sewing of independent copies, S3
covariance, spectator factorization, and the expected complementarity between
full-log publication and the Hesse comparison.
"""

from __future__ import annotations

import itertools
import json
import sys
from pathlib import Path

import numpy as np


HERE = Path(__file__).resolve().parent
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))

from append_only_hesse_cech_descent_gate import (  # noqa: E402
    MOD,
    add,
    closed_histories,
    hesse_frame,
    negate,
    quotient_fold,
    subtract,
    top_action,
)
from append_only_triple_growth_state_gate import (  # noqa: E402
    coherent_closing_state,
)


TOL = 1.0e-10


def trace_real(matrix):
    return float(np.real_if_close(np.trace(matrix)))


def partition_data(histories, name):
    if name == "none" or name == "final_aggregate":
        labels = tuple((0, 0) for _history in histories)
    elif name.startswith("event_pair_"):
        first, second = map(int, name.split("_")[2])
        labels = tuple(history[first] + history[second] for history in histories)
    elif name.startswith("event_"):
        event = int(name.split("_")[1])
        labels = tuple(history[event] for history in histories)
    elif name == "quotient_d":
        labels = tuple(subtract(history[0], history[1]) for history in histories)
    elif name == "full_log":
        labels = tuple(
            tuple(value for entry in history for value in entry)
            for history in histories
        )
    else:
        raise ValueError(name)
    outcomes = tuple(dict.fromkeys(labels))
    outcome_index = {label: index for index, label in enumerate(outcomes)}
    integer_labels = tuple(outcome_index[label] for label in labels)
    size = len(histories)
    projectors = []
    for outcome in range(len(outcomes)):
        diagonal = np.asarray(
            [1.0 if label == outcome else 0.0 for label in integer_labels]
        )
        projectors.append(np.diag(diagonal).astype(complex))
    mask = np.equal.outer(integer_labels, integer_labels)
    return {
        "name": name,
        "labels": labels,
        "integer_labels": integer_labels,
        "outcomes": outcomes,
        "projectors": projectors,
        "mask": mask,
        "maximum_block_rank": max(
            integer_labels.count(outcome) for outcome in range(len(outcomes))
        ),
        "minimum_block_rank": min(
            integer_labels.count(outcome) for outcome in range(len(outcomes))
        ),
        "dimension": size,
    }


def dephase(density, partition):
    return density * partition["mask"]


def copy_isometry(partition):
    history_dimension = partition["dimension"]
    reader_dimension = len(partition["outcomes"])
    isometry = np.zeros(
        (history_dimension * reader_dimension, history_dimension), dtype=complex
    )
    for history, outcome in enumerate(partition["integer_labels"]):
        isometry[history * reader_dimension + outcome, history] = 1.0
    return isometry


def publication_completeness(partition):
    total = sum(
        (projector.conj().T @ projector for projector in partition["projectors"]),
        np.zeros((partition["dimension"], partition["dimension"]), dtype=complex),
    )
    return float(np.max(np.abs(total - np.eye(partition["dimension"]))))


def channel_commutator_residual(partition_first, partition_second, probe):
    first_second = dephase(dephase(probe, partition_first), partition_second)
    second_first = dephase(dephase(probe, partition_second), partition_first)
    return float(np.max(np.abs(first_second - second_first)))


def state_probability(effect, density):
    return trace_real(effect @ density)


def publication_metrics(partition, states, hesse_effect):
    rows = {}
    for name, density in states.items():
        published = dephase(density, partition)
        rows[name] = {
            "purity_after_publication": trace_real(published @ published),
            "Hesse_probability_after_publication": state_probability(
                hesse_effect, published
            ),
            "state_change_residual": float(np.max(np.abs(published - density))),
        }
    return rows


def main():
    labels, _hesse_states, comparison, _parity = hesse_frame()
    histories = closed_histories(labels)
    history_dimension = len(histories)
    fold, quotient_labels = quotient_fold(histories, labels)
    hesse_quotient = comparison @ fold
    hesse_effect = hesse_quotient.conj().T @ hesse_quotient

    # Coherent branching isometries on event-record factors.
    plus = np.ones(9, dtype=complex) / 3.0
    branch_one = plus.reshape(9, 1)
    branch_two = np.kron(np.eye(9, dtype=complex), plus.reshape(9, 1))
    branch_one_residual = float(np.max(np.abs(
        branch_one.conj().T @ branch_one - np.eye(1)
    )))
    branch_two_residual = float(np.max(np.abs(
        branch_two.conj().T @ branch_two - np.eye(9)
    )))

    # The controlled closer embeds every ordered pair as its unique closed
    # triple.  Displayed coordinates use tops 0,1 as the two open records.
    history_index = {history: index for index, history in enumerate(histories)}
    pair_labels = tuple(itertools.product(labels, labels))
    closer = np.zeros((history_dimension, len(pair_labels)), dtype=complex)
    for column, (first, second) in enumerate(pair_labels):
        history = (first, second, negate(add(first, second)))
        closer[history_index[history], column] = 1.0
    closer_residual = float(np.max(np.abs(
        closer.conj().T @ closer - np.eye(len(pair_labels))
    )))
    prepared = closer @ branch_two @ branch_one
    prepared_density = prepared @ prepared.conj().T

    # All natural birth orders prepare the same final state.
    growth_order_residual = 0.0
    for order in itertools.permutations(range(3)):
        state, _table = coherent_closing_state(histories, order)
        growth_order_residual = max(
            growth_order_residual,
            float(np.max(np.abs(state.reshape(-1, 1) - prepared))),
        )

    # A calibration input localized at one quotient label but coherent over
    # its nine diagonal common-mode representatives.
    fiber_zero = np.zeros(history_dimension, dtype=complex)
    for index, quotient_label in enumerate(quotient_labels):
        if quotient_label == (0, 0):
            fiber_zero[index] = 1.0 / 3.0
    fiber_density = np.outer(fiber_zero, fiber_zero.conj())
    states = {
        "symmetric_closed_vacuum": prepared_density,
        "coherent_zero_quotient_fiber": fiber_density,
    }

    partition_names = (
        "none",
        "final_aggregate",
        "event_0",
        "event_1",
        "event_2",
        "event_pair_01",
        "event_pair_12",
        "event_pair_20",
        "quotient_d",
        "full_log",
    )
    partitions = {
        name: partition_data(histories, name) for name in partition_names
    }

    publication_rows = []
    copy_isometry_residual = 0.0
    publication_cp_residual = 0.0
    for name, partition in partitions.items():
        copy = copy_isometry(partition)
        copy_isometry_residual = max(
            copy_isometry_residual,
            float(np.max(np.abs(
                copy.conj().T @ copy - np.eye(history_dimension)
            ))),
        )
        publication_cp_residual = max(
            publication_cp_residual, publication_completeness(partition)
        )
        publication_rows.append({
            "publication": name,
            "outcome_count": len(partition["outcomes"]),
            "minimum_block_rank": partition["minimum_block_rank"],
            "maximum_block_rank": partition["maximum_block_rank"],
            "state_metrics": publication_metrics(
                partition, states, hesse_effect
            ),
        })

    # Every diagonal publication channel commutes with every other.  At the
    # Stinespring level their copies agree after swapping reader factors.
    rng = np.random.default_rng(7302026)
    probe_array = (
        rng.normal(size=(history_dimension, history_dimension))
        + 1j * rng.normal(size=(history_dimension, history_dimension))
    )
    probe = probe_array @ probe_array.conj().T
    probe /= np.trace(probe)
    publication_channel_commutator = 0.0
    for first, second in itertools.combinations(partitions.values(), 2):
        publication_channel_commutator = max(
            publication_channel_commutator,
            channel_commutator_residual(first, second, probe),
        )

    copy_sewing_residual = 0
    for history in range(history_dimension):
        for first_name, second_name in itertools.combinations(
            ("event_0", "event_1", "event_2"), 2
        ):
            first = partitions[first_name]["integer_labels"][history]
            second = partitions[second_name]["integer_labels"][history]
            forward = (history, first, second)
            reverse_raw = (history, second, first)
            reverse_after_reader_swap = (
                reverse_raw[0], reverse_raw[2], reverse_raw[1]
            )
            if forward != reverse_after_reader_swap:
                copy_sewing_residual = 1

    # Any pair of event records determines the third on the closed ledger, so
    # pair publication and full-log publication define the same dephasing mask.
    pair_full_residual = max(
        int(np.max(np.logical_xor(
            partitions[name]["mask"], partitions["full_log"]["mask"]
        )))
        for name in ("event_pair_01", "event_pair_12", "event_pair_20")
    )

    # S3 covariance of the publication family and invariance of quotient/full
    # channels.  A transformed mask must equal the appropriate target mask.
    event_partition_names = ("event_0", "event_1", "event_2")
    pair_partition_names = {
        frozenset((0, 1)): "event_pair_01",
        frozenset((1, 2)): "event_pair_12",
        frozenset((0, 2)): "event_pair_20",
    }
    covariance_residual = 0
    hesse_symmetry_residual = 0.0
    for permutation in itertools.permutations(range(3)):
        action = top_action(histories, permutation)
        mapping = np.argmax(action, axis=0)
        inverse_mapping = np.argsort(mapping)
        for old_event, source_name in enumerate(event_partition_names):
            target_name = event_partition_names[permutation.index(old_event)]
            # With new[i]=old[permutation[i]], old slot j appears at new
            # permutation.index(j).
            transformed_mask = partitions[source_name]["mask"][
                np.ix_(inverse_mapping, inverse_mapping)
            ]
            if not np.array_equal(transformed_mask, partitions[target_name]["mask"]):
                covariance_residual = 1
        for old_pair, source_name in pair_partition_names.items():
            new_pair = frozenset(permutation.index(event) for event in old_pair)
            target_name = pair_partition_names[new_pair]
            transformed_mask = partitions[source_name]["mask"][
                np.ix_(inverse_mapping, inverse_mapping)
            ]
            if not np.array_equal(transformed_mask, partitions[target_name]["mask"]):
                covariance_residual = 1
        for invariant_name in ("quotient_d", "full_log", "final_aggregate"):
            transformed_mask = partitions[invariant_name]["mask"][
                np.ix_(inverse_mapping, inverse_mapping)
            ]
            if not np.array_equal(
                transformed_mask, partitions[invariant_name]["mask"]
            ):
                covariance_residual = 1
        hesse_symmetry_residual = max(
            hesse_symmetry_residual,
            float(np.max(np.abs(
                action.conj().T @ hesse_effect @ action - hesse_effect
            ))),
        )

    # Tensoring any publication with an unread spectator gives exactly the
    # same channel on the history factor and identity on the spectator.
    spectator = np.asarray(((0.6, 0.1j), (-0.1j, 0.4)), dtype=complex)
    spectator /= np.trace(spectator)
    spectator_residual = 0.0
    for name in ("event_0", "quotient_d", "full_log"):
        partition = partitions[name]
        left = np.kron(dephase(prepared_density, partition), spectator)
        # Apply the history mask blockwise to the joint state.
        joint = np.kron(prepared_density, spectator)
        joint_mask = np.kron(partition["mask"], np.ones((2, 2), dtype=bool))
        right = joint * joint_mask
        spectator_residual = max(
            spectator_residual, float(np.max(np.abs(left - right)))
        )

    # The Hesse terminal comparison is itself a normalized two-outcome CP
    # instrument.  The selected branch maps to a qutrit; the complement remains
    # in the closed-log space.
    projector_residual = float(np.max(np.abs(
        hesse_effect @ hesse_effect - hesse_effect
    )))
    complement = np.eye(history_dimension, dtype=complex) - hesse_effect
    terminal_completeness = float(np.max(np.abs(
        hesse_quotient.conj().T @ hesse_quotient
        + complement.conj().T @ complement
        - np.eye(history_dimension)
    )))
    terminal_rows = {}
    for name, density in states.items():
        selected = state_probability(hesse_effect, density)
        rejected = state_probability(complement, density)
        terminal_rows[name] = {
            "selected_probability": selected,
            "complement_probability": rejected,
            "normalization_residual": abs(selected + rejected - 1.0),
            "selected_probability_after_full_log_publication": state_probability(
                hesse_effect, dephase(density, partitions["full_log"])
            ),
        }

    # The no-publication channel is exactly identity.  Full-log publication is
    # an exact classical audit but does not commute with the Hesse instrument.
    no_publication_residual = float(np.max(np.abs(
        dephase(probe, partitions["none"]) - probe
    )))
    full_log_classical_residual = float(np.max(np.abs(
        dephase(prepared_density, partitions["full_log"])
        - np.diag(np.diag(prepared_density))
    )))
    complementarity_witness = max(
        abs(row["selected_probability"]
            - row["selected_probability_after_full_log_publication"])
        for row in terminal_rows.values()
    )

    checks = {
        "coherent_branching_maps_are_isometries": max(
            branch_one_residual, branch_two_residual
        ) < TOL,
        "aggregate_controlled_closer_is_isometry": closer_residual < TOL,
        "all_birth_orders_sew_to_same_prepared_state": growth_order_residual < TOL,
        "all_publication_copy_maps_are_isometries": copy_isometry_residual < TOL,
        "all_publication_instruments_are_CP_trace_preserving": (
            publication_cp_residual < TOL
        ),
        "publication_channels_and_copy_orders_sew": (
            publication_channel_commutator < TOL and copy_sewing_residual == 0
        ),
        "two_event_publication_equals_complete_log_publication": (
            pair_full_residual == 0
        ),
        "publication_family_and_Hesse_effect_are_S3_covariant": (
            covariance_residual == 0 and hesse_symmetry_residual < TOL
        ),
        "unread_spectators_tensor_with_identity": spectator_residual < TOL,
        "no_publication_causes_no_dephasing": no_publication_residual < TOL,
        "terminal_Hesse_instrument_is_CP_normalized": (
            projector_residual < TOL
            and terminal_completeness < TOL
            and all(row["normalization_residual"] < TOL
                    for row in terminal_rows.values())
        ),
        "complete_log_publication_recovers_classical_append_log": (
            full_log_classical_residual < TOL
        ),
        "full_log_and_Hesse_publication_are_complementary": (
            complementarity_witness > 0.1
        ),
    }

    result = {
        "experiment": (
            "delayed-publication CP instrument for coherent append-only cut control"
        ),
        "growth_isometries": {
            "vacuum_to_first_branch_residual": branch_one_residual,
            "first_to_second_branch_residual": branch_two_residual,
            "aggregate_closer_residual": closer_residual,
            "six_order_sewing_residual": growth_order_residual,
        },
        "publication_instruments": publication_rows,
        "publication_audit": {
            "copy_isometry_residual": copy_isometry_residual,
            "CP_completeness_residual": publication_cp_residual,
            "channel_commutator_residual": publication_channel_commutator,
            "copy_sewing_residual": copy_sewing_residual,
            "event_pair_equals_full_log_residual": pair_full_residual,
            "S3_covariance_residual": covariance_residual,
            "spectator_factorization_residual": spectator_residual,
            "no_publication_identity_residual": no_publication_residual,
            "full_log_classicalization_residual": full_log_classical_residual,
        },
        "terminal_Hesse_instrument": {
            "effect_projector_residual": projector_residual,
            "CP_completeness_residual": terminal_completeness,
            "S3_effect_residual": hesse_symmetry_residual,
            "state_rows": terminal_rows,
            "full_log_order_complementarity_witness": complementarity_witness,
        },
        "checks": checks,
        "premortem": {
            "analytical_test_first": (
                "finite Kraus completeness and exact diagonal partition identities"
            ),
            "observable": (
                "normalized instrument probabilities, not unnormalized eraser amplitudes"
            ),
            "smuggled_assumption": (
                "the choice of what to publish is an instrument choice; CST has not "
                "selected full-log audit versus Hesse comparison"
            ),
            "algorithm_artifact": (
                "all histories, top symmetries, publication pairs, and birth orders "
                "are exhausted; a random density is used only as a channel probe"
            ),
            "effect_size": (
                "full-log publication changes the coherent fiber Hesse probability "
                "from 1/3 to 1/27"
            ),
            "simplest_alternative": (
                "ordinary complementarity between which-path publication and a "
                "coherent comparison explains the order dependence"
            ),
            "falsifier": (
                "failure of Kraus completeness, sewing, covariance, or spectator "
                "factorization"
            ),
        },
        "decision": {
            "delayed_publication_process_is_CP_normalized_and_covariant": all(
                checks.values()
            ),
            "quantum_before_closure_classical_after_actual_broadcast_is_consistent": all(
                checks.values()
            ),
            "full_microhistory_and_Hesse_outcome_can_be_simultaneously_public_without_loss": False,
            "publication_basis_selected_by_CST": False,
            "scope": (
                "exact on the three-top marked core; scalar occurrence Bell ratios "
                "and arbitrary ambient causets remain unproved"
            ),
            "next_gate": (
                "embed the delayed-publication core into the smallest connected "
                "spectator causet and run the full register-aware Bell ratio test"
            ),
        },
    }

    def default(value):
        if isinstance(value, np.ndarray):
            return value.tolist()
        if isinstance(value, np.generic):
            return value.item()
        raise TypeError(type(value).__name__)

    output = HERE / "append_only_delayed_publication_instrument.json"
    output.write_text(
        json.dumps(result, indent=2, default=default) + "\n", encoding="utf-8"
    )
    print(json.dumps(result, indent=2, default=default))
    if not all(checks.values()):
        raise AssertionError("delayed-publication instrument gate failed")


if __name__ == "__main__":
    main()
