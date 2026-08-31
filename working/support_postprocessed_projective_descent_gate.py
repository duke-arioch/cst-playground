"""Construct a monotone postprocessed observer family and test carrier descent.

The pointwise canonical pair law is not ordered by its sharpness parameter.
This gate replaces that rejected ordering by an explicit one: choose a positive
fine parent POVM once and obtain every lower resolution by a classical binary
channel.  It then separates two questions which are easy to conflate:

1. Within one carrier, postprocessing and context marginalization commute.
2. Between the native n+1 and n carriers, a comparison channel must also
   intertwine the observer laws.

For the second question we test the minimal S_n-equivariant unital CP map,
A -> Q A Q^T, followed by the unique bit channel that repairs the one-cap
marginals.  This is a test of that minimal comparison map, not a no-go theorem
for all possible carrier functors.
"""

from __future__ import annotations

import json
import math
from pathlib import Path

import numpy as np
from scipy.optimize import minimize_scalar

from support_hamming_orbit_parent_scaling_gate import (
    canonical_pair_correlation,
    maximize_scaled_margin,
    orbit_moment_system,
    seed_basis,
)
from support_two_cycle_shared_pair_descent_gate import (
    equiangular_rays,
    max_abs,
    min_eigenvalue,
)


HERE = Path(__file__).resolve().parent
OUT = HERE / "support_postprocessed_projective_descent_gate.json"
N_FINE = 10
N_NATIVE = 9
ETA_FINE = 0.9
ETA_NATIVE = 0.8672
ETA_MIDDLE = 0.8
ETA_COARSE = 0.6
TOL = 1.0e-9


def parent_from_orbit_solution(system, solution):
    """Expand symmetry-reduced seed coefficients into the full parent POVM."""
    n = system["n"]
    coefficient_rows = solution["scaled_coefficients_by_weight"]
    parent = {}
    for mask in range(1 << n):
        subset = tuple(index for index in range(n) if mask & (1 << index))
        basis = seed_basis(system["rays"], subset)
        coefficients = coefficient_rows[str(len(subset))]
        parent[mask] = sum(
            coefficient * matrix
            for coefficient, matrix in zip(coefficients, basis)
        ) / (2.0**n)
    return parent


def binary_channel(parent, bit_count, slope, bias=0.0):
    """Apply E[y|x] = slope*x + bias independently to every outcome bit."""
    probabilities = (
        (1.0 + slope + bias) / 2.0,  # p(y=+ | x=+)
        (1.0 - slope + bias) / 2.0,  # p(y=+ | x=-)
        (1.0 - slope - bias) / 2.0,  # p(y=- | x=+)
        (1.0 + slope - bias) / 2.0,  # p(y=- | x=-)
    )
    if min(probabilities) < -1.0e-12:
        raise ValueError("non-stochastic binary channel")
    current = {mask: matrix.copy() for mask, matrix in parent.items()}
    for bit in range(bit_count):
        updated = {}
        flag = 1 << bit
        for base in range(1 << bit_count):
            if base & flag:
                continue
            minus = current[base]
            plus = current[base | flag]
            updated[base | flag] = probabilities[0] * plus + probabilities[1] * minus
            updated[base] = probabilities[2] * plus + probabilities[3] * minus
        current = updated
    return current


def restrict_parent(parent, source_bits, retained_bits):
    """Forget the final source_bits-retained_bits outcome registers."""
    restricted = {
        mask: np.zeros_like(next(iter(parent.values())))
        for mask in range(1 << retained_bits)
    }
    retained_mask = (1 << retained_bits) - 1
    for mask, matrix in parent.items():
        restricted[mask & retained_mask] += matrix
    return restricted


def compress_parent(parent, comparison):
    return {
        mask: comparison @ matrix @ comparison.T
        for mask, matrix in parent.items()
    }


def moments(parent, bit_count):
    identity = sum(parent.values())
    singles = []
    for i in range(bit_count):
        singles.append(sum(
            (1.0 if mask & (1 << i) else -1.0) * matrix
            for mask, matrix in parent.items()
        ))
    pairs = {}
    for i in range(bit_count):
        for j in range(i + 1, bit_count):
            pairs[(i, j)] = sum(
                (1.0 if mask & (1 << i) else -1.0)
                * (1.0 if mask & (1 << j) else -1.0)
                * matrix
                for mask, matrix in parent.items()
            )
    return identity, singles, pairs


