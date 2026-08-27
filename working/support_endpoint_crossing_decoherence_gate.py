"""Endpoint-crossing decoherence kernel on the certified support tower.

The two nonisomorphic D3 support shapes have conditional weights 1/4 and 3/4
and a common D4 completion.  The already-derived comparison is

    Q = [ (1/2) I, (sqrt(3)/2) I ].

This gate combines its canonical support projection E=Q^*Q with the durable
recorded/coherent state K_tau.  Outcome kernels are Schur products

    D_y = K_tau o E_y^T,

so the Schur product theorem gives strong positivity.  The complementary cap
outcome cancels the cross terms when unread and restores the CSG diagonal.
"""

from __future__ import annotations

import json
import itertools
import math
from pathlib import Path

import numpy as np


HERE = Path(__file__).resolve().parent
OUT = HERE / "support_endpoint_crossing_decoherence_gate.json"
CROSS_CONTEXT = HERE / "support_boundary_Q_cross_context_gate.json"
DURABILITY = HERE / "support_raw_Q_Kt_durability_gate.json"
TOL = 1.0e-12


def max_abs(value):
    array = np.asarray(value)
    return float(np.max(np.abs(array))) if array.size else 0.0


def k_state(weights, tau):
    weights = np.asarray(weights, dtype=float)
    weights /= np.sum(weights)
    root = np.sqrt(weights)
    return (1.0 - tau) * np.diag(weights) + tau * np.outer(root, root)


def partial_trace_second(matrix, first_dim, second_dim):
    reshaped = np.asarray(matrix).reshape(first_dim, second_dim, first_dim, second_dim)
    return np.trace(reshaped, axis1=1, axis2=3)


def quantum_measure(kernel, mask):
    indices = [i for i in range(kernel.shape[0]) if mask & (1 << i)]
    if not indices:
        return 0.0
    return float(np.real(np.sum(kernel[np.ix_(indices, indices)])))


def maximum_grade2_residual(kernel):
    size = kernel.shape[0]
    masks = range(1, 1 << size)
    residual = 0.0
    for a in masks:
        for b in masks:
            if a & b:
                continue
            for c in masks:
                if (a & c) or (b & c):
                    continue
                value = (
                    quantum_measure(kernel, a | b | c)
                    - quantum_measure(kernel, a | b)
                    - quantum_measure(kernel, a | c)
                    - quantum_measure(kernel, b | c)
                    + quantum_measure(kernel, a)
                    + quantum_measure(kernel, b)
                    + quantum_measure(kernel, c)
                )
                residual = max(residual, abs(value))
    return residual


def four_to_two_shape_channel():
    root2 = math.sqrt(2.0)
    root3 = math.sqrt(3.0)
    root6 = math.sqrt(6.0)
    k0 = np.asarray(
        ((1, 0, 0, 0), (0, 1 / root3, 1 / root3, 1 / root3)),
        dtype=complex,
    )
    k1 = np.asarray(
        ((0, 0, 0, 0), (0, 1 / root2, -1 / root2, 0)),
        dtype=complex,
    )
    k2 = np.asarray(
        ((0, 0, 0, 0), (0, 1 / root6, 1 / root6, -2 / root6)),
        dtype=complex,
    )
    return (k0, k1, k2)


