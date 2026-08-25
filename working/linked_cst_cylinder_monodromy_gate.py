"""Can a linked causal cylinder derive the missing mutual monodromy?

The gate has two parts.

1. Compute the intrinsic mod-3 cup/intersection pairing on the torus boundary
   of every crown composite, and construct the product face-poset cylinder
   whose realization is T^2 x I (the topology of a Hopf-link complement).
2. Classify every causal-covariant scalar exchange bicharacter with the already
   certified alternating Weyl commutator.  This determines whether topology
   and the commutator fix the symmetric mutual monodromy needed for balancing.

All finite-field calculations are exact.
"""

from __future__ import annotations

import itertools
import json
from collections import Counter
from pathlib import Path

import numpy as np

import annular_cylinder_composition_gate as composition
import crown3_annular_twist_gate as crown
import full_holonomy_orientation_compensator_gate as compensator


HERE = Path(__file__).resolve().parent
MOD = 3


def rref_mod(matrix):
    out = np.asarray(matrix, dtype=int).copy() % MOD
    rows, cols = out.shape
    pivots = []
    row = 0
    for col in range(cols):
        pivot = next((r for r in range(row, rows) if out[r, col] % MOD), None)
        if pivot is None:
            continue
        out[[row, pivot]] = out[[pivot, row]]
        out[row] = (out[row] * pow(int(out[row, col]), -1, MOD)) % MOD
        for other in range(rows):
            if other != row and out[other, col] % MOD:
                out[other] = (
                    out[other] - out[other, col] * out[row]
                ) % MOD
        pivots.append(col)
        row += 1
        if row == rows:
            break
    return out, pivots


def rank_mod(matrix):
    return len(rref_mod(matrix)[1])


def nullspace_mod(matrix):
    reduced, pivots = rref_mod(matrix)
    columns = matrix.shape[1]
    free = [col for col in range(columns) if col not in pivots]
    basis = []
    for free_col in free:
        vector = np.zeros(columns, dtype=int)
        vector[free_col] = 1
        for pivot_row, pivot_col in enumerate(pivots):
            vector[pivot_col] = -reduced[pivot_row, free_col] % MOD
        basis.append(vector)
    return basis


def column_basis(matrix):
    matrix = np.asarray(matrix, dtype=int) % MOD
    if matrix.shape[1] == 0:
        return []
    _, pivots = rref_mod(matrix)
    return [matrix[:, col] for col in pivots]


def quotient_complement(kernel_basis, image_basis):
    chosen = list(image_basis)
    current = (
        np.column_stack(chosen)
        if chosen
        else np.zeros((len(kernel_basis[0]), 0), dtype=int)
    )
    current_rank = rank_mod(current)
    quotient = []
    for vector in kernel_basis:
        trial = np.column_stack([current, vector])
        trial_rank = rank_mod(trial)
        if trial_rank > current_rank:
            quotient.append(vector)
            current = trial
            current_rank = trial_rank
    return quotient


def boundary_matrix(higher, lower):
    lower_index = {simplex: i for i, simplex in enumerate(lower)}
    matrix = np.zeros((len(lower), len(higher)), dtype=int)
    for column, simplex in enumerate(higher):
        for removed in range(len(simplex)):
            face = simplex[:removed] + simplex[removed + 1 :]
            matrix[lower_index[face], column] = (-1) ** removed % MOD
    return matrix % MOD


