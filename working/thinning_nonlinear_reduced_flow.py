"""Nonlinear projected-thinning flow on the minimal two-cumulant closure.

The diagnostic closure is

    log t_k = k log s + C(k,2) A + C(k,3) B.

Here A=delta_2 and B=delta_3-3 delta_2.  For each fixed density scale s, a
source CSG law is thinned uniformly, the complete unlabeled distribution is
projected to the nearest target CSG law, and its first two cumulants define
the next (A,B).  Resetting t_1 to s after the step is an explicit continuum
density-retuning convention, not a consequence of CST.

The gate checks fixed points, local stability, horizon dependence, projection
scheme dependence, and the residual of the two-cumulant lift in the discarded
higher target couplings.
"""

from __future__ import annotations

import importlib.util
import json
import math
from pathlib import Path

import numpy as np
from scipy.optimize import least_squares


HERE = Path(__file__).resolve().parent
N_VALUES = (5, 6, 7)
S_VALUES = (0.01, 0.03, 0.08)
PRIMARY_SCHEME = "hellinger"
CONTROL_SCHEME = "euclidean"
ROOT_STARTS = ((0.0, 0.0), (0.25, 0.0))
ROOT_BOUND = 1.5
JACOBIAN_EPSILON = 0.002
SEED = 20260821


def load(name, filename):
    spec = importlib.util.spec_from_file_location(name, HERE / filename)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def ansatz_logs(size, s, cumulants):
    """Return log(t_1),...,log(t_(size-1))."""
    A, B = (float(value) for value in cumulants)
    return np.asarray([
        k * math.log(s) + math.comb(k, 2) * A + math.comb(k, 3) * B
        for k in range(1, size)
    ])


def extract_cumulants(logs):
    log_t1, log_t2, log_t3 = (float(value) for value in logs[:3])
    A = log_t2 - 2.0 * log_t1
    B = log_t3 - 3.0 * log_t1 - 3.0 * A
    return np.asarray([A, B])


class ReducedMap:
    def __init__(self, projector, s, scheme):
        self.projector = projector
        self.s = float(s)
        self.scheme = scheme
        self.cache = {}

    def evaluate(self, cumulants):
        key = tuple(round(float(value), 11) for value in cumulants)
        if key in self.cache:
            return self.cache[key]
        source_logs = ansatz_logs(
            self.projector.source_size, self.s, cumulants
        )
        source_histogram = self.projector.thin(
            np.concatenate(([1.0], np.exp(source_logs)))
        )
        target_guess = source_logs[:self.projector.target_size - 1]
        geometric = ansatz_logs(
            self.projector.target_size, self.s, (0.0, 0.0)
        )
        fit = self.projector.project(
            source_histogram,
            self.scheme,
            [target_guess, geometric, np.zeros_like(geometric)],
        )
        output = extract_cumulants(fit["logs"])
        output_s = math.exp(float(fit["logs"][0]))
        lifted = ansatz_logs(self.projector.target_size, output_s, output)
        tail = np.asarray(fit["logs"]) - lifted
        detail = {
            "input": np.asarray(cumulants, dtype=float),
            "output": output,
            "output_s": output_s,
            "s_ratio": output_s / self.s,
            "projection_TV": fit["TV"],
            "projection_objective": fit["objective"],
            "projection_success": fit["success"],
            "target_logs": np.asarray(fit["logs"]),
            "closure_tail_RMS": float(np.sqrt(np.mean(tail[3:] ** 2)))
            if len(tail) > 3 else 0.0,
            "closure_full_RMS": float(np.sqrt(np.mean(tail ** 2))),
        }
        self.cache[key] = detail
        return detail

    def residual(self, cumulants):
        detail = self.evaluate(cumulants)
        return detail["output"] - np.asarray(cumulants, dtype=float)


def solve_cell(projector, s, scheme):
    reduced = ReducedMap(projector, s, scheme)
    origin = reduced.evaluate(np.zeros(2))
    fits = []
    for start in ROOT_STARTS:
        fit = least_squares(
            reduced.residual,
            np.asarray(start, dtype=float),
            bounds=(-ROOT_BOUND, ROOT_BOUND),
            max_nfev=45,
            xtol=2e-8,
            ftol=2e-8,
            gtol=2e-8,
        )
        fits.append(fit)
    best = min(fits, key=lambda fit: float(np.linalg.norm(fit.fun)))
    fixed = np.asarray(best.x)
    detail = reduced.evaluate(fixed)
    columns = []
    for direction in range(2):
        offset = np.zeros(2)
        offset[direction] = JACOBIAN_EPSILON
        plus = reduced.evaluate(fixed + offset)["output"]
        minus = reduced.evaluate(fixed - offset)["output"]
        columns.append((plus - minus) / (2.0 * JACOBIAN_EPSILON))
    jacobian = np.column_stack(columns)
    eigenvalues = np.linalg.eigvals(jacobian)
    singular_values = np.linalg.svd(jacobian, compute_uv=False)
    return {
        "N": projector.source_size,
        "s": float(s),
        "scheme": scheme,
        "TP_drift_A_B": origin["output"].tolist(),
        "TP_projection_TV": origin["projection_TV"],
        "fixed_A_B": fixed.tolist(),
        "fixed_u2_u3": (-fixed).tolist(),
        "fixed_residual_norm": float(np.linalg.norm(detail["output"] - fixed)),
        "root_success": bool(best.success),
        "root_message": str(best.message),
        "root_evaluations": int(best.nfev),
        "independent_start_separation": float(np.linalg.norm(fits[0].x - fits[1].x)),
        "at_bound": bool(np.max(np.abs(fixed)) > 0.98 * ROOT_BOUND),
        "fixed_projection_TV": detail["projection_TV"],
        "fixed_projection_success": detail["projection_success"],
        "fixed_s_ratio_before_retuning": detail["s_ratio"],
        "fixed_closure_tail_RMS": detail["closure_tail_RMS"],
        "fixed_closure_full_RMS": detail["closure_full_RMS"],
        "jacobian": jacobian.tolist(),
        "spectral_radius": float(np.max(np.abs(eigenvalues))),
        "largest_singular_value": float(singular_values[0]),
        "eigenvalues": [
            {"real": float(value.real), "imaginary": float(value.imag)}
            for value in eigenvalues
        ],
        "map_evaluations": len(reduced.cache),
    }


