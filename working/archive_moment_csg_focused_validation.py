"""Independent, tighter validation of the nominal archive-moment screen winner."""

from __future__ import annotations

import importlib.util
import json
from pathlib import Path

import numpy as np


HERE = Path(__file__).resolve().parent
CONSTANT = 2.0
GAMMAS = (0.0, 0.5, 1.0)
REPLICATE_SEEDS = (19491001, 27182818)
TUNING_STEPS = 9
TUNING_TRIALS = 14
VERIFY_TRIALS = 36


def load(name, filename):
    spec = importlib.util.spec_from_file_location(name, HERE / filename)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def tune(gate, model, gamma, target, seed):
    low = max(1.02 * CONSTANT / model.N, 0.003)
    high = 0.014
    history = []
    for step in range(TUNING_STEPS):
        middle = (low + high) / 2
        estimate = model.mean_ordering(
            gate, middle, CONSTANT, gamma, TUNING_TRIALS,
            seed + step * 1000003,
        )
        history.append((middle, estimate))
        if estimate < target:
            low = middle
        else:
            high = middle
    p0 = (low + high) / 2
    verification = model.mean_ordering(
        gate, p0, CONSTANT, gamma, VERIFY_TRIALS, seed + 99000001
    )
    return p0, verification, history


def main():
    gate = load("continuum_gate", "transitive_percolation_continuum_gate.py")
    model = load("archive_screen", "archive_moment_csg_screen.py")
    # Increase ensemble precision without changing the tested model.
    model.FINAL_TRIALS = 24
    model.THINNINGS = 6
    model.SHAPE_SAMPLES = 140
    screen = json.loads(
        (HERE / "archive_moment_csg_screen.json").read_text(encoding="utf-8")
    )
    references = screen["Minkowski_references"]
    target = gate.myrheim_ordering_fraction(4)

    replicates = []
    for replicate, seed in enumerate(REPLICATE_SEEDS):
        rows = []
        for gamma in GAMMAS:
            p0, verification, history = tune(
                gate, model, gamma, target, seed + int(gamma * 10000000)
            )
            sample = model.ensemble(
                gate, p0, CONSTANT, gamma,
                seed + int(gamma * 10000000) + 700000003,
            )
            comparisons = {
                size: gate.comparison(detail, references[size])
                for size, detail in sample.items()
            }
            score = float(np.mean([
                comparisons[str(size)]["interval_histogram_TV"]
                for size in model.OBSERVATION_SIZES
            ]))
            row = {
                "gamma": gamma,
                "p0": p0,
                "tuning_ordering_fraction": verification,
                "tuning_residual": verification - target,
                "history": history,
                "ensemble": sample,
                "comparisons": comparisons,
                "mean_interval_TV_score": score,
            }
            rows.append(row)
            print(
                f"rep={replicate} gamma={gamma:.1f} p0={p0:.7f} "
                f"r={verification:.4f} I-TV={score:.4f}", flush=True
            )
        baseline = next(row for row in rows if row["gamma"] == 0.0)
        interior = next(row for row in rows if row["gamma"] == 0.5)
        endpoint = next(row for row in rows if row["gamma"] == 1.0)
        replicates.append({
            "replicate": replicate,
            "seed": seed,
            "rows": rows,
            "interior_improvement_over_gamma0": (
                baseline["mean_interval_TV_score"]
                - interior["mean_interval_TV_score"]
            ),
            "interior_improvement_over_endpoint_mean": (
                np.mean([
                    baseline["mean_interval_TV_score"],
                    endpoint["mean_interval_TV_score"],
                ]) - interior["mean_interval_TV_score"]
            ),
        })

    improvements = [
        row["interior_improvement_over_endpoint_mean"] for row in replicates
    ]
    noise = screen["decision"]["Minkowski_noise_scale"]
    result = {
        "experiment": "focused validation of nominal two-atom winner",
        "N": model.N,
        "C": CONSTANT,
        "gammas": GAMMAS,
        "replicates": replicates,
        "decision": {
            "mean_interior_improvement_over_endpoint_mean": float(np.mean(improvements)),
            "replicate_improvements": improvements,
            "Minkowski_noise_scale": noise,
            "reproducible_positive_sign": all(value > 0 for value in improvements),
            "exceeds_reference_noise": float(np.mean(improvements)) > noise,
        },
    }
    result["decision"]["validated"] = (
        result["decision"]["reproducible_positive_sign"]
        and result["decision"]["exceeds_reference_noise"]
    )
    (HERE / "archive_moment_csg_focused_validation.json").write_text(
        json.dumps(result, indent=2), encoding="utf-8"
    )
    print("=== focused decision ===")
    print(json.dumps(result["decision"], indent=2))
    print("FOCUSED ARCHIVE-MOMENT VALIDATION COMPLETE")


if __name__ == "__main__":
    main()
