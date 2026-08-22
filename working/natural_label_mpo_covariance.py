"""Audit canonical MPO memory under natural-label changes.

Value relabelings act on event identities and are the relevant gauge test.
Position permutations reorder entries inside each history; they are included
only as a non-gauge serialization-sensitivity control.
"""

import importlib.util
import itertools
import json
from collections import Counter
from pathlib import Path

import numpy as np


HERE = Path(__file__).resolve().parent
TOL = 1e-8


def load(name, filename):
    spec = importlib.util.spec_from_file_location(name, HERE / filename)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def history_map(permutations, transform):
    lookup = {permutation: index for index, permutation in enumerate(permutations)}
    return [lookup[transform(permutation)] for permutation in permutations]


def transformed(matrix, mapping):
    return matrix[np.ix_(mapping, mapping)]


def permutation_parity(permutation):
    inversions = sum(
        permutation[left] > permutation[right]
        for left in range(len(permutation))
        for right in range(left + 1, len(permutation))
    )
    return "even" if inversions % 2 == 0 else "odd"


def rank_profile(matrix, transformations, comb, permutations):
    rows = []
    for label, mapping in transformations:
        coded, dimensions = comb.coded_matrix(transformed(matrix, mapping), permutations)
        singular = []
        tensor = coded.reshape(*dimensions, *dimensions)
        order = []
        for site in range(len(dimensions)):
            order.extend((site, len(dimensions) + site))
        tensor = np.transpose(tensor, order)
        physical = [dimension * dimension for dimension in dimensions]
        for cut in range(1, len(dimensions)):
            left = int(np.prod(physical[:cut]))
            values = np.linalg.svd(tensor.reshape(left, -1), compute_uv=False)
            singular.append(values)
        ranks = tuple(int(np.sum(values > TOL)) for values in singular)
        rows.append({
            "transformation": list(label),
            "ranks": list(ranks),
            "second_cut_smallest_retained_singular_value": float(
                singular[-1][ranks[-1] - 1] if ranks[-1] else 0.0
            ),
            "second_cut_largest_discarded_singular_value": float(
                singular[-1][ranks[-1]] if ranks[-1] < len(singular[-1]) else 0.0
            ),
        })
    counts = Counter(tuple(row["ranks"]) for row in rows)
    parity_counts = Counter(
        (permutation_parity(tuple(row["transformation"])), tuple(row["ranks"]))
        for row in rows
    )
    best = min(row["ranks"][-1] for row in rows)
    return {
        "rank_distribution": {
            str(list(rank)): count for rank, count in sorted(counts.items())
        },
        "rank_distribution_by_transformation_parity": {
            f"{parity}:{list(rank)}": count
            for (parity, rank), count in sorted(parity_counts.items())
        },
        "minimum_second_cut_rank": best,
        "minimizing_transformations": [
            row["transformation"] for row in rows if row["ranks"][-1] == best
        ],
        "rows": rows,
    }


def load_matrices():
    matrices = {}
    bond16 = np.load(HERE / "coherent_mpo_bond16_certificate.npz")
    matrices["positive_physical_bond16"] = bond16["positive_c4"]
    matrices["negative_physical_bond16"] = bond16["negative_c4"]
    bond9 = np.load(HERE / "coherent_mpo_bond9_certificate.npz")
    matrices["negative_physical_bond9"] = bond9["negative_c4"]
    affine63 = np.load(
        HERE / "coherent_mpo_bond9_positive_seeds_0_affine_best_candidates.npz"
    )
    matrices["positive_nonpsd_affine_bond9_split_6_3"] = affine63["positive_c4"]
    affine72 = np.load(
        HERE
        / "coherent_mpo_bond9_positive_seeds_0_affine_split_7_2_best_candidates.npz"
    )
    matrices["positive_nonpsd_affine_bond9_split_7_2"] = affine72["positive_c4"]
    return matrices


def main():
    three = load("label_three", "three_diamond_decoherence_associativity.py")
    comb = load("label_comb", "finite_memory_comb_realization.py")
    permutations = three.PERMS4
    group = tuple(itertools.permutations(range(4)))
    value_relabelings = []
    position_permutations = []
    for change in group:
        value_relabelings.append((
            change,
            history_map(
                permutations,
                lambda history, change=change: tuple(change[value] for value in history),
            ),
        ))
        position_permutations.append((
            change,
            history_map(
                permutations,
                lambda history, change=change: tuple(history[index] for index in change),
            ),
        ))

    rows = {}
    for name, matrix in load_matrices().items():
        gauge = rank_profile(
            matrix, value_relabelings, comb, permutations
        )
        control = rank_profile(
            matrix, position_permutations, comb, permutations
        )
        rows[name] = {
            "minimum_eigenvalue": float(np.min(np.linalg.eigvalsh(matrix))),
            "event_identity_relabeling_gauge_audit": gauge,
            "history_position_permutation_control": control,
            "gauge_rank_invariant": len(gauge["rank_distribution"]) == 1,
            "serialization_control_rank_invariant": (
                len(control["rank_distribution"]) == 1
            ),
        }

    positive = rows["positive_physical_bond16"]
    suppressive = rows["negative_physical_bond9"]
    decision = {
        "positive_bond16_rank_gauge_invariant": positive["gauge_rank_invariant"],
        "positive_physical_minimum_gauge_rank": positive[
            "event_identity_relabeling_gauge_audit"
        ]["minimum_second_cut_rank"],
        "suppressive_bond9_rank_gauge_invariant": suppressive[
            "gauge_rank_invariant"
        ],
        "suppressive_physical_maximum_allowed_rank": 9,
        "m9_obstruction_removed_by_event_relabeling": positive[
            "event_identity_relabeling_gauge_audit"
        ]["minimum_second_cut_rank"] <= 9,
        "causal_cut_audit_still_required": True,
    }
    result = {
        "experiment": "natural-label covariance of canonical MPO memory",
        "premortem": {
            "observable_flag": (
                "canonical Lehmer MPO rank may encode serialization rather than "
                "unlabeled causal memory"
            ),
            "gauge_action": "all 24 relabelings of event identities",
            "non_gauge_control": "all 24 permutations of positions within histories",
        },
        "rows": rows,
        "decision": decision,
        "scope": (
            "Value relabeling tests natural-label covariance only. It does not "
            "make a sequential MPO rank into an invariant causal-cut capacity."
        ),
    }
    (HERE / "natural_label_mpo_covariance.json").write_text(
        json.dumps(result, indent=2), encoding="utf-8"
    )
    print(json.dumps(decision, indent=2))
    for name, row in rows.items():
        print(name)
        print("  gauge  ", row["event_identity_relabeling_gauge_audit"]["rank_distribution"])
        print("  control", row["history_position_permutation_control"]["rank_distribution"])


if __name__ == "__main__":
    main()
