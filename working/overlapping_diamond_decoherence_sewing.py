"""Sew two overlapping decorated-diamond decoherence kernels.

Three incomparable births A,B,C have six global linear extensions.  The left
diamond remembers only the relative order of A,B and the right diamond only
the relative order of B,C.  Conserved interfaces are the overlapping charts

    g_L=(h0,h1),  g_R=(h1,h2),  h in Z3^3.

The test asks whether one strongly-positive global decoherence functional has
the classified one-diamond kernels as both exact cylinder pullbacks.
"""

from __future__ import annotations

import importlib.util
import itertools
import json
from pathlib import Path

import numpy as np


HERE = Path(__file__).resolve().parent
MOD = 3
TOL = 2e-9
PERMS = tuple(itertools.permutations(range(3)))
LABELS2 = tuple(itertools.product(range(MOD), repeat=2))
LABELS3 = tuple(itertools.product(range(MOD), repeat=3))


def load(name, filename):
    spec = importlib.util.spec_from_file_location(name, HERE / filename)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def max_abs(value):
    return float(np.max(np.abs(value)))


def relative_order(permutation, first, second):
    return int(permutation.index(first) > permutation.index(second))


def coarse_map(first, second):
    matrix = np.zeros((2, len(PERMS)))
    for index, permutation in enumerate(PERMS):
        matrix[relative_order(permutation, first, second), index] = 1.0
    return matrix


M_LEFT = coarse_map(0, 1)
M_RIGHT = coarse_map(1, 2)


def symmetric_offdiag_basis(size=6):
    basis = []
    for row in range(size):
        for col in range(row + 1, size):
            matrix = np.zeros((size, size))
            matrix[row, col] = matrix[col, row] = 1.0
            basis.append(matrix)
    return tuple(basis)


OFFDIAG = symmetric_offdiag_basis()


def coarse_coordinates(matrix):
    values = []
    for marginal in (M_LEFT, M_RIGHT):
        coarse = marginal @ matrix @ marginal.T
        values.extend((coarse[0, 0], coarse[1, 1], coarse[0, 1]))
    return np.asarray(values)


def minimum_norm_lift(target):
    design = np.column_stack([coarse_coordinates(item) for item in OFFDIAG])
    coefficients = np.linalg.lstsq(design, np.asarray(target), rcond=None)[0]
    lifted = sum(value * item for value, item in zip(coefficients, OFFDIAG))
    return lifted, max_abs(coarse_coordinates(lifted) - np.asarray(target))


def initial_order_lifts():
    # Coordinates are (L00,L11,L01,R00,R11,R01).
    left, left_residual = minimum_norm_lift((0, 0, 3, 0, 0, 0))
    right, right_residual = minimum_norm_lift((0, 0, 0, 0, 0, 3))
    return left, right, max(left_residual, right_residual)


def shared_order_lift():
    # One correction whose two local coarse views are identical.
    return minimum_norm_lift((0, 0, 3, 0, 0, 3))


def affine_projector(left_z, right_z):
    rows = []
    targets = []
    for index in range(6):
        unit = np.zeros((6, 6))
        unit[index, index] = 1.0
        rows.append(unit.reshape(-1))
        targets.append(1.0)
    for marginal, overlap in ((M_LEFT, left_z), (M_RIGHT, right_z)):
        target = 3.0 * np.asarray(((1.0, overlap), (overlap, 1.0)))
        for row in range(2):
            for col in range(2):
                coefficient = np.outer(marginal[row], marginal[col])
                rows.append(coefficient.reshape(-1))
                targets.append(target[row, col])
    design = np.asarray(rows)
    targets = np.asarray(targets)
    gram_inverse = np.linalg.pinv(design @ design.T, rcond=1e-12)

    def project(matrix):
        vector = matrix.reshape(-1)
        correction = design.T @ gram_inverse @ (targets - design @ vector)
        result = (vector + correction).reshape(6, 6)
        return (result + result.T) / 2.0

    return project


def psd_project(matrix):
    values, vectors = np.linalg.eigh((matrix + matrix.T) / 2.0)
    return (vectors * np.maximum(values, 0.0)) @ vectors.T


