"""Finite-memory CP-comb / matrix-product realization gate.

Permutation histories are encoded by their canonical insertion (Lehmer)
digits.  The script compares quantum-measure coherent cylinder pullback with
the partial-trace pullback required by a standard CP comb, and computes exact
operator-Schmidt/MPO ranks of the certified order Gram matrices.
"""

from __future__ import annotations

import importlib.util
import itertools
import json
from pathlib import Path

import numpy as np


HERE = Path(__file__).resolve().parent
TOL = 3e-9


def load(name, filename):
    spec = importlib.util.spec_from_file_location(name, HERE / filename)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def max_abs(value):
    return float(np.max(np.abs(value)))


def insertion_code(permutation):
    code = []
    for newborn in range(1, len(permutation)):
        restricted = [value for value in permutation if value <= newborn]
        code.append(restricted.index(newborn))
    return tuple(code)


def code_order(permutations):
    dimensions = tuple(range(2, len(permutations[0]) + 1))
    lookup = {}
    for index, permutation in enumerate(permutations):
        code = insertion_code(permutation)
        lookup[np.ravel_multi_index(code, dimensions)] = index
    return [lookup[index] for index in range(len(permutations))], dimensions


def coded_matrix(matrix, permutations):
    order, dimensions = code_order(permutations)
    return matrix[np.ix_(order, order)], dimensions


def pullbacks_last_digit(matrix, dimensions):
    last = dimensions[-1]
    prefix = int(np.prod(dimensions[:-1])) if len(dimensions) > 1 else 1
    tensor = matrix.reshape(prefix, last, prefix, last)
    coherent = np.sum(tensor, axis=(1, 3))
    traced = sum(tensor[:, digit, :, digit] for digit in range(last))
    return coherent, traced


def mpo_ranks(matrix, dimensions):
    sites = len(dimensions)
    tensor = matrix.reshape(*dimensions, *dimensions)
    interleaved = []
    for site in range(sites):
        interleaved.extend((site, sites + site))
    tensor = np.transpose(tensor, interleaved)
    physical = [dimension * dimension for dimension in dimensions]
    ranks = []
    for cut in range(1, sites):
        left = int(np.prod(physical[:cut]))
        right = int(np.prod(physical[cut:]))
        singular = np.linalg.svd(tensor.reshape(left, right),
                                 compute_uv=False)
        ranks.append(int(np.sum(singular > 1e-10)))
    return ranks


def add_matrix_constraints(rows, targets, marginal, target, factor):
    local = marginal.shape[0]
    for row in range(local):
        for col in range(row, local):
            operator = np.outer(marginal[row], marginal[col])
            if row != col:
                operator = (operator + operator.T) / 2.0
            rows.append(operator.reshape(-1))
            targets.append(factor * target[row, col])


def diagonal_constraints(dimension, rows, targets):
    for index in range(dimension):
        operator = np.zeros((dimension, dimension))
        operator[index, index] = 1.0
        rows.append(operator.reshape(-1))
        targets.append(1.0)


def trace_constraints(parent_dimension, child_dimension, code_to_permutation,
                      target, factor, rows, targets):
    for row in range(parent_dimension):
        for col in range(row, parent_dimension):
            operator = np.zeros((parent_dimension * child_dimension,) * 2)
            for digit in range(child_dimension):
                left = code_to_permutation[row * child_dimension + digit]
                right = code_to_permutation[col * child_dimension + digit]
                if row == col:
                    operator[left, right] += 1.0
                else:
                    operator[left, right] += 0.5
                    operator[right, left] += 0.5
            rows.append(operator.reshape(-1))
            targets.append(factor * target[row, col])


def support_complement(dimension, forced_vectors):
    if not forced_vectors:
        return np.eye(dimension), 0
    forced = np.column_stack(forced_vectors)
    u, singular, _vh = np.linalg.svd(forced, full_matrices=True)
    rank = int(np.sum(singular > 1e-10))
    return u[:, rank:], rank


def psd_project(matrix):
    values, vectors = np.linalg.eigh((matrix + matrix.T) / 2.0)
    return (vectors * np.maximum(values, 0.0)) @ vectors.T


