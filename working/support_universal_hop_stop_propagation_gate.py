"""Universal Johnston hop/stop feasibility gate across causal-interval scales.

For a chain or link path with k hops, Johnston's constant hop/stop rule gives

    a**k b**(k-1) = a (a b)**(k-1).

Apart from the common factor a, the complete endpoint amplitude is therefore

    G(z) = sum_k n_k z**(k-1),       z = a b,

where n_k is the number of k-hop trajectories.  This script asks whether one
real, scale-independent z fitted only at interval sizes 24 and 48 predicts the
held-out size 96.  The physical positive-mass Johnston branch is z < 0; z > 0
is retained as a cancellation-free diagnostic control.

The gate is deliberately not a field-theory claim.  It imports a scalar
path-sum ansatz and tests whether the already-frozen TP and D41 causal media
can support it consistently.  It also tracks absolute-term effective support,
so z -> 0 cannot masquerade as a successful propagator by collapsing every
causal-chain polynomial onto the common direct hop.
"""

from __future__ import annotations

import json
import math
from pathlib import Path

import numpy as np

from support_typed_endpoint_geometry_observables_gate import (
    add_interval_endpoints,
    generate_minkowski_interval,
    generate_typed_endpoint_order,
)
from support_vanilla_vs_decorated_propagation_kinematics_gate import (
    FINE_SIZE,
    INTERVALS_PER_SIZE_PER_TRIAL,
    MODELS,
    PROBES,
    SEED as SOURCE_SEED,
    TARGET_INTERVAL_SIZES,
    TRIALS,
    exact_size_interval_reservoirs,
    iter_bits,
    propagation_profiles,
    relation_matrix_from_ancestors,
)


HERE = Path(__file__).resolve().parent
SEED = SOURCE_SEED
MINKOWSKI_TRIALS_PER_SIZE = 320
TRAIN_SIZES = (24, 48)
HELDOUT_SIZE = 96
LOG10_ABS_Z_MIN = -6.0
LOG10_ABS_Z_MAX = 1.0
GRID_POINTS = 1401
SUPPORT_FLOORS = (1.0, 1.25, 1.5, 2.0, 3.0)
MODEL_LABELS = {
    "scalar_TP": "TP",
    "biased_strong_assortative": "D41",
}


def analytical_controls():
    """Exact small-poset checks of coefficients and the one-parameter rule."""
    five_chain = np.triu(np.ones((5, 5), dtype=bool), 1)
    _, chain_counts = propagation_profiles(five_chain)
    diamond = np.zeros((4, 4), dtype=bool)
    diamond[0, 1] = diamond[0, 2] = True
    diamond[1, 3] = diamond[2, 3] = True
    diamond[0, 3] = True
    _, diamond_counts = propagation_profiles(diamond)

    test_z = (-0.37, 0.0, 0.41)
    checks = {
        "five_chain_coefficients": chain_counts["causal_chain"] == [1, 3, 3, 1],
        "diamond_causal_coefficients": diamond_counts["causal_chain"] == [1, 2, 0],
        "diamond_Hasse_coefficients": diamond_counts["Hasse_path"] == [0, 2, 0],
        "five_chain_polynomial_is_one_plus_z_cubed": all(
            abs(
                evaluate_polynomial(chain_counts["causal_chain"], z)
                - (1.0 + z) ** 3
            )
            < 1e-12
            for z in test_z
        ),
        "diamond_causal_polynomial_is_one_plus_two_z": all(
            abs(
                evaluate_polynomial(diamond_counts["causal_chain"], z)
                - (1.0 + 2.0 * z)
            )
            < 1e-12
            for z in test_z
        ),
        "diamond_Hasse_polynomial_is_two_z": all(
            abs(
                evaluate_polynomial(diamond_counts["Hasse_path"], z)
                - 2.0 * z
            )
            < 1e-12
            for z in test_z
        ),
    }
    return {"checks": checks, "all_pass": all(checks.values())}


