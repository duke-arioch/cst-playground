"""Scaling validation for the D41 endpoint-type geometry signal.

The N=512 calibration found that assortative endpoint types reduce the link
fraction and worsen the four-dimensional interval profile at that scale.  An
earlier transitive-percolation gate found the opposite large-N defect: excess
links.  This gate tests whether the type effect crosses over into a genuine
large-N repair or remains a generic deformation away from Minkowski shape.
"""

from __future__ import annotations

import json
import math
from pathlib import Path

import numpy as np

from support_typed_endpoint_geometry_observables_gate import (
    BOOTSTRAP_REPLICATES,
    INTERVAL_KEYS,
    OBSERVATION_SIZES,
    SEED,
    TARGET_ORDERING,
    endpoint_probabilities,
    generate_typed_endpoint_order,
    height,
    induced_subposet,
    interval_histogram,
    mm_dimension,
    ordering_fraction,
    total_variation,
    width,
)


HERE = Path(__file__).resolve().parent
SIZES = (512, 1024, 2048, 4096)
MODELS = (
    {"name": "scalar_TP", "mu": (1 / 3, 1 / 3, 1 / 3), "contrast": 0.0},
    {
        "name": "Haar_strong_assortative",
        "mu": (1 / 3, 1 / 3, 1 / 3),
        "contrast": 1.8,
    },
    {
        "name": "biased_strong_assortative",
        "mu": (1 / 2, 1 / 4, 1 / 4),
        "contrast": 1.5,
    },
)
TUNING_STEPS = 10
TUNING_TRIALS = {512: 10, 1024: 9, 2048: 8, 4096: 7}
FINAL_TRIALS = {512: 22, 1024: 20, 2048: 16, 4096: 14}
THINNINGS_PER_TRIAL = 5


def observation_record(ancestors):
    return {
        "ordering_fraction": ordering_fraction(ancestors),
        "height": float(height(ancestors)),
        "width": float(width(ancestors)),
        "interval_histogram": interval_histogram(ancestors),
    }


def scalar_summary(values):
    values = np.asarray(values, dtype=float)
    return {
        "count": int(values.size),
        "mean": float(np.mean(values)),
        "standard_deviation": float(np.std(values, ddof=1)) if values.size > 1 else 0.0,
        "standard_error": float(np.std(values, ddof=1) / math.sqrt(values.size))
        if values.size > 1
        else 0.0,
    }


def mean_ordering(n, model, base_probability, trials, seed):
    values = []
    for trial in range(trials):
        rng = np.random.default_rng(seed + 104729 * trial)
        ancestors, _ = generate_typed_endpoint_order(
            n, model["mu"], base_probability, model["contrast"], rng
        )
        values.append(ordering_fraction(ancestors))
    return float(np.mean(values))


def tune(n, model, seed):
    low, high = 0.0, 0.12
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
        n, model, base, 2 * TUNING_TRIALS[n], seed + 99000001
    )
    return base, verification, history


def run_cell(n, model, seed):
    base, verification, history = tune(n, model, seed)
    same, different = endpoint_probabilities(
        base, model["mu"], model["contrast"]
    )
    fine_ordering = []
    trial_profiles = {str(size): [] for size in OBSERVATION_SIZES}
    observation_scalars = {
        str(size): {"height": [], "width": [], "ordering_fraction": []}
        for size in OBSERVATION_SIZES
    }

    for trial in range(FINAL_TRIALS[n]):
        rng = np.random.default_rng(seed + 700000003 + 104729 * trial)
        ancestors, _ = generate_typed_endpoint_order(
            n, model["mu"], base, model["contrast"], rng
        )
        fine_ordering.append(ordering_fraction(ancestors))
        for size in OBSERVATION_SIZES:
            records = []
            for _ in range(THINNINGS_PER_TRIAL):
                selected = rng.choice(n, size=size, replace=False)
                records.append(
                    observation_record(induced_subposet(ancestors, selected))
                )
            trial_profiles[str(size)].append(
                {
                    key: float(
                        np.mean(
                            [record["interval_histogram"][key] for record in records]
                        )
                    )
                    for key in INTERVAL_KEYS
                }
            )
            for key in observation_scalars[str(size)]:
                observation_scalars[str(size)][key].extend(
                    record[key] for record in records
                )

    aggregate_profiles = {
        size: {
            key: float(np.mean([trial[key] for trial in profiles]))
            for key in INTERVAL_KEYS
        }
        for size, profiles in trial_profiles.items()
    }
    return {
        "N": n,
        "model": model["name"],
        "mu": model["mu"],
        "contrast": model["contrast"],
        "base_probability": base,
        "N_times_base_probability": n * base,
        "p_same": same,
        "p_different": different,
        "tuning_verification_ordering_fraction": verification,
        "tuning_history": history,
        "fine_ordering_fraction": scalar_summary(fine_ordering),
        "fine_Myrheim_Meyer_dimension": scalar_summary(
            [mm_dimension(value) for value in fine_ordering]
        ),
        "trial_interval_histograms": trial_profiles,
        "interval_histogram": aggregate_profiles,
        "observation_scalars": {
            size: {
                key: scalar_summary(values) for key, values in scalars.items()
            }
            for size, scalars in observation_scalars.items()
        },
    }


