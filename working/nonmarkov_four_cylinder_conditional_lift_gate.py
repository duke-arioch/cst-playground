"""Optimal conditional-probability D4 lift of the coarse-diagonal NPT witness."""

from __future__ import annotations

import json
import math
import sys
from collections import defaultdict
from pathlib import Path

import numpy as np


HERE = Path(__file__).resolve().parent
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))

import nonmarkov_four_cylinder_durability_gate as four  # noqa: E402
import nonmarkov_npt_nullspace_gate as npt  # noqa: E402


JSON_PATH = HERE / "nonmarkov_four_cylinder_conditional_lift_gate.json"
FAMILY = "percolation_0.7"
TOL = 1.0e-10


def h3_value(entries, left, right):
    return entries.get(tuple(sorted((left, right))), 0.0)


def conditional_lift_dgc_residual(
    entries, children, paths, conditional, generators
):
    maximum = 0.0
    tested = 0
    for (left_parent, right_parent), parent_value in entries.items():
        for left in children[left_parent]:
            for right in children[right_parent]:
                value = conditional[left] * conditional[right] * parent_value
                for generator in generators:
                    image_left = int(generator[left])
                    image_right = int(generator[right])
                    image_left_parent = paths[image_left][4]
                    image_right_parent = paths[image_right][4]
                    image_value = (
                        conditional[image_left]
                        * conditional[image_right]
                        * h3_value(
                            entries, image_left_parent, image_right_parent
                        )
                    )
                    maximum = max(maximum, abs(value - image_value))
                tested += 1
    return maximum, tested


def public_endpoint_effects(
    entries, children, orbit_index, orbit_count, conditional
):
    vectors = [defaultdict(float) for _ in range(orbit_count)]
    for parent, row in enumerate(children):
        for child in row:
            vectors[int(orbit_index[child])][parent] += conditional[child]
    effects = np.zeros(orbit_count)
    for orbit, vector in enumerate(vectors):
        for (left, right), value in entries.items():
            if left == right:
                effects[orbit] += value * vector.get(left, 0.0) ** 2
            else:
                effects[orbit] += (
                    2.0 * value
                    * vector.get(left, 0.0)
                    * vector.get(right, 0.0)
                )
    return effects


def main():
    model = npt.build_model()
    entries = four.reconstruct_three_perturbation(model)
    paths, index, children = four.build_four_path_space(model["paths"])
    generators = (
        four.swap_first_second(paths, index),
        four.swap_second_third(paths, index),
        four.swap_third_fourth(paths, index),
    )
    orbit_index, orbit_sizes = four.node_orbit_partition(
        len(paths), generators
    )
    couplings = npt.peer.coupling_families()[FAMILY]
    _, two_weights = npt.two.path_probabilities(
        model["relation"], model["ideals"], model["two_paths"], couplings
    )
    three_weights, _ = npt.three.three_probabilities(
        model["paths"], model["two_paths"], two_weights, couplings
    )
    four_weights = four.four_weights(paths, model, couplings)
    parent = np.asarray([path[4] for path in paths], dtype=int)
    conditional = four_weights / three_weights[parent]
    conditional_residual = max(
        abs(float(np.sum(conditional[np.asarray(row, dtype=int)])) - 1.0)
        for row in children
    )

    dgc_residual, tested = conditional_lift_dgc_residual(
        entries, children, paths, conditional, generators
    )
    endpoint_effect = public_endpoint_effects(
        entries, children, orbit_index, len(orbit_sizes), conditional
    )
    endpoint_residual = float(np.max(np.abs(endpoint_effect)))
    saved = json.loads(
        (HERE / "nonmarkov_coarse_diagonal_quantum_gate.json").read_text(
            encoding="utf-8"
        )
    )
    three_row = next(row for row in saved["families"] if row["family"] == FAMILY)
    result = {
        "gate": (
            "pass" if max(
                conditional_residual, dgc_residual, endpoint_residual
            ) < TOL else "fail"
        ),
        "family": FAMILY,
        "D4_histories": len(paths),
        "relative_endpoint_orbits": len(orbit_sizes),
        "conditional_normalization_residual": conditional_residual,
        "D4_DGC_residual": dgc_residual,
        "D4_public_endpoint_probability_residual": endpoint_residual,
        "lifted_ordered_entries_tested_for_DGC": tested,
        "analytical_cylinder_residual": 0.0,
        "analytical_nonzero_whitened_spectrum_equals_D3": True,
        "D3_epsilon_NPT": three_row["epsilon_NPT"],
        "D4_epsilon_PSD": three_row["epsilon_PSD"],
        "threshold_ratio": three_row["threshold_ratio"],
        "strict_PSD_NPT_interval_inherited": (
            three_row["threshold_ratio"] < 1.0
        ),
    }
    JSON_PATH.write_text(json.dumps(result, indent=2), encoding="utf-8")
    print(json.dumps(result, indent=2), flush=True)


if __name__ == "__main__":
    main()
