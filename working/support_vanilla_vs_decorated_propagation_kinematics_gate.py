"""Parameter-free propagation-kinematics comparison on causal intervals.

For an inclusive causal interval [x,y], let C be its strict causal matrix and
L its Hasse-link matrix.  The coefficients

    c_k=(C^k)_{xy},   ell_k=(L^k)_{xy}

count causal chains and link paths with exactly k hops.  Any constant
hop/stop path sum is an evaluation of one of these finite polynomials.  We
compare the complete normalized coefficient profiles without choosing a hop
amplitude, mass, phase or field equation.

This is an external order-only diagnostic applied identically to Minkowski,
vanilla TP and D41 orders.  It is not claimed to be a derived physical
propagator of the decorated theory.
"""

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
    ordering_fraction,
)


HERE = Path(__file__).resolve().parent
SEED = 20300901
FINE_SIZE = 4096
TARGET_INTERVAL_SIZES = (24, 48, 96)
MODELS = ("scalar_TP", "biased_strong_assortative")
TRIALS = 20
INTERVALS_PER_SIZE_PER_TRIAL = 18
MINKOWSKI_TRIALS_PER_SIZE = 320
BOOTSTRAP_REPLICATES = 5000
ORDERING_MATCH_TOLERANCE = 0.005
PROBES = ("causal_chain", "Hasse_path")
METRICS = ("TV", "Jensen_Shannon", "Wasserstein_1_normalized")


def relation_matrix_from_ancestors(ancestors, elements):
    """Strict causal matrix in the inherited topological order."""
    elements = tuple(sorted(int(value) for value in elements))
    relation = np.zeros((len(elements), len(elements)), dtype=bool)
    for top_index, old_top in enumerate(elements):
        old_past = ancestors[old_top]
        for bottom_index, old_bottom in enumerate(elements[:top_index]):
            relation[bottom_index, top_index] = bool(old_past & (1 << old_bottom))
    return relation


def link_matrix(relation):
    """Transitive reduction of a strict finite poset relation matrix."""
    two_step = (
        relation.astype(np.int16) @ relation.astype(np.int16)
    ) > 0
    return relation & ~two_step


def path_count_profile(adjacency):
    """Normalized coefficients (A^k)[0,-1], k=1,...,n-1."""
    size = adjacency.shape[0]
    outgoing = [np.flatnonzero(adjacency[index]).tolist() for index in range(size)]
    vector = [0] * size
    vector[0] = 1
    coefficients = []
    for _ in range(1, size):
        updated = [0] * size
        for source, value in enumerate(vector):
            if not value:
                continue
            for target in outgoing[source]:
                updated[target] += value
        vector = updated
        coefficients.append(vector[-1])
    total = sum(coefficients)
    if total == 0:
        return np.zeros(size - 1, dtype=float), coefficients
    profile = np.asarray([float(value / total) for value in coefficients])
    return profile, coefficients


def propagation_profiles(relation):
    causal_profile, causal_counts = path_count_profile(relation)
    hasse_profile, hasse_counts = path_count_profile(link_matrix(relation))
    return {
        "causal_chain": causal_profile,
        "Hasse_path": hasse_profile,
    }, {
        "causal_chain": causal_counts,
        "Hasse_path": hasse_counts,
    }


def metric_values(first, second):
    first = np.asarray(first, dtype=float)
    second = np.asarray(second, dtype=float)
    tv = 0.5 * float(np.sum(np.abs(first - second)))
    midpoint = 0.5 * (first + second)

    def relative_entropy(left, right):
        support = left > 0
        return float(np.sum(left[support] * np.log(left[support] / right[support])))

    js = math.sqrt(
        max(
            0.0,
            0.5
            * (
                relative_entropy(first, midpoint)
                + relative_entropy(second, midpoint)
            ),
        )
    )
    wasserstein = (
        float(
            np.sum(np.abs(np.cumsum(first)[:-1] - np.cumsum(second)[:-1]))
            / (len(first) - 1)
        )
        if len(first) > 1
        else 0.0
    )
    return {
        "TV": tv,
        "Jensen_Shannon": js,
        "Wasserstein_1_normalized": wasserstein,
    }