def solve_on_support(design, targets, support, iterations=30000):
    dimension = support.shape[0]
    reduced_rows = []
    for row in design:
        operator = row.reshape(dimension, dimension)
        reduced_rows.append((support.T @ operator @ support).reshape(-1))
    reduced = np.asarray(reduced_rows)
    symmetric_basis = []
    support_dimension = support.shape[1]
    for row in range(support_dimension):
        for col in range(row, support_dimension):
            unit = np.zeros((support_dimension, support_dimension))
            unit[row, col] = 1.0
            if row != col:
                unit[col, row] = 1.0
            symmetric_basis.append(unit.reshape(-1))
    symmetric_design = reduced @ np.column_stack(symmetric_basis)
    affine_rank = int(np.linalg.matrix_rank(symmetric_design, tol=1e-10))
    homogeneous_dimension = len(symmetric_basis) - affine_rank
    least_squares = np.linalg.lstsq(reduced, targets, rcond=None)[0]
    linear_residual = max_abs(reduced @ least_squares - targets)
    gram_inverse = np.linalg.pinv(reduced @ reduced.T, rcond=1e-11)

    def affine(matrix):
        vector = matrix.reshape(-1)
        vector += reduced.T @ gram_inverse @ (targets - reduced @ vector)
        result = vector.reshape(matrix.shape)
        return (result + result.T) / 2.0

    matrix = np.eye(support.shape[1])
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
    result = support @ matrix @ support.T
    residual = max_abs(design @ result.reshape(-1) - targets)
    minimum = float(np.min(np.linalg.eigvalsh(matrix)))
    return (result, residual, minimum, step + 1, linear_residual,
            homogeneous_dimension)


def combined_c3_completion(two, target):
    rows, targets = [], []
    diagonal_constraints(6, rows, targets)
    add_matrix_constraints(rows, targets, two.M_LEFT, target, 3.0)
    add_matrix_constraints(rows, targets, two.M_RIGHT, target, 3.0)
    order3, _dims3 = code_order(two.PERMS)
    trace_constraints(2, 3, order3, target, 3.0, rows, targets)

    values, vectors = np.linalg.eigh(target)
    null = vectors[:, values < 1e-10]
    forced = []
    for marginal in (two.M_LEFT, two.M_RIGHT):
        for index in range(null.shape[1]):
            forced.append(marginal.T @ null[:, index])
    for index in range(null.shape[1]):
        for digit in range(3):
            code_vector = np.kron(null[:, index], np.eye(3)[digit])
            original = np.zeros(6)
            original[order3] = code_vector
            forced.append(original)
    support, forced_rank = support_complement(6, forced)
    (matrix, residual, minimum, steps, linear_residual,
     homogeneous_dimension) = solve_on_support(
        np.asarray(rows), np.asarray(targets), support
    )
    return (matrix, residual, minimum, steps, forced_rank, linear_residual,
            homogeneous_dimension)


def combined_c4_completion(two, three, target):
    left = three.restriction_map(two, (0, 1, 2))
    right = three.restriction_map(two, (1, 2, 3))
    rows, targets = [], []
    diagonal_constraints(24, rows, targets)
    add_matrix_constraints(rows, targets, left, target, 4.0)
    add_matrix_constraints(rows, targets, right, target, 4.0)
    order3, _dims3 = code_order(two.PERMS)
    order4, _dims4 = code_order(three.PERMS4)
    coded_target = target[np.ix_(order3, order3)]
    trace_constraints(6, 4, order4, coded_target, 4.0, rows, targets)

    values, vectors = np.linalg.eigh(target)
    null = vectors[:, values < 1e-10]
    forced = []
    for marginal in (left, right):
        for index in range(null.shape[1]):
            forced.append(marginal.T @ null[:, index])
    coded_values, coded_vectors = np.linalg.eigh(coded_target)
    coded_null = coded_vectors[:, coded_values < 1e-10]
    for index in range(coded_null.shape[1]):
        for digit in range(4):
            code_vector = np.kron(coded_null[:, index], np.eye(4)[digit])
            original = np.zeros(24)
            original[order4] = code_vector
            forced.append(original)
    support, forced_rank = support_complement(24, forced)
    (matrix, residual, minimum, steps, linear_residual,
     homogeneous_dimension) = solve_on_support(
        np.asarray(rows), np.asarray(targets), support
    )
    return (matrix, residual, minimum, steps, forced_rank, linear_residual,
            homogeneous_dimension)


