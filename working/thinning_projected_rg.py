"""Linearized uniform-thinning plus best-CSG projection near the TP ray.

Source transverse coordinates are delta_k=log(t_k)-k log(t_1).  For an
N->N-1 step we perturb delta_2,...,delta_(N-2), hold the discarded top source
direction delta_(N-1)=0, thin uniformly, and project the complete unlabeled
distribution onto an (N-1)-element CSG law.  Hellinger and Euclidean
probability metrics are both used to expose projection-scheme dependence.
"""

from __future__ import annotations

import importlib.util
import json
import math
import sys
from pathlib import Path

import numpy as np
import sympy as sp
from scipy.optimize import minimize


HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(ROOT))
from fastdp import canon_poset


SOURCE_SIZES = (4, 5, 6, 7)
S_VALUES = (0.02, 0.05, 0.1)
EPSILONS = (0.02, 0.04)
SCHEMES = ("hellinger", "euclidean")
SEED = 20260820


def load(name, filename):
    spec = importlib.util.spec_from_file_location(name, HERE / filename)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def relation_mask(ancestors):
    n = len(ancestors)
    mask = 0
    for child, past in enumerate(ancestors):
        for parent in range(child):
            if past & (1 << parent):
                mask |= 1 << (parent * n + child)
    return mask


def unlabeled_membership(states):
    canonical = []
    for state in states:
        mask, _permutation, _automorphisms = canon_poset(
            relation_mask(state), len(state)
        )
        canonical.append(mask)
    codes = sorted(set(canonical))
    index = {code: position for position, code in enumerate(codes)}
    return codes, np.asarray([index[code] for code in canonical], dtype=np.int32)


class ExactGrowth:
    def __init__(self, finite, symbolic, maximum):
        self.states, self.relations, self.links, self.events = finite.build_natural_growth(maximum)
        self.symbolic = symbolic
        self.maximum = maximum
        self.normalization_residual = 0.0

    def probabilities(self, maximum, couplings):
        probabilities = np.asarray([1.0])
        worst = 0.0
        for n in range(1, maximum):
            event = self.events[n]
            denominator = sum(
                math.comb(n, k) * couplings[k] for k in range(n + 1)
            )
            weights = np.empty(len(event["parent"]), dtype=float)
            for index, (varpi, maxima) in enumerate(zip(event["varpi"], event["maxima"])):
                varpi = int(varpi)
                maxima = int(maxima)
                weights[index] = sum(
                    math.comb(varpi - maxima, k - maxima) * couplings[k]
                    for k in range(maxima, varpi + 1)
                ) / denominator
            probabilities = probabilities[event["parent"]] * weights
            worst = max(worst, abs(float(np.sum(probabilities)) - 1.0))
        self.normalization_residual = max(self.normalization_residual, worst)
        return probabilities


class ThinningProjector:
    def __init__(self, growth, source_size):
        self.growth = growth
        self.source_size = source_size
        self.target_size = source_size - 1
        target_states = growth.states[self.target_size]
        self.codes, self.target_membership = unlabeled_membership(target_states)
        target_index = {state: index for index, state in enumerate(target_states)}
        deletion_groups = np.empty(
            (len(growth.states[source_size]), source_size), dtype=np.int32
        )
        for parent_index, state in enumerate(growth.states[source_size]):
            for deleted in range(source_size):
                child = growth.symbolic.delete_vertex(state, deleted)
                natural_index = target_index[child]
                deletion_groups[parent_index, deleted] = self.target_membership[natural_index]
        self.deletion_groups = deletion_groups

    def source_couplings(self, s, delta):
        maximum_k = self.source_size - 1
        logs = np.asarray([k * math.log(s) for k in range(1, maximum_k + 1)])
        # delta contains k=2,...,N-2.  The highest source direction stays on TP.
        logs[1:maximum_k - 1] += delta
        return np.concatenate(([1.0], np.exp(logs)))

    def thin(self, couplings):
        probabilities = self.growth.probabilities(self.source_size, couplings)
        repeated = np.repeat(probabilities / self.source_size, self.source_size)
        histogram = np.bincount(
            self.deletion_groups.ravel(), weights=repeated, minlength=len(self.codes)
        )
        histogram /= np.sum(histogram)
        return histogram

    def target_histogram(self, log_couplings):
        couplings = np.concatenate(([1.0], np.exp(log_couplings)))
        probabilities = self.growth.probabilities(self.target_size, couplings)
        histogram = np.bincount(
            self.target_membership, weights=probabilities, minlength=len(self.codes)
        )
        histogram /= np.sum(histogram)
        return histogram

    @staticmethod
    def distance(first, second, scheme):
        if scheme == "hellinger":
            return float(0.5 * np.sum((np.sqrt(first) - np.sqrt(second)) ** 2))
        if scheme == "euclidean":
            difference = first - second
            return float(np.dot(difference, difference))
        raise ValueError(scheme)

    def project(self, source_histogram, scheme, starts):
        def objective(log_couplings):
            return self.distance(
                source_histogram, self.target_histogram(log_couplings), scheme
            )

        fits = []
        for start in starts:
            fit = minimize(
                objective, start, method="L-BFGS-B",
                bounds=[(-30, 12)] * (self.target_size - 1),
                options={"maxiter": 900, "ftol": 1e-15, "gtol": 1e-9},
            )
            fits.append(fit)
        best = min(fits, key=lambda fit: fit.fun)
        target = self.target_histogram(best.x)
        return {
            "logs": best.x,
            "success": bool(best.success),
            "message": str(best.message),
            "objective": float(best.fun),
            "TV": float(0.5 * np.sum(np.abs(source_histogram - target))),
            "couplings": np.concatenate(([1.0], np.exp(best.x))),
        }

    @staticmethod
    def transverse(log_couplings):
        return np.asarray([
            log_couplings[k - 1] - k * log_couplings[0]
            for k in range(2, len(log_couplings) + 1)
        ])


