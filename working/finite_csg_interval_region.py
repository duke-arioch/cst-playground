"""Exact finite-N CSG moment map and numerical attainable-region boundary.

Every naturally labelled causet through N=7 is enumerated.  For supplied
positive couplings t_k its probability is propagated exactly from the CSG
transition formula.  Numerical optimization then asks whether the d=4
Minkowski point in (relation density, link density) is attainable.

"Exact" below refers to state enumeration and expectation evaluation, not to
global optimality of the multistart continuous optimization.
"""

from __future__ import annotations

import importlib.util
import json
import math
from pathlib import Path

import numpy as np
from scipy.optimize import minimize, minimize_scalar


HERE = Path(__file__).resolve().parent
N = 7
PAIR_COUNT = math.comb(N, 2)
KNOWN_NATURALLY_LABELLED = (1, 2, 7, 40, 357, 4824, 96428)
MINKOWSKI_TRIALS = 160000
OPTIMIZATION_STARTS = 8
SEED = 1123581321


def load_gate():
    spec = importlib.util.spec_from_file_location(
        "continuum_gate", HERE / "transitive_percolation_continuum_gate.py"
    )
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def ideals_with_maxima(ancestors):
    n = len(ancestors)
    for ideal in range(1 << n):
        if any(
            ideal & (1 << element)
            and (ancestors[element] & ideal) != ancestors[element]
            for element in range(n)
        ):
            continue
        maxima = 0
        for element in range(n):
            if not (ideal & (1 << element)):
                continue
            if not any(
                other != element
                and ideal & (1 << other)
                and ancestors[other] & (1 << element)
                for other in range(n)
            ):
                maxima += 1
        yield ideal, maxima


def build_natural_growth(maximum):
    states = {1: ((0,),)}
    relations = {1: np.asarray([0], dtype=np.int16)}
    links = {1: np.asarray([0], dtype=np.int16)}
    event_arrays = {}
    for n in range(1, maximum):
        children = []
        parent_indices = []
        varpis = []
        maxima_counts = []
        child_relations = []
        child_links = []
        for parent_index, ancestors in enumerate(states[n]):
            for ideal, maxima in ideals_with_maxima(ancestors):
                children.append(ancestors + (ideal,))
                parent_indices.append(parent_index)
                varpi = ideal.bit_count()
                varpis.append(varpi)
                maxima_counts.append(maxima)
                child_relations.append(int(relations[n][parent_index]) + varpi)
                child_links.append(int(links[n][parent_index]) + maxima)
        if len(set(children)) != len(children):
            raise AssertionError(f"duplicate natural histories at stage {n+1}")
        states[n + 1] = tuple(children)
        relations[n + 1] = np.asarray(child_relations, dtype=np.int16)
        links[n + 1] = np.asarray(child_links, dtype=np.int16)
        event_arrays[n] = {
            "parent": np.asarray(parent_indices, dtype=np.int32),
            "varpi": np.asarray(varpis, dtype=np.int8),
            "maxima": np.asarray(maxima_counts, dtype=np.int8),
        }
    return states, relations, links, event_arrays


def lambda_table(t, maximum):
    table = np.zeros((maximum + 1, maximum + 1), dtype=float)
    for varpi in range(maximum + 1):
        for maxima in range(varpi + 1):
            table[varpi, maxima] = sum(
                math.comb(varpi - maxima, k - maxima) * t[k]
                for k in range(maxima, varpi + 1)
            )
    return table


class ExactMomentMap:
    def __init__(self, relations, links, events):
        self.relations = relations
        self.links = links
        self.events = events
        self.last_normalization_residual = 0.0

    def evaluate_t(self, t, return_distribution=False):
        table = lambda_table(t, N - 1)
        probabilities = np.asarray([1.0])
        worst = 0.0
        for n in range(1, N):
            event = self.events[n]
            denominator = sum(math.comb(n, k) * t[k] for k in range(n + 1))
            weights = table[event["varpi"], event["maxima"]] / denominator
            probabilities = probabilities[event["parent"]] * weights
            worst = max(worst, abs(float(np.sum(probabilities)) - 1.0))
        self.last_normalization_residual = worst
        relation_density = float(np.dot(probabilities, self.relations[N])) / PAIR_COUNT
        link_density = float(np.dot(probabilities, self.links[N])) / PAIR_COUNT
        nonlinear_empty_fraction = float(np.dot(
            probabilities,
            np.divide(
                self.links[N], self.relations[N],
                out=np.zeros_like(self.links[N], dtype=float),
                where=self.relations[N] != 0,
            ),
        ))
        result = {
            "relation_density": relation_density,
            "link_density": link_density,
            "aggregate_empty_interval_fraction": (
                link_density / relation_density if relation_density else 0.0
            ),
            "mean_per_causet_empty_interval_fraction": nonlinear_empty_fraction,
            "normalization_residual": worst,
        }
        if return_distribution:
            result["probabilities"] = probabilities
        return result

    def evaluate_x(self, x):
        t = np.concatenate(([1.0], np.exp(np.asarray(x, dtype=float))))
        return self.evaluate_t(t)


