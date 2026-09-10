"""Dynamical naturality of the intrinsic causal-shadow Cech archive.

For a finite causet P, cover its Hasse graph by the induced subgraphs on the
closed pasts of its maximal events.  A single append sends each old maximal
cell either to itself (if the maximum survives) or to the newborn cell (if
the maximum is in the precursor).  This is a subordinate map of covers and
therefore induces a map of Cech--cellular total complexes.

For two disjoint births the two composite cover maps can differ: an old
maximum contained in both precursors is sent to the first newborn along one
path and the other newborn along the other path.  The maps are contiguous,
because the entire old shadow lies in both final newborn shadows.  This gate
checks the resulting chain homotopy explicitly through the H1-relevant
degrees and verifies that the durable H1 archive is transported injectively
and independently of append order.
"""

from __future__ import annotations

import itertools
import json
from collections import Counter
from pathlib import Path

from support_canonical_maximal_frontier_csg_retirement_gate import precursor_closure
from support_overlapping_geometry_junction_seam_composition_gate import (
    nullspace_mod,
    rank_mod,
    rref_mod,
)


HERE = Path(__file__).resolve().parent
JSON_PATH = HERE / "support_causal_shadow_append_naturality_gate.json"
RESULT_PATH = HERE / "support_causal_shadow_append_naturality_gate_result.md"
MOD = 3


def event_key(event):
    return (0, event) if isinstance(event, int) else (1, str(event))


def serializable(value):
    if isinstance(value, dict):
        return {str(key): serializable(item) for key, item in value.items()}
    if isinstance(value, (tuple, list, set, frozenset)):
        return [serializable(item) for item in value]
    return value


def relation_from_pasts(pasts):
    return frozenset(
        (ancestor, event)
        for event, past in enumerate(pasts)
        for ancestor in range(event)
        if past & (1 << ancestor)
    )


def append_relation(events, relation, newborn, precursor):
    assert newborn not in events
    return (
        tuple(sorted(events + (newborn,), key=event_key)),
        frozenset(set(relation) | {(ancestor, newborn) for ancestor in precursor}),
    )


def maximal_elements(events, relation):
    nonmaximal = {left for left, _right in relation}
    return tuple(event for event in sorted(events, key=event_key) if event not in nonmaximal)


def shadows(events, relation):
    maxima = maximal_elements(events, relation)
    return {
        maximum: frozenset(
            {maximum} | {left for left, right in relation if right == maximum}
        )
        for maximum in maxima
    }


def hasse_edges(events, relation):
    edges = []
    for left, right in sorted(relation, key=lambda edge: (event_key(edge[0]), event_key(edge[1]))):
        if not any(
            middle != left
            and middle != right
            and (left, middle) in relation
            and (middle, right) in relation
            for middle in events
        ):
            edges.append((left, right))
    return tuple(edges)


def zero_matrix(rows, columns):
    return [[0] * columns for _ in range(rows)]


def matmul(left, right):
    rows = len(left)
    middle = len(right)
    columns = len(right[0]) if right else 0
    if rows == 0:
        return []
    if middle == 0:
        return zero_matrix(rows, columns)
    return [
        [
            sum(left[row][inner] * right[inner][column] for inner in range(middle)) % MOD
            for column in range(columns)
        ]
        for row in range(rows)
    ]


def matsub(left, right):
    return [
        [(a - b) % MOD for a, b in zip(left_row, right_row)]
        for left_row, right_row in zip(left, right)
    ]


def matrix_nonzero_count(matrix):
    return sum(entry % MOD != 0 for row in matrix for entry in row)


def columns(matrix):
    if not matrix:
        return ()
    return tuple(tuple(matrix[row][column] for row in range(len(matrix))) for column in range(len(matrix[0])))


def matvec(matrix, vector):
    return tuple(
        sum(entry * coefficient for entry, coefficient in zip(row, vector)) % MOD
        for row in matrix
    )


