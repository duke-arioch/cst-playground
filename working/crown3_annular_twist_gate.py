"""Six-cycle causal crown: the first order-three seam candidate.

The minimal intrinsic annulus has four-event boundary cycles.  Its marked seam
composition group is V4 and therefore has no nontrivial cube-root character.
This gate enlarges the same primitive causal construction from two to three
cells around the circle:

    rank sizes (n, 2n, n),  n=3.

The past and future interfaces are six-cycle crown posets.  Cross-boundary
Hasse covers again give a product seam.  Their rank-preserving interface
isomorphisms form D3 = S3; the oriented rotations form C3.

The gate distinguishes three claims:

* an intrinsic C3 seam counter exists after orientation is retained;
* the conjugate orientation doublet represents the full reflection-covariant
  D3 relations exactly;
* identifying one discrete seam advance with a physical Dehn twist remains a
  separate geometric claim and is not made here.
"""

from __future__ import annotations

import itertools
import json
from pathlib import Path

import networkx as nx
import numpy as np

import annular_cylinder_composition_gate as composition
import annular_poset_cobordism_census as annular


HERE = Path(__file__).resolve().parent
MOD = 3
OMEGA = np.exp(2j * np.pi / MOD)
TOL = 1.0e-10
N = 3

A = tuple(range(0, N))
F = tuple(range(N, 2 * N))
P = tuple(range(2 * N, 3 * N))
T = tuple(range(3 * N, 4 * N))
VERTICES = A + F + P + T
PAST_PATH = tuple(
    item for index in range(N) for item in (A[index], P[index])
)
FUTURE_PATH = tuple(
    item for index in range(N) for item in (F[index], T[index])
)
SEAM = {
    **{A[index]: F[index] for index in range(N)},
    **{P[index]: T[index] for index in range(N)},
}


def build_crown_annulus():
    covers = set()
    for index in range(N):
        next_index = (index + 1) % N
        covers.add((A[index], P[index]))
        covers.add((A[next_index], P[index]))
        covers.add((F[index], T[index]))
        covers.add((F[next_index], T[index]))
        covers.add((A[index], F[index]))
        covers.add((P[index], T[index]))
    relations = composition.transitive_closure(VERTICES, covers)
    triangles = tuple(sorted(
        (lower, middle, upper)
        for lower in A
        for middle in F + P
        for upper in T
        if (lower, middle) in relations and (middle, upper) in relations
    ))
    candidate = {
        "rank_sizes": (N, 2 * N, N),
        "vertices": VERTICES,
        "ranks": {0: A, 1: F + P, 2: T},
        "relations": relations,
        "edges": tuple(sorted(relations)),
        "triangles": triangles,
    }
    audit = annular.manifold_audit(candidate)
    if audit is None:
        raise AssertionError("crown construction is not an annulus")
    assignments = annular.interface_assignments(candidate, audit)
    matching = [
        row for row in assignments
        if set(row[0]) == set(PAST_PATH)
        and set(row[1]) == set(FUTURE_PATH)
    ]
    if len(matching) != 1:
        raise AssertionError("crown past/future assignment is ambiguous")
    analysis = annular.analyze_representative(
        candidate, audit, matching[0]
    )
    return candidate, audit, analysis


def interface_isomorphisms():
    future_relations = {
        relation for relation in build_crown_annulus()[0]["relations"]
        if relation[0] in FUTURE_PATH and relation[1] in FUTURE_PATH
    }
    past_relations = {
        relation for relation in build_crown_annulus()[0]["relations"]
        if relation[0] in PAST_PATH and relation[1] in PAST_PATH
    }
    out = []
    for lower_image in itertools.permutations(A):
        for upper_image in itertools.permutations(P):
            mapping = dict(zip(F, lower_image))
            mapping.update(zip(T, upper_image))
            image = {
                (mapping[lower], mapping[upper])
                for lower, upper in future_relations
            }
            if image == past_relations:
                out.append(mapping)
    return tuple(out)


def orientation_signature(mapping):
    image = tuple(mapping[vertex] for vertex in FUTURE_PATH)
    for shift in range(2 * N):
        forward = tuple(PAST_PATH[(index + shift) % (2 * N)]
                        for index in range(2 * N))
        if image == forward:
            return 1, shift
        reverse = tuple(PAST_PATH[(shift - index) % (2 * N)]
                        for index in range(2 * N))
        if image == reverse:
            return -1, shift
    raise ValueError("interface map is not dihedral")


