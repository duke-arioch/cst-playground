"""Flat chart-transported orientation read versus boundary-frame freedom.

The conjugate Weyl doublet has exact interchangers between natural birth-order
charts.  A non-invariant offdiagonal effect can be transported with those
interchangers, restoring covariance.  This gate asks the remaining question:
does causal incidence select the initial effect, or only its relative
transport between charts?
"""

from __future__ import annotations

import itertools
import json
import math
import sys
from collections import deque
from pathlib import Path

import numpy as np


HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import coherent_orientation_doublet_gate as doublet_gate  # noqa: E402


GROUP = doublet_gate.GROUP
ELEMENTS = doublet_gate.ELEMENTS
TOL = doublet_gate.TOL
IDENTITY3 = np.eye(3, dtype=complex)
IDENTITY6 = np.eye(6, dtype=complex)


def amplitude(order, labels, operators):
    result = IDENTITY6.copy()
    for event_index in order:
        result = result @ operators[labels[event_index]]
    return result


def chart_transports(labels):
    """Breadth-first transports from the identity order to every chart."""
    size = len(labels)
    base = tuple(range(size))
    transports = {base: IDENTITY6.copy()}
    queue = deque([base])
    revisit_residual = 0.0
    edges = 0
    while queue:
        order = queue.popleft()
        current = transports[order]
        for position in range(size - 1):
            left_event = order[position]
            right_event = order[position + 1]
            left_label = labels[left_event]
            right_label = labels[right_event]
            exchange = doublet_gate.exchange_operator(
                left_label, right_label
            )
            candidate = exchange.conj().T @ current
            swapped = list(order)
            swapped[position], swapped[position + 1] = (
                swapped[position + 1], swapped[position]
            )
            swapped = tuple(swapped)
            edges += 1
            if swapped in transports:
                revisit_residual = max(
                    revisit_residual,
                    float(np.max(np.abs(transports[swapped] - candidate))),
                )
            else:
                transports[swapped] = candidate
                queue.append(swapped)
    return transports, revisit_residual, edges


def orientation_projector(theta):
    vector = np.asarray([1.0, np.exp(1j * theta)], dtype=complex)
    vector /= np.linalg.norm(vector)
    return np.outer(vector, vector.conj())


def chart_family_audit(labels, operators, theta_left=0.0,
                       theta_right=0.0):
    transports, revisit_residual, edges = chart_transports(labels)
    base_order = tuple(range(len(labels)))
    base_amplitude = amplitude(base_order, labels, operators)
    base_effect = np.kron(orientation_projector(theta_left), IDENTITY3)
    state = np.kron(
        orientation_projector(theta_right), IDENTITY3 / 3.0
    )
    base_probability = float(np.trace(
        base_effect @ base_amplitude @ state @ base_amplitude.conj().T
    ).real)

    amplitude_transport_residual = 0.0
    transported_probability_residual = 0.0
    fixed_effect_probability_range = []
    for order, transport in transports.items():
        chart_amplitude = amplitude(order, labels, operators)
        amplitude_transport_residual = max(
            amplitude_transport_residual,
            float(np.max(np.abs(
                chart_amplitude - transport @ base_amplitude
            ))),
        )
        chart_effect = transport @ base_effect @ transport.conj().T
        transported_probability = float(np.trace(
            chart_effect @ chart_amplitude @ state
            @ chart_amplitude.conj().T
        ).real)
        transported_probability_residual = max(
            transported_probability_residual,
            abs(transported_probability - base_probability),
        )
        fixed_effect_probability_range.append(float(np.trace(
            base_effect @ chart_amplitude @ state
            @ chart_amplitude.conj().T
        ).real))
    return {
        "labels": list(labels),
        "elements": [list(ELEMENTS[label]) for label in labels],
        "event_count": len(labels),
        "chart_count": len(transports),
        "directed_adjacent_edges_visited": edges,
        "path_independence_residual": revisit_residual,
        "amplitude_transport_residual": amplitude_transport_residual,
        "transported_probability_residual": (
            transported_probability_residual
        ),
        "fixed_effect_probability_minimum": min(
            fixed_effect_probability_range
        ),
        "fixed_effect_probability_maximum": max(
            fixed_effect_probability_range
        ),
        "fixed_effect_probability_range": (
            max(fixed_effect_probability_range)
            - min(fixed_effect_probability_range)
        ),
    }


