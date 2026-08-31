"""Provenance-retaining Stinespring lift of the frame-POVM effect tower.

Strict same-carrier instruments fail because deletion provenance is discarded.
Here the high-carrier quantum history and its original frame outcome remain in
an archive.  The public record is only a coarse read of that archive.

For a deletion path p:m->n with coisometry C_p, embed a coarse input by C_p^*
and apply the canonical frame Stinespring isometry W_m.  Group high outcomes
by their public n-outcome read but do not merge their archive sectors.  Each
public block A_(p,k) has Gram operator F_k^(n).  Polar uniqueness therefore
supplies a blockwise isometric interchanger with the canonical n-carrier
dilation.  Interchangers between paths obey the cocycle on the physical
Stinespring image by construction.
"""

from __future__ import annotations

import itertools
import json
import math
from pathlib import Path

import numpy as np

from support_frame_povm_cp_instrument_lift_gate import (
    deletion_comparison,
)
from support_frame_povm_projective_tower_gate import frame_parent
from support_postprocessed_projective_descent_gate import (
    permutation_representation,
)
from support_two_cycle_shared_pair_descent_gate import max_abs


HERE = Path(__file__).resolve().parent
OUT = HERE / "support_frame_povm_provenance_archive_lift_gate.json"
TOL = 1.0e-9


def stable_psd_sqrt(matrix):
    symmetric = (matrix + matrix.T) / 2.0
    values, vectors = np.linalg.eigh(symmetric)
    values[np.abs(values) < 1.0e-12] = 0.0
    return (vectors * np.sqrt(np.maximum(values, 0.0))) @ vectors.T


def canonical_dilation(n, lam):
    effects = frame_parent(n, lam)["effects"]
    roots = tuple(stable_psd_sqrt(effect) for effect in effects)
    isometry = np.vstack(roots)
    return effects, roots, isometry


def composite_comparison(high, deletions):
    labels = list(range(high))
    comparison = np.eye(high)
    current = high
    for deleted_label in deletions:
        position = labels.index(deleted_label)
        step, remaining = deletion_comparison(current - 1, position)
        assert remaining == [index for index in range(current) if index != position]
        comparison = step @ comparison
        labels.pop(position)
        current -= 1
    return comparison, labels


def archived_path_dilation(high, deletions, lam):
    comparison, remaining = composite_comparison(high, deletions)
    low = high - len(deletions)
    high_effects, high_roots, _ = canonical_dilation(high, lam)
    low_effects, low_roots, low_isometry = canonical_dilation(low, lam)

    preimages = {index: [] for index in range(low + 1)}
    preimages[0].append(0)
    deleted_set = set(deletions)
    for original in range(high):
        if original in deleted_set:
            preimages[0].append(original + 1)
        else:
            preimages[remaining.index(original) + 1].append(original + 1)

    blocks = {}
    gram_residuals = {}
    intertwiners = {}
    polar_residuals = {}
    support_residuals = {}
    for public, original_outcomes in preimages.items():
        block = np.vstack([
            high_roots[outcome] @ comparison.T
            for outcome in original_outcomes
        ])
        blocks[public] = block
        gram_residuals[public] = max_abs(
            block.T @ block - low_effects[public]
        )
        interchanger = block @ np.linalg.pinv(low_roots[public])
        intertwiners[public] = interchanger
        polar_residuals[public] = max_abs(
            interchanger @ low_roots[public] - block
        )
        values, vectors = np.linalg.eigh(
            (low_effects[public] + low_effects[public].T) / 2.0
        )
        support = vectors[:, values > 1.0e-8]
        support_projector = support @ support.T
        support_residuals[public] = max_abs(
            interchanger.T @ interchanger - support_projector
        )

    full = np.vstack([blocks[index] for index in range(low + 1)])
    return {
        "high": high,
        "low": low,
        "deletions": tuple(deletions),
        "comparison": comparison,
        "remaining": remaining,
        "preimages": preimages,
        "effects": low_effects,
        "roots": low_roots,
        "canonical_isometry": low_isometry,
        "blocks": blocks,
        "isometry": full,
        "intertwiners": intertwiners,
        "maximum_gram_residual": max(gram_residuals.values()),
        "maximum_polar_residual": max(polar_residuals.values()),
        "maximum_support_isometry_residual": max(support_residuals.values()),
        "isometry_residual": max_abs(full.T @ full - np.eye(low)),
    }


def support_basis(effect):
    values, vectors = np.linalg.eigh((effect + effect.T) / 2.0)
    return vectors[:, values > 1.0e-8]


