"""Large-N validation of the promising d=4 continuum trajectory."""

from __future__ import annotations

import importlib.util
import json
import math
from collections import Counter
from pathlib import Path

import numpy as np


HERE = Path(__file__).resolve().parent
TARGET_DIMENSION = 4
SIZES = (2048, 4096)
OBSERVATION_SIZES = (40, 80)
TUNING_TRIALS = 8
TUNING_STEPS = 8
FINAL_TRIALS = 14
THINNINGS = 4
SEED = 314159265


def load_gate():
    spec = importlib.util.spec_from_file_location(
        "continuum_gate", HERE / "transitive_percolation_continuum_gate.py"
    )
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def tune_local(gate, n, target, prediction, seed):
    low, high = 0.55 * prediction, 1.45 * prediction
    history = []
    for step in range(TUNING_STEPS):
        middle = (low + high) / 2
        estimate = gate.mean_tp_ordering(
            n, middle, TUNING_TRIALS, seed + step * 1000003
        )
        history.append((middle, estimate))
        if estimate < target:
            low = middle
        else:
            high = middle
    p = (low + high) / 2
    verification = gate.mean_tp_ordering(
        n, p, 3 * TUNING_TRIALS, seed + 99000001
    )
    return p, verification, history


def multi_scale_ensemble(gate, n, p, seed):
    rng = np.random.default_rng(seed)
    records = {size: [] for size in OBSERVATION_SIZES}
    shape3 = Counter()
    shape4 = Counter()
    fine_ordering = []
    parent_counts = []
    for _ in range(FINAL_TRIALS):
        ancestors = gate.generate_transitive_percolation(n, p, rng)
        fine_ordering.append(gate.ordering_fraction(ancestors))
        parent_counts.extend(gate.hasse_parent_counts(ancestors))
        shape3.update(gate.sample_shape_counts(ancestors, 3, 180, rng))
        shape4.update(gate.sample_shape_counts(ancestors, 4, 180, rng))
        for observation_size in OBSERVATION_SIZES:
            for _ in range(THINNINGS):
                selected = rng.choice(n, size=observation_size, replace=False)
                coarse = gate.induced_subposet(ancestors, selected)
                records[observation_size].append(gate.metric_record(coarse))

    normalized3 = gate.normalize_counts(shape3)
    normalized4 = gate.normalize_counts(shape4)
    positive = [count for count in parent_counts if count > 0]
    common = {
        "fine_ordering_mean": float(np.mean(fine_ordering)),
        "fine_ordering_standard_deviation": float(np.std(fine_ordering, ddof=1)),
        "shape3": normalized3,
        "shape4": normalized4,
        "Hasse_parent_count": {
            "mean_all_births": float(np.mean(parent_counts)),
            "mean_conditioned_nonzero": float(np.mean(positive)),
            "isolated_birth_fraction": float(np.mean([x == 0 for x in parent_counts])),
            "maximum": int(max(parent_counts)),
        },
        "theta_running_for_star_mode": {
            "A=1/2": gate.theta_for_retained_star_mode(parent_counts, 0.5),
            "A=1/4": gate.theta_for_retained_star_mode(parent_counts, 0.25),
        },
    }
    return {
        str(size): {
            **common,
            "metrics": gate.summarize_metric_records(records[size]),
        }
        for size in OBSERVATION_SIZES
    }


def main():
    gate = load_gate()
    base = json.loads(
        (HERE / "transitive_percolation_continuum_gate.json").read_text(
            encoding="utf-8"
        )
    )
    fit = base["trajectories"][str(TARGET_DIMENSION)]["running_fit"]["log_over_n_fit"]
    target = gate.myrheim_ordering_fraction(TARGET_DIMENSION)
    references = {
        str(size): gate.minkowski_reference(
            TARGET_DIMENSION,
            SEED + size * 10000,
            observation_size=size,
            trials=360,
            shape_samples=100,
        )
        for size in OBSERVATION_SIZES
    }

    rows = []
    for n in SIZES:
        prediction = (fit["a"] * math.log(n) + fit["b"]) / n
        p, verification, history = tune_local(
            gate, n, target, prediction, SEED + n * 1000
        )
        ensemble = multi_scale_ensemble(gate, n, p, SEED + n * 1000 + 700000003)
        comparisons = {
            size: gate.comparison(detail, references[size])
            for size, detail in ensemble.items()
        }
        rows.append({
            "N": n,
            "predicted_p": prediction,
            "tuned_p": p,
            "tuning_ordering_fraction": verification,
            "tuning_residual": verification - target,
            "history": history,
            "ensemble": ensemble,
            "comparisons": comparisons,
        })

    result = {
        "experiment": "large-N d=4 transitive-percolation validation",
        "target_ordering_fraction": target,
        "observation_sizes": OBSERVATION_SIZES,
        "rows": rows,
    }
    output = HERE / "transitive_percolation_largeN_validation.json"
    output.write_text(json.dumps(result, indent=2), encoding="utf-8")

    print("=== large-N d=4 continuum validation ===")
    for row in rows:
        print(
            f"N={row['N']} p={row['tuned_p']:.7f} "
            f"r-target={row['tuning_residual']:+.4f}"
        )
        for size, comparison in row["comparisons"].items():
            print(
                f"  m={size}: f4 TV={comparison['shape4_TV']:.3f}, "
                f"interval TV={comparison['interval_histogram_TV']:.3f}, "
                f"h/w={comparison['height_ratio']:.3f}/{comparison['width_ratio']:.3f}"
            )
    print("LARGE-N VALIDATION COMPLETE")


if __name__ == "__main__":
    main()
