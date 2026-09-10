"""Unbinned, multi-metric robustness audit of the frozen D41 geometry signal.

This gate deliberately does not reuse the project's binned interval-profile
implementation.  It measures intervals through a dense Boolean relation
matrix on each observed subcauset, retains every possible interior size, and
compares distributions using total variation, Jensen--Shannon distance and
one-dimensional Wasserstein distance.
"""

from __future__ import annotations

import json
import math
from pathlib import Path

import numpy as np

from support_typed_endpoint_geometry_observables_gate import (
    generate_typed_endpoint_order,
    ordering_fraction,
)
from transitive_percolation_continuum_gate import generate_minkowski_interval


HERE = Path(__file__).resolve().parent
SEED = 20290901
FINE_SIZES = (2048, 4096)
OBSERVATION_SIZES = (24, 40, 64, 80, 120)
MODELS = ("scalar_TP", "biased_strong_assortative")
TRIALS = {2048: 26, 4096: 22}
THINNINGS_PER_TRIAL = 5
MINKOWSKI_TRIALS = 520
BOOTSTRAP_REPLICATES = 5000
ORDERING_MATCH_TOLERANCE = 0.005
METRICS = ("TV", "Jensen_Shannon", "Wasserstein_1_normalized")


def relation_matrix_for_selection(ancestors, selected):
    """Independent dense-matrix realization of the induced causal order."""
    selected = np.sort(np.asarray(selected, dtype=int))
    size = len(selected)
    relation = np.zeros((size, size), dtype=bool)
    for new_top, old_top in enumerate(selected):
        old_past = ancestors[int(old_top)]
        for new_bottom, old_bottom in enumerate(selected[:new_top]):
            relation[new_bottom, new_top] = bool(
                old_past & (1 << int(old_bottom))
            )
    return relation


def unbinned_interval_distribution(relation):
    """Probability over exact open-interval cardinality for comparable pairs."""
    size = relation.shape[0]
    counts = np.zeros(size - 1, dtype=float)
    bottoms, tops = np.nonzero(relation)
    for bottom, top in zip(bottoms, tops):
        interior = int(np.count_nonzero(relation[bottom, :] & relation[:, top]))
        counts[interior] += 1.0
    total = float(np.sum(counts))
    return counts / total if total else counts


def metric_values(first, second):
    first = np.asarray(first, dtype=float)
    second = np.asarray(second, dtype=float)
    total_variation = 0.5 * float(np.sum(np.abs(first - second)))
    midpoint = 0.5 * (first + second)

    def relative_entropy(left, right):
        support = left > 0
        return float(np.sum(left[support] * np.log(left[support] / right[support])))

    js_divergence = 0.5 * (
        relative_entropy(first, midpoint) + relative_entropy(second, midpoint)
    )
    js_distance = math.sqrt(max(0.0, js_divergence))
    if len(first) <= 1:
        wasserstein = 0.0
    else:
        wasserstein = float(
            np.sum(np.abs(np.cumsum(first)[:-1] - np.cumsum(second)[:-1]))
            / (len(first) - 1)
        )
    return {
        "TV": total_variation,
        "Jensen_Shannon": js_distance,
        "Wasserstein_1_normalized": wasserstein,
    }


def mean_profiles(profiles):
    return np.mean(np.asarray(profiles, dtype=float), axis=0)


def reference_ensembles(seed):
    rng = np.random.default_rng(seed)
    references = {}
    for size in OBSERVATION_SIZES:
        profiles = []
        all_indices = np.arange(size)
        for _ in range(MINKOWSKI_TRIALS):
            ancestors = generate_minkowski_interval(size, 4, rng)
            relation = relation_matrix_for_selection(ancestors, all_indices)
            profiles.append(unbinned_interval_distribution(relation))
        half = len(profiles) // 2
        first = mean_profiles(profiles[:half])
        second = mean_profiles(profiles[half:])
        references[str(size)] = {
            "profile": mean_profiles(profiles).tolist(),
            "split_reference_distances": metric_values(first, second),
        }
    return references


