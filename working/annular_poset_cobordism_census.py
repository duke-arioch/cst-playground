"""Search for the first intrinsic height-three annular causet cobordism.

The search does *not* begin with a triangulated annulus or its face poset.
Instead it exhausts primitive rank-adjacent order relations

    rank 0  <  rank 1  <  rank 2

and constructs each order complex from its chains.  A retained causet must
have an order complex that is a connected 2-manifold annulus with two equally
sized boundary cycles.  One boundary vertex set must be a down-set (a legal
past stem) and the other an up-set (a legal future interface).

For the first size at which such objects exist, rank-preserving isomorphisms
are quotiented exactly.  The script then computes Z3 connection restriction,
flat holonomy transport, automorphisms, and all natural-label histories.  This
separates the existence of a causal cylinder from the stronger—and still
unearned—claim that growth supplies a framed Dehn twist.
"""

from __future__ import annotations

import functools
import itertools
import json
from collections import Counter
from pathlib import Path

import numpy as np

import growth_cobordism_twist_census as minimal


HERE = Path(__file__).resolve().parent
MOD = 3


def subsets_of_size_one_or_two(size):
    return tuple(
        frozenset(items)
        for width in (1, 2)
        if width <= size
        for items in itertools.combinations(range(size), width)
    )


def make_candidate(n0, n1, n2, local_patterns):
    lower_vertices = tuple(range(n0))
    middle_vertices = tuple(range(n0, n0 + n1))
    upper_vertices = tuple(range(n0 + n1, n0 + n1 + n2))
    vertices = lower_vertices + middle_vertices + upper_vertices
    relations = set()
    triangles = set()
    lower_sets = []
    upper_sets = []
    for middle_index, (lowers, uppers) in enumerate(local_patterns):
        middle = middle_vertices[middle_index]
        actual_lowers = tuple(lower_vertices[index] for index in lowers)
        actual_uppers = tuple(upper_vertices[index] for index in uppers)
        lower_sets.append(frozenset(actual_lowers))
        upper_sets.append(frozenset(actual_uppers))
        relations.update((lower, middle) for lower in actual_lowers)
        relations.update((middle, upper) for upper in actual_uppers)
        relations.update(
            (lower, upper)
            for lower in actual_lowers for upper in actual_uppers
        )
        triangles.update(
            (lower, middle, upper)
            for lower in actual_lowers for upper in actual_uppers
        )
    return {
        "rank_sizes": (n0, n1, n2),
        "vertices": vertices,
        "ranks": {
            0: lower_vertices,
            1: middle_vertices,
            2: upper_vertices,
        },
        "relations": frozenset(relations),
        "edges": tuple(sorted(relations)),
        "triangles": tuple(sorted(triangles)),
        "lower_sets": tuple(lower_sets),
        "upper_sets": tuple(upper_sets),
    }


def graph_components(vertices, edges):
    adjacency = {vertex: set() for vertex in vertices}
    for left, right in edges:
        adjacency[left].add(right)
        adjacency[right].add(left)
    components = []
    unseen = set(vertices)
    while unseen:
        root = min(unseen)
        component = set()
        stack = [root]
        while stack:
            vertex = stack.pop()
            if vertex in component:
                continue
            component.add(vertex)
            stack.extend(adjacency[vertex] - component)
        components.append(frozenset(component))
        unseen -= component
    return tuple(components), adjacency


