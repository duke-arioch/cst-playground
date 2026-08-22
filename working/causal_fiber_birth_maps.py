"""Audit functorial birth maps on the four-birth commuting diamond.

The test deliberately avoids comparing eigenvector/SVD bases.  Such bases are
gauge choices.  Instead it factors each positive semidefinite Gram matrix and
constructs the unique isometric embedding induced by a causal restriction.
The two composites BC -> ABC -> ABCD and BC -> BCD -> ABCD are then compared
as maps into the same final supported Gram space.
"""

from __future__ import annotations

import importlib.util
import itertools
import json
from pathlib import Path

import numpy as np


HERE = Path(__file__).resolve().parent
TOL = 2.0e-8


def load(name, filename):
    spec = importlib.util.spec_from_file_location(name, HERE / filename)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def max_abs(value):
    value = np.asarray(value)
    return float(np.max(np.abs(value))) if value.size else 0.0


def gram_factor(matrix, tolerance=1.0e-8):
    """Return a minimal F with F.T @ F equal to the PSD part of matrix."""
    matrix = (np.asarray(matrix) + np.asarray(matrix).T) / 2.0
    values, vectors = np.linalg.eigh(matrix)
    scale = max(1.0, float(np.max(np.abs(values))))
    keep = values > tolerance * scale
    factor = np.sqrt(values[keep])[:, None] * vectors[:, keep].T
    reconstructed = factor.T @ factor
    return factor, {
        "rank": int(np.sum(keep)),
        "minimum_eigenvalue": float(values[0]),
        "factorization_residual": max_abs(reconstructed - matrix),
    }


def induced_isometry(coarse, fine, restriction, multiplicity):
    """Construct the supported-space embedding induced by a marginal map."""
    coarse_factor, coarse_data = gram_factor(coarse)
    fine_factor, fine_data = gram_factor(fine)
    target = fine_factor @ restriction.T / np.sqrt(multiplicity)
    embedding = target @ np.linalg.pinv(coarse_factor, rcond=1.0e-10)
    identity = np.eye(coarse_factor.shape[0])
    return embedding, {
        "coarse_rank": coarse_data["rank"],
        "fine_rank": fine_data["rank"],
        "coarse_factorization_residual": coarse_data["factorization_residual"],
        "fine_factorization_residual": fine_data["factorization_residual"],
        "coarse_minimum_eigenvalue": coarse_data["minimum_eigenvalue"],
        "fine_minimum_eigenvalue": fine_data["minimum_eigenvalue"],
        "marginal_gram_residual": max_abs(
            restriction @ fine @ restriction.T - multiplicity * coarse
        ),
        "intertwining_residual": max_abs(embedding @ coarse_factor - target),
        "isometry_residual": max_abs(embedding.T @ embedding - identity),
    }


