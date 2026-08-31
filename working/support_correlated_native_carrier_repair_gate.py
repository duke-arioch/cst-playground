"""Exact finite correlated repair of the minimal native-carrier pair defect.

The minimal S_n-equivariant coisometry from the native n+1 carrier to the
native n carrier descends postprocessed singles but misses the native pair law
by O(n^-2).  This gate does two things:

1. derives the invariant two-sector defect and its exact asymptotic limits;
2. asks whether the n=9 defect can be repaired by one genuine permutation-
   covariant stochastic kernel on all nine output bits.

Pairwise Frechet feasibility is not accepted as a certificate.  For each
input Hamming weight, the code solves the full exchangeable count polytope,
maximizing the minimum count-cell mass.  The resulting global kernel is then
applied to the complete compressed 10-cap parent POVM and all 84 triple
marginals are checked.
"""

from __future__ import annotations

import itertools
import json
import math
from pathlib import Path

import numpy as np
import sympy as sp
from scipy.optimize import linprog

from support_hamming_orbit_parent_scaling_gate import (
    canonical_pair_correlation,
    maximize_scaled_margin,
    orbit_moment_system,
)
from support_postprocessed_projective_descent_gate import (
    ETA_COARSE,
    ETA_FINE,
    ETA_NATIVE,
    N_FINE,
    N_NATIVE,
    compress_parent,
    descended_pair,
    moments,
    native_coarse_pair,
    native_comparison,
    parent_from_orbit_solution,
    parent_minimum_eigenvalue,
    parent_residual,
    permutation_representation,
    restrict_parent,
)
from support_two_cycle_shared_pair_descent_gate import max_abs


HERE = Path(__file__).resolve().parent
OUT = HERE / "support_correlated_native_carrier_repair_gate.json"
TOL = 1.0e-9


def invariant_pair_basis(rays, i=0, j=1):
    symmetric = rays[i] + rays[j]
    symmetric /= np.linalg.norm(symmetric)
    antisymmetric = rays[i] - rays[j]
    antisymmetric /= np.linalg.norm(antisymmetric)
    p_plus = np.outer(symmetric, symmetric)
    p_minus = np.outer(antisymmetric, antisymmetric)
    p_rest = np.eye(len(rays)) - p_plus - p_minus
    return p_plus, p_minus, p_rest


def independent_defect_coefficients(n, eta_source, eta_coarse):
    """Closed-form sector coefficients for equal source/native fine eta."""
    c_source = 1.0 / (n + 3.0)
    c_target = 1.0 / (n + 2.0)
    alpha2 = 1.0 - 1.0 / ((n + 3.0) ** 2)
    beta_plus2 = 1.0 - 2.0 / ((n + 2.0) * (n + 3.0))
    gamma_source = eta_source * (
        c_source - math.sqrt(1.0 - c_source * c_source)
    )
    gamma_target = eta_source * (
        c_target - math.sqrt(1.0 - c_target * c_target)
    )
    slope = eta_coarse / (eta_source * alpha2)
    bias = eta_coarse * (1.0 / alpha2 - 1.0)

    compressed_pair_plus = (
        eta_source * eta_source
        + (gamma_source - eta_source * eta_source) * beta_plus2
    )
    compressed_pair_minus = gamma_source
    compressed_pair_rest = eta_source * eta_source
    compressed_single_sum_plus = 2.0 * eta_source * (
        alpha2 * (1.0 - c_target) - 1.0
    )
    compressed_single_sum_minus = 2.0 * eta_source * (
        alpha2 * (1.0 + c_target) - 1.0
    )
    compressed_single_sum_rest = -2.0 * eta_source
    target_span = (
        eta_coarse / eta_source
    ) ** 2 * gamma_target
    target_rest = eta_coarse * eta_coarse

    def output(pair, single_sum):
        return (
            slope * slope * pair
            + slope * bias * single_sum
            + bias * bias
        )

    return {
        "plus": output(
            compressed_pair_plus, compressed_single_sum_plus
        ) - target_span,
        "minus": output(
            compressed_pair_minus, compressed_single_sum_minus
        ) - target_span,
        "rest": output(
            compressed_pair_rest, compressed_single_sum_rest
        ) - target_rest,
        "alpha_squared": alpha2,
        "beta_plus_squared": beta_plus2,
    }


