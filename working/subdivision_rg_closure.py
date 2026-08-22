"""Residual anatomy and RG-span closure for the selected curvature direction.

Starting from the kappa-lambda weighted qutrit POVMs with ell=(1,2), compose
Lueders instruments and coarse-grain additive Z3^2 outcomes.  Compare the
affine span generated at depths 0, 1, and 2 with the exact space of normalized
S3-covariant Hermitian outcome families.
"""

from __future__ import annotations

import importlib.util
import itertools
import json
from pathlib import Path

import numpy as np


HERE = Path(__file__).resolve().parent
MOD = 3
TOL = 1e-10
LABELS = tuple(itertools.product(range(MOD), repeat=2))
COVECTOR = (1, 2)


def load_module(name, filename):
    spec = importlib.util.spec_from_file_location(name, HERE / filename)
    module = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(module)
    return module


sewing = load_module("rg_sewing", "overlapping_theta_global_sewing.py")
theta = load_module("rg_theta", "theta_hasse_basis_change.py")


def max_abs(value):
    return float(np.max(np.abs(value)))


def dot(label):
    return (COVECTOR[0] * label[0] + COVECTOR[1] * label[1]) % MOD


def add(first, second):
    return tuple((first[index] + second[index]) % MOD for index in range(2))


def heat_kernel(scale):
    mode = np.exp(-scale)
    return np.asarray(((1.0 + 2.0 * mode) / 3.0,
                       (1.0 - mode) / 3.0,
                       (1.0 - mode) / 3.0))


def weighted_effects(scale, lam, endpoint):
    effects = sewing.local_family(lam, endpoint)
    weights = heat_kernel(scale)
    return tuple(
        3.0 * weights[dot(label)] * effect
        for label, effect in zip(LABELS, effects)
    )


def compose(first, second):
    """First instrument then second; sum outcomes at fixed group total."""
    kraus = tuple(sewing.positive_sqrt(effect) for effect in first)
    output = [np.zeros((3, 3), dtype=complex) for _ in LABELS]
    for first_label, first_kraus in zip(LABELS, kraus):
        for second_label, second_effect in zip(LABELS, second):
            index = LABELS.index(add(first_label, second_label))
            output[index] += (
                first_kraus.conj().T @ second_effect @ first_kraus
            )
    return tuple(output)


def hermitian_coordinates(operator):
    coordinates = [float(operator[index, index].real) for index in range(3)]
    for row in range(3):
        for col in range(row + 1, 3):
            coordinates.extend((float(operator[row, col].real),
                                float(operator[row, col].imag)))
    return np.asarray(coordinates)


def family_coordinates(family):
    return np.concatenate([hermitian_coordinates(effect) for effect in family])


def operator_from_coordinates(coordinates):
    operator = np.zeros((3, 3), dtype=complex)
    operator[np.diag_indices(3)] = coordinates[:3]
    cursor = 3
    for row in range(3):
        for col in range(row + 1, 3):
            operator[row, col] = coordinates[cursor] + 1j * coordinates[cursor + 1]
            operator[col, row] = operator[row, col].conjugate()
            cursor += 2
    return operator


def family_from_coordinates(coordinates):
    return tuple(
        operator_from_coordinates(coordinates[9 * index:9 * (index + 1)])
        for index in range(9)
    )


def numerical_rank(columns, tolerance=1e-9):
    matrix = np.column_stack(columns)
    singular = np.linalg.svd(matrix, compute_uv=False)
    threshold = tolerance * max(singular[0], 1.0)
    return int(np.sum(singular > threshold)), singular


def affine_span(families, tolerance=1e-9):
    reference = family_coordinates(families[0])
    differences = [family_coordinates(item) - reference for item in families[1:]]
    if not differences:
        return reference, np.zeros((81, 0)), np.asarray(())
    matrix = np.column_stack(differences)
    u, singular, _vh = np.linalg.svd(matrix, full_matrices=False)
    threshold = tolerance * max(singular[0], 1.0)
    rank = int(np.sum(singular > threshold))
    return reference, u[:, :rank], singular


