"""Test the CP instrument derived directly from the one-link CST mark law."""

from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np


HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import joint_geometry_charge_cp as joint  # noqa: E402
import local_kernel_group_scan as growth  # noqa: E402


GROUP = joint.GROUP
ELEMENTS = tuple(tuple(int(value) for value in item)
                 for item in joint.ELEMENTS)
DIM = GROUP.order
TOL = 1.0e-10


def max_abs(value):
    value = np.asarray(value)
    return float(np.max(np.abs(value))) if value.size else 0.0


def raw_mark_amplitudes(charge):
    return np.asarray([
        growth.event_weight(GROUP, (charge,), (0,), (decoration,))
        for decoration in range(DIM)
    ])


def mark_probabilities():
    amplitudes = np.asarray([
        raw_mark_amplitudes(charge) for charge in range(DIM)
    ])
    norms = np.sum(np.abs(amplitudes) ** 2, axis=1)
    probabilities = np.abs(amplitudes) ** 2 / norms[:, None]
    return amplitudes, norms, probabilities


def build_kraus(probabilities):
    kraus = []
    for decoration in range(DIM):
        matrix = np.zeros((DIM, DIM), dtype=complex)
        for charge in range(DIM):
            target = int(GROUP.add[charge, decoration])
            matrix[target, charge] = np.sqrt(probabilities[charge, decoration])
        kraus.append(matrix)
    return tuple(kraus)


def partial_trace_system(state, system_dim, spectator_dim):
    tensor = state.reshape(system_dim, spectator_dim,
                           system_dim, spectator_dim)
    return np.einsum("asat->st", tensor)


def choi_of_kraus(kraus):
    columns = np.column_stack([
        matrix.reshape(-1, order="F") for matrix in kraus
    ])
    return columns @ columns.conj().T, columns