def parent_residual(first, second):
    return max(max_abs(first[key] - second[key]) for key in first)


def parent_minimum_eigenvalue(parent):
    return min(min_eigenvalue(matrix) for matrix in parent.values())


def ray_data(count):
    c = 1.0 / (count + 2.0)
    ray_matrix, _ = equiangular_rays(count, -c)
    return c, tuple(ray_matrix[index] for index in range(count))


def native_comparison(n):
    """The minimal S_n-equivariant coisometry from n+1 to n carriers."""
    source_c, source_rays = ray_data(n + 1)
    target_c, target_rays = ray_data(n)
    source_mean = sum(source_rays[:n]) / n
    target_mean = sum(target_rays) / n
    source_standard = np.column_stack([
        ray - source_mean for ray in source_rays[:n]
    ])
    target_standard = np.column_stack([
        ray - target_mean for ray in target_rays
    ])
    source_standard_norm2 = float(np.dot(
        source_rays[0] - source_mean, source_rays[0] - source_mean
    ))
    target_standard_norm2 = float(np.dot(
        target_rays[0] - target_mean, target_rays[0] - target_mean
    ))
    alpha2 = source_standard_norm2 / target_standard_norm2
    alpha = math.sqrt(alpha2)
    standard_map = (
        alpha * target_standard @ np.linalg.pinv(source_standard)
    )

    invariant_first = source_mean / np.linalg.norm(source_mean)
    invariant_extra = source_rays[n] - invariant_first * np.dot(
        invariant_first, source_rays[n]
    )
    invariant_extra /= np.linalg.norm(invariant_extra)
    cosine = (
        alpha * np.linalg.norm(target_mean) / np.linalg.norm(source_mean)
    )
    selected_invariant = (
        cosine * invariant_first
        + math.sqrt(max(0.0, 1.0 - cosine * cosine)) * invariant_extra
    )
    target_invariant = target_mean / np.linalg.norm(target_mean)
    comparison = standard_map + np.outer(target_invariant, selected_invariant)
    exact_alpha2 = 1.0 - 1.0 / ((n + 3.0) ** 2)
    return {
        "n": n,
        "source_c": source_c,
        "target_c": target_c,
        "source_rays": source_rays,
        "target_rays": target_rays,
        "comparison": comparison,
        "alpha2": alpha2,
        "exact_alpha2": exact_alpha2,
    }


def permutation_representation(rays, permutation):
    columns = np.column_stack(rays)
    permuted = np.column_stack([rays[permutation[i]] for i in range(len(rays))])
    return permuted @ np.linalg.inv(columns)


def descended_pair(row, eta_source, eta_coarse):
    n = row["n"]
    source_rays = row["source_rays"]
    comparison = row["comparison"]
    alpha2 = row["alpha2"]
    identity_source = np.eye(n + 1)
    identity_target = np.eye(n)
    slope = eta_coarse / (eta_source * alpha2)
    bias = eta_coarse * (1.0 / alpha2 - 1.0)
    source_pair = canonical_pair_correlation(
        source_rays, 0, 1, eta_source, row["source_c"]
    )
    source_singles = [
        eta_source * (
            2.0 * np.outer(source_rays[index], source_rays[index])
            - identity_source
        )
        for index in (0, 1)
    ]
    descended = (
        slope * slope * (comparison @ source_pair @ comparison.T)
        + slope * bias * sum(
            comparison @ single @ comparison.T
            for single in source_singles
        )
        + bias * bias * identity_target
    )
    return descended, slope, bias


def native_coarse_pair(row, eta_parent, eta_coarse):
    pair = canonical_pair_correlation(
        row["target_rays"], 0, 1, eta_parent, row["target_c"]
    )
    return (eta_coarse / eta_parent) ** 2 * pair


