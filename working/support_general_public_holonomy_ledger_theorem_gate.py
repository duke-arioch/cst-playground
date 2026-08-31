"""Finite certificate for the public-holonomy ledger theorem.

The accompanying markdown contains the algebraic proof.  This gate exhausts
small graph births and covers, checks the quantum copy/Fourier consequences,
and includes the disconnected-overlap counterexample to the naive homology
fiber-product claim.
"""

from __future__ import annotations

import cmath
import itertools
import json
from pathlib import Path

import numpy as np


HERE = Path(__file__).resolve().parent
OUT = HERE / "support_general_public_holonomy_ledger_theorem_gate.json"
MOD = 3
TOL = 1.0e-11


def load(name):
    return json.loads((HERE / name).read_text(encoding="utf-8"))


def max_abs(value):
    array = np.asarray(value)
    return float(np.max(np.abs(array))) if array.size else 0.0


def rref(matrix):
    value = np.asarray(matrix, dtype=int).copy() % MOD
    rows, columns = value.shape
    pivots = []
    row = 0
    for column in range(columns):
        pivot = next((candidate for candidate in range(row, rows)
                      if value[candidate, column] % MOD), None)
        if pivot is None:
            continue
        value[[row, pivot]] = value[[pivot, row]]
        value[row] = value[row] * pow(int(value[row, column]), -1, MOD) % MOD
        for other in range(rows):
            if other != row and value[other, column] % MOD:
                value[other] = (
                    value[other] - value[other, column] * value[row]
                ) % MOD
        pivots.append(column)
        row += 1
        if row == rows:
            break
    return value, tuple(pivots)


def rank(matrix):
    return len(rref(matrix)[1])


def nullspace(matrix):
    reduced, pivots = rref(matrix)
    columns = reduced.shape[1]
    free = [column for column in range(columns) if column not in pivots]
    basis = []
    for free_column in free:
        vector = np.zeros(columns, dtype=int)
        vector[free_column] = 1
        for pivot_row, pivot_column in enumerate(pivots):
            vector[pivot_column] = -reduced[pivot_row, free_column] % MOD
        basis.append(vector)
    return np.asarray(basis, dtype=int).T if basis else np.zeros((columns, 0), dtype=int)


def solve_independent_columns(matrix, target):
    matrix = np.asarray(matrix, dtype=int) % MOD
    target = np.asarray(target, dtype=int) % MOD
    if matrix.shape[1] == 0:
        if np.any(target):
            raise ValueError("target not in zero column space")
        return np.zeros(0, dtype=int)
    augmented = np.column_stack((matrix, target))
    reduced, pivots = rref(augmented)
    if pivots and pivots[-1] == matrix.shape[1]:
        raise ValueError("inconsistent linear system")
    solution = np.zeros(matrix.shape[1], dtype=int)
    for pivot_row, pivot_column in enumerate(pivots):
        if pivot_column < matrix.shape[1]:
            solution[pivot_column] = reduced[pivot_row, -1]
    if np.any((matrix @ solution - target) % MOD):
        raise ValueError("failed coordinate solve")
    return solution


def canonical_edges(vertices):
    return tuple(itertools.combinations(sorted(vertices), 2))


def graph(vertices, edges):
    vertices = tuple(sorted(vertices))
    vertex_set = set(vertices)
    edges = tuple(sorted(tuple(sorted(edge)) for edge in edges
                         if edge[0] in vertex_set and edge[1] in vertex_set))
    return vertices, edges


def components(item):
    vertices, edges = item
    adjacency = {vertex: set() for vertex in vertices}
    for left, right in edges:
        adjacency[left].add(right)
        adjacency[right].add(left)
    unseen = set(vertices)
    count = 0
    while unseen:
        count += 1
        stack = [unseen.pop()]
        while stack:
            for neighbor in adjacency[stack.pop()]:
                if neighbor in unseen:
                    unseen.remove(neighbor)
                    stack.append(neighbor)
    return count


def component_labels(item):
    vertices, edges = item
    adjacency = {vertex: set() for vertex in vertices}
    for left, right in edges:
        adjacency[left].add(right)
        adjacency[right].add(left)
    labels = {}
    for vertex in vertices:
        if vertex in labels:
            continue
        label = len(set(labels.values()))
        stack = [vertex]
        labels[vertex] = label
        while stack:
            for neighbor in adjacency[stack.pop()]:
                if neighbor not in labels:
                    labels[neighbor] = label
                    stack.append(neighbor)
    return labels


