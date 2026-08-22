"""Triangular reconstruction of N=7 CSG couplings from P(R=L=k).

For a final causet with R=L, every newborn precursor is an antichain, hence
lambda(varpi,varpi)=t_varpi.  The unnormalized probability of the causet is a
monomial in the t_k.  At total relation count k, the summed polynomial is
linear in t_k and otherwise involves only t_1,...,t_(k-1).  Therefore the
ratios P(R=L=k)/P(R=L=0) recursively determine every finite-horizon coupling.
"""

from __future__ import annotations

import importlib.util
import json
import math
from collections import Counter
from pathlib import Path

import numpy as np


HERE = Path(__file__).resolve().parent
N = 7
PAIR_COUNT = math.comb(N, 2)
BOOTSTRAP_REPLICATES = 5000


def load(name, filename):
    spec = importlib.util.spec_from_file_location(name, HERE / filename)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def monomial_inventory(states, relations, links):
    inventory = {k: Counter() for k in range(N)}
    for state, relation_count, link_count in zip(
        states[N], relations[N], links[N]
    ):
        relation_count = int(relation_count)
        if relation_count != int(link_count) or relation_count >= N:
            continue
        exponents = [0] * (N - 1)
        for child in range(1, N):
            varpi = state[child].bit_count()
            if varpi:
                exponents[varpi - 1] += 1
        if sum((index + 1) * value for index, value in enumerate(exponents)) != relation_count:
            raise AssertionError("diagonal monomial degree mismatch")
        inventory[relation_count][tuple(exponents)] += 1
    return inventory


def polynomial_value(polynomial, couplings, omit_k=None):
    total = 0.0
    for exponents, multiplicity in polynomial.items():
        if omit_k is not None and exponents[omit_k - 1]:
            continue
        monomial = float(multiplicity)
        for index, exponent in enumerate(exponents, start=1):
            monomial *= couplings[index] ** exponent
        total += monomial
    return total


def reconstruct(inventory, diagonal_probabilities):
    p0 = diagonal_probabilities[0]
    couplings = np.zeros(N, dtype=float)
    couplings[0] = 1.0
    rows = []
    for k in range(1, N):
        ratio = diagonal_probabilities[k] / p0
        polynomial = inventory[k]
        coefficient = 0.0
        lower = 0.0
        for exponents, multiplicity in polynomial.items():
            if exponents[k - 1]:
                if exponents[k - 1] != 1 or sum(exponents) != 1:
                    raise AssertionError("t_k did not enter triangularly")
                coefficient += multiplicity
            else:
                monomial = float(multiplicity)
                for index, exponent in enumerate(exponents, start=1):
                    monomial *= couplings[index] ** exponent
                lower += monomial
        couplings[k] = (ratio - lower) / coefficient
        rows.append({
            "k": k,
            "target_probability": diagonal_probabilities[k],
            "target_ratio_to_antichain": ratio,
            "lower_coupling_contribution": lower,
            "linear_coefficient_of_t_k": coefficient,
            "reconstructed_t_k": couplings[k],
            "positive": bool(couplings[k] >= 0),
            "monomial_count": int(sum(polynomial.values())),
            "monomial_types": len(polynomial),
        })
    return couplings, rows


def predicted_antichain_probability(couplings):
    normalization = 1.0
    for n in range(1, N):
        normalization *= sum(
            math.comb(n, k) * couplings[k] for k in range(n + 1)
        )
    return 1.0 / normalization


def histogram_from_moment_map(moment_map, relations, links, couplings):
    detail = moment_map.evaluate_t(couplings, return_distribution=True)
    probabilities = detail.pop("probabilities")
    size = (PAIR_COUNT + 1) ** 2
    indices = relations[N].astype(int) * (PAIR_COUNT + 1) + links[N].astype(int)
    histogram = np.bincount(indices, weights=probabilities, minlength=size)
    return histogram, detail


