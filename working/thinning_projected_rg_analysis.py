"""Derived diagnostics for the projected-thinning tangent and affine flow."""

from __future__ import annotations

import json
from pathlib import Path

import numpy as np


HERE = Path(__file__).resolve().parent


def main():
    square = json.loads(
        (HERE / "thinning_projected_rg.json").read_text(encoding="utf-8")
    )
    full = json.loads(
        (HERE / "thinning_projected_rg_full.json").read_text(encoding="utf-8")
    )
    square_cells = {
        (cell["source_size"], cell["s"], cell["scheme"]): cell
        for cell in square["cells"]
    }
    full_cells = {
        (cell["source_size"], cell["s"], cell["scheme"]): cell
        for cell in full["cells"]
    }

    rows = []
    for composition in full["cross_horizon_compositions"]:
        s = composition["s"]
        scheme = composition["scheme"]
        matrix = np.asarray(composition["full_7_to_3_matrix"], dtype=float)
        _left, singular_values, right = np.linalg.svd(matrix)
        leading = right[0]

        delta = np.asarray(
            square_cells[(7, s, scheme)]["baseline_projection"]["transverse_drift"],
            dtype=float,
        )
        affine_stages = [{"after": "7->6", "delta": delta.tolist()}]
        for source_size in (6, 5, 4):
            jacobian = np.asarray(
                full_cells[(source_size, s, scheme)]["jacobians"]["0.02"]["matrix"],
                dtype=float,
            )
            drift = np.asarray(
                square_cells[(source_size, s, scheme)]
                ["baseline_projection"]["transverse_drift"], dtype=float
            )
            delta = drift + jacobian @ delta
            affine_stages.append({
                "after": f"{source_size}->{source_size-1}",
                "delta": delta.tolist(),
            })

        rows.append({
            "s": s,
            "scheme": scheme,
            "cumulative_7_to_3_norm": float(singular_values[0]),
            "leading_input_direction_delta2_to_delta6": leading.tolist(),
            "delta2_weight_fraction": float(leading[0] ** 2),
            "affine_stages_starting_on_TP": affine_stages,
            "final_generated_delta2": float(delta[0]),
        })

    hellinger = [row for row in rows if row["scheme"] == "hellinger"]
    euclidean = [row for row in rows if row["scheme"] == "euclidean"]
    result = {
        "experiment": "interpretation audit of projected-thinning RG",
        "rows": rows,
        "decision": {
            "all_Hellinger_cumulative_norms_below_one": all(
                row["cumulative_7_to_3_norm"] < 1 for row in hellinger
            ),
            "all_Euclidean_cumulative_norms_below_one": all(
                row["cumulative_7_to_3_norm"] < 1 for row in euclidean
            ),
            "freely_relevant_nongeometric_direction_observed": False,
            "TP_invariant_under_projected_thinning": False,
            "driven_transverse_trajectory_generated": True,
            "dominant_persistent_coordinate": "delta2=log(t2/t1^2)",
            "sparse_limit_marginality_warning": (
                "analytic J=1-(5/2)s+O(s^2); finite horizons do not classify N->infinity"
            ),
            "nonlinear_driven_fixed_trajectory_established": False,
        },
        "scope": (
            "finite N=7->3 projected cascade; Hellinger primary because Euclidean "
            "rare-sector coordinates become step-size unstable"
        ),
    }
    (HERE / "thinning_projected_rg_analysis.json").write_text(
        json.dumps(result, indent=2), encoding="utf-8"
    )
    print("=== projected thinning RG analysis ===")
    for row in rows:
        print(
            f"s={row['s']:.2f} {row['scheme']}: norm={row['cumulative_7_to_3_norm']:.4f} "
            f"delta2-weight={row['delta2_weight_fraction']:.3f} "
            f"generated-delta2={row['final_generated_delta2']:.4f}"
        )
    print("decision:", result["decision"])
    print("PROJECTED THINNING RG ANALYSIS COMPLETE")


if __name__ == "__main__":
    main()
