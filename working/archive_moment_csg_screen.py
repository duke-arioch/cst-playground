"""Screen the minimal Bell-legal archive-moment deformation of TP.

The positive two-atom CSG sequence

    t_k = (1-gamma) s^k + gamma (s c)^k

is sampled exactly by choosing, at stage n, a TP atom with posterior weight
mu_j (1+s_j)^n.  We tune the fine ordering fraction to the d=4 value and ask
whether an interior mixture repairs the known interval-profile defect.  The
decoration running q=p(1-theta)=C/N is imposed rather than fitted.
"""

from __future__ import annotations

import importlib.util
import json
import math
from collections import Counter
from pathlib import Path

import numpy as np


HERE = Path(__file__).resolve().parent
N = 1024
OBSERVATION_SIZES = (40, 80)
GAMMAS = (0.0, 0.25, 0.5, 0.75, 1.0)
C_VALUES = (0.5, 1.0, 1.5, 2.0)
TUNING_STEPS = 7
TUNING_TRIALS = 6
VERIFY_TRIALS = 18
FINAL_TRIALS = 12
THINNINGS = 4
SHAPE_SAMPLES = 100
REFERENCE_TRIALS = 260
SEED = 8675309


def load_gate():
    spec = importlib.util.spec_from_file_location(
        "continuum_gate", HERE / "transitive_percolation_continuum_gate.py"
    )
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def decoration_parameters(p0, constant):
    """Return theta,c from the imposed visible scaling q=C/N."""
    theta = 1.0 - constant / (N * p0)
    c = (9.0 * theta - 1.0) / 8.0
    if not (0.0 <= c <= 1.0):
        raise ValueError(f"unphysical mark mode c={c} for p={p0}, C={constant}")
    return theta, c


def stage_atom_probability(n, s0, s1, gamma):
    """Posterior probability of the lower atom, evaluated stably."""
    if gamma <= 0.0:
        return 0.0
    if gamma >= 1.0:
        return 1.0
    log_ratio = (
        math.log((1.0 - gamma) / gamma)
        + n * (math.log1p(s0) - math.log1p(s1))
    )
    if log_ratio > 40:
        return math.exp(-log_ratio)
    if log_ratio < -40:
        return 1.0 - math.exp(log_ratio)
    return 1.0 / (1.0 + math.exp(log_ratio))


def generate_two_atom(n, p0, constant, gamma, rng):
    """Exact sequential sampler for the two-atom CSG transition law."""
    theta, c = decoration_parameters(p0, constant)
    s0 = p0 / (1.0 - p0)
    s1 = s0 * c
    p1 = s1 / (1.0 + s1)
    ancestors = [0] * n
    lower_atom_births = 0
    for child in range(1, n):
        lower_probability = stage_atom_probability(child, s0, s1, gamma)
        use_lower = rng.random() < lower_probability
        lower_atom_births += int(use_lower)
        p = p1 if use_lower else p0
        selected = np.flatnonzero(rng.random(child) < p)
        past = 0
        for parent_value in selected:
            parent = int(parent_value)
            past |= ancestors[parent] | (1 << parent)
        ancestors[child] = past
    return tuple(ancestors), lower_atom_births / max(1, n - 1)


def mean_ordering(gate, p0, constant, gamma, trials, seed):
    rng = np.random.default_rng(seed)
    values = []
    for _ in range(trials):
        ancestors, _ = generate_two_atom(N, p0, constant, gamma, rng)
        values.append(gate.ordering_fraction(ancestors))
    return float(np.mean(values))


def tune_p0(gate, constant, gamma, target, seed):
    # The ordinary d=4 trajectory is near .0065 here.  The lower atom can
    # require a larger upper-atom probability, so use a deliberately wide box.
    low = max(1.02 * constant / N, 0.0025)
    high = 0.025
    history = []
    for step in range(TUNING_STEPS):
        middle = (low + high) / 2.0
        estimate = mean_ordering(
            gate, middle, constant, gamma, TUNING_TRIALS,
            seed + step * 1000003,
        )
        history.append((middle, estimate))
        if estimate < target:
            low = middle
        else:
            high = middle
    p0 = (low + high) / 2.0
    verification = mean_ordering(
        gate, p0, constant, gamma, VERIFY_TRIALS, seed + 99000001
    )
    return p0, verification, history


def ensemble(gate, p0, constant, gamma, seed):
    rng = np.random.default_rng(seed)
    records = {size: [] for size in OBSERVATION_SIZES}
    shapes3 = Counter()
    shapes4 = Counter()
    fine_ordering = []
    parent_counts = []
    lower_fractions = []
    for _ in range(FINAL_TRIALS):
        ancestors, lower_fraction = generate_two_atom(
            N, p0, constant, gamma, rng
        )
        fine_ordering.append(gate.ordering_fraction(ancestors))
        parent_counts.extend(gate.hasse_parent_counts(ancestors))
        lower_fractions.append(lower_fraction)
        shapes3.update(
            gate.sample_shape_counts(ancestors, 3, SHAPE_SAMPLES, rng)
        )
        shapes4.update(
            gate.sample_shape_counts(ancestors, 4, SHAPE_SAMPLES, rng)
        )
        for size in OBSERVATION_SIZES:
            for _ in range(THINNINGS):
                selected = rng.choice(N, size=size, replace=False)
                records[size].append(
                    gate.metric_record(gate.induced_subposet(ancestors, selected))
                )

    theta, c = decoration_parameters(p0, constant)
    positive = [m for m in parent_counts if m > 0]
    common = {
        "fine_ordering_mean": float(np.mean(fine_ordering)),
        "fine_ordering_standard_deviation": float(np.std(fine_ordering, ddof=1)),
        "shape3": gate.normalize_counts(shapes3),
        "shape4": gate.normalize_counts(shapes4),
        "lower_atom_birth_fraction": float(np.mean(lower_fractions)),
        "Hasse_parent_count": {
            "mean_conditioned_nonzero": float(np.mean(positive)),
            "isolated_birth_fraction": float(np.mean([m == 0 for m in parent_counts])),
            "maximum": int(max(parent_counts)),
        },
        "decoration": {
            "theta": theta,
            "c": c,
            "q": p0 * (1.0 - theta),
            "N_times_q": N * p0 * (1.0 - theta),
            "empirical_retained_star_mode": float(np.mean([c**m for m in positive])),
        },
    }
    return {
        str(size): {**common, "metrics": gate.summarize_metric_records(records[size])}
        for size in OBSERVATION_SIZES
    }


