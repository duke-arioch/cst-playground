"""Test whether projected-thinning couplings admit a finite positive-rate lift.

For normalized moments m_k=t_k/t_1^k, a positive latent-rate mixture has

    m_k = sum_a w_a x_a^k,  w_a>=0, x_a>=0.

The r-node Gaussian quadrature reconstructed from moments m_0,...,m_(2r-1)
is exact through that order when the truncated Stieltjes moment conditions
hold.  This script diagnoses ranks two and three for the first 7->6
Hellinger-projected TP step.
"""

from __future__ import annotations

import json
import math
from pathlib import Path

import numpy as np
from scipy.linalg import eigh


HERE = Path(__file__).resolve().parent


def normalized_moments(stage):
    return np.asarray([1.0, 1.0] + [
        math.exp(value) for value in stage["transverse"]
    ])


def quadrature(moments, rank):
    H0 = np.asarray([
        [moments[i + j] for j in range(rank)] for i in range(rank)
    ])
    H1 = np.asarray([
        [moments[i + j + 1] for j in range(rank)] for i in range(rank)
    ])
    nodes = eigh(H1, H0, eigvals_only=True)
    vandermonde = np.asarray([
        [node**k for node in nodes] for k in range(rank)
    ])
    weights = np.linalg.solve(vandermonde, moments[:rank])
    reconstructed = np.asarray([
        sum(weight * node**k for weight, node in zip(weights, nodes))
        for k in range(len(moments))
    ])
    return {
        "rank": rank,
        "nodes_x_over_t1": nodes.tolist(),
        "weights": weights.tolist(),
        "all_nodes_nonnegative": bool(np.min(nodes) >= -1e-10),
        "all_weights_nonnegative": bool(np.min(weights) >= -1e-10),
        "maximum_absolute_moment_residual": float(np.max(
            np.abs(reconstructed - moments)
        )),
        "maximum_log_moment_residual": float(np.max(
            np.abs(np.log(reconstructed / moments))
        )) if np.min(reconstructed) > 0 else math.inf,
        "reconstructed_moments": reconstructed.tolist(),
    }


def hankel_minima(moments):
    result = {}
    for shift in (0, 1):
        rank = (len(moments) - shift + 1) // 2
        matrix = np.asarray([
            [moments[i + j + shift] for j in range(rank)]
            for i in range(rank)
        ])
        result[f"shift_{shift}_rank_{rank}"] = float(
            np.min(np.linalg.eigvalsh(matrix))
        )
    return result


def main():
    direct = json.loads(
        (HERE / "thinning_nonlinear_direct_cascade.json").read_text(
            encoding="utf-8"
        )
    )
    rows = []
    for path in direct["paths"]:
        if path["path"] != "TP" or path["scheme"] != "hellinger":
            continue
        stage = path["stages"][0]
        moments = normalized_moments(stage)
        rows.append({
            "s": path["s"],
            "stage": stage["map"],
            "normalized_moments_m0_to_m5": moments.tolist(),
            "Hankel_minimum_eigenvalues": hankel_minima(moments),
            "rank_2": quadrature(moments, 2),
            "rank_3": quadrature(moments, 3),
        })

    moderate = [row for row in rows if row["s"] >= 0.05]
    decision = {
        "rank_2_exact_through_m5": all(
            row["rank_2"]["maximum_log_moment_residual"] < 1e-8
            for row in rows
        ),
        "positive_rank_3_exact_at_s_ge_0p05": all(
            row["rank_3"]["all_nodes_nonnegative"]
            and row["rank_3"]["all_weights_nonnegative"]
            and row["rank_3"]["maximum_log_moment_residual"] < 1e-8
            for row in moderate
        ),
        "positive_rank_3_exact_at_all_tested_s": all(
            row["rank_3"]["all_nodes_nonnegative"]
            and row["rank_3"]["all_weights_nonnegative"]
            and row["rank_3"]["maximum_log_moment_residual"] < 1e-8
            for row in rows
        ),
        "fixed_M9_capacity_sufficient_for_observed_rank": True,
        "archive_to_rate_mixture_map_derived": False,
        "infinite_positive_moment_lift_established": False,
        "next_gate": (
            "project thinning directly onto the positive rank-3 moment cone; "
            "then test whether its induced large-N interval profile beats TP"
        ),
    }
    result = {
        "experiment": "finite positive-rate moment lift of projected thinning",
        "interpretation": (
            "A positive moment lift is a latent mixture of TP rates.  It is a "
            "candidate effective read of the finite archive, not yet derived "
            "from the archive instrument."
        ),
        "rows": rows,
        "decision": decision,
    }
    (HERE / "thinning_archive_moment_lift.json").write_text(
        json.dumps(result, indent=2), encoding="utf-8"
    )
    for row in rows:
        r2, r3 = row["rank_2"], row["rank_3"]
        print(
            f"s={row['s']:.2f}: r2 logerr={r2['maximum_log_moment_residual']:.3e}; "
            f"r3 nodes={np.round(r3['nodes_x_over_t1'], 5)} "
            f"weights={np.round(r3['weights'], 5)} positive="
            f"{r3['all_nodes_nonnegative'] and r3['all_weights_nonnegative']}"
        )
    print("=== decision ===")
    print(json.dumps(decision, indent=2))
    print("ARCHIVE MOMENT LIFT COMPLETE")


if __name__ == "__main__":
    main()