def minkowski_target(gate):
    rng = np.random.default_rng(SEED)
    relation_counts = np.empty(MINKOWSKI_TRIALS, dtype=float)
    link_counts = np.empty(MINKOWSKI_TRIALS, dtype=float)
    per_causet = np.empty(MINKOWSKI_TRIALS, dtype=float)
    for trial in range(MINKOWSKI_TRIALS):
        ancestors = gate.generate_minkowski_interval(N, 4, rng)
        relations = sum(mask.bit_count() for mask in ancestors)
        links = sum(gate.hasse_parent_counts(ancestors))
        relation_counts[trial] = relations
        link_counts[trial] = links
        per_causet[trial] = links / relations if relations else 0.0
    relation_density = float(np.mean(relation_counts)) / PAIR_COUNT
    link_density = float(np.mean(link_counts)) / PAIR_COUNT
    return {
        "trials": MINKOWSKI_TRIALS,
        "relation_density": relation_density,
        "relation_density_standard_error": float(
            np.std(relation_counts / PAIR_COUNT, ddof=1) / math.sqrt(MINKOWSKI_TRIALS)
        ),
        "link_density": link_density,
        "link_density_standard_error": float(
            np.std(link_counts / PAIR_COUNT, ddof=1) / math.sqrt(MINKOWSKI_TRIALS)
        ),
        "aggregate_empty_interval_fraction": link_density / relation_density,
        "mean_per_causet_empty_interval_fraction": float(np.mean(per_causet)),
    }


def tp_start(moment_map, relation_target):
    def objective(log_s):
        s = math.exp(float(log_s))
        t = np.asarray([s**k for k in range(N)], dtype=float)
        value = moment_map.evaluate_t(t)["relation_density"]
        return (value - relation_target) ** 2

    fit = minimize_scalar(objective, bounds=(-12, 4), method="bounded")
    s = math.exp(float(fit.x))
    x = np.asarray([k * math.log(s) for k in range(1, N)], dtype=float)
    return s, x, moment_map.evaluate_x(x)


def closest_point(moment_map, target, tp_x):
    rng = np.random.default_rng(SEED + 1)

    def objective(x):
        value = moment_map.evaluate_x(x)
        return (
            ((value["relation_density"] - target["relation_density"]) / 0.01) ** 2
            + ((value["link_density"] - target["link_density"]) / 0.01) ** 2
        )

    starts = [tp_x, np.zeros(N - 1)]
    starts.extend(
        np.clip(tp_x + rng.normal(0, 3.0, size=N - 1), -18, 12)
        for _ in range(OPTIMIZATION_STARTS - len(starts))
    )
    fits = []
    for start in starts:
        fit = minimize(
            objective, start, method="L-BFGS-B",
            bounds=[(-18, 12)] * (N - 1),
            options={"maxiter": 900, "ftol": 1e-14},
        )
        fits.append(fit)
    best = min(fits, key=lambda fit: fit.fun)
    value = moment_map.evaluate_x(best.x)
    return {
        "objective": float(best.fun),
        "success": bool(best.success),
        "message": str(best.message),
        "log_couplings": best.x.tolist(),
        "couplings_t0_to_t6": np.concatenate(([1.0], np.exp(best.x))).tolist(),
        "moments": value,
        "starts": len(fits),
        "successful_fits": sum(bool(fit.success) for fit in fits),
    }


def fixed_relation_bound(moment_map, relation_target, tp_x, maximize):
    rng = np.random.default_rng(SEED + (3 if maximize else 2))

    def objective(x):
        link = moment_map.evaluate_x(x)["link_density"]
        return -link if maximize else link

    def constraint(x):
        return moment_map.evaluate_x(x)["relation_density"] - relation_target

    starts = [tp_x]
    starts.extend(
        np.clip(tp_x + rng.normal(0, 2.5, size=N - 1), -18, 12)
        for _ in range(OPTIMIZATION_STARTS - 1)
    )
    candidates = []
    for start in starts:
        fit = minimize(
            objective, start, method="SLSQP",
            bounds=[(-18, 12)] * (N - 1),
            constraints={"type": "eq", "fun": constraint},
            options={"maxiter": 1200, "ftol": 1e-12},
        )
        value = moment_map.evaluate_x(fit.x)
        if abs(value["relation_density"] - relation_target) < 2e-7:
            candidates.append((fit, value))
    if not candidates:
        raise AssertionError("no feasible fixed-relation optimization result")
    fit, value = (max(candidates, key=lambda item: item[1]["link_density"])
                  if maximize else
                  min(candidates, key=lambda item: item[1]["link_density"]))
    return {
        "success": bool(fit.success),
        "message": str(fit.message),
        "log_couplings": fit.x.tolist(),
        "couplings_t0_to_t6": np.concatenate(([1.0], np.exp(fit.x))).tolist(),
        "moments": value,
        "feasible_multistart_solutions": len(candidates),
    }