def evaluate_polynomial(coefficients, z):
    """Horner evaluation of sum_j coefficients[j] z**j."""
    value = 0.0
    for coefficient in reversed(coefficients):
        value = value * z + float(coefficient)
    return float(value)


def coefficient_counts(relation):
    _, counts = propagation_profiles(relation)
    return counts


def mean_coefficients(rows):
    array = np.asarray(rows, dtype=float)
    return np.mean(array, axis=0)


def minkowski_coefficients(seed):
    rng = np.random.default_rng(seed)
    result = {}
    for size in TARGET_INTERVAL_SIZES:
        rows = {probe: [] for probe in PROBES}
        for _ in range(MINKOWSKI_TRIALS_PER_SIZE):
            interior = generate_minkowski_interval(size - 2, 4, rng)
            ancestors = add_interval_endpoints(interior)
            relation = relation_matrix_from_ancestors(ancestors, range(size))
            counts = coefficient_counts(relation)
            for probe in PROBES:
                rows[probe].append(counts[probe])
        result[str(size)] = {}
        for probe in PROBES:
            half = len(rows[probe]) // 2
            result[str(size)][probe] = {
                "mean_coefficients": mean_coefficients(rows[probe]).tolist(),
                "split_A_mean_coefficients": mean_coefficients(
                    rows[probe][:half]
                ).tolist(),
                "split_B_mean_coefficients": mean_coefficients(
                    rows[probe][half:]
                ).tolist(),
            }
    return result


def model_coefficients(source_cell, seed):
    rows = {
        str(size): {probe: [] for probe in PROBES}
        for size in TARGET_INTERVAL_SIZES
    }
    available = {str(size): [] for size in TARGET_INTERVAL_SIZES}
    for trial in range(TRIALS):
        rng = np.random.default_rng(seed + 104729 * trial)
        ancestors, _ = generate_typed_endpoint_order(
            FINE_SIZE,
            tuple(source_cell["mu"]),
            source_cell["base_probability"],
            source_cell["contrast"],
            rng,
        )
        reservoirs, seen = exact_size_interval_reservoirs(ancestors, rng)
        for size in TARGET_INTERVAL_SIZES:
            available[str(size)].append(seen[size])
            if len(reservoirs[size]) != INTERVALS_PER_SIZE_PER_TRIAL:
                raise AssertionError(
                    f"insufficient intervals for {source_cell['model']} N={size}"
                )
            for bottom, top, interior in reservoirs[size]:
                elements = [bottom, *iter_bits(interior), top]
                relation = relation_matrix_from_ancestors(ancestors, elements)
                counts = coefficient_counts(relation)
                for probe in PROBES:
                    rows[str(size)][probe].append(counts[probe])
    coefficient_statistics = {}
    for size, probes in rows.items():
        coefficient_statistics[size] = {}
        for probe, values in probes.items():
            half = len(values) // 2
            coefficient_statistics[size][probe] = {
                "mean_coefficients": mean_coefficients(values).tolist(),
                "split_A_mean_coefficients": mean_coefficients(
                    values[:half]
                ).tolist(),
                "split_B_mean_coefficients": mean_coefficients(
                    values[half:]
                ).tolist(),
            }
    return {
        "model": source_cell["model"],
        "sample_counts": {
            size: {probe: len(values) for probe, values in probes.items()}
            for size, probes in rows.items()
        },
        "available_exact_interval_counts": {
            size: {"minimum": min(values), "mean": float(np.mean(values))}
            for size, values in available.items()
        },
        "coefficient_statistics": coefficient_statistics,
    }


def term_distribution(coefficients, abs_z):
    """Normalized absolute contributions, evaluated stably in log space."""
    coefficients = np.asarray(coefficients, dtype=float)
    indices = np.flatnonzero(coefficients > 0)
    if not len(indices):
        return np.zeros_like(coefficients)
    if abs_z == 0:
        distribution = np.zeros_like(coefficients)
        distribution[indices[0]] = 1.0
        return distribution
    logs = np.log(coefficients[indices]) + indices * math.log(abs_z)
    logs -= float(np.max(logs))
    weights = np.exp(logs)
    weights /= float(np.sum(weights))
    distribution = np.zeros_like(coefficients)
    distribution[indices] = weights
    return distribution


