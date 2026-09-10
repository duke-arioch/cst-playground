"""Held-out validation of the D41 large-N interval-profile repair candidate."""

from __future__ import annotations

import json
import math
from pathlib import Path

import numpy as np

from support_typed_endpoint_geometry_observables_gate import (
    INTERVAL_KEYS,
    TARGET_ORDERING,
    endpoint_probabilities,
    generate_typed_endpoint_order,
    ordering_fraction,
    total_variation,
)
from transitive_percolation_continuum_gate import (
    generate_minkowski_interval,
    induced_subposet,
    interval_histogram,
)


HERE = Path(__file__).resolve().parent
SEED = 20270831
SIZES = (2048, 4096)
OBSERVATION_SIZES = (40, 80)
MODELS = (
    {"name": "scalar_TP", "mu": (1 / 3, 1 / 3, 1 / 3), "contrast": 0.0},
    {
        "name": "biased_strong_assortative",
        "mu": (1 / 2, 1 / 4, 1 / 4),
        "contrast": 1.5,
    },
)
TUNING_STEPS = 12
TUNING_TRIALS = {2048: 22, 4096: 18}
FINAL_TRIALS = {2048: 34, 4096: 28}
THINNINGS_PER_TRIAL = 6
MINKOWSKI_TRIALS = 480
BOOTSTRAP_REPLICATES = 5000
ORDERING_TOLERANCE = 0.005


def mean_ordering(n, model, base, trials, seed):
    values = []
    for trial in range(trials):
        rng = np.random.default_rng(seed + 104729 * trial)
        ancestors, _ = generate_typed_endpoint_order(
            n, model["mu"], base, model["contrast"], rng
        )
        values.append(ordering_fraction(ancestors))
    return float(np.mean(values))


def tune(n, model, seed):
    low, high = 0.0, 0.02
    history = []
    for step in range(TUNING_STEPS):
        middle = (low + high) / 2
        estimate = mean_ordering(
            n,
            model,
            middle,
            TUNING_TRIALS[n],
            seed + 1000003 * step,
        )
        history.append([middle, estimate])
        if estimate < TARGET_ORDERING:
            low = middle
        else:
            high = middle
    base = (low + high) / 2
    verification = mean_ordering(
        n, model, base, 3 * TUNING_TRIALS[n], seed + 99000001
    )
    return base, verification, history


def reference_ensemble(seed):
    rng = np.random.default_rng(seed)
    result = {}
    for size in OBSERVATION_SIZES:
        profiles = []
        for _ in range(MINKOWSKI_TRIALS):
            profiles.append(
                interval_histogram(
                    generate_minkowski_interval(size, 4, rng)
                )
            )
        half = len(profiles) // 2
        means = {
            key: float(np.mean([profile[key] for profile in profiles]))
            for key in INTERVAL_KEYS
        }
        first = {
            key: float(np.mean([profile[key] for profile in profiles[:half]]))
            for key in INTERVAL_KEYS
        }
        second = {
            key: float(np.mean([profile[key] for profile in profiles[half:]]))
            for key in INTERVAL_KEYS
        }
        result[str(size)] = {
            "interval_histogram": means,
            "split_reference_TV": total_variation(first, second),
        }
    return result


def run_cell(n, model, seed):
    base, tuning_verification, history = tune(n, model, seed)
    same, different = endpoint_probabilities(
        base, model["mu"], model["contrast"]
    )
    fine_ordering = []
    profiles = {str(size): [] for size in OBSERVATION_SIZES}
    for trial in range(FINAL_TRIALS[n]):
        rng = np.random.default_rng(seed + 700000003 + 104729 * trial)
        ancestors, _ = generate_typed_endpoint_order(
            n, model["mu"], base, model["contrast"], rng
        )
        fine_ordering.append(ordering_fraction(ancestors))
        for size in OBSERVATION_SIZES:
            trial_profiles = []
            for _ in range(THINNINGS_PER_TRIAL):
                selected = rng.choice(n, size=size, replace=False)
                trial_profiles.append(
                    interval_histogram(induced_subposet(ancestors, selected))
                )
            profiles[str(size)].append(
                {
                    key: float(
                        np.mean([profile[key] for profile in trial_profiles])
                    )
                    for key in INTERVAL_KEYS
                }
            )
    return {
        "N": n,
        "model": model["name"],
        "mu": model["mu"],
        "contrast": model["contrast"],
        "base_probability": base,
        "p_same": same,
        "p_different": different,
        "tuning_verification_ordering_fraction": tuning_verification,
        "tuning_history": history,
        "final_ordering_fraction_mean": float(np.mean(fine_ordering)),
        "final_ordering_fraction_standard_error": float(
            np.std(fine_ordering, ddof=1) / math.sqrt(len(fine_ordering))
        ),
        "trial_interval_histograms": profiles,
        "aggregate_interval_histograms": {
            size: {
                key: float(np.mean([profile[key] for profile in values]))
                for key in INTERVAL_KEYS
            }
            for size, values in profiles.items()
        },
    }


