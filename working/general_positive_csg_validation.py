"""Held-out N=1024 validation of two attractive-CSG training candidates."""

from __future__ import annotations

import importlib.util
import json
import math
from pathlib import Path

import numpy as np


HERE = Path(__file__).resolve().parent
N = 1024
CANDIDATES = (
    ("TP", 0.0, 0.0, 0.0112657),
    ("primary", -0.2, 0.05, 0.00768674),
    ("secondary", -0.05, 0.02, 0.0102966),
)
TUNING_STEPS = 8
TUNING_TRIALS = 9
VERIFY_TRIALS = 30
SEED = 135791357


def load(name, filename):
    spec = importlib.util.spec_from_file_location(name, HERE / filename)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def tune_local(gate, model, u2, u3, training_s, target, seed):
    low, high = 0.32 * training_s, 0.9 * training_s
    history = []
    for step in range(TUNING_STEPS):
        middle = math.sqrt(low * high)
        estimate = model.mean_ordering(
            gate, N, middle, u2, u3, TUNING_TRIALS,
            seed + step * 1000003,
        )
        history.append((middle, estimate))
        if estimate < target:
            low = middle
        else:
            high = middle
    s = math.sqrt(low * high)
    verification = model.mean_ordering(
        gate, N, s, u2, u3, VERIFY_TRIALS, seed + 99000001
    )
    return s, verification, history


def main():
    gate = load("continuum_gate", "transitive_percolation_continuum_gate.py")
    model = load("positive_csg", "general_positive_csg_search.py")
    model.FINAL_TRIALS = 22
    model.THINNINGS = 6
    model.SHAPE_SAMPLES = 150
    previous = json.loads(
        (HERE / "archive_moment_csg_screen.json").read_text(encoding="utf-8")
    )
    references = previous["Minkowski_references"]
    noise = {
        size: previous["Minkowski_split_sample_noise"][size]["interval_histogram_TV"]
        for size in ("40", "80")
    }
    target = gate.myrheim_ordering_fraction(4)

    rows = []
    for index, (name, u2, u3, training_s) in enumerate(CANDIDATES):
        seed = SEED + index * 100000000
        s, verification, history = tune_local(
            gate, model, u2, u3, training_s, target, seed
        )
        sample = model.ensemble(gate, N, s, u2, u3, seed + 700000003)
        comparisons = {
            size: gate.comparison(detail, references[size])
            for size, detail in sample.items()
        }
        row = {
            "name": name,
            "u2": u2,
            "u3": u3,
            "s": s,
            "tuning_ordering_fraction": verification,
            "tuning_residual": verification - target,
            "history": history,
            "ensemble": sample,
            "comparisons": comparisons,
        }
        rows.append(row)
        print(
            f"{name}: s={s:.7f} verify-r={verification:.4f} "
            f"ensemble-r={sample['80']['fine_ordering_mean']:.4f} "
            f"I-TV={comparisons['40']['interval_histogram_TV']:.4f}/"
            f"{comparisons['80']['interval_histogram_TV']:.4f}", flush=True
        )

    baseline = rows[0]
    candidate_decisions = []
    for row in rows[1:]:
        improvements = {
            size: (
                baseline["comparisons"][size]["interval_histogram_TV"]
                - row["comparisons"][size]["interval_histogram_TV"]
            )
            for size in ("40", "80")
        }
        ordering_matched = (
            abs(row["ensemble"]["80"]["fine_ordering_mean"] - target) < 0.0075
            and abs(baseline["ensemble"]["80"]["fine_ordering_mean"] - target) < 0.0075
        )
        candidate_decisions.append({
            "name": row["name"],
            "improvements": improvements,
            "ordering_matched": ordering_matched,
            "passes_both_scale_noise": all(
                improvements[size] > noise[size] for size in ("40", "80")
            ),
        })
    for decision in candidate_decisions:
        decision["validated"] = (
            decision["ordering_matched"] and decision["passes_both_scale_noise"]
        )

    result = {
        "experiment": "held-out larger-N attractive-CSG validation",
        "N": N,
        "seed": SEED,
        "Minkowski_noise_by_scale": noise,
        "rows": rows,
        "decisions": candidate_decisions,
        "gate": (
            "matched fine ordering and interval-TV improvement exceeding "
            "Minkowski split-sample noise at both observation scales"
        ),
    }
    (HERE / "general_positive_csg_validation.json").write_text(
        json.dumps(result, indent=2), encoding="utf-8"
    )
    print("=== held-out decisions ===")
    print(json.dumps(candidate_decisions, indent=2))
    print("POSITIVE CSG VALIDATION COMPLETE")


if __name__ == "__main__":
    main()
