"""Identity-boundary harmonic dynamics gate for decorated CST.

Uniform projective contraction failed, but the distinguished terminal boundary
condition h_N=1 could still select a convergent Doob-transformed growth law.
This script computes that sequence exactly through horizon five on the existing
Z3 x Z3 decorated growth graph and tests what it can and cannot select.

The phase capability audit is analytical: a positive diagonal harmonic metric
can pin branch magnitudes, but every relative coherent-erasure phase has the
same spectrum, entropy, diagonal action, and metric-adjoint status.
"""

from __future__ import annotations

import json
import math
from pathlib import Path

import numpy as np

import global_event_completeness_gate as global_gate
import harmonic_projective_contraction_gate as contraction
import joint_geometry_charge_cp as joint
import local_kernel_group_scan as growth


HERE = Path(__file__).resolve().parent
GROUP = joint.GROUP
TOL = 1e-12


def entropy(probabilities):
    values = np.asarray(probabilities, dtype=float)
    values = values[values > 0]
    return float(-np.sum(values * np.log(values)))


def total_variation(left, right):
    return float(0.5 * np.sum(np.abs(np.asarray(left) - np.asarray(right))))


def hilbert_distance(left, right):
    ratios = np.log(np.asarray(left, dtype=float) / np.asarray(right, dtype=float))
    return float(np.max(ratios) - np.min(ratios))


def serial_state(state):
    mask, charges = state
    return {"mask": int(mask), "charges": [int(value) for value in charges]}


def root_doob_distribution(root, stage2_states, h2):
    child_index = {state: index for index, state in enumerate(stage2_states)}
    rows = []
    numerators = []
    for ideal, maxima, decorations, weight in global_gate.events(root):
        child = global_gate.child_state(root, ideal, maxima, decorations)
        numerator = abs(weight) ** 2 * h2[child_index[child]]
        numerators.append(float(numerator))
        rows.append(
            {
                "ideal": int(ideal),
                "maxima": [int(value) for value in maxima],
                "decorations": [int(value) for value in decorations],
                "child": serial_state(child),
                "raw_strength": float(abs(weight) ** 2),
            }
        )
    normalization = sum(numerators)
    probabilities = np.asarray(numerators, dtype=float) / normalization
    for row, probability in zip(rows, probabilities):
        row["probability"] = float(probability)
    return rows, probabilities, float(normalization)