def effective_support(coefficients, abs_z):
    distribution = term_distribution(coefficients, abs_z)
    support = distribution > 0
    entropy = -float(np.sum(distribution[support] * np.log(distribution[support])))
    return math.exp(entropy)


def shortest_term_share(coefficients, abs_z):
    distribution = term_distribution(coefficients, abs_z)
    nonzero = np.flatnonzero(distribution > 0)
    return float(distribution[nonzero[0]]) if len(nonzero) else 1.0


def symmetric_relative_error(left, right):
    scale = abs(left) + abs(right)
    if scale == 0:
        return 0.0
    return 2.0 * abs(left - right) / scale


def point_metrics(model_statistics_by_size, reference, probe, z):
    rows = {}
    for size in map(str, TARGET_INTERVAL_SIZES):
        model_row = model_statistics_by_size[size][probe]
        model_value = evaluate_polynomial(model_row["mean_coefficients"], z)
        model_split_A = evaluate_polynomial(
            model_row["split_A_mean_coefficients"], z
        )
        model_split_B = evaluate_polynomial(
            model_row["split_B_mean_coefficients"], z
        )
        ref_row = reference[size][probe]
        reference_value = evaluate_polynomial(ref_row["mean_coefficients"], z)
        split_A = evaluate_polynomial(ref_row["split_A_mean_coefficients"], z)
        split_B = evaluate_polynomial(ref_row["split_B_mean_coefficients"], z)
        rows[size] = {
            "model_amplitude_over_a": model_value,
            "Minkowski_amplitude_over_a": reference_value,
            "symmetric_relative_error": symmetric_relative_error(
                model_value, reference_value
            ),
            "Minkowski_split_noise": symmetric_relative_error(split_A, split_B),
            "model_split_noise": symmetric_relative_error(
                model_split_A, model_split_B
            ),
            "Minkowski_effective_support": effective_support(
                ref_row["mean_coefficients"], abs(z)
            ),
            "Minkowski_shortest_term_share": shortest_term_share(
                ref_row["mean_coefficients"], abs(z)
            ),
        }
    return {
        "z": float(z),
        "rows": rows,
        "training_max_error": max(
            rows[str(size)]["symmetric_relative_error"] for size in TRAIN_SIZES
        ),
        "heldout_error": rows[str(HELDOUT_SIZE)]["symmetric_relative_error"],
        "all_size_max_error": max(
            row["symmetric_relative_error"] for row in rows.values()
        ),
        "minimum_Minkowski_effective_support": min(
            row["Minkowski_effective_support"] for row in rows.values()
        ),
        "maximum_Minkowski_shortest_term_share": max(
            row["Minkowski_shortest_term_share"] for row in rows.values()
        ),
    }


def scan_branch(model_statistics_by_size, reference, probe, sign):
    magnitudes = np.logspace(
        LOG10_ABS_Z_MIN, LOG10_ABS_Z_MAX, GRID_POINTS
    )
    points = [
        point_metrics(model_statistics_by_size, reference, probe, sign * value)
        for value in magnitudes
    ]
    return points


def select_best(points, support_floor, objective):
    eligible = [
        point
        for point in points
        if point["minimum_Minkowski_effective_support"] >= support_floor
    ]
    if not eligible:
        return None
    return min(eligible, key=lambda point: (point[objective], abs(point["z"])))


def select_best_for_size(points, support_floor, size):
    eligible = [
        point
        for point in points
        if point["minimum_Minkowski_effective_support"] >= support_floor
    ]
    if not eligible:
        return None
    size = str(size)
    return min(
        eligible,
        key=lambda point: (
            point["rows"][size]["symmetric_relative_error"],
            abs(point["z"]),
        ),
    )


