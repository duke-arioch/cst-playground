"""Attempt an affine/facial certificate that constructive coherent MPO rank >= 10.

The positive one-diamond target is rank one.  Positivity then forces explicit
kernel vectors at the three- and four-event levels.  We reduce to that exposed
PSD face, construct the complete remaining affine matrix space, and test
whether a rank-ten compression of the canonical second Lehmer unfolding is
fixed throughout the space.

A fixed full-rank 10x10 compression would be a rigorous rank lower bound.
Failure to find one is only a failure of this certificate family.
"""

import importlib.util
import json
from pathlib import Path

import numpy as np


HERE = Path(__file__).resolve().parent
TOL = 2e-9


def load(name, filename):
    spec = importlib.util.spec_from_file_location(name, HERE / filename)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def symmetric_basis(dimension):
    basis = []
    labels = []
    for row in range(dimension):
        for col in range(row, dimension):
            matrix = np.zeros((dimension, dimension))
            matrix[row, col] = 1.0
            matrix[col, row] = 1.0
            if row == col:
                matrix[row, col] = 1.0
            basis.append(matrix)
            labels.append((row, col))
    return np.asarray(basis), labels


def unfolding_from_original(comb, matrix, permutations):
    coded, dimensions = comb.coded_matrix(matrix, permutations)
    tensor = coded.reshape(*dimensions, *dimensions)
    interleaved = []
    for site in range(len(dimensions)):
        interleaved.extend((site, len(dimensions) + site))
    tensor = np.transpose(tensor, interleaved)
    physical = [dimension * dimension for dimension in dimensions]
    return tensor.reshape(physical[0] * physical[1], physical[2])


def constraint_vector(matrix, two, three, left, right, forced):
    c3_left = left @ matrix @ left.T / 4.0
    c3_right = right @ matrix @ right.T / 4.0
    reflection = three.order_reflection()
    target = np.ones((2, 2))
    chunks = [
        np.diag(matrix) - 1.0,
        (c3_left - c3_right).reshape(-1),
        np.diag(c3_left) - 1.0,
        (two.M_LEFT @ c3_left @ two.M_LEFT.T - 3.0 * target).reshape(-1),
        (two.M_RIGHT @ c3_left @ two.M_RIGHT.T - 3.0 * target).reshape(-1),
        (reflection @ matrix @ reflection.T - matrix).reshape(-1),
    ]
    # On a PSD matrix, v^T C v=0 implies C v=0.  The vectors below are
    # therefore exact consequences of the constructive rank-one marginal.
    chunks.extend((matrix @ vector).reshape(-1) for vector in forced)
    return np.concatenate(chunks)


def forced_kernel_vectors(two, left, right):
    null2 = np.asarray((1.0, -1.0))
    local = [two.M_LEFT.T @ null2, two.M_RIGHT.T @ null2]
    vectors = [window.T @ vector for window in (left, right) for vector in local]
    matrix = np.column_stack(vectors)
    u, singular, _vh = np.linalg.svd(matrix, full_matrices=False)
    rank = int(np.sum(singular > 1e-10))
    return [u[:, index] for index in range(rank)], singular


def nullspace(matrix, tolerance=1e-10):
    u, singular, vh = np.linalg.svd(matrix, full_matrices=True)
    threshold = tolerance * max(matrix.shape) * (singular[0] if singular.size else 1.0)
    rank = int(np.sum(singular > threshold))
    return vh[rank:].T, rank, singular


def fixed_coordinate_bicliques(x0, variations, tolerance=1e-10):
    movement = np.max(np.abs(variations), axis=0) if len(variations) else np.zeros_like(x0)
    fixed = movement < tolerance
    candidates = []
    # Every subset of the sixteen columns is affordable.  For a column set,
    # take all rows on which all selected entries are fixed.
    for mask in range(1, 1 << x0.shape[1]):
        columns = [index for index in range(x0.shape[1]) if mask & (1 << index)]
        if len(columns) < 2:
            continue
        rows = np.flatnonzero(np.all(fixed[:, columns], axis=1))
        if not len(rows):
            continue
        rank = int(np.linalg.matrix_rank(x0[np.ix_(rows, columns)], tol=1e-9))
        candidates.append((rank, len(rows), len(columns), rows, columns))
    candidates.sort(key=lambda item: (item[0], min(item[1], item[2])), reverse=True)
    best = candidates[0] if candidates else (0, 0, 0, np.asarray([], int), [])
    return {
        "fixed_entry_count": int(np.sum(fixed)),
        "best_fixed_coordinate_rank": best[0],
        "best_fixed_coordinate_rows": best[3].tolist(),
        "best_fixed_coordinate_columns": list(best[4]),
        "best_fixed_coordinate_shape": [best[1], best[2]],
    }


def parity_bases(dimension):
    symmetric = []
    antisymmetric = []
    for row in range(dimension):
        for col in range(row, dimension):
            vector = np.zeros(dimension * dimension)
            if row == col:
                vector[row * dimension + col] = 1.0
            else:
                vector[row * dimension + col] = 1.0 / np.sqrt(2.0)
                vector[col * dimension + row] = 1.0 / np.sqrt(2.0)
            symmetric.append(vector)
    for row in range(dimension):
        for col in range(row + 1, dimension):
            vector = np.zeros(dimension * dimension)
            vector[row * dimension + col] = 1.0 / np.sqrt(2.0)
            vector[col * dimension + row] = -1.0 / np.sqrt(2.0)
            antisymmetric.append(vector)
    return np.column_stack(symmetric), np.column_stack(antisymmetric)