def beta1(item):
    vertices, edges = item
    return len(edges) - len(vertices) + components(item)


def incidence(item):
    vertices, edges = item
    lookup = {vertex: index for index, vertex in enumerate(vertices)}
    boundary = np.zeros((len(vertices), len(edges)), dtype=int)
    for column, (left, right) in enumerate(edges):
        boundary[lookup[left], column] = -1 % MOD
        boundary[lookup[right], column] = 1
    return boundary


def cycle_basis(item):
    return nullspace(incidence(item))


def subgraph_union(left, right):
    return graph(set(left[0]) | set(right[0]), set(left[1]) | set(right[1]))


def subgraph_intersection(left, right):
    return graph(set(left[0]) & set(right[0]), set(left[1]) & set(right[1]))


def restriction_matrix(supergraph, subgraph):
    """H^1(supergraph)->H^1(subgraph) in cycle-evaluation charts."""
    super_basis = cycle_basis(supergraph)
    sub_basis = cycle_basis(subgraph)
    super_edge_lookup = {edge: index for index, edge in enumerate(supergraph[1])}
    result = np.zeros((sub_basis.shape[1], super_basis.shape[1]), dtype=int)
    for column in range(sub_basis.shape[1]):
        embedded = np.zeros(len(supergraph[1]), dtype=int)
        for edge_index, edge in enumerate(subgraph[1]):
            embedded[super_edge_lookup[edge]] = sub_basis[edge_index, column]
        result[column] = solve_independent_columns(super_basis, embedded)
    return result


def all_graphs_on_fixed_vertices(n):
    vertices = tuple(range(n))
    edges = canonical_edges(vertices)
    for mask in range(1 << len(edges)):
        yield graph(vertices, (edge for index, edge in enumerate(edges)
                               if mask & (1 << index)))


def all_subgraphs(n):
    for vertex_mask in range(1 << n):
        vertices = tuple(vertex for vertex in range(n)
                         if vertex_mask & (1 << vertex))
        edges = canonical_edges(vertices)
        for edge_mask in range(1 << len(edges)):
            yield graph(vertices, (edge for index, edge in enumerate(edges)
                                   if edge_mask & (1 << index)))


def add_vertex(parent, attachment):
    new_vertex = max(parent[0], default=-1) + 1
    return graph(parent[0] + (new_vertex,),
                 parent[1] + tuple((vertex, new_vertex) for vertex in attachment))


def birth_census():
    cases = 0
    formula_failures = 0
    restriction_failures = 0
    maximum_increment = 0
    increment_histogram = {}
    for n in range(1, 6):
        for parent in all_graphs_on_fixed_vertices(n):
            labels = component_labels(parent)
            for mask in range(1 << n):
                attachment = tuple(vertex for vertex in range(n)
                                   if mask & (1 << vertex))
                child = add_vertex(parent, attachment)
                distinct_components = len({labels[vertex] for vertex in attachment})
                predicted = len(attachment) - distinct_components
                actual = beta1(child) - beta1(parent)
                cases += 1
                maximum_increment = max(maximum_increment, actual)
                increment_histogram[actual] = increment_histogram.get(actual, 0) + 1
                formula_failures += int(actual != predicted)
                restriction = restriction_matrix(child, parent)
                restriction_failures += int(
                    rank(restriction) != beta1(parent)
                    or beta1(child) - rank(restriction) != actual
                )
    return {
        "graphs_and_births_checked": cases,
        "rank_jump_formula_failures": formula_failures,
        "cohomology_restriction_surjectivity_or_kernel_failures": restriction_failures,
        "maximum_rank_increment_seen": maximum_increment,
        "increment_histogram": increment_histogram,
    }


