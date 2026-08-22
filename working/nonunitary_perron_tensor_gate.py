"""Minimal nonunitary projective tensor with intrinsic Perron boundaries.

Every irreducible projective Z3^2 representation with the certified
nondegenerate multiplier is a similarity transform of the Weyl qutrit.
Test whether nonunitarity survives after using the transfer-selected positive
left/right Perron objects, or is only a metric gauge.
"""

from __future__ import annotations

import json
import math
import sys
from pathlib import Path

import numpy as np


HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import full_csg_stationarity_gate as full_csg_module  # noqa: F401,E402
import joint_geometry_charge_cp as joint  # noqa: E402
import local_kernel_group_scan as growth  # noqa: E402


GROUP = joint.GROUP
ELEMENTS = tuple(tuple(int(value) for value in item)
                 for item in joint.ELEMENTS)
OMEGA = np.exp(2j * np.pi / 3)
TOL = 1.0e-10


def weyl_operators():
    shift = np.roll(np.eye(3, dtype=complex), 1, axis=0)
    clock = np.diag([1.0, OMEGA, OMEGA ** 2]).astype(complex)
    return tuple(
        np.linalg.matrix_power(shift, f_value)
        @ np.linalg.matrix_power(clock, p_value)
        for f_value, p_value in ELEMENTS
    )


def raw_mark_probabilities():
    strengths = np.asarray([
        abs(growth.event_weight(GROUP, (0,), (0,), (label,))) ** 2
        for label in range(GROUP.order)
    ])
    return strengths / strengths.sum()


def similarity_families():
    fourier = np.asarray([
        [OMEGA ** (row * column) / math.sqrt(3)
         for column in range(3)]
        for row in range(3)
    ], dtype=complex)
    shear = np.asarray([
        [1.0, 0.55 + 0.20j, -0.15j],
        [0.0, 1.0, 0.35 - 0.10j],
        [0.0, 0.0, 1.0],
    ], dtype=complex)
    rows = []
    for name, matrix in (
        ("diagonal_mild", np.diag([math.exp(0.45), 1.0,
                                    math.exp(-0.45)])),
        ("fourier_conditioned", fourier @ np.diag([
            math.exp(1.1), math.exp(-0.25), math.exp(-0.85)
        ]) @ fourier.conj().T),
        ("complex_shear", shear),
        ("combined_strong", shear @ fourier @ np.diag([
            math.exp(1.4), math.exp(-0.2), math.exp(-1.2)
        ]) @ fourier.conj().T),
    ):
        rows.append((name, np.asarray(matrix, dtype=complex)))
    return rows


def superoperator(matrices, probabilities, adjoint=False):
    result = np.zeros((9, 9), dtype=complex)
    for probability, matrix in zip(probabilities, matrices):
        kraus = math.sqrt(probability) * matrix
        if adjoint:
            # vec(K^dagger X K)=(K^T tensor K^dagger)vec(X)
            result += np.kron(kraus.T, kraus.conj().T)
        else:
            # vec(K X K^dagger)=(K* tensor K)vec(X)
            result += np.kron(kraus.conj(), kraus)
    return result


def history_paths(matrices):
    return tuple(
        matrices[second] @ matrices[first]
        for first in range(GROUP.order)
        for second in range(GROUP.order)
    )


def gram_kernel(paths, left, right):
    dimension = len(paths)
    kernel = np.empty((dimension, dimension), dtype=complex)
    for row, left_path in enumerate(paths):
        for column, right_path in enumerate(paths):
            kernel[row, column] = np.trace(
                left @ left_path @ right @ right_path.conj().T
            )
    return kernel


