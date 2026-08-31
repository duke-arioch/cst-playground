"""Analytic all-n projective frame-POVM tower for equiangular cap carriers.

For n unit rays with overlap -1/(n+2), the frame operator has eigenvalues
(n+3)/(n+2) on the standard sector and 3/(n+2) on the trivial sector.  Hence

    F_i^(n) = lambda (n+2)/(n+3) P_i,
    F_0^(n) = I - sum_i F_i^(n)

is a positive (strict for lambda<1) n+1-outcome POVM.  The native carrier
coisometry satisfies t_(n+1) alpha_n^2=t_n, so retained cap outcomes descend
exactly and every deleted cap outcome merges into F_0.

Binary cap reads are secondary classical reads of this durable frame outcome.
The gate certifies effects/POVMs and their projective stochastic record map; it
does not yet certify a unique all-causet CP instrument realization.
"""

from __future__ import annotations

import json
import math
from pathlib import Path

import numpy as np
from support_postprocessed_projective_descent_gate import (
    native_comparison,
    permutation_representation,
    ray_data,
)
from support_two_cycle_shared_pair_descent_gate import max_abs, min_eigenvalue


HERE = Path(__file__).resolve().parent
OUT = HERE / "support_frame_povm_projective_tower_gate.json"
TOL = 1.0e-9


def frame_scale(n, lam):
    return lam * (n + 2.0) / (n + 3.0)


def binary_resolution(n, lam):
    scale = frame_scale(n, lam)
    return scale / (2.0 - scale)


def frame_parent(n, lam):
    _, rays = ray_data(n)
    scale = frame_scale(n, lam)
    cap_effects = tuple(scale * np.outer(ray, ray) for ray in rays)
    null_effect = np.eye(n) - sum(cap_effects)
    return {
        "rays": rays,
        "scale": scale,
        "effects": (null_effect,) + cap_effects,
    }


def binary_parent(frame):
    n = len(frame["rays"])
    eta = binary_resolution(n, frame["scale"] * (n + 3.0) / (n + 2.0))
    baseline_plus = (1.0 - eta) / 2.0
    parent = {}
    for mask in range(1 << n):
        effect = np.zeros((n, n))
        for outcome, frame_effect in enumerate(frame["effects"]):
            probability = 1.0
            for bit in range(n):
                plus_probability = (
                    1.0 if outcome == bit + 1 else baseline_plus
                )
                probability *= (
                    plus_probability
                    if mask & (1 << bit)
                    else 1.0 - plus_probability
                )
            effect += probability * frame_effect
        parent[mask] = effect
    return parent, eta, baseline_plus


def binary_moments(parent, n):
    identity = sum(parent.values())
    singles = []
    pairs = {}
    for i in range(n):
        singles.append(sum(
            (1.0 if mask & (1 << i) else -1.0) * effect
            for mask, effect in parent.items()
        ))
        for j in range(i + 1, n):
            pairs[(i, j)] = sum(
                (1.0 if mask & (1 << i) else -1.0)
                * (1.0 if mask & (1 << j) else -1.0)
                * effect
                for mask, effect in parent.items()
            )
    return identity, singles, pairs


def permute_mask(mask, permutation):
    output = 0
    for source, target in enumerate(permutation):
        if mask & (1 << source):
            output |= 1 << target
    return output