def symbolic_asymptotic_certificate():
    n, fine, coarse = sp.symbols("n fine coarse", positive=True)
    c_source = 1 / (n + 3)
    c_target = 1 / (n + 2)
    alpha2 = 1 - 1 / (n + 3) ** 2
    beta_plus2 = 1 - 2 / ((n + 2) * (n + 3))
    gamma_source = fine * (c_source - sp.sqrt(1 - c_source**2))
    gamma_target = fine * (c_target - sp.sqrt(1 - c_target**2))
    slope = coarse / (fine * alpha2)
    bias = coarse * (1 / alpha2 - 1)

    pair_plus = fine**2 + (gamma_source - fine**2) * beta_plus2
    pair_minus = gamma_source
    pair_rest = fine**2
    single_plus = 2 * fine * (alpha2 * (1 - c_target) - 1)
    single_minus = 2 * fine * (alpha2 * (1 + c_target) - 1)
    single_rest = -2 * fine
    target_span = (coarse / fine) ** 2 * gamma_target

    def defect(pair, single, target):
        return sp.simplify(
            slope**2 * pair + slope * bias * single + bias**2 - target
        )

    plus = defect(pair_plus, single_plus, target_span)
    minus = defect(pair_minus, single_minus, target_span)
    rest = defect(pair_rest, single_rest, coarse**2)
    plus_limit = sp.simplify(sp.limit(n**2 * plus, n, sp.oo))
    minus_limit = sp.simplify(sp.limit(n**2 * minus, n, sp.oo))
    expected_plus = sp.simplify(coarse**2 * (2 * fine - 1) / fine)
    expected_minus = sp.simplify(-3 * coarse**2 / fine)
    return {
        "rest_identically_zero": bool(sp.simplify(rest) == 0),
        "plus_limit_identity": bool(
            sp.simplify(plus_limit - expected_plus) == 0
        ),
        "minus_limit_identity": bool(
            sp.simplify(minus_limit - expected_minus) == 0
        ),
        "n2_plus_limit": str(expected_plus),
        "n2_minus_limit": str(expected_minus),
        "eta_0p8_to_0p6_limits": {
            "plus": float(expected_plus.subs({fine: 0.8, coarse: 0.6})),
            "minus": float(expected_minus.subs({fine: 0.8, coarse: 0.6})),
            "frobenius": float(sp.sqrt(
                expected_plus**2 + expected_minus**2
            ).subs({fine: 0.8, coarse: 0.6})),
        },
    }


def target_pair_coefficients(row, eta_source, eta_target, eta_coarse):
    """Represent the target pair in I, Phi(X_i+X_j), Phi(C_ij)."""
    n = row["n"]
    comparison = row["comparison"]
    source_rays = row["source_rays"]
    identity_source = np.eye(n + 1)
    identity_target = np.eye(n)
    source_singles = [
        eta_source * (
            2.0 * np.outer(source_rays[index], source_rays[index])
            - identity_source
        )
        for index in (0, 1)
    ]
    source_pair = canonical_pair_correlation(
        source_rays, 0, 1, eta_source, row["source_c"]
    )
    operators = (
        identity_target,
        sum(
            comparison @ single @ comparison.T
            for single in source_singles
        ),
        comparison @ source_pair @ comparison.T,
    )
    target = native_coarse_pair(row, eta_target, eta_coarse)
    linear = np.column_stack([operator.ravel() for operator in operators])
    coefficients = np.linalg.lstsq(linear, target.ravel(), rcond=None)[0]
    residual = max_abs(linear @ coefficients - target.ravel())
    return coefficients, residual


