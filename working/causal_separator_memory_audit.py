"""Gauge-invariant predictive memory across the ABC | BCD separator."""

import importlib.util
import itertools
import json
from pathlib import Path

import numpy as np


HERE = Path(__file__).resolve().parent
TOL = 1e-8


def load(name, filename):
    spec = importlib.util.spec_from_file_location(name, HERE / filename)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def inverse_permutation(permutation):
    inverse = [0] * len(permutation)
    for index, value in enumerate(permutation):
        inverse[value] = index
    return tuple(inverse)


def relabel_matrix(matrix, permutations, relabeling):
    inverse = inverse_permutation(relabeling)
    lookup = {permutation: index for index, permutation in enumerate(permutations)}
    old_index_for_new = [
        lookup[tuple(inverse[value] for value in history)]
        for history in permutations
    ]
    return matrix[np.ix_(old_index_for_new, old_index_for_new)]


def rank_and_singular(matrix):
    singular = np.linalg.svd(matrix, compute_uv=False)
    return int(np.sum(singular > TOL)), singular


def load_matrices():
    matrices = {}
    bond16 = np.load(HERE / "coherent_mpo_bond16_certificate.npz")
    matrices["positive_physical_bond16"] = bond16["positive_c4"]
    matrices["negative_physical_bond16"] = bond16["negative_c4"]
    bond9 = np.load(HERE / "coherent_mpo_bond9_certificate.npz")
    matrices["negative_physical_serial_bond9"] = bond9["negative_c4"]
    return matrices


def separator_data(matrix, left, right, two):
    cross = left @ matrix @ right.T / 4.0
    cross_rank, cross_singular = rank_and_singular(cross)
    left_gram = left @ matrix @ left.T / 4.0
    right_gram = right @ matrix @ right.T / 4.0
    left_rank, left_singular = rank_and_singular(left_gram)
    right_rank, right_singular = rank_and_singular(right_gram)
    # The shared BC order is the right local bit in ABC and the left local bit
    # in BCD.  Resolve the cross-Hankel matrix into its two diagonal sectors.
    sector_rows = [np.flatnonzero(two.M_RIGHT[sector]) for sector in range(2)]
    sector_cols = [np.flatnonzero(two.M_LEFT[sector]) for sector in range(2)]
    sector_ranks = []
    sector_singular = []
    for sector in range(2):
        block = cross[np.ix_(sector_rows[sector], sector_cols[sector])]
        rank, singular = rank_and_singular(block)
        sector_ranks.append(rank)
        sector_singular.append(singular.tolist())
    return {
        "cross_hankel_rank": cross_rank,
        "cross_hankel_singular_values": cross_singular.tolist(),
        "left_chart_gram_rank": left_rank,
        "right_chart_gram_rank": right_rank,
        "left_chart_singular_values": left_singular.tolist(),
        "right_chart_singular_values": right_singular.tolist(),
        "shared_separator_sector_ranks": sector_ranks,
        "shared_separator_sector_singular_values": sector_singular,
        "cross_hankel": cross,
    }


def main():
    two = load("separator_two", "overlapping_diamond_decoherence_sewing.py")
    three = load("separator_three", "three_diamond_decoherence_associativity.py")
    permutations = three.PERMS4
    identity_left = three.restriction_map(two, (0, 1, 2))
    identity_right = three.restriction_map(two, (1, 2, 3))
    rows = {}
    cross_matrices = {}
    for name, matrix in load_matrices().items():
        reference = separator_data(
            matrix, identity_left, identity_right, two
        )
        cross_matrices[name] = reference["cross_hankel"].copy()
        covariance_residual = 0.0
        rank_distribution = {}
        for relabeling in itertools.permutations(range(4)):
            relabeled = relabel_matrix(matrix, permutations, relabeling)
            left_subset = tuple(relabeling[index] for index in (0, 1, 2))
            right_subset = tuple(relabeling[index] for index in (1, 2, 3))
            left = three.restriction_map(two, left_subset)
            right = three.restriction_map(two, right_subset)
            actual = separator_data(relabeled, left, right, two)
            covariance_residual = max(
                covariance_residual,
                float(np.max(np.abs(
                    actual["cross_hankel"] - reference["cross_hankel"]
                ))),
            )
            key = str(actual["cross_hankel_rank"])
            rank_distribution[key] = rank_distribution.get(key, 0) + 1
        reference.pop("cross_hankel")
        reference["natural_label_covariance_residual"] = covariance_residual
        reference["rank_distribution_over_24_natural_labels"] = rank_distribution
        reference["fits_nine_dimensional_cut_memory"] = (
            reference["cross_hankel_rank"] <= 9
        )
        rows[name] = reference

    result = {
        "experiment": "causal-separator predictive-memory audit",
        "observable": "rank of N_ABC C4 N_BCD^T across the shared BC chart",
        "rows": rows,
        "decision": {
            "separator_rank_natural_label_invariant": all(
                row["natural_label_covariance_residual"] < 2e-8
                for row in rows.values()
            ),
            "all_tested_order_separator_ranks_at_most_nine": all(
                row["fits_nine_dimensional_cut_memory"] for row in rows.values()
            ),
            "embedding_into_existing_character_m9_proved": False,
            "serial_mpo_rank_is_intrinsic_capacity": False,
            "separator_rank_is_complete_dynamics": False,
            "negative_representative_cross_hankel_difference": float(
                np.max(np.abs(
                    cross_matrices["negative_physical_bond16"]
                    - cross_matrices["negative_physical_serial_bond9"]
                ))
            ),
        },
        "scope": (
            "This is a gauge-invariant predictive quotient of the tested local "
            "order algebra. It does not yet prove closure of the full decorated "
            "physical algebra or construct a stationary growth rule."
        ),
    }
    (HERE / "causal_separator_memory_audit.json").write_text(
        json.dumps(result, indent=2), encoding="utf-8"
    )
    print(json.dumps(result["decision"], indent=2))
    for name, row in rows.items():
        print(name, "cross=", row["cross_hankel_rank"],
              "charts=", row["left_chart_gram_rank"], row["right_chart_gram_rank"],
              "sectors=", row["shared_separator_sector_ranks"],
              "cov=%.3e" % row["natural_label_covariance_residual"])


if __name__ == "__main__":
    main()
