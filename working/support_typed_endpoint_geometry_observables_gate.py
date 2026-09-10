"""Intrinsic geometry gate for the D41 symmetric endpoint-kernel growth law.

The gate compares unmarked causal-order observables after tuning every model
to the same four-dimensional Myrheim--Meyer ordering fraction.  It therefore
tests whether durable endpoint types change geometry rather than merely
changing the overall relation density.

This is a finite RG-family diagnostic: the kernel scale is retuned separately
at the chosen final size.  It is not a projective continuum construction.
"""

from __future__ import annotations

import json
import math
from collections import Counter
from pathlib import Path

import numpy as np

from transitive_percolation_continuum_gate import (
    descendants_from_ancestors,
    generate_minkowski_interval,
    generate_transitive_percolation,
    height,
    induced_subposet,
    interval_histogram,
    iter_bits,
    myrheim_ordering_fraction,
    ordering_fraction,
    total_variation,
    width,
)


HERE = Path(__file__).resolve().parent
SEED = 20260831
FINE_SIZE = 512
OBSERVATION_SIZES = (40, 80)
TUNING_TRIALS = 10
TUNING_STEPS = 10
FINAL_TRIALS = 22
THINNINGS_PER_TRIAL = 4
MINKOWSKI_TRIALS = 240
MIDPOINT_REFERENCE_TRIALS = 240
MIDPOINT_SIZES = (24, 48, 96)
MIDPOINT_BINS = ((16, 31), (32, 63), (64, 127))
MIDPOINT_SAMPLES_PER_CAUSEt = 18
BOOTSTRAP_REPLICATES = 3000
TARGET_DIMENSION = 4
TARGET_ORDERING = myrheim_ordering_fraction(TARGET_DIMENSION)
INTERVAL_KEYS = ("0", "1", "2-3", "4-7", "8-15", "16+")


CONFIGURATIONS = (
    {
        "name": "scalar_TP",
        "mu": (1 / 3, 1 / 3, 1 / 3),
        "contrast": 0.0,
    },
    {
        "name": "Haar_disassortative",
        "mu": (1 / 3, 1 / 3, 1 / 3),
        "contrast": -0.8,
    },
    {
        "name": "Haar_moderate_assortative",
        "mu": (1 / 3, 1 / 3, 1 / 3),
        "contrast": 1.0,
    },
    {
        "name": "Haar_strong_assortative",
        "mu": (1 / 3, 1 / 3, 1 / 3),
        "contrast": 1.8,
    },
    {
        "name": "biased_moderate_assortative",
        "mu": (1 / 2, 1 / 4, 1 / 4),
        "contrast": 1.0,
    },
    {
        "name": "biased_strong_assortative",
        "mu": (1 / 2, 1 / 4, 1 / 4),
        "contrast": 1.5,
    },
)


def endpoint_probabilities(base_probability, mu, contrast):
    """Same/different-type probabilities with fixed iid-pair mean ``base``.

    If S=sum_a mu_a^2, use

        p_same = base (1+c),
        p_diff = base (1-c S/(1-S)).

    Thus S p_same +(1-S) p_diff = base exactly.  The contrast changes
    latent type structure while holding the one-pair mean direct-selection
    probability fixed.
    """
    collision = sum(value * value for value in mu)
    same = base_probability * (1.0 + contrast)
    different = base_probability * (
        1.0 - contrast * collision / (1.0 - collision)
    )
    if not (0.0 <= same <= 1.0 and 0.0 <= different <= 1.0):
        raise ValueError((base_probability, mu, contrast, same, different))
    return same, different


def generate_typed_endpoint_order(n, mu, base_probability, contrast, rng):
    """Sample the D41 marked order and return ancestry plus durable types."""
    types = rng.choice(len(mu), size=n, p=np.asarray(mu, dtype=float))
    same, different = endpoint_probabilities(base_probability, mu, contrast)
    ancestors = [0] * n
    for child in range(1, n):
        probabilities = np.where(types[:child] == types[child], same, different)
        selected = np.flatnonzero(rng.random(child) < probabilities)
        past = 0
        for parent_value in selected:
            parent = int(parent_value)
            past |= ancestors[parent] | (1 << parent)
        ancestors[child] = past
    return tuple(ancestors), tuple(int(value) for value in types)