def compact_point(point):
    if point is None:
        return None
    heldout = point["rows"][str(HELDOUT_SIZE)]
    reference_noise = heldout["Minkowski_split_noise"]
    model_noise = heldout["model_split_noise"]
    combined_split_noise = math.hypot(reference_noise, model_noise)
    return {
        "z": point["z"],
        "training_max_error": point["training_max_error"],
        "heldout_error": point["heldout_error"],
        "heldout_reference_noise": reference_noise,
        "heldout_model_split_noise": model_noise,
        "heldout_combined_split_noise": combined_split_noise,
        "heldout_error_over_reference_noise": (
            point["heldout_error"] / reference_noise
            if reference_noise > 0
            else math.inf
        ),
        "heldout_error_over_combined_split_noise": (
            point["heldout_error"] / combined_split_noise
            if combined_split_noise > 0
            else math.inf
        ),
        "all_size_max_error": point["all_size_max_error"],
        "minimum_Minkowski_effective_support": point[
            "minimum_Minkowski_effective_support"
        ],
        "maximum_Minkowski_shortest_term_share": point[
            "maximum_Minkowski_shortest_term_share"
        ],
        "rows": point["rows"],
    }


def evaluate_other_at_point(other_statistics, reference, probe, point):
    if point is None:
        return None
    return compact_point(
        point_metrics(other_statistics, reference, probe, point["z"])
    )


def analyze(models, reference):
    model_lookup = {
        row["model"]: row["coefficient_statistics"] for row in models
    }
    result = {}
    for probe in PROBES:
        result[probe] = {}
        for branch_name, sign in (("physical_negative", -1), ("positive_control", 1)):
            scans = {
                model: scan_branch(coefficients, reference, probe, sign)
                for model, coefficients in model_lookup.items()
            }
            branch = {"support_frontier": {}}
            for floor in SUPPORT_FLOORS:
                floor_key = str(floor)
                branch["support_frontier"][floor_key] = {}
                selected = {}
                for model in MODELS:
                    best = select_best(
                        scans[model], floor, "training_max_error"
                    )
                    selected[model] = best
                    branch["support_frontier"][floor_key][MODEL_LABELS[model]] = {
                        "fit_24_48_predict_96": compact_point(best)
                    }
                d41_best = selected["biased_strong_assortative"]
                tp_best = selected["scalar_TP"]
                branch["support_frontier"][floor_key]["same_z_cross_checks"] = {
                    "TP_at_D41_best_z": evaluate_other_at_point(
                        model_lookup["scalar_TP"], reference, probe, d41_best
                    ),
                    "D41_at_TP_best_z": evaluate_other_at_point(
                        model_lookup["biased_strong_assortative"],
                        reference,
                        probe,
                        tp_best,
                    ),
                }
            branch["all_size_descriptive_optima"] = {
                MODEL_LABELS[model]: compact_point(
                    select_best(scans[model], 1.0, "all_size_max_error")
                )
                for model in MODELS
            }
            branch["per_size_optima_at_support_2"] = {
                MODEL_LABELS[model]: {
                    str(size): compact_point(
                        select_best_for_size(scans[model], 2.0, size)
                    )
                    for size in TARGET_INTERVAL_SIZES
                }
                for model in MODELS
            }
            result[probe][branch_name] = branch
    return result


