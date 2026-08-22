"""Three-diamond associativity for the decorated decoherence functional.

Four incomparable births A,B,C,D have 24 global linear extensions.  The two
overlapping two-diamond windows ABC and BCD must both pull back to the same
previously certified six-order kernel.  Conserved interfaces form overlapping
charts (h0,h1), (h1,h2), (h2,h3) in Z3^4.
"""

from __future__ import annotations

import importlib.util
import itertools
import json
from pathlib import Path

import numpy as np


HERE = Path(__file__).resolve().parent
MOD = 3
TOL = 3e-9
PERMS4 = tuple(itertools.permutations(range(4)))
LABELS4 = tuple(itertools.product(range(MOD), repeat=4))


def load(name, filename):
    spec = importlib.util.spec_from_file_location(name, HERE / filename)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def max_abs(value):
    return float(np.max(np.abs(value)))


def restriction_map(three, subset):
    matrix = np.zeros((6, 24))
    relabel = {value: index for index, value in enumerate(subset)}
    for global_index, permutation in enumerate(PERMS4):
        restricted = tuple(relabel[value] for value in permutation
                           if value in subset)
        matrix[three.PERMS.index(restricted), global_index] = 1.0
    return matrix


def affine_projector(left, right, target):
    rows = []
    targets = []
    for index in range(24):
        unit = np.zeros((24, 24))
        unit[index, index] = 1.0
        rows.append(unit.reshape(-1))
        targets.append(1.0)
    for marginal in (left, right):
        for row in range(6):
            for col in range(6):
                rows.append(np.outer(marginal[row], marginal[col]).reshape(-1))
                targets.append(4.0 * target[row, col])
    design = np.asarray(rows)
    targets = np.asarray(targets)
    gram_inverse = np.linalg.pinv(design @ design.T, rcond=1e-11)

    def project(matrix):
        vector = matrix.reshape(-1)
        vector += design.T @ gram_inverse @ (targets - design @ vector)
        result = vector.reshape(24, 24)
        return (result + result.T) / 2.0

    return project, design, targets


def psd_project(matrix):
    values, vectors = np.linalg.eigh((matrix + matrix.T) / 2.0)
    return (vectors * np.maximum(values, 0.0)) @ vectors.T


def dykstra_extension(left, right, target, iterations=30000):
    affine, design, targets = affine_projector(left, right, target)
    matrix = np.eye(24)
    affine_shift = np.zeros_like(matrix)
    psd_shift = np.zeros_like(matrix)
    for step in range(iterations):
        intermediate = affine(matrix + affine_shift)
        affine_shift = matrix + affine_shift - intermediate
        updated = psd_project(intermediate + psd_shift)
        psd_shift = intermediate + psd_shift - updated
        if max_abs(updated - matrix) < 2e-13:
            matrix = updated
            break
        matrix = updated
    constraint = max_abs(design @ matrix.reshape(-1) - targets)
    minimum = float(np.min(np.linalg.eigvalsh(matrix)))
    return matrix, constraint, minimum, step + 1


def kernel_support_obstruction(left, right, target):
    values, vectors = np.linalg.eigh(target)
    null = vectors[:, values < 1e-10]
    if null.shape[1]:
        forced = np.column_stack([
            *[left.T @ null[:, index] for index in range(null.shape[1])],
            *[right.T @ null[:, index] for index in range(null.shape[1])],
        ])
        u, singular, _vh = np.linalg.svd(forced, full_matrices=True)
        forced_rank = int(np.sum(singular > 1e-10))
        complement = u[:, forced_rank:]
    else:
        forced_rank = 0
        complement = np.eye(24)
    basis = []
    dimension = complement.shape[1]
    for row in range(dimension):
        for col in range(row, dimension):
            unit = np.zeros((dimension, dimension))
            unit[row, col] = 1.0
            if col != row:
                unit[col, row] = 1.0
            basis.append(complement @ unit @ complement.T)
    _project, design, targets = affine_projector(left, right, target)
    reduced_design = np.column_stack([
        design @ item.reshape(-1) for item in basis
    ])
    coefficients = np.linalg.lstsq(reduced_design, targets, rcond=None)[0]
    residual = max_abs(reduced_design @ coefficients - targets)
    candidate = sum(value * item for value, item in zip(coefficients, basis))
    return {
        "target_eigenvalues": values,
        "target_nullity": null.shape[1],
        "forced_global_kernel_rank": forced_rank,
        "allowed_global_support_dimension": dimension,
        "linear_residual_after_forced_kernel": residual,
        "least_squares_minimum_eigenvalue": float(
            np.min(np.linalg.eigvalsh(candidate))
        ),
        "complement": complement,
    }


