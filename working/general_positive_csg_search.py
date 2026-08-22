"""Search a small positive, non-geometric CSG family for interval locality.

For any nonnegative CSG couplings t_k, an exact birth sampler is:

1. choose a raw subset B of the n existing elements with probability
   proportional to t_|B|;
2. use the causal down-set of B as the new element's precursor.

Indeed, an ideal of size varpi with m maximal elements has exactly
binom(varpi-m,k-m) raw k-subsets with that down-set, reproducing lambda(varpi,m).

The diagnostic family is

    t_k = s^k exp[-u2 C(k,2) - u3 C(k,3)],  u2,u3 >= 0.

It is positive and Bell-causal by construction.  u2=u3=0 is the TP control.
The deformation penalizes multi-seed births without inserting configuration-
dependent or label-dependent information.
"""

from __future__ import annotations

import importlib.util
import json
import math
from collections import Counter, defaultdict
from fractions import Fraction
from pathlib import Path

import numpy as np


HERE = Path(__file__).resolve().parent
TRAIN_N = 512
OBSERVATION_SIZES = (40, 80)
U2_VALUES = (0.0, 0.05, 0.15, 0.4)
U3_VALUES = (0.0, 0.01, 0.03)
TUNING_STEPS = 9
TUNING_TRIALS = 7
VERIFY_TRIALS = 24
FINAL_TRIALS = 14
THINNINGS = 4
SHAPE_SAMPLES = 120
SEED = 42424242


def load_gate():
    spec = importlib.util.spec_from_file_location(
        "continuum_gate", HERE / "transitive_percolation_continuum_gate.py"
    )
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def exact_subset_sampler_control():
    """Exact identity check on the four-element diamond causet."""
    ancestors = (0, 1, 1, 7)
    n = len(ancestors)
    couplings = (
        Fraction(1), Fraction(2, 3), Fraction(1, 5),
        Fraction(1, 9), Fraction(1, 17),
    )
    descendants = [0] * n
    for child, past in enumerate(ancestors):
        for parent in range(child):
            if past & (1 << parent):
                descendants[parent] |= 1 << child

    raw_weights = defaultdict(Fraction)
    for subset in range(1 << n):
        downset = 0
        for element in range(n):
            if subset & (1 << element):
                downset |= ancestors[element] | (1 << element)
        raw_weights[downset] += couplings[subset.bit_count()]

    mismatches = []
    ideal_count = 0
    for ideal in range(1 << n):
        is_ideal = all(
            not (ideal & (1 << element))
            or (ancestors[element] & ideal) == ancestors[element]
            for element in range(n)
        )
        if not is_ideal:
            continue
        ideal_count += 1
        maxima = sum(
            1
            for element in range(n)
            if ideal & (1 << element) and not (descendants[element] & ideal)
        )
        varpi = ideal.bit_count()
        expected = sum(
            Fraction(math.comb(varpi - maxima, k - maxima)) * couplings[k]
            for k in range(maxima, varpi + 1)
        )
        if raw_weights[ideal] != expected:
            mismatches.append({
                "ideal": ideal,
                "observed": str(raw_weights[ideal]),
                "expected": str(expected),
            })
    normalization = sum(
        Fraction(math.comb(n, k)) * couplings[k] for k in range(n + 1)
    )
    return {
        "causet": "four-element diamond",
        "ideals_checked": ideal_count,
        "raw_subsets_checked": 1 << n,
        "normalization": str(normalization),
        "raw_normalization": str(sum(raw_weights.values())),
        "mismatches": mismatches,
    }


def build_subset_cdfs(n_max, s, u2, u3):
    """CDF of K at every stage; P(K=k) is proportional to C(n,k)t_k."""
    log_s = math.log(s)
    cdfs = []
    for n in range(n_max):
        log_weights = np.empty(n + 1, dtype=float)
        log_weights[0] = 0.0
        for k in range(n):
            log_weights[k + 1] = (
                log_weights[k]
                + math.log(n - k) - math.log(k + 1)
                + log_s - u2 * k - u3 * (k * (k - 1) / 2)
            )
        weights = np.exp(log_weights - float(np.max(log_weights)))
        cdf = np.cumsum(weights)
        cdf /= cdf[-1]
        cdf[-1] = 1.0
        cdfs.append(cdf)
    return cdfs