def projection_residual(families, reference, basis):
    worst = 0.0
    for family in families:
        vector = family_coordinates(family) - reference
        projected = basis @ (basis.T @ vector) if basis.shape[1] else 0.0
        worst = max(worst, float(np.linalg.norm(vector - projected)))
    return worst


def group_data():
    characters = ((1, 1), (0, 1), (0, 0))
    permutations = tuple(itertools.permutations(range(3)))
    duals = tuple(
        theta.inverse_transpose_2x2(theta.induced_h1_matrix(item))
        for item in permutations
    )
    unitaries = tuple(
        theta.find_intertwiner(characters, dual)[0] for dual in duals
    )
    return permutations, duals, unitaries


def transform_family(family, dual, unitary):
    output = [None] * len(LABELS)
    for label, effect in zip(LABELS, family):
        transformed = tuple(
            int(value) for value in
            (dual @ np.asarray(label, dtype=int) % MOD)
        )
        output[LABELS.index(transformed)] = unitary @ effect @ unitary.conj().T
    return tuple(output)


def hermitian_basis():
    result = []
    for index in range(3):
        operator = np.zeros((3, 3), dtype=complex)
        operator[index, index] = 1.0
        result.append(operator)
    for row in range(3):
        for col in range(row + 1, 3):
            real = np.zeros((3, 3), dtype=complex)
            real[row, col] = real[col, row] = 1.0
            imaginary = np.zeros((3, 3), dtype=complex)
            imaginary[row, col] = 1j
            imaginary[col, row] = -1j
            result.extend((real, imaginary))
    return tuple(result)


def invariant_tangent_space(duals, unitaries):
    projected_columns = []
    basis = hermitian_basis()
    for label_index in range(9):
        for operator in basis:
            family = [np.zeros((3, 3), dtype=complex) for _ in LABELS]
            family[label_index] = operator
            averaged = [np.zeros((3, 3), dtype=complex) for _ in LABELS]
            for dual, unitary in zip(duals, unitaries):
                transformed = transform_family(tuple(family), dual, unitary)
                for index, effect in enumerate(transformed):
                    averaged[index] += effect / len(duals)
            projected_columns.append(family_coordinates(tuple(averaged)))

    matrix = np.column_stack(projected_columns)
    u, singular, _vh = np.linalg.svd(matrix, full_matrices=False)
    invariant_dimension = int(np.sum(singular > 1e-9))
    invariant_basis = u[:, :invariant_dimension]

    # Normalization tangent: sum_h delta M_h = 0 (nine real equations).
    normalization = np.zeros((9, 81))
    for family_coordinate in range(81):
        unit = np.zeros(81)
        unit[family_coordinate] = 1.0
        family = family_from_coordinates(unit)
        normalization[:, family_coordinate] = hermitian_coordinates(sum(family))
    restricted = normalization @ invariant_basis
    _u2, singular2, vh2 = np.linalg.svd(restricted, full_matrices=True)
    constraint_rank = int(np.sum(singular2 > 1e-9))
    null_coefficients = vh2[constraint_rank:].T
    tangent_basis = invariant_basis @ null_coefficients
    return invariant_dimension, tangent_basis


def permutation_class(permutation):
    if permutation == (0, 1, 2):
        return "identity"
    fixed = sum(int(permutation[index] == index) for index in range(3))
    return "transposition" if fixed == 1 else "three_cycle"


def operator_sector_fractions(family, permutations, unitaries):
    characters = {
        "trivial": {"identity": 1, "transposition": 1, "three_cycle": 1},
        "sign": {"identity": 1, "transposition": -1, "three_cycle": 1},
        "standard": {"identity": 2, "transposition": 0, "three_cycle": -1},
    }
    dimensions = {"trivial": 1, "sign": 1, "standard": 2}
    totals = {}
    for sector in characters:
        value = 0.0
        for effect in family:
            projected = np.zeros((3, 3), dtype=complex)
            for permutation, unitary in zip(permutations, unitaries):
                projected += (
                    dimensions[sector] / 6.0
                    * characters[sector][permutation_class(permutation)]
                    * (unitary @ effect @ unitary.conj().T)
                )
            value += float(np.linalg.norm(projected) ** 2)
        totals[sector] = value
    total = sum(totals.values())
    return {key: value / total for key, value in totals.items()}