def refoliation_census():
    cases = 0
    final_rank_failures = 0
    additive_rank_failures = 0
    order_dependent_increment_splits = 0
    for n in range(1, 5):
        for base in all_graphs_on_fixed_vertices(n):
            attachments = tuple(
                tuple(vertex for vertex in range(n) if mask & (1 << vertex))
                for mask in range(1 << n)
            )
            for first, second in itertools.product(attachments, repeat=2):
                first_graph = add_vertex(base, first)
                first_then_second = add_vertex(first_graph, second)
                second_graph = add_vertex(base, second)
                second_then_first = add_vertex(second_graph, first)
                # Relabel the two spacelike newborns before comparing edges.
                swap = {**{vertex: vertex for vertex in range(n)}, n: n + 1, n + 1: n}
                swapped_edges = {
                    tuple(sorted((swap[left], swap[right])))
                    for left, right in second_then_first[1]
                }
                cases += 1
                final_rank_failures += int(
                    beta1(first_then_second) != beta1(second_then_first)
                    or set(first_then_second[1]) != swapped_edges
                )
                first_split = (
                    beta1(first_graph) - beta1(base),
                    beta1(first_then_second) - beta1(first_graph),
                )
                second_split = (
                    beta1(second_graph) - beta1(base),
                    beta1(second_then_first) - beta1(second_graph),
                )
                additive_rank_failures += int(
                    sum(first_split) != beta1(first_then_second) - beta1(base)
                    or sum(second_split) != beta1(second_then_first) - beta1(base)
                )
                order_dependent_increment_splits += int(first_split != second_split[::-1])
    return {
        "two_spacelike_birth_squares_checked": cases,
        "final_graph_or_rank_failures": final_rank_failures,
        "rank_additivity_failures": additive_rank_failures,
        "order_dependent_intermediate_increment_splits": order_dependent_increment_splits,
        "final_full_H1_ledger_is_order_independent": final_rank_failures == 0,
    }


def cover_audit(left, right):
    union = subgraph_union(left, right)
    overlap = subgraph_intersection(left, right)
    restriction_left = restriction_matrix(left, overlap)
    restriction_right = restriction_matrix(right, overlap)
    constraint = np.column_stack((
        restriction_left,
        -restriction_right % MOD,
    ))
    fiber_dimension = beta1(left) + beta1(right) - rank(constraint)
    global_to_left = restriction_matrix(union, left)
    global_to_right = restriction_matrix(union, right)
    global_to_pair = np.row_stack((global_to_left, global_to_right))
    compatibility_residual = max_abs(constraint @ global_to_pair % MOD)
    seam_dimension = (
        components(overlap) - components(left) - components(right)
        + components(union)
    )
    return {
        "beta_union": beta1(union),
        "fiber_dimension": fiber_dimension,
        "seam_dimension": seam_dimension,
        "global_to_pair_rank": rank(global_to_pair),
        "compatibility_residual": compatibility_residual,
    }


def overlap_census():
    subgraphs = tuple(all_subgraphs(4))
    cases = 0
    exact_sequence_failures = 0
    seam_zero_cases = 0
    seam_positive_cases = 0
    for left, right in itertools.product(subgraphs, repeat=2):
        audit = cover_audit(left, right)
        cases += 1
        seam_zero_cases += int(audit["seam_dimension"] == 0)
        seam_positive_cases += int(audit["seam_dimension"] > 0)
        exact_sequence_failures += int(
            audit["seam_dimension"] < 0
            or audit["beta_union"] != (
                audit["fiber_dimension"] + audit["seam_dimension"]
            )
            or audit["global_to_pair_rank"] != audit["fiber_dimension"]
            or audit["beta_union"] - audit["global_to_pair_rank"]
            != audit["seam_dimension"]
            or audit["compatibility_residual"] != 0
        )

    # C4 split into two paths with a disconnected two-vertex overlap.  Both
    # local H1 records are trivial, but the union has one seam cycle.
    left = graph((0, 1, 2), ((0, 1), (1, 2)))
    right = graph((0, 2, 3), ((0, 3), (2, 3)))
    disconnected_witness = cover_audit(left, right)

    # K(2,4), with two overlapping K(2,3) theta charts.
    full_edges = tuple((endpoint, middle) for endpoint in (0, 5)
                       for middle in (1, 2, 3, 4))
    first_edges = tuple((endpoint, middle) for endpoint in (0, 5)
                        for middle in (1, 2, 3))
    second_edges = tuple((endpoint, middle) for endpoint in (0, 5)
                         for middle in (2, 3, 4))
    first = graph((0, 1, 2, 3, 5), first_edges)
    second = graph((0, 2, 3, 4, 5), second_edges)
    k24 = cover_audit(first, second)
    k24["global_record_cardinality"] = MOD ** k24["beta_union"]
    k24["compatible_local_pair_cardinality"] = MOD ** k24["fiber_dimension"]

    return {
        "all_labeled_subgraphs_on_four_vertices": len(subgraphs),
        "ordered_two_subgraph_covers_checked": cases,
        "Mayer_Vietoris_exact_sequence_failures": exact_sequence_failures,
        "seam_zero_cases": seam_zero_cases,
        "positive_seam_cases": seam_positive_cases,
        "disconnected_overlap_C4_witness": disconnected_witness,
        "K24_overlapping_theta_control": k24,
    }