def dykstra_correlation(left_z, right_z, iterations=20000):
    affine = affine_projector(left_z, right_z)
    matrix = np.eye(6)
    affine_shift = np.zeros_like(matrix)
    psd_shift = np.zeros_like(matrix)
    for step in range(iterations):
        intermediate = affine(matrix + affine_shift)
        affine_shift = matrix + affine_shift - intermediate
        updated = psd_project(intermediate + psd_shift)
        psd_shift = intermediate + psd_shift - updated
        if max_abs(updated - matrix) < 1e-13:
            matrix = updated
            break
        matrix = updated
    affine_residual = max_abs(affine(matrix) - matrix)
    target_residual = max(
        max_abs(np.diag(matrix) - 1.0),
        max_abs(M_LEFT @ matrix @ M_LEFT.T
                - 3.0 * np.asarray(((1.0, left_z), (left_z, 1.0)))),
        max_abs(M_RIGHT @ matrix @ M_RIGHT.T
                - 3.0 * np.asarray(((1.0, right_z), (right_z, 1.0)))),
    )
    minimum_eigenvalue = float(np.min(np.linalg.eigvalsh(matrix)))
    return matrix, max(affine_residual, target_residual), minimum_eigenvalue, step + 1


def local_overlap(label):
    if label == (0, 0):
        return 1.0
    if label in ((1, 1), (2, 2)):
        return -0.5
    return 0.0


def pair_probabilities(diamond, scale, lam=0.5):
    retained = diamond.load("sewing_retained", "retained_information_rg.py")
    return diamond.probabilities(retained, scale, lam)


def markov_joint(pair_probability):
    result = np.zeros(len(LABELS3))
    for index, (h0, h1, h2) in enumerate(LABELS3):
        left = pair_probability[LABELS2.index((h0, h1))]
        right = pair_probability[LABELS2.index((h1, h2))]
        result[index] = 3.0 * left * right
    return result


def sparse_joint(pair_probability):
    high = pair_probability[LABELS2.index((0, 0))]
    low = pair_probability[LABELS2.index((0, 1))]
    result = np.zeros(len(LABELS3))
    for index, (h0, h1, h2) in enumerate(LABELS3):
        if h0 == h1 == h2:
            result[index] = high
        elif h0 != h1 and h2 != h1:
            result[index] = low / 2.0
    return result


def pair_marginal_residual(joint, pair_probability):
    left = np.zeros(9)
    right = np.zeros(9)
    for value, (h0, h1, h2) in zip(joint, LABELS3):
        left[LABELS2.index((h0, h1))] += value
        right[LABELS2.index((h1, h2))] += value
    return max(max_abs(left - pair_probability),
               max_abs(right - pair_probability))


def local_target(pair_probability, label):
    index = LABELS2.index(label)
    value = pair_probability[index]
    overlap = local_overlap(label)
    return value * np.asarray(((1.0, overlap), (overlap, 1.0))) / 2.0


def global_affine_data(joint, pair_probability):
    variable_count = len(LABELS3) * 36
    rows = []
    targets = []

    def block_coefficient(h_index, matrix):
        vector = np.zeros(variable_count)
        start = 36 * h_index
        vector[start:start + 36] = matrix.reshape(-1)
        return vector

    for h_index, probability in enumerate(joint):
        for order in range(6):
            unit = np.zeros((6, 6))
            unit[order, order] = 1.0
            rows.append(block_coefficient(h_index, unit))
            targets.append(probability / 6.0)

    for chart, marginal in (("left", M_LEFT), ("right", M_RIGHT)):
        for label in LABELS2:
            target = local_target(pair_probability, label)
            matching = [
                index for index, h in enumerate(LABELS3)
                if ((h[0], h[1]) if chart == "left" else (h[1], h[2]))
                == label
            ]
            for row in range(2):
                for col in range(2):
                    coefficient = np.zeros(variable_count)
                    coarse = np.outer(marginal[row], marginal[col])
                    for h_index in matching:
                        start = 36 * h_index
                        coefficient[start:start + 36] += coarse.reshape(-1)
                    rows.append(coefficient)
                    targets.append(target[row, col])
    design = np.asarray(rows)
    targets = np.asarray(targets)
    gram_inverse = np.linalg.pinv(design @ design.T, rcond=1e-11)
    return design, targets, gram_inverse


def project_global_psd(vector):
    blocks = vector.reshape(len(LABELS3), 6, 6)
    projected = np.zeros_like(blocks)
    for index, block in enumerate(blocks):
        projected[index] = psd_project(block)
    return projected.reshape(-1)