def conditional_targets(coefficients, slope, bias):
    c0, c1, c2 = coefficients
    mean_plus = slope + bias
    mean_minus = -slope + bias
    correlation_pp = c0 + 2.0 * c1 + c2
    correlation_mm = c0 - 2.0 * c1 + c2
    correlation_pm = c0 - c2
    bounds = {
        "pp": (-1.0 + abs(2.0 * mean_plus), 1.0),
        "mm": (-1.0 + abs(2.0 * mean_minus), 1.0),
        "pm": (
            -1.0 + abs(mean_plus + mean_minus),
            1.0 - abs(mean_plus - mean_minus),
        ),
    }
    values = {
        "pp": correlation_pp,
        "mm": correlation_mm,
        "pm": correlation_pm,
    }
    slack = min(
        min(value - bounds[key][0], bounds[key][1] - value)
        for key, value in values.items()
    )
    return {
        "mean_plus": mean_plus,
        "mean_minus": mean_minus,
        "correlation_pp": correlation_pp,
        "correlation_mm": correlation_mm,
        "correlation_pm": correlation_pm,
        "frechet_bounds": bounds,
        "minimum_frechet_slack": slack,
    }


def count_statistics(n, input_weight, output_plus_in, output_plus_out):
    m = input_weight
    complement = n - m
    sum_plus = 2 * output_plus_in - m
    sum_minus = 2 * output_plus_out - complement
    row = [1.0]
    if m:
        row.append(sum_plus / m)
    if complement:
        row.append(sum_minus / complement)
    if m >= 2:
        row.append((sum_plus * sum_plus - m) / (m * (m - 1)))
    if complement >= 2:
        row.append(
            (sum_minus * sum_minus - complement)
            / (complement * (complement - 1))
        )
    if m and complement:
        row.append((sum_plus / m) * (sum_minus / complement))
    return row


def count_target(n, input_weight, conditional):
    m = input_weight
    complement = n - m
    target = [1.0]
    if m:
        target.append(conditional["mean_plus"])
    if complement:
        target.append(conditional["mean_minus"])
    if m >= 2:
        target.append(conditional["correlation_pp"])
    if complement >= 2:
        target.append(conditional["correlation_mm"])
    if m and complement:
        target.append(conditional["correlation_pm"])
    return np.asarray(target)


def solve_global_count_kernel(n, conditional):
    """Strict exchangeable conditional law for every input Hamming orbit."""
    solutions = {}
    diagnostics = []
    for input_weight in range(n + 1):
        cells = [
            (inside, outside)
            for inside in range(input_weight + 1)
            for outside in range(n - input_weight + 1)
        ]
        matrix = np.asarray([
            count_statistics(n, input_weight, inside, outside)
            for inside, outside in cells
        ]).T
        target = count_target(n, input_weight, conditional)
        cell_count = len(cells)

        # Maximize a common cell-mass floor.  A positive optimum gives a
        # strictly positive transition to every output word after uniformizing
        # inside each count cell.
        objective = np.concatenate((np.zeros(cell_count), [-1.0]))
        equality = np.column_stack((matrix, np.zeros(matrix.shape[0])))
        inequalities = np.zeros((cell_count, cell_count + 1))
        inequalities[:, :cell_count] = -np.eye(cell_count)
        inequalities[:, -1] = 1.0
        result = linprog(
            objective,
            A_ub=inequalities,
            b_ub=np.zeros(cell_count),
            A_eq=equality,
            b_eq=target,
            bounds=[(0.0, None)] * (cell_count + 1),
            method="highs",
        )
        if not result.success:
            raise RuntimeError(
                f"count-kernel LP failed at input weight {input_weight}"
            )
        masses = result.x[:cell_count]
        solutions[input_weight] = {
            cell: float(mass) for cell, mass in zip(cells, masses)
        }
        diagnostics.append({
            "input_weight": input_weight,
            "cell_count": cell_count,
            "minimum_cell_mass": float(np.min(masses)),
            "optimized_common_floor": float(result.x[-1]),
            "normalization_residual": abs(float(np.sum(masses)) - 1.0),
            "moment_residual": max_abs(matrix @ masses - target),
        })
    return solutions, diagnostics