def covariance_residual(families, duals, unitaries):
    worst = 0.0
    for family in families:
        for dual, unitary in zip(duals, unitaries):
            transformed = transform_family(family, dual, unitary)
            worst = max(
                worst,
                max(max_abs(left - right)
                    for left, right in zip(family, transformed)),
            )
    return worst


def main():
    labels, endpoint = sewing.local_canonical_endpoint()
    if labels != LABELS:
        raise AssertionError("unexpected local labels")
    permutations, duals, unitaries = group_data()
    invariant_dimension, tangent_basis = invariant_tangent_space(duals, unitaries)

    scales = (0.2, 0.6, 1.1, 2.0)
    lambdas = (0.0, 0.2, 0.5, 0.8)
    depth0 = tuple(
        weighted_effects(scale, lam, endpoint)
        for scale in scales for lam in lambdas
    )
    depth1 = tuple(compose(first, second)
                   for first in depth0 for second in depth0)
    depth2 = tuple(compose(first, second)
                   for first in depth1 for second in depth0)

    # A smaller generic generator set permits an exact deeper left-associated
    # census: all 4^n words through six leaves (depth five).  Reaching the
    # invariant tangent dimension is a constructive full-span certificate.
    deep_parameters = ((0.2, 0.2), (0.6, 0.5),
                       (1.1, 0.8), (2.0, 0.35))
    deep_base = tuple(
        weighted_effects(scale, lam, endpoint)
        for scale, lam in deep_parameters
    )
    deep_frontiers = [deep_base]
    for _depth in range(5):
        deep_frontiers.append(tuple(
            compose(first, second)
            for first in deep_frontiers[-1] for second in deep_base
        ))
    deep_cumulative = []
    deep_rank_rows = []
    for depth, frontier in enumerate(deep_frontiers):
        deep_cumulative.extend(frontier)
        _reference, deep_basis, deep_singular = affine_span(
            tuple(deep_cumulative)
        )
        deep_rank_rows.append({
            "depth": depth,
            "frontier_families": len(frontier),
            "cumulative_families": len(deep_cumulative),
            "affine_rank": deep_basis.shape[1],
            "leading_singular_values": deep_singular[:15].tolist(),
        })

    cumulative = (depth0, depth0 + depth1, depth0 + depth1 + depth2)
    affine_rows = []
    for depth, families in enumerate(cumulative):
        reference, basis, singular = affine_span(families)
        affine_rows.append({
            "depth": depth,
            "families": len(families),
            "affine_rank": basis.shape[1],
            "leading_singular_values": singular[:12].tolist(),
        })

    reference0, basis0, _singular0 = affine_span(depth0)
    depth1_outside = projection_residual(depth1, reference0, basis0)
    reference1, basis1, _singular1 = affine_span(depth0 + depth1)
    depth2_outside = projection_residual(depth2, reference1, basis1)
    reference2, basis2, _singular2 = affine_span(depth0 + depth1 + depth2)

    # Non-left-associated controls from the four-generator deep census.
    binary_tree_controls = (
        tuple(compose(first, second)
              for first in deep_frontiers[1] for second in deep_frontiers[1])
        + tuple(compose(first, second)
                for first in deep_frontiers[2] for second in deep_frontiers[1])
        + tuple(compose(first, second)
                for first in deep_frontiers[1] for second in deep_frontiers[2])
        + tuple(compose(first, second)
                for first in deep_frontiers[2] for second in deep_frontiers[2])
    )
    binary_tree_outside = projection_residual(
        binary_tree_controls, reference2, basis2
    )
    _binary_reference, binary_basis, _binary_singular = affine_span(
        depth0 + depth1 + depth2 + binary_tree_controls
    )

    # Representative first-subdivision residual outside the microscopic span.
    representative = compose(
        weighted_effects(0.3, 0.5, endpoint),
        weighted_effects(0.7, 0.5, endpoint),
    )
    vector = family_coordinates(representative) - reference0
    projected = basis0 @ (basis0.T @ vector)
    residual_family = family_from_coordinates(vector - projected)
    sector_fractions = operator_sector_fractions(
        residual_family, permutations, unitaries
    )

    all_families = depth0 + depth1 + depth2
    completeness_residual = max(
        max_abs(sum(family) - np.eye(3)) for family in all_families
    )
    covariance = covariance_residual(
        depth0 + depth1[:32] + depth2[:32], duals, unitaries
    )

    generated_rank = affine_rows[-1]["affine_rank"]
    result = {
        "experiment": "subdivision residual S3 anatomy and RG closure",
        "selected_covector": COVECTOR,
        "base_grid": {"scales": scales, "lambdas": lambdas},
        "exact_covariant_space": {
            "invariant_family_dimension": invariant_dimension,
            "normalized_affine_tangent_dimension": tangent_basis.shape[1],
        },
        "generated_affine_spans": affine_rows,
        "deep_deterministic_word_census": {
            "base_parameters": deep_parameters,
            "rows": deep_rank_rows,
            "full_covariant_tangent_reached": (
                deep_rank_rows[-1]["affine_rank"] == tangent_basis.shape[1]
            ),
        },
        "depth1_distance_outside_microscopic_span": depth1_outside,
        "depth2_distance_outside_depth1_span": depth2_outside,
        "non_left_associated_controls": {
            "families": len(binary_tree_controls),
            "distance_outside_rank7_span": binary_tree_outside,
            "combined_affine_rank": binary_basis.shape[1],
        },
        "representative_residual_operator_sector_fractions": sector_fractions,
        "all_generated_completeness_residual": completeness_residual,
        "sampled_generated_covariance_residual": covariance,
        "generated_fraction_of_covariant_tangent": (
            generated_rank / tangent_basis.shape[1]
            if tangent_basis.shape[1] else 0.0
        ),
        "verdict": (
            "Subdivision generates a definite affine tower inside the exact "
            "normalized S3-covariant outcome space. Its rank growth decides "
            "whether the lambda family admits a small finite RG completion or "
            "rapidly fills every symmetry-allowed coupling. The sector audit "
            "identifies which qutrit operator representation supplies the first "
            "missing direction."
        ),
    }
    output = HERE / "subdivision_rg_closure.json"
    output.write_text(json.dumps(result, indent=2), encoding="utf-8")

    print("=== subdivision RG closure ===")
    print("S3 invariant / normalized tangent dim:", invariant_dimension,
          tangent_basis.shape[1])
    print("generated affine ranks depth 0/1/2 :", [
        row["affine_rank"] for row in affine_rows
    ])
    print("deep word ranks depth 0..5          :", [
        row["affine_rank"] for row in deep_rank_rows
    ])
    print("depth1 outside microscopic span      : %.6e" % depth1_outside)
    print("depth2 outside depth1 span           : %.6e" % depth2_outside)
    print("binary trees outside rank-7 span    : %.6e" % binary_tree_outside)
    print("rank after binary-tree controls     :", binary_basis.shape[1])
    print("first residual S3 operator sectors   :", sector_fractions)
    print("completeness / covariance residual   : %.3e / %.3e" %
          (completeness_residual, covariance))
    print("generated fraction of allowed space : %.3f" %
          result["generated_fraction_of_covariant_tangent"])
    print("full tangent reached by depth five  :",
          result["deep_deterministic_word_census"]
                ["full_covariant_tangent_reached"])
    print("saved", output)

    if max(completeness_residual, covariance) > TOL:
        raise AssertionError("generated families lost normalization/covariance")
    print("RG CLOSURE CENSUS COMPLETE")


if __name__ == "__main__":
    main()
