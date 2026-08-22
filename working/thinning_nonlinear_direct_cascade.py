"""Closure-independent nonlinear projected-thinning cascade.

Starting from a seven-element CSG coupling sequence, follow the actual best-CSG
projection through 7->6->5->4->3.  The projected target couplings are passed
directly to the next step; no fixed-dimensional lift or density reset is used.

This finite cascade cannot define an infinite RG trajectory.  It tests the
weaker, well-defined claims that thinning drives TP transversely and contracts
nearby low-order perturbations beyond the linear approximation.
"""

from __future__ import annotations

import importlib.util
import json
import math
from pathlib import Path

import numpy as np


HERE = Path(__file__).resolve().parent
S_VALUES = (0.02, 0.05, 0.10)
PERTURBATION = 0.10
SEED = 20260822


def load(name, filename):
    spec = importlib.util.spec_from_file_location(name, HERE / filename)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def source_couplings(s, A=0.0, B=0.0, size=7):
    logs = np.asarray([
        k * math.log(s) + math.comb(k, 2) * A + math.comb(k, 3) * B
        for k in range(1, size)
    ])
    return np.concatenate(([1.0], np.exp(logs)))


def transverse(couplings):
    logs = np.log(np.asarray(couplings[1:], dtype=float))
    return np.asarray([
        logs[k - 1] - k * logs[0] for k in range(2, len(logs) + 1)
    ])


def run_path(projectors, initial, scheme):
    couplings = np.asarray(initial, dtype=float)
    stages = []
    for source_size in (7, 6, 5, 4):
        projector = projectors[source_size]
        source_histogram = projector.thin(couplings)
        truncated = np.log(couplings[1:source_size - 1])
        s_now = float(couplings[1])
        geometric = np.asarray([
            k * math.log(s_now) for k in range(1, source_size - 1)
        ])
        fit = projector.project(
            source_histogram,
            scheme,
            [truncated, geometric, np.zeros_like(geometric)],
        )
        target = np.asarray(fit["couplings"], dtype=float)
        stages.append({
            "map": f"{source_size}->{source_size-1}",
            "input_t1": float(couplings[1]),
            "output_t1": float(target[1]),
            "transverse": transverse(target).tolist(),
            "projection_TV": fit["TV"],
            "projection_success": fit["success"],
        })
        couplings = target
    return {
        "scheme": scheme,
        "initial_transverse": transverse(initial).tolist(),
        "stages": stages,
        "final_delta2": float(stages[-1]["transverse"][0]),
        "maximum_projection_TV": max(stage["projection_TV"] for stage in stages),
        "all_projections_succeeded": all(stage["projection_success"] for stage in stages),
    }


def main():
    linear = load("projected_linear_direct", "thinning_projected_rg.py")
    finite = linear.load("finite_region_direct", "finite_csg_interval_region.py")
    symbolic = linear.load("thin_symbolic_direct", "thinning_csg_symbolic.py")
    growth = linear.ExactGrowth(finite, symbolic, 7)
    projectors = {
        size: linear.ThinningProjector(growth, size) for size in (4, 5, 6, 7)
    }
    linear_analysis = json.loads(
        (HERE / "thinning_projected_rg_analysis.json").read_text(encoding="utf-8")
    )

    paths = []
    for s in S_VALUES:
        for scheme in ("hellinger", "euclidean"):
            path = run_path(projectors, source_couplings(s), scheme)
            path.update({"s": s, "path": "TP"})
            paths.append(path)
            print(
                f"s={s:.2f} {scheme} TP: final delta2={path['final_delta2']:.5f} "
                f"maxTV={path['maximum_projection_TV']:.2e}",
                flush=True,
            )
    for label, A, B in (
        ("A+", PERTURBATION, 0.0),
        ("A-", -PERTURBATION, 0.0),
        ("B+", 0.0, PERTURBATION),
        ("B-", 0.0, -PERTURBATION),
    ):
        path = run_path(
            projectors, source_couplings(0.05, A=A, B=B), "hellinger"
        )
        path.update({"s": 0.05, "path": label, "A": A, "B": B})
        paths.append(path)
        print(
            f"s=0.05 hellinger {label}: final delta2={path['final_delta2']:.5f}",
            flush=True,
        )

    baselines = {
        (path["s"], path["scheme"]): path
        for path in paths if path["path"] == "TP"
    }
    nonlinear_vs_affine = []
    for s in S_VALUES:
        for scheme in ("hellinger", "euclidean"):
            affine = next(
                row for row in linear_analysis["rows"]
                if row["s"] == s and row["scheme"] == scheme
            )
            direct = baselines[(s, scheme)]
            nonlinear_vs_affine.append({
                "s": s,
                "scheme": scheme,
                "direct_final_delta2": direct["final_delta2"],
                "affine_final_delta2": affine["final_generated_delta2"],
                "difference": direct["final_delta2"] - affine["final_generated_delta2"],
            })

    perturbation_response = []
    baseline = baselines[(0.05, "hellinger")]
    for path in paths:
        if path["path"] == "TP":
            continue
        initial_norm = math.hypot(path["A"], path["B"])
        perturbation_response.append({
            "path": path["path"],
            "final_delta2_difference": path["final_delta2"] - baseline["final_delta2"],
            "absolute_response_ratio": abs(
                path["final_delta2"] - baseline["final_delta2"]
            ) / initial_norm,
        })

    metric_separation = {
        str(s): abs(
            baselines[(s, "hellinger")]["final_delta2"]
            - baselines[(s, "euclidean")]["final_delta2"]
        )
        for s in S_VALUES
    }
    decision = {
        "finite_nonlinear_TP_drift_confirmed": all(
            abs(baselines[(s, "hellinger")]["final_delta2"]) > 1e-3
            for s in S_VALUES
        ),
        "all_tested_low_order_perturbations_contract_in_final_delta2": all(
            row["absolute_response_ratio"] < 1.0 for row in perturbation_response
        ),
        "maximum_nonlinear_affine_final_delta2_difference_Hellinger": max(
            abs(row["difference"]) for row in nonlinear_vs_affine
            if row["scheme"] == "hellinger"
        ),
        "maximum_metric_final_delta2_separation": max(metric_separation.values()),
        "infinite_nonlinear_trajectory_established": False,
        "reason": (
            "the direct cascade is well-defined but loses one coupling per step; "
            "iteration at fixed dimension requires an additional lift/closure rule"
        ),
    }
    result = {
        "experiment": "closure-independent nonlinear projected-thinning cascade",
        "configuration": {
            "s_values": S_VALUES,
            "perturbation": PERTURBATION,
            "seed": SEED,
        },
        "paths": paths,
        "nonlinear_vs_affine": nonlinear_vs_affine,
        "perturbation_response": perturbation_response,
        "metric_final_delta2_separation": metric_separation,
        "controls": {
            "normalization_residual": growth.normalization_residual,
            "projection_failure_count": sum(
                int(not path["all_projections_succeeded"]) for path in paths
            ),
            "maximum_projection_TV": max(
                path["maximum_projection_TV"] for path in paths
            ),
        },
        "decision": decision,
    }
    (HERE / "thinning_nonlinear_direct_cascade.json").write_text(
        json.dumps(result, indent=2), encoding="utf-8"
    )
    print("=== decision ===")
    print(json.dumps(decision, indent=2))
    print("NONLINEAR DIRECT CASCADE COMPLETE")


if __name__ == "__main__":
    main()
