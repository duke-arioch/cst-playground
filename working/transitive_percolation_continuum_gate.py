"""Continuum/manifoldlikeness gate for transitive-percolation causal sets.

For target Myrheim--Meyer dimensions d=2 and d=4, tune p(N) so that the
ordering fraction equals its Minkowski-interval value.  Randomly thin the fine
causet to a fixed observation size, then compare height, exact width, interval
abundances and 3/4-element order abundances with genuine Poisson sprinklings.

The distinction is deliberate: convergence of the coarse theory is weaker
than convergence to a Minkowski sprinkling.
"""

from __future__ import annotations

import json
import math
from collections import Counter, deque
from itertools import permutations
from pathlib import Path

import numpy as np


HERE = Path(__file__).resolve().parent
DIMENSIONS = (2, 3, 4)
SIZES = (128, 256, 512, 1024)
OBSERVATION_SIZE = 40
TUNING_TRIALS = 14
TUNING_STEPS = 11
FINAL_FINE_TRIALS = 24
THINNINGS_PER_FINE = 5
MINKOWSKI_TRIALS = 300
SHAPE_SAMPLES = 100
SEED = 20260819
PERMUTATIONS = {k: tuple(permutations(range(k))) for k in (3, 4)}
INTERVAL_KEYS = ("0", "1", "2-3", "4-7", "8-15", "16+")


def iter_bits(mask):
    while mask:
        bit = mask & -mask
        yield bit.bit_length() - 1
        mask ^= bit


def generate_transitive_percolation(n, p, rng):
    """Random graph order, stored as exclusive ancestor bitsets."""
    ancestors = [0] * n
    for child in range(1, n):
        selected = np.flatnonzero(rng.random(child) < p)
        past = 0
        for parent_value in selected:
            parent = int(parent_value)
            past |= ancestors[parent] | (1 << parent)
        ancestors[child] = past
    return tuple(ancestors)


def generate_minkowski_interval(n, dimension, rng):
    """Uniform Poisson points conditional on n in a unit Alexandrov interval."""
    spatial_dimension = dimension - 1
    absolute_time = 1.0 - rng.random(n) ** (1.0 / dimension)
    signs = np.where(rng.random(n) < 0.5, -1.0, 1.0)
    time = signs * absolute_time
    radius_limit = 1.0 - absolute_time
    radius = radius_limit * rng.random(n) ** (1.0 / spatial_dimension)

    if spatial_dimension == 1:
        direction = np.where(rng.random(n) < 0.5, -1.0, 1.0)[:, None]
    else:
        direction = rng.normal(size=(n, spatial_dimension))
        direction /= np.linalg.norm(direction, axis=1)[:, None]
    space = direction * radius[:, None]

    order = np.argsort(time)
    time = time[order]
    space = space[order]
    ancestors = [0] * n
    for child in range(1, n):
        delta_time = time[child] - time[:child]
        delta_space = np.linalg.norm(space[child] - space[:child], axis=1)
        related = np.flatnonzero(delta_time >= delta_space)
        mask = 0
        for parent in related:
            mask |= 1 << int(parent)
        ancestors[child] = mask
    return tuple(ancestors)


def descendants_from_ancestors(ancestors):
    descendants = [0] * len(ancestors)
    for child, past in enumerate(ancestors):
        for parent in iter_bits(past):
            descendants[parent] |= 1 << child
    return tuple(descendants)


def ordering_fraction(ancestors):
    n = len(ancestors)
    return sum(mask.bit_count() for mask in ancestors) / (n * (n - 1) / 2)


def height(ancestors):
    heights = [1] * len(ancestors)
    for child, past in enumerate(ancestors):
        if past:
            heights[child] = 1 + max(heights[parent] for parent in iter_bits(past))
    return max(heights, default=0)


