"""Exact-linear audit of the right kernel selected by the rank-9 search."""

import importlib.util
import json
import os
from pathlib import Path

import numpy as np


HERE = Path(__file__).resolve().parent


def load(name, filename):
    spec = importlib.util.spec_from_file_location(name, HERE / filename)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def symmetric_basis(dimension):
    basis = []
    for row in range(dimension):
        for col in range(row, dimension):
            matrix = np.zeros((dimension, dimension))
            matrix[row, col] = 1.0
            matrix[col, row] = 1.0
            if row == col:
                matrix[row, col] = 1.0
            basis.append(matrix)
    return np.asarray(basis)


def unfolding_index_map(comb, permutations):
    indices = np.arange(24 * 24).reshape(24, 24)
    coded, dimensions = comb.coded_matrix(indices, permutations)
    tensor = coded.reshape(*dimensions, *dimensions)
    interleaved = []
    for site in range(len(dimensions)):
        interleaved.extend((site, len(dimensions) + site))
    return np.transpose(tensor, interleaved).reshape(36, 16)


def unfold(comb, matrix, permutations):
    return matrix.reshape(-1)[unfolding_index_map(comb, permutations)]


def forced_support(two, left, right):
    null2 = np.asarray((1.0, -1.0))
    local = [two.M_LEFT.T @ null2, two.M_RIGHT.T @ null2]
    forced = np.column_stack([
        window.T @ vector for window in (left, right) for vector in local
    ])
    u, singular, _vh = np.linalg.svd(forced, full_matrices=True)
    rank = int(np.sum(singular > 1e-10))
    return u[:, rank:], rank


def residual_chunks(c, kernel, two, three, left, right, comb):
    c3_left = left @ c @ left.T / 4.0
    c3_right = right @ c @ right.T / 4.0
    target = np.ones((2, 2))
    return {
        "c4_diagonal": np.diag(c) - 1.0,
        "window_agreement": (c3_left - c3_right).reshape(-1),
        "c3_diagonal": np.diag(c3_left) - 1.0,
        "left_local": (
            two.M_LEFT @ c3_left @ two.M_LEFT.T - 3.0 * target
        ).reshape(-1),
        "right_local": (
            two.M_RIGHT @ c3_left @ two.M_RIGHT.T - 3.0 * target
        ).reshape(-1),
        "reflection": (
            three.order_reflection() @ c @ three.order_reflection().T - c
        ).reshape(-1),
        "fixed_right_kernel": (unfold(comb, c, three.PERMS4) @ kernel).reshape(-1),
    }


def main():
    two = load("linear_two", "overlapping_diamond_decoherence_sewing.py")
    three = load("linear_three", "three_diamond_decoherence_associativity.py")
    comb = load("linear_comb", "finite_memory_comb_realization.py")
    left = three.restriction_map(two, (0, 1, 2))
    right = three.restriction_map(two, (1, 2, 3))
    candidate_path = HERE / os.environ.get(
        "CST_CANDIDATE",
        "coherent_mpo_bond9_positive_best_candidates.npz",
    )
    candidate = np.load(candidate_path)["positive_c4"]
    candidate_x = unfold(comb, candidate, three.PERMS4)
    _u, singular, vh = np.linalg.svd(candidate_x, full_matrices=True)
    kernel = vh[9:].T

    support, forced_rank = forced_support(two, left, right)
    reduced_basis = np.asarray([
        support @ item @ support.T for item in symmetric_basis(support.shape[1])
    ])
    zero = np.zeros((24, 24))
    base = residual_chunks(zero, kernel, two, three, left, right, comb)
    names = list(base)
    slices = {}
    offset = 0
    for name in names:
        size = base[name].size
        slices[name] = slice(offset, offset + size)
        offset += size
    base_vector = np.concatenate([base[name] for name in names])
    design = np.column_stack([
        np.concatenate([
            residual_chunks(item, kernel, two, three, left, right, comb)[name]
            - base[name]
            for name in names
        ])
        for item in reduced_basis
    ])
    coefficients, *_ = np.linalg.lstsq(design, -base_vector, rcond=None)
    residual = design @ coefficients + base_vector
    candidate_exact_affine = np.tensordot(coefficients, reduced_basis, axes=(0, 0))
    per_constraint = {
        name: float(np.max(np.abs(residual[section])))
        for name, section in slices.items()
    }
    result = {
        "experiment": "fixed rank-9 right-kernel exact-linear audit",
        "candidate_file": candidate_path.name,
        "candidate_unfolding_rank": int(np.sum(singular > 1e-8)),
        "candidate_kernel_dimension": int(kernel.shape[1]),
        "candidate_nonzero_singular_values": singular[:9].tolist(),
        "forced_face_kernel_rank": forced_rank,
        "forced_face_support_dimension": int(support.shape[1]),
        "reduced_symmetric_variable_count": int(len(reduced_basis)),
        "design_rank": int(np.linalg.matrix_rank(design, tol=1e-9)),
        "maximum_linear_residual": float(np.max(np.abs(residual))),
        "rms_linear_residual": float(np.sqrt(np.mean(residual * residual))),
        "per_constraint_maximum_residual": per_constraint,
        "least_squares_matrix_minimum_eigenvalue": float(
            np.min(np.linalg.eigvalsh(candidate_exact_affine))
        ),
    }
    result["candidate_kernel_linearly_excluded"] = bool(
        result["maximum_linear_residual"] > 2e-8
    )
    result["global_rank9_excluded"] = False
    result["scope"] = (
        "This is an algebraic exclusion of one seven-plane. Global rank-9 "
        "exclusion would require all seven-planes or a separate rank theorem."
    )
    output_suffix = candidate_path.stem.replace(
        "coherent_mpo_bond9_positive_best_candidates", ""
    )
    (HERE / f"constructive_rank9_kernel_linear_audit{output_suffix}.json").write_text(
        json.dumps(result, indent=2), encoding="utf-8"
    )
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