def main():
    two = load("rank_two", "overlapping_diamond_decoherence_sewing.py")
    three = load("rank_three", "three_diamond_decoherence_associativity.py")
    comb = load("rank_comb", "finite_memory_comb_realization.py")
    left = three.restriction_map(two, (0, 1, 2))
    right = three.restriction_map(two, (1, 2, 3))
    forced, forced_singular = forced_kernel_vectors(two, left, right)

    basis, _labels = symmetric_basis(24)
    zero = np.zeros((24, 24))
    base_constraints = constraint_vector(zero, two, three, left, right, forced)
    columns = []
    for matrix in basis:
        columns.append(
            constraint_vector(matrix, two, three, left, right, forced)
            - base_constraints
        )
    design = np.column_stack(columns)
    target = -base_constraints
    coefficients, *_ = np.linalg.lstsq(design, target, rcond=None)
    affine_residual = float(np.max(np.abs(design @ coefficients - target)))
    null, design_rank, design_singular = nullspace(design)
    c0 = np.tensordot(coefficients, basis, axes=(0, 0))
    homogeneous = np.tensordot(null.T, basis, axes=(1, 0))
    x0 = unfolding_from_original(comb, c0, three.PERMS4)
    variations = np.asarray([
        unfolding_from_original(comb, matrix, three.PERMS4)
        for matrix in homogeneous
    ])

    stacked_right = variations.reshape(-1, variations.shape[-1])
    common_right, stacked_right_rank, _ = nullspace(stacked_right)
    stacked_left = np.transpose(variations, (0, 2, 1)).reshape(-1, variations.shape[1])
    common_left, stacked_left_rank, _ = nullspace(stacked_left)
    coordinate = fixed_coordinate_bicliques(x0, variations)
    prefix_sym, prefix_anti = parity_bases(6)
    suffix_sym, suffix_anti = parity_bases(4)
    symmetric_x0 = prefix_sym.T @ x0 @ suffix_sym
    antisymmetric_x0 = prefix_anti.T @ x0 @ suffix_anti
    symmetric_variations = np.asarray([
        prefix_sym.T @ item @ suffix_sym for item in variations
    ])
    antisymmetric_variations = np.asarray([
        prefix_anti.T @ item @ suffix_anti for item in variations
    ])
    symmetric_coordinate = fixed_coordinate_bicliques(
        symmetric_x0, symmetric_variations
    )
    antisymmetric_coordinate = fixed_coordinate_bicliques(
        antisymmetric_x0, antisymmetric_variations
    )
    parity_fixed_lower_bound = (
        symmetric_coordinate["best_fixed_coordinate_rank"]
        + antisymmetric_coordinate["best_fixed_coordinate_rank"]
    )

    result = {
        "experiment": "constructive coherent MPO rank lower-bound certificate",
        "premortem": {
            "analytical_test_first": "clean: exposed-face kernel derived from rank-one marginal",
            "observable": "canonical second Lehmer unfolding rank",
            "smuggled_assumptions": "none beyond selected M9 newborn-insertion coordinate",
            "physical_vs_algorithmic": "certificate is affine-algebraic, not optimizer convergence",
            "effect_size": "target lower bound is the exact integer rank 10",
            "simplest_alternative": "failure may mean only that this certificate family is weak",
            "falsifiability": "rank-9 positive completion falsifies the proposed lower bound",
        },
        "forced_kernel_rank": len(forced),
        "forced_kernel_singular_values": forced_singular.tolist(),
        "symmetric_variable_count": len(basis),
        "affine_design_rank": design_rank,
        "affine_dimension_after_facial_reduction": int(null.shape[1]),
        "affine_residual": affine_residual,
        "particular_unfolding_rank": int(np.linalg.matrix_rank(x0, tol=1e-9)),
        "common_right_kernel_dimension_of_variations": int(common_right.shape[1]),
        "common_left_kernel_dimension_of_variations": int(common_left.shape[1]),
        "variation_stacked_right_rank": stacked_right_rank,
        "variation_stacked_left_rank": stacked_left_rank,
        **coordinate,
        "symmetric_parity_block": symmetric_coordinate,
        "antisymmetric_parity_block": antisymmetric_coordinate,
        "additive_parity_fixed_compression_lower_bound": parity_fixed_lower_bound,
    }
    result["fixed_rank10_compression_found"] = bool(
        coordinate["best_fixed_coordinate_rank"] >= 10
        or parity_fixed_lower_bound >= 10
    )
    result["rank9_excluded"] = result["fixed_rank10_compression_found"]
    result["scope"] = (
        "A pass is a rigorous affine/facial rank bound. A fail excludes only "
        "common-kernel and fixed-coordinate compression certificates."
    )
    (HERE / "constructive_mpo_rank_lower_bound.json").write_text(
        json.dumps(result, indent=2), encoding="utf-8"
    )
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