def generate_csg(n, cdfs, rng):
    ancestors = [0] * n
    raw_sizes = []
    for child in range(1, n):
        k = int(np.searchsorted(cdfs[child], rng.random(), side="right"))
        raw_sizes.append(k)
        selected = rng.choice(child, size=k, replace=False) if k else ()
        past = 0
        for parent_value in selected:
            parent = int(parent_value)
            past |= ancestors[parent] | (1 << parent)
        ancestors[child] = past
    return tuple(ancestors), raw_sizes


def mean_ordering(gate, n, s, u2, u3, trials, seed):
    cdfs = build_subset_cdfs(n, s, u2, u3)
    rng = np.random.default_rng(seed)
    return float(np.mean([
        gate.ordering_fraction(generate_csg(n, cdfs, rng)[0])
        for _ in range(trials)
    ]))


def tune_s(gate, n, u2, u3, target, seed):
    low, high = 1.0e-5, 1.0
    low_value = mean_ordering(gate, n, low, u2, u3, 3, seed + 11)
    high_value = mean_ordering(gate, n, high, u2, u3, 3, seed + 13)
    if low_value >= target or high_value <= target:
        raise AssertionError(
            f"tuning bracket failed at {(u2,u3)}: {low_value}, {high_value}"
        )
    history = []
    # Geometric bisection is appropriate because the scale s spans decades.
    for step in range(TUNING_STEPS):
        middle = math.sqrt(low * high)
        estimate = mean_ordering(
            gate, n, middle, u2, u3, TUNING_TRIALS,
            seed + step * 1000003,
        )
        history.append((middle, estimate))
        if estimate < target:
            low = middle
        else:
            high = middle
    s = math.sqrt(low * high)
    verification = mean_ordering(
        gate, n, s, u2, u3, VERIFY_TRIALS, seed + 99000001
    )
    return s, verification, history


def ensemble(gate, n, s, u2, u3, seed):
    cdfs = build_subset_cdfs(n, s, u2, u3)
    rng = np.random.default_rng(seed)
    records = {size: [] for size in OBSERVATION_SIZES}
    shape3 = Counter()
    shape4 = Counter()
    fine_ordering = []
    raw_sizes = []
    parent_counts = []
    for _ in range(FINAL_TRIALS):
        ancestors, raw = generate_csg(n, cdfs, rng)
        fine_ordering.append(gate.ordering_fraction(ancestors))
        raw_sizes.extend(raw)
        parent_counts.extend(gate.hasse_parent_counts(ancestors))
        shape3.update(gate.sample_shape_counts(ancestors, 3, SHAPE_SAMPLES, rng))
        shape4.update(gate.sample_shape_counts(ancestors, 4, SHAPE_SAMPLES, rng))
        for size in OBSERVATION_SIZES:
            for _ in range(THINNINGS):
                selected = rng.choice(n, size=size, replace=False)
                coarse = gate.induced_subposet(ancestors, selected)
                records[size].append(gate.metric_record(coarse))
    positive_parents = [m for m in parent_counts if m > 0]
    common = {
        "fine_ordering_mean": float(np.mean(fine_ordering)),
        "fine_ordering_standard_deviation": float(np.std(fine_ordering, ddof=1)),
        "shape3": gate.normalize_counts(shape3),
        "shape4": gate.normalize_counts(shape4),
        "raw_subset_size": {
            "mean": float(np.mean(raw_sizes)),
            "variance": float(np.var(raw_sizes, ddof=1)),
            "zero_fraction": float(np.mean([k == 0 for k in raw_sizes])),
            "maximum": int(max(raw_sizes)),
        },
        "Hasse_parent_count": {
            "mean_conditioned_nonzero": float(np.mean(positive_parents)),
            "isolated_birth_fraction": float(np.mean([m == 0 for m in parent_counts])),
            "maximum": int(max(parent_counts)),
        },
    }
    return {
        str(size): {**common, "metrics": gate.summarize_metric_records(records[size])}
        for size in OBSERVATION_SIZES
    }


