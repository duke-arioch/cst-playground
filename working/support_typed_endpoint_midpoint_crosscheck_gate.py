"""Independent midpoint-scaling cross-check of the D41 interval-profile pass."""

from __future__ import annotations

import json
import math
from pathlib import Path

import numpy as np

from support_typed_endpoint_geometry_observables_gate import (
    add_interval_endpoints,
    descendants_from_ancestors,
    generate_minkowski_interval,
    generate_typed_endpoint_order,
    iter_bits,
    midpoint_dimension_for_pair,
    whole_interval_midpoint_dimension,
)


HERE = Path(__file__).resolve().parent
SEED = 20280831
SIZES = (2048, 4096)
MODELS = ("scalar_TP", "biased_strong_assortative")
INTERVAL_BINS = ((16, 31), (32, 63), (64, 127))
SAMPLES_PER_BIN_PER_CAuset = 24
TRIALS = {2048: 24, 4096: 20}
REFERENCE_TRIALS_PER_SIZE = 100
BOOTSTRAP_REPLICATES = 5000


def exact_size_midpoint_reference(seed):
    rng = np.random.default_rng(seed)
    result = {}
    for size in range(INTERVAL_BINS[0][0], INTERVAL_BINS[-1][1] + 1):
        values = []
        for _ in range(REFERENCE_TRIALS_PER_SIZE):
            interior = generate_minkowski_interval(size - 2, 4, rng)
            ancestors = add_interval_endpoints(interior)
            values.append(whole_interval_midpoint_dimension(ancestors))
        result[str(size)] = {
            "mean": float(np.mean(values)),
            "standard_deviation": float(np.std(values, ddof=1)),
        }
    return result


def reservoir_interval_pairs(ancestors, rng):
    """Uniform reservoir samples of comparable pairs in cardinality bins."""
    descendants = descendants_from_ancestors(ancestors)
    reservoirs = {
        f"{low}-{high}": [] for low, high in INTERVAL_BINS
    }
    seen = {key: 0 for key in reservoirs}
    for top, past in enumerate(ancestors):
        for bottom in iter_bits(past):
            interval_size = (descendants[bottom] & ancestors[top]).bit_count() + 2
            selected_key = None
            for low, high in INTERVAL_BINS:
                if low <= interval_size <= high:
                    selected_key = f"{low}-{high}"
                    break
            if selected_key is None:
                continue
            seen[selected_key] += 1
            item = (bottom, top, interval_size)
            reservoir = reservoirs[selected_key]
            if len(reservoir) < SAMPLES_PER_BIN_PER_CAuset:
                reservoir.append(item)
            else:
                replacement = int(rng.integers(0, seen[selected_key]))
                if replacement < SAMPLES_PER_BIN_PER_CAuset:
                    reservoir[replacement] = item
    return descendants, reservoirs, seen


def trial_residuals(ancestors, reference, rng):
    descendants, reservoirs, seen = reservoir_interval_pairs(ancestors, rng)
    result = {}
    for key, pairs in reservoirs.items():
        signed = []
        absolute = []
        for bottom, top, interval_size in pairs:
            dimension = midpoint_dimension_for_pair(
                ancestors, descendants, bottom, top
            )
            residual = dimension - reference[str(interval_size)]["mean"]
            signed.append(residual)
            absolute.append(abs(residual))
        result[key] = {
            "candidate_pair_count": seen[key],
            "sample_count": len(pairs),
            "mean_signed_residual": float(np.mean(signed)) if signed else math.nan,
            "mean_absolute_residual": float(np.mean(absolute)) if absolute else math.nan,
        }
    return result


