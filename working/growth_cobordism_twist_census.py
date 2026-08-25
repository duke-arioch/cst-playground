"""Minimal height-three growth-cobordism gate.

Start with the cyclic K2,2 causet on two ranks and ask for the smallest
append-only history whose two newborn maximal events form an isomorphic K2,2
interface above the old maxima.  The history is unique up to exchanging the
newborns.  This script computes its complete order complex over F_3 and asks
whether restriction of a Z3 edge connection defines a boundary-to-boundary
holonomy transfer.

The decisive distinction is between:

* an isomorphic marked cycle in the final causet; and
* a genuine cylinder, whose order complex has two disjoint boundary circles
  and whose allowed holonomies form the graph of an invertible map.

No phase ansatz is fitted.  The gate must pass topologically and kinematically
before the existing character cylinder can be interpreted as a causal twist.
"""

from __future__ import annotations

import itertools
import json
import sys
from pathlib import Path

import numpy as np

import quantum_double_dictionary_gate as quantum_double


HERE = Path(__file__).resolve().parent
MOD = 3
TOL = 1.0e-10


def mod_rank(matrix, modulus=MOD):
    a = np.asarray(matrix, dtype=int).copy() % modulus
    if a.ndim == 1:
        a = a.reshape((-1, 1))
    rows, cols = a.shape
    rank = 0
    for col in range(cols):
        pivot = next(
            (row for row in range(rank, rows) if a[row, col] % modulus),
            None,
        )
        if pivot is None:
            continue
        a[[rank, pivot]] = a[[pivot, rank]]
        a[rank] = (
            a[rank] * pow(int(a[rank, col]), -1, modulus)
        ) % modulus
        for row in range(rows):
            if row != rank and a[row, col] % modulus:
                a[row] = (a[row] - a[row, col] * a[rank]) % modulus
        rank += 1
    return rank


def downsets(vertices, relations):
    out = []
    for bits in itertools.product((0, 1), repeat=len(vertices)):
        subset = {vertex for vertex, bit in zip(vertices, bits) if bit}
        if all(upper not in subset or lower in subset
               for lower, upper in relations):
            out.append(frozenset(subset))
    return tuple(out)


def add_maximal(vertices, relations, precursor, newborn):
    if precursor not in downsets(vertices, relations):
        raise ValueError("precursor must be a down-set")
    return tuple(vertices) + (newborn,), frozenset(
        set(relations) | {(old, newborn) for old in precursor}
    )


def minimal_history_census():
    old_vertices = (0, 1, 2, 3)
    old_relations = frozenset({
        (0, 2), (0, 3), (1, 2), (1, 3),
    })
    expected = frozenset({
        (0, 2), (0, 3), (1, 2), (1, 3),
        (2, 4), (2, 5), (3, 4), (3, 5),
        (0, 4), (0, 5), (1, 4), (1, 5),
    })
    witnesses = []
    for first in downsets(old_vertices, old_relations):
        vertices5, relations5 = add_maximal(
            old_vertices, old_relations, first, 4
        )
        for second in downsets(vertices5, relations5):
            vertices6, relations6 = add_maximal(
                vertices5, relations5, second, 5
            )
            if relations6 == expected:
                witnesses.append((first, second, vertices6, relations6))
    return old_relations, expected, witnesses


def boundary_matrices(vertices, edges, triangles):
    vertex_index = {vertex: index for index, vertex in enumerate(vertices)}
    edge_index = {edge: index for index, edge in enumerate(edges)}
    boundary1 = np.zeros((len(vertices), len(edges)), dtype=int)
    for column, (lower, upper) in enumerate(edges):
        boundary1[vertex_index[lower], column] = -1
        boundary1[vertex_index[upper], column] = 1
    boundary2 = np.zeros((len(edges), len(triangles)), dtype=int)
    for column, (low, middle, high) in enumerate(triangles):
        boundary2[edge_index[(middle, high)], column] = 1
        boundary2[edge_index[(low, high)], column] = -1
        boundary2[edge_index[(low, middle)], column] = 1
    return boundary1 % MOD, boundary2 % MOD


def cycle_vector(path, edges):
    edge_index = {edge: index for index, edge in enumerate(edges)}
    vector = np.zeros(len(edges), dtype=int)
    for start, end in zip(path, path[1:] + path[:1]):
        if (start, end) in edge_index:
            vector[edge_index[(start, end)]] += 1
        elif (end, start) in edge_index:
            vector[edge_index[(end, start)]] -= 1
        else:
            raise ValueError(f"{start},{end} is not an order-complex edge")
    return vector % MOD