def main():
    linear = load("projected_linear", "thinning_projected_rg.py")
    finite = linear.load("finite_region_nonlinear", "finite_csg_interval_region.py")
    symbolic = linear.load("thin_symbolic_nonlinear", "thinning_csg_symbolic.py")
    growth = linear.ExactGrowth(finite, symbolic, max(N_VALUES))

    cells = []
    for N in N_VALUES:
        projector = linear.ThinningProjector(growth, N)
        schemes = (PRIMARY_SCHEME, CONTROL_SCHEME) if N == max(N_VALUES) else (PRIMARY_SCHEME,)
        for s in S_VALUES:
            for scheme in schemes:
                cell = solve_cell(projector, s, scheme)
                cells.append(cell)
                print(
                    f"N={N} s={s:.3f} {scheme}: "
                    f"fixed={np.round(cell['fixed_A_B'], 5)} "
                    f"rho={cell['spectral_radius']:.4f} "
                    f"tail={cell['fixed_closure_tail_RMS']:.2e} "
                    f"res={cell['fixed_residual_norm']:.2e}",
                    flush=True,
                )

    primary = [cell for cell in cells if cell["scheme"] == PRIMARY_SCHEME]
    controls = [cell for cell in cells if cell["scheme"] == CONTROL_SCHEME]
    paired = []
    for control in controls:
        match = next(
            cell for cell in primary
            if cell["N"] == control["N"] and cell["s"] == control["s"]
        )
        paired.append({
            "N": control["N"],
            "s": control["s"],
            "fixed_point_separation": float(np.linalg.norm(
                np.asarray(match["fixed_A_B"]) - np.asarray(control["fixed_A_B"])
            )),
        })

    decision = {
        "all_primary_roots_resolved": all(
            cell["fixed_residual_norm"] < 2e-5 and not cell["at_bound"]
            for cell in primary
        ),
        "all_primary_locally_attractive": all(
            cell["spectral_radius"] < 1.0 for cell in primary
        ),
        "maximum_primary_tail_RMS": max(
            cell["fixed_closure_tail_RMS"] for cell in primary
        ),
        "maximum_independent_start_separation": max(
            cell["independent_start_separation"] for cell in primary
        ),
        "maximum_metric_fixed_point_separation_at_N7": max(
            row["fixed_point_separation"] for row in paired
        ),
        "nonlinear_reduced_trajectory_established": False,
    }
    # Predeclared robustness thresholds.  The final flag is deliberately strict:
    # roots, attraction, ansatz closure, starts and metric must all agree.
    decision["nonlinear_reduced_trajectory_established"] = bool(
        decision["all_primary_roots_resolved"]
        and decision["all_primary_locally_attractive"]
        and decision["maximum_primary_tail_RMS"] < 0.08
        and decision["maximum_independent_start_separation"] < 0.03
        and decision["maximum_metric_fixed_point_separation_at_N7"] < 0.08
    )
    result = {
        "experiment": "nonlinear projected thinning on two-cumulant closure",
        "ansatz": "log t_k=k log s+C(k,2)A+C(k,3)B",
        "coordinate_translation": "u2=-A, u3=-B in general_positive_csg_search.py",
        "density_rule": (
            "t1 is reset to the externally selected s after every map; "
            "the unretuned output ratio is recorded"
        ),
        "configuration": {
            "N_values": N_VALUES,
            "s_values": S_VALUES,
            "primary_scheme": PRIMARY_SCHEME,
            "control_scheme_at_N7": CONTROL_SCHEME,
            "root_starts": ROOT_STARTS,
            "root_bound": ROOT_BOUND,
            "jacobian_epsilon": JACOBIAN_EPSILON,
            "seed": SEED,
        },
        "cells": cells,
        "metric_comparisons": paired,
        "controls": {
            "normalization_residual": growth.normalization_residual,
            "projection_failure_count": sum(
                int(not cell["fixed_projection_success"]) for cell in cells
            ),
        },
        "decision": decision,
    }
    (HERE / "thinning_nonlinear_reduced_flow.json").write_text(
        json.dumps(result, indent=2), encoding="utf-8"
    )
    print("=== decision ===")
    print(json.dumps(decision, indent=2))
    print("NONLINEAR REDUCED FLOW COMPLETE")


if __name__ == "__main__":
    main()