def sector_audit(
        name, c2, c3_left, c3_right, c4, two, three,
        left=None, right=None):
    if left is None:
        left = three.restriction_map(two, (0, 1, 2))
    if right is None:
        right = three.restriction_map(two, (1, 2, 3))

    # Add A to BC, then D to ABC.
    add_a, add_a_data = induced_isometry(c2, c3_left, two.M_RIGHT, 3.0)
    add_d_after_a, add_d_after_a_data = induced_isometry(
        c3_left, c4, left, 4.0
    )

    # Add D to BC, then A to BCD.
    add_d, add_d_data = induced_isometry(c2, c3_right, two.M_LEFT, 3.0)
    add_a_after_d, add_a_after_d_data = induced_isometry(
        c3_right, c4, right, 4.0
    )

    path_a_then_d = add_d_after_a @ add_a
    path_d_then_a = add_a_after_d @ add_d
    final_factor, final_data = gram_factor(c4)
    nested_left = two.M_RIGHT @ left
    nested_right = two.M_LEFT @ right
    direct_left = final_factor @ nested_left.T / np.sqrt(12.0)
    direct_right = final_factor @ nested_right.T / np.sqrt(12.0)
    c2_factor, _ = gram_factor(c2)

    projector_left = path_a_then_d @ path_a_then_d.T
    projector_right = path_d_then_a @ path_d_then_a.T
    data = {
        "name": name,
        "rank_profile": [
            add_a_data["coarse_rank"],
            add_a_data["fine_rank"],
            final_data["rank"],
        ],
        "left_chart_rank": add_a_data["fine_rank"],
        "right_chart_rank": add_d_data["fine_rank"],
        "nested_restriction_residual": max_abs(nested_left - nested_right),
        "path_map_residual": max_abs(path_a_then_d - path_d_then_a),
        "path_projector_residual": max_abs(projector_left - projector_right),
        "left_direct_embedding_residual": max_abs(
            path_a_then_d @ c2_factor - direct_left
        ),
        "right_direct_embedding_residual": max_abs(
            path_d_then_a @ c2_factor - direct_right
        ),
        "direct_path_residual": max_abs(direct_left - direct_right),
        "birth_steps": {
            "add_A_to_BC": add_a_data,
            "add_D_to_ABC": add_d_after_a_data,
            "add_D_to_BC": add_d_data,
            "add_A_to_BCD": add_a_after_d_data,
        },
    }
    all_residuals = [
        data["nested_restriction_residual"],
        data["path_map_residual"],
        data["path_projector_residual"],
        data["left_direct_embedding_residual"],
        data["right_direct_embedding_residual"],
        data["direct_path_residual"],
    ]
    for step in data["birth_steps"].values():
        all_residuals.extend([
            step["coarse_factorization_residual"],
            step["fine_factorization_residual"],
            step["marginal_gram_residual"],
            step["intertwining_residual"],
            step["isometry_residual"],
        ])
    data["maximum_gate_residual"] = max(all_residuals)
    data["passes"] = data["maximum_gate_residual"] < TOL
    return data


def c2_for_label(two, label):
    overlap = two.local_overlap(label)
    return np.asarray(((1.0, overlap), (overlap, 1.0)))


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