def bootstrap_delta(candidate, baseline, reference, size, seed):
    candidate_array = np.asarray(
        [
            [profile[key] for key in INTERVAL_KEYS]
            for profile in candidate["trial_interval_histograms"][size]
        ]
    )
    baseline_array = np.asarray(
        [
            [profile[key] for key in INTERVAL_KEYS]
            for profile in baseline["trial_interval_histograms"][size]
        ]
    )
    reference_array = np.asarray(
        [reference["interval_histogram"][key] for key in INTERVAL_KEYS]
    )
    rng = np.random.default_rng(seed)
    values = np.empty(BOOTSTRAP_REPLICATES)
    for replicate in range(BOOTSTRAP_REPLICATES):
        candidate_mean = np.mean(
            candidate_array[
                rng.integers(0, len(candidate_array), size=len(candidate_array))
            ],
            axis=0,
        )
        baseline_mean = np.mean(
            baseline_array[
                rng.integers(0, len(baseline_array), size=len(baseline_array))
            ],
            axis=0,
        )
        values[replicate] = 0.5 * (
            np.sum(np.abs(candidate_mean - reference_array))
            - np.sum(np.abs(baseline_mean - reference_array))
        )
    lower, median, upper = np.quantile(values, (0.025, 0.5, 0.975))
    return {
        "lower_95": float(lower),
        "median": float(median),
        "upper_95": float(upper),
    }


def compare(cells, references):
    comparisons = []
    for n in SIZES:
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
                candidate["final_ordering_fraction_mean"]
                - baseline["final_ordering_fraction_mean"]
            ),
            "observation_sizes": {},
        }
        for size in map(str, OBSERVATION_SIZES):
            reference = references[size]
            baseline_profile = baseline["aggregate_interval_histograms"][size]
            candidate_profile = candidate["aggregate_interval_histograms"][size]
            baseline_tv = total_variation(
                baseline_profile, reference["interval_histogram"]
            )
            candidate_tv = total_variation(
                candidate_profile, reference["interval_histogram"]
            )
            row["observation_sizes"][size] = {
                "TP_interval_TV": baseline_tv,
                "candidate_interval_TV": candidate_tv,
                "delta_interval_TV": candidate_tv - baseline_tv,
                "bootstrap_95": bootstrap_delta(
                    candidate,
                    baseline,
                    reference,
                    size,
                    SEED + n * 37 + int(size),
                ),
                "reference_split_TV": reference["split_reference_TV"],
                "TP_link_fraction_residual": (
                    baseline_profile["0"] - reference["interval_histogram"]["0"]
                ),
                "candidate_link_fraction_residual": (
                    candidate_profile["0"] - reference["interval_histogram"]["0"]
                ),
            }
        comparisons.append(row)
    return comparisons


