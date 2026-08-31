"""Finite 8->7 control and infinite-depth resolution-schedule diagnosis.

The finite correlated observer functor has passed on 10->9->8.  This gate
extends it once more, but also tests the assumption that every native carrier
must be re-anchored to the same independently canonical reference pair law.

That re-anchoring condition is stronger than functorial descent.  Its active
classical Frechet constraint produces a 1/n sharpness loss and hence zero
infinite-depth resolution.  If pair laws are instead inherited recursively,
an explicit independent-bit schedule with summable 1/n^2 losses is available.
The latter is a conditional law-layer construction: positive all-n fine
parents are still an independent open requirement.
"""

from __future__ import annotations

import json
import math
from pathlib import Path

import numpy as np
from scipy.special import gamma as gamma_function

from support_correlated_native_carrier_repair_gate import (
    apply_count_kernel,
    conditional_targets,
    solve_projective_count_kernel,
)
from support_hamming_orbit_parent_scaling_gate import (
    canonical_pair_correlation,
    maximize_scaled_margin,
    orbit_moment_system,
)
from support_postprocessed_projective_descent_gate import (
    ETA_FINE,
    ETA_NATIVE,
    compress_parent,
    moments,
    native_coarse_pair,
    native_comparison,
    parent_from_orbit_solution,
    parent_minimum_eigenvalue,
    permutation_representation,
)
from support_successive_native_carrier_composition_gate import (
    ETA_EIGHT,
    ETA_NINE,
    apply_kernel_matrix,
    build_projective_kernel,
    full_kernel_matrix,
    marginal_kernel_matrix,
    parent_difference,
    restrict_arbitrary,
)
from support_two_cycle_shared_pair_descent_gate import max_abs


HERE = Path(__file__).resolve().parent
OUT = HERE / "support_recursive_resolution_obstruction_gate.json"
ETA_SEVEN = ETA_EIGHT * (2.0 / 3.0)
SCAN_SOURCE_SINGLE = 0.4
REFERENCE_ETA = ETA_NATIVE
TOL = 1.0e-9


def scalar_conditional_coefficients(n, source_single, target_ratio, reference_eta):
    """Three invariant-sector solve without constructing n x n matrices."""
    c_source = 1.0 / (n + 3.0)
    c_target = 1.0 / (n + 2.0)
    alpha2 = 1.0 - 1.0 / ((n + 3.0) ** 2)
    beta_plus2 = 1.0 - 2.0 / ((n + 2.0) * (n + 3.0))
    gamma_source = reference_eta * (
        c_source - math.sqrt(1.0 - c_source * c_source)
    )
    gamma_target = reference_eta * (
        c_target - math.sqrt(1.0 - c_target * c_target)
    )
    pair_offset = (
        (source_single / reference_eta) ** 2
        * (gamma_source - reference_eta * reference_eta)
    )
    pair_plus = source_single * source_single + pair_offset * beta_plus2
    pair_minus = source_single * source_single + pair_offset
    pair_rest = source_single * source_single
    single_plus = 2.0 * source_single * (
        alpha2 * (1.0 - c_target) - 1.0
    )
    single_minus = 2.0 * source_single * (
        alpha2 * (1.0 + c_target) - 1.0
    )
    single_rest = -2.0 * source_single
    target_single = target_ratio * source_single
    target_span = (
        (target_single / reference_eta) ** 2 * gamma_target
    )
    target_rest = target_single * target_single
    linear = np.asarray((
        (1.0, single_plus, pair_plus),
        (1.0, single_minus, pair_minus),
        (1.0, single_rest, pair_rest),
    ))
    coefficients = np.linalg.solve(
        linear, np.asarray((target_span, target_span, target_rest))
    )
    return {
        "coefficients": coefficients,
        "z_pp": float(coefficients[0] + 2.0 * coefficients[1] + coefficients[2]),
        "alpha_squared": alpha2,
    }