def profile_moments(profile):
    profile = np.asarray(profile, dtype=float)
    hops = np.arange(1, len(profile) + 1, dtype=float)
    mean = float(np.dot(profile, hops))
    variance = float(np.dot(profile, (hops - mean) ** 2))
    support = profile > 0
    entropy = float(-np.sum(profile[support] * np.log(profile[support])))
    return {"mean_hops": mean, "variance_hops": variance, "entropy": entropy}


def analytical_controls():
    chain_size = 5
    chain_relation = np.triu(np.ones((chain_size, chain_size), dtype=bool), 1)
    chain_profiles, chain_counts = propagation_profiles(chain_relation)
    expected_causal = [1, 3, 3, 1]
    expected_hasse = [0, 0, 0, 1]

    diamond = np.zeros((4, 4), dtype=bool)
    diamond[0, 1] = diamond[0, 2] = True
    diamond[1, 3] = diamond[2, 3] = True
    diamond[0, 3] = True
    _, diamond_counts = propagation_profiles(diamond)
    expected_diamond_causal = [1, 2, 0]
    expected_diamond_hasse = [0, 2, 0]

    checks = {
        "five_chain_causal_coefficients_are_binomial": chain_counts["causal_chain"] == expected_causal,
        "five_chain_Hasse_polynomial_has_one_maximal_path": chain_counts["Hasse_path"] == expected_hasse,
        "diamond_causal_polynomial_counts_direct_and_two_hop_chains": diamond_counts["causal_chain"] == expected_diamond_causal,
        "diamond_Hasse_polynomial_removes_the_transitive_edge": diamond_counts["Hasse_path"] == expected_diamond_hasse,
        "all_control_profiles_normalize": all(
            abs(float(np.sum(profile)) - 1.0) < 1e-15
            for profile in chain_profiles.values()
        ),
    }
    return {
        "checks": checks,
        "five_chain": {
            "causal_chain_coefficients": chain_counts["causal_chain"],
            "Hasse_path_coefficients": chain_counts["Hasse_path"],
        },
        "diamond": {
            "causal_chain_coefficients": diamond_counts["causal_chain"],
            "Hasse_path_coefficients": diamond_counts["Hasse_path"],
        },
        "all_pass": all(checks.values()),
    }


def minkowski_references(seed):
    rng = np.random.default_rng(seed)
    result = {}
    for size in TARGET_INTERVAL_SIZES:
        profiles = {probe: [] for probe in PROBES}
        for _ in range(MINKOWSKI_TRIALS_PER_SIZE):
            interior = generate_minkowski_interval(size - 2, 4, rng)
            ancestors = add_interval_endpoints(interior)
            relation = relation_matrix_from_ancestors(ancestors, range(size))
            row_profiles, _ = propagation_profiles(relation)
            for probe in PROBES:
                profiles[probe].append(row_profiles[probe])
        result[str(size)] = {}
        for probe in PROBES:
            array = np.asarray(profiles[probe], dtype=float)
            half = len(array) // 2
            mean = np.mean(array, axis=0)
            result[str(size)][probe] = {
                "profile": mean.tolist(),
                "moments": profile_moments(mean),
                "split_reference_distances": metric_values(
                    np.mean(array[:half], axis=0),
                    np.mean(array[half:], axis=0),
                ),
            }
    return result


def exact_size_interval_reservoirs(ancestors, rng):
    descendants = descendants_from_ancestors(ancestors)
    reservoirs = {size: [] for size in TARGET_INTERVAL_SIZES}
    seen = {size: 0 for size in TARGET_INTERVAL_SIZES}
    targets = set(TARGET_INTERVAL_SIZES)
    for top, past in enumerate(ancestors):
        for bottom in iter_bits(past):
            interior = descendants[bottom] & ancestors[top]
            size = interior.bit_count() + 2
            if size not in targets:
                continue
            seen[size] += 1
            item = (bottom, top, interior)
            reservoir = reservoirs[size]
            if len(reservoir) < INTERVALS_PER_SIZE_PER_TRIAL:
                reservoir.append(item)
            else:
                replacement = int(rng.integers(0, seen[size]))
                if replacement < INTERVALS_PER_SIZE_PER_TRIAL:
                    reservoir[replacement] = item
    return reservoirs, seen