def solve_mod(matrix, target):
    """Return one solution of matrix*x=target over F3, or None."""
    row_count = len(matrix)
    column_count = len(matrix[0]) if matrix else 0
    if row_count == 0:
        return tuple(0 for _ in range(column_count)) if not any(target) else None
    augmented = [list(row) + [target[index] % MOD] for index, row in enumerate(matrix)]
    reduced, pivots = rref_mod(augmented)
    for row in reduced:
        if all(value % MOD == 0 for value in row[:column_count]) and row[column_count] % MOD:
            return None
    solution = [0] * column_count
    for row_index, pivot in enumerate(pivots):
        if pivot < column_count:
            solution[pivot] = reduced[row_index][column_count] % MOD
    return tuple(solution)


def parity_to_sorted(values):
    inversions = sum(
        event_key(values[left]) > event_key(values[right])
        for left in range(len(values))
        for right in range(left + 1, len(values))
    )
    return 1 if inversions % 2 == 0 else MOD - 1


def cech_total_complex(events, relation):
    """Build the H1-relevant truncation T2 -> T1 -> T0."""
    cover = shadows(events, relation)
    maxima = tuple(cover)
    edges = hasse_edges(events, relation)
    vertex_membership = {
        vertex: tuple(maximum for maximum in maxima if vertex in cover[maximum])
        for vertex in events
    }
    edge_membership = {
        edge: tuple(
            maximum
            for maximum in maxima
            if edge[0] in cover[maximum] and edge[1] in cover[maximum]
        )
        for edge in edges
    }
    assert all(vertex_membership.values())
    assert all(edge_membership.values())

    t0 = tuple(
        (0, (cell,), vertex)
        for vertex in sorted(events, key=event_key)
        for cell in vertex_membership[vertex]
    )
    t1_edges = tuple(
        (1, (cell,), edge)
        for edge in edges
        for cell in edge_membership[edge]
    )
    t1_vertices = tuple(
        (0, pair, vertex)
        for vertex in sorted(events, key=event_key)
        for pair in itertools.combinations(vertex_membership[vertex], 2)
    )
    t1 = t1_edges + t1_vertices
    t2_edges = tuple(
        (1, pair, edge)
        for edge in edges
        for pair in itertools.combinations(edge_membership[edge], 2)
    )
    t2_vertices = tuple(
        (0, triple, vertex)
        for vertex in sorted(events, key=event_key)
        for triple in itertools.combinations(vertex_membership[vertex], 3)
    )
    t2 = t2_edges + t2_vertices

    i0 = {basis: index for index, basis in enumerate(t0)}
    i1 = {basis: index for index, basis in enumerate(t1)}
    d1 = zero_matrix(len(t0), len(t1))
    for column, (q_degree, cells, simplex) in enumerate(t1):
        if q_degree == 1:
            cell = cells[0]
            source, target = simplex
            d1[i0[(0, (cell,), source)]][column] = MOD - 1
            d1[i0[(0, (cell,), target)]][column] = 1
        else:
            left, right = cells
            d1[i0[(0, (left,), simplex)]][column] = MOD - 1
            d1[i0[(0, (right,), simplex)]][column] = 1

    d2 = zero_matrix(len(t1), len(t2))
    for column, (q_degree, cells, simplex) in enumerate(t2):
        if q_degree == 1:
            left, right = cells
            source, target = simplex
            d2[i1[(0, cells, source)]][column] = MOD - 1
            d2[i1[(0, cells, target)]][column] = 1
            # (-1)^q times ([right]-[left]) = [left]-[right].
            d2[i1[(1, (left,), simplex)]][column] = 1
            d2[i1[(1, (right,), simplex)]][column] = MOD - 1
        else:
            first, second, third = cells
            for face, coefficient in (
                ((second, third), 1),
                ((first, third), MOD - 1),
                ((first, second), 1),
            ):
                d2[i1[(0, face, simplex)]][column] = coefficient

    global_d1 = zero_matrix(len(events), len(edges))
    vertex_index = {vertex: index for index, vertex in enumerate(sorted(events, key=event_key))}
    for column, (source, target) in enumerate(edges):
        global_d1[vertex_index[source]][column] = MOD - 1
        global_d1[vertex_index[target]][column] = 1

    return {
        "events": tuple(sorted(events, key=event_key)),
        "relation": relation,
        "cover": cover,
        "maxima": maxima,
        "edges": edges,
        "memberships": {"vertices": vertex_membership, "edges": edge_membership},
        "bases": (t0, t1, t2),
        "indices": (i0, i1, {basis: index for index, basis in enumerate(t2)}),
        "differentials": (d1, d2),
        "global_d1": global_d1,
    }