def global_dykstra(joint, pair_probability, iterations=12000):
    design, targets, gram_inverse = global_affine_data(
        joint, pair_probability
    )

    def affine(vector):
        return vector + design.T @ gram_inverse @ (targets - design @ vector)

    blocks = np.asarray([np.eye(6) * value / 6.0 for value in joint])
    vector = blocks.reshape(-1)
    affine_shift = np.zeros_like(vector)
    psd_shift = np.zeros_like(vector)
    for step in range(iterations):
        intermediate = affine(vector + affine_shift)
        affine_shift = vector + affine_shift - intermediate
        updated = project_global_psd(intermediate + psd_shift)
        psd_shift = intermediate + psd_shift - updated
        if max_abs(updated - vector) < 2e-13:
            vector = updated
            break
        vector = updated
    constraint_residual = max_abs(design @ vector - targets)
    blocks = vector.reshape(len(LABELS3), 6, 6)
    minimum_eigenvalue = min(
        float(np.min(np.linalg.eigvalsh(block))) for block in blocks
    )
    return blocks, constraint_residual, minimum_eigenvalue, step + 1


SHARED_LIFT = np.asarray([
    [0, 1/8, 1/8, 1/8, 1/8, 1/2],
    [1/8, 0, 1/2, 1/2, -1/4, 1/8],
    [1/8, 1/2, 0, -1/4, 1/2, 1/8],
    [1/8, 1/2, -1/4, 0, 1/2, 1/8],
    [1/8, -1/4, 1/2, 1/2, 0, 1/8],
    [1/2, 1/8, 1/8, 1/8, 1/8, 0],
], dtype=float)

C_POSITIVE = np.asarray([
    [1, 1/10, 1/10, 1/10, 1/10, 1],
    [1/10, 1, 2/5, 2/5, -1/5, 1/10],
    [1/10, 2/5, 1, -1/5, 2/5, 1/10],
    [1/10, 2/5, -1/5, 1, 2/5, 1/10],
    [1/10, -1/5, 2/5, 2/5, 1, 1/10],
    [1, 1/10, 1/10, 1/10, 1/10, 1],
], dtype=float)

C_NEGATIVE = np.eye(6) - SHARED_LIFT / 2.0


def reflection_permutation():
    event_map = {0: 2, 1: 1, 2: 0}
    return [PERMS.index(tuple(event_map[value] for value in permutation))
            for permutation in PERMS]


ORDER_REFLECTION = reflection_permutation()


def explicit_blocks(joint):
    blocks = []
    for probability, label in zip(joint, LABELS3):
        if label == (0, 0, 0):
            correlation = C_POSITIVE
        elif label in ((1, 1, 1), (2, 2, 2)):
            correlation = C_NEGATIVE
        else:
            correlation = np.eye(6)
        blocks.append(probability * correlation / 6.0)
    return np.asarray(blocks)


def full_kernel(blocks):
    size = len(LABELS3) * 6
    kernel = np.zeros((size, size), dtype=float)
    for index, block in enumerate(blocks):
        start = 6 * index
        kernel[start:start + 6, start:start + 6] = block
    return kernel


def local_history_indices(chart, order, label):
    marginal = M_LEFT if chart == "left" else M_RIGHT
    result = []
    for h_index, h in enumerate(LABELS3):
        visible = (h[0], h[1]) if chart == "left" else (h[1], h[2])
        if visible != label:
            continue
        for permutation in range(6):
            if marginal[order, permutation]:
                result.append(6 * h_index + permutation)
    return result


def pullback(kernel, chart):
    result = np.zeros((18, 18), dtype=float)
    index_sets = [
        local_history_indices(chart, order, label)
        for order in range(2) for label in LABELS2
    ]
    for left, left_indices in enumerate(index_sets):
        for right, right_indices in enumerate(index_sets):
            result[left, right] = np.sum(
                kernel[np.ix_(left_indices, right_indices)]
            )
    return result


def transformed_kernel(kernel, label_map, order_map):
    permutation = []
    for h in LABELS3:
        mapped_h = label_map(h)
        mapped_h_index = LABELS3.index(mapped_h)
        for order in range(6):
            permutation.append(6 * mapped_h_index + order_map[order])
    return kernel[np.ix_(permutation, permutation)]