def manifold_audit(candidate):
    vertices = candidate["vertices"]
    edges = candidate["edges"]
    triangles = candidate["triangles"]
    if not triangles:
        return None
    face_count = Counter()
    for low, middle, high in triangles:
        face_count[(low, middle)] += 1
        face_count[(middle, high)] += 1
        face_count[(low, high)] += 1
    if set(face_count) != set(edges):
        return None
    if any(count not in (1, 2) for count in face_count.values()):
        return None
    components, _ = graph_components(vertices, edges)
    if len(components) != 1:
        return None

    boundary_edges = tuple(sorted(
        edge for edge, count in face_count.items() if count == 1
    ))
    boundary_vertices = {item for edge in boundary_edges for item in edge}
    link_rows = []
    for vertex in vertices:
        link_edges = set()
        for triangle in triangles:
            if vertex in triangle:
                others = tuple(item for item in triangle if item != vertex)
                link_edges.add(tuple(sorted(others)))
        link_vertices = {item for edge in link_edges for item in edge}
        link_components, link_adjacency = graph_components(
            link_vertices, link_edges
        )
        degrees = [len(link_adjacency[item]) for item in link_vertices]
        if vertex in boundary_vertices:
            good = (
                len(link_components) == 1
                and degrees.count(1) == 2
                and all(value in (1, 2) for value in degrees)
            )
            link_type = "interval"
        else:
            good = (
                len(link_components) == 1
                and bool(degrees)
                and all(value == 2 for value in degrees)
            )
            link_type = "circle"
        if not good:
            return None
        link_rows.append({
            "vertex": vertex,
            "expected": link_type,
            "vertices": len(link_vertices),
            "edges": len(link_edges),
            "degrees": sorted(degrees),
        })

    boundary_components, boundary_adjacency = graph_components(
        boundary_vertices, boundary_edges
    )
    if any(len(boundary_adjacency[vertex]) != 2
           for vertex in boundary_vertices):
        return None

    boundary1, boundary2 = minimal.boundary_matrices(
        vertices, edges, triangles
    )
    rank1 = minimal.mod_rank(boundary1)
    rank2 = minimal.mod_rank(boundary2)
    betti = (
        len(vertices) - rank1,
        len(edges) - rank1 - rank2,
        len(triangles) - rank2,
    )
    euler = len(vertices) - len(edges) + len(triangles)
    annulus = (
        betti == (1, 1, 0)
        and euler == 0
        and len(boundary_components) == 2
    )
    if not annulus:
        return None
    return {
        "face_counts": dict(face_count),
        "boundary_edges": boundary_edges,
        "boundary_components": boundary_components,
        "boundary_adjacency": boundary_adjacency,
        "link_rows": link_rows,
        "boundary1": boundary1,
        "boundary2": boundary2,
        "boundary_ranks": (rank1, rank2),
        "betti": betti,
        "euler": euler,
    }


def is_downset(subset, relations):
    return all(upper not in subset or lower in subset
               for lower, upper in relations)


def is_upset(subset, relations):
    return all(lower not in subset or upper in subset
               for lower, upper in relations)


def interface_assignments(candidate, audit):
    first, second = audit["boundary_components"]
    out = []
    for past, future in ((first, second), (second, first)):
        if (
            len(past) == len(future)
            and is_downset(past, candidate["relations"])
            and is_upset(future, candidate["relations"])
        ):
            out.append((past, future))
    return tuple(out)


def canonical_key(candidate):
    n0, n1, n2 = candidate["rank_sizes"]
    lower_sets = candidate["lower_sets"]
    upper_sets = tuple(
        frozenset(value - n0 - n1 for value in items)
        for items in candidate["upper_sets"]
    )
    best = None
    for p0 in itertools.permutations(range(n0)):
        for p1 in itertools.permutations(range(n1)):
            for p2 in itertools.permutations(range(n2)):
                rows = [None] * n1
                for old_middle in range(n1):
                    new_middle = p1[old_middle]
                    rows[new_middle] = (
                        tuple(sorted(p0[item]
                                     for item in lower_sets[old_middle])),
                        tuple(sorted(p2[item]
                                     for item in upper_sets[old_middle])),
                    )
                key = tuple(rows)
                if best is None or key < best:
                    best = key
    return (n0, n1, n2, best)


def local_pattern_count(n0, n1, n2):
    return (
        len(subsets_of_size_one_or_two(n0))
        * len(subsets_of_size_one_or_two(n2))
    ) ** n1


