"""Exact-distribution numerical classification of 4->3 CSG thinning.

Unlabeled closure and fixed points are tested separately at prescribed source
ordering fractions, preventing the antichain boundary from trivializing the
optimization.  State probabilities are exact functions of supplied couplings;
only the continuous constrained search is numerical.
"""

from __future__ import annotations

import importlib.util
import json
import math
from pathlib import Path

import numpy as np
from scipy.optimize import minimize


HERE = Path(__file__).resolve().parent
TARGET_RELATION_DENSITIES = (0.05, 0.1, 0.2, 0.4, 0.7)
STARTS = 18
SEED = 12344321


def load(name, filename):
    spec = importlib.util.spec_from_file_location(name, HERE / filename)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def canonical_groups(symbolic, states):
    codes = sorted({symbolic.canonical_code(state) for state in states})
    index = {code: position for position, code in enumerate(codes)}
    membership = np.asarray([
        index[symbolic.canonical_code(state)] for state in states
    ], dtype=int)
    return codes, membership


def aggregate(probabilities, membership, count):
    return np.bincount(membership, weights=probabilities, minlength=count)


def total_variation(first, second):
    return float(0.5 * np.sum(np.abs(first - second)))


class ThinningMap:
    def __init__(self, finite, symbolic):
        self.states4, self.relations4, self.links4, self.events4 = finite.build_natural_growth(4)
        self.states3, self.relations3, self.links3, self.events3 = finite.build_natural_growth(3)
        self.normalization_residual = 0.0
        codes3, self.membership3 = canonical_groups(symbolic, self.states3[3])
        self.codes = codes3
        self.thinning = np.zeros((len(codes3), len(self.states4[4])), dtype=float)
        child_index = {state: index for index, state in enumerate(self.states3[3])}
        for parent_index, state in enumerate(self.states4[4]):
            for deleted in range(4):
                child = symbolic.delete_vertex(state, deleted)
                natural_index = child_index[child]
                self.thinning[self.membership3[natural_index], parent_index] += 0.25

    def distribution(self, maximum, relations, links, events, couplings):
        probabilities = np.asarray([1.0])
        worst = 0.0
        for n in range(1, maximum):
            event = events[n]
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
        moments = {
            "relation_density": float(np.dot(probabilities, relations[maximum]))
            / math.comb(maximum, 2),
            "link_density": float(np.dot(probabilities, links[maximum]))
            / math.comb(maximum, 2),
            "normalization_residual": worst,
        }
        return probabilities, moments

    def source(self, log_abc):
        couplings = np.concatenate(([1.0], np.exp(log_abc)))
        probabilities, detail = self.distribution(
            4, self.relations4, self.links4, self.events4, couplings
        )
        return self.thinning @ probabilities, detail, couplings

    def target(self, log_xy):
        couplings = np.concatenate(([1.0], np.exp(log_xy)))
        probabilities, _detail = self.distribution(
            3, self.relations3, self.links3, self.events3, couplings
        )
        return aggregate(probabilities, self.membership3, len(self.codes)), couplings


def optimize_at_density(model, density, fixed, seed):
    rng = np.random.default_rng(seed)
    dimension = 3 if fixed else 5

    def unpack(z):
        source_histogram, source_moments, source_couplings = model.source(z[:3])
        target_logs = z[:2] if fixed else z[3:]
        target_histogram, target_couplings = model.target(target_logs)
        return source_histogram, source_moments, source_couplings, target_histogram, target_couplings

    def objective(z):
        source, _moments, _sc, target, _tc = unpack(z)
        difference = source - target
        return float(np.dot(difference, difference))

    def constraint(z):
        return unpack(z)[1]["relation_density"] - density

    starts = []
    # Geometric and broadly nongeometric seeds.
    approximate_s = max(1e-3, min(5.0, density / max(1e-3, 1 - density)))
    geometric = np.log([approximate_s, approximate_s**2, approximate_s**3])
    if fixed:
        starts.append(geometric)
    else:
        starts.append(np.concatenate((geometric, geometric[:2])))
    while len(starts) < STARTS:
        starts.append(rng.uniform(-8, 5, size=dimension))

    candidates = []
    for start in starts:
        fit = minimize(
            objective, start, method="SLSQP",
            bounds=[(-16, 12)] * dimension,
            constraints={"type": "eq", "fun": constraint},
            options={"maxiter": 1600, "ftol": 1e-14},
        )
        unpacked = unpack(fit.x)
        relation_residual = unpacked[1]["relation_density"] - density
        if abs(relation_residual) < 2e-7:
            candidates.append((fit, unpacked))
    if not candidates:
        raise AssertionError(f"no feasible optimization at density {density}")
    fit, unpacked = min(candidates, key=lambda item: item[0].fun)
    source, moments, source_couplings, target, target_couplings = unpacked
    return {
        "success": bool(fit.success),
        "message": str(fit.message),
        "feasible_starts": len(candidates),
        "source_couplings": source_couplings.tolist(),
        "target_couplings": target_couplings.tolist(),
        "source_moments": moments,
        "squared_probability_residual": float(fit.fun),
        "unlabeled_TV": total_variation(source, target),
        "source_unlabeled_probabilities": source.tolist(),
        "target_unlabeled_probabilities": target.tolist(),
    }


def main():
    finite = load("finite_region", "finite_csg_interval_region.py")
    symbolic = load("thin_symbolic", "thinning_csg_symbolic.py")
    model = ThinningMap(finite, symbolic)
    rows = []
    for index, density in enumerate(TARGET_RELATION_DENSITIES):
        closure = optimize_at_density(
            model, density, fixed=False, seed=SEED + index * 1000000
        )
        fixed = optimize_at_density(
            model, density, fixed=True, seed=SEED + index * 1000000 + 500000
        )
        rows.append({
            "relation_density": density,
            "closure": closure,
            "fixed_point": fixed,
        })
        print(
            f"r={density:.2f} closure-TV={closure['unlabeled_TV']:.3e} "
            f"fixed-TV={fixed['unlabeled_TV']:.3e}", flush=True
        )

    closure_passes = [row["closure"]["unlabeled_TV"] < 1e-7 for row in rows]
    fixed_passes = [row["fixed_point"]["unlabeled_TV"] < 1e-7 for row in rows]
    result = {
        "experiment": "exact-distribution numerical 4-to-3 thinning classification",
        "scope": (
            "unlabeled distributions exact at each coupling point; constrained "
            "multistart optimization numerical"
        ),
        "target_relation_densities": TARGET_RELATION_DENSITIES,
        "unlabeled_class_codes": model.codes,
        "rows": rows,
        "decision": {
            "closure_found_at_all_tested_densities": all(closure_passes),
            "fixed_point_found_at_any_nondegenerate_density": any(fixed_passes),
            "closure_pass_vector": closure_passes,
            "fixed_pass_vector": fixed_passes,
            "global_classification_proved": False,
        },
    }
    if model.normalization_residual > 2e-10:
        raise AssertionError("exact probability normalization failed")
    (HERE / "thinning_csg_numeric_classification.json").write_text(
        json.dumps(result, indent=2), encoding="utf-8"
    )
    print("decision:", result["decision"])
    print("THINNING CSG NUMERIC CLASSIFICATION COMPLETE")


if __name__ == "__main__":
    main()