def invertible_matrices(dimension):
    for entries in itertools.product(range(MOD), repeat=dimension * dimension):
        matrix = np.asarray(entries, dtype=int).reshape(dimension, dimension)
        if rank(matrix) == dimension:
            yield matrix


def labels(dimension):
    return tuple(itertools.product(range(MOD), repeat=dimension))


def basis_and_quantum_audit():
    covariance_failures = 0
    matrix_counts = {}
    universally_fixed_counts = {}
    quantum = {}
    for dimension in range(1, 4):
        vectors = labels(dimension)
        matrices = tuple(invertible_matrices(dimension))
        matrix_counts[dimension] = len(matrices)
        universally_fixed = 0
        for vector in vectors:
            transformed_values = []
            array = np.asarray(vector, dtype=int)
            for matrix in matrices:
                transformed = tuple((matrix @ array % MOD).tolist())
                transformed_values.append(transformed)
                copied_before_change = (vector, vector)
                change_after_copy = tuple(
                    tuple((matrix @ np.asarray(entry, dtype=int) % MOD).tolist())
                    for entry in copied_before_change
                )
                change_before_copy = (transformed, transformed)
                covariance_failures += int(
                    change_after_copy != change_before_copy
                )
            universally_fixed += int(all(value == vector for value in transformed_values))
        universally_fixed_counts[dimension] = universally_fixed

        size = MOD ** dimension
        copy = np.zeros((size * size, size), dtype=complex)
        for index in range(size):
            copy[index * size + index, index] = 1
        coherent = np.ones((size, size), dtype=complex) / size
        copied = copy @ coherent @ copy.conj().T
        reduced = np.zeros_like(coherent)
        for left in range(size):
            for right in range(size):
                reduced[left, right] = sum(
                    copied[left * size + record, right * size + record]
                    for record in range(size)
                )
        fourier = np.asarray([
            [cmath.exp(2j * cmath.pi * sum(a * b for a, b in zip(left, right))
                       / MOD) / np.sqrt(size)
             for right in vectors]
            for left in vectors
        ], dtype=complex)
        before = fourier @ coherent @ fourier.conj().T
        after = fourier @ reduced @ fourier.conj().T
        quantum[dimension] = {
            "copy_isometry_residual": max_abs(copy.conj().T @ copy - np.eye(size)),
            "traced_copy_dephasing_residual": max_abs(reduced - np.eye(size) / size),
            "unpublished_Fourier_Haar_defect": max_abs(
                np.real(np.diag(before)) - 1 / size
            ),
            "published_Fourier_Haar_defect": max_abs(
                np.real(np.diag(after)) - 1 / size
            ),
        }
    return {
        "GL_matrix_counts": matrix_counts,
        "controlled_copy_basis_covariance_failures": covariance_failures,
        "vectors_fixed_by_every_basis_change": universally_fixed_counts,
        "quantum_copy_and_Fourier": quantum,
    }


