"""Exact rational reduction for the constructive determinantal gate.

This script builds every affine and positivity-forced-face equality with
integer coefficients, computes an exact RREF over Q, and maps the resulting
101 free coordinates to the symmetric and antisymmetric transpose-parity
blocks of the canonical 36x16 unfolding.
"""

import importlib.util
import itertools
import json
from fractions import Fraction
from pathlib import Path

import numpy as np
import scipy.linalg
import sympy as sp


HERE = Path(__file__).resolve().parent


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
            matrix = np.zeros((dimension, dimension), dtype=np.int64)
            matrix[row, col] = 1
            matrix[col, row] = 1
            basis.append(matrix)
            labels.append((row, col))
    return np.asarray(basis), labels


def exact_residual(c, two, three, left, right, forced):
    # c3 is L C L^T / 4.  Multiplying all marginal equations by four
    # keeps the complete system integral.
    pulled_left = left @ c @ left.T
    pulled_right = right @ c @ right.T
    reflection = three.order_reflection().astype(np.int64)
    chunks = [
        np.diag(c) - 1,
        (pulled_left - pulled_right).reshape(-1),
        np.diag(pulled_left) - 4,
        (two.M_LEFT @ pulled_left @ two.M_LEFT.T - 12).reshape(-1),
        (two.M_RIGHT @ pulled_left @ two.M_RIGHT.T - 12).reshape(-1),
        (reflection @ c @ reflection.T - c).reshape(-1),
    ]
    chunks.extend((c @ vector).reshape(-1) for vector in forced)
    return np.concatenate(chunks).astype(np.int64)


def forced_vectors(two, left, right):
    null2 = np.asarray((1, -1), dtype=np.int64)
    local = [
        two.M_LEFT.astype(np.int64).T @ null2,
        two.M_RIGHT.astype(np.int64).T @ null2,
    ]
    candidates = [
        window.astype(np.int64).T @ vector
        for window in (left, right) for vector in local
    ]
    matrix = sp.Matrix(np.column_stack(candidates))
    independent = matrix.columnspace()
    return [np.asarray(item, dtype=np.int64).reshape(-1) for item in independent]


def unfolding_variable_map(comb, labels, permutations):
    variable = np.empty((24, 24), dtype=np.int64)
    lookup = {label: index for index, label in enumerate(labels)}
    for row in range(24):
        for col in range(24):
            variable[row, col] = lookup[(min(row, col), max(row, col))]
    coded, dimensions = comb.coded_matrix(variable, permutations)
    tensor = coded.reshape(*dimensions, *dimensions)
    order = []
    for site in range(len(dimensions)):
        order.extend((site, len(dimensions) + site))
    return np.transpose(tensor, order).reshape(36, 16)


def parity_pairs(dimension, antisymmetric=False):
    if antisymmetric:
        return [(row, col) for row in range(dimension)
                for col in range(row + 1, dimension)]
    return [(row, col) for row in range(dimension)
            for col in range(row, dimension)]


def parity_entry(variable_map, prefix_pair, suffix_pair, anti):
    prefix_terms = [(prefix_pair[0] * 6 + prefix_pair[1], 1)]
    suffix_terms = [(suffix_pair[0] * 4 + suffix_pair[1], 1)]
    if prefix_pair[0] != prefix_pair[1]:
        prefix_terms.append((prefix_pair[1] * 6 + prefix_pair[0], -1 if anti else 1))
    if suffix_pair[0] != suffix_pair[1]:
        suffix_terms.append((suffix_pair[1] * 4 + suffix_pair[0], -1 if anti else 1))
    terms = []
    for row, row_sign in prefix_terms:
        for col, col_sign in suffix_terms:
            terms.append((int(variable_map[row, col]), row_sign * col_sign))
    return terms


def affine_form(terms, particular, null):
    constant = sp.Integer(0)
    coefficients = [sp.Integer(0)] * null.cols
    for variable, weight in terms:
        constant += weight * particular[variable]
        for index in range(null.cols):
            coefficients[index] += weight * null[variable, index]
    return constant, coefficients


def block_statistics(variable_map, particular, null, anti):
    prefix = parity_pairs(6, anti)
    suffix = parity_pairs(4, anti)
    coefficient_rows = []
    constants = []
    support_sizes = []
    forms = []
    for left_pair in prefix:
        row = []
        for right_pair in suffix:
            form = affine_form(
                parity_entry(variable_map, left_pair, right_pair, anti),
                particular, null,
            )
            forms.append(form)
            constants.append(form[0])
            coefficient_rows.append(form[1])
            support_sizes.append(sum(value != 0 for value in form[1]))
            row.append(form)
    coefficient_numeric = np.asarray([
        [float(value) for value in row] for row in coefficient_rows
    ])
    # Deterministic exact generic-rank probe.  This is a lower bound on the
    # generic rank, not a minimum-rank certificate.
    substitution = [sp.Integer(index + 1) for index in range(null.cols)]
    numeric_entries = [
        constant + sum(value * substitution[index]
                       for index, value in enumerate(coefficients))
        for constant, coefficients in forms
    ]
    generic = sp.Matrix(len(prefix), len(suffix), numeric_entries)
    return {
        "shape": [len(prefix), len(suffix)],
        "projected_affine_dimension": int(np.linalg.matrix_rank(
            coefficient_numeric, tol=1e-9
        )),
        "constant_entry_count": int(sum(size == 0 for size in support_sizes)),
        "minimum_entry_free_variable_support": int(min(support_sizes)),
        "median_entry_free_variable_support": float(np.median(support_sizes)),
        "maximum_entry_free_variable_support": int(max(support_sizes)),
        "deterministic_probe_rank": int(generic.rank()),
    }