def spectator_residual(kernel):
    probabilities = np.asarray((0.2, 0.3, 0.5))
    extended = np.kron(kernel, np.diag(probabilities))
    size = len(kernel)
    marginalized = np.zeros_like(kernel)
    for left in range(size):
        for right in range(size):
            marginalized[left, right] = sum(
                extended[3 * left + spectator, 3 * right + spectator]
                for spectator in range(3)
            )
    return max_abs(marginalized - kernel)


def homogeneous_null_perturbation():
    design = np.column_stack([coarse_coordinates(item) for item in OFFDIAG])
    _u, singular, vh = np.linalg.svd(design)
    rank = int(np.sum(singular > 1e-11))
    reflection = np.eye(6)[ORDER_REFLECTION]
    for coefficients in vh[rank:]:
        matrix = sum(value * item for value, item in zip(coefficients, OFFDIAG))
        matrix = (matrix + reflection @ matrix @ reflection.T) / 2.0
        if np.linalg.norm(matrix) > 1e-8:
            matrix /= np.linalg.norm(matrix, 2)
            return matrix, 15 - rank
    raise RuntimeError("no reflection-invariant homogeneous perturbation")


def main():
    diamond = load("diamond_kernel", "decorated_diamond_decoherence_kernel.py")
    retained = diamond.load("sewing_retained_main", "retained_information_rg.py")
    overlap = np.asarray([local_overlap(label) for label in LABELS2])
    reflection_matrix = np.eye(6)[ORDER_REFLECTION]
    block_residual = max(
        max_abs(M_LEFT @ C_POSITIVE @ M_LEFT.T
                - 3 * np.asarray(((1, 1), (1, 1)))),
        max_abs(M_RIGHT @ C_POSITIVE @ M_RIGHT.T
                - 3 * np.asarray(((1, 1), (1, 1)))),
        max_abs(M_LEFT @ C_NEGATIVE @ M_LEFT.T
                - 3 * np.asarray(((1, -0.5), (-0.5, 1)))),
        max_abs(M_RIGHT @ C_NEGATIVE @ M_RIGHT.T
                - 3 * np.asarray(((1, -0.5), (-0.5, 1)))),
        max_abs(reflection_matrix @ C_POSITIVE @ reflection_matrix.T
                - C_POSITIVE),
        max_abs(reflection_matrix @ C_NEGATIVE @ reflection_matrix.T
                - C_NEGATIVE),
    )
    block_minimum = min(
        float(np.min(np.linalg.eigvalsh(C_POSITIVE))),
        float(np.min(np.linalg.eigvalsh(C_NEGATIVE))),
    )

    null_matrix, null_dimension = homogeneous_null_perturbation()
    alternative_negative = C_NEGATIVE + 0.1 * null_matrix
    alternative_residual = max(
        max_abs(np.diag(alternative_negative) - 1.0),
        max_abs(M_LEFT @ alternative_negative @ M_LEFT.T
                - M_LEFT @ C_NEGATIVE @ M_LEFT.T),
        max_abs(M_RIGHT @ alternative_negative @ M_RIGHT.T
                - M_RIGHT @ C_NEGATIVE @ M_RIGHT.T),
        max_abs(reflection_matrix @ alternative_negative
                @ reflection_matrix.T - alternative_negative),
    )
    alternative_minimum = float(np.min(np.linalg.eigvalsh(
        alternative_negative
    )))

    rows = []
    for scale in (0.10, 0.57, 2.00):
        pair_probability = diamond.probabilities(retained, scale, 0.5)
        joint = sparse_joint(pair_probability)
        blocks = explicit_blocks(joint)
        kernel = full_kernel(blocks)
        local = diamond.build_kernel(pair_probability, overlap)

        reflection = transformed_kernel(
            kernel, lambda h: (h[2], h[1], h[0]), ORDER_REFLECTION
        )
        conjugation = transformed_kernel(
            kernel, lambda h: tuple((-value) % MOD for value in h),
            list(range(6)),
        )
        minimum = min(float(np.min(np.linalg.eigvalsh(block)))
                      for block in blocks)
        row = {
            "scale": scale,
            "joint_normalization_residual": abs(float(np.sum(joint)) - 1.0),
            "joint_pair_marginal_residual": pair_marginal_residual(
                joint, pair_probability
            ),
            "joint_support_size": int(np.count_nonzero(joint > TOL)),
            "kernel_normalization_residual": abs(float(np.sum(kernel)) - 1.0),
            "minimum_eigenvalue": minimum,
            "diagonal_residual": max_abs(
                np.diag(kernel) - np.repeat(joint / 6.0, 6)
            ),
            "left_pullback_residual": max_abs(pullback(kernel, "left") - local),
            "right_pullback_residual": max_abs(pullback(kernel, "right") - local),
            "reflection_residual": max_abs(reflection - kernel),
            "conjugation_residual": max_abs(conjugation - kernel),
            "spectator_marginal_residual": spectator_residual(kernel),
            "maximum_offdiagonal": max_abs(kernel - np.diag(np.diag(kernel))),
        }
        rows.append(row)
        print(
            "scale=%.2f pullL=%.2e pullR=%.2e minEig=% .2e norm=%.2e" %
            (scale, row["left_pullback_residual"],
             row["right_pullback_residual"], minimum,
             row["kernel_normalization_residual"])
        )

    maximum_residual = max(
        block_residual, alternative_residual,
        *[
            max(row["joint_normalization_residual"],
                row["joint_pair_marginal_residual"],
                row["kernel_normalization_residual"],
                row["diagonal_residual"], row["left_pullback_residual"],
                row["right_pullback_residual"], row["reflection_residual"],
                row["conjugation_residual"],
                row["spectator_marginal_residual"],
                max(0.0, -row["minimum_eigenvalue"]))
            for row in rows
        ],
    )
    mixed_pointwise_pairs = sum(
        local_overlap((h[0], h[1])) != local_overlap((h[1], h[2]))
        for h in LABELS3
    )
    decision = {
        "explicit_global_extension_exists": maximum_residual < TOL,
        "maximum_gate_residual": maximum_residual,
        "local_kernels_reproduced_exactly": all(
            max(row["left_pullback_residual"], row["right_pullback_residual"])
            < TOL for row in rows
        ),
        "strongly_positive": block_minimum > -TOL,
        "reflection_and_conjugation_covariant": all(
            max(row["reflection_residual"], row["conjugation_residual"]) < TOL
            for row in rows
        ),
        "spectator_independent": all(
            row["spectator_marginal_residual"] < TOL for row in rows
        ),
        "global_extension_unique": False,
        "geometric_backreaction_established": False,
    }
    result = {
        "experiment": "two-overlapping-diamond decoherence-functional sewing",
        "history_space": "six orders of A,B,C x global Z3^3 interface",
        "local_charts": ["(h0,h1) with relative order AB",
                         "(h1,h2) with relative order BC"],
        "fiber_product_joint": (
            "p(aaa)=p_high; p(h0,h1,h2)=p_low/2 when h0!=h1 and h2!=h1; "
            "zero otherwise"
        ),
        "order_block_residual": block_residual,
        "order_block_minimum_eigenvalue": block_minimum,
        "naive_pointwise_lift_obstruction": {
            "identity": (
                "sum(M_L C M_L^T)=sum(C)=sum(M_R C M_R^T), hence a "
                "pointwise local lift requires z_L=z_R"
            ),
            "global_labels_with_zL_not_equal_zR": mixed_pointwise_pairs,
            "total_global_labels": len(LABELS3),
        },
        "nonuniqueness_certificate": {
            "homogeneous_order_lift_null_dimension": null_dimension,
            "reflection_invariant_perturbation_size": 0.1,
            "alternative_constraint_residual": alternative_residual,
            "alternative_minimum_eigenvalue": alternative_minimum,
            "classical_joint_transportation_dimension_before_symmetry": 12,
        },
        "rows": rows,
        "decision": decision,
        "scope": (
            "existence and local cylinder consistency on two overlapping "
            "diamonds; the fiber-product joint and global Gram representative "
            "are not uniquely selected, and no alternative-geometry growth "
            "weights are modified"
        ),
    }
    (HERE / "overlapping_diamond_decoherence_sewing.json").write_text(
        json.dumps(result, indent=2), encoding="utf-8"
    )
    print("=== decision ===")
    print(json.dumps(decision, indent=2))
    if not decision["explicit_global_extension_exists"]:
        raise AssertionError("explicit overlapping-diamond sewing failed")


if __name__ == "__main__":
    main()