def reduced_dykstra_extension(left, right, target, iterations=30000):
    support = kernel_support_obstruction(left, right, target)
    complement = support["complement"]
    _project, design, targets = affine_projector(left, right, target)
    reduced_rows = []
    for row in design:
        operator = row.reshape(24, 24)
        reduced_rows.append((complement.T @ operator @ complement).reshape(-1))
    reduced_design = np.asarray(reduced_rows)
    gram_inverse = np.linalg.pinv(
        reduced_design @ reduced_design.T, rcond=1e-11
    )

    def affine(matrix):
        vector = matrix.reshape(-1)
        vector += reduced_design.T @ gram_inverse @ (
            targets - reduced_design @ vector
        )
        result = vector.reshape(matrix.shape)
        return (result + result.T) / 2.0

    dimension = complement.shape[1]
    matrix = np.eye(dimension)
    affine_shift = np.zeros_like(matrix)
    psd_shift = np.zeros_like(matrix)
    for step in range(iterations):
        intermediate = affine(matrix + affine_shift)
        affine_shift = matrix + affine_shift - intermediate
        updated = psd_project(intermediate + psd_shift)
        psd_shift = intermediate + psd_shift - updated
        if max_abs(updated - matrix) < 2e-13:
            matrix = updated
            break
        matrix = updated
    global_matrix = complement @ matrix @ complement.T
    constraint = max_abs(design @ global_matrix.reshape(-1) - targets)
    minimum = float(np.min(np.linalg.eigvalsh(matrix)))
    support.pop("complement")
    return global_matrix, constraint, minimum, step + 1, support


def three_joint(three, pair_probability):
    return three.sparse_joint(pair_probability)


def four_joint(pair_probability, labels2):
    high = pair_probability[labels2.index((0, 0))]
    low = pair_probability[labels2.index((0, 1))]
    result = np.zeros(len(LABELS4))
    for index, label in enumerate(LABELS4):
        if len(set(label)) == 1:
            result[index] = high
        elif all(label[position] != label[position + 1]
                 for position in range(3)):
            result[index] = low / 4.0
    return result


def three_type(three, label):
    if label == (0, 0, 0):
        return three.C_POSITIVE
    if label in ((1, 1, 1), (2, 2, 2)):
        return three.C_NEGATIVE
    return np.eye(6)


def four_type(label, extensions):
    if label == (0, 0, 0, 0):
        return extensions["positive"]
    if label in ((1, 1, 1, 1), (2, 2, 2, 2)):
        return extensions["negative"]
    return extensions["zero"]


def two_window_pullback(blocks, marginal, side):
    result = []
    for label in itertools.product(range(MOD), repeat=3):
        selected = []
        for index, global_label in enumerate(LABELS4):
            visible = global_label[:3] if side == "left" else global_label[1:]
            if visible == label:
                selected.append(index)
        result.append(sum(
            marginal @ blocks[index] @ marginal.T for index in selected
        ))
    return tuple(result)


def pair_order_map(first, second):
    matrix = np.zeros((2, 24))
    for index, permutation in enumerate(PERMS4):
        order = int(permutation.index(first) > permutation.index(second))
        matrix[order, index] = 1.0
    return matrix


def one_window_pullback(blocks, first, second, coordinate):
    marginal = pair_order_map(first, second)
    result = []
    for label in itertools.product(range(MOD), repeat=2):
        selected = [
            index for index, global_label in enumerate(LABELS4)
            if (global_label[coordinate], global_label[coordinate + 1]) == label
        ]
        result.append(sum(
            marginal @ blocks[index] @ marginal.T for index in selected
        ))
    return tuple(result)


def order_reflection():
    event_map = {0: 3, 1: 2, 2: 1, 3: 0}
    mapping = [
        PERMS4.index(tuple(event_map[value] for value in permutation))
        for permutation in PERMS4
    ]
    return np.eye(24)[mapping]


def symmetric_homogeneous_perturbation(left, right):
    _project, design, _targets = affine_projector(left, right, np.eye(6))
    basis = []
    for row in range(24):
        for col in range(row, 24):
            unit = np.zeros((24, 24))
            unit[row, col] = 1.0
            if col != row:
                unit[col, row] = 1.0
            basis.append(unit)
    reduced = np.column_stack([
        design @ item.reshape(-1) for item in basis
    ])
    _u, singular, vh = np.linalg.svd(reduced, full_matrices=True)
    rank = int(np.sum(singular > 1e-10))
    reflection = order_reflection()
    for coefficients in vh[rank:]:
        matrix = sum(value * item for value, item in zip(coefficients, basis))
        matrix = (matrix + reflection @ matrix @ reflection.T) / 2.0
        if np.linalg.norm(matrix) > 1e-8:
            matrix /= np.linalg.norm(matrix, 2)
            return matrix, len(basis) - rank, max_abs(
                design @ matrix.reshape(-1)
            )
    raise RuntimeError("no reflection-invariant homogeneous perturbation")