def native_reference_ratio_ceiling(n, source_single, reference_eta):
    # All target coefficients scale quadratically with the target ratio, so
    # z_pp(r)=r^2 z_pp(1).  The active bound z_pp<=1 is exact.
    unit = scalar_conditional_coefficients(
        n, source_single, 1.0, reference_eta
    )
    pair_ceiling = 1.0 / math.sqrt(unit["z_pp"])
    alpha2 = unit["alpha_squared"]
    single_ceiling = alpha2 / (
        1.0 + source_single - source_single * alpha2
    )
    return pair_ceiling, single_ceiling


def native_reference_scan():
    rows = []
    for n in range(5, 16):
        pair_ceiling, single_ceiling = native_reference_ratio_ceiling(
            n, SCAN_SOURCE_SINGLE, REFERENCE_ETA
        )
        interior_ratio = pair_ceiling * (1.0 - 1.0e-4)
        interior = scalar_conditional_coefficients(
            n, SCAN_SOURCE_SINGLE, interior_ratio, REFERENCE_ETA
        )
        alpha2 = interior["alpha_squared"]
        slope = interior_ratio / alpha2
        bias = (
            interior_ratio
            * SCAN_SOURCE_SINGLE
            * (1.0 / alpha2 - 1.0)
        )
        conditional = conditional_targets(
            interior["coefficients"], slope, bias
        )
        solution = solve_projective_count_kernel(n, conditional, n)
        scalar = scalar_conditional_coefficients(
            n, SCAN_SOURCE_SINGLE, pair_ceiling, REFERENCE_ETA
        )
        rows.append({
            "n": n,
            "pair_ratio_ceiling": pair_ceiling,
            "single_ratio_ceiling": single_ceiling,
            "one_minus_pair_ceiling": 1.0 - pair_ceiling,
            "n_times_loss": n * (1.0 - pair_ceiling),
            "boundary_z_pp_residual": abs(scalar["z_pp"] - 1.0),
            "interior_ratio": interior_ratio,
            "interior_projective_floor": solution[
                "optimized_common_floor"
            ],
            "interior_hierarchy_residual": solution[
                "equality_residual"
            ],
            "interior_frechet_slack": conditional[
                "minimum_frechet_slack"
            ],
        })
    return rows


def asymptotic_ratio_controls():
    critical_k = (
        (1.0 + SCAN_SOURCE_SINGLE)
        * (REFERENCE_ETA + SCAN_SOURCE_SINGLE)
        / (2.0 * REFERENCE_ETA)
    )
    sizes = (20, 50, 100, 200, 500, 1000, 5000, 10000)
    rows = []
    log_product = 0.0
    next_size_index = 0
    for n in range(5, sizes[-1] + 1):
        pair_ceiling, _ = native_reference_ratio_ceiling(
            n, SCAN_SOURCE_SINGLE, REFERENCE_ETA
        )
        log_product += math.log(pair_ceiling)
        if n == sizes[next_size_index]:
            rows.append({
                "n": n,
                "pair_ratio_ceiling": pair_ceiling,
                "n_times_loss": n * (1.0 - pair_ceiling),
                "partial_product_from_n5": math.exp(log_product),
            })
            next_size_index += 1
            if next_size_index == len(sizes):
                break
    fitted_power = float(np.polyfit(
        np.log([row["n"] for row in rows[-5:]]),
        np.log([row["partial_product_from_n5"] for row in rows[-5:]]),
        1,
    )[0])
    return critical_k, rows, fitted_power