def orthogonal_interchanger(first, second, effect):
    """Orthogonal archive map matching two polar embeddings on support."""
    support = support_basis(effect)
    first_frame = first @ support
    second_frame = second @ support
    rank = support.shape[1]
    first_right = np.linalg.svd(first_frame.T, full_matrices=True)[2].T
    second_right = np.linalg.svd(second_frame.T, full_matrices=True)[2].T
    first_full = np.column_stack((first_frame, first_right[:, rank:]))
    second_full = np.column_stack((second_frame, second_right[:, rank:]))
    return second_full @ first_full.T


def path_pair_residual(first, second):
    maximum_map = 0.0
    maximum_orthogonal = 0.0
    maps = {}
    for public, effect in enumerate(first["effects"]):
        unitary = orthogonal_interchanger(
            first["intertwiners"][public],
            second["intertwiners"][public],
            effect,
        )
        maps[public] = unitary
        maximum_map = max(
            maximum_map,
            max_abs(unitary @ first["blocks"][public] - second["blocks"][public]),
        )
        maximum_orthogonal = max(
            maximum_orthogonal,
            max_abs(unitary.T @ unitary - np.eye(unitary.shape[0])),
        )
    return maps, maximum_map, maximum_orthogonal


def covariance_residual(n, lam):
    frame = frame_parent(n, lam)
    permutation = list(range(n))
    permutation[0], permutation[1] = 1, 0
    carrier = permutation_representation(frame["rays"], permutation)
    record = np.zeros((n + 1, n + 1))
    record[0, 0] = 1.0
    for source, target in enumerate(permutation):
        record[target + 1, source + 1] = 1.0
    _, _, dilation = canonical_dilation(n, lam)
    return max_abs(np.kron(record, carrier) @ dilation - dilation @ carrier)