def main():
    states, _amplitude_transfers, raw_event_counts = growth.build_growth(GROUP, 4)
    probability_transfers = {
        stage: contraction.transition_matrix(states, stage) for stage in (1, 2, 3)
    }

    # h_n^(N) is the positive future-completion partition function pulled back
    # from the identity terminal vector at horizon N.
    harmonic = {}
    for horizon in (2, 3, 4):
        rows = {horizon: np.ones(len(states[horizon]), dtype=float)}
        for stage in range(horizon - 1, 0, -1):
            rows[stage] = probability_transfers[stage] @ rows[stage + 1]
        harmonic[horizon] = rows

    stage4_strength = np.asarray(
        [global_gate.event_strength(state) for state in states[4]], dtype=float
    )
    rows5 = {5: None, 4: stage4_strength}
    for stage in (3, 2, 1):
        rows5[stage] = probability_transfers[stage] @ rows5[stage + 1]
    harmonic[5] = rows5

    root = states[1][0]
    horizon_rows = []
    distributions = {}
    stage2_metrics = {}
    for horizon in (2, 3, 4, 5):
        events, probabilities, root_partition = root_doob_distribution(
            root, states[2], harmonic[horizon][2]
        )
        distributions[horizon] = probabilities
        h2 = np.asarray(harmonic[horizon][2], dtype=float)
        stage2_metrics[horizon] = h2
        unlinked = sum(
            row["probability"] for row in events if row["ideal"] == 0
        )
        linked = 1.0 - unlinked
        neutral_linked = sum(
            row["probability"]
            for row in events
            if row["ideal"] != 0 and row["decorations"] == [0]
        )
        nonneutral_linked = linked - neutral_linked
        horizon_rows.append(
            {
                "horizon": horizon,
                "root_partition": root_partition,
                "event_probabilities": events,
                "unlinked_probability": float(unlinked),
                "linked_probability": float(linked),
                "neutral_linked_probability": float(neutral_linked),
                "nonneutral_linked_probability": float(nonneutral_linked),
                "event_entropy_nats": entropy(probabilities),
                "stage2_metric_minimum": float(np.min(h2)),
                "stage2_metric_maximum": float(np.max(h2)),
                "stage2_metric_condition": float(np.max(h2) / np.min(h2)),
            }
        )

    successive = []
    for left, right in zip((2, 3, 4), (3, 4, 5)):
        successive.append(
            {
                "left_horizon": left,
                "right_horizon": right,
                "root_distribution_TV": total_variation(
                    distributions[left], distributions[right]
                ),
                "stage2_metric_Hilbert_distance": hilbert_distance(
                    stage2_metrics[left], stage2_metrics[right]
                ),
            }
        )

    neutral_sequence = [row["neutral_linked_probability"] for row in horizon_rows]
    linked_sequence = [row["linked_probability"] for row in horizon_rows]
    tv_sequence = [row["root_distribution_TV"] for row in successive]
    hilbert_sequence = [row["stage2_metric_Hilbert_distance"] for row in successive]

    # Phase-capability theorem.  Any positive diagonal metric/density has the
    # same expectation against the three equal-magnitude F3 eraser effects.
    # Their spectra and entropies are identical, so neither consistency nor a
    # diagonal entropic action can select the relative phase.
    representative_probabilities = np.asarray(
        [horizon_rows[-1]["unlinked_probability"], horizon_rows[-1]["linked_probability"]],
        dtype=float,
    )
    representative_density = np.diag(representative_probabilities)
    eraser_rows = []
    for k in range(3):
        phase = np.exp(2j * np.pi * k / 3)
        row = np.asarray([[1, np.conjugate(phase)]], dtype=complex) / math.sqrt(2)
        effect = row.conj().T @ row
        eigenvalues = np.linalg.eigvalsh(effect)
        eraser_rows.append(
            {
                "k": k,
                "phase": [float(phase.real), float(phase.imag)],
                "metric_coisometry_residual": float(
                    np.max(abs(row @ row.conj().T - np.ones((1, 1))))
                ),
                "effect_eigenvalues": [float(value) for value in eigenvalues],
                "diagonal_density_probability": float(
                    np.trace(effect @ representative_density).real
                ),
                "effect_entropy_nats": entropy(eigenvalues),
            }
        )

    phase_probabilities = [row["diagonal_density_probability"] for row in eraser_rows]
    phase_entropies = [row["effect_entropy_nats"] for row in eraser_rows]

    root_distribution_moves_with_horizon = max(
        total_variation(distributions[2], distributions[horizon])
        for horizon in (3, 4, 5)
    ) > TOL
    finite_sequence_converged = bool(
        tv_sequence[-1] < 1e-6 and hilbert_sequence[-1] < 1e-6
    )
    finite_trend_toward_unlinked = bool(
        all(right > left for left, right in zip(
            [row["unlinked_probability"] for row in horizon_rows],
            [row["unlinked_probability"] for row in horizon_rows][1:],
        ))
    )

    result = {
        "experiment": "identity-boundary harmonic dynamics and phase-selection capability",
        "group": GROUP.name,
        "reachable_state_counts": {
            str(stage): len(states[stage]) for stage in range(1, 5)
        },
        "raw_event_counts": {str(stage): int(count) for stage, count in raw_event_counts.items()},
        "stage4_identity_pullback": {
            "states": len(states[4]),
            "minimum_event_strength": float(np.min(stage4_strength)),
            "maximum_event_strength": float(np.max(stage4_strength)),
            "all_positive": bool(np.all(stage4_strength > 0)),
        },
        "identity_boundary_horizons": horizon_rows,
        "successive_horizon_change": successive,
        "finite_trend": {
            "neutral_linked_sequence": neutral_sequence,
            "total_linked_sequence": linked_sequence,
            "root_TV_sequence": tv_sequence,
            "stage2_Hilbert_sequence": hilbert_sequence,
            "root_distribution_changes_with_horizon": root_distribution_moves_with_horizon,
            "finite_horizon_convergence_threshold_met": finite_sequence_converged,
            "unlinked_probability_strictly_increases": finite_trend_toward_unlinked,
        },
        "phase_capability_audit": {
            "representative_horizon": 5,
            "representative_diagonal_geometry_probabilities": representative_probabilities.tolist(),
            "eraser_rows": eraser_rows,
            "probability_range_over_phases": float(max(phase_probabilities) - min(phase_probabilities)),
            "entropy_range_over_phases": float(max(phase_entropies) - min(phase_entropies)),
            "positive_diagonal_metric_selects_relative_phase": False,
            "diagonal_entropic_action_selects_relative_phase": False,
            "required_selector": "an off-diagonal geometry-comparison operator or a physical boundary effect",
        },
        "decision": {
            "identity_boundary_defines_each_finite_horizon_law": True,
            "identity_boundary_is_parameter_free": True,
            "identity_boundary_already_converged_by_horizon5": finite_sequence_converged,
            "finite_data_points_toward_unlinked_entropy_dominance": finite_trend_toward_unlinked,
            "identity_boundary_selects_cross_geometry_phase": False,
            "consistency_pinning_of_positive_metrics_can_create_geometry_interference": False,
            "diagonal_entropic_action_can_create_geometry_interference": False,
            "verdict": (
                "The identity future condition supplies a canonical positive Doob law at every "
                "finite horizon, but the law is still moving at horizon five and the observed "
                "trend favors unlinked growth rather than a nontrivial fixed decorated phase. "
                "More fundamentally, every such positive diagonal metric is exactly blind to "
                "the relative boundary-erasure phase. Consistency pinning or a phase-blind "
                "entropic action can select branch magnitudes, not cross-geometry coherence."
            ),
            "next_target": (
                "derive an off-diagonal local geometry-comparison operator before any entropic "
                "optimization; otherwise the action only chooses a classical Doob transform"
            ),
        },
        "premortem": {
            "analytical_test_first": "CLEAN: phase blindness follows from diagonal density algebra before the finite pullback.",
            "observable_well_defined": "CLEAN: Doob birth probabilities and Hilbert projective distances are basis-independent positive diagnostics.",
            "smuggled_assumption": "CLEAN: the terminal vector is exactly the distinguished identity condition; no fitted boundary density is used.",
            "algorithm_artifact": "CLEAN: canonical decorated states and complete raw birth sums are used through horizon five.",
            "effect_size": "CLEAN: exact finite changes and zero phase sensitivity are reported.",
            "simplest_alternative": "SURVIVES: completion entropy increasingly favors the unlinked birth.",
            "falsifiability": "CLEAN: stabilization to a nontrivial law or phase sensitivity of a derived off-diagonal action would reverse the respective verdicts.",
        },
    }

    # Hard gates.
    assert len(states[1]) == 1 and len(states[2]) == 10
    assert np.all(stage4_strength > 0)
    assert all(abs(sum(row["probability"] for row in horizon["event_probabilities"]) - 1) < TOL for horizon in horizon_rows)
    assert all(row["metric_coisometry_residual"] < TOL for row in eraser_rows)
    assert max(phase_probabilities) - min(phase_probabilities) < TOL
    assert max(phase_entropies) - min(phase_entropies) < TOL

    output = HERE / "identity_boundary_dynamics_gate.json"
    output.write_text(json.dumps(result, indent=2), encoding="utf-8")
    print("IDENTITY-BOUNDARY DYNAMICS GATE")
    print("states:", result["reachable_state_counts"])
    print("neutral linked:", neutral_sequence)
    print("total linked:", linked_sequence)
    print("successive root TV:", tv_sequence)
    print("successive stage2 Hilbert:", hilbert_sequence)
    print("converged by horizon 5:", finite_sequence_converged)
    print("phase probability range:", result["phase_capability_audit"]["probability_range_over_phases"])
    print(output)


if __name__ == "__main__":
    main()