def run_model(source_cell, seed):
    fine_ordering = []
    trial_profiles = {
        str(size): {probe: [] for probe in PROBES}
        for size in TARGET_INTERVAL_SIZES
    }
    available_counts = {str(size): [] for size in TARGET_INTERVAL_SIZES}
    for trial in range(TRIALS):
        rng = np.random.default_rng(seed + 104729 * trial)
        ancestors, _ = generate_typed_endpoint_order(
            FINE_SIZE,
            tuple(source_cell["mu"]),
            source_cell["base_probability"],
            source_cell["contrast"],
            rng,
        )
        fine_ordering.append(ordering_fraction(ancestors))
        reservoirs, seen = exact_size_interval_reservoirs(ancestors, rng)
        for size in TARGET_INTERVAL_SIZES:
            available_counts[str(size)].append(seen[size])
            per_probe = {probe: [] for probe in PROBES}
            for bottom, top, interior in reservoirs[size]:
                elements = [bottom, *iter_bits(interior), top]
                relation = relation_matrix_from_ancestors(ancestors, elements)
                profiles, _ = propagation_profiles(relation)
                for probe in PROBES:
                    per_probe[probe].append(profiles[probe])
            if not all(per_probe[probe] for probe in PROBES):
                raise AssertionError(
                    f"missing exact-size intervals: {source_cell['model']} {size}"
                )
            for probe in PROBES:
                trial_profiles[str(size)][probe].append(
                    np.mean(np.asarray(per_probe[probe]), axis=0).tolist()
                )
    return {
        "model": source_cell["model"],
        "mu": source_cell["mu"],
        "contrast": source_cell["contrast"],
        "base_probability": source_cell["base_probability"],
        "fine_ordering_fraction_mean": float(np.mean(fine_ordering)),
        "fine_ordering_fraction_standard_error": float(
            np.std(fine_ordering, ddof=1) / math.sqrt(len(fine_ordering))
        ),
        "available_exact_interval_counts": {
            size: {
                "minimum": int(min(values)),
                "mean": float(np.mean(values)),
            }
            for size, values in available_counts.items()
        },
        "trial_profiles": trial_profiles,
        "aggregate_profiles": {
            size: {
                probe: np.mean(np.asarray(profiles), axis=0).tolist()
                for probe, profiles in row.items()
            }
            for size, row in trial_profiles.items()
        },
    }