def main():
    finite = load("finite_region", "finite_csg_interval_region.py")
    joint = load("joint_hist", "finite_csg_joint_histogram.py")
    previous = json.loads(
        (HERE / "finite_csg_joint_histogram.json").read_text(encoding="utf-8")
    )
    states, relations, links, events = finite.build_natural_growth(N)
    inventory = monomial_inventory(states, relations, links)

    target = np.zeros((PAIR_COUNT + 1) ** 2, dtype=float)
    for row in previous["Minkowski_target"]["support"]:
        target[row["relations"] * (PAIR_COUNT + 1) + row["links"]] = row["probability"]
    target /= np.sum(target)
    diagonal = np.asarray([
        target[k * (PAIR_COUNT + 1) + k] for k in range(N)
    ])
    if np.any(diagonal <= 0):
        raise AssertionError("sampled Minkowski diagonal lacks reconstruction support")
    couplings, rows = reconstruct(inventory, diagonal)

    positivity_failure = next(
        (row for row in rows if not row["positive"]), None
    )
    # A negative reconstructed coupling is already the certificate.  For
    # diagnostic purposes, clip it to zero and show the closest boundary
    # prediction obtained while retaining the earlier reconstructed values.
    clipped = np.maximum(couplings, 0.0)
    moment_map = finite.ExactMomentMap(relations, links, events)
    clipped_histogram, clipped_moments = histogram_from_moment_map(
        moment_map, relations, links, clipped
    )
    clipped_tv = joint.total_variation(clipped_histogram, target)
    model_diagonal = np.asarray([
        clipped_histogram[k * (PAIR_COUNT + 1) + k] for k in range(N)
    ])

    p0 = diagonal[0]
    # Binomial standard errors are sufficient to show the scale of the first
    # sign violation; a full correlated confidence certificate is not claimed.
    trials = previous["Minkowski_target"]["trials"]
    for row in rows:
        p = row["target_probability"]
        row["target_probability_binomial_standard_error"] = math.sqrt(
            p * (1.0 - p) / trials
        )
    p0_standard_error = math.sqrt(p0 * (1.0 - p0) / trials)
    p0_residual = float(model_diagonal[0] - p0)

    # Propagate the correlated multinomial uncertainty of every diagonal bin
    # through the full triangular reconstruction and normalization equation.
    rng = np.random.default_rng(314159265)
    category_probabilities = np.concatenate((diagonal, [1.0 - np.sum(diagonal)]))
    bootstrap_residuals = []
    bootstrap_negative = 0
    for _ in range(BOOTSTRAP_REPLICATES):
        sampled = rng.multinomial(trials, category_probabilities) / trials
        sampled_couplings, _sampled_rows = reconstruct(inventory, sampled[:N])
        bootstrap_negative += int(np.any(sampled_couplings[1:] < 0))
        bootstrap_residuals.append(
            predicted_antichain_probability(sampled_couplings) - sampled[0]
        )
    bootstrap_residuals = np.asarray(bootstrap_residuals, dtype=float)
    bootstrap_summary = {
        "replicates": BOOTSTRAP_REPLICATES,
        "mean_residual": float(np.mean(bootstrap_residuals)),
        "standard_deviation": float(np.std(bootstrap_residuals, ddof=1)),
        "mean_in_standard_deviations_from_zero": float(
            np.mean(bootstrap_residuals) / np.std(bootstrap_residuals, ddof=1)
        ),
        "quantiles_0.05_2.5_97.5_99.95_percent": np.quantile(
            bootstrap_residuals, [0.0005, 0.025, 0.975, 0.9995]
        ).tolist(),
        "fraction_negative": float(np.mean(bootstrap_residuals < 0)),
        "fraction_with_negative_reconstructed_coupling": (
            bootstrap_negative / BOOTSTRAP_REPLICATES
        ),
    }
    bootstrap_excludes_zero = bootstrap_summary[
        "quantiles_0.05_2.5_97.5_99.95_percent"
    ][-1] < 0

    result = {
        "experiment": "triangular finite-CSG diagonal positivity certificate",
        "identity": (
            "P(R=L=k)/P(R=L=0)=F_k(t1,...,tk), with F_k linear in tk"
        ),
        "N": N,
        "Minkowski_trials": trials,
        "target_diagonal_probabilities_k0_to_k6": diagonal.tolist(),
        "reconstruction": rows,
        "reconstructed_couplings_t0_to_t6": couplings.tolist(),
        "first_positivity_failure": positivity_failure,
        "normalization_equation": {
            "target_antichain_probability": p0,
            "predicted_antichain_probability_after_ratio_reconstruction": float(model_diagonal[0]),
            "residual": p0_residual,
            "target_binomial_standard_error": p0_standard_error,
            "absolute_residual_in_standard_errors": abs(p0_residual) / p0_standard_error,
            "model_diagonal_probabilities_k0_to_k6": model_diagonal.tolist(),
            "multinomial_bootstrap": bootstrap_summary,
        },
        "clipped_boundary_control": {
            "couplings": clipped.tolist(),
            "TV_to_Minkowski_joint_histogram": clipped_tv,
            "moments": clipped_moments,
            "note": "diagnostic only; clipping changes later triangular equations",
        },
        "decision": {
            "Minkowski_diagonal_reproducible_within_five_standard_errors": (
                positivity_failure is None
                and abs(p0_residual) <= 5 * p0_standard_error
            ),
            "finite_N_positive_CSG_diagonal_obstruction_found": positivity_failure is not None,
            "finite_N_CSG_diagonal_normalization_obstruction_found": (
                abs(p0_residual) > 5 * p0_standard_error
            ),
            "sampling_uncertainty_fully_certified": False,
            "multinomial_bootstrap_99.9_percent_interval_excludes_zero": (
                bootstrap_excludes_zero
            ),
            "bare_N7_Minkowski_diagonal_no_go_supported": (
                positivity_failure is not None or bootstrap_excludes_zero
            ),
            "randomly_thinned_large_N_CSG_no_go_proved": False,
            "infinite_N_no_go_proved": False,
        },
    }
    if moment_map.last_normalization_residual > 2e-10:
        raise AssertionError("clipped CSG control failed normalization")
    (HERE / "finite_csg_diagonal_certificate.json").write_text(
        json.dumps(result, indent=2), encoding="utf-8"
    )
    print("=== triangular finite-CSG diagonal reconstruction ===")
    for row in rows:
        print(
            f"k={row['k']} t_k={row['reconstructed_t_k']:+.8f} "
            f"positive={row['positive']}"
        )
    print("first positivity failure:", positivity_failure)
    print(
        "antichain target/predicted/residual-z:", p0, model_diagonal[0],
        p0_residual / p0_standard_error,
    )
    print("bootstrap residual:", bootstrap_summary)
    print("clipped joint TV:", clipped_tv)
    print("FINITE CSG DIAGONAL CERTIFICATE COMPLETE")


if __name__ == "__main__":
    main()
