"""Composition gate for overlapping Q_raw completed-cap instruments.

Five four-sector faces live in the five-sector branch space A,F,P,Q,R.  Each
sharp cap is the rank-one projector onto the normalized uniform ray of its
face.  Distinct faces overlap in three sectors, hence their rays have overlap
3/4 and their sharp projectors are incompatible.

The gate also constructs the maximally sharp unbiased jointly measurable
versions.  For two rank-one rays with overlap c, their noisy binary effects

    A_eta = (1-eta) I/2 + eta P,
    B_eta = (1-eta) I/2 + eta Q

are jointly measurable iff eta(c+sqrt(1-c^2)) <= 1.
"""

from __future__ import annotations

import itertools
import json
import math
from pathlib import Path

import numpy as np


HERE = Path(__file__).resolve().parent
OUT = HERE / "support_overlapping_cap_composition_gate.json"
LABELS = ("A", "F", "P", "Q", "R")
TOL = 1.0e-11


def max_abs(value):
    array = np.asarray(value)
    return float(np.max(np.abs(array))) if array.size else 0.0


def operator_norm(value):
    return float(np.linalg.norm(np.asarray(value), ord=2))


def k_state(size, tau):
    weights = np.ones(size) / size
    root = np.sqrt(weights)
    return (1.0 - tau) * np.diag(weights) + tau * np.outer(root, root)


def face_ray(omitted):
    ray = np.ones(5, dtype=complex) / 2.0
    ray[LABELS.index(omitted)] = 0.0
    return ray


def projector(ray):
    return np.outer(ray, ray.conj())


def span_projector(left, right):
    basis, _ = np.linalg.qr(np.column_stack((left, right)))
    basis = basis[:, :2]
    return basis @ basis.conj().T


def compatible_joint_effects(left_ray, right_ray, eta):
    """Symmetric joint POVM for the unbiased noisy cap effects."""
    p = projector(left_ray)
    q = projector(right_ray)
    identity = np.eye(5)
    span = span_projector(left_ray, right_ray)
    outside = identity - span
    n_op = 2.0 * p - span
    m_op = 2.0 * q - span
    c = abs(np.vdot(left_ray, right_ray))
    sine = math.sqrt(1.0 - c * c)
    gamma = eta * (c - sine)
    background_yes = (1.0 - eta) / 2.0
    joint = {}
    for a in (1, -1):
        for b in (1, -1):
            on_span = 0.25 * (
                (1.0 + a * b * gamma) * span
                + a * eta * n_op
                + b * eta * m_op
            )
            prob_a = background_yes if a == 1 else 1.0 - background_yes
            prob_b = background_yes if b == 1 else 1.0 - background_yes
            joint[(a, b)] = on_span + prob_a * prob_b * outside
    effect_a = background_yes * identity + eta * p
    effect_b = background_yes * identity + eta * q
    return joint, effect_a, effect_b


def partial_trace_second(matrix, first_dim, second_dim):
    reshaped = np.asarray(matrix).reshape(first_dim, second_dim, first_dim, second_dim)
    return np.trace(reshaped, axis1=1, axis2=3)