def run_cell(n, source_cell, seed):
    trial_profiles = {str(size): [] for size in OBSERVATION_SIZES}
    fine_ordering = []
    for trial in range(TRIALS[n]):
        rng = np.random.default_rng(seed + 104729 * trial)
        ancestors, _ = generate_typed_endpoint_order(
            n,
            tuple(source_cell["mu"]),
            source_cell["base_probability"],
            source_cell["contrast"],
            rng,
        )
        fine_ordering.append(ordering_fraction(ancestors))
        for size in OBSERVATION_SIZES:
            thinning_profiles = []
            for _ in range(THINNINGS_PER_TRIAL):
                selected = rng.choice(n, size=size, replace=False)
                relation = relation_matrix_for_selection(ancestors, selected)
                thinning_profiles.append(unbinned_interval_distribution(relation))
            trial_profiles[str(size)].append(
                mean_profiles(thinning_profiles).tolist()
            )
    return {
        "N": n,
        "model": source_cell["model"],
        "mu": source_cell["mu"],
        "contrast": source_cell["contrast"],
        "base_probability": source_cell["base_probability"],
        "fine_ordering_fraction_mean": float(np.mean(fine_ordering)),
        "fine_ordering_fraction_standard_error": float(
            np.std(fine_ordering, ddof=1) / math.sqrt(len(fine_ordering))
        ),
        "trial_profiles": trial_profiles,
        "aggregate_profiles": {
            size: mean_profiles(profiles).tolist()
            for size, profiles in trial_profiles.items()
        },
    }


def bootstrap_metric_deltas(candidate, baseline, reference, size, seed):
    candidate_trials = np.asarray(candidate["trial_profiles"][size], dtype=float)
    baseline_trials = np.asarray(baseline["trial_profiles"][size], dtype=float)
    reference = np.asarray(reference, dtype=float)
    rng = np.random.default_rng(seed)
    samples = {
        metric: np.empty(BOOTSTRAP_REPLICATES, dtype=float) for metric in METRICS
    }
    for replicate in range(BOOTSTRAP_REPLICATES):
        candidate_mean = np.mean(
            candidate_trials[
                rng.integers(
                    0, len(candidate_trials), size=len(candidate_trials)
                )
            ],
            axis=0,
        )
        baseline_mean = np.mean(
            baseline_trials[
                rng.integers(0, len(baseline_trials), size=len(baseline_trials))
            ],
            axis=0,
        )
        candidate_metrics = metric_values(candidate_mean, reference)
        baseline_metrics = metric_values(baseline_mean, reference)
        for metric in METRICS:
            samples[metric][replicate] = (
                candidate_metrics[metric] - baseline_metrics[metric]
            )
    result = {}
    for metric, values in samples.items():
        lower, median, upper = np.quantile(values, (0.025, 0.5, 0.975))
        result[metric] = {
            "lower_95": float(lower),
            "median": float(median),
            "upper_95": float(upper),
        }
    return result


def compare(cells, references):
    rows = []
    for n in FINE_SIZES:
        baseline = next(
            cell for cell in cells if cell["N"] == n and cell["model"] == "scalar_TP"
        )
        candidate = next(
            cell
            for cell in cells
            if cell["N"] == n and cell["model"] == "biased_strong_assortative"
        )
        row = {
            "N": n,
            "ordering_fraction_difference_candidate_minus_TP": (
                candidate["fine_ordering_fraction_mean"]
                - baseline["fine_ordering_fraction_mean"]
            ),
            "scales": {},
        }
        for size in map(str, OBSERVATION_SIZES):
            reference = references[size]
            baseline_profile = np.asarray(
                baseline["aggregate_profiles"][size], dtype=float
            )
            candidate_profile = np.asarray(
                candidate["aggregate_profiles"][size], dtype=float
            )
            reference_profile = np.asarray(reference["profile"], dtype=float)
            baseline_metrics = metric_values(baseline_profile, reference_profile)
            candidate_metrics = metric_values(candidate_profile, reference_profile)
            row["scales"][size] = {
                "TP_distances": baseline_metrics,
                "candidate_distances": candidate_metrics,
                "candidate_minus_TP": {
                    metric: candidate_metrics[metric] - baseline_metrics[metric]
                    for metric in METRICS
                },
                "bootstrap_95": bootstrap_metric_deltas(
                    candidate,
                    baseline,
                    reference_profile,
                    size,
                    SEED + 37 * n + int(size),
                ),
                "reference_split_distances": reference[
                    "split_reference_distances"
                ],
            }
        rows.append(row)
    return rows


def classify(comparisons):
    large = next(row for row in comparisons if row["N"] == 4096)
    ordering_match = all(
        abs(row["ordering_fraction_difference_candidate_minus_TP"])
        <= ORDERING_MATCH_TOLERANCE
        for row in comparisons
    )
    directions = {
        metric: all(
            scale["candidate_minus_TP"][metric] < 0
            for scale in large["scales"].values()
        )
        for metric in METRICS
    }
    significant_counts = {
        metric: sum(
            scale["bootstrap_95"][metric]["upper_95"]
            < -scale["reference_split_distances"][metric]
            for scale in large["scales"].values()
        )
        for metric in METRICS
    }
    passed = (
        ordering_match
        and all(directions.values())
        and all(count >= 3 for count in significant_counts.values())
    )
    return {
        "ordering_match": ordering_match,
        "all_five_large_N_scales_improve_by_metric": directions,
        "large_N_scales_clearing_bootstrap_and_reference_noise": significant_counts,
        "pass": passed,
    }