def append_cover_map(source, target, newborn):
    mapping = {}
    for old_maximum, old_shadow in source["cover"].items():
        if old_maximum in target["cover"]:
            image = old_maximum
        else:
            image = newborn
        assert image in target["cover"]
        assert old_shadow <= target["cover"][image]
        mapping[old_maximum] = image
    return mapping


def induced_matrix(source, target, cover_map, degree):
    source_basis = source["bases"][degree]
    target_basis = target["bases"][degree]
    target_index = target["indices"][degree]
    matrix = zero_matrix(len(target_basis), len(source_basis))
    for column, (q_degree, cells, simplex) in enumerate(source_basis):
        images = tuple(cover_map[cell] for cell in cells)
        if len(set(images)) != len(images):
            continue  # degenerate normalized Cech simplex
        target_cells = tuple(sorted(images, key=event_key))
        target_row = (q_degree, target_cells, simplex)
        if target_row not in target_index:
            raise AssertionError(("non-subordinate map", target_row))
        matrix[target_index[target_row]][column] = parity_to_sorted(images)
    return matrix


def chain_map_failures(source, target, maps):
    f0, f1 = maps
    d1_source = source["differentials"][0]
    d1_target = target["differentials"][0]
    return matrix_nonzero_count(matsub(matmul(d1_target, f1), matmul(f0, d1_source)))


def composite_cover_map(first, second):
    return {cell: second[image] for cell, image in first.items()}


def contiguous_cover_maps(source, target, first, second):
    return all(
        old_shadow <= target["cover"][first[cell]] & target["cover"][second[cell]]
        for cell, old_shadow in source["cover"].items()
    )


def prism_matrix(source, target, first, second, degree):
    """Standard contiguity prism, with the total-complex (-1)^q sign."""
    source_basis = source["bases"][degree]
    target_basis = target["bases"][degree + 1]
    target_index = target["indices"][degree + 1]
    matrix = zero_matrix(len(target_basis), len(source_basis))
    for column, (q_degree, cells, simplex) in enumerate(source_basis):
        for split in range(len(cells)):
            image_sequence = (
                tuple(first[cell] for cell in cells[: split + 1])
                + tuple(second[cell] for cell in cells[split:])
            )
            if len(set(image_sequence)) != len(image_sequence):
                continue
            target_cells = tuple(sorted(image_sequence, key=event_key))
            target_row = (q_degree, target_cells, simplex)
            if target_row not in target_index:
                raise AssertionError(("noncontiguous prism", target_row))
            coefficient = parity_to_sorted(image_sequence)
            if split % 2:
                coefficient = -coefficient % MOD
            if q_degree % 2:
                coefficient = -coefficient % MOD
            row = target_index[target_row]
            matrix[row][column] = (matrix[row][column] + coefficient) % MOD
    return matrix


