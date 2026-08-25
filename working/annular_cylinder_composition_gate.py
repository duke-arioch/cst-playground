"""Functorial composition gate for the minimal intrinsic causal annulus.

Two copies of the certified eight-event annular causet are glued by each of
the four order-isomorphisms between the future K2,2 boundary of the first and
the past K2,2 boundary of the second.  The gluing is performed in Poset: the
interface events are identified and the union is transitively closed.

The gate asks three questions before any character phase is introduced:

1. Is the order complex closed under cylinder composition?
2. Do different interface identifications give distinct relative causets?
3. Does the composed Hasse seam carry an additive winding observable?

All chain homology is exact over F_3.  Poset isomorphisms are checked on the
directed Hasse diagrams, with the outer past fixed pointwise and the outer
future either setwise or pointwise as indicated.
"""

from __future__ import annotations

import itertools
import json
from collections import Counter
from pathlib import Path

import networkx as nx
import numpy as np

import growth_cobordism_twist_census as linear


HERE = Path(__file__).resolve().parent
MOD = 3

BASE_VERTICES = tuple(range(8))
BASE_RELATIONS = frozenset({
    (0, 2), (0, 4), (0, 5), (0, 6), (0, 7),
    (1, 3), (1, 4), (1, 5), (1, 6), (1, 7),
    (2, 6), (2, 7), (3, 6), (3, 7),
    (4, 6), (5, 7),
})
PAST = (0, 4, 1, 5)
FUTURE = (2, 6, 3, 7)
SEAM = {0: 2, 1: 3, 4: 6, 5: 7}
SECOND_NEW = {2: 8, 3: 9, 6: 10, 7: 11}
OUTER_FUTURE = (8, 10, 9, 11)


def transitive_closure(vertices, relations):
    closure = set(relations)
    changed = True
    while changed:
        changed = False
        additions = {
            (left, right)
            for left, middle in closure
            for middle2, right in closure
            if middle == middle2 and left != right
        } - closure
        if additions:
            closure.update(additions)
            changed = True
    if any((right, left) in closure for left, right in closure):
        raise ValueError("gluing created a causal cycle")
    return frozenset(closure)


def hasse_covers(vertices, relations):
    return tuple(sorted(
        (lower, upper)
        for lower, upper in relations
        if not any(
            middle not in (lower, upper)
            and (lower, middle) in relations
            and (middle, upper) in relations
            for middle in vertices
        )
    ))


def interface_gluings():
    rows = []
    for lower_perm in itertools.permutations((0, 1)):
        for upper_perm in itertools.permutations((4, 5)):
            mapping = {
                2: lower_perm[0],
                3: lower_perm[1],
                6: upper_perm[0],
                7: upper_perm[1],
            }
            rows.append(mapping)
    return tuple(rows)


def build_composite(gluing):
    vertices = tuple(range(12))
    inverse_gluing = {second: first for first, second in gluing.items()}

    def map_second(vertex):
        if vertex in inverse_gluing:
            return inverse_gluing[vertex]
        return SECOND_NEW[vertex]

    relations = set(BASE_RELATIONS)
    relations.update(
        (map_second(lower), map_second(upper))
        for lower, upper in BASE_RELATIONS
    )
    relations = transitive_closure(vertices, relations)
    covers = hasse_covers(vertices, relations)
    composite_seam = {
        source: SECOND_NEW[SEAM[gluing[SEAM[source]]]]
        for source in PAST
    }
    return {
        "vertices": vertices,
        "relations": relations,
        "covers": covers,
        "gluing": gluing,
        "composite_seam": composite_seam,
    }


def order_chain(subset, relations):
    subset = tuple(subset)
    if not all(
        (left, right) in relations or (right, left) in relations
        for left, right in itertools.combinations(subset, 2)
    ):
        return None
    predecessor_count = {
        vertex: sum((other, vertex) in relations for other in subset)
        for vertex in subset
    }
    return tuple(sorted(subset, key=lambda vertex: predecessor_count[vertex]))


def order_complex(vertices, relations):
    simplices = {dimension: [] for dimension in range(len(vertices))}
    for width in range(1, len(vertices) + 1):
        for subset in itertools.combinations(vertices, width):
            chain = order_chain(subset, relations)
            if chain is not None:
                simplices[width - 1].append(chain)
    return {
        dimension: tuple(rows)
        for dimension, rows in simplices.items() if rows
    }


def boundary_matrix(higher, lower):
    lower_index = {simplex: index for index, simplex in enumerate(lower)}
    matrix = np.zeros((len(lower), len(higher)), dtype=int)
    for column, simplex in enumerate(higher):
        for removed in range(len(simplex)):
            face = simplex[:removed] + simplex[removed + 1:]
            matrix[lower_index[face], column] += (-1) ** removed
    return matrix % MOD


