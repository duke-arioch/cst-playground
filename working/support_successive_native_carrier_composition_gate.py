"""Successive 10->9->8 spectator-local observer descent and composition.

This gate continues the exact correlated 10->9 repair by constructing a
9->8 repair for the *inherited* nine-cap law.  It then checks three complete
POVM routes:

* drop cap 9, then cap 8;
* drop cap 8, then cap 9, with canonical relabeling;
* one direct 10->8 channel obtained by composing the two local kernels.

The direct-equals-composite identity is an algebraic control.  Equality of the
two deletion orders is the nontrivial refoliation/path-independence gate.
"""

from __future__ import annotations

import itertools
import json
import math
from pathlib import Path

import numpy as np

from support_correlated_native_carrier_repair_gate import (
    apply_count_kernel,
    conditional_targets,
    invariant_pair_basis,
    solve_projective_count_kernel,
    spectator_locality_profile,
    transition_probability,
)
from support_hamming_orbit_parent_scaling_gate import (
    canonical_pair_correlation,
    maximize_scaled_margin,
    orbit_moment_system,
)
from support_postprocessed_projective_descent_gate import (
    ETA_FINE,
    ETA_NATIVE,
    N_FINE,
    N_NATIVE,
    compress_parent,
    moments,
    native_coarse_pair,
    native_comparison,
    parent_from_orbit_solution,
    parent_minimum_eigenvalue,
    permutation_representation,
)
from support_two_cycle_shared_pair_descent_gate import max_abs


HERE = Path(__file__).resolve().parent
OUT = HERE / "support_successive_native_carrier_composition_gate.json"
ETA_NINE = 0.6
ETA_EIGHT = 0.4
TOL = 1.0e-9


def restrict_arbitrary(parent, retained_indices):
    retained_indices = tuple(retained_indices)
    restricted = {
        mask: np.zeros_like(next(iter(parent.values())))
        for mask in range(1 << len(retained_indices))
    }
    for source_mask, matrix in parent.items():
        target_mask = sum(
            (1 << local)
            if source_mask & (1 << source)
            else 0
            for local, source in enumerate(retained_indices)
        )
        restricted[target_mask] += matrix
    return restricted


def pair_coefficients_from_moments(
    comparison,
    source_single_i,
    source_single_j,
    source_pair,
    target_pair,
):
    target_dimension = comparison.shape[0]
    operators = (
        np.eye(target_dimension),
        comparison @ (source_single_i + source_single_j) @ comparison.T,
        comparison @ source_pair @ comparison.T,
    )
    linear = np.column_stack([operator.ravel() for operator in operators])
    coefficients = np.linalg.lstsq(
        linear, target_pair.ravel(), rcond=None
    )[0]
    residual = max_abs(linear @ coefficients - target_pair.ravel())
    return coefficients, residual


def build_projective_kernel(
    comparison_row,
    eta_source_single,
    source_pair,
    eta_target_parent,
    eta_target_single,
):
    n = comparison_row["n"]
    source_rays = comparison_row["source_rays"]
    source_identity = np.eye(n + 1)
    source_singles = [
        eta_source_single * (
            2.0 * np.outer(source_rays[index], source_rays[index])
            - source_identity
        )
        for index in (0, 1)
    ]
    target_pair = native_coarse_pair(
        comparison_row, eta_target_parent, eta_target_single
    )
    coefficients, coefficient_residual = pair_coefficients_from_moments(
        comparison_row["comparison"],
        source_singles[0],
        source_singles[1],
        source_pair,
        target_pair,
    )
    alpha2 = comparison_row["alpha2"]
    slope = eta_target_single / (eta_source_single * alpha2)
    bias = eta_target_single * (1.0 / alpha2 - 1.0)
    conditional = conditional_targets(coefficients, slope, bias)
    solution = solve_projective_count_kernel(n, conditional, n)
    locality = spectator_locality_profile(n, solution["kernel"])
    return {
        "kernel": solution["kernel"],
        "solution": solution,
        "locality": locality,
        "coefficients": coefficients,
        "coefficient_residual": coefficient_residual,
        "conditional": conditional,
        "slope": slope,
        "bias": bias,
    }