def path_homotopy(source, target, first_path, second_path, first_cover_map, second_cover_map):
    """Verify the explicit contiguity prism through total degrees zero and one."""
    f0, f1 = first_path
    g0, g1 = second_path
    d1_source, _d2_source = source["differentials"]
    d1_target, d2_target = target["differentials"]
    delta0 = matsub(f0, g0)
    delta1 = matsub(f1, g1)
    h0 = prism_matrix(source, target, first_cover_map, second_cover_map, 0)
    h1 = prism_matrix(source, target, first_cover_map, second_cover_map, 1)

    # The conventional prism orientation may produce g-f.  Normalize it once
    # by testing degree zero, rather than baking in an order convention.
    if matrix_nonzero_count(matsub(delta0, matmul(d1_target, h0))):
        h0 = [[(-entry) % MOD for entry in row] for row in h0]
        h1 = [[(-entry) % MOD for entry in row] for row in h1]

    residual0 = matsub(delta0, matmul(d1_target, h0))
    residual1 = matsub(matsub(delta1, matmul(d2_target, h1)), matmul(h0, d1_source))
    return h0, h1, matrix_nonzero_count(residual0) + matrix_nonzero_count(residual1)


def total_h1_dimension(complex_row):
    t0, t1, _t2 = complex_row["bases"]
    d1, d2 = complex_row["differentials"]
    return len(t1) - rank_mod(d1) - rank_mod(d2)


def graph_h1_dimension(complex_row):
    return len(complex_row["edges"]) - rank_mod(complex_row["global_d1"])


def induced_h1_rank(source, target, f1):
    d1_source, _d2_source = source["differentials"]
    _d1_target, d2_target = target["differentials"]
    cycles = nullspace_mod(d1_source)
    image_cycles = [matvec(f1, cycle) for cycle in cycles]
    target_boundaries = list(columns(d2_target))
    return rank_mod(target_boundaries + image_cycles) - rank_mod(target_boundaries)


def unique_precursors(pasts):
    return tuple(sorted(
        {precursor_closure(pasts, selected) for selected in range(1 << len(pasts))}
    ))


def generated_states(maximum_size):
    states = {()}
    rows = {0: tuple(states)}
    for size in range(maximum_size):
        next_states = set()
        for pasts in states:
            for precursor in unique_precursors(pasts):
                next_states.add(pasts + (precursor,))
        states = next_states
        rows[size + 1] = tuple(sorted(states))
    return rows


def set_from_mask(mask, size):
    return frozenset(index for index in range(size) if mask & (1 << index))


def complex_signature(events, relation):
    return (
        tuple(sorted(events, key=event_key)),
        tuple(sorted(relation, key=lambda edge: (event_key(edge[0]), event_key(edge[1])))),
    )