def mm_dimension(value, low=1.0, high=40.0):
    """Invert the Minkowski ordering-fraction curve."""
    if value >= 1.0 - 1e-15:
        return 1.0
    if value <= 0.0:
        return math.inf

    def curve(dimension):
        return math.exp(
            math.lgamma(dimension + 1)
            + math.lgamma(dimension / 2)
            - math.log(2.0)
            - math.lgamma(1.5 * dimension)
        )

    while curve(high) > value:
        high *= 2
    for _ in range(80):
        middle = (low + high) / 2
        if curve(middle) > value:
            low = middle
        else:
            high = middle
    return (low + high) / 2


def add_interval_endpoints(interior):
    """Adjoin a bottom and top to a sprinkled open Alexandrov interval."""
    n = len(interior) + 2
    ancestors = [0] * n
    for child, old_past in enumerate(interior, start=1):
        ancestors[child] = 1 | sum(1 << (parent + 1) for parent in iter_bits(old_past))
    ancestors[-1] = (1 << (n - 1)) - 1
    return tuple(ancestors)


def midpoint_dimension_for_pair(ancestors, descendants, bottom, top):
    """Midpoint-scaling estimator on the inclusive interval [bottom, top]."""
    interior = descendants[bottom] & ancestors[top]
    interval_size = interior.bit_count() + 2
    best_small_side = 0
    for point in iter_bits(interior):
        lower_size = (descendants[bottom] & ancestors[point]).bit_count() + 2
        upper_size = (descendants[point] & ancestors[top]).bit_count() + 2
        best_small_side = max(best_small_side, min(lower_size, upper_size))
    if best_small_side <= 0 or best_small_side >= interval_size:
        return math.nan
    return math.log(interval_size / best_small_side, 2)


def whole_interval_midpoint_dimension(ancestors):
    descendants = descendants_from_ancestors(ancestors)
    return midpoint_dimension_for_pair(
        ancestors, descendants, 0, len(ancestors) - 1
    )


def local_midpoint_samples(ancestors, rng):
    """Sample causal intervals, stratified by inclusive cardinality."""
    descendants = descendants_from_ancestors(ancestors)
    candidates = {f"{low}-{high}": [] for low, high in MIDPOINT_BINS}
    for top, past in enumerate(ancestors):
        for bottom in iter_bits(past):
            interval_size = (descendants[bottom] & ancestors[top]).bit_count() + 2
            for low, high in MIDPOINT_BINS:
                if low <= interval_size <= high:
                    candidates[f"{low}-{high}"].append((bottom, top))
                    break

    result = {}
    for key, pairs in candidates.items():
        if len(pairs) > MIDPOINT_SAMPLES_PER_CAUSEt:
            indices = rng.choice(
                len(pairs), size=MIDPOINT_SAMPLES_PER_CAUSEt, replace=False
            )
            pairs = [pairs[int(index)] for index in indices]
        result[key] = [
            midpoint_dimension_for_pair(ancestors, descendants, bottom, top)
            for bottom, top in pairs
        ]
        result[key] = [value for value in result[key] if math.isfinite(value)]
    return result


def scalar_summary(values):
    array = np.asarray(values, dtype=float)
    return {
        "count": int(array.size),
        "mean": float(np.mean(array)),
        "standard_deviation": float(np.std(array, ddof=1)) if array.size > 1 else 0.0,
        "standard_error": float(np.std(array, ddof=1) / math.sqrt(array.size))
        if array.size > 1
        else 0.0,
    }


def metric_summary(records):
    return {
        "ordering_fraction": scalar_summary(
            [record["ordering_fraction"] for record in records]
        ),
        "height": scalar_summary([record["height"] for record in records]),
        "width": scalar_summary([record["width"] for record in records]),
        "interval_histogram": {
            key: float(np.mean([record["interval_histogram"][key] for record in records]))
            for key in INTERVAL_KEYS
        },
    }


def observation_record(ancestors):
    return {
        "ordering_fraction": ordering_fraction(ancestors),
        "height": float(height(ancestors)),
        "width": float(width(ancestors)),
        "interval_histogram": interval_histogram(ancestors),
    }


def mean_typed_ordering(n, mu, contrast, base_probability, trials, seed):
    values = []
    for trial in range(trials):
        rng = np.random.default_rng(seed + 104729 * trial)
        ancestors, _ = generate_typed_endpoint_order(
            n, mu, base_probability, contrast, rng
        )
        values.append(ordering_fraction(ancestors))
    return float(np.mean(values))


