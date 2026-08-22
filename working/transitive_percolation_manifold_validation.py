"""Independent-seed and observation-scale validation of the continuum gate."""

from __future__ import annotations

import importlib.util
import json
from pathlib import Path

import numpy as np


HERE = Path(__file__).resolve().parent


def load_module():
    spec = importlib.util.spec_from_file_location(
        "continuum_gate", HERE / "transitive_percolation_continuum_gate.py"
    )
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def mean_comparisons(rows):
    return {
        key: float(np.mean([row[key] for row in rows]))
        for key in rows[0]
    }


def main():
    gate = load_module()
    base = json.loads(
        (HERE / "transitive_percolation_continuum_gate.json").read_text(
            encoding="utf-8"
        )
    )
    dimensions = (2, 4)
    observation_sizes = (24, 40, 64, 80)
    fine_n = 1024
    replicates = 2
    rows = {}

    for dimension in dimensions:
        base_row = next(
            row for row in base["trajectories"][str(dimension)]["rows"]
            if row["N"] == fine_n
        )
        p = base_row["p"]
        dimension_rows = {}
        for observation_size in observation_sizes:
            replicate_rows = []
            null_rows = []
            for replicate in range(replicates):
                seed = (
                    91919191
                    + dimension * 10000000
                    + observation_size * 10000
                    + replicate * 1000000000
                )
                reference = gate.minkowski_reference(
                    dimension,
                    seed,
                    observation_size=observation_size,
                    trials=220,
                    shape_samples=80,
                )
                independent_reference = gate.minkowski_reference(
                    dimension,
                    seed + 700000003,
                    observation_size=observation_size,
                    trials=220,
                    shape_samples=80,
                )
                ensemble = gate.tp_coarse_ensemble(
                    fine_n,
                    p,
                    seed + 400000009,
                    observation_size=observation_size,
                    fine_trials=22,
                    thinnings_per_fine=4,
                    shape_samples=80,
                )
                replicate_rows.append(gate.comparison(ensemble, reference))
                null_rows.append(gate.comparison(independent_reference, reference))
            dimension_rows[str(observation_size)] = {
                "replicates": replicate_rows,
                "mean_TP_vs_Minkowski": mean_comparisons(replicate_rows),
                "mean_Minkowski_vs_Minkowski_noise": mean_comparisons(null_rows),
            }
        rows[str(dimension)] = {
            "N": fine_n,
            "p": p,
            "observation_sizes": dimension_rows,
        }

    result = {
        "experiment": "transitive-percolation manifold validation",
        "purpose": (
            "test the d=4 agreement and d=2 mismatch across observation "
            "sizes and independent seeds, with a same-ensemble noise floor"
        ),
        "rows": rows,
    }
    output = HERE / "transitive_percolation_manifold_validation.json"
    output.write_text(json.dumps(result, indent=2), encoding="utf-8")

    print("=== manifold validation across observation scales ===")
    for dimension, detail in rows.items():
        print(f"d={dimension}, N={fine_n}, p={detail['p']:.6f}")
        for size, row in detail["observation_sizes"].items():
            observed = row["mean_TP_vs_Minkowski"]
            noise = row["mean_Minkowski_vs_Minkowski_noise"]
            print(
                f"  m={size}: f4 TV={observed['shape4_TV']:.3f} "
                f"(null {noise['shape4_TV']:.3f}), interval TV="
                f"{observed['interval_histogram_TV']:.3f} "
                f"(null {noise['interval_histogram_TV']:.3f})"
            )
    print("MANIFOLD VALIDATION COMPLETE")


if __name__ == "__main__":
    main()