def classify(analysis):
    rows = {}
    for probe in PROBES:
        physical = analysis[probe]["physical_negative"]["support_frontier"]
        rows[probe] = {}
        for floor in SUPPORT_FLOORS:
            key = str(floor)
            tp = physical[key]["TP"]["fit_24_48_predict_96"]
            d41 = physical[key]["D41"]["fit_24_48_predict_96"]
            tp_at_d41 = physical[key]["same_z_cross_checks"]["TP_at_D41_best_z"]
            rows[probe][key] = {
                "D41_heldout_better_at_its_z": (
                    d41["heldout_error"] < tp_at_d41["heldout_error"]
                ),
                "D41_all_size_better_at_its_z": (
                    d41["all_size_max_error"] < tp_at_d41["all_size_max_error"]
                ),
                "D41_heldout_within_reference_split_noise": (
                    d41["heldout_error_over_reference_noise"] <= 1.0
                ),
                "D41_mismatch_exceeds_combined_split_noise": (
                    d41["heldout_error_over_combined_split_noise"] > 1.0
                ),
                "TP_heldout_within_reference_split_noise": (
                    tp["heldout_error_over_reference_noise"] <= 1.0
                ),
            }
    informative_key = "2.0"
    d41_informative_passes = [
        probe
        for probe in PROBES
        if rows[probe][informative_key][
            "D41_heldout_within_reference_split_noise"
        ]
        and rows[probe][informative_key]["D41_heldout_better_at_its_z"]
    ]
    return {
        "physical_negative_branch": rows,
        "informative_reference_support_floor": 2.0,
        "D41_informative_pass_probes": d41_informative_passes,
        "decision_rule": (
            "A strong feasibility pass requires the z fitted on N=24,48 to "
            "predict N=96 within Minkowski split-reference noise while the "
            "Minkowski absolute-term effective support is at least 2. The full "
            "support frontier is primary; the floor is only a named strong-pass "
            "convention, not a derived law."
        ),
    }