def connected(vertices, undirected_edges):
    if not vertices:
        return True
    adjacency = {vertex: set() for vertex in vertices}
    for left, right in undirected_edges:
        adjacency[left].add(right)
        adjacency[right].add(left)
    seen = set()
    stack = [next(iter(vertices))]
    while stack:
        vertex = stack.pop()
        if vertex in seen:
            continue
        seen.add(vertex)
        stack.extend(adjacency[vertex] - seen)
    return seen == set(vertices)


def vertex_links(vertices, triangles):
    rows = []
    all_cycles = True
    for vertex in vertices:
        link_edges = set()
        for triangle in triangles:
            if vertex in triangle:
                other = tuple(item for item in triangle if item != vertex)
                link_edges.add(tuple(sorted(other)))
        link_vertices = {item for edge in link_edges for item in edge}
        degree = {item: 0 for item in link_vertices}
        for left, right in link_edges:
            degree[left] += 1
            degree[right] += 1
        is_cycle = (
            bool(link_vertices)
            and connected(link_vertices, link_edges)
            and all(value == 2 for value in degree.values())
        )
        all_cycles = all_cycles and is_cycle
        rows.append({
            "vertex": vertex,
            "link_vertices": len(link_vertices),
            "link_edges": len(link_edges),
            "degrees": sorted(degree.values()),
            "is_cycle": is_cycle,
        })
    return rows, all_cycles


def permutation_action_on_edges(permutation, edges):
    edge_index = {edge: index for index, edge in enumerate(edges)}
    operator = np.zeros((len(edges), len(edges)), dtype=int)
    for old_column, (lower, upper) in enumerate(edges):
        image = (permutation[lower], permutation[upper])
        if image in edge_index:
            operator[edge_index[image], old_column] = 1
        elif image[::-1] in edge_index:
            operator[edge_index[image[::-1]], old_column] = -1
        else:
            raise ValueError("permutation does not preserve comparability")
    return operator % MOD


def orbit_rank_history(carrier_rank):
    _group, sectors, s_matrix, twists, _charges = (
        quantum_double.double_data(carrier_rank)
    )
    t_matrix = np.diag(twists)
    columns = np.eye(len(sectors), dtype=complex)[:, [0]]
    history = []
    for _ in range(8):
        columns = np.column_stack(
            (columns, s_matrix @ columns, t_matrix @ columns)
        )
        left, singular, _right = np.linalg.svd(columns, full_matrices=False)
        rank = int(np.sum(singular > TOL))
        columns = left[:, :rank]
        history.append(rank)
    return history


