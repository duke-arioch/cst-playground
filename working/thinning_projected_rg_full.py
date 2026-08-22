"""Complete rectangular tangent maps and their cross-horizon composition.

This augments thinning_projected_rg.py with the previously held-geometric top
source direction.  The resulting maps have shapes

    J_N : (delta_2,...,delta_(N-1)) -> (delta'_2,...,delta'_(N-2))

and therefore compose naturally from N=7 down to N=3.
"""

from __future__ import annotations

import importlib.util
import json
import math
from pathlib import Path

import numpy as np


HERE = Path(__file__).resolve().parent


def load(name, filename):
    spec = importlib.util.spec_from_file_location(name, HERE / filename)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def source_with_top_delta(projector, s, top_delta):
    maximum_k = projector.source_size - 1
    logs = np.asarray([k * math.log(s) for k in range(1, maximum_k + 1)])
    logs[-1] += top_delta
    return np.concatenate(([1.0], np.exp(logs)))


def main():
    base_module = load("projected_rg", "thinning_projected_rg.py")
    finite = load("finite_region", "finite_csg_interval_region.py")
    symbolic = load("thin_symbolic", "thinning_csg_symbolic.py")
    prior = json.loads(
        (HERE / "thinning_projected_rg.json").read_text(encoding="utf-8")
    )
    prior_cells = {
        (cell["source_size"], cell["s"], cell["scheme"]): cell
        for cell in prior["cells"]
    }
    growth = base_module.ExactGrowth(
        finite, symbolic, max(base_module.SOURCE_SIZES)
    )

    cells = []
    for source_size in base_module.SOURCE_SIZES:
        projector = base_module.ThinningProjector(growth, source_size)
        for s in base_module.S_VALUES:
            geometric_start = np.asarray([
                k * math.log(s) for k in range(1, projector.target_size)
            ])
            for scheme in base_module.SCHEMES:
                prior_cell = prior_cells[(source_size, s, scheme)]
                baseline_logs = np.log(np.asarray(
                    prior_cell["baseline_projection"]["projected_couplings"][1:]
                ))
                rows = {}
                for epsilon in base_module.EPSILONS:
                    outputs = []
                    failures = 0
                    for sign in (-1, 1):
                        source = projector.thin(
                            source_with_top_delta(projector, s, sign * epsilon)
                        )
                        fit = projector.project(
                            source, scheme, [baseline_logs, geometric_start]
                        )
                        failures += int(not fit["success"])
                        outputs.append(projector.transverse(fit["logs"]))
                    top_column = (outputs[1] - outputs[0]) / (2 * epsilon)
                    square = np.asarray(
                        prior_cell["jacobians"][str(epsilon)]["matrix"], dtype=float
                    )
                    full = np.column_stack((square, top_column))
                    singular_values = np.linalg.svd(full, compute_uv=False)
                    rows[str(epsilon)] = {
                        "matrix": full.tolist(),
                        "top_direction_column": top_column.tolist(),
                        "singular_values": singular_values.tolist(),
                        "largest_singular_value": float(singular_values[0]),
                        "projection_failures": failures,
                    }
                first = np.asarray(rows[str(base_module.EPSILONS[0])]["matrix"])
                second = np.asarray(rows[str(base_module.EPSILONS[1])]["matrix"])
                cell = {
                    "source_size": source_size,
                    "target_size": source_size - 1,
                    "s": s,
                    "scheme": scheme,
                    "input_coordinates": list(range(2, source_size)),
                    "output_coordinates": list(range(2, source_size - 1)),
                    "jacobians": rows,
                    "step_size_matrix_difference_Frobenius": float(
                        np.linalg.norm(first - second)
                    ),
                }
                cells.append(cell)
                print(
                    f"N={source_size} s={s:.2f} {scheme}: "
                    f"full sigma={rows[str(base_module.EPSILONS[0])]['largest_singular_value']:.4f} "
                    f"top={np.round(top_column,4)}",
                    flush=True,
                )

    compositions = []
    primary_epsilon = str(base_module.EPSILONS[0])
    for s in base_module.S_VALUES:
        for scheme in base_module.SCHEMES:
            selected = {
                cell["source_size"]: np.asarray(
                    cell["jacobians"][primary_epsilon]["matrix"], dtype=float
                )
                for cell in cells if cell["s"] == s and cell["scheme"] == scheme
            }
            cumulative = selected[7]
            stages = [{
                "map": "7->6",
                "shape": list(cumulative.shape),
                "largest_singular_value": float(np.linalg.svd(cumulative, compute_uv=False)[0]),
            }]
            for target_source in (6, 5, 4):
                cumulative = selected[target_source] @ cumulative
                stages.append({
                    "map": f"7->{target_source-1}",
                    "shape": list(cumulative.shape),
                    "largest_singular_value": float(
                        np.linalg.svd(cumulative, compute_uv=False)[0]
                    ),
                })
            compositions.append({
                "s": s,
                "scheme": scheme,
                "stages": stages,
                "full_7_to_3_matrix": cumulative.tolist(),
                "full_7_to_3_norm": stages[-1]["largest_singular_value"],
            })
            print(
                f"COMPOSE s={s:.2f} {scheme}: "
                + " -> ".join(
                    f"{row['map']}:{row['largest_singular_value']:.4f}"
                    for row in stages
                ),
                flush=True,
            )

    result = {
        "experiment": "complete rectangular projected-thinning tangent flow",
        "coordinate_rule": (
            "J_N maps delta_2..delta_(N-1) to delta'_2..delta'_(N-2)"
        ),
        "finite_difference_epsilons": base_module.EPSILONS,
        "cells": cells,
        "cross_horizon_compositions": compositions,
        "controls": {
            "maximum_step_size_difference": max(
                cell["step_size_matrix_difference_Frobenius"] for cell in cells
            ),
            "projection_failure_count": sum(
                row["projection_failures"]
                for cell in cells for row in cell["jacobians"].values()
            ),
            "normalization_residual": growth.normalization_residual,
        },
    }
    (HERE / "thinning_projected_rg_full.json").write_text(
        json.dumps(result, indent=2), encoding="utf-8"
    )
    print("controls:", result["controls"])
    print("FULL PROJECTED THINNING RG COMPLETE")


if __name__ == "__main__":
    main()