def main():
    two = load("birth_two", "overlapping_diamond_decoherence_sewing.py")
    three = load("birth_three", "three_diamond_decoherence_associativity.py")
    diamond = load("birth_diamond", "decorated_diamond_decoherence_kernel.py")
    retained = load("birth_retained", "retained_information_rg.py")

    physical = np.load(HERE / "coherent_mpo_bond16_certificate.npz")
    alternative = np.load(HERE / "coherent_mpo_bond9_certificate.npz")
    extensions = {
        "positive": physical["positive_c4"],
        "negative": physical["negative_c4"],
        "zero": np.eye(24),
    }

    representatives = {
        "positive_physical": (
            np.ones((2, 2)), two.C_POSITIVE, two.C_POSITIVE,
            extensions["positive"],
        ),
        "negative_physical": (
            np.asarray(((1.0, -0.5), (-0.5, 1.0))),
            two.C_NEGATIVE, two.C_NEGATIVE, extensions["negative"],
        ),
        "zero_physical": (
            np.eye(2), np.eye(6), np.eye(6), extensions["zero"],
        ),
        "negative_alternative": (
            np.asarray(((1.0, -0.5), (-0.5, 1.0))),
            alternative["negative_c3"], alternative["negative_c3"],
            alternative["negative_c4"],
        ),
    }
    sector_rows = {
        name: sector_audit(name, *matrices, two, three)
        for name, matrices in representatives.items()
    }
    for name, matrices in representatives.items():
        c2, c3_left, c3_right, c4 = matrices
        label_rows = []
        for relabeling in itertools.permutations(range(4)):
            relabeled_c4 = relabel_matrix(c4, three.PERMS4, relabeling)
            left = three.restriction_map(
                two, tuple(relabeling[index] for index in (0, 1, 2))
            )
            right = three.restriction_map(
                two, tuple(relabeling[index] for index in (1, 2, 3))
            )
            label_rows.append(sector_audit(
                str(relabeling), c2, c3_left, c3_right, relabeled_c4,
                two, three, left, right,
            ))
        sector_rows[name]["natural_label_audit"] = {
            "count": len(label_rows),
            "maximum_gate_residual": max(
                row["maximum_gate_residual"] for row in label_rows
            ),
            "maximum_path_map_residual": max(
                row["path_map_residual"] for row in label_rows
            ),
            "all_pass": all(row["passes"] for row in label_rows),
        }

    # The support is scale-independent, but we verify that fact at all three
    # scales used in the preceding decorated-separator census.
    support_by_scale = {}
    supported_labels = None
    for scale in (0.10, 0.57, 2.00):
        pair_probability = diamond.probabilities(retained, scale, 0.5)
        joint4 = three.four_joint(pair_probability, two.LABELS2)
        support = [
            label for probability, label in zip(joint4, three.LABELS4)
            if probability > 1.0e-14
        ]
        support_by_scale[str(scale)] = [list(label) for label in support]
        if supported_labels is None:
            supported_labels = support

    decorated_rows = []
    for label in supported_labels:
        c2 = c2_for_label(two, label[1:3])
        c3_left = three.three_type(two, label[:3])
        c3_right = three.three_type(two, label[1:])
        c4 = three.four_type(label, extensions)
        row = sector_audit(str(label), c2, c3_left, c3_right, c4, two, three)
        row["decoration"] = list(label)
        row["public_boundary_key"] = list(label[1:3])
        row["sector"] = (
            "positive" if label == (0, 0, 0, 0)
            else "negative" if len(set(label)) == 1
            else "zero"
        )
        decorated_rows.append(row)

    support_invariant = all(
        support_by_scale[key] == support_by_scale["0.1"]
        for key in support_by_scale
    )
    sector_counts = {
        name: sum(row["sector"] == name for row in decorated_rows)
        for name in ("positive", "negative", "zero")
    }
    chart_rank_counts = {}
    for row in decorated_rows:
        key = str(row["left_chart_rank"])
        chart_rank_counts[key] = chart_rank_counts.get(key, 0) + 1

    result = {
        "experiment": "birth-induced causal-fiber maps",
        "question": (
            "Do add-A/add-D birth maps commute on the supported decorated "
            "four-birth diamond?"
        ),
        "comparison_rule": (
            "Compare supported Gram-space embeddings and projectors, not raw "
            "eigenvector or SVD bases."
        ),
        "tolerance": TOL,
        "sector_representatives": sector_rows,
        "decorated_support": {
            "count": len(supported_labels),
            "scale_invariant": support_invariant,
            "support_by_scale": support_by_scale,
            "sector_counts": sector_counts,
            "chart_fiber_rank_counts": chart_rank_counts,
            "rows": decorated_rows,
        },
        "decision": {
            "nested_causal_restrictions_commute": all(
                row["nested_restriction_residual"] < TOL
                for row in sector_rows.values()
            ),
            "all_representative_birth_maps_are_isometries_and_commute": all(
                row["passes"] for row in sector_rows.values()
            ),
            "all_24_natural_labels_pass": all(
                row["natural_label_audit"]["all_pass"]
                for row in sector_rows.values()
            ),
            "all_supported_decorated_histories_pass": all(
                row["passes"] for row in decorated_rows
            ),
            "supported_decoration_count": len(supported_labels),
            "rank4_rank6_chart_fibers_recovered": (
                chart_rank_counts == {"4": 1, "6": 26}
            ),
            "selects_unique_global_extension": False,
        },
        "interpretation": (
            "The causal restriction maps induce a path-independent family of "
            "isometric embeddings on every supported decorated history.  The "
            "rank-4 positive chart and rank-6 negative/zero charts therefore "
            "fit together as a dimension-changing fiber system over the public "
            "Z3^2 boundary keys.  This is a coherence result, not a uniqueness "
            "result: the second negative extension also passes."
        ),
    }

    output = HERE / "causal_fiber_birth_maps.json"
    output.write_text(json.dumps(result, indent=2), encoding="utf-8")

    print("support", len(supported_labels), sector_counts, "ranks", chart_rank_counts)
    for name, row in sector_rows.items():
        print(
            "%-22s ranks=%s max=%.3e path=%.3e pass=%s" % (
                name, row["rank_profile"], row["maximum_gate_residual"],
                row["path_map_residual"], row["passes"],
            )
        )
    print("decorated max", max(row["maximum_gate_residual"] for row in decorated_rows))
    print(json.dumps(result["decision"], indent=2))
    print("wrote", output)


if __name__ == "__main__":
    main()