def exhaustive_three_event_audit(operators):
    worst = {
        "path_independence_residual": 0.0,
        "amplitude_transport_residual": 0.0,
        "transported_probability_residual": 0.0,
        "fixed_effect_probability_range": 0.0,
    }
    witnesses = {key: None for key in worst}
    cases = 0
    for labels in itertools.product(range(GROUP.order), repeat=3):
        row = chart_family_audit(labels, operators)
        cases += 1
        for key in worst:
            if row[key] > worst[key]:
                worst[key] = row[key]
                witnesses[key] = {
                    "labels": row["labels"],
                    "elements": row["elements"],
                    "value": row[key],
                }
    return {
        "label_triples_checked": cases,
        "charts_per_triple": math.factorial(3),
        "worst_residuals_and_ranges": worst,
        "witnesses": witnesses,
    }


def boundary_frame_family(operators):
    left_effect = np.kron(orientation_projector(0.0), IDENTITY3)
    rows = []
    for theta_right in np.linspace(0.0, 2.0 * math.pi, 13):
        state = np.kron(
            orientation_projector(float(theta_right)), IDENTITY3 / 3.0
        )
        factors = np.asarray([
            np.trace(
                left_effect @ operator @ state @ operator.conj().T
            ).real
            for operator in operators
        ])
        rows.append({
            "relative_boundary_phase": float(theta_right),
            "event_factors": factors.tolist(),
            "line_factor": float(np.mean(factors[[0, 3, 6]])),
            "transverse_factor": float(np.mean(
                factors[[1, 2, 4, 5, 7, 8]]
            )),
        })

    line_values = [row["line_factor"] for row in rows]
    transverse_values = [row["transverse_factor"] for row in rows]

    swap = np.asarray([[0.0, 1.0], [1.0, 0.0]], dtype=complex)
    j_residual = max(
        float(np.max(np.abs(
            swap @ orientation_projector(theta).conj() @ swap
            - orientation_projector(theta)
        )))
        for theta in np.linspace(0.0, 2.0 * math.pi, 101)
    )
    return {
        "phase_samples": rows,
        "line_factor_range": [min(line_values), max(line_values)],
        "transverse_factor_range": [
            min(transverse_values), max(transverse_values)
        ],
        "antiunitary_J_residual_over_phase_circle": j_residual,
        "normalized_J_invariant_positive_orientation_effects": (
            "E(c,theta)=[[1/2,c exp(-i theta)],"
            "[c exp(i theta),1/2]], 0<=c<=1/2"
        ),
        "unselected_real_moduli": 2,
        "pure_boundary_subfamily": (
            "c=1/2 leaves an unselected phase theta in S1"
        ),
    }


def base_chart_change_audit(labels, operators):
    transports, _residual, _edges = chart_transports(labels)
    base = tuple(range(len(labels)))
    original_effect = np.kron(orientation_projector(0.37), IDENTITY3)
    sections = {
        order: transport @ original_effect @ transport.conj().T
        for order, transport in transports.items()
    }
    worst = 0.0
    for new_base, base_transport in transports.items():
        new_base_effect = sections[new_base]
        # The relative transport from new_base to chart is U_chart U_base^dag.
        for chart, chart_transport in transports.items():
            relative = chart_transport @ base_transport.conj().T
            reconstructed = (
                relative @ new_base_effect @ relative.conj().T
            )
            worst = max(worst, float(np.max(np.abs(
                reconstructed - sections[chart]
            ))))
    return {
        "labels": list(labels),
        "charts_used_as_alternative_base": len(transports),
        "same_section_after_base_chart_change_residual": worst,
        "interpretation": (
            "changing chart is gauge once the base effect is transported; changing the base effect itself changes physics"
        ),
    }