def width(ancestors):
    """Dilworth width via Hopcroft--Karp on the comparability bipartite graph."""
    n = len(ancestors)
    descendants = descendants_from_ancestors(ancestors)
    adjacency = [tuple(iter_bits(mask)) for mask in descendants]
    pair_left = [-1] * n
    pair_right = [-1] * n
    distance = [0] * n
    infinity = n + 1

    def breadth_first():
        queue = deque()
        shortest = infinity
        for left in range(n):
            if pair_left[left] == -1:
                distance[left] = 0
                queue.append(left)
            else:
                distance[left] = infinity
        while queue:
            left = queue.popleft()
            if distance[left] >= shortest:
                continue
            for right in adjacency[left]:
                partner = pair_right[right]
                if partner == -1:
                    shortest = distance[left] + 1
                elif distance[partner] == infinity:
                    distance[partner] = distance[left] + 1
                    queue.append(partner)
        return shortest != infinity

    def depth_first(left):
        for right in adjacency[left]:
            partner = pair_right[right]
            if partner == -1 or (
                distance[partner] == distance[left] + 1 and depth_first(partner)
            ):
                pair_left[left] = right
                pair_right[right] = left
                return True
        distance[left] = infinity
        return False

    matching = 0
    while breadth_first():
        for left in range(n):
            if pair_left[left] == -1 and depth_first(left):
                matching += 1
    return n - matching


def interval_key(size):
    if size == 0:
        return "0"
    if size == 1:
        return "1"
    if size <= 3:
        return "2-3"
    if size <= 7:
        return "4-7"
    if size <= 15:
        return "8-15"
    return "16+"


def interval_histogram(ancestors):
    descendants = descendants_from_ancestors(ancestors)
    counts = Counter({key: 0 for key in INTERVAL_KEYS})
    total = 0
    for top, past in enumerate(ancestors):
        for bottom in iter_bits(past):
            interior = (descendants[bottom] & ancestors[top]).bit_count()
            counts[interval_key(interior)] += 1
            total += 1
    if total == 0:
        return {key: 0.0 for key in INTERVAL_KEYS}
    return {key: counts[key] / total for key in INTERVAL_KEYS}


def hasse_parent_counts(ancestors):
    """Number m of maximal parents for every birth; this is Bell-local data."""
    descendants = descendants_from_ancestors(ancestors)
    counts = []
    for child, past in enumerate(ancestors):
        count = sum(
            1
            for parent in iter_bits(past)
            if not (descendants[parent] & ancestors[child])
        )
        counts.append(count)
    return tuple(counts)


def theta_for_retained_star_mode(parent_counts, retained_mode):
    """Solve E[c^m | m>0]=A, with c=(9 theta-1)/8 in [0,1]."""
    positive = tuple(count for count in parent_counts if count > 0)
    if not positive:
        return 1.0
    low, high = 0.0, 1.0
    for _ in range(60):
        middle = (low + high) / 2
        value = float(np.mean([middle**count for count in positive]))
        if value < retained_mode:
            low = middle
        else:
            high = middle
    c = (low + high) / 2
    return (1.0 + 8.0 * c) / 9.0


def induced_subposet(ancestors, selected):
    selected = tuple(sorted(int(value) for value in selected))
    result = [0] * len(selected)
    for new_child, old_child in enumerate(selected):
        mask = 0
        old_past = ancestors[old_child]
        for new_parent, old_parent in enumerate(selected[:new_child]):
            if old_past & (1 << old_parent):
                mask |= 1 << new_parent
        result[new_child] = mask
    return tuple(result)


def canonical_order_code(ancestors):
    n = len(ancestors)

    def relation(left, right):
        if left < right:
            return bool(ancestors[right] & (1 << left))
        return False

    best = None
    for perm in PERMUTATIONS[n]:
        code = 0
        bit = 0
        for new_left in range(n):
            for new_right in range(n):
                if new_left == new_right:
                    continue
                if relation(perm[new_left], perm[new_right]):
                    code |= 1 << bit
                bit += 1
        best = code if best is None else min(best, code)
    return str(best)


def sample_shape_counts(ancestors, size, samples, rng):
    counts = Counter()
    n = len(ancestors)
    for _ in range(samples):
        selected = rng.choice(n, size=size, replace=False)
        counts[canonical_order_code(induced_subposet(ancestors, selected))] += 1
    return counts


def metric_record(ancestors):
    return {
        "ordering_fraction": ordering_fraction(ancestors),
        "height": float(height(ancestors)),
        "width": float(width(ancestors)),
        "interval_histogram": interval_histogram(ancestors),
    }