def spectator_audit():
    core_dimension = 9
    spectator_dimension = 3
    effect_core = np.diag(np.linspace(0.1, 0.9, core_dimension))
    effect = np.kron(effect_core, np.eye(spectator_dimension))
    rng = np.random.default_rng(20260830)
    residual = 0.0
    for _ in range(32):
        vector = (rng.normal(size=core_dimension * spectator_dimension)
                  + 1j * rng.normal(size=core_dimension * spectator_dimension))
        vector /= np.linalg.norm(vector)
        density = np.outer(vector, vector.conj())
        tensor = density.reshape(
            core_dimension, spectator_dimension,
            core_dimension, spectator_dimension,
        )
        reduced = np.trace(tensor, axis1=1, axis2=3)
        residual = max(
            residual,
            abs(float(np.trace(effect @ density).real)
                - float(np.trace(effect_core @ reduced).real)),
        )
    # A single-vertex (hence connected and acyclic) intersection gives the
    # canonical wedge splitting H1(core vee spectator)=H1(core)+H1(spectator).
    core = graph((0, 1, 2, 3), ((0, 1), (1, 2), (2, 3), (0, 3)))
    spectator = graph((0, 4, 5), ((0, 4), (4, 5), (0, 5)))
    wedge = subgraph_union(core, spectator)
    return {
        "entangled_states_checked": 32,
        "core_probability_reduction_residual": residual,
        "wedge_core_beta": beta1(core),
        "wedge_spectator_beta": beta1(spectator),
        "wedge_union_beta": beta1(wedge),
        "wedge_rank_additivity": beta1(wedge) == beta1(core) + beta1(spectator),
    }