def main():
    plus, minus = doublet_gate.weyl_operators()
    operators = doublet_gate.doublet_operators(plus, minus)

    exhaustive = exhaustive_three_event_audit(operators)
    four_event = chart_family_audit((1, 5, 6, 4), operators)
    frame_family = boundary_frame_family(operators)
    base_change = base_chart_change_audit((1, 5, 6), operators)

    previous = json.loads((
        HERE / "coherent_orientation_doublet_gate.json"
    ).read_text(encoding="utf-8"))
    coherence_radius = previous["intrinsic_archive_channel"][
        "orientation_offdiagonal_spectral_radius"
    ]

    worst = exhaustive["worst_residuals_and_ranges"]
    flat = bool(
        worst["path_independence_residual"] < TOL
        and worst["amplitude_transport_residual"] < TOL
        and four_event["path_independence_residual"] < TOL
        and four_event["amplitude_transport_residual"] < TOL
    )
    covariance_repaired = bool(
        worst["transported_probability_residual"] < TOL
        and four_event["transported_probability_residual"] < TOL
    )
    frame_is_unselected = bool(
        frame_family["unselected_real_moduli"] > 0
        and frame_family["line_factor_range"][1]
        - frame_family["line_factor_range"][0] > 0.9
    )
    decision = {
        "incidence_interchanger_defines_flat_chart_connection": flat,
        "transported_offdiagonal_read_restores_order_covariance": (
            covariance_repaired
        ),
        "fixed_offdiagonal_matrix_is_order_covariant": (
            worst["fixed_effect_probability_range"] < TOL
        ),
        "causal_incidence_determines_relative_chart_transport": flat,
        "antiunitary_J_selects_unique_boundary_phase": (
            frame_family["antiunitary_J_residual_over_phase_circle"]
            >= TOL
        ),
        "causal_data_selects_base_effect_or_visibility": False,
        "base_frame_changes_physical_event_weights": frame_is_unselected,
        "intrinsic_channel_selects_nonzero_coherent_fixed_effect": bool(
            abs(coherence_radius - 1.0) < TOL
        ),
        "chart_transported_read_is_derived_bulk_dynamics": False,
        "chart_transported_read_is_consistent_boundary_bundle_data": bool(
            flat and covariance_repaired
        ),
        "minimal_context_dependent_read_repairs_fundamental_selection": False,
        "larger_fusion_multiplicity_or_new_local_update_needed_next": True,
    }
    output = {
        "experiment": "flat chart-transported coherent orientation read",
        "chart_groupoid": (
            "objects are natural orders of the same incomparable births; adjacent swaps carry the certified orientation interchanger"
        ),
        "transport_rule": (
            "A_chart=U_chart A_base, E_chart=U_chart E_base U_chart^dagger"
        ),
        "exhaustive_three_event_audit": exhaustive,
        "four_event_representative": four_event,
        "base_chart_change_audit": base_change,
        "boundary_frame_family": frame_family,
        "intrinsic_orientation_coherence_radius": coherence_radius,
        "classification": {
            "relative_transport": (
                "uniquely fixed by incidence labels and the bicharacter interchanger"
            ),
            "parallel_sections": (
                "isomorphic to the effect fibre at any one chart because the connection is flat"
            ),
            "chart_independent_J_invariant_effect": (
                "scalar orientation identity; all coherent sections require a chosen base effect"
            ),
            "physical_status": (
                "a valid covariant boundary frame/section, not a locally selected growth law"
            ),
        },
        "decision": decision,
        "scope": {
            "closed": (
                "derivation of a unique coherent read from incidence transport alone"
            ),
            "not_closed": [
                "postulating the coherent section as cosmological boundary data",
                "a larger fusion multiplicity whose invariant algebra contains coherence",
                "a local context-dependent update that dynamically sources the orientation phase",
            ],
        },
        "premortem": {
            "1_analytical_test_first": {
                "status": "CLEAN",
                "note": "flatness, section transport and the invariant-effect space are finite exact tests",
            },
            "2_observable_well_defined": {
                "status": "CLEAN",
                "note": "the effect is transported with chart changes and probabilities are compared only after that transport",
            },
            "3_smuggled_assumptions": {
                "status": "CLEAN",
                "note": "the freely chosen base effect is explicitly classified as boundary data",
            },
            "4_physical_vs_artifact": {
                "status": "CLEAN",
                "note": "all six charts for all 729 label triples and a 24-chart four-event case are audited",
            },
            "5_effect_size": {
                "status": "CLEAN",
                "note": "transport residuals and the full boundary-induced probability range are reported",
            },
            "6_simplest_alternative": {
                "status": "CLEAN",
                "note": "base-chart gauge freedom is separated from changing the physical base effect",
            },
            "7_falsifiability": {
                "status": "CLEAN",
                "note": "a unique J- and channel-selected coherent base effect would overturn the boundary-data verdict",
            },
        },
    }
    path = HERE / "chart_transported_orientation_read_gate.json"
    path.write_text(json.dumps(output, indent=2), encoding="utf-8")

    print("three-event", exhaustive)
    print("four-event", four_event)
    print("base change", base_change)
    print("frame", frame_family)
    print(json.dumps(decision, indent=2))
    print("saved", path)


if __name__ == "__main__":
    main()