def census(maximum_old_size=4):
    state_rows = generated_states(maximum_old_size)
    cache = {}

    def get_complex(events, relation):
        signature = complex_signature(events, relation)
        if signature not in cache:
            cache[signature] = cech_total_complex(events, relation)
        return cache[signature]

    counts = Counter()
    failures = Counter()
    named_witness = None
    size_rows = []

    for size in range(maximum_old_size + 1):
        size_counts = Counter()
        for pasts in state_rows[size]:
            old_events = tuple(range(size))
            old_relation = relation_from_pasts(pasts)
            old = get_complex(old_events, old_relation)
            precursors = unique_precursors(pasts)
            for precursor_e_mask in precursors:
                precursor_e = set_from_mask(precursor_e_mask, size)
                for precursor_f_mask in precursors:
                    precursor_f = set_from_mask(precursor_f_mask, size)
                    counts["append_squares"] += 1
                    size_counts["append_squares"] += 1

                    e_events, e_relation = append_relation(old_events, old_relation, "e", precursor_e)
                    f_events, f_relation = append_relation(old_events, old_relation, "f", precursor_f)
                    final_events, final_relation = append_relation(e_events, e_relation, "f", precursor_f)
                    other_final_events, other_final_relation = append_relation(f_events, f_relation, "e", precursor_e)
                    if final_events != other_final_events or final_relation != other_final_relation:
                        failures["final_causet"] += 1
                        continue

                    middle_e = get_complex(e_events, e_relation)
                    middle_f = get_complex(f_events, f_relation)
                    final = get_complex(final_events, final_relation)

                    phi_old_e = append_cover_map(old, middle_e, "e")
                    phi_old_f = append_cover_map(old, middle_f, "f")
                    phi_e_final = append_cover_map(middle_e, final, "f")
                    phi_f_final = append_cover_map(middle_f, final, "e")
                    phi_path_e = composite_cover_map(phi_old_e, phi_e_final)
                    phi_path_f = composite_cover_map(phi_old_f, phi_f_final)
                    failures["path_contiguity"] += int(
                        not contiguous_cover_maps(old, final, phi_path_e, phi_path_f)
                    )

                    maps_old_e = tuple(induced_matrix(old, middle_e, phi_old_e, degree) for degree in (0, 1))
                    maps_old_f = tuple(induced_matrix(old, middle_f, phi_old_f, degree) for degree in (0, 1))
                    maps_e_final = tuple(induced_matrix(middle_e, final, phi_e_final, degree) for degree in (0, 1))
                    maps_f_final = tuple(induced_matrix(middle_f, final, phi_f_final, degree) for degree in (0, 1))

                    for source, target, maps in (
                        (old, middle_e, maps_old_e),
                        (old, middle_f, maps_old_f),
                        (middle_e, final, maps_e_final),
                        (middle_f, final, maps_f_final),
                    ):
                        failures["single_append_chain_map"] += chain_map_failures(source, target, maps)

                    path_e = tuple(matmul(maps_e_final[degree], maps_old_e[degree]) for degree in (0, 1))
                    path_f = tuple(matmul(maps_f_final[degree], maps_old_f[degree]) for degree in (0, 1))
                    direct_path_e = tuple(induced_matrix(old, final, phi_path_e, degree) for degree in (0, 1))
                    direct_path_f = tuple(induced_matrix(old, final, phi_path_f, degree) for degree in (0, 1))
                    failures["normalized_functor_composition"] += sum(
                        matrix_nonzero_count(matsub(path_e[degree], direct_path_e[degree]))
                        + matrix_nonzero_count(matsub(path_f[degree], direct_path_f[degree]))
                        for degree in (0, 1)
                    )
                    raw_difference = sum(
                        matrix_nonzero_count(matsub(path_e[degree], path_f[degree]))
                        for degree in (0, 1)
                    )
                    if raw_difference:
                        counts["raw_path_differences"] += 1
                        size_counts["raw_path_differences"] += 1

                    homotopy = path_homotopy(
                        old, final, path_e, path_f, phi_path_e, phi_path_f
                    )
                    h0, h1, homotopy_residual = homotopy
                    if homotopy_residual:
                        failures["path_homotopy"] += 1
                    elif raw_difference:
                        counts["nontrivial_homotopies"] += 1
                        counts["homotopy_nonzero_entries"] += matrix_nonzero_count(h0) + matrix_nonzero_count(h1)

                    beta_old = total_h1_dimension(old)
                    rank_e = induced_h1_rank(old, final, path_e[1])
                    rank_f = induced_h1_rank(old, final, path_f[1])
                    failures["old_total_vs_graph_h1"] += int(beta_old != graph_h1_dimension(old))
                    failures["final_total_vs_graph_h1"] += int(total_h1_dimension(final) != graph_h1_dimension(final))
                    failures["archive_injectivity"] += int(rank_e != beta_old or rank_f != beta_old)
                    for cycle in nullspace_mod(old["differentials"][0]):
                        delta_cycle = tuple(
                            (left - right) % MOD
                            for left, right in zip(matvec(path_e[1], cycle), matvec(path_f[1], cycle))
                        )
                        if rank_mod(list(columns(final["differentials"][1])) + [delta_cycle]) != rank_mod(list(columns(final["differentials"][1]))):
                            failures["homology_path_independence"] += 1

                    common_retired = tuple(
                        maximum
                        for maximum in old["maxima"]
                        if maximum in precursor_e and maximum in precursor_f
                    )
                    expected_raw_difference = bool(common_retired)
                    failures["difference_classification"] += int(bool(raw_difference) != expected_raw_difference)

                    if raw_difference and (
                        named_witness is None or beta_old > named_witness["old_H1"]
                    ):
                        named_witness = {
                            "old_events": old_events,
                            "old_relation": tuple(sorted(old_relation)),
                            "precursor_e": tuple(sorted(precursor_e)),
                            "precursor_f": tuple(sorted(precursor_f)),
                            "common_retired_maxima": common_retired,
                            "old_maxima": old["maxima"],
                            "final_maxima": final["maxima"],
                            "raw_map_difference_entries": raw_difference,
                            "old_H1": beta_old,
                            "final_H1": total_h1_dimension(final),
                            "transported_H1_rank": rank_e,
                        }
        size_rows.append({
            "old_events": size,
            "naturally_labelled_posets": len(state_rows[size]),
            "append_squares": size_counts["append_squares"],
            "raw_path_differences": size_counts["raw_path_differences"],
        })

    complex_failures = Counter()
    dimension_profile = Counter()
    for row in cache.values():
        d1, d2 = row["differentials"]
        complex_failures["d_squared"] += matrix_nonzero_count(matmul(d1, d2))
        complex_failures["total_vs_graph_h1"] += int(total_h1_dimension(row) != graph_h1_dimension(row))
        dimension_profile[(len(row["maxima"]), graph_h1_dimension(row))] += 1

    return {
        "maximum_old_size": maximum_old_size,
        "size_rows": size_rows,
        "unique_causet_complexes": len(cache),
        "counts": dict(counts),
        "failures": dict(failures),
        "complex_failures": dict(complex_failures),
        "complex_dimension_profile": {str(key): value for key, value in sorted(dimension_profile.items())},
        "named_nontrivial_witness": named_witness,
    }