def tune_base_probability(n, mu, contrast, seed):
    low, high = 0.0, 0.12
    history = []
    for step in range(TUNING_STEPS):
        middle = (low + high) / 2
        estimate = mean_typed_ordering(
            n,
            mu,
            contrast,
            middle,
            TUNING_TRIALS,
            seed + step * 1000003,
        )
        history.append({"base_probability": middle, "ordering_fraction": estimate})
        if estimate < TARGET_ORDERING:
            low = middle
        else:
            high = middle
    base_probability = (low + high) / 2
    verification = mean_typed_ordering(
        n, mu, contrast, base_probability, 3 * TUNING_TRIALS, seed + 99000001
    )
    return base_probability, verification, history


def minkowski_references(seed):
    rng = np.random.default_rng(seed)
    observations = {str(size): [] for size in OBSERVATION_SIZES}
    for size in OBSERVATION_SIZES:
        for _ in range(MINKOWSKI_TRIALS):
            observations[str(size)].append(
                observation_record(
                    generate_minkowski_interval(size, TARGET_DIMENSION, rng)
                )
            )

    midpoint = {}
    for size in MIDPOINT_SIZES:
        values = []
        for _ in range(MIDPOINT_REFERENCE_TRIALS):
            interior = generate_minkowski_interval(
                size - 2, TARGET_DIMENSION, rng
            )
            values.append(
                whole_interval_midpoint_dimension(add_interval_endpoints(interior))
            )
        midpoint[str(size)] = scalar_summary(values)

    summaries = {
        size: metric_summary(records) for size, records in observations.items()
    }

    # Independent split-reference scale for the interval-profile comparison.
    split_noise = {}
    for size, records in observations.items():
        midpoint_index = len(records) // 2
        first = metric_summary(records[:midpoint_index])["interval_histogram"]
        second = metric_summary(records[midpoint_index:])["interval_histogram"]
        split_noise[size] = total_variation(first, second)

    return {
        "observations": summaries,
        "midpoint_dimension": midpoint,
        "interval_profile_split_noise": split_noise,
    }


def run_configuration(configuration, seed):
    mu = tuple(configuration["mu"])
    contrast = float(configuration["contrast"])
    base, tuned_ordering, history = tune_base_probability(
        FINE_SIZE, mu, contrast, seed
    )
    same, different = endpoint_probabilities(base, mu, contrast)

    fine_ordering = []
    fine_mm_dimension = []
    observations = {str(size): [] for size in OBSERVATION_SIZES}
    trial_interval_histograms = {str(size): [] for size in OBSERVATION_SIZES}
    midpoint = {f"{low}-{high}": [] for low, high in MIDPOINT_BINS}
    type_counts = Counter()

    for trial in range(FINAL_TRIALS):
        rng = np.random.default_rng(seed + 700000003 + 104729 * trial)
        ancestors, types = generate_typed_endpoint_order(
            FINE_SIZE, mu, base, contrast, rng
        )
        relation_density = ordering_fraction(ancestors)
        fine_ordering.append(relation_density)
        fine_mm_dimension.append(mm_dimension(relation_density))
        type_counts.update(types)

        local = local_midpoint_samples(ancestors, rng)
        for key, values in local.items():
            midpoint[key].extend(values)

        for size in OBSERVATION_SIZES:
            trial_records = []
            for _ in range(THINNINGS_PER_TRIAL):
                selected = rng.choice(FINE_SIZE, size=size, replace=False)
                record = observation_record(induced_subposet(ancestors, selected))
                observations[str(size)].append(record)
                trial_records.append(record)
            trial_interval_histograms[str(size)].append(
                {
                    key: float(
                        np.mean(
                            [record["interval_histogram"][key] for record in trial_records]
                        )
                    )
                    for key in INTERVAL_KEYS
                }
            )

    return {
        "name": configuration["name"],
        "mu": mu,
        "contrast": contrast,
        "collision_probability": float(sum(value * value for value in mu)),
        "tuned_base_probability": base,
        "p_same": same,
        "p_different": different,
        "pair_mean_probability_check": float(
            sum(value * value for value in mu) * same
            + (1 - sum(value * value for value in mu)) * different
        ),
        "tuning_verification_ordering_fraction": tuned_ordering,
        "tuning_history": history,
        "fine_ordering_fraction": scalar_summary(fine_ordering),
        "fine_Myrheim_Meyer_dimension": scalar_summary(fine_mm_dimension),
        "observations": {
            size: metric_summary(records) for size, records in observations.items()
        },
        "trial_interval_histograms": trial_interval_histograms,
        "local_midpoint_dimension": {
            key: scalar_summary(values) if values else None
            for key, values in midpoint.items()
        },
        "empirical_type_frequencies": {
            str(key): value / sum(type_counts.values())
            for key, value in sorted(type_counts.items())
        },
    }