def bootstrap_delta(cell, baseline, reference, size, seed):
    model = np.asarray(
        [
            [trial[key] for key in INTERVAL_KEYS]
            for trial in cell["trial_interval_histograms"][size]
        ]
    )
    control = np.asarray(
        [
            [trial[key] for key in INTERVAL_KEYS]
            for trial in baseline["trial_interval_histograms"][size]
        ]
    )
    reference = np.asarray([reference[key] for key in INTERVAL_KEYS])
    if cell["model"] == baseline["model"]:
        return {"lower_95": 0.0, "median": 0.0, "upper_95": 0.0}
    rng = np.random.default_rng(seed)
    samples = np.empty(BOOTSTRAP_REPLICATES)
    for index in range(BOOTSTRAP_REPLICATES):
        model_mean = np.mean(
            model[rng.integers(0, len(model), size=len(model))], axis=0
        )
        control_mean = np.mean(
            control[rng.integers(0, len(control), size=len(control))], axis=0
        )
        samples[index] = 0.5 * (
            np.sum(np.abs(model_mean - reference))
            - np.sum(np.abs(control_mean - reference))
        )
    lower, median, upper = np.quantile(samples, (0.025, 0.5, 0.975))
    return {
        "lower_95": float(lower),
        "median": float(median),
        "upper_95": float(upper),
    }


def compare(cells, references):
    by_size_model = {(cell["N"], cell["model"]): cell for cell in cells}
    for cell in cells:
        baseline = by_size_model[(cell["N"], "scalar_TP")]
        cell["comparison"] = {}
        for size in map(str, OBSERVATION_SIZES):
            reference = references["observations"][size]
            profile = cell["interval_histogram"][size]
            baseline_profile = baseline["interval_histogram"][size]
            tv = total_variation(profile, reference["interval_histogram"])
            baseline_tv = total_variation(
                baseline_profile, reference["interval_histogram"]
            )
            cell["comparison"][size] = {
                "interval_TV_to_Minkowski": tv,
                "interval_TV_change_from_TP": tv - baseline_tv,
                "interval_TV_change_bootstrap_95": bootstrap_delta(
                    cell,
                    baseline,
                    reference["interval_histogram"],
                    size,
                    SEED + 31 * cell["N"] + 1009 * cells.index(cell),
                ),
                "link_fraction": profile["0"],
                "link_fraction_residual_to_Minkowski": (
                    profile["0"] - reference["interval_histogram"]["0"]
                ),
            }


def classify(cells, references):
    noise = references["interval_profile_split_noise"]
    candidates = []
    for model in (item["name"] for item in MODELS if item["name"] != "scalar_TP"):
        largest = [
            cell for cell in cells if cell["model"] == model and cell["N"] in (2048, 4096)
        ]
        if all(
            cell["comparison"][size]["interval_TV_change_bootstrap_95"][
                "upper_95"
            ]
            < -noise[size]
            for cell in largest
            for size in map(str, OBSERVATION_SIZES)
        ):
            candidates.append(model)

    maximum_tuning_error = max(
        abs(cell["tuning_verification_ordering_fraction"] - TARGET_ORDERING)
        for cell in cells
    )
    return {
        "maximum_ordering_match_error": maximum_tuning_error,
        "large_N_two_scale_repair_candidates": candidates,
        "repair_rule": (
            "At N=2048 and 4096, both m=40 and m=80 upper 95% bootstrap "
            "bounds on delta interval-TV must be below minus the independent "
            "Minkowski split-reference noise."
        ),
    }