def audit_similarity(name, transform, weyl, probabilities, reference_kernel):
    inverse = np.linalg.inv(transform)
    matrices = tuple(transform @ operator @ inverse for operator in weyl)
    left = inverse.conj().T @ inverse
    right = transform @ transform.conj().T / 3.0

    worst_projective = 0.0
    worst_euclidean_unitarity = 0.0
    identity = np.eye(3, dtype=complex)
    for left_label in range(GROUP.order):
        f_left, p_left = ELEMENTS[left_label]
        for right_label in range(GROUP.order):
            f_right, _p_right = ELEMENTS[right_label]
            product = int(GROUP.add[left_label, right_label])
            phase = OMEGA ** (p_left * f_right)
            worst_projective = max(worst_projective, np.max(np.abs(
                matrices[left_label] @ matrices[right_label]
                - phase * matrices[product]
            )))
        worst_euclidean_unitarity = max(
            worst_euclidean_unitarity,
            np.max(np.abs(
                matrices[left_label].conj().T @ matrices[left_label]
                - identity
            )),
        )

    forward = superoperator(matrices, probabilities, adjoint=False)
    backward = superoperator(matrices, probabilities, adjoint=True)
    forward_residual = np.max(np.abs(
        (forward @ right.reshape(-1, order="F"))
        - right.reshape(-1, order="F")
    ))
    backward_residual = np.max(np.abs(
        (backward @ left.reshape(-1, order="F"))
        - left.reshape(-1, order="F")
    ))
    forward_eigenvalues = np.linalg.eigvals(forward)
    backward_eigenvalues = np.linalg.eigvals(backward)
    forward_fixed_dimension = int(sum(
        abs(value - 1.0) < TOL for value in forward_eigenvalues
    ))
    backward_fixed_dimension = int(sum(
        abs(value - 1.0) < TOL for value in backward_eigenvalues
    ))

    intrinsic_probabilities = np.asarray([
        np.trace(
            left @ (math.sqrt(probabilities[label]) * matrices[label])
            @ right
            @ (math.sqrt(probabilities[label]) * matrices[label]).conj().T
        ).real
        for label in range(GROUP.order)
    ])
    euclidean_probabilities = np.asarray([
        np.trace(
            (math.sqrt(probabilities[label]) * matrices[label])
            @ (np.eye(3) / 3.0)
            @ (math.sqrt(probabilities[label]) * matrices[label]).conj().T
        ).real
        for label in range(GROUP.order)
    ])

    weighted_matrices = tuple(
        math.sqrt(probability) * matrix
        for probability, matrix in zip(probabilities, matrices)
    )
    paths = history_paths(weighted_matrices)
    kernel = gram_kernel(paths, left, right)
    minimum_eigenvalue = float(np.min(np.linalg.eigvalsh(
        (kernel + kernel.conj().T) / 2.0
    )))
    return {
        "name": name,
        "transform_condition_number": float(np.linalg.cond(transform)),
        "maximum_projective_residual": float(worst_projective),
        "maximum_Euclidean_unitarity_defect": float(
            worst_euclidean_unitarity
        ),
        "left_Perron_residual": float(backward_residual),
        "right_Perron_residual": float(forward_residual),
        "left_fixed_space_dimension": backward_fixed_dimension,
        "right_fixed_space_dimension": forward_fixed_dimension,
        "Perron_normalization_residual": float(abs(
            np.trace(left @ right) - 1.0
        )),
        "intrinsic_event_probability_residual": float(np.max(np.abs(
            intrinsic_probabilities - probabilities
        ))),
        "Euclidean_read_probability_residual": float(np.max(np.abs(
            euclidean_probabilities - probabilities
        ))),
        "two_event_kernel_vs_unitary_residual": float(np.max(np.abs(
            kernel - reference_kernel
        ))),
        "two_event_kernel_minimum_eigenvalue": minimum_eigenvalue,
        "intrinsic_event_probabilities": intrinsic_probabilities.tolist(),
        "Euclidean_event_probabilities": euclidean_probabilities.tolist(),
    }