def hypergeometric_sign_moment(population, plus_count, order):
    """Mean product of `order` signs sampled without replacement."""
    if order == 0:
        return 1.0
    total = 0
    minus_count = population - plus_count
    for selected_plus in range(
        max(0, order - minus_count), min(order, plus_count) + 1
    ):
        total += (
            (-1) ** (order - selected_plus)
            * math.comb(plus_count, selected_plus)
            * math.comb(minus_count, order - selected_plus)
        )
    return total / math.comb(population, order)


def solve_projective_count_kernel(n, conditional, maximum_order):
    """One finite kernel whose every <=maximum_order marginal is spectator-local."""
    cells = {}
    offsets = {}
    offset = 0
    for input_weight in range(n + 1):
        cells[input_weight] = [
            (inside, outside)
            for inside in range(input_weight + 1)
            for outside in range(n - input_weight + 1)
        ]
        offsets[input_weight] = offset
        offset += len(cells[input_weight])

    moment_keys = [
        (order, plus_inputs)
        for order in range(3, maximum_order + 1)
        for plus_inputs in range(order + 1)
    ]
    moment_indices = {
        key: offset + index for index, key in enumerate(moment_keys)
    }
    floor_index = offset + len(moment_keys)
    variable_count = floor_index + 1
    equality_rows = []
    equality_targets = []

    for input_weight in range(n + 1):
        complement = n - input_weight
        local_cells = cells[input_weight]
        local_offset = offsets[input_weight]
        base_statistics = np.asarray([
            count_statistics(n, input_weight, inside, outside)
            for inside, outside in local_cells
        ]).T
        base_target = count_target(n, input_weight, conditional)
        for statistics, target in zip(base_statistics, base_target):
            row = np.zeros(variable_count)
            row[local_offset:local_offset + len(local_cells)] = statistics
            equality_rows.append(row)
            equality_targets.append(target)

        for order, plus_inputs in moment_keys:
            minus_inputs = order - plus_inputs
            if input_weight < plus_inputs or complement < minus_inputs:
                continue
            values = [
                hypergeometric_sign_moment(
                    input_weight, inside, plus_inputs
                )
                * hypergeometric_sign_moment(
                    complement, outside, minus_inputs
                )
                for inside, outside in local_cells
            ]
            row = np.zeros(variable_count)
            row[local_offset:local_offset + len(local_cells)] = values
            row[moment_indices[(order, plus_inputs)]] = -1.0
            equality_rows.append(row)
            equality_targets.append(0.0)

    equality = np.asarray(equality_rows)
    target = np.asarray(equality_targets)
    inequalities = np.zeros((offset, variable_count))
    inequalities[:, :offset] = -np.eye(offset)
    inequalities[:, floor_index] = 1.0
    objective = np.zeros(variable_count)
    objective[floor_index] = -1.0
    bounds = (
        [(0.0, None)] * offset
        + [(-1.0, 1.0)] * len(moment_keys)
        + [(0.0, None)]
    )
    result = linprog(
        objective,
        A_ub=inequalities,
        b_ub=np.zeros(offset),
        A_eq=equality,
        b_eq=target,
        bounds=bounds,
        method="highs",
    )
    if not result.success:
        raise RuntimeError("projective count-kernel LP failed")

    solutions = {}
    diagnostics = []
    for input_weight in range(n + 1):
        local_cells = cells[input_weight]
        local_offset = offsets[input_weight]
        masses = result.x[
            local_offset:local_offset + len(local_cells)
        ]
        solutions[input_weight] = {
            cell: float(mass) for cell, mass in zip(local_cells, masses)
        }
        diagnostics.append({
            "input_weight": input_weight,
            "cell_count": len(local_cells),
            "minimum_cell_mass": float(np.min(masses)),
            "normalization_residual": abs(float(np.sum(masses)) - 1.0),
        })
    shared_moments = {
        f"order_{order}_plus_inputs_{plus_inputs}": float(
            result.x[moment_indices[(order, plus_inputs)]]
        )
        for order, plus_inputs in moment_keys
    }
    return {
        "kernel": solutions,
        "diagnostics": diagnostics,
        "shared_moments": shared_moments,
        "optimized_common_floor": float(result.x[floor_index]),
        "equality_residual": max_abs(equality @ result.x - target),
        "equality_count": equality.shape[0],
        "variable_count": variable_count,
    }