def homology(simplices):
    maximum = max(simplices)
    boundaries = {}
    ranks = {}
    for dimension in range(1, maximum + 1):
        boundaries[dimension] = boundary_matrix(
            simplices[dimension], simplices[dimension - 1]
        )
        ranks[dimension] = linear.mod_rank(boundaries[dimension])
    betti = []
    for dimension in range(maximum + 1):
        incoming = ranks.get(dimension, 0)
        outgoing = ranks.get(dimension + 1, 0)
        betti.append(len(simplices[dimension]) - incoming - outgoing)
    residuals = [
        int(np.max((boundaries[dimension - 1]
                    @ boundaries[dimension]) % MOD))
        for dimension in range(2, maximum + 1)
    ]
    return {
        "simplex_counts": [len(simplices[d])
                           for d in range(maximum + 1)],
        "boundary_ranks": [ranks.get(d, 0)
                           for d in range(1, maximum + 1)],
        "betti_numbers": betti,
        "boundary_squared_residuals": residuals,
        "euler_characteristic": sum(
            (-1) ** d * len(simplices[d]) for d in range(maximum + 1)
        ),
        "dimension": maximum,
    }


def boundary_subcomplex(simplices):
    maximum = max(simplices)
    if maximum < 1:
        return None
    facets = simplices[maximum]
    codimension_one = Counter()
    for facet in facets:
        for removed in range(len(facet)):
            face = facet[:removed] + facet[removed + 1:]
            codimension_one[face] += 1
    boundary_facets = tuple(sorted(
        face for face, count in codimension_one.items() if count == 1
    ))
    if not boundary_facets:
        return None
    boundary = {maximum - 1: boundary_facets}
    for dimension in range(maximum - 2, -1, -1):
        faces = {
            simplex[:removed] + simplex[removed + 1:]
            for simplex in boundary[dimension + 1]
            for removed in range(len(simplex))
        }
        boundary[dimension] = tuple(sorted(faces))
    return boundary


def maximal_simplex_dimensions(simplices):
    all_sets = [
        (dimension, frozenset(simplex))
        for dimension, rows in simplices.items() for simplex in rows
    ]
    maximal = []
    for dimension, simplex in all_sets:
        if not any(simplex < other for _d, other in all_sets):
            maximal.append(dimension)
    return sorted(Counter(maximal).items())


def causal_heights(vertices, relations):
    heights = {}
    while len(heights) < len(vertices):
        progress = False
        for vertex in vertices:
            if vertex in heights:
                continue
            predecessors = [lower for lower, upper in relations
                            if upper == vertex]
            if all(item in heights for item in predecessors):
                heights[vertex] = 0 if not predecessors else (
                    1 + max(heights[item] for item in predecessors)
                )
                progress = True
        if not progress:
            raise ValueError("not a poset")
    return heights


def graph_for_isomorphism(composite, future_pointwise=False):
    graph = nx.DiGraph()
    for vertex in composite["vertices"]:
        if vertex in PAST:
            mark = f"past:{vertex}"
        elif future_pointwise and vertex in OUTER_FUTURE:
            mark = f"future:{vertex}"
        elif vertex in OUTER_FUTURE:
            mark = "future"
        else:
            mark = "bulk"
        graph.add_node(vertex, mark=mark)
    graph.add_edges_from(composite["covers"])
    return graph


def relative_isomorphisms(left, right, future_pointwise=False):
    left_graph = graph_for_isomorphism(left, future_pointwise)
    right_graph = graph_for_isomorphism(right, future_pointwise)
    matcher = nx.algorithms.isomorphism.DiGraphMatcher(
        left_graph,
        right_graph,
        node_match=lambda a, b: a["mark"] == b["mark"],
    )
    return tuple(matcher.isomorphisms_iter())


def cycle_map_signature(composite):
    image = tuple(composite["composite_seam"][vertex] for vertex in PAST)
    for shift in range(4):
        forward = tuple(OUTER_FUTURE[(index + shift) % 4]
                        for index in range(4))
        if image == forward:
            return {"orientation": 1, "shift": shift, "image": list(image)}
        reverse = tuple(OUTER_FUTURE[(shift - index) % 4]
                        for index in range(4))
        if image == reverse:
            return {"orientation": -1, "shift": shift, "image": list(image)}
    return {"orientation": None, "shift": None, "image": list(image)}


def permutation_product(left, right):
    """Composition left after right on boundary positions."""
    return tuple(left[right[index]] for index in range(len(left)))