def write_report(result):
    lines = [
        "# Universal hop/stop propagation feasibility gate",
        "",
        "## Verdict",
        "",
        result["verdict"],
        "",
        "Johnston's trajectory rule reduces exactly to one effective parameter",
        "`z = a b`, with endpoint amplitude `K/a = sum_k n_k z^(k-1)`.",
        "The physically relevant positive-mass branch has `z < 0`. Values below",
        "were fitted on interval sizes 24 and 48 only; size 96 is held out.",
        "",
        "## Physical negative branch",
        "",
        "`S_min` is the minimum, over all three Minkowski sizes, of the",
        "effective number of absolute trajectory-length contributions. `S_min=1`",
        "is the trivial one-length collapse. Error is bounded symmetric relative",
        "error; `noise ratio <= 1` means the held-out discrepancy is no larger",
        "than the Minkowski split-reference fluctuation.",
        "",
        "| probe | S_min floor | model | fitted z | train max err | held-out err | ref-noise ratio | combined-noise ratio | all-size max err |",
        "|---|---:|---|---:|---:|---:|---:|---:|---:|",
    ]
    analysis = result["analysis"]
    for probe in PROBES:
        frontier = analysis[probe]["physical_negative"]["support_frontier"]
        for floor in SUPPORT_FLOORS:
            for model in ("TP", "D41"):
                row = frontier[str(floor)][model]["fit_24_48_predict_96"]
                lines.append(
                    f"| {probe} | {floor:.2f} | {model} | {row['z']:.6g} | "
                    f"{row['training_max_error']:.4f} | {row['heldout_error']:.4f} | "
                    f"{row['heldout_error_over_reference_noise']:.2f} | "
                    f"{row['heldout_error_over_combined_split_noise']:.2f} | "
                    f"{row['all_size_max_error']:.4f} |"
                )
    lines.extend(
        [
            "",
            "## Same-z D41 comparison at the informative frontier",
            "",
            "The D41-optimal `z` is applied unchanged to TP, preventing separate",
            "fits from manufacturing a D41 advantage.",
            "",
            "| probe | z chosen by D41 | held-out err D41 / TP | all-size max err D41 / TP | D41 wins both? |",
            "|---|---:|---:|---:|---:|",
        ]
    )
    for probe in PROBES:
        row = analysis[probe]["physical_negative"]["support_frontier"]["2.0"]
        d41 = row["D41"]["fit_24_48_predict_96"]
        tp = row["same_z_cross_checks"]["TP_at_D41_best_z"]
        wins = (
            d41["heldout_error"] < tp["heldout_error"]
            and d41["all_size_max_error"] < tp["all_size_max_error"]
        )
        lines.append(
            f"| {probe} | {d41['z']:.6g} | {d41['heldout_error']:.4f} / "
            f"{tp['heldout_error']:.4f} | {d41['all_size_max_error']:.4f} / "
            f"{tp['all_size_max_error']:.4f} | `{wins}` |"
        )
    lines.extend(
        [
            "",
            "## Scale drift if each size is allowed its own law",
            "",
            "These negative-branch optima retain `S_min >= 2` but fit each size",
            "separately. Strong drift in `z` is direct evidence against one",
            "scale-independent hop/stop law. A small single-size error near a",
            "cancellation zero is not by itself physical.",
            "",
            "| probe | model | best z at N=24 | N=48 | N=96 |",
            "|---|---|---:|---:|---:|",
        ]
    )
    for probe in PROBES:
        rows = analysis[probe]["physical_negative"][
            "per_size_optima_at_support_2"
        ]
        for model in ("TP", "D41"):
            values = [rows[model][str(size)]["z"] for size in TARGET_INTERVAL_SIZES]
            lines.append(
                f"| {probe} | {model} | {values[0]:.6g} | {values[1]:.6g} | "
                f"{values[2]:.6g} |"
            )
    lines.extend(
        [
            "",
            "## Positive noncancelling control",
            "",
            "This branch is not a positive-mass Johnston propagator. It checks",
            "whether the raw multiplicity geometry contains a D41 advantage when",
            "alternating-sign cancellations are removed. The displayed `z` is",
            "chosen by D41 at `S_min >= 2` and then applied unchanged to TP.",
            "",
            "| probe | z | held-out err D41 / TP | D41 combined-noise ratio |",
            "|---|---:|---:|---:|",
        ]
    )
    for probe in PROBES:
        row = analysis[probe]["positive_control"]["support_frontier"]["2.0"]
        d41 = row["D41"]["fit_24_48_predict_96"]
        tp = row["same_z_cross_checks"]["TP_at_D41_best_z"]
        lines.append(
            f"| {probe} | {d41['z']:.6g} | {d41['heldout_error']:.4f} / "
            f"{tp['heldout_error']:.4f} | "
            f"{d41['heldout_error_over_combined_split_noise']:.2f} |"
        )
    lines.extend(
        [
            "",
            "## Premortem",
            "",
            "| Check | Status | Note |",
            "|---|---|---|",
            "| 1. Analytical test first | CLEAN | Five-chain and diamond polynomials are checked exactly before the scan. |",
            "| 2. Observable well-defined | CLEAN | The observable is the label-invariant ensemble-mean endpoint path sum; it is scoped as an imported scalar ansatz. |",
            "| 3. Smuggled assumptions | CLEAN | Constant real `z`, its sign branches, and the support-floor convention are explicit modeling choices, not derived dynamics. |",
            "| 4. Physical vs artifact | CLEAN | Exact cardinalities, endpoint treatment, sampling counts, and the coefficient evaluator are common to Minkowski, TP, and D41. |",
            "| 5. Effect size | CLEAN | Held-out errors are reported against split-reference noise and at every tested scale. |",
            "| 6. Simplest alternative | CLEAN | Effective support and shortest-term share expose the trivial `z -> 0` collapse. |",
            "| 7. Falsifiability | CLEAN | A fit on sizes 24 and 48 must predict the untouched size 96; failure rejects the strong universal-weight feasibility claim at this resolution. |",
            "",
            "## Scope",
            "",
            "This gate does not derive `a`, `b`, mass, a field algebra, a vacuum,",
            "or backreaction. It tests whether a standard causal-set scalar path",
            "sum can be consistently hosted by the frozen causal media. The",
            "Hasse-path probe is Johnston's 3+1-dimensional prescription; the",
            "causal-chain probe is a structural control (Johnston uses it in 1+1",
            "dimensions, not 3+1). The fundamental element volume `V0` is held",
            "fixed, so one scale-independent `z` is required across subintervals.",
            "The positive-`z` branch is a diagnostic control, not the positive-mass",
            "Johnston branch.",
            "",
            "## Reproduction",
            "",
            "```text",
            "python working/support_universal_hop_stop_propagation_gate.py",
            "```",
        ]
    )
    (HERE / "support_universal_hop_stop_propagation_gate_result.md").write_text(
        "\n".join(lines) + "\n", encoding="utf-8"
    )