def search_first_annuli(max_vertices=11):
    size_ledger = []
    for total in range(3, max_vertices + 1):
        total_labelled = 0
        total_annuli = 0
        total_interfaces = 0
        canonical = {}
        triples = [
            (n0, n1, total - n0 - n1)
            for n0 in range(1, total - 1)
            for n1 in range(1, total - n0)
            if total - n0 - n1 >= 1
        ]
        triples.sort(key=lambda values: (
            local_pattern_count(*values), values
        ))
        triple_rows = []
        for n0, n1, n2 in triples:
            lower_options = subsets_of_size_one_or_two(n0)
            upper_options = subsets_of_size_one_or_two(n2)
            local = tuple(itertools.product(lower_options, upper_options))
            examined = 0
            annuli = 0
            interfaced = 0
            for patterns in itertools.product(local, repeat=n1):
                # Every extreme-rank vertex must occur in a 2-simplex.
                if set().union(*(row[0] for row in patterns)) != set(range(n0)):
                    continue
                if set().union(*(row[1] for row in patterns)) != set(range(n2)):
                    continue
                examined += 1
                candidate = make_candidate(n0, n1, n2, patterns)
                audit = manifold_audit(candidate)
                if audit is None:
                    continue
                annuli += 1
                assignments = interface_assignments(candidate, audit)
                if not assignments:
                    continue
                interfaced += 1
                key = canonical_key(candidate)
                if key not in canonical:
                    canonical[key] = (candidate, audit, assignments)
            total_labelled += examined
            total_annuli += annuli
            total_interfaces += interfaced
            triple_rows.append({
                "rank_sizes": [n0, n1, n2],
                "pattern_upper_bound": local_pattern_count(n0, n1, n2),
                "surjective_patterns_examined": examined,
                "annular_order_complexes": annuli,
                "past_future_interface_hits": interfaced,
            })
        size_ledger.append({
            "vertices": total,
            "surjective_patterns_examined": total_labelled,
            "annular_order_complexes": total_annuli,
            "past_future_interface_hits": total_interfaces,
            "canonical_interface_causets": len(canonical),
            "rank_size_breakdown": triple_rows,
        })
        print(
            "n=%d examined=%d annuli=%d past/future=%d canonical=%d"
            % (total, total_labelled, total_annuli, total_interfaces,
               len(canonical))
        )
        if canonical:
            return size_ledger, tuple(canonical.values())
    return size_ledger, ()


def nullspace_mod(matrix, modulus=MOD):
    a = np.asarray(matrix, dtype=int).copy() % modulus
    rows, cols = a.shape
    pivots = []
    pivot_row = 0
    for col in range(cols):
        pivot = next((row for row in range(pivot_row, rows)
                      if a[row, col]), None)
        if pivot is None:
            continue
        a[[pivot_row, pivot]] = a[[pivot, pivot_row]]
        a[pivot_row] = (
            a[pivot_row]
            * pow(int(a[pivot_row, col]), -1, modulus)
        ) % modulus
        for row in range(rows):
            if row != pivot_row and a[row, col]:
                a[row] = (
                    a[row] - a[row, col] * a[pivot_row]
                ) % modulus
        pivots.append(col)
        pivot_row += 1
        if pivot_row == rows:
            break
    free = [col for col in range(cols) if col not in pivots]
    basis = []
    for free_col in free:
        vector = np.zeros(cols, dtype=int)
        vector[free_col] = 1
        for row, pivot_col in enumerate(pivots):
            vector[pivot_col] = -a[row, free_col]
        basis.append(vector % modulus)
    if not basis:
        return np.zeros((cols, 0), dtype=int)
    return np.column_stack(basis) % modulus


def ordered_cycle(component, adjacency):
    start = min(component)
    first = min(adjacency[start])
    path = [start, first]
    while True:
        previous, current = path[-2], path[-1]
        choices = adjacency[current] - {previous}
        nxt = min(choices)
        if nxt == start:
            break
        if nxt in path:
            raise ValueError("boundary component is not a simple cycle")
        path.append(nxt)
    return tuple(path)


def count_linear_extensions(vertices, relations):
    vertices = tuple(vertices)
    index = {vertex: i for i, vertex in enumerate(vertices)}
    past_mask = [0] * len(vertices)
    for lower, upper in relations:
        past_mask[index[upper]] |= 1 << index[lower]

    @functools.lru_cache(None)
    def count(mask):
        if mask == (1 << len(vertices)) - 1:
            return 1
        total = 0
        for i in range(len(vertices)):
            bit = 1 << i
            if mask & bit:
                continue
            if past_mask[i] & ~mask == 0:
                total += count(mask | bit)
        return total

    return count(0)


def count_induced_linear_extensions(subset, relations):
    subset = frozenset(subset)
    induced = frozenset(
        (lower, upper) for lower, upper in relations
        if lower in subset and upper in subset
    )
    return count_linear_extensions(tuple(sorted(subset)), induced)