def run_cell(n, model_cell, reference, seed):
    rows = []
    for trial in range(TRIALS[n]):
        rng = np.random.default_rng(seed + 104729 * trial)
        ancestors, _ = generate_typed_endpoint_order(
            n,
            tuple(model_cell["mu"]),
            model_cell["base_probability"],
            model_cell["contrast"],
            rng,
        )
        rows.append(trial_residuals(ancestors, reference, rng))
    summary = {}
    for low, high in INTERVAL_BINS:
        key = f"{low}-{high}"
        summary[key] = {
            "trial_count": len(rows),
            "mean_signed_residual": float(
                np.mean([row[key]["mean_signed_residual"] for row in rows])
            ),
            "mean_absolute_residual": float(
                np.mean([row[key]["mean_absolute_residual"] for row in rows])
            ),
            "mean_available_pair_count": float(
                np.mean([row[key]["candidate_pair_count"] for row in rows])
            ),
        }
    return {
        "N": n,
        "model": model_cell["model"],
        "base_probability": model_cell["base_probability"],
        "mu": model_cell["mu"],
        "contrast": model_cell["contrast"],
        "trials": rows,
        "summary": summary,
    }


def bootstrap_absolute_residual_delta(candidate, baseline, key, seed):
    candidate_values = np.asarray(
        [row[key]["mean_absolute_residual"] for row in candidate["trials"]]
    )
    baseline_values = np.asarray(
        [row[key]["mean_absolute_residual"] for row in baseline["trials"]]
    )
    rng = np.random.default_rng(seed)
    deltas = np.empty(BOOTSTRAP_REPLICATES)
    for replicate in range(BOOTSTRAP_REPLICATES):
        candidate_mean = float(
            np.mean(
                candidate_values[
                    rng.integers(
                        0, len(candidate_values), size=len(candidate_values)
                    )
                ]
            )
        )
        baseline_mean = float(
            np.mean(
                baseline_values[
                    rng.integers(
                        0, len(baseline_values), size=len(baseline_values)
                    )
                ]
            )
        )
        deltas[replicate] = candidate_mean - baseline_mean
    lower, median, upper = np.quantile(deltas, (0.025, 0.5, 0.975))
    return {
        "lower_95": float(lower),
        "median": float(median),
        "upper_95": float(upper),
    }


def compare(cells):
    rows = []
    for n in SIZES:
        baseline = next(
            cell for cell in cells if cell["N"] == n and cell["model"] == "scalar_TP"
        )
        candidate = next(
            cell
            for cell in cells
            if cell["N"] == n and cell["model"] == "biased_strong_assortative"
        )
        row = {"N": n, "bins": {}}
        for low, high in INTERVAL_BINS:
            key = f"{low}-{high}"
            baseline_value = baseline["summary"][key]["mean_absolute_residual"]
            candidate_value = candidate["summary"][key]["mean_absolute_residual"]
            row["bins"][key] = {
                "TP_mean_absolute_residual": baseline_value,
                "candidate_mean_absolute_residual": candidate_value,
                "delta": candidate_value - baseline_value,
                "bootstrap_95": bootstrap_absolute_residual_delta(
                    candidate, baseline, key, SEED + 31 * n + low
                ),
                "TP_mean_signed_residual": baseline["summary"][key][
                    "mean_signed_residual"
                ],
                "candidate_mean_signed_residual": candidate["summary"][key][
                    "mean_signed_residual"
                ],
            }
        rows.append(row)
    return rows


def write_report(result):
    lines = [
        "# D41 midpoint-scaling cross-observable gate",
        "",
        "## Verdict",
        "",
        result["verdict"],
        "",
        "The endpoint kernel was frozen from the held-out interval-profile gate.",
        "Each sampled causal interval is compared with a fresh 4D Minkowski",
        "midpoint reference at exactly the same inclusive cardinality. Negative",
        "delta absolute residual favors the decorated model.",
        "",
        "| N | interval size | TP abs residual | candidate abs residual | delta (95% bootstrap CI) | TP signed residual | candidate signed residual |",
        "|---:|---:|---:|---:|---:|---:|---:|",
    ]
    for row in result["comparisons"]:
        for key, comparison in row["bins"].items():
            interval = comparison["bootstrap_95"]
            lines.append(
                f"| {row['N']} | {key} | "
                f"{comparison['TP_mean_absolute_residual']:.4f} | "
                f"{comparison['candidate_mean_absolute_residual']:.4f} | "
                f"{comparison['delta']:+.4f} "
                f"[{interval['lower_95']:+.4f},{interval['upper_95']:+.4f}] | "
                f"{comparison['TP_mean_signed_residual']:+.4f} | "
                f"{comparison['candidate_mean_signed_residual']:+.4f} |"
            )
    lines.extend(
        [
            "",
            "## Decision rule",
            "",
            result["decision_rule"],
            "",
            "## Scope",
            "",
            "Midpoint scaling is independent of the interval-abundance statistic",
            "used to select the candidate, but it is still a finite causal-set",
            "manifoldlikeness diagnostic rather than a metric or continuum proof.",
            "",
            "## Reproduction",
            "",
            "```text",
            "python working/support_typed_endpoint_midpoint_crosscheck_gate.py",
            "```",
        ]
    )
    (HERE / "support_typed_endpoint_midpoint_crosscheck_gate_result.md").write_text(
        "\n".join(lines) + "\n", encoding="utf-8"
    )