def write_report(result):
    lines = [
        "# Unbinned D41 geometry robustness gate",
        "",
        "## Verdict",
        "",
        result["verdict"],
        "",
        "This audit uses exact, unbinned open-interval cardinalities and an",
        "independent dense-relation-matrix counter. The D41 kernel is frozen from",
        "the previous held-out gate. Negative deltas favor the decorated model.",
        "",
        "| N | m | delta TV (95% CI) | delta JS (95% CI) | delta W1 (95% CI) |",
        "|---:|---:|---:|---:|---:|",
    ]
    for row in result["comparisons"]:
        for size, scale in row["scales"].items():
            cells = []
            for metric in METRICS:
                delta = scale["candidate_minus_TP"][metric]
                interval = scale["bootstrap_95"][metric]
                cells.append(
                    f"{delta:+.4f} [{interval['lower_95']:+.4f},{interval['upper_95']:+.4f}]"
                )
            lines.append(
                f"| {row['N']} | {size} | " + " | ".join(cells) + " |"
            )
    lines.extend(
        [
            "",
            "## Decision rule",
            "",
            "At N=4096, all five observation sizes must improve in all three",
            "distances. For each distance at least three sizes must have an upper",
            "95% bootstrap bound below minus the independently measured",
            "Minkowski split-reference distance. Candidate-control ordering",
            "fractions must agree within 0.005 at both fine sizes.",
            "",
            "## Classification",
            "",
            f"- ordering match: `{result['classification']['ordering_match']}`",
        ]
    )
    for metric in METRICS:
        lines.append(
            f"- {metric}: all-scale direction "
            f"`{result['classification']['all_five_large_N_scales_improve_by_metric'][metric]}`, "
            f"noise-clearing scales "
            f"`{result['classification']['large_N_scales_clearing_bootstrap_and_reference_noise'][metric]}/5`"
        )
    lines.extend(
        [
            "",
            "## Scope",
            "",
            "A pass certifies robustness of the interval-distribution improvement",
            "to binning, observation scale and distance choice. It does not repair",
            "the already-failed midpoint-scaling observable or establish",
            "manifoldlikeness.",
            "",
            "## Reproduction",
            "",
            "```text",
            "python working/support_typed_endpoint_unbinned_geometry_robustness_gate.py",
            "```",
        ]
    )
    (HERE / "support_typed_endpoint_unbinned_geometry_robustness_gate_result.md").write_text(
        "\n".join(lines) + "\n", encoding="utf-8"
    )


def main():
    heldout = json.loads(
        (HERE / "support_typed_endpoint_geometry_heldout_gate.json").read_text(
            encoding="utf-8"
        )
    )
    source_cells = {
        (cell["N"], cell["model"]): cell for cell in heldout["cells"]
    }
    print("building fresh unbinned 4D references...", flush=True)
    references = reference_ensembles(SEED + 900000001)
    cells = []
    for n in FINE_SIZES:
        for model_index, model in enumerate(MODELS):
            print(f"running unbinned N={n} {model}...", flush=True)
            cells.append(
                run_cell(
                    n,
                    source_cells[(n, model)],
                    SEED + n * 100000 + model_index * 100000000,
                )
            )
    comparisons = compare(cells, references)
    classification = classify(comparisons)
    verdict = (
        "ROBUSTNESS PASS: the frozen D41 interval-distribution improvement survives unbinned counting, five observation scales and three inequivalent distances."
        if classification["pass"]
        else "ROBUSTNESS FAIL: the frozen D41 interval-profile improvement does not satisfy the preregistered unbinned multi-scale, multi-metric criterion."
    )
    result = {
        "experiment": "unbinned multi-scale D41 interval-distribution robustness",
        "configuration": {
            "fine_sizes": FINE_SIZES,
            "observation_sizes": OBSERVATION_SIZES,
            "trials": TRIALS,
            "thinnings_per_trial": THINNINGS_PER_TRIAL,
            "Minkowski_trials": MINKOWSKI_TRIALS,
            "bootstrap_replicates": BOOTSTRAP_REPLICATES,
            "metrics": METRICS,
            "seed": SEED,
        },
        "kernel_source": "support_typed_endpoint_geometry_heldout_gate.json",
        "Minkowski_references": references,
        "cells": cells,
        "comparisons": comparisons,
        "classification": classification,
        "verdict": verdict,
    }
    (HERE / "support_typed_endpoint_unbinned_geometry_robustness_gate.json").write_text(
        json.dumps(result, indent=2), encoding="utf-8"
    )
    write_report(result)
    print("=== unbinned D41 geometry robustness gate ===")
    print(verdict)
    print(json.dumps(classification, indent=2))


if __name__ == "__main__":
    main()
