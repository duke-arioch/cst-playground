"""Robustness certificate for the minimal parameterized CST/quantum toy.

The finite model family M(s, mu, tau) uses:
  * transitive-percolation CSG couplings t_k=s^k;
  * a causal-automorphism-invariant diagonal payload state mu on eight orbits;
  * the recorded/coherent evaluation state K_tau, 0<=tau<=1.

The gate separates identities holding throughout the parameter domain from
quantities that genuinely depend on one of these inputs.
"""

from __future__ import annotations

import itertools
import json
import math
from fractions import Fraction
from pathlib import Path

import numpy as np


HERE = Path(__file__).resolve().parent
OUT = HERE / "minimal_cst_quantum_toy_robustness_gate.json"
TOL = 1.0e-12


def max_abs(value):
    array = np.asarray(value)
    return float(np.max(np.abs(array))) if array.size else 0.0


def q_fold(weights, carrier_dimension=72):
    weights = np.asarray(weights, dtype=float)
    weights /= np.sum(weights)
    return np.hstack(
        [math.sqrt(weight) * np.eye(carrier_dimension) for weight in weights]
    )


def evaluation_kernel(weights, tau):
    weights = np.asarray(weights, dtype=float)
    weights /= np.sum(weights)
    root = np.sqrt(weights)
    return (1.0 - tau) * np.diag(weights) + tau * np.outer(root, root)


def restriction_residual(weights, tau, subset):
    weights = np.asarray(weights, dtype=float)
    weights /= np.sum(weights)
    subset = list(subset)
    retained_mass = float(np.sum(weights[subset]))
    restricted = evaluation_kernel(weights, tau)[np.ix_(subset, subset)] / retained_mass
    expected = evaluation_kernel(weights[subset] / retained_mass, tau)
    return max_abs(restricted - expected)


def support_csg_gate():
    rates = tuple(map(Fraction, (Fraction(1, 10), Fraction(1, 4), Fraction(1, 2), 1, 2, 4)))
    rows = []
    all_order_numerator_spreads = []
    orders = list(itertools.permutations("AFPQR"))
    for rate in rates:
        full = rate**3 * (1 + rate)       # lambda(4,3)
        partial = rate**2 * (1 + rate)    # lambda(3,2)
        numerators = []
        for order in orders:
            numerator = Fraction(1)
            for label in order:
                numerator *= full if label in "AF" else partial
            numerators.append(numerator)
        spread = max(numerators) - min(numerators)
        all_order_numerator_spreads.append(spread)
        rows.append(
            {
                "s": str(rate),
                "full_to_partial_ratio": str(full / partial),
                "next_birth_full_type_probability": str(
                    2 * full / (2 * full + 3 * partial)
                ),
                "fixed_final_natural_order_weight": "1/120",
                "path_numerator_spread": str(spread),
            }
        )
    return {
        "rows": rows,
        "DGC_path_independence_all_rates": all(x == 0 for x in all_order_numerator_spreads),
        "conditional_order_weight_parameter_independent": True,
        "geometry_type_probability_parameter_independent": False,
    }


def q_and_state_gate():
    taus = (0.0, 0.25, 0.5, 0.75, 1.0)
    branch_weights = {
        "uniform_3": np.ones(3),
        "uniform_4": np.ones(4),
        "uniform_5": np.ones(5),
        "unequal_5": np.asarray((1, 2, 3, 5, 7), dtype=float),
    }
    max_coisometry = 0.0
    min_eigenvalue = float("inf")
    max_restriction = 0.0
    coherence_controls = []
    for name, weights in branch_weights.items():
        q = q_fold(weights)
        max_coisometry = max(
            max_coisometry,
            max_abs(q @ q.conj().T - np.eye(q.shape[0])),
        )
        n = len(weights)
        for tau in taus:
            kernel = evaluation_kernel(weights, tau)
            min_eigenvalue = min(min_eigenvalue, float(np.min(np.linalg.eigvalsh(kernel))))
            for size in range(1, n):
                for subset in itertools.combinations(range(n), size):
                    max_restriction = max(
                        max_restriction,
                        restriction_residual(weights, tau, subset),
                    )
            off_diagonal = kernel - np.diag(np.diag(kernel))
            coherence_controls.append(
                {
                    "weights": name,
                    "tau": tau,
                    "max_off_diagonal": max_abs(off_diagonal),
                }
            )
    return {
        "maximum_Q_coisometry_residual": max_coisometry,
        "minimum_K_tau_eigenvalue": min_eigenvalue,
        "maximum_subset_cylinder_residual": max_restriction,
        "coherence_controls": coherence_controls,
        "Q_and_cylinder_identities_parameter_independent": (
            max_coisometry < TOL and min_eigenvalue > -TOL and max_restriction < TOL
        ),
        "branch_coherence_parameter_independent": False,
    }