def permutation_order(permutation):
    identity = tuple(range(len(permutation)))
    value = identity
    for order in range(1, 100):
        value = permutation_product(permutation, value)
        if value == identity:
            return order
    raise ValueError("permutation order exceeded finite bound")


def seam_group_audit(signatures):
    output_index = {
        vertex: index for index, vertex in enumerate(OUTER_FUTURE)
    }
    permutations = tuple(
        tuple(output_index[vertex] for vertex in row["image"])
        for row in signatures
    )
    identity = tuple(range(len(OUTER_FUTURE)))
    if identity not in permutations:
        raise AssertionError("seam maps lack an identity")
    index = {
        permutation: position
        for position, permutation in enumerate(permutations)
    }
    table = []
    for left in permutations:
        row = []
        for right in permutations:
            product = permutation_product(left, right)
            if product not in index:
                raise AssertionError("seam maps are not closed")
            row.append(index[product])
        table.append(row)
    identity_index = index[identity]
    orders = [permutation_order(row) for row in permutations]

    characters = []
    for exponents in itertools.product(range(MOD), repeat=len(permutations)):
        if exponents[identity_index] != 0:
            continue
        if all(
            exponents[table[left][right]]
            == (exponents[left] + exponents[right]) % MOD
            for left in range(len(permutations))
            for right in range(len(permutations))
        ):
            characters.append(exponents)
    return {
        "permutations_on_four_boundary_positions": [
            list(row) for row in permutations
        ],
        "multiplication_table": table,
        "element_orders": orders,
        "is_Klein_four": sorted(orders) == [1, 2, 2, 2],
        "cube_root_characters": [list(row) for row in characters],
        "nontrivial_cube_root_characters": sum(
            any(value != 0 for value in row) for row in characters
        ),
    }


def analyze_composite(composite):
    simplices = order_complex(composite["vertices"], composite["relations"])
    bulk_homology = homology(simplices)
    boundary = boundary_subcomplex(simplices)
    boundary_homology = None if boundary is None else homology(boundary)
    triangle_incidence = None
    if bulk_homology["dimension"] == 3:
        triangle_incidence = Counter()
        for tetrahedron in simplices[3]:
            for removed in range(4):
                triangle_incidence[
                    tetrahedron[:removed] + tetrahedron[removed + 1:]
                ] += 1
    pure = maximal_simplex_dimensions(simplices)
    heights = causal_heights(
        composite["vertices"], composite["relations"]
    )
    return {
        "gluing": {str(key): value
                    for key, value in composite["gluing"].items()},
        "causal_height": max(heights.values()) + 1,
        "height_multiplicities": dict(sorted(Counter(heights.values()).items())),
        "hasse_cover_count": len(composite["covers"]),
        "order_complex": bulk_homology,
        "maximal_simplex_dimensions": pure,
        "codimension_one_incidence_counts": (
            None if triangle_incidence is None
            else sorted(set(triangle_incidence.values()))
        ),
        "boundary_complex": boundary_homology,
        "seam_action": cycle_map_signature(composite),
    }