def split_reference_control(gate, size, seed):
    first = gate.minkowski_reference(4, seed, observation_size=size,
                                     trials=REFERENCE_TRIALS // 2,
                                     shape_samples=SHAPE_SAMPLES)
    second = gate.minkowski_reference(4, seed + 1234567, observation_size=size,
                                      trials=REFERENCE_TRIALS // 2,
                                      shape_samples=SHAPE_SAMPLES)
    return gate.comparison(first, second)


def main():
    gate = load_gate()
    target = gate.myrheim_ordering_fraction(4)
    references = {
        str(size): gate.minkowski_reference(
            4, SEED + size * 10000, observation_size=size,
            trials=REFERENCE_TRIALS, shape_samples=SHAPE_SAMPLES,
        )
        for size in OBSERVATION_SIZES
    }
    reference_noise = {
        str(size): split_reference_control(gate, size, SEED + size * 20000)
        for size in OBSERVATION_SIZES
    }

    cells = []
    for c_index, constant in enumerate(C_VALUES):
        for g_index, gamma in enumerate(GAMMAS):
            cell_seed = SEED + c_index * 100000000 + g_index * 10000000
            p0, verification, history = tune_p0(
                gate, constant, gamma, target, cell_seed
            )
            sample = ensemble(
                gate, p0, constant, gamma, cell_seed + 700000003
            )
            comparisons = {
                size: gate.comparison(detail, references[size])
                for size, detail in sample.items()
            }
            score = float(np.mean([
                comparisons[str(size)]["interval_histogram_TV"]
                for size in OBSERVATION_SIZES
            ]))
            cells.append({
                "C": constant,
                "gamma": gamma,
                "p0": p0,
                "tuning_ordering_fraction": verification,
                "tuning_residual": verification - target,
                "history": history,
                "ensemble": sample,
                "comparisons": comparisons,
                "mean_interval_TV_score": score,
            })
            print(
                f"C={constant:.1f} gamma={gamma:.2f} p0={p0:.6f} "
                f"r={verification:.4f} I-TV={score:.4f}",
                flush=True,
            )

    endpoint = [cell for cell in cells if cell["gamma"] in (0.0, 1.0)]
    interior = [cell for cell in cells if 0.0 < cell["gamma"] < 1.0]
    baseline_score = float(np.mean([
        cell["mean_interval_TV_score"]
        for cell in cells if cell["gamma"] == 0.0
    ]))
    best = min(interior, key=lambda cell: cell["mean_interval_TV_score"])
    endpoint_spread = float(np.std(
        [cell["mean_interval_TV_score"] for cell in endpoint], ddof=1
    ))
    noise_scale = float(np.mean([
        reference_noise[str(size)]["interval_histogram_TV"]
        for size in OBSERVATION_SIZES
    ]))
    improvement = baseline_score - best["mean_interval_TV_score"]
    promising = improvement > max(endpoint_spread, noise_scale)

    result = {
        "experiment": "minimal Bell-legal two-atom archive-moment screen",
        "configuration": {
            "N": N,
            "observation_sizes": OBSERVATION_SIZES,
            "gammas": GAMMAS,
            "C_values_with_q=C/N": C_VALUES,
            "final_trials": FINAL_TRIALS,
            "thinnings": THINNINGS,
            "reference_trials": REFERENCE_TRIALS,
            "seed": SEED,
        },
        "analytic_sampling_identity": (
            "at stage n choose atom s_j with probability proportional to "
            "mu_j(1+s_j)^n, then make a TP birth at p_j=s_j/(1+s_j)"
        ),
        "target_ordering_fraction": target,
        "Minkowski_references": references,
        "Minkowski_split_sample_noise": reference_noise,
        "cells": cells,
        "decision": {
            "baseline_mean_interval_TV": baseline_score,
            "best_interior": {
                "C": best["C"],
                "gamma": best["gamma"],
                "p0": best["p0"],
                "mean_interval_TV": best["mean_interval_TV_score"],
            },
            "absolute_improvement": improvement,
            "endpoint_score_standard_deviation": endpoint_spread,
            "Minkowski_noise_scale": noise_scale,
            "promising_under_prespecified_gate": promising,
            "rule": "improvement must exceed both endpoint spread and reference noise",
        },
    }
    output = HERE / "archive_moment_csg_screen.json"
    output.write_text(json.dumps(result, indent=2), encoding="utf-8")
    print("=== decision ===")
    print(json.dumps(result["decision"], indent=2))
    print("ARCHIVE-MOMENT CSG SCREEN COMPLETE")


if __name__ == "__main__":
    main()
