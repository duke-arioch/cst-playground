"""Euclidean metric control for the identifiable rank-two moment lift."""

from __future__ import annotations

import json
from pathlib import Path

import numpy as np


HERE = Path(__file__).resolve().parent


def main():
    import thinning_rank3_moment_projection as moment

    linear = moment.load("projected_linear_rank2_control", "thinning_projected_rg.py")
    finite = linear.load("finite_region_rank2_control", "finite_csg_interval_region.py")
    symbolic = linear.load("thin_symbolic_rank2_control", "thinning_csg_symbolic.py")
    growth = linear.ExactGrowth(finite, symbolic, 7)
    projector = linear.ThinningProjector(growth, 7)
    rng = np.random.default_rng(moment.SEED + 1000)
    prior = json.loads(
        (HERE / "thinning_rank3_moment_projection.json").read_text(encoding="utf-8")
    )
    quadrature = json.loads(
        (HERE / "thinning_archive_moment_lift.json").read_text(encoding="utf-8")
    )

    rows = []
    for s in moment.S_VALUES:
        source = projector.source_couplings(s, np.zeros(4))
        histogram = projector.thin(source)
        qrow = next(row for row in quadrature["rows"] if row["s"] == s)
        fit = moment.fit_mixture(
            projector,
            histogram,
            2,
            "euclidean",
            s,
            moment.generic_starts(2, s, rng, qrow["rank_2"]),
        )
        primary_cell = next(cell for cell in prior["cells"] if cell["s"] == s)
        primary = next(
            candidate for candidate in primary_cell["fits"]
            if candidate["rank"] == 2 and candidate["scheme"] == "hellinger"
        )
        difference = np.asarray(primary["normalized_log_moments_delta2_to_delta8"]) - np.asarray(
            fit["normalized_log_moments_delta2_to_delta8"]
        )
        row = {
            "s": s,
            "euclidean_fit": fit,
            "Hellinger_Euclidean_max_log_moment_separation": float(
                np.max(np.abs(difference))
            ),
            "Hellinger_Euclidean_delta6_separation": float(abs(difference[4])),
        }
        rows.append(row)
        print(
            f"s={s:.2f}: E-TV={fit['TV']:.3e} weights={np.round(fit['weights'],4)} "
            f"x={np.round(fit['normalized_nodes'],4)} "
            f"delta6-sep={row['Hellinger_Euclidean_delta6_separation']:.3f} "
            f"spread={fit['top_three_log_moment_spread']:.3f}",
            flush=True,
        )

    decision = {
        "maximum_Euclidean_multistart_log_moment_spread": max(
            row["euclidean_fit"]["top_three_log_moment_spread"] for row in rows
        ),
        "maximum_metric_delta6_separation": max(
            row["Hellinger_Euclidean_delta6_separation"] for row in rows
        ),
        "rank2_metric_robust": False,
    }
    decision["rank2_metric_robust"] = bool(
        decision["maximum_Euclidean_multistart_log_moment_spread"] < 0.08
        and decision["maximum_metric_delta6_separation"] < 0.15
    )
    result = {
        "experiment": "rank-two moment-lift metric control",
        "rows": rows,
        "decision": decision,
    }
    (HERE / "thinning_rank2_metric_control.json").write_text(
        json.dumps(result, indent=2), encoding="utf-8"
    )
    print("=== decision ===")
    print(json.dumps(decision, indent=2))
    print("RANK-2 METRIC CONTROL COMPLETE")


if __name__ == "__main__":
    main()