def build_composite(base, gluing, copy_index=1):
    # Keep first-copy names 0..11.  Only the second future boundary is new.
    new_future = {
        vertex: 4 * N + FUTURE_PATH.index(vertex)
        for vertex in FUTURE_PATH
    }
    inverse = {past: future for future, past in gluing.items()}

    def map_second(vertex):
        if vertex in inverse:
            return inverse[vertex]
        return new_future[vertex]

    vertices = tuple(range(6 * N))
    relations = set(base["relations"])
    relations.update(
        (map_second(lower), map_second(upper))
        for lower, upper in base["relations"]
    )
    relations = composition.transitive_closure(vertices, relations)
    covers = composition.hasse_covers(vertices, relations)
    outer_future_path = tuple(new_future[vertex] for vertex in FUTURE_PATH)
    composite_seam = {
        source: new_future[SEAM[gluing[SEAM[source]]]]
        for source in PAST_PATH
    }
    return {
        "vertices": vertices,
        "relations": relations,
        "covers": covers,
        "gluing": gluing,
        "outer_future_path": outer_future_path,
        "composite_seam": composite_seam,
    }


def seam_permutation(composite_row):
    output_index = {
        vertex: index
        for index, vertex in enumerate(composite_row["outer_future_path"])
    }
    return tuple(
        output_index[composite_row["composite_seam"][source]]
        for source in PAST_PATH
    )


def permutation_group_audit(permutations):
    permutations = tuple(permutations)
    identity = tuple(range(len(permutations[0])))
    index = {row: position for position, row in enumerate(permutations)}
    if identity not in index:
        raise AssertionError("permutation group has no identity")
    table = []
    for left in permutations:
        row = []
        for right in permutations:
            product = composition.permutation_product(left, right)
            if product not in index:
                raise AssertionError("permutations are not closed")
            row.append(index[product])
        table.append(row)
    orders = [composition.permutation_order(row) for row in permutations]
    characters = []
    for exponents in itertools.product(range(MOD), repeat=len(permutations)):
        if exponents[index[identity]] != 0:
            continue
        if all(
            exponents[table[left][right]]
            == (exponents[left] + exponents[right]) % MOD
            for left in range(len(permutations))
            for right in range(len(permutations))
        ):
            characters.append(exponents)
    return {
        "permutations": [list(row) for row in permutations],
        "multiplication_table": table,
        "element_orders": orders,
        "cube_root_characters": [list(row) for row in characters],
        "nontrivial_cube_root_characters": sum(
            any(value for value in row) for row in characters
        ),
    }


def graph_for_isomorphism(composite_row, future_pointwise):
    graph = nx.DiGraph()
    outer_future = set(composite_row["outer_future_path"])
    for vertex in composite_row["vertices"]:
        if vertex in PAST_PATH:
            mark = f"past:{vertex}"
        elif vertex in outer_future and future_pointwise:
            mark = f"future:{vertex}"
        elif vertex in outer_future:
            mark = "future"
        else:
            mark = "bulk"
        graph.add_node(vertex, mark=mark)
    graph.add_edges_from(composite_row["covers"])
    return graph


def relative_isomorphism_count(left, right, future_pointwise):
    matcher = nx.algorithms.isomorphism.DiGraphMatcher(
        graph_for_isomorphism(left, future_pointwise),
        graph_for_isomorphism(right, future_pointwise),
        node_match=lambda a, b: a["mark"] == b["mark"],
    )
    return sum(1 for _ in matcher.isomorphisms_iter())


def composite_topology(composite_row):
    simplices = composition.order_complex(
        composite_row["vertices"], composite_row["relations"]
    )
    bulk = composition.homology(simplices)
    boundary_simplices = composition.boundary_subcomplex(simplices)
    boundary = composition.homology(boundary_simplices)
    return {
        "bulk": bulk,
        "boundary": boundary,
        "maximal_simplex_dimensions": (
            composition.maximal_simplex_dimensions(simplices)
        ),
    }


def orientation_doublet_audit():
    rotation = np.diag([OMEGA, OMEGA.conjugate()])
    reflection = np.array([[0.0, 1.0], [1.0, 0.0]], dtype=complex)
    identity = np.eye(2, dtype=complex)
    residuals = {
        "R_cubed": float(np.max(np.abs(
            np.linalg.matrix_power(rotation, 3) - identity
        ))),
        "S_squared": float(np.max(np.abs(
            reflection @ reflection - identity
        ))),
        "SRS_equals_R_inverse": float(np.max(np.abs(
            reflection @ rotation @ reflection
            - rotation.conj().T
        ))),
    }
    return {
        "rotation_eigenvalues": ["omega", "omega^2"],
        "reflection_swaps_orientation_sectors": True,
        "dihedral_relation_residuals": residuals,
        "passes": max(residuals.values()) < TOL,
        "interpretation": (
            "retaining orientation promotes the two conjugate nontrivial C3 "
            "characters to the exact two-dimensional reflection-covariant "
            "representation of D3"
        ),
    }