def bootstrap_interval_tv_change(row, baseline, reference, size, seed):
    """Trial-level bootstrap CI for delta TV(model,ref)-TV(TP,ref)."""
    if row["name"] == baseline["name"]:
        return {"lower_95": 0.0, "median": 0.0, "upper_95": 0.0}
    model_trials = row["trial_interval_histograms"][size]
    baseline_trials = baseline["trial_interval_histograms"][size]
    model_array = np.asarray(
        [[trial[key] for key in INTERVAL_KEYS] for trial in model_trials], dtype=float
    )
    baseline_array = np.asarray(
        [[trial[key] for key in INTERVAL_KEYS] for trial in baseline_trials], dtype=float
    )
    reference_array = np.asarray([reference[key] for key in INTERVAL_KEYS], dtype=float)
    rng = np.random.default_rng(seed)
    changes = np.empty(BOOTSTRAP_REPLICATES, dtype=float)
    for replicate in range(BOOTSTRAP_REPLICATES):
        model_profile = np.mean(
            model_array[
                rng.integers(0, len(model_array), size=len(model_array))
            ],
            axis=0,
        )
        baseline_profile = np.mean(
            baseline_array[
                rng.integers(0, len(baseline_array), size=len(baseline_array))
            ],
            axis=0,
        )
        changes[replicate] = 0.5 * (
            np.sum(np.abs(model_profile - reference_array))
            - np.sum(np.abs(baseline_profile - reference_array))
        )
    lower, median, upper = np.quantile(changes, (0.025, 0.5, 0.975))
    return {
        "lower_95": float(lower),
        "median": float(median),
        "upper_95": float(upper),
    }


def add_comparisons(rows, references):
    baseline = next(row for row in rows if row["name"] == "scalar_TP")
    for row in rows:
        comparisons = {}
        for size in map(str, OBSERVATION_SIZES):
            metrics = row["observations"][size]
            baseline_metrics = baseline["observations"][size]
            reference = references["observations"][size]
            comparisons[size] = {
                "interval_TV_to_Minkowski": total_variation(
                    metrics["interval_histogram"],
                    reference["interval_histogram"],
                ),
                "interval_TV_change_from_TP": (
                    total_variation(
                        metrics["interval_histogram"],
                        reference["interval_histogram"],
                    )
                    - total_variation(
                        baseline_metrics["interval_histogram"],
                        reference["interval_histogram"],
                    )
                ),
                "height_ratio_to_Minkowski": (
                    metrics["height"]["mean"] / reference["height"]["mean"]
                ),
                "width_ratio_to_Minkowski": (
                    metrics["width"]["mean"] / reference["width"]["mean"]
                ),
                "interval_TV_change_bootstrap_95": bootstrap_interval_tv_change(
                    row,
                    baseline,
                    reference["interval_histogram"],
                    size,
                    SEED + 810000000 + 1009 * len(comparisons) + 9176 * rows.index(row),
                ),
            }
        row["Minkowski_comparison"] = comparisons

        midpoint_change = {}
        for key, summary in row["local_midpoint_dimension"].items():
            baseline_summary = baseline["local_midpoint_dimension"][key]
            midpoint_change[key] = (
                None
                if summary is None or baseline_summary is None
                else summary["mean"] - baseline_summary["mean"]
            )
        row["midpoint_dimension_change_from_TP"] = midpoint_change