def main():
    faces = {label: face_ray(label) for label in LABELS}
    pairs = list(itertools.combinations(LABELS, 2))
    overlap_rows = []
    max_commutator = 0.0
    max_second_marginal_disturbance = 0.0
    max_second_marginal_disturbance_operator_norm = 0.0
    max_repeated_mismatch = 0.0
    max_intersection_staging_residual = 0.0
    max_intersection_staging_operator_norm = 0.0

    for left_name, right_name in pairs:
        left = faces[left_name]
        right = faces[right_name]
        p = projector(left)
        q = projector(right)
        c = abs(np.vdot(left, right))
        commutator = p @ q - q @ p
        max_commutator = max(max_commutator, operator_norm(commutator))

        left_outcomes = (p, np.eye(5) - p)
        right_outcomes = (q, np.eye(5) - q)
        # Sharp Lüders sequence: first-left marginal is exact, second is
        # disturbed unless the projectors commute.
        sequential = {
            (a, b): left_outcomes[a] @ right_outcomes[b] @ left_outcomes[a]
            for a in range(2) for b in range(2)
        }
        second_marginal = sum(sequential[(a, 0)] for a in range(2))
        max_second_marginal_disturbance = max(
            max_second_marginal_disturbance,
            max_abs(second_marginal - q),
        )
        max_second_marginal_disturbance_operator_norm = max(
            max_second_marginal_disturbance_operator_norm,
            operator_norm(second_marginal - q),
        )
        # Repeating the same sharp cap is nondemolition.
        repeated_mismatch = max_abs(p @ (np.eye(5) - p) @ p)
        max_repeated_mismatch = max(max_repeated_mismatch, repeated_mismatch)

        shared = [
            index for index, label in enumerate(LABELS)
            if label not in (left_name, right_name)
        ]
        intersection_ray = np.zeros(5, dtype=complex)
        intersection_ray[shared] = 1.0 / math.sqrt(3.0)
        intersection = projector(intersection_ray)
        staged_yes = p @ q @ p
        max_intersection_staging_residual = max(
            max_intersection_staging_residual,
            max_abs(staged_yes - intersection),
        )
        max_intersection_staging_operator_norm = max(
            max_intersection_staging_operator_norm,
            operator_norm(staged_yes - intersection),
        )
        overlap_rows.append(
            {
                "faces": [left_name, right_name],
                "shared_sector_count": 3,
                "ray_overlap": c,
                "projector_commutator_operator_norm": operator_norm(commutator),
                "second_marginal_entry_residual": max_abs(second_marginal - q),
                "second_marginal_operator_norm": operator_norm(second_marginal - q),
                "direct_intersection_vs_staged_entry_residual": max_abs(
                    staged_yes - intersection
                ),
                "direct_intersection_vs_staged_operator_norm": operator_norm(
                    staged_yes - intersection
                ),
            }
        )

    c = 3.0 / 4.0
    sine = math.sqrt(1.0 - c * c)
    eta_star = 1.0 / (c + sine)

    eta_values = (0.0, 0.25, 0.5, eta_star, 0.75, 1.0)
    compatibility_rows = []
    min_joint_eigenvalue = float("inf")
    max_joint_completeness = 0.0
    max_joint_marginal = 0.0
    max_joint_decoherence_unread = 0.0
    max_joint_decoherence_marginal = 0.0
    max_joint_decoherence_negativity = 0.0

    taus = (0.0, 0.25, 0.5, 0.75, 1.0)
    for eta in eta_values:
        compatible = eta <= eta_star + TOL
        row = {
            "eta": eta,
            "compatibility_left_side": eta * (c + sine),
            "jointly_measurable": compatible,
            "single_face_cross_shape_signal_at_tau_1": 3.0 * eta / 8.0,
        }
        if compatible:
            local_min = float("inf")
            local_completeness = 0.0
            local_marginal = 0.0
            local_unread = 0.0
            local_decoherence_marginal = 0.0
            for left_name, right_name in pairs:
                joint, effect_a, effect_b = compatible_joint_effects(
                    faces[left_name], faces[right_name], eta
                )
                local_min = min(
                    local_min,
                    *(float(np.min(np.linalg.eigvalsh(effect))) for effect in joint.values()),
                )
                local_completeness = max(
                    local_completeness,
                    max_abs(sum(joint.values()) - np.eye(5)),
                )
                local_marginal = max(
                    local_marginal,
                    max_abs(joint[(1, 1)] + joint[(1, -1)] - effect_a),
                    max_abs(joint[(1, 1)] + joint[(-1, 1)] - effect_b),
                )
                for tau in taus:
                    state = k_state(5, tau)
                    kernels = {
                        outcome: state * effect.T for outcome, effect in joint.items()
                    }
                    local_unread = max(
                        local_unread,
                        max_abs(sum(kernels.values()) - np.diag(np.ones(5) / 5.0)),
                    )
                    local_decoherence_marginal = max(
                        local_decoherence_marginal,
                        max_abs(
                            kernels[(1, 1)] + kernels[(1, -1)]
                            - state * effect_a.T
                        ),
                    )
                    max_joint_decoherence_negativity = max(
                        max_joint_decoherence_negativity,
                        max(
                            0.0,
                            -min(
                                float(np.min(np.linalg.eigvalsh(kernel)))
                                for kernel in kernels.values()
                            ),
                        ),
                    )
            min_joint_eigenvalue = min(min_joint_eigenvalue, local_min)
            max_joint_completeness = max(max_joint_completeness, local_completeness)
            max_joint_marginal = max(max_joint_marginal, local_marginal)
            max_joint_decoherence_unread = max(
                max_joint_decoherence_unread, local_unread
            )
            max_joint_decoherence_marginal = max(
                max_joint_decoherence_marginal, local_decoherence_marginal
            )
            row.update(
                {
                    "minimum_joint_effect_eigenvalue": local_min,
                    "joint_completeness_residual": local_completeness,
                    "joint_marginal_residual": local_marginal,
                    "joint_decoherence_unread_residual": local_unread,
                    "joint_decoherence_marginal_residual": local_decoherence_marginal,
                }
            )
        compatibility_rows.append(row)

    # Disjoint copies are the calibration: tensor-factor cap effects commute,
    # their product is a joint POVM, and partial trace returns either factor.
    p0 = projector(faces["A"])
    q0 = projector(faces["F"])
    disjoint_left = np.kron(p0, np.eye(5))
    disjoint_right = np.kron(np.eye(5), q0)
    disjoint_commutator = max_abs(
        disjoint_left @ disjoint_right - disjoint_right @ disjoint_left
    )
    disjoint_joint = np.kron(p0, q0)
    disjoint_pullback = max_abs(
        partial_trace_second(disjoint_joint, 5, 5) - p0 * np.trace(q0)
    )

    result = {
        "gate": "overlapping_completed_cap_composition",
        "premortem": {
            "analytical_first": (
                "CLEAN: rank-one projector overlap and binary joint measurability decide the gate"
            ),
            "observable": (
                "CLEAN: sharp cap instruments, their Lüders updates, and exact joint POVM marginals"
            ),
            "new_assumption": (
                "CLEAN WITH SCOPE: unsharp effects are an explicit optional observer structure"
            ),
            "algorithm_artifact": "CLEAN: all ten face pairs are exact finite matrices",
            "effect_size": "CLEAN: incompatibility and retained interference are order one",
            "simplest_explanation": (
                "CLEAN: ordinary incompatibility of overlapping sharp quantum questions"
            ),
            "falsifier": (
                "CLEAN: a sharp joint POVM, failed noisy marginals, negativity, or a zero compatible signal"
            ),
        },
        "sharp_caps": {
            "face_count": 5,
            "pair_count": len(pairs),
            "all_pair_ray_overlap": c,
            "commutator_norm_exact": "3*sqrt(7)/16",
            "maximum_projector_commutator_operator_norm": max_commutator,
            "maximum_second_marginal_entry_residual": max_second_marginal_disturbance,
            "maximum_second_marginal_operator_norm": (
                max_second_marginal_disturbance_operator_norm
            ),
            "maximum_repeated_same_cap_mismatch": max_repeated_mismatch,
            "maximum_direct_intersection_vs_staged_entry_residual": (
                max_intersection_staging_residual
            ),
            "maximum_direct_intersection_vs_staged_operator_norm": (
                max_intersection_staging_operator_norm
            ),
            "pairs": overlap_rows,
            "order_independent_exact_joint_with_sharp_marginals": False,
            "reason": "two sharp binary observables are jointly measurable iff their projectors commute",
        },
        "unsharp_compatibility": {
            "family": "E_eta=(1-eta)I/2+eta E_sharp",
            "threshold_exact": "4/(3+sqrt(7))",
            "threshold_float": eta_star,
            "rows": compatibility_rows,
            "minimum_joint_effect_eigenvalue": min_joint_eigenvalue,
            "maximum_joint_completeness_residual": max_joint_completeness,
            "maximum_joint_marginal_residual": max_joint_marginal,
            "maximum_joint_decoherence_unread_residual": max_joint_decoherence_unread,
            "maximum_joint_decoherence_marginal_residual": max_joint_decoherence_marginal,
            "maximum_joint_decoherence_negativity": max_joint_decoherence_negativity,
            "maximum_compatible_cross_shape_signal_at_tau_1": 3.0 * eta_star / 8.0,
            "maximal_sharpness_selected_by_existing_axioms": False,
        },
        "disjoint_control": {
            "commutator_residual": disjoint_commutator,
            "partial_trace_residual": disjoint_pullback,
            "spacelike_order_independent": disjoint_commutator < TOL,
        },
        "verdict": (
            "MIXED: sharp endpoint-crossing caps are repeatable singly and compose on "
            "disjoint factors, but overlapping faces are incompatible and fail an "
            "order-independent joint marginal/direct-staged gate. Adding sufficient "
            "unsharpness restores a positive joint POVM while retaining nonzero geometry "
            "interference, but the sharpness/joint instrument is new observer structure."
        ),
    }
    OUT.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