def full_kernel_matrix(n, count_kernel):
    return np.asarray([
        [
            transition_probability(n, input_mask, output_mask, count_kernel)
            for output_mask in range(1 << n)
        ]
        for input_mask in range(1 << n)
    ])


def marginal_kernel_matrix(n, retained_count, count_kernel):
    """Representative retained marginal; locality makes spectators irrelevant."""
    matrix = np.zeros((1 << retained_count, 1 << retained_count))
    retained_mask = (1 << retained_count) - 1
    for input_mask in range(1 << retained_count):
        for output_mask in range(1 << n):
            matrix[input_mask, output_mask & retained_mask] += (
                transition_probability(
                    n, input_mask, output_mask, count_kernel
                )
            )
    return matrix


def apply_kernel_matrix(parent, matrix):
    output_count = matrix.shape[1]
    output = {
        mask: np.zeros_like(next(iter(parent.values())))
        for mask in range(output_count)
    }
    for input_mask, effect in parent.items():
        for output_mask in range(output_count):
            output[output_mask] += matrix[input_mask, output_mask] * effect
    return output


def matrix_locality_profile(matrix):
    n = int(round(math.log2(matrix.shape[0])))
    rows = []
    for retained_count in range(1, n):
        retained_mask = (1 << retained_count) - 1
        profiles = {}
        for input_mask in range(1 << n):
            local_input = input_mask & retained_mask
            distribution = np.zeros(1 << retained_count)
            for output_mask in range(1 << n):
                distribution[output_mask & retained_mask] += matrix[
                    input_mask, output_mask
                ]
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


def permute_mask(mask, permutation):
    output = 0
    for source, target in enumerate(permutation):
        if mask & (1 << source):
            output |= 1 << target
    return output


def kernel_covariance_residual(matrix, permutation):
    return max(
        abs(
            matrix[input_mask, output_mask]
            - matrix[
                permute_mask(input_mask, permutation),
                permute_mask(output_mask, permutation),
            ]
        )
        for input_mask in range(matrix.shape[0])
        for output_mask in range(matrix.shape[1])
    )


def parent_covariance_residual(parent, rays, permutation):
    representation = permutation_representation(rays, permutation)
    return max(
        max_abs(
            representation @ effect @ representation.T
            - parent[permute_mask(mask, permutation)]
        )
        for mask, effect in parent.items()
    )


def parent_difference(first, second):
    return max(max_abs(first[key] - second[key]) for key in first)


def context_checks(parent, bit_count):
    minimum = math.inf
    completeness = 0.0
    for retained_count in range(1, bit_count + 1):
        for retained in itertools.combinations(range(bit_count), retained_count):
            marginal = restrict_arbitrary(parent, retained)
            minimum = min(minimum, parent_minimum_eigenvalue(marginal))
            completeness = max(
                completeness,
                max_abs(sum(marginal.values()) - np.eye(bit_count)),
            )
    return minimum, completeness