def main():
    raw, normalization, probabilities = mark_probabilities()
    kraus = build_kraus(probabilities)
    identity = np.eye(DIM)
    completeness = max_abs(
        sum(matrix.conj().T @ matrix for matrix in kraus) - identity
    )

    born_residual = 0.0
    update_residual = 0.0
    for charge in range(DIM):
        source = identity[:, charge]
        for decoration, matrix in enumerate(kraus):
            output = matrix @ source
            born_residual = max(
                born_residual,
                abs(float(np.vdot(output, output).real)
                    - probabilities[charge, decoration]),
            )
            if probabilities[charge, decoration] > TOL:
                normalized_output = output / np.linalg.norm(output)
                target = identity[:, int(GROUP.add[charge, decoration])]
                update_residual = max(
                    update_residual, max_abs(normalized_output - target)
                )

    # Spectator test on a fixed entangled system--qubit state.
    rng = np.random.default_rng(20260821)
    seed = (rng.normal(size=(2 * DIM, 2 * DIM))
            + 1j * rng.normal(size=(2 * DIM, 2 * DIM)))
    entangled = seed @ seed.conj().T
    entangled /= np.trace(entangled)
    spectator_identity = np.eye(2)
    evolved = sum(
        np.kron(matrix, spectator_identity) @ entangled
        @ np.kron(matrix, spectator_identity).conj().T
        for matrix in kraus
    )
    spectator_residual = max_abs(
        partial_trace_system(evolved, DIM, 2)
        - partial_trace_system(entangled, DIM, 2)
    )
    spectator_unitary_seed = (rng.normal(size=(2, 2))
                              + 1j * rng.normal(size=(2, 2)))
    spectator_unitary, _r = np.linalg.qr(spectator_unitary_seed)
    local_then_spectator = np.kron(identity, spectator_unitary) @ evolved @ np.kron(
        identity, spectator_unitary
    ).conj().T
    spectator_then_local_input = (
        np.kron(identity, spectator_unitary) @ entangled
        @ np.kron(identity, spectator_unitary).conj().T
    )
    spectator_then_local = sum(
        np.kron(matrix, spectator_identity) @ spectator_then_local_input
        @ np.kron(matrix, spectator_identity).conj().T
        for matrix in kraus
    )
    spectator_commutator = max_abs(
        local_then_spectator - spectator_then_local
    )

    # Two disjoint edge registers must commute exactly.
    disjoint_residual = 0.0
    for first in kraus:
        for second in kraus:
            left = np.kron(first, identity) @ np.kron(identity, second)
            right = np.kron(identity, second) @ np.kron(first, identity)
            disjoint_residual = max(disjoint_residual, max_abs(left - right))

    # The first nontrivial CST covariance square: two incomparable children
    # are born from the same parent.  The raw weights telescope, but local
    # conditional normalization need not.
    raw_path_residual = 0.0
    normalized_amplitude_residual = 0.0
    normalized_probability_residual = 0.0
    worst_witness = None
    for charge in range(DIM):
        for first in range(DIM):
            after_first = int(GROUP.add[charge, first])
            for second in range(DIM):
                after_second = int(GROUP.add[charge, second])
                raw_left = raw[charge, first] * raw[after_first, second]
                raw_right = raw[charge, second] * raw[after_second, first]
                raw_path_residual = max(
                    raw_path_residual, abs(raw_left - raw_right)
                )
                left_amplitude = np.sqrt(
                    probabilities[charge, first]
                    * probabilities[after_first, second]
                )
                right_amplitude = np.sqrt(
                    probabilities[charge, second]
                    * probabilities[after_second, first]
                )
                amplitude_defect = abs(left_amplitude - right_amplitude)
                probability_defect = abs(
                    left_amplitude ** 2 - right_amplitude ** 2
                )
                if amplitude_defect > normalized_amplitude_residual:
                    normalized_amplitude_residual = amplitude_defect
                    worst_witness = {
                        "initial_charge": list(ELEMENTS[charge]),
                        "first_mark": list(ELEMENTS[first]),
                        "second_mark": list(ELEMENTS[second]),
                        "left_amplitude": float(left_amplitude),
                        "right_amplitude": float(right_amplitude),
                        "left_probability": float(left_amplitude ** 2),
                        "right_probability": float(right_amplitude ** 2),
                    }
                normalized_probability_residual = max(
                    normalized_probability_residual, probability_defect
                )

    operator_square_residual = max(
        max_abs(second @ first - first @ second)
        for first in kraus for second in kraus
    )
    # Compare the two blocked public-total CP maps.
    total_choi_residual = 0.0
    for total in range(DIM):
        first_order = []
        second_order = []
        for first in range(DIM):
            second = int(GROUP.add[total, GROUP.neg[first]])
            first_order.append(kraus[second] @ kraus[first])
            second_order.append(kraus[first] @ kraus[second])
        first_choi, _ = choi_of_kraus(first_order)
        second_choi, _ = choi_of_kraus(second_order)
        total_choi_residual = max(
            total_choi_residual, max_abs(first_choi - second_choi)
        )

    channel_choi, coefficient_matrix = choi_of_kraus(kraus)
    choi_rank = int(np.linalg.matrix_rank(channel_choi, tol=TOL))
    kraus_span_rank = int(np.linalg.matrix_rank(coefficient_matrix, tol=TOL))
    probability_rank = int(np.linalg.matrix_rank(probabilities, tol=TOL))
    probability_singular = np.linalg.svd(probabilities, compute_uv=False)
    unital_residual = max_abs(
        sum(matrix @ matrix.conj().T for matrix in kraus) - identity
    )

    square_pass = normalized_amplitude_residual < TOL
    decision = {
        "one_edge_CPTP": bool(completeness < TOL),
        "exact_CST_Born_probabilities": bool(born_residual < TOL),
        "exact_incidence_addition_update": bool(update_residual < TOL),
        "spectator_Bell_locality": bool(max(spectator_residual,
                                             spectator_commutator) < TOL),
        "disjoint_edge_commutation": bool(disjoint_residual < TOL),
        "raw_CST_amplitude_square": bool(raw_path_residual < TOL),
        "normalized_CP_instrument_square": bool(square_pass),
        "public_total_CP_square": bool(total_choi_residual < TOL),
        "phase_extension_gate_reached": bool(square_pass),
        "construction_accepted_for_growth_sewing": bool(
            square_pass and total_choi_residual < TOL
        ),
    }
    result = {
        "experiment": "CST-derived one-link CP instrument and sewing gate",
        "definition": (
            "K_phi|q>=sqrt(P_CST(phi|q))|q+phi> on C^9"
        ),
        "one_edge": {
            "normalization_constants": normalization.tolist(),
            "normalization_range": float(np.max(normalization)
                                         - np.min(normalization)),
            "completeness_residual": completeness,
            "Born_probability_residual": born_residual,
            "conditional_update_residual": update_residual,
            "unital_residual": unital_residual,
        },
        "locality": {
            "spectator_marginal_residual": spectator_residual,
            "spectator_operation_commutator": spectator_commutator,
            "disjoint_edge_commutator": disjoint_residual,
        },
        "shared_parent_covariance_square": {
            "raw_unnormalized_amplitude_residual": raw_path_residual,
            "normalized_path_amplitude_residual": (
                normalized_amplitude_residual
            ),
            "normalized_path_probability_residual": (
                normalized_probability_residual
            ),
            "operator_square_residual": operator_square_residual,
            "public_total_Choi_residual": total_choi_residual,
            "worst_witness": worst_witness,
        },
        "capacity": {
            "system_dimension": DIM,
            "nonselective_channel_Choi_rank": choi_rank,
            "Kraus_span_rank": kraus_span_rank,
            "mark_probability_matrix_rank": probability_rank,
            "mark_probability_singular_values": probability_singular.tolist(),
            "smaller_system_dimension_ruled_out": False,
        },
        "decision": decision,
        "premortem": {
            "analytical_test_first": (
                "the shared-parent two-birth square directly compares raw "
                "telescoping weights with locally normalized Kraus amplitudes"
            ),
            "observable": (
                "fine labeled marks and public-total CP maps are both checked"
            ),
            "new_assumption": (
                "per-support conditional normalization is the tested modeling "
                "choice; it is not attributed to the original CST law"
            ),
            "algorithm": "exact finite enumeration, no sampling",
            "effect_size": "absolute path and Choi defects reported",
            "alternative_explanation": (
                "the raw-amplitude control isolates normalization as the cause"
            ),
            "falsifier": (
                "any nonzero shared-parent path defect rejects growth sewing"
            ),
        },
        "interpretation": (
            "The one-link instrument is automatically CPTP and local.  Its "
            "growth viability is decided by the shared-parent square.  Raw CST "
            "weights obey the square by telescoping; state-dependent local "
            "normalization can destroy it.  Coherent phases are not explored "
            "unless the normalized square passes."
        ),
    }
    output = HERE / "cst_derived_cp_instrument.json"
    output.write_text(json.dumps(result, indent=2), encoding="utf-8")

    print("one-edge completeness/Born/update", completeness,
          born_residual, update_residual)
    print("spectator/disjoint", spectator_residual,
          spectator_commutator, disjoint_residual)
    print("normalization range", result["one_edge"]["normalization_range"])
    print("raw/normalized amplitude square", raw_path_residual,
          normalized_amplitude_residual)
    print("probability/Choi square", normalized_probability_residual,
          total_choi_residual)
    print("capacity ranks", choi_rank, kraus_span_rank, probability_rank)
    print(json.dumps(decision, indent=2))
    print("saved", output)


if __name__ == "__main__":
    main()