def verdict(rows, references):
    baseline = next(row for row in rows if row["name"] == "scalar_TP")
    nontrivial = [row for row in rows if row["name"] != "scalar_TP"]
    noise = references["interval_profile_split_noise"]

    geometry_effects = []
    repair_candidates = []
    for row in nontrivial:
        shifts = {
            size: row["Minkowski_comparison"][size]["interval_TV_change_from_TP"]
            for size in map(str, OBSERVATION_SIZES)
        }
        intervals = {
            size: row["Minkowski_comparison"][size][
                "interval_TV_change_bootstrap_95"
            ]
            for size in shifts
        }
        if any(
            (
                intervals[size]["lower_95"] > 0
                or intervals[size]["upper_95"] < 0
            )
            and abs(shifts[size]) > noise[size]
            for size in shifts
        ):
            geometry_effects.append(row["name"])
        if all(intervals[size]["upper_95"] < -noise[size] for size in shifts):
            repair_candidates.append(row["name"])

    state_pair = {
        row["name"]: row
        for row in rows
        if row["name"]
        in ("Haar_moderate_assortative", "biased_moderate_assortative")
    }
    state_interval_shifts = {}
    if len(state_pair) == 2:
        for size in map(str, OBSERVATION_SIZES):
            state_interval_shifts[size] = (
                state_pair["biased_moderate_assortative"]["Minkowski_comparison"][size][
                    "interval_TV_to_Minkowski"
                ]
                - state_pair["Haar_moderate_assortative"]["Minkowski_comparison"][size][
                    "interval_TV_to_Minkowski"
                ]
            )

    maximum_tuning_error = max(
        abs(row["tuning_verification_ordering_fraction"] - TARGET_ORDERING)
        for row in rows
    )
    return {
        "ordering_match_maximum_error": maximum_tuning_error,
        "intrinsic_geometry_effect_above_Minkowski_split_noise": geometry_effects,
        "repair_candidates_improving_both_scales_above_noise": repair_candidates,
        "Haar_to_biased_state_interval_TV_shift": state_interval_shifts,
        "baseline_fine_Myrheim_Meyer_dimension": baseline[
            "fine_Myrheim_Meyer_dimension"
        ]["mean"],
        "interpretation": (
            "A repair candidate must improve the interval profile at both "
            "observation sizes by more than the independent Minkowski split "
            "noise. Geometry effects that fail this test are real shape "
            "changes at fixed ordering density, but not evidence of "
            "manifoldlikeness improvement."
        ),
    }


def write_report(result):
    rows = result["configurations"]
    lines = [
        "# D41 typed-endpoint intrinsic geometry gate",
        "",
        "## Verdict",
        "",
        result["verdict_text"],
        "",
        "Every observable below forgets the durable type labels. Each model was",
        "retuned to the same four-dimensional Myrheim--Meyer ordering fraction,",
        "so the comparison tests causal shape rather than raw relation density.",
        "",
        "## Matched-order geometry comparison",
        "",
        "| model | p0 | p_same | p_diff | fine d_MM | interval TV m=40 | delta vs TP (95% CI) | interval TV m=80 | delta vs TP (95% CI) |",
        "|---|---:|---:|---:|---:|---:|---:|---:|---:|",
    ]
    for row in rows:
        c40 = row["Minkowski_comparison"]["40"]
        c80 = row["Minkowski_comparison"]["80"]
        b40 = c40["interval_TV_change_bootstrap_95"]
        b80 = c80["interval_TV_change_bootstrap_95"]
        lines.append(
            f"| {row['name']} | {row['tuned_base_probability']:.6f} | "
            f"{row['p_same']:.6f} | {row['p_different']:.6f} | "
            f"{row['fine_Myrheim_Meyer_dimension']['mean']:.3f} | "
            f"{c40['interval_TV_to_Minkowski']:.4f} | "
            f"{c40['interval_TV_change_from_TP']:+.4f} "
            f"[{b40['lower_95']:+.4f},{b40['upper_95']:+.4f}] | "
            f"{c80['interval_TV_to_Minkowski']:.4f} | "
            f"{c80['interval_TV_change_from_TP']:+.4f} "
            f"[{b80['lower_95']:+.4f},{b80['upper_95']:+.4f}] |"
        )

    lines.extend(
        [
            "",
            "Independent Minkowski split-reference interval-TV noise:",
            "",
            f"- m=40: `{result['Minkowski_references']['interval_profile_split_noise']['40']:.5f}`",
            f"- m=80: `{result['Minkowski_references']['interval_profile_split_noise']['80']:.5f}`",
            "",
            "## Midpoint scaling",
            "",
            "The estimator is evaluated only on intrinsic causal intervals and",
            "stratified by inclusive interval cardinality. Direct four-dimensional",
            "Minkowski intervals calibrate its finite-size bias:",
            "",
        ]
    )
    for size, summary in result["Minkowski_references"]["midpoint_dimension"].items():
        lines.append(
            f"- N={size}: mean `{summary['mean']:.3f}` +/- "
            f"`{summary['standard_error']:.3f}` (standard error)"
        )

    lines.extend(
        [
            "",
            "| model | d_mid 16-31 | d_mid 32-63 | d_mid 64-127 |",
            "|---|---:|---:|---:|",
        ]
    )
    for row in rows:
        cells = []
        for key in ("16-31", "32-63", "64-127"):
            summary = row["local_midpoint_dimension"][key]
            cells.append("n/a" if summary is None else f"{summary['mean']:.3f}")
        lines.append(f"| {row['name']} | " + " | ".join(cells) + " |")

    lines.extend(
        [
            "",
            "## Scope",
            "",
            "- The D41 law remains exactly normalized, Bell-local and DGC by its",
            "  existing theorem; this gate samples that law rather than retesting",
            "  its finite algebra.",
            "- The tuned p0(N) values define a finite RG-family diagnostic, not a",
            "  proved projectively consistent continuum law.",
            "- A type-sensitive change in an unmarked observable is genuine diagonal",
            "  state/decorated backreaction, but only a robust move toward the",
            "  Minkowski reference counts as a manifoldlikeness improvement.",
            "- Identifying D41 endpoint types with the conserved incidence/provenance",
            "  archive remains conditional on the previously named bridge.",
            "",
            "## Reproduction",
            "",
            "```text",
            "python working/support_typed_endpoint_geometry_observables_gate.py",
            "```",
        ]
    )
    (HERE / "support_typed_endpoint_geometry_observables_gate_result.md").write_text(
        "\n".join(lines) + "\n", encoding="utf-8"
    )