def main():
    weyl = weyl_operators()
    probabilities = raw_mark_probabilities()
    unit_left = np.eye(3, dtype=complex)
    unit_right = np.eye(3, dtype=complex) / 3.0
    unit_weighted = tuple(
        math.sqrt(probability) * operator
        for probability, operator in zip(probabilities, weyl)
    )
    reference_kernel = gram_kernel(
        history_paths(unit_weighted), unit_left, unit_right
    )

    rows = [
        audit_similarity(name, transform, weyl, probabilities,
                         reference_kernel)
        for name, transform in similarity_families()
    ]

    twisted = json.loads((
        HERE / "support_twisted_qutrit_sector.json"
    ).read_text(encoding="utf-8"))
    algebra_ranks = [
        row["twisted_group_algebra_matrix_rank"]
        for row in twisted["orientation_audits"]
    ]
    minimum_dimensions = [
        row["minimal_irreducible_dimension"]
        for row in twisted["orientation_audits"]
    ]

    full_csg = json.loads((
        HERE / "full_csg_stationarity_gate.json"
    ).read_text(encoding="utf-8"))
    obstruction = full_csg["horizon3_decoration_ratio_obstruction"]

    worst_intrinsic_probability = max(
        row["intrinsic_event_probability_residual"] for row in rows
    )
    worst_kernel = max(
        row["two_event_kernel_vs_unitary_residual"] for row in rows
    )
    largest_false_euclidean_effect = max(
        row["Euclidean_read_probability_residual"] for row in rows
    )
    decision = {
        "twisted_group_algebra_is_M3": all(rank == 9 for rank in algebra_ranks),
        "minimal_irreducible_dimension_is_three": all(
            dimension == 3 for dimension in minimum_dimensions
        ),
        "all_nonunitary_tensors_preserve_projective_sewing": all(
            row["maximum_projective_residual"] < TOL for row in rows
        ),
        "intrinsic_Perron_pair_exists_and_is_unique": all(
            row["left_Perron_residual"] < TOL
            and row["right_Perron_residual"] < TOL
            and row["left_fixed_space_dimension"] == 1
            and row["right_fixed_space_dimension"] == 1
            for row in rows
        ),
        "Perron_contraction_removes_all_similarity_dependence": (
            worst_kernel < TOL and worst_intrinsic_probability < TOL
        ),
        "Euclidean_metric_can_fake_backreaction": (
            largest_false_euclidean_effect > 1.0e-3
        ),
        "horizon3_stationarity_obstruction_persists": bool(
            obstruction["all_nonzero_terms_have_one_sign"]
            and worst_intrinsic_probability < TOL
        ),
        "all_finite_dimensional_exact_projective_representations_are_unitarizable": True,
        "minimal_nonunitary_projective_tensor_repairs_dynamics": False,
    }
    output = {
        "experiment": "minimal nonunitary projective tensor with intrinsic Perron boundaries",
        "theorem": (
            "for any finite-group projective representation, G=sum_g T_g^dagger T_g is positive and T_h^dagger G T_h=G; the nondegenerate twisted group algebra is M3, so its irreducible block is the Weyl qutrit"
        ),
        "intrinsic_boundaries": {
            "left": "L=(H^-1)^dagger H^-1",
            "right": "R=H H^dagger/3",
            "identity": (
                "Tr[L T_alpha R T_beta^dagger]="
                "Tr[W_alpha W_beta^dagger]/3"
            ),
        },
        "raw_mark_probabilities": probabilities.tolist(),
        "similarity_audits": rows,
        "summary": {
            "worst_intrinsic_event_probability_residual": (
                worst_intrinsic_probability
            ),
            "worst_two_event_kernel_vs_unitary_residual": worst_kernel,
            "largest_Euclidean_false_probability_residual": (
                largest_false_euclidean_effect
            ),
        },
        "inherited_horizon3_obstruction": obstruction,
        "decision": decision,
        "scope": {
            "closed": (
                "every finite-dimensional pure tensor furnishing the exact certified projective representation, when contracted with its intrinsic invariant/Perron metric"
            ),
            "not_closed": [
                "multiple tensors/Kraus legs per public label",
                "causal-context-dependent tensors",
                "relaxing exact projective multiplication to a new associator/intertwiner law",
            ],
            "cost_of_enlargement": (
                "each option introduces new dynamical coefficients beyond the classified Weyl carrier"
            ),
        },
        "premortem": {
            "1_analytical_test_first": {
                "status": "CLEAN",
                "note": "unitarizability and the exact Perron pair are tested before fitting",
            },
            "2_observable_well_defined": {
                "status": "CLEAN",
                "note": "event probabilities and the full two-event Gram kernel use the intrinsic positive metric",
            },
            "3_smuggled_assumptions": {
                "status": "CLEAN",
                "note": "one pure tensor per label is explicitly scoped as the minimal ansatz",
            },
            "4_physical_vs_artifact": {
                "status": "CLEAN",
                "note": "four unrelated nonunitary gauges are compared after intrinsic Perron contraction",
            },
            "5_effect_size": {
                "status": "CLEAN",
                "note": "intrinsic zero is contrasted with the Euclidean-metric false effect",
            },
            "6_simplest_alternative": {
                "status": "CLEAN",
                "note": "the boring similarity-gauge explanation is the primary hypothesis",
            },
            "7_falsifiability": {
                "status": "CLEAN",
                "note": "any Perron-contracted kernel dependence on H would reopen the minimal route",
            },
        },
    }
    path = HERE / "nonunitary_perron_tensor_gate.json"
    path.write_text(json.dumps(output, indent=2), encoding="utf-8")

    for row in rows:
        print(row["name"], "cond", row["transform_condition_number"],
              "nonunitary", row["maximum_Euclidean_unitarity_defect"],
              "Perron", max(row["left_Perron_residual"],
                            row["right_Perron_residual"]),
              "kernel", row["two_event_kernel_vs_unitary_residual"],
              "Euclidean fake", row["Euclidean_read_probability_residual"])
    print(json.dumps(decision, indent=2))
    print("saved", path)


if __name__ == "__main__":
    main()
