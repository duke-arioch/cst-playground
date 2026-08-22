"""Compare the seven-planes selected by independent constructive rank-9 starts."""

import importlib.util
import itertools
import json
from pathlib import Path

import numpy as np


HERE = Path(__file__).resolve().parent


def load(name, filename):
    spec = importlib.util.spec_from_file_location(name, HERE / filename)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def unfold(comb, matrix, permutations):
    coded, dimensions = comb.coded_matrix(matrix, permutations)
    tensor = coded.reshape(*dimensions, *dimensions)
    order = []
    for site in range(len(dimensions)):
        order.extend((site, len(dimensions) + site))
    return np.transpose(tensor, order).reshape(36, 16)


def main():
    three = load("compare_three", "three_diamond_decoherence_associativity.py")
    comb = load("compare_comb", "finite_memory_comb_realization.py")
    kernels = {}
    for seed in range(3):
        path = HERE / f"coherent_mpo_bond9_positive_seeds_{seed}_best_candidates.npz"
        matrix = np.load(path)["positive_c4"]
        _u, _s, vh = np.linalg.svd(unfold(comb, matrix, three.PERMS4))
        kernels[str(seed)] = vh[9:].T
    pairs = []
    for first, second in itertools.combinations(kernels, 2):
        overlap = np.linalg.svd(kernels[first].T @ kernels[second], compute_uv=False)
        angles = np.degrees(np.arccos(np.clip(overlap, -1.0, 1.0)))
        projector_distance = np.linalg.norm(
            kernels[first] @ kernels[first].T
            - kernels[second] @ kernels[second].T,
            ord=2,
        )
        pairs.append({
            "seeds": [int(first), int(second)],
            "principal_angles_degrees": angles.tolist(),
            "largest_principal_angle_degrees": float(np.max(angles)),
            "projector_operator_distance": float(projector_distance),
        })
    result = {
        "experiment": "rank-9 stationary-kernel comparison",
        "pairs": pairs,
        "same_seven_plane_at_one_degree": all(
            row["largest_principal_angle_degrees"] < 1.0 for row in pairs
        ),
    }
    (HERE / "constructive_rank9_kernel_comparison.json").write_text(
        json.dumps(result, indent=2), encoding="utf-8"
    )
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