def write_report(result):
    lines = [
        "# Held-out D41 endpoint-type geometry validation",
        "",
        "## Verdict",
        "",
        result["verdict"],
        "",
        "The candidate and scalar control were independently retuned with fresh",
        "seeds. The Minkowski reference was regenerated independently. Negative",
        "delta interval-TV favors the decorated candidate.",
        "",
        "| N | m | TP TV | candidate TV | delta (95% bootstrap CI) | reference noise | TP link residual | candidate link residual |",
        "|---:|---:|---:|---:|---:|---:|---:|---:|",
    ]
    for row in result["comparisons"]:
        for size, comparison in row["observation_sizes"].items():
            interval = comparison["bootstrap_95"]
            lines.append(
                f"| {row['N']} | {size} | {comparison['TP_interval_TV']:.4f} | "
                f"{comparison['candidate_interval_TV']:.4f} | "
                f"{comparison['delta_interval_TV']:+.4f} "
                f"[{interval['lower_95']:+.4f},{interval['upper_95']:+.4f}] | "
                f"{comparison['reference_split_TV']:.4f} | "
                f"{comparison['TP_link_fraction_residual']:+.4f} | "
                f"{comparison['candidate_link_fraction_residual']:+.4f} |"
            )
    lines.extend(
        [
            "",
            "## Ordering-density control",
            "",
        ]
    )
    for row in result["comparisons"]:
        lines.append(
            f"- N={row['N']}: candidate minus TP realized ordering fraction "
            f"`{row['ordering_fraction_difference_candidate_minus_TP']:+.5f}`"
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
            "This validates a finite scaling signal in the abstract D41 marked-CST",
            "family. It does not select the type state or contrast, derive their",
            "running, prove convergence, or identify the durable type with the",
            "incidence/provenance archive on all causets.",
            "",
            "## Reproduction",
            "",
            "```text",
            "python working/support_typed_endpoint_geometry_heldout_gate.py",
            "```",
        ]
    )
    (HERE / "support_typed_endpoint_geometry_heldout_gate_result.md").write_text(
        "\n".join(lines) + "\n", encoding="utf-8"
    )


def main():
    references = reference_ensemble(SEED + 900000001)
    cells = []
    for n in SIZES:
        for model_index, model in enumerate(MODELS):
            print(f"running held-out N={n} {model['name']}...", flush=True)
            cells.append(
                run_cell(n, model, SEED + n * 100000 + model_index * 100000000)
            )
    comparisons = compare(cells, references)
    ordering_ok = all(
        abs(cell["final_ordering_fraction_mean"] - TARGET_ORDERING)
        <= ORDERING_TOLERANCE
        for cell in cells
    )
    matched_ok = all(
        abs(row["ordering_fraction_difference_candidate_minus_TP"])
        <= ORDERING_TOLERANCE
        for row in comparisons
    )
    profile_ok = all(
        comparison["bootstrap_95"]["upper_95"]
        < -comparison["reference_split_TV"]
        for row in comparisons
        for comparison in row["observation_sizes"].values()
    )
    passed = ordering_ok and matched_ok and profile_ok
    decision_rule = (
        "PASS iff every final ordering mean and every candidate-control ordering "
        "difference is within 0.005 of its target, and at N=2048 and 4096 for "
        "m=40 and 80 the upper 95% bootstrap bound on delta interval-TV is below "
        "minus the independently regenerated Minkowski split-reference TV."
    )
    verdict = (
        "HELD-OUT PASS: the biased strong D41 endpoint kernel reproducibly repairs "
        "the large-N interval profile at matched ordering density."
        if passed
        else "HELD-OUT FAIL: the pilot D41 interval-profile repair did not satisfy the independent validation rule."
    )
    result = {
        "experiment": "held-out D41 endpoint-type geometry repair validation",
        "configuration": {
            "sizes": SIZES,
            "observation_sizes": OBSERVATION_SIZES,
            "models": MODELS,
            "tuning_trials": TUNING_TRIALS,
            "final_trials": FINAL_TRIALS,
            "thinnings_per_trial": THINNINGS_PER_TRIAL,
            "Minkowski_trials": MINKOWSKI_TRIALS,
            "bootstrap_replicates": BOOTSTRAP_REPLICATES,
            "seed": SEED,
        },
        "Minkowski_references": references,
        "cells": cells,
        "comparisons": comparisons,
        "ordering_controls_pass": ordering_ok and matched_ok,
        "interval_profile_rule_pass": profile_ok,
        "pass": passed,
        "decision_rule": decision_rule,
        "verdict": verdict,
    }
    (HERE / "support_typed_endpoint_geometry_heldout_gate.json").write_text(
        json.dumps(result, indent=2), encoding="utf-8"
    )
    write_report(result)
    print("=== held-out D41 endpoint-type geometry gate ===")
    print(verdict)
    print(f"ordering controls: {ordering_ok and matched_ok}")
    print(f"interval-profile rule: {profile_ok}")


if __name__ == "__main__":
    main()