def inherited_schedule_certificate():
    # With delta=(n+3)^-2 and r=1-2delta, the exact gap below the single-law
    # stochastic ceiling is ((1-s)delta+2s delta^2)/(1+s delta)>=0 for 0<=s<=1.
    control_rows = []
    for n in (3, 4, 5, 8, 20, 100):
        delta = 1.0 / ((n + 3.0) ** 2)
        ratio = 1.0 - 2.0 * delta
        minimum_gap = math.inf
        maximum_mean = 0.0
        for source_single in np.linspace(0.0, 1.0, 101):
            alpha2 = 1.0 - delta
            ceiling = alpha2 / (
                1.0 + source_single - source_single * alpha2
            )
            minimum_gap = min(minimum_gap, ceiling - ratio)
            slope = ratio / alpha2
            bias = ratio * source_single * (1.0 / alpha2 - 1.0)
            maximum_mean = max(maximum_mean, abs(slope + bias), abs(-slope + bias))
        control_rows.append({
            "n": n,
            "ratio": ratio,
            "minimum_single_ceiling_gap_over_s_in_0_1": minimum_gap,
            "maximum_absolute_conditional_mean": maximum_mean,
        })
    # Product over target sizes n>=3, equivalently m=n+3>=6.
    root_two = math.sqrt(2.0)
    infinite_product = (
        gamma_function(6.0) ** 2
        / (gamma_function(6.0 - root_two) * gamma_function(6.0 + root_two))
    )
    return {
        "ratio_formula": "r_n=1-2/(n+3)^2",
        "exact_ceiling_gap": "((1-s)delta+2s delta^2)/(1+s delta)",
        "control_rows": control_rows,
        "infinite_product_n_ge_3": float(infinite_product),
        "interpretation": (
            "if all pair/higher laws are inherited rather than re-anchored, "
            "independent bit channels with this schedule are positive, "
            "spectator-local, covariant, composable, and retain nonzero "
            "limiting single resolution"
        ),
    }


def finite_eight_to_seven_control():
    row_nine = native_comparison(9)
    row_eight = native_comparison(8)
    row_seven = native_comparison(7)
    source_pair_nine = canonical_pair_correlation(
        row_nine["source_rays"], 0, 1, ETA_FINE, row_nine["source_c"]
    )
    kernel_nine = build_projective_kernel(
        row_nine, ETA_FINE, source_pair_nine, ETA_NATIVE, ETA_NINE
    )
    source_pair_eight = (
        (ETA_NINE / ETA_NATIVE) ** 2
        * canonical_pair_correlation(
            row_eight["source_rays"], 0, 1, ETA_NATIVE, row_eight["source_c"]
        )
    )
    kernel_eight = build_projective_kernel(
        row_eight, ETA_NINE, source_pair_eight, ETA_NATIVE, ETA_EIGHT
    )
    source_pair_seven = (
        (ETA_EIGHT / ETA_NATIVE) ** 2
        * canonical_pair_correlation(
            row_seven["source_rays"], 0, 1, ETA_NATIVE, row_seven["source_c"]
        )
    )
    kernel_seven = build_projective_kernel(
        row_seven, ETA_EIGHT, source_pair_seven, ETA_NATIVE, ETA_SEVEN
    )

    fine_system = orbit_moment_system(10)
    fine_solution = maximize_scaled_margin(
        fine_system, ETA_FINE, build_dual=False
    )
    fine_parent = parent_from_orbit_solution(fine_system, fine_solution)
    parent_nine, _, _ = apply_count_kernel(
        compress_parent(
            restrict_arbitrary(fine_parent, range(9)), row_nine["comparison"]
        ),
        9,
        kernel_nine["kernel"],
    )
    parent_eight, _, _ = apply_count_kernel(
        compress_parent(
            restrict_arbitrary(parent_nine, range(8)), row_eight["comparison"]
        ),
        8,
        kernel_eight["kernel"],
    )
    parent_seven, _, _ = apply_count_kernel(
        compress_parent(
            restrict_arbitrary(parent_eight, range(7)), row_seven["comparison"]
        ),
        7,
        kernel_seven["kernel"],
    )

    # Direct composite control.
    direct_kernel = (
        marginal_kernel_matrix(9, 7, kernel_nine["kernel"])
        @ marginal_kernel_matrix(8, 7, kernel_eight["kernel"])
        @ full_kernel_matrix(7, kernel_seven["kernel"])
    )
    direct_comparison = (
        row_seven["comparison"]
        @ row_eight["comparison"]
        @ row_nine["comparison"]
    )
    parent_direct = apply_kernel_matrix(
        compress_parent(
            restrict_arbitrary(fine_parent, range(7)), direct_comparison
        ),
        direct_kernel,
    )

    # New deletion-order control: after dropping original cap 9, exchange
    # original caps 7 and 8, then delete 7 before 8.
    swap = list(range(9))
    swap[7], swap[8] = 8, 7
    representation = permutation_representation(row_eight["source_rays"], swap)
    parent_eight_alt, _, _ = apply_count_kernel(
        compress_parent(
            restrict_arbitrary(parent_nine, tuple(range(7)) + (8,)),
            row_eight["comparison"] @ representation,
        ),
        8,
        kernel_eight["kernel"],
    )
    parent_seven_alt, _, _ = apply_count_kernel(
        compress_parent(
            restrict_arbitrary(parent_eight_alt, range(7)),
            row_seven["comparison"],
        ),
        7,
        kernel_seven["kernel"],
    )

    identity, singles, pairs = moments(parent_seven, 7)
    target_single = ETA_SEVEN * (
        2.0 * np.outer(
            row_seven["target_rays"][0], row_seven["target_rays"][0]
        ) - np.eye(7)
    )
    target_pair = native_coarse_pair(
        row_seven, ETA_NATIVE, ETA_SEVEN
    )
    return {
        "eta_seven": ETA_SEVEN,
        "kernel_coefficients": kernel_seven["coefficients"].tolist(),
        "coefficient_residual": kernel_seven["coefficient_residual"],
        "frechet_slack": kernel_seven["conditional"][
            "minimum_frechet_slack"
        ],
        "optimized_count_cell_floor": kernel_seven["solution"][
            "optimized_common_floor"
        ],
        "hierarchy_residual": kernel_seven["solution"]["equality_residual"],
        "maximum_spectator_residual": max(
            row["spectator_independence_residual"]
            for row in kernel_seven["locality"]
        ),
        "parent_minimum_eigenvalue": parent_minimum_eigenvalue(parent_seven),
        "completeness_residual": max_abs(identity - np.eye(7)),
        "single_law_residual": max_abs(singles[0] - target_single),
        "pair_law_residual": max_abs(pairs[(0, 1)] - target_pair),
        "direct_composite_parent_residual": parent_difference(
            parent_seven, parent_direct
        ),
        "alternate_deletion_parent_residual": parent_difference(
            parent_seven, parent_seven_alt
        ),
        "direct_kernel_minimum_transition": float(np.min(direct_kernel)),
        "direct_kernel_row_residual": max_abs(
            np.sum(direct_kernel, axis=1) - 1.0
        ),
    }


