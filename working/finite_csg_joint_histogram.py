"""Fit the complete finite-N joint (relations, links) distribution in CSG.

The two-moment match in finite_csg_interval_region.py can be counterfeited by
mixing nearly empty and dense histories.  Here the exact N=7 CSG distribution
is aggregated over every pair (R,L) and compared with a 4D Minkowski target.
"""

from __future__ import annotations

import importlib.util
import json
import math
from pathlib import Path

import numpy as np
from scipy.optimize import minimize


HERE = Path(__file__).resolve().parent
N = 7
PAIR_COUNT = math.comb(N, 2)
BIN_COUNT = (PAIR_COUNT + 1) ** 2
MINKOWSKI_TRIALS = 200000
OPTIMIZATION_STARTS = 10
SEED = 246813579


def load(name, filename):
    spec = importlib.util.spec_from_file_location(name, HERE / filename)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def index_of(relations, links):
    return np.asarray(relations, dtype=int) * (PAIR_COUNT + 1) + np.asarray(links, dtype=int)


def normalize(counts):
    counts = np.asarray(counts, dtype=float)
    return counts / np.sum(counts)


def total_variation(first, second):
    return float(0.5 * np.sum(np.abs(np.asarray(first) - np.asarray(second))))


def hellinger_squared(first, second):
    return float(0.5 * np.sum(
        (np.sqrt(np.asarray(first)) - np.sqrt(np.asarray(second))) ** 2
    ))


def minkowski_histograms(gate):
    halves = [np.zeros(BIN_COUNT, dtype=np.int64) for _ in range(2)]
    rng = np.random.default_rng(SEED)
    relation_sum = 0
    link_sum = 0
    nonlinear_sum = 0.0
    for trial in range(MINKOWSKI_TRIALS):
        ancestors = gate.generate_minkowski_interval(N, 4, rng)
        relations = sum(mask.bit_count() for mask in ancestors)
        links = sum(gate.hasse_parent_counts(ancestors))
        halves[trial % 2][relations * (PAIR_COUNT + 1) + links] += 1
        relation_sum += relations
        link_sum += links
        nonlinear_sum += links / relations if relations else 0.0
    first, second = map(normalize, halves)
    combined = normalize(halves[0] + halves[1])
    return combined, {
        "trials": MINKOWSKI_TRIALS,
        "split_sample_TV": total_variation(first, second),
        "split_sample_Hellinger_squared": hellinger_squared(first, second),
        "relation_density": relation_sum / (MINKOWSKI_TRIALS * PAIR_COUNT),
        "link_density": link_sum / (MINKOWSKI_TRIALS * PAIR_COUNT),
        "mean_per_causet_empty_interval_fraction": nonlinear_sum / MINKOWSKI_TRIALS,
        "nonzero_bins": int(np.count_nonzero(combined)),
    }


class HistogramMap:
    def __init__(self, finite_module, moment_map, relations, links):
        self.finite = finite_module
        self.moment_map = moment_map
        self.relations = relations
        self.links = links
        self.final_indices = index_of(relations[N], links[N])

    def evaluate_x(self, x):
        value = self.moment_map.evaluate_x(x)
        detailed = self.moment_map.evaluate_t(
            np.concatenate(([1.0], np.exp(np.asarray(x, dtype=float)))),
            return_distribution=True,
        )
        probabilities = detailed.pop("probabilities")
        histogram = np.bincount(
            self.final_indices, weights=probabilities, minlength=BIN_COUNT
        )
        histogram /= np.sum(histogram)
        return histogram, value


def optimize_histogram(histogram_map, target, tp_x, counterfeit_x):
    rng = np.random.default_rng(SEED + 1)

    def objective(x):
        histogram, _ = histogram_map.evaluate_x(x)
        return hellinger_squared(histogram, target)

    starts = [tp_x, counterfeit_x, np.zeros(N - 1)]
    while len(starts) < OPTIMIZATION_STARTS:
        center = tp_x if len(starts) % 2 else counterfeit_x
        starts.append(np.clip(center + rng.normal(0, 3, N - 1), -18, 12))
    fits = []
    for index, start in enumerate(starts):
        fit = minimize(
            objective, start, method="L-BFGS-B",
            bounds=[(-18, 12)] * (N - 1),
            options={"maxiter": 1000, "ftol": 1e-14},
        )
        fits.append(fit)
        print(
            f"histogram fit {index+1}/{len(starts)}: H2={fit.fun:.6f}",
            flush=True,
        )
    best = min(fits, key=lambda fit: fit.fun)
    histogram, moments = histogram_map.evaluate_x(best.x)
    return {
        "success": bool(best.success),
        "message": str(best.message),
        "starts": len(fits),
        "successful_fits": sum(bool(fit.success) for fit in fits),
        "log_couplings": best.x.tolist(),
        "couplings_t0_to_t6": np.concatenate(([1.0], np.exp(best.x))).tolist(),
        "Hellinger_squared": hellinger_squared(histogram, target),
        "total_variation": total_variation(histogram, target),
        "moments": moments,
        "histogram": histogram.tolist(),
    }