def summarize_metric_records(records):
    scalar_names = ("ordering_fraction", "height", "width")
    result = {}
    for name in scalar_names:
        values = np.asarray([record[name] for record in records], dtype=float)
        result[name] = {
            "mean": float(np.mean(values)),
            "standard_deviation": float(np.std(values, ddof=1)),
        }
    result["interval_histogram"] = {
        key: float(np.mean([record["interval_histogram"][key] for record in records]))
        for key in INTERVAL_KEYS
    }
    return result


def normalize_counts(counts):
    total = sum(counts.values())
    return {key: value / total for key, value in sorted(counts.items())}


def total_variation(first, second):
    keys = set(first) | set(second)
    return 0.5 * sum(abs(first.get(key, 0.0) - second.get(key, 0.0)) for key in keys)


def myrheim_ordering_fraction(dimension):
    return (
        math.gamma(dimension + 1)
        * math.gamma(dimension / 2)
        / (2 * math.gamma(3 * dimension / 2))
    )


def mean_tp_ordering(n, p, trials, seed):
    values = []
    for trial in range(trials):
        rng = np.random.default_rng(seed + 104729 * trial)
        values.append(ordering_fraction(generate_transitive_percolation(n, p, rng)))
    return float(np.mean(values))


def tune_p(n, target, seed):
    low, high = 0.0, 0.5
    history = []
    for step in range(TUNING_STEPS):
        middle = (low + high) / 2
        estimate = mean_tp_ordering(
            n, middle, TUNING_TRIALS, seed + step * 1000003
        )
        history.append((middle, estimate))
        if estimate < target:
            low = middle
        else:
            high = middle
    p = (low + high) / 2
    verification = mean_tp_ordering(n, p, 3 * TUNING_TRIALS, seed + 99000001)
    return p, verification, history


def minkowski_reference(
    dimension,
    seed,
    observation_size=OBSERVATION_SIZE,
    trials=MINKOWSKI_TRIALS,
    shape_samples=SHAPE_SAMPLES,
):
    rng = np.random.default_rng(seed)
    records = []
    shape3 = Counter()
    shape4 = Counter()
    for _ in range(trials):
        ancestors = generate_minkowski_interval(observation_size, dimension, rng)
        records.append(metric_record(ancestors))
        shape3.update(sample_shape_counts(ancestors, 3, shape_samples, rng))
        shape4.update(sample_shape_counts(ancestors, 4, shape_samples, rng))
    return {
        "metrics": summarize_metric_records(records),
        "shape3": normalize_counts(shape3),
        "shape4": normalize_counts(shape4),
    }


def tp_coarse_ensemble(
    n,
    p,
    seed,
    observation_size=OBSERVATION_SIZE,
    fine_trials=FINAL_FINE_TRIALS,
    thinnings_per_fine=THINNINGS_PER_FINE,
    shape_samples=SHAPE_SAMPLES,
):
    rng = np.random.default_rng(seed)
    records = []
    fine_ordering = []
    shape3 = Counter()
    shape4 = Counter()
    parent_counts = []
    for _ in range(fine_trials):
        ancestors = generate_transitive_percolation(n, p, rng)
        fine_ordering.append(ordering_fraction(ancestors))
        parent_counts.extend(hasse_parent_counts(ancestors))
        shape3.update(sample_shape_counts(ancestors, 3, shape_samples, rng))
        shape4.update(sample_shape_counts(ancestors, 4, shape_samples, rng))
        for _ in range(thinnings_per_fine):
            selected = rng.choice(n, size=observation_size, replace=False)
            records.append(metric_record(induced_subposet(ancestors, selected)))
    positive_parent_counts = [count for count in parent_counts if count > 0]
    return {
        "fine_ordering_mean": float(np.mean(fine_ordering)),
        "fine_ordering_standard_deviation": float(np.std(fine_ordering, ddof=1)),
        "metrics": summarize_metric_records(records),
        "shape3": normalize_counts(shape3),
        "shape4": normalize_counts(shape4),
        "Hasse_parent_count": {
            "mean_all_births": float(np.mean(parent_counts)),
            "mean_conditioned_nonzero": float(np.mean(positive_parent_counts)),
            "isolated_birth_fraction": float(
                np.mean([count == 0 for count in parent_counts])
            ),
            "maximum": int(max(parent_counts)),
        },
        "theta_running_for_star_mode": {
            "A=1/2": theta_for_retained_star_mode(parent_counts, 0.5),
            "A=1/4": theta_for_retained_star_mode(parent_counts, 0.25),
        },
    }