def main():
    references = minkowski_references(SEED + 900000001)
    rows = []
    for index, configuration in enumerate(CONFIGURATIONS):
        print(f"running {configuration['name']}...", flush=True)
        rows.append(
            run_configuration(configuration, SEED + index * 100000000)
        )
    add_comparisons(rows, references)
    classification = verdict(rows, references)

    repair_candidates = classification[
        "repair_candidates_improving_both_scales_above_noise"
    ]
    effects = classification[
        "intrinsic_geometry_effect_above_Minkowski_split_noise"
    ]
    if repair_candidates:
        verdict_text = (
            "A D41 endpoint-type kernel produced a prespecified two-scale "
            "interval-profile repair candidate. It requires held-out validation "
            "before promotion."
        )
    elif effects:
        verdict_text = (
            "D41 endpoint types measurably change intrinsic causal shape at fixed "
            "ordering fraction, but none repairs the Minkowski interval profile "
            "at both tested scales above the reference-noise gate."
        )
    else:
        verdict_text = (
            "Within this finite screen, D41 endpoint types do not change the "
            "intrinsic interval profile above the reference-noise gate once the "
            "ordering fraction is matched."
        )

    result = {
        "experiment": "D41 symmetric endpoint-kernel intrinsic geometry observables",
        "question": (
            "Do durable endpoint types change unmarked causal geometry at fixed "
            "relation density, and do they repair the known transitive-percolation "
            "interval-locality defect?"
        ),
        "configuration": {
            "fine_size": FINE_SIZE,
            "observation_sizes": OBSERVATION_SIZES,
            "target_dimension": TARGET_DIMENSION,
            "target_ordering_fraction": TARGET_ORDERING,
            "tuning_trials": TUNING_TRIALS,
            "final_trials": FINAL_TRIALS,
            "thinnings_per_trial": THINNINGS_PER_TRIAL,
            "bootstrap_replicates": BOOTSTRAP_REPLICATES,
            "Minkowski_trials": MINKOWSKI_TRIALS,
            "seed": SEED,
        },
        "Minkowski_references": references,
        "configurations": rows,
        "classification": classification,
        "verdict_text": verdict_text,
    }

    if classification["ordering_match_maximum_error"] > 0.02:
        raise AssertionError(
            "ordering-fraction matching failed: "
            f"{classification['ordering_match_maximum_error']}"
        )
    for row in rows:
        if abs(row["pair_mean_probability_check"] - row["tuned_base_probability"]) > 1e-12:
            raise AssertionError(f"pair-mean parameterization failed for {row['name']}")

    output = HERE / "support_typed_endpoint_geometry_observables_gate.json"
    output.write_text(json.dumps(result, indent=2), encoding="utf-8")
    write_report(result)

    print("=== D41 typed-endpoint intrinsic geometry gate ===")
    print(verdict_text)
    print(
        "maximum ordering-match error: "
        f"{classification['ordering_match_maximum_error']:.5f}"
    )
    print("geometry effects above noise: " + repr(effects))
    print("two-scale repair candidates: " + repr(repair_candidates))


if __name__ == "__main__":
    main()