def model_record(histogram_map, x, target):
    histogram, moments = histogram_map.evaluate_x(x)
    return {
        "log_couplings": np.asarray(x).tolist(),
        "couplings_t0_to_t6": np.concatenate(([1.0], np.exp(x))).tolist(),
        "Hellinger_squared": hellinger_squared(histogram, target),
        "total_variation": total_variation(histogram, target),
        "moments": moments,
        "histogram": histogram.tolist(),
    }


def subset_histogram_control(gate, t, trials, seed):
    rng = np.random.default_rng(seed)
    counts = np.zeros(BIN_COUNT, dtype=np.int64)
    for _ in range(trials):
        ancestors = [0] * N
        for child in range(1, N):
            weights = np.asarray([
                math.comb(child, k) * t[k] for k in range(child + 1)
            ], dtype=float)
            weights /= np.sum(weights)
            k = int(rng.choice(child + 1, p=weights))
            selected = rng.choice(child, size=k, replace=False) if k else ()
            past = 0
            for parent_value in selected:
                parent = int(parent_value)
                past |= ancestors[parent] | (1 << parent)
            ancestors[child] = past
        relations = sum(mask.bit_count() for mask in ancestors)
        links = sum(gate.hasse_parent_counts(tuple(ancestors)))
        counts[relations * (PAIR_COUNT + 1) + links] += 1
    return normalize(counts)


def compact_support(histogram, threshold=1e-5):
    rows = []
    for relations in range(PAIR_COUNT + 1):
        for links in range(relations + 1):
            probability = float(histogram[relations * (PAIR_COUNT + 1) + links])
            if probability >= threshold:
                rows.append({"relations": relations, "links": links,
                             "probability": probability})
    return rows


def main():
    gate = load("continuum_gate", "transitive_percolation_continuum_gate.py")
    finite = load("finite_region", "finite_csg_interval_region.py")
    states, relations, links, events = finite.build_natural_growth(N)
    counts = tuple(len(states[n]) for n in range(1, N + 1))
    if counts != finite.KNOWN_NATURALLY_LABELLED:
        raise AssertionError("natural-causet census mismatch")
    moment_map = finite.ExactMomentMap(relations, links, events)
    histogram_map = HistogramMap(finite, moment_map, relations, links)
    target_histogram, target_summary = minkowski_histograms(gate)
    print("Minkowski histogram complete; split TV=",
          target_summary["split_sample_TV"], flush=True)

    previous = json.loads(
        (HERE / "finite_csg_interval_region.json").read_text(encoding="utf-8")
    )
    counterfeit_x = np.asarray(
        previous["closest_positive_CSG_point"]["log_couplings"], dtype=float
    )
    _s, tp_x, _tp = finite.tp_start(
        moment_map, target_summary["relation_density"]
    )
    tp = model_record(histogram_map, tp_x, target_histogram)
    counterfeit = model_record(histogram_map, counterfeit_x, target_histogram)
    best = optimize_histogram(
        histogram_map, target_histogram, tp_x, counterfeit_x
    )

    best_histogram = np.asarray(best["histogram"], dtype=float)
    best_t = np.asarray(best["couplings_t0_to_t6"], dtype=float)
    sampled = subset_histogram_control(gate, best_t, 150000, SEED + 99)
    sampler_tv = total_variation(sampled, best_histogram)
    noise = target_summary["split_sample_TV"]
    result = {
        "experiment": "finite exact CSG joint relation-link distribution fit",
        "scope": (
            "exact N=7 state distribution for each coupling point; numerical "
            "multistart optimization; sampled Minkowski target"
        ),
        "N": N,
        "naturally_labelled_causets": counts[-1],
        "Minkowski_target": {
            **target_summary,
            "support": compact_support(target_histogram),
        },
        "TP_control": {k: v for k, v in tp.items() if k != "histogram"},
        "two_moment_counterfeit": {
            **{k: v for k, v in counterfeit.items() if k != "histogram"},
            "interpretation": "matches E[R],E[L] but not their joint distribution",
        },
        "best_positive_CSG": {
            **{k: v for k, v in best.items() if k != "histogram"},
            "support": compact_support(best_histogram),
        },
        "independent_subset_sampler": {
            "trials": 150000,
            "TV_from_exact_best_CSG": sampler_tv,
        },
        "decision": {
            "Minkowski_split_sample_TV": noise,
            "best_CSG_to_Minkowski_TV": best["total_variation"],
            "best_within_split_sample_noise": best["total_variation"] <= noise,
            "finite_N_joint_distribution_no_go_supported": best["total_variation"] > noise,
            "global_optimum_proved": False,
            "infinite_N_no_go_proved": False,
        },
    }
    if moment_map.last_normalization_residual > 2e-10:
        raise AssertionError("exact distribution normalization failed")
    if sampler_tv > 0.015:
        raise AssertionError("independent subset histogram control failed")
    (HERE / "finite_csg_joint_histogram.json").write_text(
        json.dumps(result, indent=2), encoding="utf-8"
    )
    print("=== finite CSG joint-distribution gate ===")
    print("Minkowski split TV:", noise)
    print("TP TV:", tp["total_variation"])
    print("two-moment counterfeit TV:", counterfeit["total_variation"])
    print("best CSG TV:", best["total_variation"])
    print("sampler/exact TV:", sampler_tv)
    print("decision:", result["decision"])
    print("FINITE CSG JOINT HISTOGRAM COMPLETE")


if __name__ == "__main__":
    main()