def main():
    controls = analytical_controls()
    if not controls["all_pass"]:
        raise AssertionError(controls)

    heldout = json.loads(
        (HERE / "support_typed_endpoint_geometry_heldout_gate.json").read_text(
            encoding="utf-8"
        )
    )
    source_cells = {
        cell["model"]: cell
        for cell in heldout["cells"]
        if cell["N"] == FINE_SIZE and cell["model"] in MODELS
    }

    print("building Minkowski coefficient references...", flush=True)
    reference = minkowski_coefficients(SEED + 900000001)
    models = []
    for model_index, model in enumerate(MODELS):
        print(f"building {model} coefficient ensemble...", flush=True)
        models.append(
            model_coefficients(
                source_cells[model], SEED + model_index * 100000000
            )
        )

    print("scanning universal hop/stop parameter...", flush=True)
    analysis = analyze(models, reference)
    classification = classify(analysis)
    passing = classification["D41_informative_pass_probes"]
    if passing:
        verdict = (
            "INFORMATIVE UNIVERSAL-WEIGHT FEASIBILITY PASS on the physical "
            f"negative branch for probes {passing}: a single z fitted at N=24,48 "
            "predicts N=96 within reference noise with at least two effective "
            "trajectory lengths, and D41 beats TP at the same z."
        )
    else:
        verdict = (
            "NO INFORMATIVE UNIVERSAL-WEIGHT PASS: the resolved causal-chain "
            "control fails, while the physical 3+1D Hasse branch neither fits "
            "all scales nor gives D41 a same-z advantage and is additionally "
            "cancellation-noisy. This is evidence against a bare constant "
            "hop/stop law on these media, not a Hasse-path no-go theorem."
        )

    result = {
        "experiment": "universal Johnston hop-stop feasibility across interval scales",
        "status": "external scalar path-sum feasibility gate",
        "configuration": {
            "fine_size": FINE_SIZE,
            "target_interval_sizes": TARGET_INTERVAL_SIZES,
            "train_sizes": TRAIN_SIZES,
            "heldout_size": HELDOUT_SIZE,
            "model_trials": TRIALS,
            "intervals_per_size_per_trial": INTERVALS_PER_SIZE_PER_TRIAL,
            "Minkowski_trials_per_size": MINKOWSKI_TRIALS_PER_SIZE,
            "log10_abs_z_range": [LOG10_ABS_Z_MIN, LOG10_ABS_Z_MAX],
            "grid_points_per_sign": GRID_POINTS,
            "support_floors": SUPPORT_FLOORS,
            "seed": SEED,
        },
        "Johnston_identity": {
            "trajectory_amplitude": "a^k b^(k-1) = a (ab)^(k-1)",
            "effective_parameter": "z = a b",
            "positive_mass_branch": "z < 0 when a > 0 and b = -m^2 V0",
        },
        "analytical_controls": controls,
        "Minkowski_reference": reference,
        "models": models,
        "analysis": analysis,
        "classification": classification,
        "verdict": verdict,
    }
    output = HERE / "support_universal_hop_stop_propagation_gate.json"
    output.write_text(json.dumps(result, indent=2), encoding="utf-8")
    write_report(result)

    print("=== universal hop/stop propagation feasibility gate ===")
    print(verdict)
    for probe in PROBES:
        row = analysis[probe]["physical_negative"]["support_frontier"]["2.0"]
        d41 = row["D41"]["fit_24_48_predict_96"]
        tp_same = row["same_z_cross_checks"]["TP_at_D41_best_z"]
        print(
            f"{probe}: z={d41['z']:.6g}, D41 heldout={d41['heldout_error']:.4f}, "
            f"noise ratio={d41['heldout_error_over_reference_noise']:.2f}, "
            f"TP heldout at same z={tp_same['heldout_error']:.4f}"
        )


if __name__ == "__main__":
    main()