def analytic_control():
    symbolic_result = json.loads(
        (HERE / "thinning_csg_symbolic.json").read_text(encoding="utf-8")
    )
    a, b, c, s, delta = sp.symbols("a b c s delta", positive=True)
    x = sp.sympify(
        symbolic_result["diagonal_reconstruction"]["x"],
        locals={"a": a, "b": b, "c": c},
    )
    y = sp.sympify(
        symbolic_result["diagonal_reconstruction"]["y"],
        locals={"a": a, "b": b, "c": c},
    )
    substitutions = {a: s, b: s**2 * sp.exp(delta), c: s**3}
    transverse = sp.log(y.subs(substitutions)) - 2 * sp.log(x.subs(substitutions))
    jacobian = sp.factor(sp.diff(transverse, delta).subs(delta, 0))
    drift = sp.factor(transverse.subs(delta, 0))
    return {
        "scheme": "diagonal probability reconstruction",
        "jacobian_exact": str(jacobian),
        "jacobian_sparse_series": str(sp.series(jacobian, s, 0, 5)),
        "TP_transverse_drift_sparse_series": str(sp.series(drift, s, 0, 5)),
    }


def run_cell(projector, s, scheme, rng):
    dimension = projector.source_size - 3
    zero = np.zeros(dimension)
    source_histograms = {("base", 0.0, 0): projector.thin(
        projector.source_couplings(s, zero)
    )}
    for epsilon in EPSILONS:
        for direction in range(dimension):
            for sign in (-1, 1):
                delta = zero.copy()
                delta[direction] = sign * epsilon
                source_histograms[("perturb", epsilon, sign * (direction + 1))] = projector.thin(
                    projector.source_couplings(s, delta)
                )

    geometric_start = np.asarray([
        k * math.log(s) for k in range(1, projector.target_size)
    ])
    base = projector.project(
        source_histograms[("base", 0.0, 0)], scheme,
        [geometric_start, np.zeros_like(geometric_start),
         geometric_start + rng.normal(0, 0.5, len(geometric_start))],
    )
    base_transverse = projector.transverse(base["logs"])
    jacobians = {}
    projection_failures = int(not base["success"])
    for epsilon in EPSILONS:
        jacobian = np.empty((dimension, dimension), dtype=float)
        for direction in range(dimension):
            outputs = []
            for sign in (-1, 1):
                key = ("perturb", epsilon, sign * (direction + 1))
                fit = projector.project(
                    source_histograms[key], scheme,
                    [base["logs"], geometric_start],
                )
                projection_failures += int(not fit["success"])
                outputs.append(projector.transverse(fit["logs"])[0:dimension])
            jacobian[:, direction] = (outputs[1] - outputs[0]) / (2 * epsilon)
        singular_values = np.linalg.svd(jacobian, compute_uv=False)
        eigenvalues = np.linalg.eigvals(jacobian)
        jacobians[str(epsilon)] = {
            "matrix": jacobian.tolist(),
            "singular_values": singular_values.tolist(),
            "largest_singular_value": float(singular_values[0]),
            "eigenvalues": [
                {"real": float(value.real), "imaginary": float(value.imag)}
                for value in eigenvalues
            ],
            "spectral_radius": float(np.max(np.abs(eigenvalues))),
        }
    first = np.asarray(jacobians[str(EPSILONS[0])]["matrix"])
    second = np.asarray(jacobians[str(EPSILONS[1])]["matrix"])
    return {
        "source_size": projector.source_size,
        "target_size": projector.target_size,
        "s": s,
        "scheme": scheme,
        "transverse_dimension": dimension,
        "highest_source_direction_held_geometric": projector.source_size - 1,
        "baseline_projection": {
            "success": base["success"],
            "objective": base["objective"],
            "TV": base["TV"],
            "projected_couplings": base["couplings"].tolist(),
            "transverse_drift": base_transverse[0:dimension].tolist(),
        },
        "jacobians": jacobians,
        "step_size_matrix_difference_Frobenius": float(np.linalg.norm(first - second)),
        "projection_failure_count": projection_failures,
    }


