"""Direct projection of uniformly thinned TP onto finite moment cones.

The rank-r moment cone is

    t_k = sum_(a=1)^r w_a s_a^k,
    w_a > 0, s_a > 0, sum_a w_a = 1.

Unlike a truncated cumulant ansatz, this supplies a positive infinite coupling
sequence and therefore a genuine lift back to larger horizons.  Rank two is a
control; rank three is the smallest candidate suggested by the finite Hankel
test.  Hellinger projection is primary and Euclidean probability distance is a
scheme control.
"""

from __future__ import annotations

import importlib.util
import json
import math
from pathlib import Path

import numpy as np
from scipy.optimize import minimize


HERE = Path(__file__).resolve().parent
S_VALUES = (0.02, 0.05, 0.10)
SEED = 20260823
MOMENT_CONTINUATION_ORDER = 8


def load(name, filename):
    spec = importlib.util.spec_from_file_location(name, HERE / filename)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def softmax(values):
    shifted = values - float(np.max(values))
    weights = np.exp(shifted)
    return weights / float(np.sum(weights))


def decode(parameters, rank):
    logits = np.concatenate((np.asarray(parameters[:rank - 1]), [0.0]))
    weights = softmax(logits)
    nodes = np.exp(np.asarray(parameters[rank - 1:]))
    order = np.argsort(nodes)
    return weights[order], nodes[order]


def encode(weights, nodes):
    weights = np.asarray(weights, dtype=float)
    nodes = np.asarray(nodes, dtype=float)
    weights = np.maximum(weights, 1e-12)
    weights /= np.sum(weights)
    return np.concatenate((np.log(weights[:-1] / weights[-1]), np.log(nodes)))


def couplings(weights, nodes, maximum_k):
    return np.asarray([
        float(np.dot(weights, nodes**k)) for k in range(maximum_k + 1)
    ])


def normalized_log_moments(weights, nodes, maximum_k):
    values = couplings(weights, nodes, maximum_k)
    return np.asarray([
        math.log(values[k]) - k * math.log(values[1])
        for k in range(2, maximum_k + 1)
    ])


def generic_starts(rank, s, rng, quadrature=None):
    starts = []
    if quadrature is not None:
        q_weights = np.asarray(quadrature["weights"], dtype=float)
        q_nodes = s * np.asarray(quadrature["nodes_x_over_t1"], dtype=float)
        if len(q_weights) == rank and np.min(q_nodes) > 0 and np.min(q_weights) > 0:
            starts.append(encode(q_weights, q_nodes))
    if rank == 2:
        templates = (
            ((0.96, 0.04), (0.98, 1.60)),
            ((0.50, 0.50), (0.70, 1.30)),
            ((0.99, 0.01), (1.00, 2.00)),
        )
    else:
        templates = (
            ((0.02, 0.96, 0.02), (0.50, 1.00, 1.80)),
            ((0.10, 0.80, 0.10), (0.70, 1.00, 1.35)),
            ((0.001, 0.998, 0.001), (0.25, 1.00, 2.50)),
        )
    for weights, relative_nodes in templates:
        starts.append(encode(weights, s * np.asarray(relative_nodes)))
    random_weights = rng.dirichlet(np.ones(rank))
    random_nodes = s * np.exp(rng.normal(0.0, 0.7, rank))
    starts.append(encode(random_weights, random_nodes))
    return starts


def fit_mixture(projector, source_histogram, rank, scheme, s, starts):
    maximum_target_k = projector.target_size - 1

    def objective(parameters):
        weights, nodes = decode(parameters, rank)
        t = couplings(weights, nodes, maximum_target_k)
        target = projector.target_histogram(np.log(t[1:]))
        return projector.distance(source_histogram, target, scheme)

    bounds = [(-18.0, 18.0)] * (rank - 1) + [
        (math.log(s) - 5.0, math.log(s) + 5.0)
    ] * rank
    fits = []
    for start in starts:
        fit = minimize(
            objective,
            np.asarray(start),
            method="L-BFGS-B",
            bounds=bounds,
            options={"maxiter": 1200, "ftol": 2e-15, "gtol": 2e-9},
        )
        weights, nodes = decode(fit.x, rank)
        t = couplings(weights, nodes, maximum_target_k)
        target = projector.target_histogram(np.log(t[1:]))
        fits.append({
            "objective": float(fit.fun),
            "success": bool(fit.success),
            "message": str(fit.message),
            "weights": weights,
            "nodes": nodes,
            "TV": float(0.5 * np.sum(np.abs(source_histogram - target))),
            "normalized_log_moments": normalized_log_moments(
                weights, nodes, MOMENT_CONTINUATION_ORDER
            ),
            "at_node_bound": bool(
                np.min(np.log(nodes)) < math.log(s) - 4.95
                or np.max(np.log(nodes)) > math.log(s) + 4.95
            ),
        })
    fits.sort(key=lambda item: item["objective"])
    best = fits[0]
    top = fits[:min(3, len(fits))]
    spread = 0.0
    for first in top:
        for second in top:
            spread = max(spread, float(np.max(np.abs(
                first["normalized_log_moments"]
                - second["normalized_log_moments"]
            ))))
    return {
        "rank": rank,
        "scheme": scheme,
        "objective": best["objective"],
        "TV": best["TV"],
        "success": best["success"],
        "message": best["message"],
        "weights": best["weights"].tolist(),
        "nodes": best["nodes"].tolist(),
        "normalized_nodes": (best["nodes"] / float(np.dot(
            best["weights"], best["nodes"]
        ))).tolist(),
        "normalized_log_moments_delta2_to_delta8": (
            best["normalized_log_moments"].tolist()
        ),
        "effective_rank_weights_above_1e-4": int(np.sum(best["weights"] > 1e-4)),
        "at_node_bound": best["at_node_bound"],
        "top_three_log_moment_spread": spread,
        "all_start_objectives": [fit["objective"] for fit in fits],
        "successful_starts": sum(int(fit["success"]) for fit in fits),
    }