def main():
    two = load("exact_two", "overlapping_diamond_decoherence_sewing.py")
    three = load("exact_three", "three_diamond_decoherence_associativity.py")
    comb = load("exact_comb", "finite_memory_comb_realization.py")
    left = three.restriction_map(two, (0, 1, 2)).astype(np.int64)
    right = three.restriction_map(two, (1, 2, 3)).astype(np.int64)
    forced = forced_vectors(two, left, right)
    basis, labels = symmetric_basis(24)
    zero = np.zeros((24, 24), dtype=np.int64)
    base = exact_residual(zero, two, three, left, right, forced)
    design = np.column_stack([
        exact_residual(item, two, three, left, right, forced) - base
        for item in basis
    ])
    # QR is used only to select independent rows and columns.  The resulting
    # floating solve is rationally reconstructed and every equation is then
    # verified with exact Fraction arithmetic below.
    _q, r_rows, row_order = scipy.linalg.qr(
        design.T.astype(float), pivoting=True, mode="economic"
    )
    numerical_rank = int(np.sum(
        np.abs(np.diag(r_rows)) > 1e-9 * abs(r_rows[0, 0])
    ))
    selected_rows = row_order[:numerical_rank]
    independent = design[selected_rows]
    _q, r_columns, column_order = scipy.linalg.qr(
        independent.astype(float), pivoting=True, mode="economic"
    )
    variable_pivots = list(map(int, column_order[:numerical_rank]))
    free = [index for index in range(len(basis)) if index not in variable_pivots]
    square = independent[:, variable_pivots]
    right_hand = np.column_stack((-base[selected_rows], -independent[:, free]))
    floating_solution = np.linalg.solve(square.astype(float), right_hand.astype(float))
    rational_solution = [
        [Fraction(float(value)).limit_denominator(1000000) for value in row]
        for row in floating_solution
    ]
    exact_reconstruction = True
    for row in range(square.shape[0]):
        for column in range(right_hand.shape[1]):
            actual = sum(
                int(square[row, inner]) * rational_solution[inner][column]
                for inner in range(square.shape[1])
            )
            if actual != Fraction(int(right_hand[row, column]), 1):
                exact_reconstruction = False
                break
        if not exact_reconstruction:
            break
    particular = sp.zeros(len(basis), 1)
    null = sp.zeros(len(basis), len(free))
    for row, pivot in enumerate(variable_pivots):
        value = rational_solution[row][0]
        particular[pivot] = sp.Rational(value.numerator, value.denominator)
    for free_column, variable in enumerate(free):
        null[variable, free_column] = 1
        for row, pivot in enumerate(variable_pivots):
            value = rational_solution[row][free_column + 1]
            null[pivot, free_column] = sp.Rational(
                value.numerator, value.denominator
            )
    # Exact audit against all original equations, including redundant rows.
    exact_full_residual = sp.Matrix(design) * particular - sp.Matrix(-base)
    exact_null_residual = sp.Matrix(design) * null
    inconsistent = not (
        exact_reconstruction
        and all(value == 0 for value in exact_full_residual)
        and all(value == 0 for value in exact_null_residual)
    )

    variable_map = unfolding_variable_map(comb, labels, three.PERMS4)
    symmetric = block_statistics(variable_map, particular, null, False)
    antisymmetric = block_statistics(variable_map, particular, null, True)
    parity_codimensions = {}
    for total_rank in range(9, 13):
        options = []
        for sym_rank in range(11):
            for anti_rank in range(7):
                if sym_rank + anti_rank <= total_rank:
                    codimension = ((21 - sym_rank) * (10 - sym_rank)
                                   + (15 - anti_rank) * (6 - anti_rank))
                    options.append((codimension, sym_rank, anti_rank))
        best = min(options)
        parity_codimensions[str(total_rank)] = {
            "codimension": best[0],
            "minimizing_split": [best[1], best[2]],
            "expected_intersection_dimension": len(free) - best[0],
        }
    result = {
        "experiment": "exact rational constructive determinantal reduction",
        "coefficient_domain": "integers / rational reconstruction verified over Q",
        "equation_count_with_redundancy": int(design.shape[0]),
        "symmetric_c4_variable_count": int(design.shape[1]),
        "forced_kernel_rank": len(forced),
        "inconsistent_affine_system": inconsistent,
        "exact_rational_reconstruction_verified": not inconsistent,
        "exact_affine_rank": len(variable_pivots),
        "exact_affine_dimension": len(free),
        "particular_denominator_lcm": int(sp.ilcm(*[
            value.q for value in particular if value != 0
        ])),
        "null_basis_denominator_lcm": int(sp.ilcm(*[
            value.q for value in null if value != 0
        ])),
        "symmetric_parity_block": symmetric,
        "antisymmetric_parity_block": antisymmetric,
        "parity_restricted_rank_variety_codimensions": parity_codimensions,
        "exact_elimination_completed": False,
        "rank9_excluded": False,
        "scope": (
            "The rational affine reduction is exact. Deterministic probe ranks "
            "and dimension counts are not minimum-rank proofs."
        ),
    }
    (HERE / "constructive_exact_determinantal_gate.json").write_text(
        json.dumps(result, indent=2), encoding="utf-8"
    )
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