def main():
    row_nine = native_comparison(N_NATIVE)
    row_eight = native_comparison(N_NATIVE - 1)
    q_nine = row_nine["comparison"]
    q_eight = row_eight["comparison"]

    swap_deleted = list(range(N_FINE))
    swap_deleted[8], swap_deleted[9] = 9, 8
    source_swap = permutation_representation(
        row_nine["source_rays"], swap_deleted
    )
    direct_comparison = q_eight @ q_nine
    carrier_path_residual = max_abs(
        direct_comparison - direct_comparison @ source_swap
    )
    carrier_coisometry_residual = max_abs(
        direct_comparison @ direct_comparison.T - np.eye(8)
    )
    carrier_ray_residual = max(
        np.linalg.norm(
            direct_comparison @ row_nine["source_rays"][index]
            - math.sqrt(row_nine["alpha2"] * row_eight["alpha2"])
            * row_eight["target_rays"][index]
        )
        for index in range(8)
    )

    # First adjacent kernel: canonical eta=.9 on ten caps to the inherited
    # postprocessed native-nine law at single strength .6.
    source_pair_nine = canonical_pair_correlation(
        row_nine["source_rays"], 0, 1, ETA_FINE, row_nine["source_c"]
    )
    kernel_nine = build_projective_kernel(
        row_nine,
        ETA_FINE,
        source_pair_nine,
        ETA_NATIVE,
        ETA_NINE,
    )

    # Second adjacent kernel consumes the inherited nine-cap law.  Its pair
    # moment is the eta=.8672 native pair blurred to single strength .6, not a
    # freshly selected canonical eta=.6 law.
    source_pair_eight = (
        (ETA_NINE / ETA_NATIVE) ** 2
        * canonical_pair_correlation(
            row_eight["source_rays"],
            0,
            1,
            ETA_NATIVE,
            row_eight["source_c"],
        )
    )
    kernel_eight = build_projective_kernel(
        row_eight,
        ETA_NINE,
        source_pair_eight,
        ETA_NATIVE,
        ETA_EIGHT,
    )

    fine_system = orbit_moment_system(N_FINE)
    fine_solution = maximize_scaled_margin(
        fine_system, ETA_FINE, build_dual=False
    )
    fine_parent = parent_from_orbit_solution(fine_system, fine_solution)

    # Path A: delete original cap 9 and then original cap 8.
    source_nine_a = compress_parent(
        restrict_arbitrary(fine_parent, range(9)), q_nine
    )
    parent_nine_a, _, row_residual_nine = apply_count_kernel(
        source_nine_a, 9, kernel_nine["kernel"]
    )
    source_eight_a = compress_parent(
        restrict_arbitrary(parent_nine_a, range(8)), q_eight
    )
    parent_eight_a, _, row_residual_eight = apply_count_kernel(
        source_eight_a, 8, kernel_eight["kernel"]
    )

    # Path B: swap the two deleted caps, delete original cap 8 first, and then
    # delete original cap 9 (which occupies local position 8).
    retained_b = tuple(range(8)) + (9,)
    q_nine_b = q_nine @ source_swap
    source_nine_b = compress_parent(
        restrict_arbitrary(fine_parent, retained_b), q_nine_b
    )
    parent_nine_b, _, _ = apply_count_kernel(
        source_nine_b, 9, kernel_nine["kernel"]
    )
    source_eight_b = compress_parent(
        restrict_arbitrary(parent_nine_b, range(8)), q_eight
    )
    parent_eight_b, _, _ = apply_count_kernel(
        source_eight_b, 8, kernel_eight["kernel"]
    )

    # Direct channel: the spectator-independent eight-bit marginal of K9
    # followed by K8.  Row convention is input x output.
    matrix_nine_to_eight = marginal_kernel_matrix(
        9, 8, kernel_nine["kernel"]
    )
    matrix_eight = full_kernel_matrix(8, kernel_eight["kernel"])
    direct_kernel = matrix_nine_to_eight @ matrix_eight
    direct_source = compress_parent(
        restrict_arbitrary(fine_parent, range(8)), direct_comparison
    )
    parent_eight_direct = apply_kernel_matrix(direct_source, direct_kernel)

    identity, singles, pairs = moments(parent_eight_a, 8)
    target_identity = np.eye(8)
    target_single = ETA_EIGHT * (
        2.0 * np.outer(
            row_eight["target_rays"][0], row_eight["target_rays"][0]
        ) - target_identity
    )
    target_pair = native_coarse_pair(
        row_eight, ETA_NATIVE, ETA_EIGHT
    )
    single_residual = max_abs(singles[0] - target_single)
    pair_residual = max_abs(pairs[(0, 1)] - target_pair)

    permutation_eight = list(range(8))
    permutation_eight[0], permutation_eight[1] = 1, 0
    direct_locality = matrix_locality_profile(direct_kernel)
    direct_kernel_covariance = kernel_covariance_residual(
        direct_kernel, permutation_eight
    )
    output_parent_covariance = parent_covariance_residual(
        parent_eight_a, row_eight["target_rays"], permutation_eight
    )
    context_minimum, context_completeness = context_checks(parent_eight_a, 8)

    gates = {
        "two_step_carrier_comparison_is_a_coisometry": (
            carrier_coisometry_residual < TOL
        ),
        "two_step_carrier_comparison_maps_retained_rays": (
            carrier_ray_residual < TOL
        ),
        "carrier_comparison_is_independent_of_deleted_cap_order": (
            carrier_path_residual < TOL
        ),
        "nine_to_eight_target_pair_has_exact_conditional_span": (
            kernel_eight["coefficient_residual"] < TOL
        ),
        "nine_to_eight_frechet_bounds_have_strict_slack": kernel_eight[
            "conditional"
        ]["minimum_frechet_slack"] > 1.0e-3,
        "nine_to_eight_projective_kernel_is_strict": kernel_eight[
            "solution"
        ]["optimized_common_floor"] > 1.0e-4,
        "both_adjacent_kernel_hierarchies_exact": max(
            kernel_nine["solution"]["equality_residual"],
            kernel_eight["solution"]["equality_residual"],
        ) < TOL,
        "both_adjacent_kernels_spectator_local": max(
            row["spectator_independence_residual"]
            for row in kernel_nine["locality"] + kernel_eight["locality"]
        ) < TOL,
        "two_step_output_parent_positive": parent_minimum_eigenvalue(
            parent_eight_a
        ) > -TOL,
        "two_step_output_parent_complete": max_abs(
            identity - target_identity
        ) < TOL,
        "two_step_output_single_law_exact": single_residual < TOL,
        "two_step_output_pair_law_exact": pair_residual < TOL,
        "alternate_deletion_orders_give_same_full_parent": parent_difference(
            parent_eight_a, parent_eight_b
        ) < TOL,
        "direct_composite_channel_gives_same_full_parent": parent_difference(
            parent_eight_a, parent_eight_direct
        ) < TOL,
        "direct_kernel_rows_stochastic_and_positive": (
            float(np.min(direct_kernel)) > 0.0
            and max_abs(np.sum(direct_kernel, axis=1) - 1.0) < TOL
        ),
        "direct_composite_kernel_is_spectator_local": max(
            row["spectator_independence_residual"]
            for row in direct_locality
        ) < TOL,
        "direct_composite_kernel_is_permutation_covariant": (
            direct_kernel_covariance < TOL
        ),
        "output_parent_is_permutation_covariant": (
            output_parent_covariance < TOL
        ),
        "every_output_context_is_positive_and_complete": (
            context_minimum > -TOL and context_completeness < TOL
        ),
        "adjacent_transition_rows_normalized": max(
            row_residual_nine, row_residual_eight
        ) < TOL,
    }
    gates = {key: bool(value) for key, value in gates.items()}
    payload = {
        "gate": "successive native-carrier correlated descent composition",
        "scope": (
            "exact finite 10-to-9-to-8 observer-law segment with inherited "
            "pair laws and two deletion paths; not yet an all-n construction"
        ),
        "resolution_schedule": {
            "ten_cap_fine": ETA_FINE,
            "nine_cap_single": ETA_NINE,
            "eight_cap_single": ETA_EIGHT,
            "native_pair_parent_reference": ETA_NATIVE,
            "note": (
                "0.6 and 0.4 are admissible interior modelling choices, not "
                "dynamically selected constants"
            ),
        },
        "carrier_composition": {
            "coisometry_residual": carrier_coisometry_residual,
            "retained_ray_residual": carrier_ray_residual,
            "deleted_cap_order_residual": carrier_path_residual,
            "retained_ray_scale_squared": row_nine["alpha2"]
            * row_eight["alpha2"],
        },
        "adjacent_kernels": {
            "ten_to_nine": {
                "conditional_coefficients": kernel_nine[
                    "coefficients"
                ].tolist(),
                "coefficient_residual": kernel_nine[
                    "coefficient_residual"
                ],
                "frechet_slack": kernel_nine["conditional"][
                    "minimum_frechet_slack"
                ],
                "optimized_count_cell_floor": kernel_nine[
                    "solution"
                ]["optimized_common_floor"],
                "hierarchy_residual": kernel_nine["solution"][
                    "equality_residual"
                ],
                "maximum_spectator_residual": max(
                    row["spectator_independence_residual"]
                    for row in kernel_nine["locality"]
                ),
            },
            "nine_to_eight": {
                "conditional_coefficients": kernel_eight[
                    "coefficients"
                ].tolist(),
                "coefficient_residual": kernel_eight[
                    "coefficient_residual"
                ],
                "frechet_slack": kernel_eight["conditional"][
                    "minimum_frechet_slack"
                ],
                "optimized_count_cell_floor": kernel_eight[
                    "solution"
                ]["optimized_common_floor"],
                "hierarchy_residual": kernel_eight["solution"][
                    "equality_residual"
                ],
                "maximum_spectator_residual": max(
                    row["spectator_independence_residual"]
                    for row in kernel_eight["locality"]
                ),
            },
        },
        "composition_square": {
            "alternate_deletion_full_parent_residual": parent_difference(
                parent_eight_a, parent_eight_b
            ),
            "direct_composite_full_parent_residual": parent_difference(
                parent_eight_a, parent_eight_direct
            ),
            "direct_kernel_minimum_transition": float(
                np.min(direct_kernel)
            ),
            "direct_kernel_row_residual": max_abs(
                np.sum(direct_kernel, axis=1) - 1.0
            ),
            "direct_kernel_covariance_residual": direct_kernel_covariance,
            "direct_kernel_locality_profile": direct_locality,
        },
        "eight_cap_output": {
            "minimum_parent_effect_eigenvalue": parent_minimum_eigenvalue(
                parent_eight_a
            ),
            "completeness_residual": max_abs(identity - target_identity),
            "single_law_residual": single_residual,
            "pair_law_residual": pair_residual,
            "parent_covariance_residual": output_parent_covariance,
            "all_context_minimum_effect_eigenvalue": context_minimum,
            "all_context_completeness_residual": context_completeness,
        },
        "interpretation": (
            "the first two changing-carrier correlated repairs can be chosen "
            "as one positive spectator-local and deletion-order-independent "
            "finite observer functor segment.  Composition does not select "
            "the sharpness schedule or the nonunique higher conditional "
            "moments; extension to all n remains a coherence/selection problem"
        ),
        "gates": gates,
        "all_gates_pass": all(gates.values()),
    }
    OUT.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")

    print("=== SUCCESSIVE NATIVE-CARRIER COMPOSITION GATE ===")
    print(
        "carrier path/direct path residuals: "
        f"{carrier_path_residual:.3e} / "
        f"{parent_difference(parent_eight_a, parent_eight_direct):.3e}"
    )
    print(
        "alternate deletion parent residual: "
        f"{parent_difference(parent_eight_a, parent_eight_b):.3e}"
    )
    print(
        "9->8 floor/Frechet/locality: "
        f"{kernel_eight['solution']['optimized_common_floor']:.6e} / "
        f"{kernel_eight['conditional']['minimum_frechet_slack']:.6e} / "
        f"{max(row['spectator_independence_residual'] for row in kernel_eight['locality']):.3e}"
    )
    print(
        "output min eigenvalue, single/pair: "
        f"{parent_minimum_eigenvalue(parent_eight_a):.6e}, "
        f"{single_residual:.3e}/{pair_residual:.3e}"
    )
    print(f"gates: {sum(gates.values())}/{len(gates)}")
    print(f"all gates pass: {all(gates.values())}")
    print(f"wrote {OUT}")


if __name__ == "__main__":
    main()