def main():
    finite = load("finite_region", "finite_csg_interval_region.py")
    symbolic = load("thin_symbolic", "thinning_csg_symbolic.py")
    growth = ExactGrowth(finite, symbolic, max(SOURCE_SIZES))
    rng = np.random.default_rng(SEED)
    cells = []
    for source_size in SOURCE_SIZES:
        projector = ThinningProjector(growth, source_size)
        print(
            f"N={source_size}->{source_size-1}: "
            f"{len(growth.states[source_size])} natural source states, "
            f"{len(projector.codes)} unlabeled target states",
            flush=True,
        )
        for s in S_VALUES:
            for scheme in SCHEMES:
                cell = run_cell(projector, s, scheme, rng)
                cells.append(cell)
                primary = cell["jacobians"][str(EPSILONS[0])]
                print(
                    f"  s={s:.2f} {scheme}: TV={cell['baseline_projection']['TV']:.2e} "
                    f"sigma={primary['largest_singular_value']:.4f} "
                    f"stepdiff={cell['step_size_matrix_difference_Frobenius']:.2e}",
                    flush=True,
                )

    paired = []
    for source_size in SOURCE_SIZES:
        for s in S_VALUES:
            selected = {
                cell["scheme"]: cell for cell in cells
                if cell["source_size"] == source_size and cell["s"] == s
            }
            matrices = {
                scheme: np.asarray(cell["jacobians"][str(EPSILONS[0])]["matrix"])
                for scheme, cell in selected.items()
            }
            paired.append({
                "source_size": source_size,
                "s": s,
                "scheme_matrix_difference_Frobenius": float(
                    np.linalg.norm(matrices["hellinger"] - matrices["euclidean"])
                ),
                "hellinger_largest_singular_value": selected["hellinger"]
                ["jacobians"][str(EPSILONS[0])]["largest_singular_value"],
                "euclidean_largest_singular_value": selected["euclidean"]
                ["jacobians"][str(EPSILONS[0])]["largest_singular_value"],
            })

    maximum_baseline_tv = max(
        cell["baseline_projection"]["TV"] for cell in cells
    )
    maximum_step_difference = max(
        cell["step_size_matrix_difference_Frobenius"] for cell in cells
    )
    maximum_scheme_difference = max(
        row["scheme_matrix_difference_Frobenius"] for row in paired
    )
    result = {
        "experiment": "linearized uniform-thinning plus best-CSG projection",
        "analytic_4_to_3_control": analytic_control(),
        "configuration": {
            "source_sizes": SOURCE_SIZES,
            "s_values": S_VALUES,
            "finite_difference_epsilons": EPSILONS,
            "projection_schemes": SCHEMES,
            "transverse_coordinates": "delta_k=log(t_k)-k log(t_1)",
            "top_direction_rule": "delta_(N-1)=0 in source",
        },
        "cells": cells,
        "scheme_comparisons": paired,
        "controls": {
            "maximum_baseline_projection_TV": maximum_baseline_tv,
            "maximum_step_size_matrix_difference_Frobenius": maximum_step_difference,
            "maximum_scheme_matrix_difference_Frobenius": maximum_scheme_difference,
            "normalization_residual": growth.normalization_residual,
            "projection_failure_count": sum(
                cell["projection_failure_count"] for cell in cells
            ),
        },
    }
    (HERE / "thinning_projected_rg.json").write_text(
        json.dumps(result, indent=2), encoding="utf-8"
    )
    print("=== projected RG controls ===")
    print(json.dumps(result["controls"], indent=2))
    print("THINNING PROJECTED RG COMPLETE")


if __name__ == "__main__":
    main()
