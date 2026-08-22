"""Complementary positive-CSG scan with stabilized multi-seed attraction.

This uses the exact sampler from general_positive_csg_search.py and the family

    t_k=s^k exp[-u2 C(k,2)-u3 C(k,3)],

with u2<0 and u3>0.  The quadratic term attracts multiple raw seeds while the
positive cubic penalty prevents unrestricted high-k attraction.  It complements
the purely repulsive u2,u3>=0 screen.
"""

from __future__ import annotations

import importlib.util
import json
from pathlib import Path

import numpy as np


HERE = Path(__file__).resolve().parent
U2_VALUES = (-0.05, -0.1, -0.2)
U3_VALUES = (0.02, 0.05, 0.1)
SEED = 975318642


def load(name, filename):
    spec = importlib.util.spec_from_file_location(name, HERE / filename)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def run_cell(gate, model, references, u2, u3, seed):
    target = gate.myrheim_ordering_fraction(4)
    s, verification, history = model.tune_s(
        gate, model.TRAIN_N, u2, u3, target, seed
    )
    sample = model.ensemble(
        gate, model.TRAIN_N, s, u2, u3, seed + 700000003
    )
    comparisons = {
        size: gate.comparison(detail, references[size])
        for size, detail in sample.items()
    }
    return {
        "u2": u2,
        "u3": u3,
        "s": s,
        "tuning_ordering_fraction": verification,
        "tuning_residual": verification - target,
        "history": history,
        "ensemble": sample,
        "comparisons": comparisons,
        "mean_interval_TV_score": float(np.mean([
            comparisons[str(size)]["interval_histogram_TV"]
            for size in model.OBSERVATION_SIZES
        ])),
    }


def main():
    gate = load("continuum_gate", "transitive_percolation_continuum_gate.py")
    model = load("positive_csg", "general_positive_csg_search.py")
    prior = json.loads(
        (HERE / "archive_moment_csg_screen.json").read_text(encoding="utf-8")
    )
    references = prior["Minkowski_references"]
    noise_by_scale = {
        size: prior["Minkowski_split_sample_noise"][size]["interval_histogram_TV"]
        for size in ("40", "80")
    }

    baseline = run_cell(gate, model, references, 0.0, 0.0, SEED)
    print(
        f"baseline s={baseline['s']:.6g} "
        f"I-TV={baseline['mean_interval_TV_score']:.4f}", flush=True
    )
    cells = []
    for i, u2 in enumerate(U2_VALUES):
        for j, u3 in enumerate(U3_VALUES):
            seed = SEED + (i + 1) * 100000000 + (j + 1) * 10000000
            cell = run_cell(gate, model, references, u2, u3, seed)
            cells.append(cell)
            tv40 = cell["comparisons"]["40"]["interval_histogram_TV"]
            tv80 = cell["comparisons"]["80"]["interval_histogram_TV"]
            print(
                f"u2={u2:.2f} u3={u3:.2f} s={cell['s']:.6g} "
                f"r={cell['tuning_ordering_fraction']:.4f} "
                f"I-TV={tv40:.4f}/{tv80:.4f}", flush=True
            )

    best = min(cells, key=lambda cell: cell["mean_interval_TV_score"])
    improvements = {
        size: (
            baseline["comparisons"][size]["interval_histogram_TV"]
            - best["comparisons"][size]["interval_histogram_TV"]
        )
        for size in ("40", "80")
    }
    nominated = all(
        improvements[size] > noise_by_scale[size] for size in ("40", "80")
    )
    result = {
        "experiment": "stabilized attractive positive-CSG training search",
        "family": "t_k=s^k exp[-u2*C(k,2)-u3*C(k,3)], u2<0,u3>0",
        "configuration": {
            "training_N": model.TRAIN_N,
            "u2_values": U2_VALUES,
            "u3_values": U3_VALUES,
            "seed": SEED,
        },
        "Minkowski_noise_by_scale": noise_by_scale,
        "TP_baseline": baseline,
        "cells": cells,
        "training_decision": {
            "best": {
                "u2": best["u2"], "u3": best["u3"], "s": best["s"],
                "mean_score": best["mean_interval_TV_score"],
            },
            "interval_TV_improvement_by_scale": improvements,
            "nominated_for_validation": nominated,
            "rule": "improvement must exceed reference noise at both m=40 and m=80",
        },
    }
    (HERE / "general_positive_csg_attractive_search.json").write_text(
        json.dumps(result, indent=2), encoding="utf-8"
    )
    print("=== attractive-slice decision ===")
    print(json.dumps(result["training_decision"], indent=2))
    print("ATTRACTIVE POSITIVE CSG SEARCH COMPLETE")


if __name__ == "__main__":
    main()