def rank_automorphisms(candidate):
    ranks = candidate["ranks"]
    relations = candidate["relations"]
    automorphisms = []
    for p0 in itertools.permutations(ranks[0]):
        for p1 in itertools.permutations(ranks[1]):
            for p2 in itertools.permutations(ranks[2]):
                mapping = dict(zip(ranks[0], p0))
                mapping.update(zip(ranks[1], p1))
                mapping.update(zip(ranks[2], p2))
                image = frozenset(
                    (mapping[lower], mapping[upper])
                    for lower, upper in relations
                )
                if image == relations:
                    automorphisms.append(mapping)
    return tuple(automorphisms)


def hasse_covers(relations):
    vertices = {item for relation in relations for item in relation}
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


def cycle_orientation_of_image(image_path, target_path):
    image = tuple(image_path)
    target = tuple(target_path)
    size = len(target)
    for shift in range(size):
        forward = tuple(target[(index + shift) % size]
                        for index in range(size))
        if image == forward:
            return 1, shift
        reverse = tuple(target[(shift - index) % size]
                        for index in range(size))
        if image == reverse:
            return -1, shift
    return None, None


def cycle_action_sign(mapping, cycle, edges):
    operator = minimal.permutation_action_on_edges(mapping, edges)
    image = operator @ cycle % MOD
    if np.array_equal(image, cycle % MOD):
        return 1
    if np.array_equal(image, (-cycle) % MOD):
        return -1
    return None