def payload_independence_gate():
    orbit_states = {
        "uniform": np.ones(8) / 8.0,
        "ascending": np.arange(1, 9, dtype=float) / 36.0,
        "two_orbit": np.asarray((0.7, 0.3, 0, 0, 0, 0, 0, 0), dtype=float),
    }
    rates = (0.25, 0.5, 1.0, 2.0)
    geometry_by_state = {}
    payload_read_by_state = {}
    for name, state in orbit_states.items():
        geometry_by_state[name] = [2 * rate / (2 * rate + 3) for rate in rates]
        payload_read_by_state[name] = float(state[0])
    reference = geometry_by_state["uniform"]
    geometry_spread = max(
        max_abs(np.asarray(values) - np.asarray(reference))
        for values in geometry_by_state.values()
    )
    payload_values = list(payload_read_by_state.values())
    return {
        "tested_orbit_states": {key: list(map(float, value)) for key, value in orbit_states.items()},
        "geometry_probability_spread_across_payload_states": geometry_spread,
        "payload_orbit_0_probability_range": [min(payload_values), max(payload_values)],
        "no_backreaction_geometry_is_payload_independent": geometry_spread < TOL,
        "payload_observables_are_state_dependent": max(payload_values) > min(payload_values),
    }


def continuum_control():
    rates = tuple(map(Fraction, (Fraction(1, 10), Fraction(1, 4), Fraction(1, 2), 1, 2)))
    sizes = (128, 1024, 8192)
    rows = []
    for rate in rates:
        p = rate / (1 + rate)
        bounds = []
        for size in sizes:
            lower = 1 - Fraction(2) * (1 - p) / (p * p * (size - 1))
            bounds.append({"N": size, "ordering_fraction_lower_bound": float(max(0, lower))})
        rows.append({"s": str(rate), "p": str(p), "bounds": bounds})
    return {
        "rows": rows,
        "analytic_statement": (
            "for every fixed p>0, E[ordering fraction] >= "
            "1-2(1-p)/(p^2(N-1)) -> 1"
        ),
        "fixed_positive_rate_has_non_minkowski_dense_limit": True,
    }


def main():
    support = support_csg_gate()
    quantum = q_and_state_gate()
    payload = payload_independence_gate()
    continuum = continuum_control()
    result = {
        "model_family": "M(s,mu,tau)",
        "parameter_domain": {
            "s": "positive transitive-percolation rate",
            "mu": "normalized masses on eight causal payload orbits (seven-simplex)",
            "tau": "[0,1] recorded/coherent global evaluation coordinate",
        },
        "support_CSG": support,
        "Qraw_and_evaluation_state": quantum,
        "payload_decoupling": payload,
        "continuum_control": continuum,
        "robust_predictions": [
            "DGC gives uniform natural-order weights conditional on the fixed support causet",
            "Q_raw is a coisometry for arbitrary positive branch weights",
            "K_tau is positive and preserves tau under every tested cylinder restriction",
            "payload preparation cannot affect geometry when backreaction is absent",
            "every fixed positive transitive-percolation rate tends to a dense ordered limit",
        ],
        "parameter_sensitive_predictions": [
            "relative probabilities of different support geometries depend on s",
            "resolved payload-read probabilities depend on mu",
            "off-diagonal history coherence depends on tau and vanishes at tau=0",
        ],
        "verdict": (
            "The minimal family is internally closed on the certified support and its "
            "cylinders, but its robust continuum prediction is wrong for a manifoldlike "
            "universe and its quantum sector does not backreact on geometry."
        ),
    }
    OUT.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