def main():
    composites = tuple(build_composite(gluing)
                       for gluing in interface_gluings())
    analyses = [analyze_composite(row) for row in composites]

    setwise_iso_counts = []
    pointwise_iso_counts = []
    for left in composites:
        setwise_row = []
        pointwise_row = []
        for right in composites:
            setwise_row.append(len(relative_isomorphisms(
                left, right, future_pointwise=False
            )))
            pointwise_row.append(len(relative_isomorphisms(
                left, right, future_pointwise=True
            )))
        setwise_iso_counts.append(setwise_row)
        pointwise_iso_counts.append(pointwise_row)

    dimensions = sorted({row["order_complex"]["dimension"]
                         for row in analyses})
    bulk_betti = sorted({tuple(row["order_complex"]["betti_numbers"])
                         for row in analyses})
    boundary_betti = sorted({
        None if row["boundary_complex"] is None
        else tuple(row["boundary_complex"]["betti_numbers"])
        for row in analyses
    }, key=str)
    pure_profiles = sorted({
        tuple(tuple(item) for item in row["maximal_simplex_dimensions"])
        for row in analyses
    })
    all_setwise_isomorphic = all(
        count > 0 for row in setwise_iso_counts for count in row
    )
    all_pointwise_isomorphic = all(
        count > 0 for row in pointwise_iso_counts for count in row
    )
    seam_signatures = [row["seam_action"] for row in analyses]
    seam_group = seam_group_audit(seam_signatures)

    annulus_closed_under_composition = all(
        row["order_complex"]["dimension"] == 2
        and row["order_complex"]["betti_numbers"] == [1, 1, 0]
        for row in analyses
    )
    solid_torus_homology = all(
        row["order_complex"]["dimension"] == 3
        and row["order_complex"]["betti_numbers"] == [1, 1, 0, 0]
        and row["boundary_complex"] is not None
        and row["boundary_complex"]["betti_numbers"] == [1, 2, 1]
        for row in analyses
    )

    result = {
        "experiment": "composition of intrinsic annular causal cylinders",
        "premortem": {
            "analytical_test_first": "CLEAN: four exact K2,2 boundary gluings",
            "observable_well_defined": (
                "CLEAN: Poset pushout, complete order complex and relative Hasse "
                "isomorphism classes"
            ),
            "smuggled_assumption": (
                "CONTROLLED: composition is the categorical poset pushout; no "
                "coarse-graining is inserted"
            ),
            "algorithm_artifact": (
                "CLEAN: all interface maps and exact directed-graph isomorphisms"
            ),
            "effect_size": "CLEAN: chain ranks are exact over F3",
            "simplest_alternative": (
                "CLEAN: dimension growth from transitive chains is reported, not "
                "misidentified as a twist"
            ),
            "falsifier": (
                "annular functoriality fails if the Poset pushout leaves the "
                "two-dimensional annular class"
            ),
        },
        "interface_gluings": len(composites),
        "composites": analyses,
        "relative_isomorphism_counts_future_setwise": setwise_iso_counts,
        "relative_isomorphism_counts_both_boundaries_pointwise": (
            pointwise_iso_counts
        ),
        "summary": {
            "order_complex_dimensions": dimensions,
            "bulk_betti_profiles": [list(row) for row in bulk_betti],
            "boundary_betti_profiles": [
                None if row is None else list(row) for row in boundary_betti
            ],
            "maximal_simplex_profiles": [
                [list(item) for item in row] for row in pure_profiles
            ],
            "seam_action_signatures": seam_signatures,
            "marked_seam_composition_group": seam_group,
            "all_gluings_isomorphic_with_past_fixed_future_setwise": (
                all_setwise_isomorphic
            ),
            "all_gluings_isomorphic_with_both_boundaries_pointwise": (
                all_pointwise_isomorphic
            ),
        },
        "decision": {
            "two_dimensional_annulus_closed_under_poset_composition": (
                annulus_closed_under_composition
            ),
            "pure_3_complex_has_solid_torus_homology_and_torus_boundary": (
                solid_torus_homology
            ),
            "interface_gluing_choice_survives_as_unlabelled_relative_causet": (
                not all_setwise_isomorphic
            ),
            "nonzero_additive_hasse_winding_derived": False,
            "nontrivial_functorial_cube_root_phase_on_marked_seams": bool(
                seam_group["nontrivial_cube_root_characters"]
            ),
            "order_three_twist_derived": False,
            "verdict": (
                "Direct causal composition is not composition in the category "
                "of two-dimensional annular order complexes: transitive chains "
                "raise the dimension to a pure 3-complex with solid-torus "
                "homology and torus boundary homology. Unmarked output makes all "
                "four interface gluings isomorphic. Pointwise marking retains a "
                "Klein-four seam group, whose only cube-root character is "
                "trivial; it cannot generate the Z3 topological-spin phase."
            ),
        },
    }
    output = HERE / "annular_cylinder_composition_gate.json"
    output.write_text(json.dumps(result, indent=2), encoding="utf-8")

    print("Annular causal-cylinder composition gate")
    print("interface gluings                         :", len(composites))
    print("order-complex dimensions                 :", dimensions)
    print("bulk Betti profiles                      :", bulk_betti)
    print("boundary Betti profiles                  :", boundary_betti)
    print("pure simplex profiles                    :", pure_profiles)
    print("seam actions (orientation,shift)         :",
          [(row["orientation"], row["shift"]) for row in seam_signatures])
    print("all relative isomorphic (future setwise) :", all_setwise_isomorphic)
    print("all relative isomorphic (both pointwise) :", all_pointwise_isomorphic)
    print("annulus closed under Poset composition   :",
          annulus_closed_under_composition)
    print("solid-torus homology / torus boundary    :", solid_torus_homology)
    print("marked seam group orders                 :",
          seam_group["element_orders"])
    print("nontrivial cube-root seam characters     :",
          seam_group["nontrivial_cube_root_characters"])
    print("order-three causal twist                 : FAIL / NOT DERIVED")
    print("saved", output)

    if any(max(row["order_complex"]["boundary_squared_residuals"], default=0)
           != 0 for row in analyses):
        raise AssertionError("chain complex identity failed")


if __name__ == "__main__":
    main()
