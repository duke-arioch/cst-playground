"""Combine the d=4 continuum trajectory with the Bell-local star archive mode."""

from __future__ import annotations

import json
import math
from pathlib import Path

import numpy as np


HERE = Path(__file__).resolve().parent


def linear_fit(x, y):
    x = np.asarray(x, dtype=float)
    y = np.asarray(y, dtype=float)
    design = np.column_stack((x, np.ones_like(x)))
    slope, intercept = np.linalg.lstsq(design, y, rcond=None)[0]
    predicted = design @ np.asarray([slope, intercept])
    residual = float(np.sum((y - predicted) ** 2))
    total = float(np.sum((y - np.mean(y)) ** 2))
    return {
        "slope": float(slope),
        "intercept": float(intercept),
        "R_squared": 1.0 - residual / total,
    }


def main():
    continuum = json.loads(
        (HERE / "transitive_percolation_continuum_gate.json").read_text(
            encoding="utf-8"
        )
    )
    large = json.loads(
        (HERE / "transitive_percolation_largeN_validation.json").read_text(
            encoding="utf-8"
        )
    )

    rows = []
    for row in continuum["trajectories"]["4"]["rows"]:
        ensemble = row["coarse_ensemble"]
        rows.append({
            "N": row["N"],
            "p": row["p"],
            "m": ensemble["Hasse_parent_count"]["mean_conditioned_nonzero"],
            "theta_A_half": ensemble["theta_running_for_star_mode"]["A=1/2"],
            "theta_A_quarter": ensemble["theta_running_for_star_mode"]["A=1/4"],
        })
    for row in large["rows"]:
        ensemble = row["ensemble"]["40"]
        rows.append({
            "N": row["N"],
            "p": row["tuned_p"],
            "m": ensemble["Hasse_parent_count"]["mean_conditioned_nonzero"],
            "theta_A_half": ensemble["theta_running_for_star_mode"]["A=1/2"],
            "theta_A_quarter": ensemble["theta_running_for_star_mode"]["A=1/4"],
        })
    rows.sort(key=lambda row: row["N"])

    for row in rows:
        row["N_times_p"] = row["N"] * row["p"]
        row["N_times_q_A_half"] = (
            row["N_times_p"] * (1.0 - row["theta_A_half"])
        )
        row["N_times_q_A_quarter"] = (
            row["N_times_p"] * (1.0 - row["theta_A_quarter"])
        )

    log_n = [math.log(row["N"]) for row in rows]
    inverse_log_n = [1.0 / value for value in log_n]
    geometry_fit = linear_fit(log_n, [row["N_times_p"] for row in rows])
    star_fit = linear_fit(log_n, [row["m"] for row in rows])
    star_geometry_fit = linear_fit(
        [row["N_times_p"] for row in rows], [row["m"] for row in rows]
    )
    q_half_fit = linear_fit(
        inverse_log_n, [row["N_times_q_A_half"] for row in rows]
    )
    q_quarter_fit = linear_fit(
        inverse_log_n, [row["N_times_q_A_quarter"] for row in rows]
    )

    result = {
        "experiment": "continuum geometry to M9-visible archive scaling",
        "dimension": 4,
        "rows": rows,
        "fits": {
            "geometry": {
                "formula": "N p(N)=a log(N)+b",
                **geometry_fit,
            },
            "Bell_local_Hasse_parent_count": {
                "formula": "E[m|m>0]=alpha log(N)+beta",
                **star_fit,
            },
            "star_geometry_relation": {
                "formula": "E[m|m>0]=u Np+v",
                **star_geometry_fit,
            },
            "M9_visible_q_A_half": {
                "formula": "Nq=C+B/log(N)",
                "asymptotic_C": q_half_fit["intercept"],
                "B": q_half_fit["slope"],
                "R_squared": q_half_fit["R_squared"],
            },
            "M9_visible_q_A_quarter": {
                "formula": "Nq=C+B/log(N)",
                "asymptotic_C": q_quarter_fit["intercept"],
                "B": q_quarter_fit["slope"],
                "R_squared": q_quarter_fit["R_squared"],
            },
        },
        "analytic_chain": [
            "p(N)=Theta(log(N)/N) along fixed 4D ordering fraction",
            "m(N)=Theta(log(N)) for the Bell-local newborn Hasse star",
            "holding E[c^m|m>0]=A with c=(9theta-1)/8 forces 1-theta=Theta(1/log(N))",
            "therefore q=p(1-theta)=Theta(1/N)",
        ],
        "assumption_boundary": {
            "derived": (
                "the measured p and m scaling and the exact star Fourier law c^m"
            ),
            "additional_continuum_condition": (
                "choose a nonzero retained scalar archive mode A"
            ),
            "not_selected": (
                "the value of A, so the limiting coefficient C in q~C/N remains free"
            ),
            "covariance_note": (
                "m is the precursor maximal-parent count and is Bell-local; no "
                "birth-label block length is used"
            ),
        },
        "interpretation": (
            "the geometry and decoration run oppositely: relations become rarer "
            "while present links become increasingly zero-mark biased, leaving a "
            "finite O(1) number Nq of M9-visible nontrivial activations per stage"
        ),
    }

    if geometry_fit["R_squared"] < 0.99:
        raise AssertionError("geometric log-over-N scaling is not stable")
    if star_fit["R_squared"] < 0.99:
        raise AssertionError("Bell-local parent count is not logarithmic")
    if star_geometry_fit["R_squared"] < 0.99:
        raise AssertionError("parent count is not tied to Np")
    if not all(
        right["theta_A_half"] > left["theta_A_half"]
        for left, right in zip(rows, rows[1:])
    ):
        raise AssertionError("theta running is not monotone")

    output = HERE / "continuum_archive_scaling.json"
    output.write_text(json.dumps(result, indent=2), encoding="utf-8")
    print("=== continuum geometry / archive scaling ===")
    print(
        "Np ~ a logN+b       : "
        f"a={geometry_fit['slope']:.4f}, R2={geometry_fit['R_squared']:.5f}"
    )
    print(
        "m ~ alpha logN+beta : "
        f"alpha={star_fit['slope']:.4f}, R2={star_fit['R_squared']:.5f}"
    )
    print(
        "m ~ u Np+v          : "
        f"u={star_geometry_fit['slope']:.4f}, R2={star_geometry_fit['R_squared']:.5f}"
    )
    print(
        "q scaling            : p(1-theta)=Theta(1/N); "
        f"C_A=1/2~{q_half_fit['intercept']:.3f}"
    )
    print("CONTINUUM/ARCHIVE SCALING PASSES")


if __name__ == "__main__":
    main()