def comparison(tp, minkowski):
    tp_metrics = tp["metrics"]
    mk_metrics = minkowski["metrics"]
    interval_tv = total_variation(
        tp_metrics["interval_histogram"], mk_metrics["interval_histogram"]
    )
    return {
        "ordering_difference": (
            tp_metrics["ordering_fraction"]["mean"]
            - mk_metrics["ordering_fraction"]["mean"]
        ),
        "height_ratio": (
            tp_metrics["height"]["mean"] / mk_metrics["height"]["mean"]
        ),
        "width_ratio": (
            tp_metrics["width"]["mean"] / mk_metrics["width"]["mean"]
        ),
        "interval_histogram_TV": interval_tv,
        "shape3_TV": total_variation(tp["shape3"], minkowski["shape3"]),
        "shape4_TV": total_variation(tp["shape4"], minkowski["shape4"]),
    }


def fixed_p_lower_bound(n, p):
    """Two-step-path lower bound on the expected ordering fraction."""
    deficit = 2 * (1 - p) / (p * p * (n - 1))
    return max(0.0, 1.0 - deficit)


def fit_running(sizes, probabilities):
    sizes = np.asarray(sizes, dtype=float)
    probabilities = np.asarray(probabilities, dtype=float)
    log_n = np.log(sizes)
    np_product = sizes * probabilities
    design = np.column_stack((log_n, np.ones_like(log_n)))
    slope, intercept = np.linalg.lstsq(design, np_product, rcond=None)[0]
    predicted = design @ np.asarray([slope, intercept])
    ss_res = float(np.sum((np_product - predicted) ** 2))
    ss_tot = float(np.sum((np_product - np.mean(np_product)) ** 2))
    r_squared = 1.0 - ss_res / ss_tot if ss_tot > 0 else 1.0

    power_design = np.column_stack((log_n, np.ones_like(log_n)))
    power_slope, power_intercept = np.linalg.lstsq(
        power_design, np.log(probabilities), rcond=None
    )[0]
    return {
        "log_over_n_fit": {
            "formula": "N p(N) = a log(N)+b",
            "a": float(slope),
            "b": float(intercept),
            "R_squared": r_squared,
        },
        "effective_power_fit": {
            "formula": "p(N)=A N^(-beta)",
            "beta": float(-power_slope),
            "A": float(math.exp(power_intercept)),
        },
    }


def decoration_running(block_length, retained_mode):
    """Conditional present-link Weyl mode c=(9 theta-1)/8."""
    c = retained_mode ** (1.0 / block_length)
    return (1.0 + 8.0 * c) / 9.0


