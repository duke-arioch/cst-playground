"""Search exact rank-9 affine samples for a shared low-order PSD witness."""

import itertools
import json
from pathlib import Path

import numpy as np


HERE = Path(__file__).resolve().parent


def main():
    matrices = []
    for seed in range(6):
        path = HERE / (
            f"coherent_mpo_bond9_positive_seeds_{seed}_affine_best_candidates.npz"
        )
        matrices.append(np.load(path)["positive_c4"])
    matrices = np.asarray(matrices)
    orders = {}
    for size in (2, 3, 4, 5, 6):
        best = None
        negative_for_all = 0
        for subset in itertools.combinations(range(24), size):
            determinants = np.asarray([
                np.linalg.det(matrix[np.ix_(subset, subset)])
                for matrix in matrices
            ])
            if np.max(determinants) < -1e-10:
                negative_for_all += 1
            score = float(np.max(determinants))
            if best is None or score < best[0]:
                best = (score, subset, determinants)
        orders[str(size)] = {
            "subsets_negative_in_all_six_samples": negative_for_all,
            "best_common_subset": list(best[1]),
            "determinants_across_seeds": best[2].tolist(),
            "largest_determinant_across_seeds": best[0],
        }
    result = {
        "experiment": "shared low-order PSD witness on exact rank-9 samples",
        "sample_count": len(matrices),
        "minimum_eigenvalues": [
            float(np.min(np.linalg.eigvalsh(matrix))) for matrix in matrices
        ],
        "maximum_absolute_offdiagonal": [
            float(np.max(np.abs(matrix - np.diag(np.diag(matrix)))))
            for matrix in matrices
        ],
        "principal_minor_orders": orders,
        "scope": (
            "A shared negative minor is a candidate analytic witness only; "
            "six samples do not prove it is negative on the full rank-9 variety."
        ),
    }
    (HERE / "constructive_rank9_psd_witness_scan.json").write_text(
        json.dumps(result, indent=2), encoding="utf-8"
    )
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