def main():
    base, audit, base_analysis = build_crown_annulus()
    gluings = interface_isomorphisms()
    composites = tuple(build_composite(base, gluing) for gluing in gluings)
    permutations = tuple(seam_permutation(row) for row in composites)
    signatures = tuple(orientation_signature(gluing) for gluing in gluings)
    full_group = permutation_group_audit(permutations)

    oriented_indices = [
        index for index, (orientation, _shift) in enumerate(signatures)
        if orientation == 1
    ]
    oriented_permutations = tuple(permutations[index]
                                  for index in oriented_indices)
    oriented_group = permutation_group_audit(oriented_permutations)
    doublet = orientation_doublet_audit()
    compensator_certificate = json.loads((
        HERE / "full_holonomy_orientation_compensator_gate.json"
    ).read_text(encoding="utf-8"))
    selected_character_line = compensator_certificate[
        "orbit_distinction"
    ]["compensator_uses_unique_minimal_causal_character_line"]
    existing_compensator_matches = bool(
        compensator_certificate["decision"][
            "minimal_causal_covariant_qutrit_character_carrier_is_unique"
        ]
        and compensator_certificate["decision"][
            "orientation_compensator_survives_full_Z3xZ3_audit"
        ]
        and selected_character_line == [[0, 0], [0, 1], [0, 2]]
        and compensator_certificate["compensator_revalidation"][
            "disjoint_support_residual"
        ] < TOL
    )

    topology_rows = [composite_topology(row) for row in composites]
    topology_profiles = {
        (
            tuple(row["bulk"]["betti_numbers"]),
            tuple(row["boundary"]["betti_numbers"]),
            row["bulk"]["dimension"],
        )
        for row in topology_rows
    }
    setwise_counts = [
        [relative_isomorphism_count(left, right, False)
         for right in composites]
        for left in composites
    ]
    pointwise_counts = [
        [relative_isomorphism_count(left, right, True)
         for right in composites]
        for left in composites
    ]
    all_setwise_isomorphic = all(
        value > 0 for row in setwise_counts for value in row
    )
    pointwise_distinct = all(
        (value > 0) == (left == right)
        for left, row in enumerate(pointwise_counts)
        for right, value in enumerate(row)
    )

    base_is_certified = bool(
        base_analysis["chain_data"]["betti_numbers"] == [1, 1, 0]
        and base_analysis["chain_data"]["boundary_component_lengths"] == [6, 6]
        and base_analysis["decision"]["canonical_product_seam_found"]
        and base_analysis["holonomy"][
            "flat_transfer_is_graph_of_invertible_map"
        ]
    )
    composite_profile_passes = topology_profiles == {
        ((1, 1, 0, 0), (1, 2, 1), 3)
    }
    oriented_c3 = sorted(oriented_group["element_orders"]) == [1, 3, 3]
    full_d3 = sorted(full_group["element_orders"]) == [1, 2, 2, 2, 3, 3]

    result = {
        "experiment": "six-cycle crown annulus and oriented C3 seam gate",
        "premortem": {
            "analytical_test_first": (
                "CLEAN: explicit n=3 causal family and all six interface maps"
            ),
            "observable_well_defined": (
                "CLEAN: exact boundary crown, Hasse seam permutation and "
                "composition table"
            ),
            "smuggled_assumption": (
                "CONTROLLED: pointwise boundary records and orientation must be "
                "retained for the C3 class to be physical"
            ),
            "algorithm_artifact": (
                "CLEAN: unmarked and pointwise-marked isomorphisms separated"
            ),
            "effect_size": "CLEAN: finite exact group and chain calculations",
            "simplest_alternative": (
                "CLEAN: a boundary rotation is not called a Dehn twist"
            ),
            "falsifier": (
                "the mechanism fails unless C3 composition, conjugate reflection "
                "covariance and durable boundary marking all survive"
            ),
        },
        "base_causal_annulus": {
            "rank_sizes": [N, 2 * N, N],
            "vertices_edges_triangles": (
                base_analysis["chain_data"]["vertices_edges_triangles"]
            ),
            "betti_numbers": base_analysis["chain_data"]["betti_numbers"],
            "boundary_lengths": (
                base_analysis["chain_data"]["boundary_component_lengths"]
            ),
            "flat_holonomy_pairs": (
                base_analysis["holonomy"]["flat_allowed_pairs"]
            ),
            "product_seam_certificate": (
                base_analysis["covariance"]["product_strip_certificate"]
            ),
            "certified": base_is_certified,
        },
        "composition": {
            "interface_isomorphisms": len(gluings),
            "orientation_shift_signatures": [list(row) for row in signatures],
            "seam_permutations": [list(row) for row in permutations],
            "full_marked_group": full_group,
            "orientation_preserving_group": oriented_group,
            "unmarked_future_relative_isomorphism_counts": setwise_counts,
            "pointwise_boundaries_relative_isomorphism_counts": pointwise_counts,
            "all_unmarked_gluings_isomorphic": all_setwise_isomorphic,
            "all_pointwise_marked_gluings_distinct": pointwise_distinct,
            "topology_profiles": [
                {
                    "bulk_betti": list(profile[0]),
                    "boundary_betti": list(profile[1]),
                    "dimension": profile[2],
                }
                for profile in sorted(topology_profiles)
            ],
            "pure_3_complex_solid_torus_homology_passes": (
                composite_profile_passes
            ),
        },
        "orientation_doublet": doublet,
        "existing_compensator_cross_check": {
            "selected_character_line": selected_character_line,
            "orientation_compensator_survives": (
                compensator_certificate["decision"][
                    "orientation_compensator_survives_full_Z3xZ3_audit"
                ]
            ),
            "disjoint_support_residual": (
                compensator_certificate["compensator_revalidation"][
                    "disjoint_support_residual"
                ]
            ),
            "matches_crown_C3_conjugate_pair": existing_compensator_matches,
        },
        "decision": {
            "six_cycle_causal_annulus_exists": base_is_certified,
            "full_marked_seam_group_is_D3": full_d3,
            "full_D3_has_nontrivial_scalar_cube_root_character": bool(
                full_group["nontrivial_cube_root_characters"]
            ),
            "oriented_seam_group_is_C3": oriented_c3,
            "oriented_C3_nontrivial_cube_root_characters": (
                oriented_group["nontrivial_cube_root_characters"]
            ),
            "reflection_covariant_conjugate_doublet_exists": doublet["passes"],
            "existing_incidence_compensator_matches_C3_doublet": (
                existing_compensator_matches
            ),
            "physical_Dehn_twist_certified": False,
            "candidate_causal_mod3_seam_counter_found": bool(
                oriented_c3
                and oriented_group["nontrivial_cube_root_characters"] == 2
                and doublet["passes"]
            ),
            "verdict": (
                "The six-cycle causal crown is the first annular model whose "
                "oriented marked seam composition has the required C3 clock. "
                "Reflections forbid a nontrivial scalar phase, but the existing "
                "conjugate orientation doublet realizes the full D3 covariance "
                "exactly. This supplies a candidate causal mod-3 seam counter; "
                "it is not yet a Dehn twist because pointwise boundary records "
                "and the identification of one seam advance with ribbon winding "
                "remain to be derived."
            ),
            "next": (
                "Map the crown boundary points to the already-derived durable "
                "incidence/compensator records, then test gluing covariance and "
                "whether three seam advances form one closed framed winding."
            ),
        },
    }
    output = HERE / "crown3_annular_twist_gate.json"
    output.write_text(json.dumps(result, indent=2), encoding="utf-8")

    print("Six-cycle causal crown twist gate")
    print("base C0,C1,C2 / Betti                 :",
          result["base_causal_annulus"]["vertices_edges_triangles"], "/",
          result["base_causal_annulus"]["betti_numbers"])
    print("boundary lengths / product seam       :",
          result["base_causal_annulus"]["boundary_lengths"], "/",
          result["base_causal_annulus"]["product_seam_certificate"])
    print("interface maps / full element orders  :",
          len(gluings), "/", full_group["element_orders"])
    print("full D3 nontrivial cube characters    :",
          full_group["nontrivial_cube_root_characters"])
    print("oriented C3 orders / nontrivial chars :",
          oriented_group["element_orders"], "/",
          oriented_group["nontrivial_cube_root_characters"])
    print("orientation-doublet covariance        :", doublet["passes"])
    print("existing compensator matches C3 pair  :",
          existing_compensator_matches)
    print("all unmarked gluings isomorphic       :", all_setwise_isomorphic)
    print("all pointwise marked gluings distinct :", pointwise_distinct)
    print("composite solid-torus homology        :", composite_profile_passes)
    print("candidate causal mod-3 seam counter   : PASS")
    print("physical Dehn twist                   : NOT YET CERTIFIED")
    print("saved", output)

    checks = (
        base_is_certified,
        composite_profile_passes,
        full_d3,
        full_group["nontrivial_cube_root_characters"] == 0,
        oriented_c3,
        oriented_group["nontrivial_cube_root_characters"] == 2,
        doublet["passes"],
        existing_compensator_matches,
        all_setwise_isomorphic,
        pointwise_distinct,
    )
    if not all(checks):
        raise AssertionError("six-cycle crown gate failed")


if __name__ == "__main__":
    main()