def main():
    references = {}
    for dimension in DIMENSIONS:
        reference = minkowski_reference(dimension, SEED + dimension * 10000000)
        target = myrheim_ordering_fraction(dimension)
        reference["analytic_ordering_fraction"] = target
        reference["ordering_control_residual"] = (
            reference["metrics"]["ordering_fraction"]["mean"] - target
        )
        references[str(dimension)] = reference

    trajectories = {}
    for dimension in DIMENSIONS:
        target = myrheim_ordering_fraction(dimension)
        rows = []
        probabilities = []
        for n in SIZES:
            cell_seed = SEED + dimension * 100000000 + n * 1000
            p, tuning_ordering, history = tune_p(n, target, cell_seed)
            probabilities.append(p)
            ensemble = tp_coarse_ensemble(n, p, cell_seed + 700000003)
            rows.append({
                "N": n,
                "p": p,
                "N_times_p": n * p,
                "tuning_ordering_fraction": tuning_ordering,
                "tuning_target_residual": tuning_ordering - target,
                "bisection_history": history,
                "coarse_ensemble": ensemble,
                "minkowski_comparison": comparison(
                    ensemble, references[str(dimension)]
                ),
            })
        trajectories[str(dimension)] = {
            "target_ordering_fraction": target,
            "rows": rows,
            "running_fit": fit_running(SIZES, probabilities),
        }

    fixed_p_controls = {
        str(p): {
            str(n): fixed_p_lower_bound(n, p)
            for n in (128, 256, 512, 1024, 4096, 16384)
        }
        for p in (0.02, 0.05, 0.1, 0.2)
    }

    # The archive semigroup implication is analytical.  The actual Bell-local
    # block length in the marked growth law is the newborn Hasse-parent count m.
    archive_scaling = {
        "conditional_mark_mode": "c=(9 theta-1)/8",
        "newborn_star_mode": "c_eff(m)=c^m",
        "ensemble_selector": "E[c^m | m>0]=A",
        "fixed_theta_verdict": (
            "if the Bell-local parent count m grows, a fixed theta<1 "
            "uniformizes the total star mark"
        ),
        "running_for_fixed_m_control": "theta(m)=[1+8 A^(1/m)]/9",
        "controls_A_half": {
            str(length): decoration_running(length, 0.5)
            for length in (1, 2, 4, 8, 16, 32, 64)
        },
        "scope_warning": (
            "the measured m-distribution is physical and Bell-local; the "
            "chosen retained mode A is an additional renormalized observable"
        ),
    }

    maximum_tuning_error = max(
        abs(row["tuning_target_residual"])
        for trajectory in trajectories.values()
        for row in trajectory["rows"]
    )
    maximum_minkowski_control = max(
        abs(reference["ordering_control_residual"])
        for reference in references.values()
    )
    final_mismatch = {
        dimension: trajectories[dimension]["rows"][-1]["minkowski_comparison"]
        for dimension in trajectories
    }

    result = {
        "experiment": "transitive-percolation continuum and manifoldlikeness gate",
        "configuration": {
            "dimensions": DIMENSIONS,
            "fine_sizes": SIZES,
            "observation_size_after_random_thinning": OBSERVATION_SIZE,
            "tuning_trials": TUNING_TRIALS,
            "final_fine_trials": FINAL_FINE_TRIALS,
            "thinnings_per_fine_causet": THINNINGS_PER_FINE,
            "Minkowski_reference_trials": MINKOWSKI_TRIALS,
            "seed": SEED,
        },
        "analytic_fixed_p_result": {
            "bound": "E[r_N] >= 1-2(1-p)/(p^2(N-1))",
            "conclusion": "every fixed p>0 has r_N -> 1 and is chainlike",
            "controls": fixed_p_controls,
        },
        "Minkowski_references": references,
        "trajectories": trajectories,
        "maximum_tuning_error": maximum_tuning_error,
        "maximum_Minkowski_ordering_control_residual": maximum_minkowski_control,
        "final_size_Minkowski_mismatch": final_mismatch,
        "archive_scaling_implication": archive_scaling,
    }

    tolerance = 0.035
    if maximum_tuning_error > tolerance:
        raise AssertionError(f"ordering-fraction tuning failed: {maximum_tuning_error}")
    if maximum_minkowski_control > tolerance:
        raise AssertionError(
            f"Minkowski sprinkling control failed: {maximum_minkowski_control}"
        )
    for dimension, trajectory in trajectories.items():
        probabilities = [row["p"] for row in trajectory["rows"]]
        if any(right >= left for left, right in zip(probabilities, probabilities[1:])):
            raise AssertionError(f"p(N) did not run toward zero for d={dimension}")

    output = HERE / "transitive_percolation_continuum_gate.json"
    output.write_text(json.dumps(result, indent=2), encoding="utf-8")
    print("=== transitive-percolation continuum/manifold gate ===")
    print(f"Minkowski ordering control max : {maximum_minkowski_control:.4f}")
    print(f"trajectory tuning max error    : {maximum_tuning_error:.4f}")
    for dimension, trajectory in trajectories.items():
        probabilities = [row["p"] for row in trajectory["rows"]]
        final = trajectory["rows"][-1]["minkowski_comparison"]
        fit = trajectory["running_fit"]["log_over_n_fit"]
        print(f"d={dimension} p(N)             : " + ", ".join(f"{x:.6f}" for x in probabilities))
        print(
            f"d={dimension} log/N fit R2     : {fit['R_squared']:.4f}; "
            f"final f4/interval TV={final['shape4_TV']:.3f}/{final['interval_histogram_TV']:.3f}"
        )
    print("CONTINUUM TRAJECTORY AUDIT COMPLETE")


if __name__ == "__main__":
    main()