def main():
    finite = finite_eight_to_seven_control()
    scan = native_reference_scan()
    critical_k, asymptotic_rows, fitted_product_power = (
        asymptotic_ratio_controls()
    )
    inherited = inherited_schedule_certificate()
    gates = {
        "eight_to_seven_conditional_span_exact": finite[
            "coefficient_residual"
        ] < TOL,
        "eight_to_seven_kernel_strictly_projective": min(
            finite["frechet_slack"], finite["optimized_count_cell_floor"]
        ) > 1.0e-4,
        "eight_to_seven_kernel_spectator_local": finite[
            "maximum_spectator_residual"
        ] < TOL,
        "seven_cap_parent_positive_and_complete": (
            finite["parent_minimum_eigenvalue"] > -TOL
            and finite["completeness_residual"] < TOL
        ),
        "seven_cap_single_and_pair_laws_exact": max(
            finite["single_law_residual"], finite["pair_law_residual"]
        ) < TOL,
        "three_step_direct_composite_square_exact": finite[
            "direct_composite_parent_residual"
        ] < TOL,
        "new_deletion_order_square_exact": finite[
            "alternate_deletion_parent_residual"
        ] < TOL,
        "native_reference_pair_ceiling_is_stronger_than_single_ceiling": all(
            row["pair_ratio_ceiling"] < row["single_ratio_ceiling"]
            for row in scan
        ),
        "native_reference_ceiling_is_exactly_zpp_boundary": max(
            row["boundary_z_pp_residual"] for row in scan
        ) < TOL,
        "full_projective_LP_reaches_near_pair_ceiling": min(
            row["interior_projective_floor"] for row in scan
        ) > 1.0e-7,
        "native_reference_loss_is_inverse_linear": abs(
            asymptotic_rows[-1]["n_times_loss"] - critical_k
        ) < 1.0e-3,
        "native_reference_partial_product_tends_to_zero": (
            asymptotic_rows[-1]["partial_product_from_n5"] < 1.0e-3
            and fitted_product_power < -0.9
        ),
        "inherited_inverse_square_schedule_is_stochastic": max(
            row["maximum_absolute_conditional_mean"]
            for row in inherited["control_rows"]
        ) <= 1.0 + TOL,
        "inherited_schedule_has_positive_infinite_product": inherited[
            "infinite_product_n_ge_3"
        ] > 0.69,
    }
    gates = {key: bool(value) for key, value in gates.items()}
    payload = {
        "gate": "recursive resolution schedule obstruction and inherited-law escape",
        "scope": (
            "exact finite 10-to-9-to-8-to-7 control; conditional all-n "
            "stochastic-law analysis.  Positive all-n quantum parent existence "
            "is not established"
        ),
        "finite_eight_to_seven_control": finite,
        "native_reference_reanchoring": {
            "source_single_for_scan": SCAN_SOURCE_SINGLE,
            "canonical_reference_eta": REFERENCE_ETA,
            "active_constraint": "conditional z_pp <= 1",
            "asymptotic_statement": (
                "for r_n=1-k/n+o(1/n), n(z_pp-1) tends to "
                "-2k+(1+s)(1+s/h)"
            ),
            "critical_k_formula": "(1+s)(h+s)/(2h)",
            "critical_k": critical_k,
            "finite_rows": scan,
            "asymptotic_rows": asymptotic_rows,
            "fitted_partial_product_power": fitted_product_power,
            "verdict": (
                "re-anchoring every carrier to the independently canonical "
                "native reference law forces a nonsummable 1/n resolution "
                "loss and zero infinite-depth sharpness"
            ),
        },
        "inherited_law_escape": inherited,
        "interpretation": (
            "the finite functor extends cleanly to seven caps, but its old "
            "constant-ratio schedule cannot be extrapolated.  More deeply, "
            "native canonical re-anchoring itself forces vanishing resolution. "
            "If lower pair/higher laws are instead defined by functorial "
            "inheritance, an explicit independent-bit inverse-square schedule "
            "keeps nonzero limiting resolution.  This removes the classical "
            "channel obstruction but does not construct positive fine parents "
            "at unbounded carrier size"
        ),
        "gates": gates,
        "all_gates_pass": all(gates.values()),
    }
    OUT.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")

    print("=== RECURSIVE RESOLUTION OBSTRUCTION GATE ===")
    print(
        "8->7 floor/locality/min eigen: "
        f"{finite['optimized_count_cell_floor']:.6e} / "
        f"{finite['maximum_spectator_residual']:.3e} / "
        f"{finite['parent_minimum_eigenvalue']:.6e}"
    )
    print(
        "three-step direct/alternate deletion residual: "
        f"{finite['direct_composite_parent_residual']:.3e} / "
        f"{finite['alternate_deletion_parent_residual']:.3e}"
    )
    print(
        "native-reference kcrit / n=10000 control: "
        f"{critical_k:.9f} / "
        f"{asymptotic_rows[-1]['n_times_loss']:.9f}"
    )
    print(
        "native/inherited limiting products: "
        f"{asymptotic_rows[-1]['partial_product_from_n5']:.6e} / "
        f"{inherited['infinite_product_n_ge_3']:.9f}"
    )
    print(f"gates: {sum(gates.values())}/{len(gates)}")
    print(f"all gates pass: {all(gates.values())}")
    print(f"wrote {OUT}")


if __name__ == "__main__":
    main()
