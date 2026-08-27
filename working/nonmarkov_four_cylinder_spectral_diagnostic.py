"""Sign-specific spectral diagnostic for the cached public-null D4 lift."""

from __future__ import annotations

import json
import math
import sys
from pathlib import Path

import numpy as np


HERE = Path(__file__).resolve().parent
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))

import nonmarkov_four_cylinder_durability_gate as four  # noqa: E402
import nonmarkov_npt_nullspace_gate as npt  # noqa: E402


JSON_PATH = HERE / "nonmarkov_four_cylinder_spectral_diagnostic.json"
ITERATIONS = 240


def lanczos(left, right, values, size, iterations):
    def multiply(vector):
        return (
            np.bincount(
                left, weights=values * vector[right], minlength=size
            )
            + np.bincount(
                right, weights=values * vector[left], minlength=size
            )
        )

    rng = np.random.default_rng(260700099)
    vector = rng.normal(size=size)
    vector /= float(np.linalg.norm(vector))
    previous = np.zeros(size)
    beta = 0.0
    diagonal = []
    offdiagonal = []
    final_beta = 0.0
    for iteration in range(iterations):
        image = multiply(vector) - beta * previous
        alpha = float(vector @ image)
        image -= alpha * vector
        # Local reorthogonalization against the preceding vector suppresses
        # recurrence drift without storing a 132k x iterations basis.
        image -= float(previous @ image) * previous
        new_beta = float(np.linalg.norm(image))
        diagonal.append(alpha)
        final_beta = new_beta
        if new_beta < 1.0e-13:
            break
        if iteration + 1 < iterations:
            offdiagonal.append(new_beta)
        previous = vector
        vector = image / new_beta
        beta = new_beta
    matrix = np.diag(np.asarray(diagonal))
    if len(diagonal) > 1:
        off = np.asarray(offdiagonal[:len(diagonal) - 1])
        matrix += np.diag(off, 1) + np.diag(off, -1)
    eigenvalues, eigenvectors = np.linalg.eigh(matrix)
    minimum_residual = abs(final_beta * eigenvectors[-1, 0])
    maximum_residual = abs(final_beta * eigenvectors[-1, -1])
    return {
        "iterations": len(diagonal),
        "estimated_minimum_eigenvalue": float(eigenvalues[0]),
        "estimated_maximum_eigenvalue": float(eigenvalues[-1]),
        "minimum_Ritz_residual": float(minimum_residual),
        "maximum_Ritz_residual": float(maximum_residual),
    }


def main():
    model = npt.build_model()
    paths, _, _ = four.build_four_path_space(model["paths"])
    cache = np.load(four.CACHE_PATH)
    left = cache["left"]
    right = cache["right"]
    raw_values = cache["value"]
    family = "percolation_0.7"
    couplings = npt.peer.coupling_families()[family]
    weights = four.four_weights(paths, model, couplings)
    values = raw_values / np.sqrt(weights[left] * weights[right])
    spectral = lanczos(left, right, values, len(paths), ITERATIONS)
    three = json.loads(
        (HERE / "nonmarkov_coarse_diagonal_quantum_gate.json").read_text(
            encoding="utf-8"
        )
    )
    three_row = next(row for row in three["families"] if row["family"] == family)
    epsilon_npt = three_row["epsilon_NPT"]
    estimated_epsilon_psd = -1.0 / spectral["estimated_minimum_eigenvalue"]
    result = {
        "family": family,
        "cached_D4_edges": len(left),
        **spectral,
        "D3_epsilon_NPT": epsilon_npt,
        "estimated_sign_specific_D4_epsilon_PSD": estimated_epsilon_psd,
        "estimated_threshold_ratio": epsilon_npt / estimated_epsilon_psd,
        "diagnostic_only_not_a_PSD_certificate": True,
    }
    JSON_PATH.write_text(json.dumps(result, indent=2), encoding="utf-8")
    print(json.dumps(result, indent=2), flush=True)


if __name__ == "__main__":
    main()
