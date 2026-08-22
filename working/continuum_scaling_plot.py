"""Plot the continuum and geometry/archive scaling diagnostics."""

from __future__ import annotations

import json
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np


HERE = Path(__file__).resolve().parent


def main():
    continuum = json.loads(
        (HERE / "transitive_percolation_continuum_gate.json").read_text(encoding="utf-8")
    )
    large = json.loads(
        (HERE / "transitive_percolation_largeN_validation.json").read_text(encoding="utf-8")
    )
    scaling = json.loads(
        (HERE / "continuum_archive_scaling.json").read_text(encoding="utf-8")
    )

    figure, axes = plt.subplots(1, 3, figsize=(14.5, 4.2))

    for dimension, color in ((2, "#4C78A8"), (3, "#F58518"), (4, "#54A24B")):
        rows = continuum["trajectories"][str(dimension)]["rows"]
        n = np.asarray([row["N"] for row in rows], dtype=float)
        np_product = n * np.asarray([row["p"] for row in rows])
        axes[0].plot(np.log(n), np_product, "o-", color=color, label=f"d={dimension}")
    large_n = np.asarray([row["N"] for row in large["rows"]], dtype=float)
    large_np = large_n * np.asarray([row["tuned_p"] for row in large["rows"]])
    axes[0].plot(np.log(large_n), large_np, "s", color="#54A24B")
    axes[0].set_xlabel(r"$\log N$")
    axes[0].set_ylabel(r"$N p(N)$")
    axes[0].set_title("Continuum trajectories")
    axes[0].legend(frameon=False)

    for dimension, color in ((2, "#4C78A8"), (3, "#F58518"), (4, "#54A24B")):
        rows = continuum["trajectories"][str(dimension)]["rows"]
        n = [row["N"] for row in rows]
        interval = [row["minkowski_comparison"]["interval_histogram_TV"] for row in rows]
        axes[1].plot(n, interval, "o-", color=color, label=f"d={dimension}")
    axes[1].plot(
        [row["N"] for row in large["rows"]],
        [row["comparisons"]["40"]["interval_histogram_TV"] for row in large["rows"]],
        "s--",
        color="#54A24B",
        label="d=4 large N",
    )
    axes[1].set_xscale("log", base=2)
    axes[1].set_xlabel(r"fine size $N$")
    axes[1].set_ylabel("interval-profile TV")
    axes[1].set_title("Distance from Minkowski")
    axes[1].legend(frameon=False, fontsize=8)

    rows = scaling["rows"]
    n = [row["N"] for row in rows]
    axes[2].plot(n, [row["N_times_q_A_half"] for row in rows], "o-", label=r"$A=1/2$")
    axes[2].plot(n, [row["N_times_q_A_quarter"] for row in rows], "s-", label=r"$A=1/4$")
    axes[2].set_xscale("log", base=2)
    axes[2].set_xlabel(r"fine size $N$")
    axes[2].set_ylabel(r"$Nq=Np(1-\theta)$")
    axes[2].set_title(r"$M_9$-visible scaling")
    axes[2].legend(frameon=False)

    figure.tight_layout()
    output = HERE / "continuum_criticality_summary.png"
    figure.savefig(output, dpi=180, bbox_inches="tight")
    print(output)


if __name__ == "__main__":
    main()