def generic_subset_sample(gate, t, trials, seed):
    """Independent Monte Carlo control of one exact-moment point."""
    rng = np.random.default_rng(seed)
    relation_counts = []
    link_counts = []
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
        relation_counts.append(sum(mask.bit_count() for mask in ancestors))
        link_counts.append(sum(gate.hasse_parent_counts(tuple(ancestors))))
    return {
        "trials": trials,
        "relation_density": float(np.mean(relation_counts)) / PAIR_COUNT,
        "link_density": float(np.mean(link_counts)) / PAIR_COUNT,
    }


def main():
    gate = load_gate()
    states, relations, links, events = build_natural_growth(N)
    observed_counts = tuple(len(states[n]) for n in range(1, N + 1))
    if observed_counts != KNOWN_NATURALLY_LABELLED:
        raise AssertionError(f"natural-poset census failed: {observed_counts}")
    moment_map = ExactMomentMap(relations, links, events)
    print("exact census:", observed_counts, flush=True)
    target = minkowski_target(gate)
    print(
        "Minkowski r/l:", target["relation_density"], target["link_density"],
        flush=True,
    )
    s, tp_x, tp = tp_start(moment_map, target["relation_density"])
    print("TP control complete", flush=True)
    closest = closest_point(moment_map, target, tp_x)
    print("closest-point search complete", flush=True)
    exact_closest = closest["moments"]
    closest_within_mc = (
        abs(exact_closest["relation_density"] - target["relation_density"])
        < 4 * target["relation_density_standard_error"]
        and abs(exact_closest["link_density"] - target["link_density"])
        < 4 * target["link_density_standard_error"]
    )
    # A constructive match already proves membership in the numerical image,
    # so expensive boundary searches are only needed if matching fails.
    if closest_within_mc:
        lower = None
        upper = None
    else:
        lower = fixed_relation_bound(
            moment_map, target["relation_density"], tp_x, maximize=False
        )
        upper = fixed_relation_bound(
            moment_map, target["relation_density"], tp_x, maximize=True
        )
        print("fixed-relation boundary searches complete", flush=True)
    t_closest = np.asarray(closest["couplings_t0_to_t6"], dtype=float)
    sampling_control = generic_subset_sample(
        gate, t_closest, 120000, SEED + 99
    )
    sampling_control["relation_residual_from_exact"] = (
        sampling_control["relation_density"] - exact_closest["relation_density"]
    )
    sampling_control["link_residual_from_exact"] = (
        sampling_control["link_density"] - exact_closest["link_density"]
    )

    inside_numerical_slice = closest_within_mc or (
        lower is not None
        and lower["moments"]["link_density"]
        <= target["link_density"]
        <= upper["moments"]["link_density"]
    )
    result = {
        "experiment": "finite exact positive-CSG interval moment region",
        "scope": (
            "state census and expectation evaluation exact; Minkowski target "
            "Monte Carlo; multistart continuous boundary optimization numerical"
        ),
        "N": N,
        "naturally_labelled_causet_counts": observed_counts,
        "Minkowski_4D_target": target,
        "TP_same_relation_density": {"s": s, "moments": tp},
        "closest_positive_CSG_point": closest,
        "fixed_relation_density_link_bounds": {
            "lower": lower,
            "upper": upper,
            "skipped_because_constructive_match_found": closest_within_mc,
        },
        "independent_subset_sampler_control": sampling_control,
        "decision": {
            "Minkowski_link_density_inside_numerical_fixed_relation_slice": inside_numerical_slice,
            "closest_point_within_four_Minkowski_standard_errors": closest_within_mc,
            "finite_N_classical_CSG_no_go_supported": not inside_numerical_slice,
            "infinite_N_no_go_proved": False,
        },
    }
    if moment_map.last_normalization_residual > 2e-10:
        raise AssertionError("CSG probability normalization failed")
    if abs(sampling_control["relation_residual_from_exact"]) > 0.002:
        raise AssertionError("independent sampler relation control failed")
    if abs(sampling_control["link_residual_from_exact"]) > 0.002:
        raise AssertionError("independent sampler link control failed")

    (HERE / "finite_csg_interval_region.json").write_text(
        json.dumps(result, indent=2), encoding="utf-8"
    )
    print("=== finite exact CSG interval region ===")
    print("natural causets n=1..7:", observed_counts)
    print("Minkowski target r/l:", target["relation_density"], target["link_density"])
    print("TP at target r, l:", tp["relation_density"], tp["link_density"])
    if lower is not None:
        print(
            "fixed-r numerical l range:",
            lower["moments"]["link_density"], upper["moments"]["link_density"],
        )
    else:
        print("fixed-r boundary skipped: constructive target match found")
    print("closest CSG r/l:", exact_closest["relation_density"], exact_closest["link_density"])
    print("decision:", result["decision"])
    print("FINITE CSG INTERVAL REGION COMPLETE")


if __name__ == "__main__":
    main()