def main():
    three = load("two_diamond", "overlapping_diamond_decoherence_sewing.py")
    diamond = load("one_diamond", "decorated_diamond_decoherence_kernel.py")
    retained = diamond.load("associativity_retained", "retained_information_rg.py")
    left = restriction_map(three, (0, 1, 2))
    right = restriction_map(three, (1, 2, 3))
    targets = {
        "positive": three.C_POSITIVE,
        "negative": three.C_NEGATIVE,
        "zero": np.eye(6),
    }
    extensions = {}
    extension_rows = {}
    for name, target in targets.items():
        obstruction = kernel_support_obstruction(left, right, target)
        print("%-8s localEig=%s forcedKer=%d support=%d linear=%.3e lsEig=% .3e" %
              (name, np.round(obstruction["target_eigenvalues"], 6),
               obstruction["forced_global_kernel_rank"],
               obstruction["allowed_global_support_dimension"],
               obstruction["linear_residual_after_forced_kernel"],
               obstruction["least_squares_minimum_eigenvalue"]))
        matrix, residual, minimum, steps, support = reduced_dykstra_extension(
            left, right, target
        )
        extensions[name] = matrix
        extension_rows[name] = {
            key: (value.tolist() if isinstance(value, np.ndarray) else value)
            for key, value in support.items()
        }
        extension_rows[name].update({
            "constraint_residual": residual,
            "minimum_eigenvalue_on_allowed_support": minimum,
            "global_minimum_eigenvalue": float(
                np.min(np.linalg.eigvalsh(matrix))
            ),
            "iterations": steps,
            "diagonal_residual": max_abs(np.diag(matrix) - 1.0),
        })
        print("%-8s residual=%.3e minEig=% .3e steps=%d" %
              (name, residual, minimum, steps))

    # Does the previously exhibited two-diamond invisible perturbation extend?
    local_null, _local_null_dimension = three.homogeneous_null_perturbation()
    alternative_target = three.C_NEGATIVE + 0.1 * local_null
    alternative, alternative_residual, alternative_minimum, alternative_steps, _ = (
        reduced_dykstra_extension(left, right, alternative_target)
    )

    global_null, global_null_dimension, global_null_residual = (
        symmetric_homogeneous_perturbation(left, right)
    )
    alternative_global = extensions["negative"] + 0.1 * global_null
    alternative_global_minimum = float(np.min(np.linalg.eigvalsh(
        alternative_global
    )))
    reflection = order_reflection()
    reflection_residual = max(
        max_abs(reflection @ matrix @ reflection.T - matrix)
        for matrix in extensions.values()
    )

    rows = []
    for scale in (0.10, 0.57, 2.00):
        pair_probability = diamond.probabilities(retained, scale, 0.5)
        joint3 = three_joint(three, pair_probability)
        joint4 = four_joint(pair_probability, three.LABELS2)

        left_associative = np.zeros_like(joint4)
        right_associative = np.zeros_like(joint4)
        for index, label in enumerate(LABELS4):
            first = joint3[three.LABELS3.index(label[:3])]
            second = joint3[three.LABELS3.index(label[1:])]
            shared = pair_probability[three.LABELS2.index(label[1:3])]
            left_associative[index] = first * second / shared
            right_associative[index] = second * first / shared

        blocks = np.asarray([
            probability * four_type(label, extensions) / 24.0
            for probability, label in zip(joint4, LABELS4)
        ])
        left_blocks = two_window_pullback(blocks, left, "left")
        right_blocks = two_window_pullback(blocks, right, "right")
        target_two = tuple(
            joint3[index] * three_type(three, label) / 6.0
            for index, label in enumerate(three.LABELS3)
        )
        left_residual = max(
            max_abs(actual - target)
            for actual, target in zip(left_blocks, target_two)
        )
        right_residual = max(
            max_abs(actual - target)
            for actual, target in zip(right_blocks, target_two)
        )

        overlap = np.asarray([three.local_overlap(label)
                              for label in three.LABELS2])
        target_one = tuple(
            pair_probability[index]
            * np.asarray(((1.0, overlap[index]),
                          (overlap[index], 1.0))) / 2.0
            for index in range(9)
        )
        one_residuals = []
        for first, second, coordinate in ((0, 1, 0), (1, 2, 1), (2, 3, 2)):
            actual = one_window_pullback(
                blocks, first, second, coordinate
            )
            one_residuals.append(max(
                max_abs(item - target)
                for item, target in zip(actual, target_one)
            ))

        normalization = abs(sum(float(np.sum(block)) for block in blocks) - 1.0)
        minimum = min(float(np.min(np.linalg.eigvalsh(block)))
                      for block in blocks)
        row = {
            "scale": scale,
            "four_joint_normalization_residual": abs(float(np.sum(joint4)) - 1),
            "four_joint_support_size": int(np.count_nonzero(joint4 > TOL)),
            "left_associative_joint_residual": max_abs(left_associative - joint4),
            "right_associative_joint_residual": max_abs(right_associative - joint4),
            "two_sewing_orders_residual": max_abs(
                left_associative - right_associative
            ),
            "left_two_diamond_pullback_residual": left_residual,
            "right_two_diamond_pullback_residual": right_residual,
            "three_one_diamond_pullback_residuals": one_residuals,
            "kernel_normalization_residual": normalization,
            "minimum_eigenvalue": minimum,
            "maximum_offdiagonal": max(
                max_abs(block - np.diag(np.diag(block))) for block in blocks
            ),
        }
        rows.append(row)
        print("scale=%.2f assoc=%.2e two=(%.2e,%.2e) one=%.2e min=% .2e" %
              (scale, row["two_sewing_orders_residual"], left_residual,
               right_residual, max(one_residuals), minimum))

    maximum_residual = max(
        reflection_residual, global_null_residual,
        alternative_residual,
        *[
            max(data["constraint_residual"], data["diagonal_residual"],
                max(0.0, -data["global_minimum_eigenvalue"]))
            for data in extension_rows.values()
        ],
        *[
            max(row["four_joint_normalization_residual"],
                row["left_associative_joint_residual"],
                row["right_associative_joint_residual"],
                row["two_sewing_orders_residual"],
                row["left_two_diamond_pullback_residual"],
                row["right_two_diamond_pullback_residual"],
                max(row["three_one_diamond_pullback_residuals"]),
                row["kernel_normalization_residual"],
                max(0.0, -row["minimum_eigenvalue"]))
            for row in rows
        ],
    )
    decision = {
        "three_diamond_associative_extension_exists": maximum_residual < TOL,
        "maximum_gate_residual": maximum_residual,
        "both_two_diamond_windows_recovered": all(
            max(row["left_two_diamond_pullback_residual"],
                row["right_two_diamond_pullback_residual"]) < TOL
            for row in rows
        ),
        "shared_middle_diamond_path_independent": all(
            row["three_one_diamond_pullback_residuals"][1] < TOL
            for row in rows
        ),
        "strongly_positive": all(row["minimum_eigenvalue"] > -TOL
                                 for row in rows),
        "two_diamond_invisible_perturbation_extends": (
            alternative_residual < TOL and alternative_minimum > -TOL
        ),
        "associativity_selects_unique_global_kernel": False,
        "geometric_backreaction_established": False,
    }
    result = {
        "experiment": "three-diamond decoherence-functional associativity",
        "history_space": "24 orders of A,B,C,D x global Z3^4 interface",
        "four_interface_joint": (
            "p(aaaa)=p_high; p(h0,h1,h2,h3)=p_low/4 when every adjacent "
            "pair differs; zero otherwise"
        ),
        "order_extensions": extension_rows,
        "reflection_residual": reflection_residual,
        "nonuniqueness": {
            "two_diamond_alternative_extension_residual": alternative_residual,
            "two_diamond_alternative_support_minimum_eigenvalue": alternative_minimum,
            "two_diamond_alternative_iterations": alternative_steps,
            "global_homogeneous_symmetric_dimension": global_null_dimension,
            "global_reflection_invariant_null_residual": global_null_residual,
            "global_perturbation_size": 0.1,
            "global_perturbed_minimum_eigenvalue": alternative_global_minimum,
        },
        "rows": rows,
        "decision": decision,
        "scope": (
            "associative/projective consistency through three adjacent "
            "decorated diamonds; no uniqueness and no competition between "
            "different geometric children"
        ),
    }
    (HERE / "three_diamond_decoherence_associativity.json").write_text(
        json.dumps(result, indent=2), encoding="utf-8"
    )
    print("=== decision ===")
    print(json.dumps(decision, indent=2))
    if not decision["three_diamond_associative_extension_exists"]:
        raise AssertionError("three-diamond associativity gate failed")


if __name__ == "__main__":
    main()