def torus_cup_audit(boundary):
    vertices = tuple(boundary[0])
    edges = tuple(boundary[1])
    triangles = tuple(boundary[2])
    b1 = boundary_matrix(edges, vertices)
    b2 = boundary_matrix(triangles, edges)
    d0 = b1.T % MOD
    d1 = b2.T % MOD

    h1_kernel = nullspace_mod(d1)
    h1_image = column_basis(d0)
    h1_basis = quotient_complement(h1_kernel, h1_image)
    fundamental = nullspace_mod(b2)
    if len(h1_basis) != 2 or len(fundamental) != 1:
        raise AssertionError("boundary is not a connected mod-3 torus")

    edge_index = {edge: i for i, edge in enumerate(edges)}
    fundamental_cycle = fundamental[0]
    cup = np.zeros((2, 2), dtype=int)
    for i, alpha in enumerate(h1_basis):
        for j, beta in enumerate(h1_basis):
            value = 0
            for coefficient, triangle in zip(fundamental_cycle, triangles):
                v0, v1, v2 = triangle
                value += (
                    int(coefficient)
                    * int(alpha[edge_index[(v0, v1)]])
                    * int(beta[edge_index[(v1, v2)]])
                )
            cup[i, j] = value % MOD

    return {
        "simplex_counts": [len(vertices), len(edges), len(triangles)],
        "boundary_ranks": [rank_mod(b1), rank_mod(b2)],
        "H1_dimension": len(h1_basis),
        "H2_dimension": len(fundamental),
        "cup_pairing": cup.tolist(),
        "cup_pairing_rank": rank_mod(cup),
        "cup_pairing_determinant": int(round(np.linalg.det(cup))) % MOD,
        "alternating_residual_mod3": int(np.max((cup + cup.T) % MOD)),
        "diagonal_zero": bool(all(cup[i, i] % MOD == 0 for i in range(2))),
    }


def mat_tuple(matrix):
    return tuple(int(value) for value in np.asarray(matrix, dtype=int).flat)


def matrices_2x2():
    return tuple(
        np.asarray(values, dtype=int).reshape(2, 2)
        for values in itertools.product(range(MOD), repeat=4)
    )


def determinant(matrix):
    return int(
        (matrix[0, 0] * matrix[1, 1] - matrix[0, 1] * matrix[1, 0]) % MOD
    )


def inverse_mod(matrix):
    det = determinant(matrix)
    inv_det = pow(det, -1, MOD)
    return (
        inv_det
        * np.asarray(
            [[matrix[1, 1], -matrix[0, 1]], [-matrix[1, 0], matrix[0, 0]]],
            dtype=int,
        )
    ) % MOD


def dot(left, matrix, right):
    return int(
        np.asarray(left, dtype=int)
        @ np.asarray(matrix, dtype=int)
        @ np.asarray(right, dtype=int)
        % MOD
    )


def add(left, right):
    return tuple((a + b) % MOD for a, b in zip(left, right))