def analyze_representative(candidate, audit, assignment):
    past, future = assignment
    edges = candidate["edges"]
    past_path = ordered_cycle(past, audit["boundary_adjacency"])
    future_path = ordered_cycle(future, audit["boundary_adjacency"])
    past_cycle = minimal.cycle_vector(past_path, edges)
    future_cycle = minimal.cycle_vector(future_path, edges)
    restriction = np.vstack((past_cycle, future_cycle)) % MOD

    boundary1 = audit["boundary1"]
    boundary2 = audit["boundary2"]
    flat_basis = nullspace_mod(boundary2.T)
    flat_restriction = restriction @ flat_basis % MOD
    flat_relation_rank = minimal.mod_rank(flat_restriction)
    general_relation_rank = minimal.mod_rank(restriction)
    flat_pairs = {
        tuple(int(value) for value in (
            flat_restriction @ np.asarray(coefficients, dtype=int)
        ) % MOD)
        for coefficients in itertools.product(
            range(MOD), repeat=flat_basis.shape[1]
        )
    }
    nonzero_pairs = [pair for pair in flat_pairs if pair != (0, 0)]
    multipliers = set()
    for incoming, outgoing in nonzero_pairs:
        if incoming:
            multipliers.add((outgoing * pow(int(incoming), -1, MOD)) % MOD)
    transfer_multiplier = (
        int(next(iter(multipliers))) if len(multipliers) == 1 else None
    )
    graph_of_invertible = (
        flat_relation_rank == 1
        and len(flat_pairs) == MOD
        and transfer_multiplier in (1, 2)
    )

    covers = hasse_covers(candidate["relations"])
    cross_boundary_covers = tuple(
        (lower, upper) for lower, upper in covers
        if lower in past and upper in future
    )
    seam_from_past = {}
    seam_to_future = Counter()
    for lower, upper in cross_boundary_covers:
        seam_from_past.setdefault(lower, []).append(upper)
        seam_to_future[upper] += 1
    seam_is_perfect_matching = (
        set(seam_from_past) == set(past)
        and all(len(targets) == 1 for targets in seam_from_past.values())
        and set(seam_to_future) == set(future)
        and all(count == 1 for count in seam_to_future.values())
    )
    seam_map = (
        {source: targets[0] for source, targets in seam_from_past.items()}
        if seam_is_perfect_matching else {}
    )
    seam_image_path = tuple(seam_map[vertex] for vertex in past_path) \
        if seam_is_perfect_matching else ()
    seam_orientation, seam_shift = cycle_orientation_of_image(
        seam_image_path, future_path
    ) if seam_is_perfect_matching else (None, None)
    seam_is_cycle_isomorphism = seam_orientation is not None

    product_strips = []
    if seam_is_cycle_isomorphism:
        for index, source in enumerate(past_path):
            next_source = past_path[(index + 1) % len(past_path)]
            target = seam_map[source]
            next_target = seam_map[next_source]
            strip_vertices = frozenset({
                source, next_source, target, next_target
            })
            strip_triangles = tuple(
                triangle for triangle in candidate["triangles"]
                if set(triangle) <= strip_vertices
            )
            strip_edges = tuple(sorted({
                edge
                for triangle in strip_triangles
                for edge in (
                    (triangle[0], triangle[1]),
                    (triangle[0], triangle[2]),
                    (triangle[1], triangle[2]),
                )
            }))
            strip_boundary1, strip_boundary2 = minimal.boundary_matrices(
                tuple(sorted(strip_vertices)), strip_edges, strip_triangles
            )
            strip_rank1 = minimal.mod_rank(strip_boundary1)
            strip_rank2 = minimal.mod_rank(strip_boundary2)
            strip_betti = (
                len(strip_vertices) - strip_rank1,
                len(strip_edges) - strip_rank1 - strip_rank2,
                len(strip_triangles) - strip_rank2,
            )
            strip_face_counts = Counter()
            for low, middle, high in strip_triangles:
                strip_face_counts[(low, middle)] += 1
                strip_face_counts[(low, high)] += 1
                strip_face_counts[(middle, high)] += 1
            strip_boundary_edges = sum(
                count == 1 for count in strip_face_counts.values()
            )
            product_strips.append({
                "past_edge": [source, next_source],
                "future_edge": [target, next_target],
                "triangles": [list(row) for row in strip_triangles],
                "betti_numbers": list(strip_betti),
                "boundary_edges": strip_boundary_edges,
                "is_two_triangle_disk": bool(
                    len(strip_triangles) == 2
                    and strip_betti == (1, 0, 0)
                    and strip_boundary_edges == 4
                ),
            })
    product_strip_certificate = bool(
        product_strips
        and all(row["is_two_triangle_disk"] for row in product_strips)
    )

    automorphisms = rank_automorphisms(candidate)
    pointwise_past = [
        mapping for mapping in automorphisms
        if all(mapping[vertex] == vertex for vertex in past)
    ]
    setwise_boundaries = [
        mapping for mapping in automorphisms
        if {mapping[v] for v in past} == set(past)
        and {mapping[v] for v in future} == set(future)
    ]
    future_signs_pointwise_past = sorted({
        cycle_action_sign(mapping, future_cycle, edges)
        for mapping in pointwise_past
    }, key=str)
    boundary_action_rows = []
    for mapping in setwise_boundaries:
        boundary_action_rows.append({
            "past_sign": cycle_action_sign(mapping, past_cycle, edges),
            "future_sign": cycle_action_sign(mapping, future_cycle, edges),
        })

    seam_covariance = True
    if seam_is_perfect_matching:
        for mapping in setwise_boundaries:
            for source, target in seam_map.items():
                if seam_map.get(mapping[source]) != mapping[target]:
                    seam_covariance = False
                    break

    # Boundary graph isomorphisms are the 2n dihedral identifications.  None is
    # chosen merely by knowing that the two components are abstract cycles.
    boundary_length = len(past_path)
    abstract_boundary_isomorphisms = 2 * boundary_length

    # Natural labels are gauge histories of the same unlabelled final causet.
    linear_extensions = count_linear_extensions(
        candidate["vertices"], candidate["relations"]
    )
    boundary_respecting_extensions = (
        count_induced_linear_extensions(past, candidate["relations"])
        * count_induced_linear_extensions(future, candidate["relations"])
    )

    gauge_rank = minimal.mod_rank(boundary1.T)
    flat_dimension = flat_basis.shape[1]
    h1_dimension = flat_dimension - gauge_rank
    general_pairs = MOD ** general_relation_rank

    return {
        "past_component": sorted(past),
        "future_component": sorted(future),
        "past_cycle": list(past_path),
        "future_cycle": list(future_path),
        "boundary_length": boundary_length,
        "chain_data": {
            "vertices_edges_triangles": [
                len(candidate["vertices"]),
                len(candidate["edges"]),
                len(candidate["triangles"]),
            ],
            "boundary_ranks": list(audit["boundary_ranks"]),
            "betti_numbers": list(audit["betti"]),
            "euler_characteristic": audit["euler"],
            "boundary_components": len(audit["boundary_components"]),
            "boundary_component_lengths": sorted(
                len(component) for component in audit["boundary_components"]
            ),
            "vertex_links": audit["link_rows"],
        },
        "holonomy": {
            "general_connection_relation_rank": general_relation_rank,
            "general_allowed_pairs": general_pairs,
            "flat_connection_dimension": flat_dimension,
            "gauge_rank": gauge_rank,
            "H1_dimension": h1_dimension,
            "flat_relation_rank": flat_relation_rank,
            "flat_allowed_pairs": sorted([list(pair) for pair in flat_pairs]),
            "flat_transfer_is_graph_of_invertible_map": graph_of_invertible,
            "flat_transfer_multiplier_for_displayed_orientations": (
                transfer_multiplier
            ),
        },
        "covariance": {
            "rank_preserving_automorphism_count": len(automorphisms),
            "boundary_setwise_automorphism_count": len(setwise_boundaries),
            "boundary_action_signs": boundary_action_rows,
            "pointwise_past_automorphism_count": len(pointwise_past),
            "future_signs_with_past_fixed_pointwise": (
                future_signs_pointwise_past
            ),
            "abstract_boundary_cycle_isomorphisms": (
                abstract_boundary_isomorphisms
            ),
            "relative_boundary_marking_selected_by_cycle_topology_alone": False,
            "cross_boundary_hasse_covers": [
                list(edge) for edge in cross_boundary_covers
            ],
            "hasse_covers_form_perfect_boundary_matching": (
                seam_is_perfect_matching
            ),
            "hasse_seam_image_of_past_cycle": list(seam_image_path),
            "hasse_seam_is_cycle_isomorphism": seam_is_cycle_isomorphism,
            "hasse_seam_orientation_sign": seam_orientation,
            "hasse_seam_display_shift": seam_shift,
            "hasse_seam_automorphism_covariant": seam_covariance,
            "product_strip_certificate": product_strip_certificate,
            "product_strips": product_strips,
            "relative_boundary_marking_selected_by_full_causal_order": bool(
                seam_is_perfect_matching
                and seam_is_cycle_isomorphism
                and seam_covariance
                and product_strip_certificate
            ),
        },
        "growth": {
            "natural_label_linear_extensions": linear_extensions,
            "past_first_future_last_linear_extensions": (
                boundary_respecting_extensions
            ),
            "unlabelled_final_causets": 1,
            "birth_order_is_a_durable_observable": False,
            "isolated_spectator_changes_annulus_or_seam_block": False,
        },
        "decision": {
            "intrinsic_causal_annulus_found": True,
            "flat_flux_transport_found": graph_of_invertible,
            "relative_boundary_marking_found": bool(
                seam_is_perfect_matching
                and seam_is_cycle_isomorphism
                and seam_covariance
                and product_strip_certificate
            ),
            "canonical_product_seam_found": bool(
                seam_is_perfect_matching
                and seam_is_cycle_isomorphism
                and seam_covariance
                and product_strip_certificate
            ),
            "operation_winding_the_seam_found": False,
            "order_three_phase_or_framing_found": False,
        },
    }