def bootstrap_delta(candidate, baseline, reference, size, probe, seed):
    candidate_trials = np.asarray(
        candidate["trial_profiles"][size][probe], dtype=float
    )
    baseline_trials = np.asarray(
        baseline["trial_profiles"][size][probe], dtype=float
    )
    reference = np.asarray(reference, dtype=float)
    rng = np.random.default_rng(seed)
    samples = {metric: np.empty(BOOTSTRAP_REPLICATES) for metric in METRICS}
    for replicate in range(BOOTSTRAP_REPLICATES):
        candidate_mean = np.mean(
            candidate_trials[
                rng.integers(0, len(candidate_trials), size=len(candidate_trials))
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


def comparisons(models, references):
    baseline = next(row for row in models if row["model"] == "scalar_TP")
    candidate = next(
        row for row in models if row["model"] == "biased_strong_assortative"
    )
    rows = {}
    for size in map(str, TARGET_INTERVAL_SIZES):
        rows[size] = {}
        for probe in PROBES:
            reference = np.asarray(references[size][probe]["profile"], dtype=float)
            baseline_profile = np.asarray(
                baseline["aggregate_profiles"][size][probe], dtype=float
            )
            candidate_profile = np.asarray(
                candidate["aggregate_profiles"][size][probe], dtype=float
            )
            baseline_metrics = metric_values(baseline_profile, reference)
            candidate_metrics = metric_values(candidate_profile, reference)
            rows[size][probe] = {
                "TP_distances": baseline_metrics,
                "D41_distances": candidate_metrics,
                "D41_minus_TP": {
                    metric: candidate_metrics[metric] - baseline_metrics[metric]
                    for metric in METRICS
                },
                "bootstrap_95": bootstrap_delta(
                    candidate,
                    baseline,
                    reference,
                    size,
                    probe,
                    SEED + 37 * int(size) + 1009 * PROBES.index(probe),
                ),
                "TP_moments": profile_moments(baseline_profile),
                "D41_moments": profile_moments(candidate_profile),
                "Minkowski_moments": references[size][probe]["moments"],
                "D41_vs_TP_profile_distances": metric_values(
                    candidate_profile, baseline_profile
                ),
            }
    return {
        "ordering_fraction_difference_D41_minus_TP": (
            candidate["fine_ordering_fraction_mean"]
            - baseline["fine_ordering_fraction_mean"]
        ),
        "rows": rows,
    }


def classify(comparison):
    ordering_match = (
        abs(comparison["ordering_fraction_difference_D41_minus_TP"])
        <= ORDERING_MATCH_TOLERANCE
    )
    results = {}
    for probe in PROBES:
        improved_sizes = []
        worsened_sizes = []
        changed_sizes = []
        for size in map(str, TARGET_INTERVAL_SIZES):
            row = comparison["rows"][size][probe]
            tv_interval = row["bootstrap_95"]["TV"]
            if all(row["D41_minus_TP"][metric] < 0 for metric in METRICS):
                improved_sizes.append(size)
            if all(row["D41_minus_TP"][metric] > 0 for metric in METRICS):
                worsened_sizes.append(size)
            if tv_interval["upper_95"] < 0 or tv_interval["lower_95"] > 0:
                changed_sizes.append(size)
        results[probe] = {
            "all_metric_improvement_sizes": improved_sizes,
            "all_metric_worsening_sizes": worsened_sizes,
            "TV_significant_change_sizes": changed_sizes,
        }
    return {
        "ordering_match": ordering_match,
        "probe_results": results,
        "interpretation_rule": (
            "The identical order-only probe detects a decorated-medium response "
            "when its coefficient profile differs significantly from TP. It "
            "supports a Minkowski-directed improvement only where all three "
            "distances decrease. Neither outcome derives a physical field law."
        ),
    }


def write_report(result):
    lines = [
        "# Vanilla versus decorated propagation-kinematics gate",
        "",
        "## Verdict",
        "",
        result["verdict"],
        "",
        "The probe retains the full path-count polynomial; no hop amplitude,",
        "mass, phase or field dynamics is chosen. Negative deltas mean that the",
        "D41 propagation profile is closer than TP to the 4D Minkowski reference.",
        "",
        "| interval N | probe | delta TV (95% CI) | delta JS | delta W1 | mean hops: Mink / TP / D41 |",
        "|---:|---|---:|---:|---:|---:|",
    ]
    for size, probes in result["comparison"]["rows"].items():
        for probe, row in probes.items():
            interval = row["bootstrap_95"]["TV"]
            lines.append(
                f"| {size} | {probe} | "
                f"{row['D41_minus_TP']['TV']:+.4f} "
                f"[{interval['lower_95']:+.4f},{interval['upper_95']:+.4f}] | "
                f"{row['D41_minus_TP']['Jensen_Shannon']:+.4f} | "
                f"{row['D41_minus_TP']['Wasserstein_1_normalized']:+.4f} | "
                f"{row['Minkowski_moments']['mean_hops']:.3f} / "
                f"{row['TP_moments']['mean_hops']:.3f} / "
                f"{row['D41_moments']['mean_hops']:.3f} |"
            )
    lines.extend(
        [
            "",
            "## Classification",
            "",
            f"Ordering-fraction match: `{result['classification']['ordering_match']}` "
            f"(D41-TP `{result['comparison']['ordering_fraction_difference_D41_minus_TP']:+.5f}`).",
            "",
        ]
    )
    for probe, row in result["classification"]["probe_results"].items():
        lines.append(
            f"- `{probe}`: all-metric improvement sizes "
            f"`{row['all_metric_improvement_sizes']}`; all-metric worsening sizes "
            f"`{row['all_metric_worsening_sizes']}`; significant TV-response sizes "
            f"`{row['TV_significant_change_sizes']}`."
        )
    lines.extend(
        [
            "",
            "## Premortem scope",
            "",
            "- Analytical chain and diamond coefficients are checked exactly.",
            "- Endpoints and interval sizes are intrinsic; birth labels are not read.",
            "- The full coefficient polynomial avoids selecting a hop/stop weight.",
            "- The same probe and exact-size sampling are used for every ensemble.",
            "- This measures propagation phase space supplied by causal order. It",
            "  is not a Hamiltonian, d'Alembertian, matter field, or quantum measure.",
            "",
            "## Reproduction",
            "",
            "```text",
            "python working/support_vanilla_vs_decorated_propagation_kinematics_gate.py",
            "```",
        ]
    )
    (HERE / "support_vanilla_vs_decorated_propagation_kinematics_gate_result.md").write_text(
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
    print("building exact-size 4D propagation references...", flush=True)
    references = minkowski_references(SEED + 900000001)
    models = []
    for model_index, model in enumerate(MODELS):
        print(f"running propagation probe {model}...", flush=True)
        models.append(
            run_model(
                source_cells[model],
                SEED + model_index * 100000000,
            )
        )
    comparison = comparisons(models, references)
    classification = classify(comparison)
    response_sizes = sorted(
        {
            size
            for row in classification["probe_results"].values()
            for size in row["TV_significant_change_sizes"]
        }
    )
    improvement_sizes = sorted(
        {
            size
            for row in classification["probe_results"].values()
            for size in row["all_metric_improvement_sizes"]
        }
    )
    if not classification["ordering_match"]:
        verdict = (
            "DENSITY CONTROL FAIL: the propagation-profile comparison cannot be "
            "attributed cleanly to decorated causal shape."
        )
    elif response_sizes:
        verdict = (
            "ORDER-MEDIUM RESPONSE: the same parameter-free propagation probe "
            "distinguishes frozen D41 from vanilla TP at matched ordering density; "
            f"Minkowski-directed improvement occurs at exact sizes {improvement_sizes}."
        )
    else:
        verdict = (
            "NO RESOLVED ORDER-MEDIUM RESPONSE: frozen D41 and vanilla TP have "
            "indistinguishable propagation coefficient profiles at the tested scales."
        )
    result = {
        "experiment": "vanilla TP versus D41 propagation kinematics on exact causal intervals",
        "configuration": {
            "fine_size": FINE_SIZE,
            "target_interval_sizes": TARGET_INTERVAL_SIZES,
            "trials": TRIALS,
            "intervals_per_size_per_trial": INTERVALS_PER_SIZE_PER_TRIAL,
            "Minkowski_trials_per_size": MINKOWSKI_TRIALS_PER_SIZE,
            "bootstrap_replicates": BOOTSTRAP_REPLICATES,
            "seed": SEED,
        },
        "status": "external order-only propagation-kinematics diagnostic",
        "analytical_controls": controls,
        "Minkowski_references": references,
        "models": models,
        "comparison": comparison,
        "classification": classification,
        "verdict": verdict,
    }
    (HERE / "support_vanilla_vs_decorated_propagation_kinematics_gate.json").write_text(
        json.dumps(result, indent=2), encoding="utf-8"
    )
    write_report(result)
    print("=== vanilla versus decorated propagation-kinematics gate ===")
    print(verdict)
    print(
        "ordering difference D41-TP: "
        f"{comparison['ordering_fraction_difference_D41_minus_TP']:+.5f}"
    )
    print(json.dumps(classification["probe_results"], indent=2))


if __name__ == "__main__":
    main()