def main():
    heldout = json.loads(
        (HERE / "support_typed_endpoint_geometry_heldout_gate.json").read_text(
            encoding="utf-8"
        )
    )
    model_cells = {
        (cell["N"], cell["model"]): cell for cell in heldout["cells"]
    }
    print("building exact-size 4D midpoint reference...", flush=True)
    reference = exact_size_midpoint_reference(SEED + 900000001)
    cells = []
    for n in SIZES:
        for model_index, model in enumerate(MODELS):
            print(f"running midpoint N={n} {model}...", flush=True)
            cells.append(
                run_cell(
                    n,
                    model_cells[(n, model)],
                    reference,
                    SEED + n * 100000 + model_index * 100000000,
                )
            )
    comparisons = compare(cells)
    large_n_all_improve = all(
        comparison["bootstrap_95"]["upper_95"] < 0
        for row in comparisons
        if row["N"] == 4096
        for comparison in row["bins"].values()
    )
    smaller_n_no_robust_worsening = all(
        comparison["bootstrap_95"]["lower_95"] <= 0
        for row in comparisons
        if row["N"] == 2048
        for comparison in row["bins"].values()
    )
    passed = large_n_all_improve and smaller_n_no_robust_worsening
    decision_rule = (
        "PASS iff at N=4096 the upper 95% bootstrap bound on candidate-minus-TP "
        "mean absolute midpoint residual is below zero in all three interval-size "
        "bins, and at N=2048 no bin has a lower bound above zero."
    )
    verdict = (
        "CROSS-OBSERVABLE PASS: the frozen D41 candidate also improves local "
        "midpoint scaling at large N."
        if passed
        else "CROSS-OBSERVABLE FAIL: the interval-profile repair does not generalize to the preregistered midpoint-scaling criterion."
    )
    result = {
        "experiment": "D41 midpoint-scaling cross-observable validation",
        "configuration": {
            "sizes": SIZES,
            "interval_bins": INTERVAL_BINS,
            "samples_per_bin_per_causet": SAMPLES_PER_BIN_PER_CAuset,
            "trials": TRIALS,
            "reference_trials_per_exact_size": REFERENCE_TRIALS_PER_SIZE,
            "bootstrap_replicates": BOOTSTRAP_REPLICATES,
            "seed": SEED,
        },
        "kernel_source": "support_typed_endpoint_geometry_heldout_gate.json",
        "exact_size_Minkowski_midpoint_reference": reference,
        "cells": cells,
        "comparisons": comparisons,
        "large_N_all_bins_improve": large_n_all_improve,
        "N2048_no_robust_worsening": smaller_n_no_robust_worsening,
        "pass": passed,
        "decision_rule": decision_rule,
        "verdict": verdict,
    }
    (HERE / "support_typed_endpoint_midpoint_crosscheck_gate.json").write_text(
        json.dumps(result, indent=2), encoding="utf-8"
    )
    write_report(result)
    print("=== D41 midpoint-scaling cross-observable gate ===")
    print(verdict)
    print(f"large-N all bins improve: {large_n_all_improve}")
    print(f"N=2048 no robust worsening: {smaller_n_no_robust_worsening}")


if __name__ == "__main__":
    main()