def main():
    two = load("comb_two", "overlapping_diamond_decoherence_sewing.py")
    three = load("comb_three", "three_diamond_decoherence_associativity.py")

    perms2 = tuple(itertools.permutations(range(2)))
    perms3 = two.PERMS
    perms4 = three.PERMS4
    sectors = {
        "positive": (
            np.asarray(((1.0, 1.0), (1.0, 1.0))),
            two.C_POSITIVE,
        ),
        "negative": (
            np.asarray(((1.0, -0.5), (-0.5, 1.0))),
            two.C_NEGATIVE,
        ),
        "zero": (np.eye(2), np.eye(6)),
    }
    left = three.restriction_map(two, (0, 1, 2))
    right = three.restriction_map(two, (1, 2, 3))

    rows = {}
    simultaneous = {}
    for name, (c2, c3) in sectors.items():
        c4, extension_residual, support_minimum, steps, support = (
            three.reduced_dykstra_extension(left, right, c3)
        )
        coded2, dims2 = coded_matrix(c2, perms2)
        coded3, dims3 = coded_matrix(c3, perms3)
        coded4, dims4 = coded_matrix(c4, perms4)
        coherent3, traced3 = pullbacks_last_digit(coded3, dims3)
        coherent4, traced4 = pullbacks_last_digit(coded4, dims4)
        row = {
            "c2_rank": int(np.linalg.matrix_rank(c2, tol=1e-10)),
            "c3_rank": int(np.linalg.matrix_rank(c3, tol=1e-10)),
            "c4_rank": int(np.linalg.matrix_rank(c4, tol=1e-10)),
            "c3_mpo_ranks": mpo_ranks(coded3, dims3),
            "c4_mpo_ranks": mpo_ranks(coded4, dims4),
            "coherent_3_to_2_residual": max_abs(coherent3 - 3.0 * coded2),
            "trace_3_to_2_residual": max_abs(traced3 - 3.0 * coded2),
            "coherent_4_to_3_residual": max_abs(coherent4 - 4.0 * coded3),
            "trace_4_to_3_residual": max_abs(traced4 - 4.0 * coded3),
            "c4_extension_residual": extension_residual,
            "c4_support_minimum_eigenvalue": support_minimum,
            "c4_extension_steps": steps,
            "c4_forced_kernel_rank": support["forced_global_kernel_rank"],
        }
        rows[name] = row
        print("%-8s ranks=%d,%d,%d MPO3=%s MPO4=%s coh=(%.1e,%.1e) trace=(%.3g,%.3g)" %
              (name, row["c2_rank"], row["c3_rank"], row["c4_rank"],
               row["c3_mpo_ranks"], row["c4_mpo_ranks"],
               row["coherent_3_to_2_residual"],
               row["coherent_4_to_3_residual"],
               row["trace_3_to_2_residual"],
               row["trace_4_to_3_residual"]))

        (compatible3, residual3, minimum3, steps3, forced3, linear3,
         freedom3) = (
            combined_c3_completion(two, c2)
        )
        (compatible4, residual4, minimum4, steps4, forced4, linear4,
         freedom4) = (
            combined_c4_completion(two, three, compatible3)
        )
        coded_compatible3, compatible_dims3 = coded_matrix(
            compatible3, perms3
        )
        coded_compatible4, compatible_dims4 = coded_matrix(
            compatible4, perms4
        )
        coherent3c, traced3c = pullbacks_last_digit(
            coded_compatible3, compatible_dims3
        )
        coherent4c, traced4c = pullbacks_last_digit(
            coded_compatible4, compatible_dims4
        )
        simultaneous[name] = {
            "c3_residual": residual3,
            "c3_support_minimum_eigenvalue": minimum3,
            "c3_steps": steps3,
            "c3_forced_kernel_rank": forced3,
            "c3_linear_support_residual": linear3,
            "c3_homogeneous_support_dimension": freedom3,
            "c4_residual": residual4,
            "c4_support_minimum_eigenvalue": minimum4,
            "c4_steps": steps4,
            "c4_forced_kernel_rank": forced4,
            "c4_linear_support_residual": linear4,
            "c4_homogeneous_support_dimension": freedom4,
            "c3_mpo_ranks": mpo_ranks(coded_compatible3, compatible_dims3),
            "c4_mpo_ranks": mpo_ranks(coded_compatible4, compatible_dims4),
            "coherent_3_to_2_residual": max_abs(coherent3c - 3.0 * coded2),
            "trace_3_to_2_residual": max_abs(traced3c - 3.0 * coded2),
            "coherent_4_to_3_residual": max_abs(
                coherent4c - 4.0 * coded_compatible3
            ),
            "trace_4_to_3_residual": max_abs(
                traced4c - 4.0 * coded_compatible3
            ),
        }
        print("  combined %-8s residual=(%.2e,%.2e) linear=(%.2e,%.2e) min=(% .2e,% .2e) MPO=%s" %
              (name, residual3, residual4, linear3, linear4, minimum3, minimum4,
               simultaneous[name]["c4_mpo_ranks"]))

    decision = {
        "coherent_quantum_measure_pullbacks_pass": all(
            max(row["coherent_3_to_2_residual"],
                row["coherent_4_to_3_residual"]) < TOL
            for row in rows.values()
        ),
        "standard_cp_partial_trace_pullbacks_pass": all(
            max(row["trace_3_to_2_residual"],
                row["trace_4_to_3_residual"]) < TOL
            for row in rows.values()
        ),
        "maximum_certified_mpo_bond": max(
            rank for row in rows.values() for rank in row["c4_mpo_ranks"]
        ),
        "certified_extension_fits_M9_bond": max(
            rank for row in rows.values() for rank in row["c4_mpo_ranks"]
        ) <= 9,
        "simultaneous_coherent_and_cp_completion_exists": all(
            max(row["c3_residual"], row["c4_residual"],
                max(0.0, -row["c3_support_minimum_eigenvalue"]),
                max(0.0, -row["c4_support_minimum_eigenvalue"])) < TOL
            for row in simultaneous.values()
        ),
        "found_simultaneous_completion_fits_M9_bond": max(
            rank for row in simultaneous.values() for rank in row["c4_mpo_ranks"]
        ) <= 9,
        "constructive_sector_cp_comb_no_go": bool(
            simultaneous["positive"]["c3_homogeneous_support_dimension"] == 0
            and simultaneous["positive"]["c3_residual"] < TOL
            and simultaneous["positive"]["c4_linear_support_residual"] > 0.1
        ),
        "standard_cp_comb_route_closed": bool(
            simultaneous["positive"]["c3_homogeneous_support_dimension"] == 0
            and simultaneous["positive"]["c4_linear_support_residual"] > 0.1
        ),
        "coherent_low_bond_mpo_excluded": False,
        "matrix_product_quantum_measure_route_open_but_unselected": True,
        "stationary_finite_memory_cp_comb_established": False,
    }
    result = {
        "experiment": "finite-memory comb realization necessary gates",
        "encoding": "canonical newborn-insertion/Lehmer digits of permutations",
        "public_vs_archive_split": (
            "growing insertion register is public causal-order data; MPO bond "
            "is the candidate protected archive memory"
        ),
        "rows": rows,
        "simultaneous_completion": simultaneous,
        "decision": decision,
        "scope": (
            "necessary diagnostics for the inherited two- and three-diamond "
            "Gram representatives; failure of those representatives does not "
            "yet exclude a different invisible-sector completion"
        ),
    }
    (HERE / "finite_memory_comb_realization.json").write_text(
        json.dumps(result, indent=2), encoding="utf-8"
    )
    print("=== decision ===")
    print(json.dumps(decision, indent=2))


if __name__ == "__main__":
    main()