def main():
    chain = load("append_only_chain_complex_theorem_gate.json")
    theta = load("support_theta_closure_public_holonomy_lock_gate.json")
    births = birth_census()
    refoliation = refoliation_census()
    overlaps = overlap_census()
    basis_quantum = basis_and_quantum_audit()
    spectator = spectator_audit()

    tests = {
        "source_append_descent_and_theta_closure_certificates_pass": (
            chain["all_gates_pass"] and theta["all_tests_pass"]
        ),
        "one_vertex_birth_rank_jump_is_d_minus_attached_parent_components": (
            births["rank_jump_formula_failures"] == 0
        ),
        "restriction_to_the_parent_is_surjective_with_kernel_dimension_r": (
            births["cohomology_restriction_surjectivity_or_kernel_failures"] == 0
        ),
        "two_spacelike_births_have_one_final_graph_and_additive_total_rank": (
            refoliation["final_graph_or_rank_failures"] == 0
            and refoliation["rank_additivity_failures"] == 0
        ),
        "full_final_H1_not_a_named_per_birth_tensor_factor_is_refoliation_safe": (
            refoliation["final_full_H1_ledger_is_order_independent"]
        ),
        "Mayer_Vietoris_seam_sequence_holds_on_every_four_vertex_cover": (
            overlaps["Mayer_Vietoris_exact_sequence_failures"] == 0
            and overlaps["positive_seam_cases"] > 0
        ),
        "naive_local_H1_fiber_product_fails_on_disconnected_overlap": (
            overlaps["disconnected_overlap_C4_witness"] == {
                "beta_union": 1,
                "fiber_dimension": 0,
                "seam_dimension": 1,
                "global_to_pair_rank": 0,
                "compatibility_residual": 0.0,
            }
        ),
        "connected_K24_theta_overlap_has_zero_seam_and_27_records": (
            overlaps["K24_overlapping_theta_control"]["seam_dimension"] == 0
            and overlaps["K24_overlapping_theta_control"]["beta_union"] == 3
            and overlaps["K24_overlapping_theta_control"]["global_record_cardinality"] == 27
            and overlaps["K24_overlapping_theta_control"]["compatible_local_pair_cardinality"] == 27
        ),
        "controlled_copy_is_basis_covariant_but_no_nonzero_coordinate_is_canonical": (
            basis_quantum["controlled_copy_basis_covariance_failures"] == 0
            and all(count == 1 for count in
                    basis_quantum["vectors_fixed_by_every_basis_change"].values())
        ),
        "publication_dephases_and_the_conjugate_read_is_Haar_for_r_one_to_three": (
            all(
                row["copy_isometry_residual"] < TOL
                and row["traced_copy_dephasing_residual"] < TOL
                and row["unpublished_Fourier_Haar_defect"] > 0.5
                and row["published_Fourier_Haar_defect"] < TOL
                for row in basis_quantum["quantum_copy_and_Fourier"].values()
            )
        ),
        "connected_acyclic_attachment_splits_and_Bell_effect_is_spectator_local": (
            spectator["wedge_rank_additivity"]
            and spectator["core_probability_reduction_residual"] < TOL
        ),
    }

    decision = {
        "a_birth_with_rank_jump_r_adds_exactly_r_trits_of_extension_information": True,
        "those_r_trits_form_a_canonical_named_tensor_factor": False,
        "the_intrinsic_new_record_is_a_restriction_fiber_torsor": True,
        "copying_the_full_H1_class_is_basis_covariant_and_refoliation_safe": True,
        "ordinary_local_H1_records_are_a_cosheaf_on_every_cover": False,
        "the_missing_general_overlap_datum_is_the_Mayer_Vietoris_seam_space": True,
        "full_H1_or_a_derived_Cech_chain_ledger_globalizes": True,
        "connected_acyclic_spectators_are_Bell_local_under_factorized_reads": True,
        "the_universal_closure_copy_publication_law_is_derived_from_CST_dynamics": False,
        "the_form_and_minimum_capacity_of_any_such_law_are_now_classified": True,
    }

    payload = {
        "gate": "general public-holonomy ledger theorem",
        "verdict": (
            "For any one-vertex graph birth, the cycle-rank jump is r=d-s, "
            "where d is the number of new Hasse edges and s is the number of "
            "parent components they meet. Restriction H^1(child)->H^1(parent) is "
            "surjective and each fiber has 3^r points, so r trits of capacity are "
            "necessary and sufficient, but they are a torsor rather than a canonical "
            "named tensor factor. Copying the full intrinsic cohomology class is basis "
            "covariant and refoliation safe. The naive homology-cosheaf claim fails on "
            "disconnected overlaps: a Mayer-Vietoris seam space must be retained. Full "
            "H1, or equivalently a derived Cech/chain ledger including the seam datum, "
            "globalizes. The theorem fixes the form and capacity of a closure ledger; "
            "it still does not derive the law that publishes it."
        ),
        "scope": (
            "Algebraic theorem for finite graphs over a finite field, specialized to "
            "F3 records. Machine exhausts all one-vertex births through five parent "
            "vertices, all ordered two-subgraph covers on four vertices, all two-birth "
            "spacelike squares through four parent vertices, GL(r,3) through r=3, the "
            "K(2,4) control, and a connected acyclic spectator."
        ),
        "premortem": {
            "analytical_first": "rank jump and overlap behavior are exact graph-cohomology identities",
            "observable": "the invariant object is the H1 class/restriction fiber, not a chosen cycle coordinate",
            "smuggled_assumption": "publication remains explicitly conditional; only its possible form is classified",
            "algorithm_artifact": "all finite orders, basis changes, and labeled covers in the declared census are exhausted",
            "effect_size": "capacity is exactly 3^r and a missing seam loses exactly a factor 3^s",
            "simplest_alternative": "the naive homology cosheaf is rejected by the C4 two-path cover",
            "falsifier": "a birth violating r=d-s, nonsurjective restriction, failed copy covariance, or a cover violating the seam exact sequence",
        },
        "births": births,
        "refoliation": refoliation,
        "overlaps": overlaps,
        "basis_and_quantum": basis_quantum,
        "spectator": spectator,
        "tests": tests,
        "decision": decision,
        "all_tests_pass": all(tests.values()),
    }
    OUT.write_text(json.dumps(payload, indent=2), encoding="utf-8")
    print("=== general public-holonomy ledger theorem gate ===")
    print("births:", births["graphs_and_births_checked"], "failures:",
          births["rank_jump_formula_failures"],
          births["cohomology_restriction_surjectivity_or_kernel_failures"])
    print("refoliation squares:", refoliation["two_spacelike_birth_squares_checked"],
          "failures:", refoliation["final_graph_or_rank_failures"],
          refoliation["rank_additivity_failures"])
    print("covers:", overlaps["ordered_two_subgraph_covers_checked"],
          "seam-positive:", overlaps["positive_seam_cases"],
          "failures:", overlaps["Mayer_Vietoris_exact_sequence_failures"])
    print("C4 witness:", overlaps["disconnected_overlap_C4_witness"])
    print("K24:", overlaps["K24_overlapping_theta_control"])
    print("decision:", decision)
    print("all tests pass:", payload["all_tests_pass"])
    print("saved", OUT)


if __name__ == "__main__":
    main()