def write_report(result):
    lines = [
        "# D41 typed-endpoint geometry scaling gate",
        "",
        "## Verdict",
        "",
        result["verdict"],
        "",
        "Every row is independently retuned to the four-dimensional ordering",
        "fraction. Negative delta interval-TV means improvement over scalar TP.",
        "",
        "| N | model | p0 | d_MM | TV40 | delta40 (95% CI) | link40 residual | TV80 | delta80 (95% CI) | link80 residual |",
        "|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|",
    ]
    for cell in result["cells"]:
        c40 = cell["comparison"]["40"]
        c80 = cell["comparison"]["80"]
        b40 = c40["interval_TV_change_bootstrap_95"]
        b80 = c80["interval_TV_change_bootstrap_95"]
        lines.append(
            f"| {cell['N']} | {cell['model']} | {cell['base_probability']:.7f} | "
            f"{cell['fine_Myrheim_Meyer_dimension']['mean']:.3f} | "
            f"{c40['interval_TV_to_Minkowski']:.4f} | "
            f"{c40['interval_TV_change_from_TP']:+.4f} "
            f"[{b40['lower_95']:+.4f},{b40['upper_95']:+.4f}] | "
            f"{c40['link_fraction_residual_to_Minkowski']:+.4f} | "
            f"{c80['interval_TV_to_Minkowski']:.4f} | "
            f"{c80['interval_TV_change_from_TP']:+.4f} "
            f"[{b80['lower_95']:+.4f},{b80['upper_95']:+.4f}] | "
            f"{c80['link_fraction_residual_to_Minkowski']:+.4f} |"
        )
    lines.extend(
        [
            "",
            "## Interpretation rule",
            "",
            result["classification"]["repair_rule"],
            "",
            "A sign crossing by itself is not enough: the full interval profile,",
            "both observation sizes, and trial-level uncertainty must agree.",
            "",
            "## Scope",
            "",
            "This is scaling evidence for a retuned finite RG family. It does not",
            "derive the running endpoint kernel, prove a continuum limit, or close",
            "the incidence/provenance-to-endpoint-type bridge.",
            "",
            "## Reproduction",
            "",
            "```text",
            "python working/support_typed_endpoint_geometry_scaling_gate.py",
            "```",
        ]
    )
    (HERE / "support_typed_endpoint_geometry_scaling_gate_result.md").write_text(
        "\n".join(lines) + "\n", encoding="utf-8"
    )


def main():
    calibration = json.loads(
        (HERE / "support_typed_endpoint_geometry_observables_gate.json").read_text(
            encoding="utf-8"
        )
    )
    references = calibration["Minkowski_references"]
    cells = []
    for n in SIZES:
        for model_index, model in enumerate(MODELS):
            print(f"running N={n} {model['name']}...", flush=True)
            cells.append(
                run_cell(
                    n,
                    model,
                    SEED + n * 100000 + model_index * 100000000,
                )
            )
    compare(cells, references)
    classification = classify(cells, references)
    if classification["large_N_two_scale_repair_candidates"]:
        verdict = (
            "A durable endpoint-type contrast validates as a large-N, two-scale "
            "repair of the scalar-TP interval profile."
        )
    else:
        verdict = (
            "The endpoint-type deformation crosses the scalar TP link defect at "
            "some scales, but no tested contrast validates as a robust large-N, "
            "two-scale repair of the full four-dimensional interval profile."
        )
    result = {
        "experiment": "D41 endpoint-type intrinsic geometry scaling validation",
        "configuration": {
            "sizes": SIZES,
            "models": MODELS,
            "observation_sizes": OBSERVATION_SIZES,
            "target_ordering_fraction": TARGET_ORDERING,
            "tuning_trials": TUNING_TRIALS,
            "final_trials": FINAL_TRIALS,
            "thinnings_per_trial": THINNINGS_PER_TRIAL,
            "bootstrap_replicates": BOOTSTRAP_REPLICATES,
            "seed": SEED,
        },
        "Minkowski_reference_source": "support_typed_endpoint_geometry_observables_gate.json",
        "Minkowski_references": references,
        "cells": cells,
        "classification": classification,
        "verdict": verdict,
    }
    if classification["maximum_ordering_match_error"] > 0.02:
        raise AssertionError(classification["maximum_ordering_match_error"])
    (HERE / "support_typed_endpoint_geometry_scaling_gate.json").write_text(
        json.dumps(result, indent=2), encoding="utf-8"
    )
    write_report(result)
    print("=== D41 typed-endpoint geometry scaling gate ===")
    print(verdict)
    print(
        "maximum ordering-match error: "
        f"{classification['maximum_ordering_match_error']:.5f}"
    )
    print(
        "large-N repair candidates: "
        + repr(classification["large_N_two_scale_repair_candidates"])
    )


if __name__ == "__main__":
    main()
