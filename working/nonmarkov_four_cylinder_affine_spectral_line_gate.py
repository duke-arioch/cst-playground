"""Direct adverse-eigenvalue optimization on a feasible D4 affine line."""

from __future__ import annotations

import json
import math
import sys
from pathlib import Path

import numpy as np


HERE = Path(__file__).resolve().parent
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))

import nonmarkov_coarse_diagonal_quantum_gate as coarse_quantum  # noqa: E402
import nonmarkov_four_cylinder_durability_gate as four  # noqa: E402
import nonmarkov_four_cylinder_spectral_diagnostic as spectral_gate  # noqa: E402
import nonmarkov_npt_nullspace_gate as npt  # noqa: E402


FAMILY = "percolation_0.7"
SCAN_ITERATIONS = 120
REFINEMENT_STEPS = 14
JSON_PATH = HERE / "nonmarkov_four_cylinder_affine_spectral_line_gate.json"
MD_PATH = HERE / "nonmarkov_four_cylinder_affine_spectral_line_gate.md"
CACHE_PATH = HERE / "nonmarkov_four_cylinder_affine_spectral_line_lift.npz"


def aligned_lifts(size):
    base = np.load(four.CACHE_PATH)
    candidate = np.load(HERE / "nonmarkov_four_cylinder_optimized_lift.npz")
    base_key = base["left"].astype(np.int64) * size + base["right"]
    candidate_key = (
        candidate["left"].astype(np.int64) * size + candidate["right"]
    )
    keys = np.concatenate((base_key, candidate_key))
    unique, inverse = np.unique(keys, return_inverse=True)
    base_values = np.bincount(
        inverse[:len(base_key)], weights=base["value"], minlength=len(unique)
    )
    candidate_values = np.bincount(
        inverse[len(base_key):],
        weights=candidate["value"],
        minlength=len(unique),
    )
    return (
        (unique // size).astype(np.int32),
        (unique % size).astype(np.int32),
        base_values,
        candidate_values,
    )


def main():
    model = npt.build_model()
    paths, _, _ = four.build_four_path_space(model["paths"])
    size = len(paths)
    left, right, base, candidate = aligned_lifts(size)
    couplings = npt.peer.coupling_families()[FAMILY]
    weights = four.four_weights(paths, model, couplings)
    metric = np.sqrt(weights[left] * weights[right])
    whitened_base = base / metric
    whitened_delta = (candidate - base) / metric
    print("aligned affine line:", len(left), "edges", flush=True)

    evaluations = {}

    def evaluate(alpha, iterations=SCAN_ITERATIONS):
        key = (round(float(alpha), 14), iterations)
        if key not in evaluations:
            row = spectral_gate.lanczos(
                left, right,
                whitened_base + float(alpha) * whitened_delta,
                size, iterations,
            )
            evaluations[key] = row
            print(
                "alpha", f"{alpha:.9g}", "lambda_min",
                f"{row['estimated_minimum_eigenvalue']:.9g}", flush=True,
            )
        return evaluations[key]

    # f(alpha)=lambda_min(H0+alpha(H1-H0)) is concave.  Since alpha=1
    # improves on alpha=0, expand rightward until the maximum is bracketed.
    alpha_left = 0.0
    alpha_mid = 1.0
    value_left = evaluate(alpha_left)["estimated_minimum_eigenvalue"]
    value_mid = evaluate(alpha_mid)["estimated_minimum_eigenvalue"]
    if value_mid <= value_left:
        alpha_right = 1.0
        alpha_left = -1.0
        evaluate(alpha_left)
    else:
        alpha_right = 2.0
        value_right = evaluate(alpha_right)["estimated_minimum_eigenvalue"]
        while value_right > value_mid and alpha_right < 32.0:
            alpha_left, value_left = alpha_mid, value_mid
            alpha_mid, value_mid = alpha_right, value_right
            alpha_right *= 2.0
            value_right = evaluate(alpha_right)[
                "estimated_minimum_eigenvalue"
            ]

    golden = (math.sqrt(5.0) - 1.0) / 2.0
    a, b = alpha_left, alpha_right
    c = b - golden * (b - a)
    d = a + golden * (b - a)
    fc = evaluate(c)["estimated_minimum_eigenvalue"]
    fd = evaluate(d)["estimated_minimum_eigenvalue"]
    for _ in range(REFINEMENT_STEPS):
        if fc < fd:
            a, c, fc = c, d, fd
            d = a + golden * (b - a)
            fd = evaluate(d)["estimated_minimum_eigenvalue"]
        else:
            b, d, fd = d, c, fc
            c = b - golden * (b - a)
            fc = evaluate(c)["estimated_minimum_eigenvalue"]
    scan_alpha = c if fc >= fd else d
    final = evaluate(scan_alpha, spectral_gate.ITERATIONS)

    saved_three = json.loads(
        coarse_quantum.JSON_PATH.read_text(encoding="utf-8")
    )
    three_row = next(
        row for row in saved_three["families"] if row["family"] == FAMILY
    )
    epsilon_npt = three_row["epsilon_NPT"]
    lambda_min = final["estimated_minimum_eigenvalue"]
    epsilon_psd = math.inf if lambda_min >= 0.0 else -1.0 / lambda_min
    ratio = epsilon_npt / epsilon_psd

    base_result = json.loads(
        four.JSON_PATH.read_text(encoding="utf-8")
    )["public_null_lift"]
    candidate_result = json.loads(
        (HERE / "nonmarkov_four_cylinder_operator_optimizer.json").read_text(
            encoding="utf-8"
        )
    )
    base_residual = base_result[
        "maximum_D3_cylinder_recovery_residual"
    ]
    candidate_residual = candidate_result[
        "maximum_D3_cylinder_recovery_residual"
    ]
    inherited_residual_bound = (
        abs(1.0 - scan_alpha) * base_residual
        + abs(scan_alpha) * candidate_residual
    )
    exact = inherited_residual_bound < 1.0e-10

    final_values = base + scan_alpha * (candidate - base)
    active = np.abs(final_values) > 1.0e-13
    np.savez_compressed(
        CACHE_PATH,
        left=left[active], right=right[active], value=final_values[active],
    )
    scan_rows = [
        {
            "alpha": key[0],
            "iterations": key[1],
            "estimated_minimum_eigenvalue": row[
                "estimated_minimum_eigenvalue"
            ],
        }
        for key, row in sorted(evaluations.items())
    ]
    result = {
        "gate": "pass" if exact and ratio < 1.0 else "fail",
        "scope": "affine line between two exact ten-child-sector D4 lifts",
        "family": FAMILY,
        "D4_histories": size,
        "union_edges": len(left),
        "optimal_alpha": scan_alpha,
        "affine_cylinder_residual_upper_bound": inherited_residual_bound,
        "affine_DGC_residual": 0.0,
        "affine_public_endpoint_residual": 0.0,
        "exact_joint_lift_inherited": exact,
        "spectral": final,
        "D3_epsilon_NPT": epsilon_npt,
        "estimated_sign_specific_D4_epsilon_PSD": epsilon_psd,
        "estimated_threshold_ratio": ratio,
        "strict_PSD_NPT_interval_found": exact and ratio < 1.0,
        "scan": scan_rows,
        "concavity_basis": "lambda_min of an affine Hermitian family is concave",
        "global_optimality_caveat": "This is the optimum only on the one-dimensional line between the two known feasible lifts, not over the full affine sector.",
        "sparse_lift_cache": CACHE_PATH.name,
    }
    JSON_PATH.write_text(json.dumps(result, indent=2), encoding="utf-8")
    MD_PATH.write_text(
        f"""# Four-cylinder affine spectral-line gate

**{result['gate'].upper()}** on the exact affine line joining the
minimum-Euclidean and conditional-reference feasible lifts.

Concavity permits a direct one-dimensional maximum of the adverse minimum
eigenvalue.  The optimum occurs at `alpha = {scan_alpha:.9g}`, with
`lambda_min = {lambda_min:.9g}`, `epsilon_PSD = {epsilon_psd:.9g}`, and
threshold ratio **{ratio:.9g}**.  The required condition is ratio `< 1`.

Exact cylinder recovery is inherited by linearity, with conservative residual
bound `{inherited_residual_bound:.3e}`; DGC and public-endpoint residuals remain
zero.  This is an optimum on one feasible line, not the full operator-extension
SDP.
""",
        encoding="utf-8",
    )
    print(json.dumps(result, indent=2), flush=True)


if __name__ == "__main__":
    main()