def asymptotic_descent_scan():
    sizes = (
        list(range(3, 21))
        + [25, 30, 40, 50, 60, 80, 100, 120, 150, 180, 220]
    )
    rows = []
    for n in sizes:
        comparison = native_comparison(n)
        descended, slope, bias = descended_pair(
            comparison, ETA_MIDDLE, ETA_COARSE
        )
        target = native_coarse_pair(
            comparison, ETA_MIDDLE, ETA_COARSE
        )
        difference = descended - target
        rows.append({
            "n": n,
            "alpha_squared": comparison["alpha2"],
            "alpha_formula_residual": abs(
                comparison["alpha2"] - comparison["exact_alpha2"]
            ),
            "repair_channel_slope": slope,
            "repair_channel_bias": bias,
            "pair_frobenius_defect": float(np.linalg.norm(difference)),
            "pair_operator_defect": float(np.max(np.abs(np.linalg.eigvalsh(
                (difference + difference.T) / 2.0
            )))),
            "n_squared_times_frobenius_defect": float(
                n * n * np.linalg.norm(difference)
            ),
        })
    tail = [row for row in rows if row["n"] >= 60]
    fitted_power = float(np.polyfit(
        np.log([row["n"] for row in tail]),
        np.log([row["pair_frobenius_defect"] for row in tail]),
        1,
    )[0])
    return rows, fitted_power