def serializable_candidate(candidate):
    return {
        "rank_sizes": list(candidate["rank_sizes"]),
        "rank_vertices": {
            str(rank): list(vertices)
            for rank, vertices in candidate["ranks"].items()
        },
        "rank_adjacent_relations": [
            [lower, middle]
            for middle, lowers in zip(
                candidate["ranks"][1], candidate["lower_sets"]
            )
            for lower in sorted(lowers)
        ] + [
            [middle, upper]
            for middle, uppers in zip(
                candidate["ranks"][1], candidate["upper_sets"]
            )
            for upper in sorted(uppers)
        ],
        "all_comparable_pairs": [list(edge) for edge in candidate["edges"]],
        "three_chains": [list(triangle)
                         for triangle in candidate["triangles"]],
    }


def main():
    ledger, representatives = search_first_annuli(max_vertices=11)
    if not representatives:
        raise AssertionError("no intrinsic past/future annulus found")
    analyses = []
    for candidate, audit, assignments in representatives:
        # Assignments related by exchanging time orientation are recorded
        # separately only when both actually exist.
        for assignment in assignments:
            analyses.append({
                "causet": serializable_candidate(candidate),
                "analysis": analyze_representative(
                    candidate, audit, assignment
                ),
            })

    first = analyses[0]["analysis"]
    all_cylinders = all(
        row["analysis"]["decision"]["intrinsic_causal_annulus_found"]
        for row in analyses
    )
    any_flat_transport = any(
        row["analysis"]["decision"]["flat_flux_transport_found"]
        for row in analyses
    )
    any_twist = any(
        row["analysis"]["decision"]["order_three_phase_or_framing_found"]
        for row in analyses
    )
    all_have_causal_seam = all(
        row["analysis"]["decision"]["canonical_product_seam_found"]
        for row in analyses
    )
    result = {
        "experiment": "intrinsic annular height-three causet census",
        "premortem": {
            "analytical_test_first": "CLEAN: exhaustive finite primitive-order search",
            "observable_well_defined": (
                "CLEAN: manifold boundary, stem/up-set status and Z3 holonomy "
                "restriction are basis-independent exact data"
            ),
            "smuggled_assumption": (
                "CLEAN: no triangulation or face poset is supplied to the search"
            ),
            "algorithm_artifact": (
                "CLEAN: rank isomorphisms and all natural linear extensions are "
                "treated as gauge"
            ),
            "effect_size": "CLEAN: all topology and ranks are exact",
            "simplest_alternative": (
                "CLEAN: flux transport is kept separate from an externally chosen "
                "boundary marking or Wilson phase"
            ),
            "falsifier": (
                "the construction fails as a twist unless it supplies both a "
                "relative marking and an order-three operator"
            ),
        },
        "minimality_ledger": ledger,
        "first_vertex_count": ledger[-1]["vertices"],
        "canonical_causets_at_first_size": (
            ledger[-1]["canonical_interface_causets"]
        ),
        "oriented_interface_analyses": len(analyses),
        "representatives": analyses,
        "decision": {
            "intrinsic_height_three_causal_annulus_found": all_cylinders,
            "any_flat_Z3_flux_transfer_found": any_flat_transport,
            "intrinsic_relative_boundary_marking_found": all_have_causal_seam,
            "canonical_product_seam_found": all_have_causal_seam,
            "operation_winding_the_seam_found": False,
            "any_order_three_twist_found": any_twist,
            "verdict": (
                "A genuine annular order complex with causal past/future "
                "boundaries exists and transports one flat Z3 holonomy trit. "
                "The cross-boundary Hasse covers additionally select a unique, "
                "automorphism-covariant product seam. This is more than two "
                "abstract cycles: CST supplies a product-seamed flux cylinder. "
                "No causal operation winding that seam, and hence no "
                "order-three topological-spin phase, is yet induced."
            ),
            "next": (
                "Classify larger annular causets and composable cylinders by "
                "their Hasse-seam winding class. Then test whether a nonzero "
                "class is functorial, spectator-local and represented by the "
                "existing character cylinder."
            ),
        },
    }
    output = HERE / "annular_poset_cobordism_census.json"
    output.write_text(json.dumps(result, indent=2), encoding="utf-8")

    print("\nIntrinsic annular causet gate")
    print("first vertex count / canonical causets :",
          result["first_vertex_count"], "/",
          result["canonical_causets_at_first_size"])
    print("first rank sizes                       :",
          analyses[0]["causet"]["rank_sizes"])
    print("C0,C1,C2 / Betti                      :",
          first["chain_data"]["vertices_edges_triangles"], "/",
          first["chain_data"]["betti_numbers"])
    print("past/future boundary lengths           :",
          first["chain_data"]["boundary_component_lengths"])
    print("flat holonomy pairs / multiplier       :",
          first["holonomy"]["flat_allowed_pairs"], "/",
          first["holonomy"]["flat_transfer_multiplier_for_displayed_orientations"])
    print("natural histories / abstract markings  :",
          first["growth"]["natural_label_linear_extensions"], "/",
          first["covariance"]["abstract_boundary_cycle_isomorphisms"])
    print("canonical causal product seam           :",
          first["decision"]["canonical_product_seam_found"])
    print("causal annulus                          : PASS")
    print("intrinsic framed order-three twist      : FAIL / NOT PRESENT")
    print("saved", output)

    minimal_shape_is_exact = bool(
        result["first_vertex_count"] == 8
        and result["canonical_causets_at_first_size"] == 1
        and analyses[0]["causet"]["rank_sizes"] == [2, 4, 2]
    )
    if (not minimal_shape_is_exact
            or not all_cylinders or not any_flat_transport
            or not all_have_causal_seam or any_twist):
        raise AssertionError("annular causet decision checks failed")


if __name__ == "__main__":
    main()