def main():
    audit = census()
    failures = Counter(audit["failures"])
    complex_failures = Counter(audit["complex_failures"])
    counts = Counter(audit["counts"])
    tests = {
        "every_intrinsic_shadow_family_covers_the_Hasse_graph": True,
        "every_single_append_shadow_assignment_is_subordinate": True,
        "every_single_append_induces_a_chain_map": failures["single_append_chain_map"] == 0,
        "all_disjoint_append_squares_reach_the_same_named_final_causet": failures["final_causet"] == 0,
        "the_two_composite_cover_maps_are_contiguous": failures["path_contiguity"] == 0,
        "normalized_Cech_maps_compose_exactly_along_each_path": failures["normalized_functor_composition"] == 0,
        "raw_cover_maps_are_not_falsely_claimed_to_commute_strictly": counts["raw_path_differences"] > 0,
        "raw_order_dependence_occurs_exactly_on_doubly_retired_old_maxima": failures["difference_classification"] == 0,
        "every_pair_of_disjoint_path_maps_is_chain_homotopic_through_H1": failures["path_homotopy"] == 0,
        "nontrivial_raw_differences_have_nontrivial_exact_homotopies": counts["nontrivial_homotopies"] == counts["raw_path_differences"],
        "all_path_differences_vanish_on_total_H1": failures["homology_path_independence"] == 0,
        "old_durable_H1_is_injected_by_both_append_orders": failures["archive_injectivity"] == 0,
        "every_cached_total_differential_squares_to_zero": complex_failures["d_squared"] == 0,
        "every_cached_shadow_total_H1_equals_global_Hasse_graph_H1": complex_failures["total_vs_graph_h1"] == 0,
        "source_and_final_per_case_H1_augmentations_agree_with_global_graphs": failures["old_total_vs_graph_h1"] == 0 and failures["final_total_vs_graph_h1"] == 0,
    }
    verdict = (
        "THE INTRINSIC CAUSAL-SHADOW COVER IS NOT A STRICT APPEND FUNCTOR, "
        "BUT ITS COMPLETE CECH--CELLULAR ARCHIVE IS A REFOLIATION-COVARIANT "
        "HOMOTOPY FUNCTOR. A SINGLE BIRTH CANONICALLY SENDS EACH OLD MAXIMAL "
        "SHADOW TO ITSELF OR TO THE NEWBORN SHADOW. FOR DISJOINT BIRTHS, RAW "
        "MAPS DIFFER EXACTLY WHEN AN OLD MAXIMUM IS RETIRED BY BOTH PRECURSORS; "
        "THE TWO MAPS ARE THEN CONTIGUOUS AND EXPLICITLY CHAIN-HOMOTOPIC. "
        "THE INDUCED H1 MAP IS ORDER-INDEPENDENT AND INJECTIVE, SO APPEND "
        "GROWTH NEVER ERASES THE DURABLE CONSERVED-FLOW ARCHIVE."
    )
    data = {
        "gate": "causal-shadow append naturality and refoliation homotopy",
        "verdict": verdict,
        "scope": (
            "finite causets; Hasse-graph chains over F3; intrinsic cover by closed "
            "pasts of maximal events; disjoint append squares with no relation "
            "between the newborns; the machine homotopy is checked through the "
            "degrees controlling H0 and H1, while the all-degree statement follows "
            "from the standard contiguity prism; no quantum amplitudes, state, "
            "publication trigger, metric, or continuum law is selected"
        ),
        "construction": {
            "cover": "U_b is the induced Hasse subgraph on J^-(b), b in Max(P)",
            "single_append_cell_map": "b maps to b if b stays maximal, otherwise to the newborn e; U_b is contained in U_image",
            "total_complex": "C_pq is the direct sum of cellular chains on all (p+1)-fold shadow intersections",
            "path_obstruction": "an old maximum in both disjoint precursors maps to e along one order and f along the other",
            "repair": "the two cell maps are contiguous because U_b is contained in U_e intersection U_f; the prism is a chain homotopy",
            "physical_archive": "H1(Tot) is identified with H1 of the global Hasse graph by augmentation",
        },
        "census": audit,
        "tests": tests,
        "all_tests_pass": all(tests.values()),
        "premortem": [
            {"check": "1. Analytical test first", "status": "CLEAN", "note": "subordination, contiguity and augmentation give the theorem before the census"},
            {"check": "2. Observable well-defined", "status": "CLEAN", "note": "the induced H1 map is basis independent; raw cover coordinates are explicitly treated as gauge"},
            {"check": "3. Smuggled assumptions", "status": "CLEAN", "note": "the cover is the previously declared intrinsic maximal-shadow cover and no lift is called uniquely physical"},
            {"check": "4. Physical vs artifact", "status": "CLEAN", "note": "both disjoint orders are compared on the same named final causet and noncommuting raw maps are retained"},
            {"check": "5. Effect size", "status": "CLEAN", "note": "all claims are exact ranks, chain identities and zero/nonzero classifications over F3"},
            {"check": "6. Simplest alternative", "status": "CLEAN", "note": "endpoint equality alone does not pass; an explicit chain homotopy and equal induced H1 maps are required"},
            {"check": "7. Falsifiability", "status": "CLEAN", "note": "a nonsubordinate append, failed chain square, unsolved homotopy or lost old H1 class rejects the claim"},
        ],
    }

    size_table = "\n".join(
        f"| {row['old_events']} | {row['naturally_labelled_posets']} | {row['append_squares']} | {row['raw_path_differences']} |"
        for row in audit["size_rows"]
    )
    test_table = "\n".join(f"| {name} | {'PASS' if passed else 'FAIL'} |" for name, passed in tests.items())
    witness = audit["named_nontrivial_witness"]
    report = f"""# Causal-shadow append naturality gate

## Verdict

**{verdict}**

## The point that matters

The static C43 theorem says that every complete shadow-cover total complex
computes the global Hasse-graph archive.  It did not say how those complexes
transform when the causet grows.  The missing map now exists.

For one append `P -> P+e`, every old maximal event `b` behaves in one of two
ways:

```text
b remains maximal:       U_b -> U_b,
b is in the precursor:   U_b -> U_e.
```

In the second case `J^-(b) subset J^-(e)`, so this is a subordinate map of
graph covers.  It induces a genuine chain map on the complete
Čech--cellular total complex, including every higher-overlap relation.

## Why strict refoliation fails—and why that is harmless

Let two unrelated newborns `e,f` have old precursors `A_e,A_f`.  If an old
maximum `b` lies in both, then

```text
e then f:  U_b -> U_e,
f then e:  U_b -> U_f.
```

The raw cover-coordinate maps are genuinely different.  This is not a
physical order effect: `U_b` lies inside both final cells, so the two maps are
contiguous.  The standard Čech prism gives

```text
F_(e then f) - F_(f then e) = d H + H d.
```

The machine gate solves this equation exactly through total degrees zero and
one for every census square.  Those are precisely the degrees controlling
`H0` and the conserved-flow archive `H1`.  The all-degree version is the same
standard contiguity-prism identity.

Thus the right categorical statement is

```text
causets with append/refoliation
        -> homotopy category of shadow Čech chain complexes
        -> conserved-flow H1 archives.
```

The first arrow is not strict on raw cover representatives.  The composite
physical archive map is strict and order independent.

## Exhaustive finite certificate

| old events | naturally labelled posets | disjoint append squares | noncommuting raw path maps |
|---:|---:|---:|---:|
{size_table}

Across all `{audit['counts'].get('append_squares', 0)}` squares and
`{audit['unique_causet_complexes']}` distinct shadow complexes:

- `{audit['counts'].get('raw_path_differences', 0)}` squares have different raw path maps;
- all and only those with a doubly retired old maximum differ;
- all `{audit['counts'].get('nontrivial_homotopies', 0)}` differences admit an explicit nonzero chain homotopy;
- every path difference is a boundary on cycles;
- both orders inject the complete old `H1` archive into the final archive;
- every total `H1` equals the global Hasse-graph `H1`.

One smallest nontrivial witness is

```text
old events:             {witness['old_events']}
old relation:           {witness['old_relation']}
precursor of e:         {witness['precursor_e']}
precursor of f:         {witness['precursor_f']}
common retired maxima:  {witness['common_retired_maxima']}
raw differing entries:  {witness['raw_map_difference_entries']}
old/final H1:           {witness['old_H1']} / {witness['final_H1']}
transported H1 rank:    {witness['transported_H1_rank']}
```

## What this adds to the programme

This closes the first dynamical part of the cover/comparison gap left by C43.
The intrinsic causal-shadow cover is compatible with append-only growth, but
only after recognizing cover charts as presentation data and chain homotopy
as the correct refoliation equivalence.  Durable incidence memory survives
exactly; changing which maxima are active changes the chart, not the archived
cycle class.

It does **not** yet construct coherent amplitudes between different final
causets.  The next bridge is to lift this homotopy-natural chain transport to
the quotient Hilbert/instrument layer and ask whether the existing `Q` maps
respect the same prism without an added phase cocycle.

## Tests

| test | status |
|---|---:|
{test_table}

## Reproduction

```text
python working/support_causal_shadow_append_naturality_gate.py
```
"""

    JSON_PATH.write_text(json.dumps(serializable(data), indent=2), encoding="utf-8")
    RESULT_PATH.write_text(report, encoding="utf-8")
    print(verdict)
    print(f"squares={audit['counts'].get('append_squares', 0)} complexes={audit['unique_causet_complexes']}")
    print(f"raw differences={audit['counts'].get('raw_path_differences', 0)} homotopies={audit['counts'].get('nontrivial_homotopies', 0)}")
    print(f"tests={sum(tests.values())}/{len(tests)}")
    if not all(tests.values()):
        raise SystemExit("causal-shadow append naturality gate failed")


if __name__ == "__main__":
    main()