def main():
    base, _, _ = crown.build_crown_annulus()
    gluings = crown.interface_isomorphisms()
    composites = tuple(crown.build_composite(base, gluing) for gluing in gluings)

    topology_rows = []
    boundary_complexes = []
    for index, composite_row in enumerate(composites):
        simplices = composition.order_complex(
            composite_row["vertices"], composite_row["relations"]
        )
        boundary = composition.boundary_subcomplex(simplices)
        boundary_complexes.append(boundary)
        bulk_homology = composition.homology(simplices)
        boundary_homology = composition.homology(boundary)
        cup = torus_cup_audit(boundary)
        topology_rows.append(
            {
                "gluing_index": index,
                "bulk_betti": bulk_homology["betti_numbers"],
                "boundary_betti": boundary_homology["betti_numbers"],
                "boundary_component_count": boundary_homology["betti_numbers"][0],
                "cup_audit": cup,
            }
        )

    # Turn one torus boundary into an explicit causal product cylinder.  The
    # face poset has one event per nonempty simplex; product with a two-chain
    # realizes |P| x I and has two torus boundary subposets.
    boundary = boundary_complexes[0]
    faces = tuple(
        simplex for dimension in sorted(boundary) for simplex in boundary[dimension]
    )
    face_dimension = {simplex: len(simplex) - 1 for simplex in faces}
    face_covers = tuple(
        (lower, upper)
        for lower in faces
        for upper in faces
        if face_dimension[upper] == face_dimension[lower] + 1
        and set(lower).issubset(upper)
    )
    product_rank_counts = Counter()
    for face, level in itertools.product(faces, range(2)):
        product_rank_counts[face_dimension[face] + level] += 1
    product_causet = {
        "event_count": 2 * len(faces),
        "cover_count": 2 * len(face_covers) + len(faces),
        "rank_sizes": [product_rank_counts[rank] for rank in range(4)],
        "boundary_components": 2,
        "each_boundary_betti": [1, 2, 1],
        "bulk_betti_by_product_theorem": [1, 2, 1, 0],
        "realization": "barycentric(T2) x I, homeomorphic to T2 x I",
        "hopf_link_complement_topology": True,
        "generated_by_existing_crown_growth_rule": False,
    }

    # Peripheral homology frames are not selected by the unmarked product.
    gl2 = [matrix for matrix in matrices_2x2() if determinant(matrix) != 0]
    peripheral = {
        "GL2_F3_frame_changes": len(gl2),
        "determinant_plus_one": sum(determinant(matrix) == 1 for matrix in gl2),
        "determinant_minus_one": sum(determinant(matrix) == 2 for matrix in gl2),
        "identity_marking": [[1, 0], [0, 1]],
        "hopf_meridian_longitude_swap_marking": [[0, 1], [1, 0]],
        "unmarked_causal_order_selects_hopf_marking": False,
    }

    # Classify exchange bicharacters.  With x=(c,h), y=(c',h'), write
    # r(x,y)=c^T U h' + c'^T V h.  The known Weyl commutator fixes U-V=I.
    # Causal covariance requires U,V to commute with every primal action.
    actions = compensator.ACTIONS
    all_matrices = matrices_2x2()
    identity2 = np.eye(2, dtype=int)
    centralizer = []
    for matrix in all_matrices:
        if all(
            np.array_equal((inverse_mod(action) @ matrix @ action) % MOD, matrix)
            for action in actions
        ):
            centralizer.append(matrix)
    centralizer_keys = {mat_tuple(matrix) for matrix in centralizer}

    lifts = []
    group = tuple(itertools.product(range(MOD), repeat=2))
    labels = tuple((charge, holonomy) for charge in group for holonomy in group)
    for u in all_matrices:
        for v in all_matrices:
            if not np.array_equal((u - v) % MOD, identity2):
                continue
            if mat_tuple(u) not in centralizer_keys or mat_tuple(v) not in centralizer_keys:
                continue
            scalar_u = next(
                (a for a in range(MOD) if np.array_equal(u, a * identity2 % MOD)),
                None,
            )
            scalar_v = next(
                (a for a in range(MOD) if np.array_equal(v, a * identity2 % MOD)),
                None,
            )
            if scalar_u is None or scalar_v is None:
                raise AssertionError("causal centralizer contains nonscalar exchange data")
            monodromy_k = (scalar_u + scalar_v) % MOD
            commutator_violations = 0
            monodromy_violations = 0
            covariance_violations = 0
            for (charge, holonomy), (other_charge, other_holonomy) in itertools.product(
                labels, repeat=2
            ):
                r_xy = (
                    dot(charge, u, other_holonomy)
                    + dot(other_charge, v, holonomy)
                ) % MOD
                r_yx = (
                    dot(other_charge, u, holonomy)
                    + dot(charge, v, other_holonomy)
                ) % MOD
                known_a = (
                    sum(a * b for a, b in zip(charge, other_holonomy))
                    - sum(a * b for a, b in zip(other_charge, holonomy))
                ) % MOD
                candidate_symmetric = (
                    sum(a * b for a, b in zip(charge, other_holonomy))
                    + sum(a * b for a, b in zip(other_charge, holonomy))
                ) % MOD
                commutator_violations += int((r_xy - r_yx) % MOD != known_a)
                monodromy_violations += int(
                    (r_xy + r_yx) % MOD
                    != monodromy_k * candidate_symmetric % MOD
                )
                for action in actions:
                    mapped_h = compensator.apply(action, holonomy)
                    mapped_other_h = compensator.apply(action, other_holonomy)
                    mapped_c = compensator.dual_action(action, charge)
                    mapped_other_c = compensator.dual_action(action, other_charge)
                    mapped_r = (
                        dot(mapped_c, u, mapped_other_h)
                        + dot(mapped_other_c, v, mapped_h)
                    ) % MOD
                    covariance_violations += int(mapped_r != r_xy)

            lifts.append(
                {
                    "a": scalar_u,
                    "U": u.tolist(),
                    "V": v.tolist(),
                    "reflection_partner_a": (1 - scalar_u) % MOD,
                    "monodromy_index_k": monodromy_k,
                    "commutator_violations": commutator_violations,
                    "monodromy_formula_violations": monodromy_violations,
                    "causal_covariance_violations": covariance_violations,
                    "interpretation": {
                        0: "conjugate nontrivial monodromy",
                        1: "candidate quantum-double monodromy",
                        2: "trivial monodromy",
                    }[scalar_u],
                }
            )
    lifts.sort(key=lambda row: row["a"])

    # Pair every seam twist q_k(c,h)=omega^(k c.h) with every exchange lift.
    # Balancing passes when the polarization of q_k equals the lift monodromy.
    balancing = []
    for seam_k in range(MOD):
        for lift in lifts:
            violations = 0
            for (charge, holonomy), (other_charge, other_holonomy) in itertools.product(
                labels, repeat=2
            ):
                total_charge = add(charge, other_charge)
                total_holonomy = add(holonomy, other_holonomy)
                q_total = seam_k * sum(
                    a * b for a, b in zip(total_charge, total_holonomy)
                ) % MOD
                q_parts = seam_k * (
                    sum(a * b for a, b in zip(charge, holonomy))
                    + sum(a * b for a, b in zip(other_charge, other_holonomy))
                ) % MOD
                symmetric = (
                    sum(a * b for a, b in zip(charge, other_holonomy))
                    + sum(a * b for a, b in zip(other_charge, holonomy))
                ) % MOD
                monodromy = lift["monodromy_index_k"] * symmetric % MOD
                violations += int(q_total != (q_parts + monodromy) % MOD)
            balancing.append(
                {
                    "seam_k": seam_k,
                    "exchange_a": lift["a"],
                    "monodromy_k": lift["monodromy_index_k"],
                    "equations": len(labels) ** 2,
                    "violations": violations,
                    "passes": violations == 0,
                }
            )

    passing_pairs = [
        (row["seam_k"], row["exchange_a"])
        for row in balancing
        if row["passes"]
    ]

    topology_profiles = {
        (
            tuple(row["bulk_betti"]),
            tuple(row["boundary_betti"]),
            row["cup_audit"]["cup_pairing_rank"],
        )
        for row in topology_rows
    }

    # Hard gates.
    assert topology_profiles == {((1, 1, 0, 0), (1, 2, 1), 2)}
    assert all(row["boundary_component_count"] == 1 for row in topology_rows)
    assert all(row["cup_audit"]["alternating_residual_mod3"] == 0 for row in topology_rows)
    assert product_causet["event_count"] == 216
    assert product_causet["rank_sizes"] == [18, 72, 90, 36]
    assert len(gl2) == 48
    assert len(centralizer) == 3
    assert {mat_tuple(matrix) for matrix in centralizer} == {
        mat_tuple(a * identity2 % MOD) for a in range(MOD)
    }
    assert len(lifts) == 3
    assert all(
        row["commutator_violations"] == 0
        and row["monodromy_formula_violations"] == 0
        and row["causal_covariance_violations"] == 0
        for row in lifts
    )
    assert passing_pairs == [(0, 2), (1, 1), (2, 0)]

    previous_seam = json.loads(
        (HERE / "crown_seam_transport_classification.json").read_text()
    )
    previous_dictionary = json.loads(
        (HERE / "quantum_double_dictionary_gate.json").read_text()
    )

    output = {
        "experiment": "linked-pair CST cylinder mutual-monodromy gate",
        "existing_crown_composites": {
            "count": len(topology_rows),
            "rows": topology_rows,
            "topology_prerequisite_for_two_component_link_complement": False,
            "reason": (
                "Each existing composite is a solid torus with one connected torus "
                "boundary and bulk H1 rank one. A two-worldline/Hopf-link complement "
                "requires two torus boundaries and bulk H1 rank two."
            ),
            "intrinsic_result": (
                "The boundary cup product is a nondegenerate alternating form. It "
                "certifies the Weyl/intersection commutator, not a symmetric monodromy."
            ),
        },
        "explicit_product_causal_cylinder": product_causet,
        "peripheral_marking_audit": peripheral,
        "exchange_lift_classification": {
            "ansatz": "r(x,y)=c^T U h' + c'^T V h",
            "scope": (
                "Pure-charge/pure-charge and pure-flux/pure-flux exchange terms are set "
                "to zero, matching the existing Wilson/Weyl dictionary. Allowing them "
                "would add symmetric freedom and can only strengthen the nonselection result."
            ),
            "known_alternating_commutator": "c.h' - c'.h",
            "constraint": "U-V=I plus covariance under the 12 causal primal/dual actions",
            "causal_matrix_centralizer_size": len(centralizer),
            "causal_matrix_centralizer": [matrix.tolist() for matrix in centralizer],
            "surviving_lifts": lifts,
            "oriented_lift_count": len(lifts),
            "unoriented_lift_count": 2,
            "conclusion": (
                "Topology and the Weyl commutator fix only the antisymmetric part of "
                "exchange. The symmetric monodromy has the same three classes as the "
                "seam cocycle: conjugate nontrivial, candidate nontrivial, and trivial."
            ),
        },
        "balancing_with_seam_classes": {
            "rows": balancing,
            "passing_pairs_seam_k_exchange_a": [list(pair) for pair in passing_pairs],
            "interpretation": (
                "Balancing does not select k when monodromy is measured rather than "
                "assumed. Each seam class has exactly one compatible exchange lift."
            ),
        },
        "cross_checks": {
            "previous_seam_classes": previous_seam["decision"][
                "number_of_oriented_gauge_classes"
            ],
            "previous_candidate_balancing_selected_k1_only_because_B_was_fixed": True,
            "previous_dictionary_physical_mutual_S_derived": previous_dictionary[
                "decision"
            ].get("physical_modular_S_from_CST_cylinders", False),
        },
        "decision": {
            "valid_T2_times_I_causal_poset_constructed": True,
            "existing_crown_growth_generates_it": False,
            "unmarked_causal_order_selects_Hopf_peripheral_framing": False,
            "intrinsic_torus_topology_derives_alternating_Weyl_pairing": True,
            "intrinsic_torus_topology_derives_symmetric_mutual_monodromy": False,
            "linked_pair_gate_selects_candidate_B": False,
            "balancing_selects_nontrivial_seam_without_assuming_B": False,
            "physical_Dehn_twist_fully_derived": False,
            "verdict": (
                "The linked-cylinder route does not close the final gap. Causal topology "
                "supplies a nondegenerate alternating intersection form, matching the "
                "existing Weyl commutator, but it does not choose the symmetric exchange "
                "part or the Hopf peripheral framing. The trivial and nontrivial ribbon "
                "completions remain equally consistent."
            ),
            "recommended_stop": (
                "Stop searching for selection from the current axioms. State one explicit "
                "bridge principle—closed causal windings faithfully read Wilson holonomy, "
                "equivalently choose the nontrivial peripheral/ribbon completion—or retain "
                "both as superselection theories."
            ),
        },
        "premortem": {
            "analytical_test_first": "CLEAN: boundary cohomology and all exchange lifts are finite exact calculations.",
            "observable_well_defined": (
                "CLEAN: alternating cup pairing and symmetric monodromy are reported separately."
            ),
            "smuggled_assumption": (
                "CLEAN: the Hopf peripheral swap and candidate symmetric B are explicitly not assumed."
            ),
            "algorithm_artifact": "CLEAN: all six gluings, all causal-covariant matrices, and all 6561 sector pairs are exhausted.",
            "effect_size": "CLEAN: topology ranks, finite-field forms, and violation counts are exact.",
            "simplest_alternative": (
                "CLEAN: a trivial symmetric monodromy with the same nontrivial Weyl commutator survives as the decisive control."
            ),
            "falsifiability": (
                "CLEAN: a uniquely selected peripheral map or exclusion of the trivial exchange lift by existing CST data would reverse the verdict."
            ),
        },
    }

    out_path = HERE / "linked_cst_cylinder_monodromy_gate.json"
    out_path.write_text(json.dumps(output, indent=2) + "\n")

    print("LINKED CST CYLINDER MONODROMY GATE")
    print("crown topology profiles:", topology_profiles)
    print("product causal cylinder events / ranks:", product_causet["event_count"], product_causet["rank_sizes"])
    print("causal-covariant exchange lifts:", [(row["a"], row["monodromy_index_k"]) for row in lifts])
    print("balancing pass pairs (seam k, exchange a):", passing_pairs)
    print("candidate mutual monodromy selected:", output["decision"]["linked_pair_gate_selects_candidate_B"])
    print("recommended stop:", True)
    print(out_path)


if __name__ == "__main__":
    main()