def main():
    gate = load_gate()
    exact_control = exact_subset_sampler_control()
    if exact_control["mismatches"]:
        raise AssertionError("exact raw-subset CSG identity failed")
    if exact_control["normalization"] != exact_control["raw_normalization"]:
        raise AssertionError("raw-subset normalization failed")

    previous = json.loads(
        (HERE / "archive_moment_csg_screen.json").read_text(encoding="utf-8")
    )
    references = previous["Minkowski_references"]
    reference_noise = previous["decision"]["Minkowski_noise_scale"]
    target = gate.myrheim_ordering_fraction(4)

    cells = []
    for i, u2 in enumerate(U2_VALUES):
        for j, u3 in enumerate(U3_VALUES):
            cell_seed = SEED + i * 100000000 + j * 10000000
            s, verification, history = tune_s(
                gate, TRAIN_N, u2, u3, target, cell_seed
            )
            sample = ensemble(
                gate, TRAIN_N, s, u2, u3, cell_seed + 700000003
            )
            comparisons = {
                size: gate.comparison(detail, references[size])
                for size, detail in sample.items()
            }
            score = float(np.mean([
                comparisons[str(size)]["interval_histogram_TV"]
                for size in OBSERVATION_SIZES
            ]))
            cell = {
                "u2": u2,
                "u3": u3,
                "s": s,
                "tuning_ordering_fraction": verification,
                "tuning_residual": verification - target,
                "history": history,
                "ensemble": sample,
                "comparisons": comparisons,
                "mean_interval_TV_score": score,
            }
            cells.append(cell)
            print(
                f"u2={u2:.2f} u3={u3:.2f} s={s:.6g} "
                f"r={verification:.4f} I-TV={score:.4f}", flush=True
            )

    baseline = next(cell for cell in cells if cell["u2"] == cell["u3"] == 0)
    candidates = [cell for cell in cells if cell is not baseline]
    best = min(candidates, key=lambda cell: cell["mean_interval_TV_score"])
    improvement = baseline["mean_interval_TV_score"] - best["mean_interval_TV_score"]
    # This is only a training screen.  Passing its noise threshold nominates a
    # cell for independent/larger-N validation; it is not evidence by itself.
    nominated = improvement > reference_noise
    result = {
        "experiment": "positive non-geometric CSG training search",
        "analytic_sampler_control": exact_control,
        "family": "t_k=s^k exp[-u2*C(k,2)-u3*C(k,3)]",
        "assumption_boundary": (
            "u2,u3 are diagnostic geometry parameters, not derived from the archive"
        ),
        "configuration": {
            "training_N": TRAIN_N,
            "observation_sizes": OBSERVATION_SIZES,
            "u2_values": U2_VALUES,
            "u3_values": U3_VALUES,
            "final_trials": FINAL_TRIALS,
            "thinnings": THINNINGS,
            "seed": SEED,
        },
        "target_ordering_fraction": target,
        "reference_noise_scale": reference_noise,
        "cells": cells,
        "training_decision": {
            "TP_baseline_score": baseline["mean_interval_TV_score"],
            "best_nontrivial": {
                "u2": best["u2"], "u3": best["u3"], "s": best["s"],
                "score": best["mean_interval_TV_score"],
            },
            "improvement": improvement,
            "nominated_for_validation": nominated,
            "rule": "training improvement must exceed Minkowski split-sample noise",
        },
    }
    (HERE / "general_positive_csg_search.json").write_text(
        json.dumps(result, indent=2), encoding="utf-8"
    )
    print("=== training decision ===")
    print(json.dumps(result["training_decision"], indent=2))
    print("GENERAL POSITIVE CSG SEARCH COMPLETE")


if __name__ == "__main__":
    main()