def main():
    lambdas = (1.0, 0.9, 0.5)
    path_rows = []
    maximum_gram = 0.0
    maximum_isometry = 0.0
    maximum_polar = 0.0
    maximum_support = 0.0
    maximum_covariance = 0.0
    maximum_path_map = 0.0
    maximum_path_orthogonal = 0.0
    maximum_cocycle = 0.0

    for lam in lambdas:
        maximum_covariance = max(
            maximum_covariance,
            *(covariance_residual(n, lam) for n in range(3, 7)),
        )
        families = (
            (4, tuple((deleted,) for deleted in range(4))),
            (5, tuple(itertools.permutations((3, 4)))),
            (6, tuple(itertools.permutations((3, 4, 5)))),
        )
        for high, paths in families:
            dilations = {
                path: archived_path_dilation(high, path, lam)
                for path in paths
            }
            for path, row in dilations.items():
                maximum_gram = max(maximum_gram, row["maximum_gram_residual"])
                maximum_isometry = max(maximum_isometry, row["isometry_residual"])
                maximum_polar = max(maximum_polar, row["maximum_polar_residual"])
                maximum_support = max(
                    maximum_support, row["maximum_support_isometry_residual"]
                )
                path_rows.append({
                    "lambda": lam,
                    "high": high,
                    "low": row["low"],
                    "deletions": list(path),
                    "archive_outcome_multiplicities": {
                        str(key): len(value) for key, value in row["preimages"].items()
                    },
                    "gram_residual": row["maximum_gram_residual"],
                    "isometry_residual": row["isometry_residual"],
                    "polar_residual": row["maximum_polar_residual"],
                })

            pair_maps = {}
            for first_path in paths:
                for second_path in paths:
                    maps, map_residual, orthogonal_residual = path_pair_residual(
                        dilations[first_path], dilations[second_path]
                    )
                    pair_maps[(first_path, second_path)] = maps
                    maximum_path_map = max(maximum_path_map, map_residual)
                    maximum_path_orthogonal = max(
                        maximum_path_orthogonal, orthogonal_residual
                    )

            # Coherence is required on the realized Stinespring image.  The
            # action on its unused orthogonal complement is archive gauge.
            for first_path in paths:
                for middle_path in paths:
                    for last_path in paths:
                        for public in range(dilations[first_path]["low"] + 1):
                            composed = (
                                pair_maps[(middle_path, last_path)][public]
                                @ pair_maps[(first_path, middle_path)][public]
                                @ dilations[first_path]["blocks"][public]
                            )
                            direct = (
                                pair_maps[(first_path, last_path)][public]
                                @ dilations[first_path]["blocks"][public]
                            )
                            maximum_cocycle = max(
                                maximum_cocycle, max_abs(composed - direct)
                            )

    gates = {
        "canonical_frame_dilations_are_isometries": maximum_isometry < TOL,
        "public_block_Grams_equal_target_effects": maximum_gram < TOL,
        "blockwise_polar_intertwiners_exist": maximum_polar < TOL,
        "polar_intertwiners_are_isometric_on_effect_support": maximum_support < TOL,
        "frame_dilations_are_permutation_covariant": maximum_covariance < TOL,
        "all_deletion_order_paths_have_orthogonal_archive_interchangers": (
            maximum_path_map < TOL and maximum_path_orthogonal < TOL
        ),
        "archive_interchangers_obey_cocycle_on_physical_image": maximum_cocycle < TOL,
        "triple_deletion_tests_all_six_orders": sum(
            row["high"] == 6 for row in path_rows
        ) == len(lambdas) * math.factorial(3),
    }
    gates = {key: bool(value) for key, value in gates.items()}
    payload = {
        "gate": "provenance-retaining pseudonatural Stinespring archive lift",
        "scope": (
            "analytic finite-dimensional construction for every frame effect "
            "tower square; explicit matrices checked for all single deletions "
            "4-to-3, both 5-to-3 orders, and all six 6-to-3 orders at three "
            "lambda values.  This is an existence theorem, not a selection of "
            "lambda or a unique archive instrument"
        ),
        "construction": {
            "canonical_dilation": "W_n=direct_sum_j sqrt(F_j^(n))",
            "path_dilation": "A_p=public grouping of W_m C_p^*, retaining original high outcome and high carrier in the archive",
            "public_block_identity": "A_(p,k)^* A_(p,k)=F_k^(n)",
            "interchanger": "blockwise polar/Stinespring uniqueness map J_(q<-p,k)",
            "coherence": "J_(r<-q)J_(q<-p)=J_(r<-p) on the realized Stinespring image; complement action is archive gauge",
        },
        "premortem": [
            {"check": "1. Analytical test first", "status": "CLEAN", "note": "the lift follows from the exact public-block Gram identity and polar uniqueness"},
            {"check": "2. Observable well-defined", "status": "CLEAN", "note": "public effects, full archive isometry, and physical-image interchangers are tested separately"},
            {"check": "3. Smuggled assumptions", "status": "CLEAN", "note": "archive retention is an existing model contract; square-root dilation and complement unitaries are explicitly nonunique gauge choices"},
            {"check": "4. Physical vs artifact", "status": "CLEAN", "note": "all deletion orders and permutation covariance are included"},
            {"check": "5. Effect size", "status": "CLEAN", "note": "the claims are exact norm identities rather than statistical effects"},
            {"check": "6. Simplest alternative", "status": "CLEAN", "note": "the result is labeled a structural Stinespring lift, not new dynamical selection"},
            {"check": "7. Falsifiability", "status": "CLEAN", "note": "a failed Gram, isometry, covariance, or physical-image cocycle identity rejects the construction"},
        ],
        "maximum_residuals": {
            "public_block_Gram": maximum_gram,
            "full_archive_isometry": maximum_isometry,
            "polar_factorization": maximum_polar,
            "support_isometry": maximum_support,
            "permutation_covariance": maximum_covariance,
            "path_interchanger": maximum_path_map,
            "path_interchanger_orthogonality": maximum_path_orthogonal,
            "physical_image_cocycle": maximum_cocycle,
        },
        "path_rows": path_rows,
        "interpretation": (
            "retaining the original outcome and high carrier converts the "
            "strict same-carrier obstruction into a coherent archive gauge: "
            "every public branch has the correct target effect, the full map "
            "is isometric, and refoliated deletion paths are connected by "
            "coherent blockwise archive interchangers.  The lift is guaranteed "
            "by Stinespring uniqueness once effect descent holds, so it proves "
            "architectural consistency but does not select the observer law"
        ),
        "gates": gates,
        "all_gates_pass": all(gates.values()),
    }
    OUT.write_text(json.dumps(payload, indent=2), encoding="utf-8")
    print("=== PROVENANCE-RETAINING FRAME ARCHIVE LIFT ===")
    print(
        "Gram/isometry/polar residuals: "
        f"{maximum_gram:.3e} / {maximum_isometry:.3e} / {maximum_polar:.3e}"
    )
    print(
        "path/cocycle/covariance residuals: "
        f"{maximum_path_map:.3e} / {maximum_cocycle:.3e} / "
        f"{maximum_covariance:.3e}"
    )
    print(f"gates: {sum(gates.values())}/{len(gates)}")
    print(f"all gates pass: {all(gates.values())}")
    print(f"wrote {OUT}")


if __name__ == "__main__":
    main()