def transition_probability(n, input_mask, output_mask, count_kernel):
    full_mask = (1 << n) - 1
    input_weight = input_mask.bit_count()
    inside = (output_mask & input_mask).bit_count()
    outside = (output_mask & (full_mask ^ input_mask)).bit_count()
    cell_mass = count_kernel[input_weight][(inside, outside)]
    multiplicity = (
        math.comb(input_weight, inside)
        * math.comb(n - input_weight, outside)
    )
    return cell_mass / multiplicity


def apply_count_kernel(parent, n, count_kernel):
    corrected = {
        output: np.zeros_like(next(iter(parent.values())))
        for output in range(1 << n)
    }
    minimum_transition = 1.0
    maximum_row_residual = 0.0
    for input_mask, effect in parent.items():
        row_sum = 0.0
        for output_mask in corrected:
            probability = transition_probability(
                n, input_mask, output_mask, count_kernel
            )
            minimum_transition = min(minimum_transition, probability)
            row_sum += probability
            corrected[output_mask] += probability * effect
        maximum_row_residual = max(maximum_row_residual, abs(row_sum - 1.0))
    return corrected, minimum_transition, maximum_row_residual


def spectator_locality_profile(n, count_kernel):
    """Directly compare conditional retained marginals across all spectators."""
    rows = []
    for retained_count in range(1, n):
        retained_mask = (1 << retained_count) - 1
        profiles = {}
        for input_mask in range(1 << n):
            local_input = input_mask & retained_mask
            distribution = np.zeros(1 << retained_count)
            for output_mask in range(1 << n):
                distribution[output_mask & retained_mask] += (
                    transition_probability(
                        n, input_mask, output_mask, count_kernel
                    )
                )
            profiles.setdefault(local_input, []).append(distribution)
        residual = max(
            max_abs(distribution - distributions[0])
            for distributions in profiles.values()
            for distribution in distributions
        )
        rows.append({
            "retained_count": retained_count,
            "spectator_independence_residual": residual,
        })
    return rows


def marginal_parent(parent, retained):
    retained = tuple(retained)
    marginal = {
        local_mask: np.zeros_like(next(iter(parent.values())))
        for local_mask in range(1 << len(retained))
    }
    for mask, matrix in parent.items():
        local_mask = sum(
            (1 << local) if mask & (1 << global_index) else 0
            for local, global_index in enumerate(retained)
        )
        marginal[local_mask] += matrix
    return marginal


def permute_mask(mask, permutation):
    output = 0
    for source, target in enumerate(permutation):
        if mask & (1 << source):
            output |= 1 << target
    return output