def main():
    old_relations, relations, witnesses = minimal_history_census()
    if len(witnesses) != 1:
        raise AssertionError("minimal K2,2-to-K2,2 history is not unique")
    first, second, vertices, _ = witnesses[0]

    edges = tuple(sorted(relations))
    triangles = tuple(
        (bottom, middle, top)
        for bottom in (0, 1)
        for middle in (2, 3)
        for top in (4, 5)
    )
    boundary1, boundary2 = boundary_matrices(vertices, edges, triangles)
    rank1 = mod_rank(boundary1)
    rank2 = mod_rank(boundary2)
    chain_residual = int(np.max((boundary1 @ boundary2) % MOD))
    betti = (
        len(vertices) - rank1,
        len(edges) - rank1 - rank2,
        len(triangles) - rank2,
    )
    euler = len(vertices) - len(edges) + len(triangles)

    face_incidence = [
        sum(edge in ((a, b), (a, c), (b, c))
            for a, b, c in triangles)
        for edge in edges
    ]
    boundary_edges = [
        list(edge) for edge, count in zip(edges, face_incidence) if count == 1
    ]
    links, all_links_cycles = vertex_links(vertices, triangles)
    closed_manifold = (
        not boundary_edges
        and all(count == 2 for count in face_incidence)
        and all_links_cycles
    )
    sphere_certificate = closed_manifold and euler == 2 and betti == (1, 0, 1)

    input_cycle = cycle_vector((0, 2, 1, 3), edges)
    output_cycle = cycle_vector((2, 4, 3, 5), edges)
    cycle_residuals = [
        int(np.max((boundary1 @ cycle) % MOD))
        for cycle in (input_cycle, output_cycle)
    ]
    boundary_membership = [
        mod_rank(np.column_stack((boundary2, cycle))) == rank2
        for cycle in (input_cycle, output_cycle)
    ]
    restriction = np.vstack((input_cycle, output_cycle)) % MOD
    restriction_rank = mod_rank(restriction)

    # Gauge shifts are im(d0)=im(boundary1^T); flat connections are ker(d1)
    # for d1=boundary2^T.  H1=0 makes the two spaces equal.
    gauge_rank = mod_rank(boundary1.T)
    curvature_rank = mod_rank(boundary2.T)
    flat_dimension = len(edges) - curvature_rank
    gauge_quotient_dimension = len(edges) - gauge_rank
    flat_gauge_classes = MOD ** (flat_dimension - gauge_rank)
    connection_gauge_classes = MOD ** gauge_quotient_dimension
    holonomy_pairs = MOD ** restriction_rank
    classes_per_pair = MOD ** (gauge_quotient_dimension - restriction_rank)

    # Exchanging the two newborns fixes the entire old causet pointwise.  It
    # reverses the chosen output-cycle orientation, so an oriented output
    # marking cannot be recovered from the unlabelled growth history.
    newborn_swap = {0: 0, 1: 1, 2: 2, 3: 3, 4: 5, 5: 4}
    swap_operator = permutation_action_on_edges(newborn_swap, edges)
    input_swap_residual = int(np.max(
        (swap_operator @ input_cycle - input_cycle) % MOD
    ))
    output_swap_to_reverse_residual = int(np.max(
        (swap_operator @ output_cycle + output_cycle) % MOD
    ))

    # An isolated spectator changes only b0.  The original chain block and
    # both restriction rows are literally unchanged.
    spectator_betti = (betti[0] + 1, betti[1], betti[2])
    spectator_restriction_rank = restriction_rank

    relation_is_graph_of_invertible_map = restriction_rank == 1
    flat_relation_is_graph_of_invertible_map = (
        flat_gauge_classes == MOD and betti[1] == 1
    )
    interfaces_disjoint = not (
        set((0, 1, 2, 3)) & set((2, 3, 4, 5))
    )
    cylinder_topology = (
        betti == (1, 1, 0)
        and len(boundary_edges) > 0
        and interfaces_disjoint
    )

    rank_histories = {
        "D_Z3": orbit_rank_history(1),
        "D_Z3_squared": orbit_rank_history(2),
    }
    target_rank_verified = all(history[-1] == 4
                               for history in rank_histories.values())
    twist_realized = bool(
        cylinder_topology
        and relation_is_graph_of_invertible_map
        and input_swap_residual == 0
        and output_swap_to_reverse_residual != 0
    )

    result = {
        "experiment": "minimal height-three growth-cobordism twist census",
        "question": (
            "Does the unique two-birth K2,2-to-K2,2 extension supply an "
            "intrinsic cylinder and an order-three holonomy twist?"
        ),
        "premortem": {
            "analytical_test_first": "CLEAN: finite exact chain-complex calculation",
            "observable_well_defined": (
                "CLEAN: gauge-invariant cycle holonomies and their restriction relation"
            ),
            "smuggled_assumption": (
                "CONTROLLED: the two marked cycle interfaces are modelling inputs; "
                "no boundary identification is assumed"
            ),
            "algorithm_artifact": (
                "CLEAN: the unique unlabelled history and both newborn linear "
                "extensions are quotiented"
            ),
            "effect_size": "CLEAN: topology and ranks are exact over F3",
            "simplest_alternative": (
                "CLEAN: a supplied Wilson phase is not counted as a causal twist"
            ),
            "falsifier": (
                "PASS only if the order complex is a cylinder and the allowed "
                "holonomy pairs form the graph of an invertible map"
            ),
        },
        "growth_census": {
            "initial_parent": "K2,2 on ranks {0,1}<{2,3}",
            "initial_downsets": len(downsets((0, 1, 2, 3), old_relations)),
            "ordered_precursor_witnesses": len(witnesses),
            "first_precursor": sorted(first),
            "second_precursor": sorted(second),
            "natural_linear_extensions_of_newborn_pair": 2,
            "unlabelled_final_causets": 1,
            "interface_cycle_graphs_isomorphic": True,
            "interface_vertex_sets_disjoint": interfaces_disjoint,
        },
        "order_complex": {
            "simplices_C0_C1_C2": [len(vertices), len(edges), len(triangles)],
            "boundary_ranks_d1_d2": [rank1, rank2],
            "boundary_squared_residual": chain_residual,
            "betti_numbers_b0_b1_b2": list(betti),
            "euler_characteristic": euler,
            "edge_face_incidence_counts": sorted(set(face_incidence)),
            "boundary_edge_count": len(boundary_edges),
            "vertex_links": links,
            "closed_2_manifold": closed_manifold,
            "sphere_certificate": sphere_certificate,
            "cylinder_certificate": cylinder_topology,
        },
        "holonomy_transfer": {
            "input_output_cycle_boundary_residuals": cycle_residuals,
            "both_cycles_are_2_boundaries": all(boundary_membership),
            "connection_restriction_rank_to_two_holonomies": restriction_rank,
            "allowed_holonomy_pairs": holonomy_pairs,
            "relation_is_graph_of_invertible_map": relation_is_graph_of_invertible_map,
            "gauge_rank": gauge_rank,
            "curvature_rank": curvature_rank,
            "all_connection_gauge_classes": connection_gauge_classes,
            "gauge_classes_per_holonomy_pair": classes_per_pair,
            "flat_connection_dimension": flat_dimension,
            "flat_gauge_classes": flat_gauge_classes,
            "flat_sector_relation": "only (0,0)",
            "flat_relation_is_graph_of_invertible_map": (
                flat_relation_is_graph_of_invertible_map
            ),
            "interpretation": (
                "with curvature the two holonomies are independent; without "
                "curvature both vanish. Neither case transports one trit"
            ),
        },
        "covariance_controls": {
            "newborn_swap_fixes_old_cycle_residual": input_swap_residual,
            "newborn_swap_reverses_output_cycle_residual": (
                output_swap_to_reverse_residual
            ),
            "oriented_output_marking_is_intrinsic": False,
            "isolated_spectator_betti_numbers": list(spectator_betti),
            "isolated_spectator_restriction_rank": spectator_restriction_rank,
            "spectator_changes_interface_test": False,
            "inverse_history_exists_as_append_only_growth": False,
        },
        "rank_target": {
            "vacuum_orbit_rank_histories": rank_histories,
            "rank_four_ceiling_verified": target_rank_verified,
            "causal_twist_operator_available_for_comparison": False,
        },
        "decision": {
            "minimal_height_three_candidate_is_a_cylinder": cylinder_topology,
            "minimal_candidate_transports_nontrivial_holonomy": (
                relation_is_graph_of_invertible_map
            ),
            "intrinsic_order_three_twist_realized": twist_realized,
            "verdict": (
                "FAIL: the unique minimal extension is the octahedral S2 order "
                "complex, not a cylinder. Curved sectors allow all nine input/"
                "output holonomy pairs; the flat sector allows only (0,0). The "
                "newborn swap also reverses the output marking while fixing the "
                "old causet. No causal transfer operator, hence no Dehn twist, "
                "is induced."
            ),
            "next": (
                "Move to a genuinely annular face-poset causet with two disjoint "
                "boundary components; then quotient all boundary markings before "
                "testing any twist phase."
            ),
        },
    }

    output = HERE / "growth_cobordism_twist_census.json"
    output.write_text(json.dumps(result, indent=2), encoding="utf-8")

    print("Minimal height-three growth-cobordism census")
    print("history witnesses / natural orders      :", len(witnesses), "/ 2")
    print("order-complex C0,C1,C2                  :", (len(vertices), len(edges), len(triangles)))
    print("Betti numbers / Euler                   :", betti, "/", euler)
    print("boundary edges / sphere certificate     :", len(boundary_edges), "/", sphere_certificate)
    print("holonomy restriction rank / pairs       :", restriction_rank, "/", holonomy_pairs)
    print("flat gauge classes / flat pair          :", flat_gauge_classes, "/ (0,0)")
    print("newborn swap: old fixed / output reversed:", input_swap_residual == 0, "/", output_swap_to_reverse_residual == 0)
    print("rank-four target histories              :", rank_histories)
    print("intrinsic order-three twist             : FAIL / NOT PRESENT")
    print("saved", output)

    checks = (
        chain_residual == 0,
        sphere_certificate,
        restriction_rank == 2,
        flat_gauge_classes == 1,
        input_swap_residual == 0,
        output_swap_to_reverse_residual == 0,
        target_rank_verified,
        not twist_realized,
    )
    if not all(checks):
        raise AssertionError("one or more exact census checks failed")


if __name__ == "__main__":
    main()