def main():
    fine_system = orbit_moment_system(N_FINE)
    fine_solution = maximize_scaled_margin(
        fine_system, ETA_FINE, build_dual=False
    )
    fine_parent = parent_from_orbit_solution(fine_system, fine_solution)

    to_middle = binary_channel(
        fine_parent, N_FINE, ETA_MIDDLE / ETA_FINE
    )
    middle_to_coarse = binary_channel(
        to_middle, N_FINE, ETA_COARSE / ETA_MIDDLE
    )
    direct_coarse = binary_channel(
        fine_parent, N_FINE, ETA_COARSE / ETA_FINE
    )
    semigroup_residual = parent_residual(middle_to_coarse, direct_coarse)

    retained_bits = 7
    postprocess_then_restrict = restrict_parent(
        to_middle, N_FINE, retained_bits
    )
    restrict_then_postprocess = binary_channel(
        restrict_parent(fine_parent, N_FINE, retained_bits),
        retained_bits,
        ETA_MIDDLE / ETA_FINE,
    )
    context_square_residual = parent_residual(
        postprocess_then_restrict, restrict_then_postprocess
    )
    middle_identity, middle_singles, middle_pairs = moments(
        to_middle, N_FINE
    )
    identity_fine = np.eye(N_FINE)
    expected_middle_single = ETA_MIDDLE * (
        2.0 * fine_system["projectors"][0] - identity_fine
    )
    expected_smeared_pair = (ETA_MIDDLE / ETA_FINE) ** 2 * (
        canonical_pair_correlation(
            fine_system["rays"], 0, 1, ETA_FINE, fine_system["c"]
        )
    )
    canonical_middle_pair = canonical_pair_correlation(
        fine_system["rays"], 0, 1, ETA_MIDDLE, fine_system["c"]
    )
    within = {
        "fine_scaled_parent_floor": fine_solution[
            "scaled_minimum_seed_eigenvalue"
        ],
        "middle_parent_minimum_eigenvalue": parent_minimum_eigenvalue(
            to_middle
        ),
        "coarse_parent_minimum_eigenvalue": parent_minimum_eigenvalue(
            direct_coarse
        ),
        "middle_completeness_residual": max_abs(
            middle_identity - identity_fine
        ),
        "middle_single_residual": max_abs(
            middle_singles[0] - expected_middle_single
        ),
        "middle_pair_smeared_law_residual": max_abs(
            middle_pairs[(0, 1)] - expected_smeared_pair
        ),
        "middle_pair_distance_from_rejected_canonical_law": max_abs(
            middle_pairs[(0, 1)] - canonical_middle_pair
        ),
        "postprocessing_semigroup_residual": semigroup_residual,
        "postprocessing_context_square_residual": context_square_residual,
    }

    native_system = orbit_moment_system(N_NATIVE)
    native_solution = maximize_scaled_margin(
        native_system, ETA_NATIVE, build_dual=False
    )
    native_parent = parent_from_orbit_solution(native_system, native_solution)
    native_target = binary_channel(
        native_parent, N_NATIVE, ETA_COARSE / ETA_NATIVE
    )

    comparison_row = native_comparison(N_NATIVE)
    comparison = comparison_row["comparison"]
    restricted_fine = restrict_parent(fine_parent, N_FINE, N_NATIVE)
    compressed_fine = compress_parent(restricted_fine, comparison)
    descended_pair_value, repair_slope, repair_bias = descended_pair(
        comparison_row, ETA_FINE, ETA_COARSE
    )
    descended_parent = binary_channel(
        compressed_fine, N_NATIVE, repair_slope, repair_bias
    )
    descended_identity, descended_singles, descended_pairs = moments(
        descended_parent, N_NATIVE
    )
    target_identity, target_singles, target_pairs = moments(
        native_target, N_NATIVE
    )

    source_permutation = list(range(N_FINE))
    source_permutation[0], source_permutation[1] = 1, 0
    target_permutation = list(range(N_NATIVE))
    target_permutation[0], target_permutation[1] = 1, 0
    source_representation = permutation_representation(
        comparison_row["source_rays"], source_permutation
    )
    target_representation = permutation_representation(
        comparison_row["target_rays"], target_permutation
    )
    ray_map_residual = max(
        np.linalg.norm(
            comparison @ comparison_row["source_rays"][index]
            - math.sqrt(comparison_row["alpha2"])
            * comparison_row["target_rays"][index]
        )
        for index in range(N_NATIVE)
    )

    pair_ceiling = 1.0 / (
        comparison_row["target_c"]
        + math.sqrt(1.0 - comparison_row["target_c"] ** 2)
    )
    calibration = minimize_scalar(
        lambda eta: np.linalg.norm(
            descended_pair_value
            - native_coarse_pair(comparison_row, eta, ETA_COARSE)
        ),
        bounds=(ETA_COARSE + 1.0e-6, pair_ceiling),
        method="bounded",
        options={"xatol": 1.0e-13},
    )
    native = {
        "source_n": N_FINE,
        "target_n": N_NATIVE,
        "source_eta": ETA_FINE,
        "native_target_eta": ETA_NATIVE,
        "common_coarse_eta": ETA_COARSE,
        "alpha_squared": comparison_row["alpha2"],
        "alpha_formula_residual": abs(
            comparison_row["alpha2"] - comparison_row["exact_alpha2"]
        ),
        "comparison_coisometry_residual": max_abs(
            comparison @ comparison.T - np.eye(N_NATIVE)
        ),
        "comparison_intertwiner_residual": max_abs(
            comparison @ source_representation
            - target_representation @ comparison
        ),
        "ray_map_residual": ray_map_residual,
        "repair_channel_slope": repair_slope,
        "repair_channel_bias": repair_bias,
        "repair_channel_maximum_absolute_conditional_mean": max(
            abs(repair_slope + repair_bias),
            abs(-repair_slope + repair_bias),
        ),
        "descended_parent_minimum_eigenvalue": parent_minimum_eigenvalue(
            descended_parent
        ),
        "native_target_parent_minimum_eigenvalue": parent_minimum_eigenvalue(
            native_target
        ),
        "descended_completeness_residual": max_abs(
            descended_identity - np.eye(N_NATIVE)
        ),
        "native_target_completeness_residual": max_abs(
            target_identity - np.eye(N_NATIVE)
        ),
        "single_effect_descent_residual": max(
            max_abs(first - second)
            for first, second in zip(descended_singles, target_singles)
        ),
        "pair_effect_descent_residual": max(
            max_abs(descended_pairs[key] - target_pairs[key])
            for key in descended_pairs
        ),
        "representative_pair_formula_residual": max_abs(
            descended_pairs[(0, 1)] - descended_pair_value
        ),
        "full_parent_descent_residual_choice_dependent": parent_residual(
            descended_parent, native_target
        ),
        "best_native_eta_calibration": float(calibration.x),
        "best_calibrated_pair_frobenius_residual": float(calibration.fun),
        "native_pair_ceiling": pair_ceiling,
    }

    scan, fitted_power = asymptotic_descent_scan()
    frobenius_defects = [row["pair_frobenius_defect"] for row in scan]
    gates = {
        "fine_parent_strictly_positive": within[
            "fine_scaled_parent_floor"
        ] > 1.0e-4,
        "postprocessed_parents_positive": min(
            within["middle_parent_minimum_eigenvalue"],
            within["coarse_parent_minimum_eigenvalue"],
        ) > -TOL,
        "postprocessing_is_an_exact_semigroup": semigroup_residual < TOL,
        "postprocessing_commutes_with_context_restriction": (
            context_square_residual < TOL
        ),
        "postprocessed_single_law_exact": within[
            "middle_single_residual"
        ] < TOL,
        "postprocessed_pair_law_exact": within[
            "middle_pair_smeared_law_residual"
        ] < TOL,
        "postprocessed_law_is_not_rejected_canonical_middle_law": within[
            "middle_pair_distance_from_rejected_canonical_law"
        ] > 1.0e-3,
        "native_comparison_is_unital_CP_coisometry": native[
            "comparison_coisometry_residual"
        ] < TOL,
        "native_comparison_is_Sn_equivariant": native[
            "comparison_intertwiner_residual"
        ] < TOL,
        "native_comparison_ray_scaling_exact": native[
            "ray_map_residual"
        ] < TOL,
        "single_marginals_repaired_by_stochastic_channel": (
            native["repair_channel_maximum_absolute_conditional_mean"]
            <= 1.0 + TOL
            and native["single_effect_descent_residual"] < TOL
        ),
        "both_adjacent_parents_remain_positive": min(
            native["descended_parent_minimum_eigenvalue"],
            native["native_target_parent_minimum_eigenvalue"],
        ) > -TOL,
        "minimal_native_pair_square_fails_at_finite_n": native[
            "pair_effect_descent_residual"
        ] > 1.0e-3,
        "eta_recalibration_does_not_make_pair_square_exact": native[
            "best_calibrated_pair_frobenius_residual"
        ] > 1.0e-3,
        "native_pair_defect_decreases_over_scan": all(
            later < earlier
            for earlier, later in zip(frobenius_defects, frobenius_defects[1:])
        ),
        "native_pair_defect_has_inverse_square_scaling": (
            -2.05 < fitted_power < -1.85
        ),
        "alpha_squared_formula_exact": max(
            row["alpha_formula_residual"] for row in scan
        ) < TOL,
    }
    gates = {key: bool(value) for key, value in gates.items()}
    payload = {
        "gate": "postprocessed observer family and projective carrier descent",
        "scope": (
            "constructive exact result within one finite carrier; finite-n "
            "diagnosis and numerical asymptotic evidence for the minimal "
            "S_n-equivariant native-carrier comparison map"
        ),
        "within_carrier_constructive_family": within,
        "successive_native_carrier_test": native,
        "asymptotic_pair_descent_scan": {
            "eta_source_and_native_parent": ETA_MIDDLE,
            "eta_coarse": ETA_COARSE,
            "fitted_log_log_power_n_ge_60": fitted_power,
            "rows": scan,
        },
        "interpretation": (
            "classical postprocessing gives an exact monotone/projective "
            "observer family on every fixed carrier.  The minimal native "
            "carrier map descends singles exactly but misses pairs at every "
            "finite n tested; the invariant defect nevertheless scales "
            "numerically as n^-2, selecting an asymptotic rather than exact "
            "finite projective bridge as the next hypothesis"
        ),
        "gates": gates,
        "all_gates_pass": all(gates.values()),
    }
    OUT.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")

    print("=== POSTPROCESSED PROJECTIVE DESCENT GATE ===")
    print(f"fixed-carrier context square: {context_square_residual:.3e}")
    print(f"fixed-carrier semigroup: {semigroup_residual:.3e}")
    print(
        "n=10->9 singles/pairs: "
        f"{native['single_effect_descent_residual']:.3e} / "
        f"{native['pair_effect_descent_residual']:.3e}"
    )
    print(
        "best eta calibration / pair residual: "
        f"{native['best_native_eta_calibration']:.9f} / "
        f"{native['best_calibrated_pair_frobenius_residual']:.3e}"
    )
    print(f"asymptotic fitted power: {fitted_power:.6f}")
    print(f"gates: {sum(gates.values())}/{len(gates)}")
    print(f"all gates pass: {all(gates.values())}")
    print(f"wrote {OUT}")


if __name__ == "__main__":
    main()
