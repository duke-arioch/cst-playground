"""Retained-record Stinespring sewing for the marked Hesse overlap square.

Each selected endpoint effect E is completed to the canonical binary pure
instrument

    V_E psi = sqrt(E) psi |1> + sqrt(I-E) psi |0>.

Both records are retained.  The exhaustive natural interchanger that leaves the
ancestral physical algebra pointwise fixed is I_H tensor U_records, with U an
arbitrary 4x4 unitary.  Its optimum is the unitary Procrustes solution on the
four Kraus columns.  This is substantially broader than a record swap or phase,
but narrower than an arbitrary final-space unitary, which could always map one
isometry range to the other and would add unconstrained dynamics.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np


HERE = Path(__file__).resolve().parent
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))

import hesse_geometry_comparison_gate as hesse  # noqa: E402
import hesse_marked_core_sewing_gate as previous  # noqa: E402
import hesse_unsharp_extension_gate as unsharp  # noqa: E402


TOL = 1.0e-9


def max_abs(value):
    return float(np.max(np.abs(value)))


def json_default(value):
    if isinstance(value, np.generic):
        return value.item()
    raise TypeError(f"cannot serialize {type(value).__name__}")


def binary_luders_kraus(effect):
    identity = np.eye(effect.shape[0], dtype=complex)
    # Record order 0=selected comparison, 1=complement.
    return (previous.positive_sqrt(effect), previous.positive_sqrt(identity - effect))


def path_kraus(singleton_effect, pair_effect):
    singleton = binary_luders_kraus(singleton_effect)
    pair = binary_luders_kraus(pair_effect)
    # Joint record order is always (singleton outcome, pair outcome).
    singleton_then_pair = tuple(
        pair[pair_outcome] @ singleton[singleton_outcome]
        for singleton_outcome in range(2)
        for pair_outcome in range(2)
    )
    pair_then_singleton = tuple(
        singleton[singleton_outcome] @ pair[pair_outcome]
        for singleton_outcome in range(2)
        for pair_outcome in range(2)
    )
    return singleton_then_pair, pair_then_singleton


def kraus_column_matrix(kraus):
    return np.column_stack([operator.reshape(-1) for operator in kraus])


def choi_low_rank_diagnostics(first, second):
    """Compare Choi matrices AA* and BB* through four-column factors."""
    a = kraus_column_matrix(first)
    b = kraus_column_matrix(second)
    gram_a = a.conj().T @ a
    gram_b = b.conj().T @ b
    cross = a.conj().T @ b
    norm_a_sq = float(np.linalg.norm(gram_a, "fro") ** 2)
    norm_b_sq = float(np.linalg.norm(gram_b, "fro") ** 2)
    difference_sq = max(
        0.0,
        norm_a_sq + norm_b_sq - 2.0 * float(np.linalg.norm(cross, "fro") ** 2),
    )
    difference = float(np.sqrt(difference_sq))
    return {
        "relative_Choi_channel_residual": difference / np.sqrt(norm_a_sq),
        "symmetric_relative_Choi_channel_residual": (
            difference / np.sqrt(0.5 * (norm_a_sq + norm_b_sq))
        ),
        "first_nonzero_Choi_eigenvalues": np.sort(np.linalg.eigvalsh(gram_a)).tolist(),
        "second_nonzero_Choi_eigenvalues": np.sort(np.linalg.eigvalsh(gram_b)).tolist(),
        "Choi_spectrum_residual": max_abs(
            np.sort(np.linalg.eigvalsh(gram_a))
            - np.sort(np.linalg.eigvalsh(gram_b))
        ),
    }


def record_unitary_procrustes(first, second):
    """Minimize ||A-BU||_F over every 4x4 unitary U."""
    a = kraus_column_matrix(first)
    b = kraus_column_matrix(second)
    left, _singular, right_h = np.linalg.svd(b.conj().T @ a)
    unitary = left @ right_h
    residual = np.linalg.norm(a - b @ unitary, "fro") / np.linalg.norm(a, "fro")
    return unitary, float(residual), max_abs(unitary.conj().T @ unitary - np.eye(4))


def label_phase_interchanger(first, second):
    """Best diagonal record phase; includes bicharacter-style corrections."""
    repaired = []
    phases = []
    for target, source in zip(first, second):
        inner = np.vdot(source.reshape(-1), target.reshape(-1))
        phase = 1.0 if abs(inner) < TOL else inner / abs(inner)
        phases.append(phase)
        repaired.append(phase * source)
    numerator = np.sqrt(sum(np.linalg.norm(a - b, "fro") ** 2
                            for a, b in zip(first, repaired)))
    denominator = np.sqrt(sum(np.linalg.norm(a, "fro") ** 2 for a in first))
    return tuple(phases), float(numerator / denominator)


def tp_residual(kraus):
    identity = np.eye(kraus[0].shape[0], dtype=complex)
    return max_abs(sum(operator.conj().T @ operator for operator in kraus) - identity)


def compare_square(singleton_effect, pair_effect):
    first, second = path_kraus(singleton_effect, pair_effect)
    choi = choi_low_rank_diagnostics(first, second)
    unitary, unitary_residual, unitary_check = record_unitary_procrustes(first, second)
    phases, phase_residual = label_phase_interchanger(first, second)
    selected_control = previous.rank_one_cp_comparison(first[0], second[0])
    return {
        "first_path_TP_residual": tp_residual(first),
        "second_path_TP_residual": tp_residual(second),
        **choi,
        "best_diagonal_record_phase_residual": phase_residual,
        "best_diagonal_record_phases": [
            [float(value.real), float(value.imag)] for value in phases
        ],
        "best_arbitrary_record_unitary_residual": unitary_residual,
        "record_unitary_check_residual": unitary_check,
        "best_record_unitary": [
            [[float(value.real), float(value.imag)] for value in row]
            for row in unitary
        ],
        "selected_selected_branch": selected_control,
        "record_only_interchanger_exists": bool(unitary_residual < TOL),
    }


def main():
    _labels, states, _shift, _clock = hesse.hesse_states()
    comparison = np.column_stack(states) / np.sqrt(3.0)
    sharp_effect = comparison.conj().T @ comparison
    (_labels_check, sharp_check, top_swap,
     embedding, _intersection) = unsharp.build_geometry()
    if max_abs(sharp_effect - sharp_check) > TOL:
        raise AssertionError("source Hesse effects disagree")
    eta, reduced_d, _halmos = unsharp.optimal_reduced_d(sharp_effect)
    pair_target = unsharp.parent_effect(eta, sharp_effect)
    pair_effect = unsharp.child_effect_from_reduced(
        pair_target, reduced_d, top_swap, embedding
    )
    singleton_4 = np.kron(sharp_effect, np.eye(9, dtype=complex))
    singleton_5 = top_swap @ singleton_4 @ top_swap

    row4 = compare_square(singleton_4, pair_effect)
    row5 = compare_square(singleton_5, pair_effect)

    # A neutral tensor spectator must not alter any normalized low-rank Choi or
    # Procrustes diagnostic.  Tensoring every Kraus operator by I keeps
    # each composite channel trace preserving on the added two-level spectator.
    first, second = path_kraus(singleton_4, pair_effect)
    identity2 = np.eye(2, dtype=complex)
    spectator_first = tuple(np.kron(operator, identity2) for operator in first)
    spectator_second = tuple(np.kron(operator, identity2) for operator in second)
    spectator_choi = choi_low_rank_diagnostics(spectator_first, spectator_second)
    _spectator_u, spectator_unitary_residual, spectator_unitary_check = (
        record_unitary_procrustes(spectator_first, spectator_second)
    )
    spectator_residual = max(
        abs(
            spectator_choi["relative_Choi_channel_residual"]
            - row4["relative_Choi_channel_residual"]
        ),
        abs(spectator_unitary_residual - row4["best_arbitrary_record_unitary_residual"]),
    )

    top_exchange_residual = max(
        abs(row4["relative_Choi_channel_residual"]
            - row5["relative_Choi_channel_residual"]),
        abs(row4["best_arbitrary_record_unitary_residual"]
            - row5["best_arbitrary_record_unitary_residual"]),
        abs(row4["best_diagonal_record_phase_residual"]
            - row5["best_diagonal_record_phase_residual"]),
    )

    records_close = row4["record_only_interchanger_exists"] and row5[
        "record_only_interchanger_exists"
    ]
    checks = {
        "both_path_channels_are_TP": max(
            row4["first_path_TP_residual"], row4["second_path_TP_residual"],
            row5["first_path_TP_residual"], row5["second_path_TP_residual"],
        ) < TOL,
        "selected_branch_reproduces_previous_failure": abs(
            row4["selected_selected_branch"]["best_scaled_Choi_relative_residual"]
            - 0.2571128903278107
        ) < 1.0e-9,
        "top_exchange_preserves_diagnostics": top_exchange_residual < TOL,
        "neutral_spectator_preserves_diagnostics": spectator_residual < TOL,
        "optimal_record_matrix_is_unitary": max(
            row4["record_unitary_check_residual"],
            row5["record_unitary_check_residual"],
            spectator_unitary_check,
        ) < TOL,
        "record_only_interchanger_closes_square": records_close,
    }

    result = {
        "experiment": "retained-record Stinespring interchanger for marked Hesse cores",
        "construction": {
            "system_dimension": 81,
            "record_dimensions": {"singleton": 2, "pair": 2, "joint": 4},
            "instrument": "canonical binary pure/Luders Stinespring dilation",
            "interchanger_class": (
                "all 4x4 record unitaries, equivalently the commutant of the full "
                "ancestral M81 observable algebra"
            ),
            "boundary_register_sector": "neutral",
            "visibility": eta,
        },
        "top4_singleton_pair_square": row4,
        "top5_singleton_pair_square": row5,
        "controls": {
            "top_exchange_diagnostic_residual": top_exchange_residual,
            "neutral_spectator_diagnostic_residual": spectator_residual,
        },
        "checks": checks,
        "premortem": {
            "analytical_test_first": (
                "record-only existence is equivalent to equality of the two "
                "nonselective Choi matrices and is solved by 4x4 Procrustes"
            ),
            "observable": (
                "complete Stinespring isometries on the full ancestral core, with "
                "both binary outcome records retained"
            ),
            "smuggled_assumption": (
                "the binary Luders dilation remains a modelling choice; all record "
                "unitaries are nevertheless exhausted"
            ),
            "algorithm_artifact": "top exchange and neutral identity spectator are controlled",
            "effect_size": "Choi-channel, record-unitary, and diagonal-phase residuals",
            "simplest_alternative": (
                "a system-acting interchanger would be new interaction dynamics, not "
                "a passive exchange of retained records"
            ),
            "falsifier": "a zero Procrustes residual would produce an exact natural record interchanger",
        },
        "decision": {
            "canonical_binary_Stinespring_sews_by_record_interchanger": records_close,
            "diagonal_bicharacter_phase_is_sufficient": bool(
                row4["best_diagonal_record_phase_residual"] < TOL
            ),
            "arbitrary_final_space_unitary_considered": False,
            "why_not": (
                "any two isometries from the same input dimension are related by "
                "some unrestricted output unitary; allowing it would make the gate vacuous"
            ),
            "architecture_rejected": False,
            "next_if_failed": (
                "either derive a system-acting braided interchanger from the Z3^2 "
                "Weyl/incidence action, or replace overlapping readout by newborn-only "
                "memory; do not fit scalar rates or a Perron operator"
            ),
        },
    }

    output = HERE / "hesse_marked_core_stinespring_gate.json"
    output.write_text(
        json.dumps(result, indent=2, default=json_default) + "\n",
        encoding="utf-8",
    )
    print(json.dumps(result, indent=2, default=json_default))

    control_checks = {key: value for key, value in checks.items()
                      if key != "record_only_interchanger_closes_square"}
    if not all(control_checks.values()):
        raise AssertionError("a Stinespring source or invariance control failed")


if __name__ == "__main__":
    main()