def main():
    linear = load("projected_linear_moment", "thinning_projected_rg.py")
    finite = linear.load("finite_region_moment", "finite_csg_interval_region.py")
    symbolic = linear.load("thin_symbolic_moment", "thinning_csg_symbolic.py")
    growth = linear.ExactGrowth(finite, symbolic, 7)
    projector = linear.ThinningProjector(growth, 7)
    rng = np.random.default_rng(SEED)
    quadrature_data = json.loads(
        (HERE / "thinning_archive_moment_lift.json").read_text(encoding="utf-8")
    )
    direct = json.loads(
        (HERE / "thinning_nonlinear_direct_cascade.json").read_text(encoding="utf-8")
    )

    cells = []
    for s in S_VALUES:
        source = projector.source_couplings(s, np.zeros(4))
        source_histogram = projector.thin(source)
        qrow = next(row for row in quadrature_data["rows"] if row["s"] == s)
        unrestricted = next(
            path["stages"][0] for path in direct["paths"]
            if path["s"] == s and path["path"] == "TP"
            and path["scheme"] == "hellinger"
        )
        fits = []
        for rank, scheme in ((2, "hellinger"), (3, "hellinger"), (3, "euclidean")):
            starts = generic_starts(rank, s, rng, qrow[f"rank_{rank}"])
            fit = fit_mixture(
                projector, source_histogram, rank, scheme, s, starts
            )
            fits.append(fit)
            print(
                f"s={s:.2f} rank={rank} {scheme}: TV={fit['TV']:.3e} "
                f"weights={np.round(fit['weights'], 4)} "
                f"x={np.round(fit['normalized_nodes'], 4)} "
                f"spread={fit['top_three_log_moment_spread']:.2e}",
                flush=True,
            )
        cells.append({
            "s": s,
            "unrestricted_Hellinger_projection_TV": unrestricted["projection_TV"],
            "fits": fits,
        })

    comparisons = []
    for cell in cells:
        selected = {(fit["rank"], fit["scheme"]): fit for fit in cell["fits"]}
        rank2 = selected[(2, "hellinger")]
        rank3 = selected[(3, "hellinger")]
        control = selected[(3, "euclidean")]
        comparisons.append({
            "s": cell["s"],
            "rank3_excess_TV_over_unrestricted": (
                rank3["TV"] - cell["unrestricted_Hellinger_projection_TV"]
            ),
            "rank2_minus_rank3_TV": rank2["TV"] - rank3["TV"],
            "rank3_metric_max_log_moment_separation_through_delta8": float(
                np.max(np.abs(
                    np.asarray(rank3["normalized_log_moments_delta2_to_delta8"])
                    - np.asarray(control["normalized_log_moments_delta2_to_delta8"])
                ))
            ),
            "rank3_metric_delta6_separation": abs(
                rank3["normalized_log_moments_delta2_to_delta8"][4]
                - control["normalized_log_moments_delta2_to_delta8"][4]
            ),
        })

    primary = [
        fit for cell in cells for fit in cell["fits"]
        if fit["rank"] == 3 and fit["scheme"] == "hellinger"
    ]
    decision = {
        "all_primary_fits_succeeded": all(fit["success"] for fit in primary),
        "no_primary_node_at_bound": all(not fit["at_node_bound"] for fit in primary),
        "maximum_primary_multistart_log_moment_spread": max(
            fit["top_three_log_moment_spread"] for fit in primary
        ),
        "maximum_rank3_excess_TV_over_unrestricted": max(
            row["rank3_excess_TV_over_unrestricted"] for row in comparisons
        ),
        "minimum_rank2_minus_rank3_TV": min(
            row["rank2_minus_rank3_TV"] for row in comparisons
        ),
        "maximum_metric_delta6_separation": max(
            row["rank3_metric_delta6_separation"] for row in comparisons
        ),
        "rank3_one_step_lift_robust": False,
    }
    decision["rank3_one_step_lift_robust"] = bool(
        decision["all_primary_fits_succeeded"]
        and decision["no_primary_node_at_bound"]
        and decision["maximum_primary_multistart_log_moment_spread"] < 0.08
        and decision["maximum_rank3_excess_TV_over_unrestricted"] < 5e-4
        and decision["maximum_metric_delta6_separation"] < 0.15
    )
    result = {
        "experiment": "direct finite-rank moment-cone projection of thinned TP",
        "family": "t_k=sum_a w_a s_a^k with positive weights and rates",
        "scope": "one 7->6 step; rank-3 continuation predicted through t8",
        "configuration": {
            "s_values": S_VALUES,
            "seed": SEED,
            "moment_continuation_order": MOMENT_CONTINUATION_ORDER,
        },
        "cells": cells,
        "comparisons": comparisons,
        "controls": {
            "normalization_residual": growth.normalization_residual,
        },
        "decision": decision,
    }
    (HERE / "thinning_rank3_moment_projection.json").write_text(
        json.dumps(result, indent=2), encoding="utf-8"
    )
    print("=== decision ===")
    print(json.dumps(decision, indent=2))
    print("RANK-3 MOMENT PROJECTION COMPLETE")


if __name__ == "__main__":
    main()