def main():
    symbolic = symbolic_asymptotic_certificate()
    formula_rows = []
    maximum_formula_residual = 0.0
    maximum_decomposition_residual = 0.0
    for n in list(range(3, 21)) + [30, 50, 100, 220]:
        row = native_comparison(n)
        descended, slope, bias = descended_pair(row, 0.8, 0.6)
        target = native_coarse_pair(row, 0.8, 0.6)
        difference = descended - target
        p_plus, p_minus, p_rest = invariant_pair_basis(row["target_rays"])
        numeric = {
            "plus": float(np.trace(difference @ p_plus)),
            "minus": float(np.trace(difference @ p_minus)),
            "rest": float(np.trace(difference @ p_rest) / (n - 2)),
        }
        formula = independent_defect_coefficients(n, 0.8, 0.6)
        reconstructed = (
            formula["plus"] * p_plus
            + formula["minus"] * p_minus
            + formula["rest"] * p_rest
        )
        formula_residual = max(
            abs(numeric[key] - formula[key])
            for key in ("plus", "minus", "rest")
        )
        decomposition_residual = max_abs(difference - reconstructed)
        maximum_formula_residual = max(
            maximum_formula_residual, formula_residual
        )
        maximum_decomposition_residual = max(
            maximum_decomposition_residual, decomposition_residual
        )
        formula_rows.append({
            "n": n,
            "plus": formula["plus"],
            "minus": formula["minus"],
            "rest": formula["rest"],
            "n_squared_plus": n * n * formula["plus"],
            "n_squared_minus": n * n * formula["minus"],
            "formula_residual": formula_residual,
            "operator_decomposition_residual": decomposition_residual,
            "repair_slope": slope,
            "repair_bias": bias,
        })

    fine_system = orbit_moment_system(N_FINE)
    fine_solution = maximize_scaled_margin(
        fine_system, ETA_FINE, build_dual=False
    )
    fine_parent = parent_from_orbit_solution(fine_system, fine_solution)
    comparison_row = native_comparison(N_NATIVE)
    comparison = comparison_row["comparison"]
    compressed_parent = compress_parent(
        restrict_parent(fine_parent, N_FINE, N_NATIVE), comparison
    )

    alpha2 = comparison_row["alpha2"]
    repair_slope = ETA_COARSE / (ETA_FINE * alpha2)
    repair_bias = ETA_COARSE * (1.0 / alpha2 - 1.0)
    coefficients, coefficient_residual = target_pair_coefficients(
        comparison_row, ETA_FINE, ETA_NATIVE, ETA_COARSE
    )
    conditional = conditional_targets(
        coefficients, repair_slope, repair_bias
    )
    preliminary_kernel, preliminary_diagnostics = solve_global_count_kernel(
        N_NATIVE, conditional
    )
    preliminary_locality = spectator_locality_profile(
        N_NATIVE, preliminary_kernel
    )
    projective_solution = solve_projective_count_kernel(
        N_NATIVE, conditional, N_NATIVE
    )
    count_kernel = projective_solution["kernel"]
    count_diagnostics = projective_solution["diagnostics"]
    projective_locality = spectator_locality_profile(
        N_NATIVE, count_kernel
    )
    corrected_parent, minimum_transition, row_residual = apply_count_kernel(
        compressed_parent, N_NATIVE, count_kernel
    )
    corrected_identity, corrected_singles, corrected_pairs = moments(
        corrected_parent, N_NATIVE
    )

    native_system = orbit_moment_system(N_NATIVE)
    native_solution = maximize_scaled_margin(
        native_system, ETA_NATIVE, build_dual=False
    )
    native_parent = parent_from_orbit_solution(native_system, native_solution)
    # This independently constructed native parent is used only for its fixed
    # single/pair laws.  Equality of arbitrary higher parent choices is not a
    # physical gate.
    from support_postprocessed_projective_descent_gate import binary_channel
    native_target = binary_channel(
        native_parent, N_NATIVE, ETA_COARSE / ETA_NATIVE
    )
    target_identity, target_singles, target_pairs = moments(
        native_target, N_NATIVE
    )

    triple_minimum = math.inf
    triple_completeness = 0.0
    triple_single_residual = 0.0
    triple_pair_residual = 0.0
    for retained in itertools.combinations(range(N_NATIVE), 3):
        triple = marginal_parent(corrected_parent, retained)
        identity, singles, pairs = moments(triple, 3)
        triple_minimum = min(
            triple_minimum, parent_minimum_eigenvalue(triple)
        )
        triple_completeness = max(
            triple_completeness, max_abs(identity - np.eye(N_NATIVE))
        )
        for local, global_index in enumerate(retained):
            triple_single_residual = max(
                triple_single_residual,
                max_abs(singles[local] - corrected_singles[global_index]),
            )
        for local_pair, matrix in pairs.items():
            global_pair = tuple(retained[index] for index in local_pair)
            triple_pair_residual = max(
                triple_pair_residual,
                max_abs(matrix - corrected_pairs[global_pair]),
            )

    permutation = list(range(N_NATIVE))
    permutation[0], permutation[1] = 1, 0
    representation = permutation_representation(
        comparison_row["target_rays"], permutation
    )
    covariance_residual = max(
        max_abs(
            representation @ matrix @ representation.T
            - corrected_parent[permute_mask(mask, permutation)]
        )
        for mask, matrix in corrected_parent.items()
    )

    single_residual = max(
        max_abs(first - second)
        for first, second in zip(corrected_singles, target_singles)
    )
    pair_residual = max(
        max_abs(corrected_pairs[key] - target_pairs[key])
        for key in corrected_pairs
    )
    gates = {
        "symbolic_complement_defect_is_identically_zero": symbolic[
            "rest_identically_zero"
        ],
        "symbolic_plus_inverse_square_limit_exact": symbolic[
            "plus_limit_identity"
        ],
        "symbolic_minus_inverse_square_limit_exact": symbolic[
            "minus_limit_identity"
        ],
        "closed_defect_formula_matches_full_matrices": (
            maximum_formula_residual < TOL
            and maximum_decomposition_residual < TOL
        ),
        "target_pair_lies_in_conditional_moment_span": (
            coefficient_residual < TOL
        ),
        "all_pairwise_frechet_bounds_have_strict_slack": conditional[
            "minimum_frechet_slack"
        ] > 1.0e-3,
        "unlinked_global_kernel_fails_triple_spectator_locality_control": next(
            row for row in preliminary_locality
            if row["retained_count"] == 3
        )["spectator_independence_residual"] > 1.0e-3,
        "projective_nine_bit_count_kernel_exists": len(count_kernel) == 10,
        "projective_count_kernel_is_strictly_positive": min(
            row["minimum_cell_mass"] for row in count_diagnostics
        ) > 1.0e-4,
        "projective_count_kernel_rows_normalized": max(
            row["normalization_residual"] for row in count_diagnostics
        ) < TOL and row_residual < TOL,
        "projective_count_kernel_moment_hierarchy_exact": (
            projective_solution["equality_residual"] < TOL
        ),
        "all_retained_kernel_marginals_are_spectator_independent": max(
            row["spectator_independence_residual"]
            for row in projective_locality
        ) < TOL,
        "corrected_full_parent_is_positive": parent_minimum_eigenvalue(
            corrected_parent
        ) > -TOL,
        "corrected_full_parent_is_complete": max_abs(
            corrected_identity - np.eye(N_NATIVE)
        ) < TOL,
        "correlated_repair_descends_all_singles": single_residual < TOL,
        "correlated_repair_descends_all_pairs": pair_residual < TOL,
        "corrected_parent_is_permutation_covariant": (
            covariance_residual < TOL
        ),
        "all_eighty_four_triple_marginals_positive": triple_minimum > -TOL,
        "all_triple_marginal_squares_exact": max(
            triple_completeness,
            triple_single_residual,
            triple_pair_residual,
        ) < TOL,
    }
    gates = {key: bool(value) for key, value in gates.items()}
    payload = {
        "gate": "correlated finite native-carrier repair",
        "scope": (
            "exact analytic pair-defect asymptotics for the minimal comparison; "
            "constructive exact correlated repair for the positive 10-to-9 "
            "parent transition, not yet an all-n recursive functor"
        ),
        "analytic_defect_theorem": {
            "decomposition": "Delta C_n = d_plus P_plus + d_minus P_minus; d_rest=0",
            "symbolic": symbolic,
            "maximum_formula_residual": maximum_formula_residual,
            "maximum_operator_decomposition_residual": (
                maximum_decomposition_residual
            ),
            "rows": formula_rows,
        },
        "finite_correlated_repair": {
            "source_n": N_FINE,
            "target_n": N_NATIVE,
            "source_eta": ETA_FINE,
            "native_target_eta": ETA_NATIVE,
            "common_coarse_eta": ETA_COARSE,
            "conditional_pair_coefficients_c0_c1_c2": coefficients.tolist(),
            "coefficient_operator_residual": coefficient_residual,
            "independent_repair_slope": repair_slope,
            "independent_repair_bias": repair_bias,
            "conditional_targets": conditional,
            "unlinked_global_kernel_control": {
                "minimum_count_cell_mass": min(
                    row["minimum_cell_mass"]
                    for row in preliminary_diagnostics
                ),
                "locality_profile": preliminary_locality,
                "diagnosis": (
                    "global positivity and pair moments alone do not imply "
                    "spectator locality"
                ),
            },
            "projective_kernel": {
                "maximum_order": N_NATIVE,
                "optimized_common_count_cell_floor": projective_solution[
                    "optimized_common_floor"
                ],
                "equality_count": projective_solution["equality_count"],
                "variable_count": projective_solution["variable_count"],
                "equality_residual": projective_solution[
                    "equality_residual"
                ],
                "shared_conditional_moments": projective_solution[
                    "shared_moments"
                ],
                "spectator_locality_profile": projective_locality,
            },
            "count_orbit_diagnostics": count_diagnostics,
            "minimum_word_transition_probability": minimum_transition,
            "maximum_transition_row_residual": row_residual,
            "corrected_parent_minimum_eigenvalue": parent_minimum_eigenvalue(
                corrected_parent
            ),
            "corrected_parent_completeness_residual": max_abs(
                corrected_identity - np.eye(N_NATIVE)
            ),
            "single_descent_residual": single_residual,
            "pair_descent_residual": pair_residual,
            "permutation_covariance_residual": covariance_residual,
            "triple_context_count": math.comb(N_NATIVE, 3),
            "minimum_triple_effect_eigenvalue": triple_minimum,
            "triple_completeness_residual": triple_completeness,
            "triple_single_marginal_residual": triple_single_residual,
            "triple_pair_marginal_residual": triple_pair_residual,
            "independent_native_parent_full_effect_residual_choice_dependent": (
                parent_residual(corrected_parent, native_target)
            ),
        },
        "interpretation": (
            "the minimal independent native-carrier defect is exactly "
            "two-sector and O(n^-2).  It is not a finite obstruction to "
            "positive projective observer laws: at 10-to-9 one strict "
            "permutation-covariant correlated output kernel cancels it and "
            "has spectator-independent marginals at every retained order.  "
            "The remaining problem is an all-n recursive choice compatible "
            "across successive carrier maps, not positivity or locality at "
            "one adjacent level"
        ),
        "gates": gates,
        "all_gates_pass": all(gates.values()),
    }
    OUT.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")

    print("=== CORRELATED NATIVE-CARRIER REPAIR GATE ===")
    print(
        "symbolic n^2 limits (+,-): "
        f"{symbolic['eta_0p8_to_0p6_limits']['plus']:.9f}, "
        f"{symbolic['eta_0p8_to_0p6_limits']['minus']:.9f}"
    )
    print(
        "minimum Frechet/count-cell/word probability: "
        f"{conditional['minimum_frechet_slack']:.6e} / "
        f"{min(row['minimum_cell_mass'] for row in count_diagnostics):.6e} / "
        f"{minimum_transition:.6e}"
    )
    print(
        "unlinked/projective spectator residual: "
        f"{max(row['spectator_independence_residual'] for row in preliminary_locality):.3e} / "
        f"{max(row['spectator_independence_residual'] for row in projective_locality):.3e}"
    )
    print(f"single/pair residual: {single_residual:.3e} / {pair_residual:.3e}")
    print(
        "triple min eigenvalue / square residual: "
        f"{triple_minimum:.3e} / "
        f"{max(triple_completeness, triple_single_residual, triple_pair_residual):.3e}"
    )
    print(f"gates: {sum(gates.values())}/{len(gates)}")
    print(f"all gates pass: {all(gates.values())}")
    print(f"wrote {OUT}")


if __name__ == "__main__":
    main()