def main():
    lambdas = (1.0, 0.9, 0.5)
    rows = []
    maximum_frame_spectrum_residual = 0.0
    maximum_completeness_residual = 0.0
    minimum_frame_eigenvalue = math.inf
    minimum_strict_null_eigenvalue = math.inf
    maximum_adjacent_retained_residual = 0.0
    maximum_adjacent_null_merge_residual = 0.0
    maximum_covariance_residual = 0.0
    maximum_two_delete_path_residual = 0.0

    for lam in lambdas:
        for n in range(3, 41):
            frame = frame_parent(n, lam)
            effects = frame["effects"]
            null_eigenvalues = np.linalg.eigvalsh(
                (effects[0] + effects[0].T) / 2.0
            )
            expected_standard = 1.0 - lam
            expected_trivial = 1.0 - 3.0 * lam / (n + 3.0)
            expected = sorted(
                [expected_standard] * (n - 1) + [expected_trivial]
            )
            spectrum_residual = max_abs(
                np.sort(null_eigenvalues) - np.asarray(expected)
            )
            maximum_frame_spectrum_residual = max(
                maximum_frame_spectrum_residual, spectrum_residual
            )
            completeness = max_abs(sum(effects) - np.eye(n))
            maximum_completeness_residual = max(
                maximum_completeness_residual, completeness
            )
            minimum_frame_eigenvalue = min(
                minimum_frame_eigenvalue,
                min(min_eigenvalue(effect) for effect in effects),
            )
            if lam < 1.0:
                minimum_strict_null_eigenvalue = min(
                    minimum_strict_null_eigenvalue,
                    min_eigenvalue(effects[0]),
                )

            if n <= 12:
                permutation = list(range(n))
                permutation[0], permutation[1] = 1, 0
                representation = permutation_representation(
                    frame["rays"], permutation
                )
                covariance = max(
                    max_abs(
                        representation @ effects[index + 1]
                        @ representation.T
                        - effects[permutation[index] + 1]
                    )
                    for index in range(n)
                )
                covariance = max(
                    covariance,
                    max_abs(
                        representation @ effects[0]
                        @ representation.T - effects[0]
                    ),
                )
                maximum_covariance_residual = max(
                    maximum_covariance_residual, covariance
                )

            if n < 40:
                source = frame_parent(n + 1, lam)
                comparison = native_comparison(n)["comparison"]
                target = frame
                retained_residual = max(
                    max_abs(
                        comparison @ source["effects"][index + 1]
                        @ comparison.T - target["effects"][index + 1]
                    )
                    for index in range(n)
                )
                null_merge_residual = max_abs(
                    comparison
                    @ (source["effects"][0] + source["effects"][n + 1])
                    @ comparison.T
                    - target["effects"][0]
                )
                maximum_adjacent_retained_residual = max(
                    maximum_adjacent_retained_residual, retained_residual
                )
                maximum_adjacent_null_merge_residual = max(
                    maximum_adjacent_null_merge_residual,
                    null_merge_residual,
                )

            rows.append({
                "lambda": lam,
                "n": n,
                "frame_scale": frame["scale"],
                "binary_resolution": binary_resolution(n, lam),
                "null_minimum_eigenvalue": float(np.min(null_eigenvalues)),
                "null_maximum_eigenvalue": float(np.max(null_eigenvalues)),
                "spectrum_residual": spectrum_residual,
                "completeness_residual": completeness,
            })

        # Representative two-delete path/order control for n+2=10 -> n=8.
        source = frame_parent(10, lam)
        middle_row = native_comparison(9)
        target_row = native_comparison(8)
        direct = target_row["comparison"] @ middle_row["comparison"]
        swap = list(range(10))
        swap[8], swap[9] = 9, 8
        swap_representation = permutation_representation(
            middle_row["source_rays"], swap
        )
        target = frame_parent(8, lam)
        retained = max(
            max_abs(
                direct @ source["effects"][index + 1] @ direct.T
                - target["effects"][index + 1]
            )
            for index in range(8)
        )
        merged = max_abs(
            direct
            @ (
                source["effects"][0]
                + source["effects"][9]
                + source["effects"][10]
            )
            @ direct.T
            - target["effects"][0]
        )
        order = max_abs(direct - direct @ swap_representation)
        maximum_two_delete_path_residual = max(
            maximum_two_delete_path_residual, retained, merged, order
        )

    binary_rows = []
    minimum_binary_effect_eigenvalue = math.inf
    maximum_binary_completeness_residual = 0.0
    maximum_binary_single_residual = 0.0
    maximum_binary_covariance_residual = 0.0
    for lam in lambdas:
        for n in range(3, 11):
            frame = frame_parent(n, lam)
            parent, eta, baseline = binary_parent(frame)
            identity, singles, _ = binary_moments(parent, n)
            expected_single = eta * (
                2.0 * np.outer(frame["rays"][0], frame["rays"][0])
                - np.eye(n)
            )
            minimum = min(min_eigenvalue(effect) for effect in parent.values())
            completeness = max_abs(identity - np.eye(n))
            single_residual = max_abs(singles[0] - expected_single)
            permutation = list(range(n))
            permutation[0], permutation[1] = 1, 0
            representation = permutation_representation(
                frame["rays"], permutation
            )
            covariance = max(
                max_abs(
                    representation @ effect @ representation.T
                    - parent[permute_mask(mask, permutation)]
                )
                for mask, effect in parent.items()
            )
            minimum_binary_effect_eigenvalue = min(
                minimum_binary_effect_eigenvalue, minimum
            )
            maximum_binary_completeness_residual = max(
                maximum_binary_completeness_residual, completeness
            )
            maximum_binary_single_residual = max(
                maximum_binary_single_residual, single_residual
            )
            maximum_binary_covariance_residual = max(
                maximum_binary_covariance_residual, covariance
            )
            binary_rows.append({
                "lambda": lam,
                "n": n,
                "eta": eta,
                "baseline_plus_probability": baseline,
                "minimum_effect_eigenvalue": minimum,
                "completeness_residual": completeness,
                "single_residual": single_residual,
                "covariance_residual": covariance,
            })

    # The adjacent binary-resolution ratio telescopes because eta_n(lambda)
    # has a finite positive limit lambda/(2-lambda).
    resolution_products = []
    for lam in lambdas:
        limiting_eta = lam / (2.0 - lam)
        eta_three = binary_resolution(3, lam)
        direct_product = eta_three / limiting_eta
        product = 1.0
        for n in range(3, 100000):
            product *= binary_resolution(n, lam) / binary_resolution(n + 1, lam)
        resolution_products.append({
            "lambda": lam,
            "eta_n3": eta_three,
            "eta_infinity": limiting_eta,
            "exact_infinite_ratio_product": direct_product,
            "finite_product_to_n100000": product,
            "product_residual": abs(product - direct_product),
        })

    gates = {
        "frame_null_spectrum_formula_exact": (
            maximum_frame_spectrum_residual < TOL
        ),
        "frame_POVMs_complete_for_all_scanned_n": (
            maximum_completeness_residual < TOL
        ),
        "frame_POVMs_positive_including_lambda_one_boundary": (
            minimum_frame_eigenvalue > -TOL
        ),
        "lambda_below_one_gives_strict_null_effect": (
            minimum_strict_null_eigenvalue > 0.09
        ),
        "frame_tower_permutation_covariant": (
            maximum_covariance_residual < TOL
        ),
        "retained_frame_outcomes_descend_exactly": (
            maximum_adjacent_retained_residual < TOL
        ),
        "deleted_frame_outcome_merges_into_null_exactly": (
            maximum_adjacent_null_merge_residual < TOL
        ),
        "two_delete_frame_composition_and_order_exact": (
            maximum_two_delete_path_residual < TOL
        ),
        "binary_read_parents_positive": minimum_binary_effect_eigenvalue > -TOL,
        "binary_read_parents_complete": (
            maximum_binary_completeness_residual < TOL
        ),
        "binary_read_single_law_exact": maximum_binary_single_residual < TOL,
        "binary_read_parents_permutation_covariant": (
            maximum_binary_covariance_residual < TOL
        ),
        "binary_resolution_has_positive_all_n_limit": all(
            row["eta_infinity"] > 0.0 for row in resolution_products
        ),
        "binary_resolution_products_telescope": max(
            row["product_residual"] for row in resolution_products
        ) < 2.0e-5,
        "maximal_lambda_product_is_five_sevenths": abs(
            next(
                row["exact_infinite_ratio_product"]
                for row in resolution_products if row["lambda"] == 1.0
            ) - 5.0 / 7.0
        ) < TOL,
    }
    gates = {key: bool(value) for key, value in gates.items()}
    payload = {
        "gate": "analytic projective frame-POVM tower",
        "scope": (
            "all n>=3 analytic effect/record construction on the equiangular "
            "native cap carriers; binary effects checked explicitly through "
            "n=10.  A unique all-causet CP instrument is not constructed"
        ),
        "analytic_construction": {
            "frame_effect": "F_i=lambda (n+2)/(n+3) P_i",
            "null_effect": "F_0=I-sum_i F_i",
            "null_spectrum": {
                "standard_multiplicity_n_minus_1": "1-lambda",
                "trivial_multiplicity_1": "1-3lambda/(n+3)",
            },
            "descent_identity": (
                "lambda (n+3)/(n+4) alpha_n^2 = "
                "lambda (n+2)/(n+3)"
            ),
            "record_map": (
                "retained cap outcome i maps to i; every deleted cap outcome "
                "merges with the null outcome 0"
            ),
            "binary_read": {
                "matching_frame_outcome_plus_probability": 1.0,
                "other_outcome_plus_probability": "(1-eta_n)/2",
                "eta_n": (
                    "[lambda(n+2)/(n+3)] / "
                    "[2-lambda(n+2)/(n+3)]"
                ),
                "eta_infinity": "lambda/(2-lambda)",
            },
        },
        "maximum_residuals": {
            "frame_spectrum": maximum_frame_spectrum_residual,
            "frame_completeness": maximum_completeness_residual,
            "frame_covariance": maximum_covariance_residual,
            "adjacent_retained_descent": maximum_adjacent_retained_residual,
            "adjacent_null_merge": maximum_adjacent_null_merge_residual,
            "two_delete_path": maximum_two_delete_path_residual,
            "binary_completeness": maximum_binary_completeness_residual,
            "binary_single": maximum_binary_single_residual,
            "binary_covariance": maximum_binary_covariance_residual,
        },
        "minimum_eigenvalues": {
            "all_frame_effects": minimum_frame_eigenvalue,
            "strict_null_lambda_below_one": minimum_strict_null_eigenvalue,
            "all_explicit_binary_parent_effects": minimum_binary_effect_eigenvalue,
        },
        "frame_rows": rows,
        "binary_rows": binary_rows,
        "resolution_products": resolution_products,
        "interpretation": (
            "a closed positive all-n parent-effect tower exists once the "
            "durable primary outcome is the covariant frame record rather than "
            "an independently canonical binary law at every n.  Binary cap "
            "observables are classical context reads of that record and retain "
            "nonzero limiting resolution.  The free lambda and the choice of "
            "frame observer law are bridge data; arbitrary-causet support and "
            "CP instrument descent remain open"
        ),
        "gates": gates,
        "all_gates_pass": all(gates.values()),
    }
    OUT.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")

    print("=== PROJECTIVE FRAME-POVM TOWER GATE ===")
    print(
        "frame descent/null/path residuals: "
        f"{maximum_adjacent_retained_residual:.3e} / "
        f"{maximum_adjacent_null_merge_residual:.3e} / "
        f"{maximum_two_delete_path_residual:.3e}"
    )
    print(
        "binary min eigenvalue/single residual: "
        f"{minimum_binary_effect_eigenvalue:.3e} / "
        f"{maximum_binary_single_residual:.3e}"
    )
    print(
        "lambda=1 eta3/etaInf/product: "
        f"{binary_resolution(3,1.0):.9f} / 1.000000000 / "
        f"{next(row['exact_infinite_ratio_product'] for row in resolution_products if row['lambda']==1.0):.9f}"
    )
    print(f"gates: {sum(gates.values())}/{len(gates)}")
    print(f"all gates pass: {all(gates.values())}")
    print(f"wrote {OUT}")


if __name__ == "__main__":
    main()