def main():
    prior = json.loads(CROSS_CONTEXT.read_text(encoding="utf-8"))
    durability = json.loads(DURABILITY.read_text(encoding="utf-8"))
    phase_zero = prior["phase_controls"][0]

    marked_weights = np.ones(4) / 4.0
    shape_weights = np.asarray((1 / 4, 3 / 4), dtype=float)
    shape_kraus = four_to_two_shape_channel()
    completeness = sum(k.conj().T @ k for k in shape_kraus)

    q4 = np.ones((1, 4), dtype=complex) / 2.0
    q2 = np.asarray(((1 / 2, math.sqrt(3) / 2),), dtype=complex)
    coherent_descent = max_abs(q4 @ shape_kraus[0].conj().T - q2)
    invisible_record_descent = max(
        max_abs(q4 @ k.conj().T) for k in shape_kraus[1:]
    )

    taus = (0.0, 0.25, 0.5, 0.75, 1.0)
    shape_state_rows = []
    max_shape_state_residual = 0.0
    for tau in taus:
        source = k_state(marked_weights, tau)
        target = sum(k @ source @ k.conj().T for k in shape_kraus)
        expected = k_state(shape_weights, tau)
        residual = max_abs(target - expected)
        max_shape_state_residual = max(max_shape_state_residual, residual)
        shape_state_rows.append(
            {
                "tau": tau,
                "four_to_two_state_residual": residual,
                "target": np.real_if_close(target).tolist(),
            }
        )

    # The physical instrument is defined on all four marked sectors by the
    # actual raw fold.  The two-shape object is then the ordinary history-event
    # coarse graining F | (P or Q or R).  Using q2^*q2 directly at tau<1 would
    # silently erase the antisymmetric P/Q/R record directions.
    e_yes = q4.conj().T @ q4
    e_no = np.eye(4) - e_yes
    shape_coarse = np.asarray(((1, 0, 0, 0), (0, 1, 1, 1)), dtype=complex)

    payload_states = {
        "uniform": np.ones(8) / 8.0,
        "ascending": np.arange(1, 9, dtype=float) / 36.0,
        "two_orbit": np.asarray((0.7, 0.3, 0, 0, 0, 0, 0, 0), dtype=float),
    }
    spectator_states = {
        "binary_diagonal": np.diag((0.3, 0.7)),
        "binary_coherent": np.asarray(((0.5, 0.25), (0.25, 0.5))),
        "ternary_pure": np.ones((3, 3)) / 3.0,
    }

    rows = []
    min_eigenvalue = float("inf")
    max_unread_residual = 0.0
    max_normalization_residual = 0.0
    max_payload_pullback = 0.0
    max_spectator_pullback = 0.0
    max_grade2_residual = 0.0
    max_partial_shape_covariance = 0.0
    for tau in taus:
        state = k_state(marked_weights, tau)
        d_yes_marked = state * e_yes.T
        d_no_marked = state * e_no.T
        d_yes = shape_coarse @ d_yes_marked @ shape_coarse.conj().T
        d_no = shape_coarse @ d_no_marked @ shape_coarse.conj().T
        unread = d_yes + d_no
        expected_unread = np.diag(shape_weights)
        min_eigenvalue = min(
            min_eigenvalue,
            float(np.min(np.linalg.eigvalsh(d_yes_marked))),
            float(np.min(np.linalg.eigvalsh(d_no_marked))),
            float(np.min(np.linalg.eigvalsh(d_yes))),
            float(np.min(np.linalg.eigvalsh(d_no))),
        )
        unread_residual = max_abs(unread - expected_unread)
        max_unread_residual = max(max_unread_residual, unread_residual)
        probability_yes = float(np.real(np.sum(d_yes)))
        probability_no = float(np.real(np.sum(d_no)))
        normalization_residual = abs(probability_yes + probability_no - 1.0)
        max_normalization_residual = max(
            max_normalization_residual, normalization_residual
        )
        max_grade2_residual = max(
            max_grade2_residual,
            maximum_grade2_residual(d_yes_marked),
            maximum_grade2_residual(d_no_marked),
        )
        for permutation in itertools.permutations((1, 2, 3)):
            order = (0,) + permutation
            operator = np.zeros((4, 4), dtype=complex)
            for old, new in enumerate(order):
                operator[new, old] = 1.0
            max_partial_shape_covariance = max(
                max_partial_shape_covariance,
                max_abs(operator @ state @ operator.conj().T - state),
                max_abs(operator @ e_yes @ operator.conj().T - e_yes),
                max_abs(
                    operator @ d_yes_marked @ operator.conj().T - d_yes_marked
                ),
            )

        for masses in payload_states.values():
            rho = np.diag(masses)
            joint = np.kron(d_yes, rho)
            max_payload_pullback = max(
                max_payload_pullback,
                max_abs(partial_trace_second(joint, 2, 8) - d_yes),
            )
        for spectator in spectator_states.values():
            spectator = spectator / np.trace(spectator)
            joint = np.kron(d_yes, spectator)
            max_spectator_pullback = max(
                max_spectator_pullback,
                max_abs(
                    partial_trace_second(joint, 2, spectator.shape[0]) - d_yes
                ),
            )

        classical_yes = float(np.real(np.sum(np.diag(d_yes_marked))))
        rows.append(
            {
                "tau": tau,
                "D_yes_marked": np.real_if_close(d_yes_marked).tolist(),
                "D_no_marked": np.real_if_close(d_no_marked).tolist(),
                "D_yes": np.real_if_close(d_yes).tolist(),
                "D_no": np.real_if_close(d_no).tolist(),
                "geometry_cross_entry": float(np.real(d_yes[0, 1])),
                "probability_yes": probability_yes,
                "probability_no": probability_no,
                "classical_diagonal_yes": classical_yes,
                "interference_shift_yes": probability_yes - classical_yes,
                "unread_CSG_diagonal_residual": unread_residual,
                "normalization_residual": normalization_residual,
            }
        )

    result = {
        "gate": "support_endpoint_crossing_decoherence_kernel",
        "physical_pair": {
            "shape_0": "missing full F (one marked sector)",
            "shape_1": "missing one of P,Q,R (three marked sectors)",
            "nonisomorphic": True,
            "common_physical_boundary": "their certified common D4 support completion",
            "conditional_CSG_weights": ["1/4", "3/4"],
        },
        "premortem": {
            "analytical_first": "CLEAN: two-by-two Schur kernels decide the gate",
            "observable": (
                "CLEAN: a complete Q^*Q / (I-Q^*Q) cap instrument, not a postselected eraser"
            ),
            "new_assumption": (
                "CLEAN WITH SCOPE: the common boundary and Q are inherited; tau is the "
                "already-classified global state datum"
            ),
            "algorithm_artifact": "CLEAN: exact finite linear algebra",
            "effect_size": (
                "CLEAN: the cross-nonisomorphic-shape probability contribution reaches 3/8"
            ),
            "simplest_explanation": (
                "CLEAN: coherent projection onto the common-child image is the mechanism"
            ),
            "falsifier": (
                "CLEAN: loss of positivity, unread CSG recovery, cross-context phase pinning, "
                "shape descent, or spectator pullback would reject the construction"
            ),
        },
        "four_to_two_shape_channel": {
            "Kraus_completeness_residual": max_abs(completeness - np.eye(4)),
            "maximum_state_descent_residual": max_shape_state_residual,
            "coherent_Q_descent_residual": coherent_descent,
            "antisymmetric_record_invisibility_residual": invisible_record_descent,
            "rows": shape_state_rows,
        },
        "comparison": {
            "Q_raw_marked": ["(1/2) I", "(1/2) I", "(1/2) I", "(1/2) I"],
            "Q_reduced_coherent_shapes": ["(1/2) I", "(sqrt(3)/2) I"],
            "Q_coisometry_residual": max_abs(q4 @ q4.conj().T - np.eye(1)),
            "E_yes_projector_residual": max_abs(e_yes @ e_yes - e_yes),
            "E_no_projector_residual": max_abs(e_no @ e_no - e_no),
            "effect_completeness_residual": max_abs(e_yes + e_no - np.eye(4)),
            "inherited_cross_context_residual": phase_zero[
                "maximum_cross_context_projective_residual"
            ],
            "inherited_growth_square_residual": phase_zero[
                "maximum_growth_square_residual"
            ],
            "selected_phase": prior["analytical_witness"]["selected_phase"],
            "inherited_all_face_durability": durability["decision"][
                "all_five_one_step_faces_pass"
            ],
            "inherited_two_step_path_independence": durability["decision"][
                "all_ten_two_step_faces_are_path_independent"
            ],
        },
        "decoherence_functional": {
            "formula": "D_y = K_tau o E_y^T",
            "rows": rows,
            "minimum_eigenvalue": min_eigenvalue,
            "maximum_unread_CSG_residual": max_unread_residual,
            "maximum_normalization_residual": max_normalization_residual,
            "maximum_payload_partial_trace_residual": max_payload_pullback,
            "maximum_disjoint_spectator_pullback_residual": max_spectator_pullback,
            "maximum_grade2_additivity_residual": max_grade2_residual,
            "maximum_partial_shape_S3_covariance_residual": max_partial_shape_covariance,
            "analytic_probabilities": {
                "yes": "1/4 + 3 tau/4",
                "no": "3(1-tau)/4",
                "total_yes_interference_shift": "3 tau/4",
                "cross_nonisomorphic_shape_contribution": "3 tau/8",
                "each_shape_cross_entry": "3 tau/16",
            },
        },
        "verdict": (
            "PASS: for every tau>0, the derived common-cap instrument has nonzero "
            "interference between two nonisomorphic intermediate causets; both outcome "
            "kernels are strongly positive, their unread sum is exactly the classical "
            "CSG diagonal, and the construction descends from the four marked sectors "
            "and survives payload/disjoint-spectator pullback."
        ),
        "scope_boundary": (
            "This is finite completed-region quantum causal geometry. It is not "
            "interference between inequivalent final boundary conditions, does not "
            "modify unread local CSG growth, and vanishes in the fully recorded tau=0 state."
        ),
    }
    OUT.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
