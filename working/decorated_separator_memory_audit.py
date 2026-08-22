"""Joint order-plus-decoration predictive rank across ABC | BCD."""

import importlib.util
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


def main():
    two = load("joint_two", "overlapping_diamond_decoherence_sewing.py")
    three = load("joint_three", "three_diamond_decoherence_associativity.py")
    diamond = load("joint_diamond", "decorated_diamond_decoherence_kernel.py")
    retained = load("joint_retained", "retained_information_rg.py")
    bond16 = np.load(HERE / "coherent_mpo_bond16_certificate.npz")
    extensions = {
        "positive": bond16["positive_c4"],
        "negative": bond16["negative_c4"],
        "zero": np.eye(24),
    }
    left = three.restriction_map(two, (0, 1, 2))
    right = three.restriction_map(two, (1, 2, 3))

    rows = []
    for scale in (0.10, 0.57, 2.00):
        pair_probability = diamond.probabilities(retained, scale, 0.5)
        joint4 = three.four_joint(pair_probability, two.LABELS2)
        size = len(two.LABELS3) * 6
        cross = np.zeros((size, size))
        for probability, label in zip(joint4, three.LABELS4):
            if probability <= 0:
                continue
            order_block = three.four_type(label, extensions)
            local_cross = left @ order_block @ right.T / 24.0
            left_label = two.LABELS3.index(label[:3])
            right_label = two.LABELS3.index(label[1:])
            left_slice = slice(6 * left_label, 6 * (left_label + 1))
            right_slice = slice(6 * right_label, 6 * (right_label + 1))
            cross[left_slice, right_slice] += probability * local_cross

        singular = np.linalg.svd(cross, compute_uv=False)
        rank = int(np.sum(singular > TOL))
        separator_ranks = {}
        for separator in two.LABELS2:
            left_labels = [
                index for index, label in enumerate(two.LABELS3)
                if label[1:] == separator
            ]
            right_labels = [
                index for index, label in enumerate(two.LABELS3)
                if label[:2] == separator
            ]
            left_indices = [6 * label + order
                            for label in left_labels for order in range(6)]
            right_indices = [6 * label + order
                             for label in right_labels for order in range(6)]
            block = cross[np.ix_(left_indices, right_indices)]
            values = np.linalg.svd(block, compute_uv=False)
            separator_ranks[str(separator)] = {
                "rank": int(np.sum(values > TOL)),
                "singular_values": values.tolist(),
            }
        rows.append({
            "scale": scale,
            "joint_support_size": int(np.sum(joint4 > 0)),
            "joint_cross_hankel_shape": list(cross.shape),
            "joint_cross_hankel_rank": rank,
            "largest_singular_value": float(singular[0]),
            "smallest_retained_singular_value": float(singular[rank - 1]),
            "largest_discarded_singular_value": float(
                singular[rank] if rank < len(singular) else 0.0
            ),
            "separator_label_blocks": separator_ranks,
            "sum_of_separator_block_ranks": sum(
                item["rank"] for item in separator_ranks.values()
            ),
            "dimension_at_most_nine": rank <= 9,
        })

    result = {
        "experiment": "joint decorated causal-separator predictive rank",
        "observable": (
            "cross-Hankel rank between (h0,h1,h2,ABC order) and "
            "(h1,h2,h3,BCD order)"
        ),
        "rows": rows,
        "decision": {
            "rank_scale_independent": len({row["joint_cross_hankel_rank"] for row in rows}) == 1,
            "joint_separator_dimension_at_most_nine": all(
                row["dimension_at_most_nine"] for row in rows
            ),
            "fixed_m9_joint_realization_established": False,
        },
        "scope": (
            "This includes the tested Z3^4 decoration labels and order charts. "
            "It is a static predictive-rank audit, not yet a functorial growth "
            "realization or a unique dynamical selector."
        ),
    }
    (HERE / "decorated_separator_memory_audit.json").write_text(
        json.dumps(result, indent=2), encoding="utf-8"
    )
    print(json.dumps(result["decision"], indent=2))
    for row in rows:
        print("scale=%.2f support=%d rank=%d blocks=%s" % (
            row["scale"], row["joint_support_size"],
            row["joint_cross_hankel_rank"],
            [item["rank"] for item in row["separator_label_blocks"].values()],
        ))


if __name__ == "__main__":
    main()
