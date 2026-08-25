"""Growth-state preparation gate for the m=p=3 append-only Hesse quotient.

Two top births append coherent cut records in K=F3^2.  A third top reads only
their aggregate public cut incidence and appends its inverse, closing the
three-top ledger.  The test compares coherent quantum control with copies of
the intermediate incidence placed in durable orthogonal snapshot registers.

The terminal comparison is the already-derived alternating fold followed by
the Hesse coisometry.  The script does not feed that comparison back into
growth probabilities.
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
)


TOL = 1.0e-10


def trace_real(matrix):
    return float(np.real_if_close(np.trace(matrix)))


def dephase_by_labels(density, archive_labels):
    labels = np.empty(len(archive_labels), dtype=object)
    labels[:] = archive_labels
    mask = np.equal.outer(labels, labels)
    return density * mask


def archive_label(history, order, mode):
    first = history[order[0]]
    second = history[order[1]]
    boundary_one = first
    boundary_two = add(first, second)
    if mode == "none" or mode == "final_only":
        return (0,)
    if mode == "stage1_snapshot":
        return boundary_one
    if mode == "stage2_snapshot":
        return boundary_two
    if mode == "both_snapshots":
        return boundary_one + boundary_two
    if mode == "full_event_broadcast":
        return tuple(value for entry in history for value in entry)
    raise ValueError(mode)


def fiber_coherence(density, quotient_labels):
    total = 0.0
    for first, label_first in enumerate(quotient_labels):
        for second, label_second in enumerate(quotient_labels):
            if first != second and label_first == label_second:
                total += abs(density[first, second])
    # A uniform pure state has 9 fibers, each with 9*8 ordered off-diagonals,
    # all of magnitude 1/81, hence total 8.
    return float(total / 8.0)


def quotient_coherence(density, fold):
    folded = fold @ density @ fold.conj().T
    success = trace_real(folded)
    if success < TOL:
        return success, 0.0, folded
    conditional = folded / success
    off_diagonal = conditional - np.diag(np.diag(conditional))
    normalized_l1 = float(np.sum(np.abs(off_diagonal)) / 8.0)
    return success, normalized_l1, conditional


def state_metrics(density, fold, terminal_effect, quotient_labels):
    fold_success, quotient_l1, quotient_state = quotient_coherence(density, fold)
    terminal_probability = trace_real(terminal_effect @ density)
    diagonal_probability = float(np.real(np.sum(
        np.diag(terminal_effect) * np.diag(density)
    )))
    purity = trace_real(density @ density)
    return {
        "purity": purity,
        "fiber_coherence": fiber_coherence(density, quotient_labels),
        "fold_success_probability": fold_success,
        "conditional_quotient_l1_coherence": quotient_l1,
        "terminal_Hesse_probability": terminal_probability,
        "diagonal_classical_baseline": diagonal_probability,
        "terminal_interference": terminal_probability - diagonal_probability,
        "conditional_quotient_purity": (
            trace_real(quotient_state @ quotient_state)
            if fold_success >= TOL else 0.0
        ),
    }


def coherent_closing_state(histories, order, character=(0, 0)):
    """Two uniform appends followed by aggregate-controlled closure."""
    history_index = {history: index for index, history in enumerate(histories)}
    omega = np.exp(2j * np.pi / MOD)
    state = np.zeros(len(histories), dtype=complex)
    decomposition_table = {}
    for first in itertools.product(range(MOD), repeat=2):
        for second in itertools.product(range(MOD), repeat=2):
            boundary = add(first, second)
            closing = negate(boundary)
            entries = [None, None, None]
            entries[order[0]] = first
            entries[order[1]] = second
            entries[order[2]] = closing
            history = tuple(entries)
            # Each branching append contributes 1/3.  A common translation
            # character on all three appends cancels on the closed ledger.
            exponent = sum(
                character[0] * entry[0] + character[1] * entry[1]
                for entry in history
            ) % MOD
            state[history_index[history]] += omega ** exponent / 9.0
            decomposition_table.setdefault(boundary, set()).add(closing)
    return state, decomposition_table


def main():
    labels, _states, comparison, _parity = hesse_frame()
    histories = closed_histories(labels)
    fold, quotient_labels = quotient_fold(histories, labels)
    terminal_quotient = comparison @ fold
    terminal_effect = terminal_quotient.conj().T @ terminal_quotient

    orders = tuple(itertools.permutations(range(3)))
    coherent_states = []
    decomposition_independence = True
    closing_incidence_residual = 0
    for order in orders:
        state, table = coherent_closing_state(histories, order)
        coherent_states.append(state)
        decomposition_independence &= all(len(values) == 1 for values in table.values())
        for history in histories:
            closing_incidence_residual = max(
                closing_incidence_residual,
                max(add(add(history[0], history[1]), history[2])),
            )
    reference_state = coherent_states[0]
    order_residual = max(
        float(np.max(np.abs(state - reference_state)))
        for state in coherent_states
    )
    normalization_residual = max(
        abs(float(np.vdot(state, state).real) - 1.0)
        for state in coherent_states
    )

    # All nine common translation-character phase conventions cancel because
    # every retained history has total cut incidence zero.
    character_residual = 0.0
    for character in labels:
        state, _table = coherent_closing_state(histories, orders[0], character)
        character_residual = max(
            character_residual,
            float(np.max(np.abs(state - reference_state))),
        )

    coherent_density = np.outer(reference_state, reference_state.conj())
    modes = (
        "none",
        "final_only",
        "stage1_snapshot",
        "stage2_snapshot",
        "both_snapshots",
        "full_event_broadcast",
    )
    model_rows = []
    order_metric_residual = 0.0
    for mode in modes:
        rows_for_mode = []
        for order in orders:
            archive_labels = [
                archive_label(history, order, mode) for history in histories
            ]
            density = dephase_by_labels(coherent_density, archive_labels)
            metrics = state_metrics(
                density, fold, terminal_effect, quotient_labels
            )
            rows_for_mode.append((metrics, len(set(archive_labels))))
        reference_metrics, archive_count = rows_for_mode[0]
        for metrics, _count in rows_for_mode[1:]:
            order_metric_residual = max(
                order_metric_residual,
                max(abs(metrics[key] - reference_metrics[key])
                    for key in reference_metrics),
            )
        model_rows.append({
            "model": mode,
            "durable_archive_value_count": archive_count,
            **reference_metrics,
        })

    model_by_name = {row["model"]: row for row in model_rows}

    # One copied intermediate aggregate already separates all nine diagonal
    # translates within every quotient fiber.
    snapshot_separation_failures = 0
    for order in orders:
        for history, quotient_label in zip(histories, quotient_labels):
            for translation in labels[1:]:
                translated = tuple(add(entry, translation) for entry in history)
                translated_index = histories.index(translated)
                if quotient_labels[translated_index] != quotient_label:
                    snapshot_separation_failures += 1
                    continue
                for mode in ("stage1_snapshot", "stage2_snapshot"):
                    if archive_label(history, order, mode) == archive_label(
                        translated, order, mode
                    ):
                        snapshot_separation_failures += 1

    # Calibration: normalized coherent fiber states pull the terminal effect
    # back to the original Hesse effect and retain its Bargmann phase.
    fiber_isometry = fold.conj().T
    pulled_effect = fiber_isometry.conj().T @ terminal_effect @ fiber_isometry
    hesse_effect = comparison.conj().T @ comparison
    fiber_effect_residual = float(np.max(np.abs(pulled_effect - hesse_effect)))
    label_index = {label: index for index, label in enumerate(labels)}
    chosen = ((0, 0), (1, 0), (0, 1))
    indices = [label_index[label] for label in chosen]
    bargmann = (
        pulled_effect[indices[0], indices[1]]
        * pulled_effect[indices[1], indices[2]]
        * pulled_effect[indices[2], indices[0]]
    )

    # The controlled closer is a permutation/isometry from the 81 two-append
    # records to the 81 closed histories.  Its control is the aggregate cut
    # boundary, not the decomposition into earlier top records.
    two_append_inputs = tuple(itertools.product(labels, labels))
    closing_outputs = [
        (first, second, negate(add(first, second)))
        for first, second in two_append_inputs
    ]
    closing_isometry = len(set(closing_outputs)) == len(two_append_inputs)

    checks = {
        "aggregate_controlled_closer_is_isometry": closing_isometry,
        "closer_depends_only_on_register_aware_aggregate": decomposition_independence,
        "all_outputs_have_zero_final_incidence": closing_incidence_residual == 0,
        "all_six_birth_orders_prepare_same_state": order_residual < TOL,
        "all_order_states_are_normalized": normalization_residual < TOL,
        "all_nine_common_character_gauges_cancel": character_residual < TOL,
        "coherent_control_prepares_maximal_fiber_coherence": abs(
            model_by_name["none"]["fiber_coherence"] - 1.0
        ) < TOL,
        "final_only_publication_preserves_coherence": abs(
            model_by_name["final_only"]["fiber_coherence"] - 1.0
        ) < TOL,
        "one_intermediate_snapshot_kills_fiber_coherence": (
            model_by_name["stage1_snapshot"]["fiber_coherence"] < TOL
            and model_by_name["stage2_snapshot"]["fiber_coherence"] < TOL
            and snapshot_separation_failures == 0
        ),
        "full_public_broadcast_reduces_to_classical_mixture": (
            abs(model_by_name["full_event_broadcast"]["purity"]
                - 1.0 / 81.0) < TOL
            and model_by_name["full_event_broadcast"]["fiber_coherence"] < TOL
            and abs(model_by_name["full_event_broadcast"][
                "terminal_interference"
            ]) < TOL
        ),
        "publication_diagnostics_are_birth_order_independent": (
            order_metric_residual < TOL
        ),
        "coherent_state_has_operational_Hesse_interference": abs(
            model_by_name["none"]["terminal_interference"]
        ) > 1.0e-3,
        "fiber_calibration_retains_Hesse_pi_over_3_phase": (
            fiber_effect_residual < TOL
            and abs(float(np.angle(bargmann)) - np.pi / 3.0) < TOL
        ),
    }

    result = {
        "experiment": (
            "local growth-state preparation versus durable-publication decoherence "
            "on the m=p=3 append-only Hesse quotient"
        ),
        "local_kernel": {
            "first_two_births": "coherent Haar/character appends on F3^2",
            "third_birth": "append the inverse of the aggregate cut incidence",
            "aggregate_decomposition_independent": decomposition_independence,
            "closing_map_isometry": closing_isometry,
            "final_incidence_residual": closing_incidence_residual,
            "birth_order_residual": order_residual,
            "normalization_residual": normalization_residual,
            "common_character_gauge_residual": character_residual,
            "scope": (
                "register-aware locality on this marked closing core; not a full "
                "arbitrary-causet Bell-causality theorem"
            ),
        },
        "publication_models": model_rows,
        "snapshot_audit": {
            "diagonal_translate_separation_failures": snapshot_separation_failures,
            "meaning": (
                "one orthogonal copy of either intermediate aggregate distinguishes "
                "every common-mode translate inside a quotient fiber"
            ),
        },
        "terminal_calibration": {
            "fiber_effect_residual": fiber_effect_residual,
            "Bargmann_phase": float(np.angle(bargmann)),
            "Bargmann_magnitude": float(abs(bargmann)),
        },
        "checks": checks,
        "premortem": {
            "analytical_test_first": (
                "81-state density matrices and exact archive equivalence relations"
            ),
            "observable": (
                "within-fiber off-diagonal norm and probability shift of the fixed "
                "S3-invariant terminal Hesse effect"
            ),
            "smuggled_assumption": (
                "coherent control and orthogonal publication are tested separately; "
                "neither is claimed to follow from bare CST"
            ),
            "algorithm_artifact": (
                "all histories, birth orders, character gauges, and snapshot positions "
                "are exhausted"
            ),
            "effect_size": (
                "coherent interference is exactly -1/27 for the symmetric state; "
                "full broadcast gives zero"
            ),
            "simplest_alternative": (
                "ordinary which-path information in the intermediate incidence archive "
                "fully explains the loss"
            ),
            "falsifier": (
                "a public intermediate snapshot that fails to distinguish diagonal "
                "translates, or a coherent local closer that fails order covariance"
            ),
        },
        "decision": {
            "local_register_aware_growth_can_prepare_required_fiber_coherence": all(
                checks.values()
            ),
            "classically_public_intermediate_incidence_is_compatible_with_that_coherence": False,
            "required_refinement": (
                "unresolved cut incidence may be quantum-controlled; one partial "
                "snapshot reduces fold success but retains quotient coherence, while "
                "a history-complete public archive makes the terminal read classical"
            ),
            "Hesse_fiducial_selected_by_growth": False,
            "next_gate": (
                "formulate and test a delayed-publication instrument: quantum cut "
                "control before closure, classical broadcast after closure, with "
                "register-aware Bell locality and CP normalization"
            ),
        },
    }

    def default(value):
        if isinstance(value, np.ndarray):
            return value.tolist()
        if isinstance(value, np.generic):
            return value.item()
        raise TypeError(type(value).__name__)

    output = HERE / "append_only_triple_growth_state_gate.json"
    output.write_text(
        json.dumps(result, indent=2, default=default) + "\n", encoding="utf-8"
    )
    print(json.dumps(result, indent=2, default=default))
    if not all(checks.values()):
        raise AssertionError("triple growth-state gate failed")


if __name__ == "__main__":
    main()
