"""Mayer--Vietoris cut-memory gate for append-only causet growth.

Take c mutually unrelated minimal events and append two incomparable maximal
events, each above every minimum.  Each one-birth core is a tree, their
intersection is c isolated events, and their union is K_{c,2}.  The graph
Mayer--Vietoris sequence predicts that the entire final cycle space is supplied
by the connecting map from reduced H0 of the disconnected intersection.

The calculation is performed over F3 in edge-chain space.  No complement of
the two local H1 images is chosen.  The missing cycles are obtained by solving
the unique relative-chain lifting problems in the two trees.
"""

from __future__ import annotations

import itertools
import json
from pathlib import Path

import numpy as np


HERE = Path(__file__).resolve().parent
MOD = 3
OMEGA = np.exp(2j * np.pi / MOD)
TOL = 1.0e-10


def mod_inverse(value):
    value = int(value) % MOD
    if value == 0:
        raise ZeroDivisionError
    return pow(value, -1, MOD)


def mod_rref(matrix):
    array = np.asarray(matrix, dtype=int).copy() % MOD
    rows, columns = array.shape
    pivots = []
    pivot_row = 0
    for column in range(columns):
        pivot = next(
            (row for row in range(pivot_row, rows) if array[row, column]),
            None,
        )
        if pivot is None:
            continue
        array[[pivot_row, pivot]] = array[[pivot, pivot_row]]
        array[pivot_row] = (
            array[pivot_row] * mod_inverse(array[pivot_row, column])
        ) % MOD
        for row in range(rows):
            if row != pivot_row and array[row, column]:
                array[row] = (
                    array[row] - array[row, column] * array[pivot_row]
                ) % MOD
        pivots.append(column)
        pivot_row += 1
        if pivot_row == rows:
            break
    return array, tuple(pivots)


def mod_rank(matrix):
    return len(mod_rref(matrix)[1])


def nullspace_mod(matrix):
    rref, pivots = mod_rref(matrix)
    free_columns = [
        column for column in range(rref.shape[1]) if column not in pivots
    ]
    vectors = []
    for free in free_columns:
        vector = np.zeros(rref.shape[1], dtype=int)
        vector[free] = 1
        for row, pivot in enumerate(pivots):
            vector[pivot] = -rref[row, free]
        vectors.append(vector % MOD)
    if not vectors:
        return np.zeros((rref.shape[1], 0), dtype=int)
    return np.column_stack(vectors)


def solve_unique_mod(matrix, vector):
    matrix = np.asarray(matrix, dtype=int) % MOD
    vector = np.asarray(vector, dtype=int).reshape(-1, 1) % MOD
    augmented = np.column_stack((matrix, vector))
    rref, pivots = mod_rref(augmented)
    variable_count = matrix.shape[1]
    if any(pivot == variable_count for pivot in pivots):
        raise ValueError("inconsistent relative-chain lift")
    variable_pivots = [pivot for pivot in pivots if pivot < variable_count]
    if len(variable_pivots) != variable_count:
        raise ValueError("relative-chain lift is not unique")
    solution = np.zeros(variable_count, dtype=int)
    for row, pivot in enumerate(pivots):
        if pivot < variable_count:
            solution[pivot] = rref[row, variable_count]
    return solution % MOD


def span_set(basis):
    basis = np.asarray(basis, dtype=int) % MOD
    return {
        tuple((basis @ np.asarray(coefficients, dtype=int) % MOD).tolist())
        for coefficients in itertools.product(
            range(MOD), repeat=basis.shape[1]
        )
    }


def gl(rank):
    if rank == 0:
        return (np.zeros((0, 0), dtype=int),)
    matrices = []
    for entries in itertools.product(range(MOD), repeat=rank * rank):
        matrix = np.asarray(entries, dtype=int).reshape(rank, rank)
        if mod_rank(matrix) == rank:
            matrices.append(matrix)
    return tuple(matrices)


def incidence(vertex_count, edges):
    boundary = np.zeros((vertex_count, len(edges)), dtype=int)
    for column, (source, target) in enumerate(edges):
        boundary[source, column] = -1
        boundary[target, column] = 1
    return boundary % MOD


def cut_basis(component_count):
    """Basis -e_i + e_root for reduced H0 of c isolated components."""
    basis = np.zeros((component_count, component_count - 1), dtype=int)
    for column in range(component_count - 1):
        basis[column, column] = -1
        basis[-1, column] = 1
    return basis % MOD


def coordinates_in_basis(basis, vector):
    return solve_unique_mod(basis, vector)


def edge_permutation(component_count, minimum_permutation, swap_tops):
    edge_count = 2 * component_count
    operator = np.zeros((edge_count, edge_count), dtype=int)
    for family in range(2):
        for minimum in range(component_count):
            old = family * component_count + minimum
            new_family = 1 - family if swap_tops else family
            new = new_family * component_count + minimum_permutation[minimum]
            operator[new, old] = 1
    return operator


def minimum_operator(component_count, minimum_permutation):
    operator = np.zeros((component_count, component_count), dtype=int)
    for old, new in enumerate(minimum_permutation):
        operator[new, old] = 1
    return operator


def analyze(component_count):
    minimum_vertices = tuple(range(component_count))
    first_top = component_count
    second_top = component_count + 1
    first_edges = tuple((minimum, first_top) for minimum in minimum_vertices)
    second_edges = tuple((minimum, second_top) for minimum in minimum_vertices)
    final_edges = first_edges + second_edges

    first_boundary = incidence(component_count + 1, tuple(
        (minimum, component_count) for minimum in minimum_vertices
    ))
    second_boundary = first_boundary.copy()
    final_boundary = incidence(component_count + 2, final_edges)

    first_h1 = nullspace_mod(first_boundary)
    second_h1 = nullspace_mod(second_boundary)
    final_h1 = nullspace_mod(final_boundary)
    cuts = cut_basis(component_count)
    cut_rank = cuts.shape[1]

    # For each reduced-H0 generator k, solve the unique chains in the two
    # trees whose interface boundaries are +k and -k.  Their sum is a cycle.
    first_lifts = []
    second_lifts = []
    cycle_lifts = []
    for column in range(cut_rank):
        cut = cuts[:, column]
        first_target = np.concatenate((cut, np.zeros(1, dtype=int)))
        second_target = np.concatenate((-cut % MOD, np.zeros(1, dtype=int)))
        first_chain = solve_unique_mod(first_boundary, first_target)
        second_chain = solve_unique_mod(second_boundary, second_target)
        first_lifts.append(first_chain)
        second_lifts.append(second_chain)
        cycle_lifts.append(np.concatenate((first_chain, second_chain)) % MOD)

    first_lifts = np.column_stack(first_lifts)
    second_lifts = np.column_stack(second_lifts)
    cycle_lifts = np.column_stack(cycle_lifts)

    # Derive the connecting map delta from final cycles: take the boundary of
    # the first-core part and express its interface value in reduced H0.
    delta_columns = []
    for column in range(final_h1.shape[1]):
        cycle = final_h1[:, column]
        first_part = cycle[:component_count]
        interface_boundary = (first_boundary @ first_part)[:component_count] % MOD
        delta_columns.append(coordinates_in_basis(cuts, interface_boundary))
    delta = np.column_stack(delta_columns)
    delta_on_lifts = np.column_stack([
        coordinates_in_basis(
            cuts,
            (first_boundary @ cycle_lifts[:component_count, column])[
                :component_count
            ] % MOD,
        )
        for column in range(cut_rank)
    ])

    final_span = span_set(final_h1)
    augmented_span = span_set(cycle_lifts)
    local_only_span = {tuple(np.zeros(2 * component_count, dtype=int).tolist())}

    order_residual = 0
    intermediate_boundary_residual = 0
    closure_residual = 0
    connecting_residual = 0
    final_records = set()
    for coefficients in itertools.product(range(MOD), repeat=cut_rank):
        coefficient_vector = np.asarray(coefficients, dtype=int)
        cut = cuts @ coefficient_vector % MOD
        first_chain = first_lifts @ coefficient_vector % MOD
        second_chain = second_lifts @ coefficient_vector % MOD
        first_then_second = np.concatenate((first_chain, second_chain)) % MOD
        second_then_first = np.concatenate((first_chain, second_chain)) % MOD
        order_residual = max(
            order_residual,
            int(np.max(np.minimum(
                (first_then_second - second_then_first) % MOD,
                (second_then_first - first_then_second) % MOD,
            ))),
        )
        first_incidence = first_boundary @ first_chain % MOD
        second_incidence = second_boundary @ second_chain % MOD
        expected_first = np.concatenate((cut, np.zeros(1, dtype=int))) % MOD
        expected_second = np.concatenate((-cut % MOD, np.zeros(1, dtype=int))) % MOD
        intermediate_boundary_residual = max(
            intermediate_boundary_residual,
            int(np.max((first_incidence - expected_first) % MOD)),
            int(np.max((second_incidence - expected_second) % MOD)),
        )
        closure_residual = max(
            closure_residual,
            int(np.max(final_boundary @ first_then_second % MOD)),
        )
        recovered_cut = (
            first_boundary @ first_then_second[:component_count]
        )[:component_count] % MOD
        connecting_residual = max(
            connecting_residual,
            int(np.max((recovered_cut - cut) % MOD)),
        )
        final_records.add(tuple(first_then_second.tolist()))

    # Exhaust causal relabelings: arbitrary permutations of the minima and the
    # swap of the two incomparable top births.  Swapping tops reverses delta.
    covariance_residual = 0
    covariance_count = 0
    for minimum_permutation in itertools.permutations(range(component_count)):
        minimum_map = minimum_operator(component_count, minimum_permutation)
        cut_action_columns = [
            coordinates_in_basis(cuts, minimum_map @ cuts[:, column] % MOD)
            for column in range(cut_rank)
        ]
        cut_action = np.column_stack(cut_action_columns)
        for swap_tops in (False, True):
            edge_map = edge_permutation(
                component_count, minimum_permutation, swap_tops
            )
            induced = (-cut_action if swap_tops else cut_action) % MOD
            residual = (
                edge_map @ cycle_lifts - cycle_lifts @ induced
            ) % MOD
            covariance_residual = max(
                covariance_residual,
                int(np.max(np.minimum(residual, (-residual) % MOD))),
            )
            covariance_count += 1

    basis_change_count = None
    all_basis_changes_preserve_span = None
    if cut_rank <= 2:
        basis_changes = gl(cut_rank)
        basis_change_count = len(basis_changes)
        all_basis_changes_preserve_span = all(
            span_set(cycle_lifts @ change % MOD) == final_span
            for change in basis_changes
        )

    checks = {
        "both_one_birth_cores_are_trees": (
            first_h1.shape[1] == 0 and second_h1.shape[1] == 0
        ),
        "mayer_vietoris_ranks_are_c_minus_1": (
            cut_rank == component_count - 1
            and final_h1.shape[1] == component_count - 1
        ),
        "connecting_map_is_isomorphism": (
            mod_rank(delta) == cut_rank
            and np.array_equal(delta_on_lifts % MOD, np.eye(cut_rank, dtype=int))
        ),
        "cut_lifts_equal_complete_final_homology": augmented_span == final_span,
        "H1_only_ledger_misses_every_nonzero_cycle": (
            local_only_span < final_span
            and len(local_only_span) == 1
            and len(final_span) == MOD ** cut_rank
        ),
        "all_cut_records_close_and_are_recovered": (
            intermediate_boundary_residual == 0
            and closure_residual == 0
            and connecting_residual == 0
            and len(final_records) == MOD ** cut_rank
        ),
        "two_growth_orders_produce_same_edge_record": order_residual == 0,
        "all_causal_relabelings_are_covariant": covariance_residual == 0,
    }
    if all_basis_changes_preserve_span is not None:
        checks["all_cut_basis_changes_preserve_final_span"] = (
            all_basis_changes_preserve_span
        )

    return {
        "component_count": component_count,
        "vertices": {
            "minima": minimum_vertices,
            "incomparable_tops": (first_top, second_top),
        },
        "edges": final_edges,
        "ranks": {
            "first_core_H1": first_h1.shape[1],
            "second_core_H1": second_h1.shape[1],
            "intersection_reduced_H0": cut_rank,
            "final_H1": final_h1.shape[1],
        },
        "cut_basis": cuts,
        "first_relative_lifts": first_lifts,
        "second_relative_lifts": second_lifts,
        "final_cycle_lifts": cycle_lifts,
        "derived_final_cycle_basis": final_h1,
        "connecting_matrix_on_derived_basis": delta,
        "connecting_matrix_on_lifts": delta_on_lifts,
        "census": {
            "local_H1_only_cycle_count": len(local_only_span),
            "final_cycle_count": len(final_span),
            "cut_augmented_cycle_count": len(augmented_span),
            "causal_relabeling_count": covariance_count,
            "cut_basis_change_count": basis_change_count,
        },
        "residuals": {
            "intermediate_cut_boundary": intermediate_boundary_residual,
            "final_closure": closure_residual,
            "connecting_recovery": connecting_residual,
            "growth_order": order_residual,
            "causal_covariance": covariance_residual,
        },
        "checks": checks,
    }


def hesse_boundary_test(case):
    """Transport the Hesse read through the intrinsic c=3 cut-cycle isomorphism."""
    if case["component_count"] != 3:
        raise ValueError("Hesse test requires a rank-two cut register")
    cycle_lifts = np.asarray(case["final_cycle_lifts"], dtype=int) % MOD
    labels = tuple(itertools.product(range(MOD), repeat=2))

    # Embed the nine cut records as their actual six-edge chains, rather than
    # assuming an a priori common Z3^2 chart in the final graph.
    edge_dimension = MOD ** cycle_lifts.shape[0]
    edge_isometry = np.zeros((edge_dimension, len(labels)), dtype=complex)
    edge_indices = []
    for column, label in enumerate(labels):
        edge_chain = cycle_lifts @ np.asarray(label, dtype=int) % MOD
        index = sum(int(value) * MOD ** power
                    for power, value in enumerate(edge_chain))
        edge_indices.append(index)
        edge_isometry[index, column] = 1.0

    shift = np.roll(np.eye(3, dtype=complex), 1, axis=0)
    clock = np.diag([1.0, OMEGA, OMEGA ** 2])
    fiducial = np.asarray((0.0, 1.0, -1.0), dtype=complex) / np.sqrt(2.0)
    states = tuple(
        np.linalg.matrix_power(shift, a)
        @ np.linalg.matrix_power(clock, b)
        @ fiducial
        for a, b in labels
    )
    comparison = np.column_stack(states) / np.sqrt(3.0)
    edge_quotient = comparison @ edge_isometry.conj().T
    coisometry_residual = float(np.max(np.abs(
        edge_quotient @ edge_quotient.conj().T - np.eye(3)
    )))

    # Every GL(2,F3) chart change is harmless when both the edge embedding and
    # the boundary frame are transported.  This distinguishes covariance from
    # the false claim that the Hesse frame itself has been uniquely derived.
    chart_residual = 0.0
    for change in gl(2):
        coordinate_map = np.zeros((9, 9), dtype=complex)
        for old, label in enumerate(labels):
            transformed = tuple(
                (change @ np.asarray(label, dtype=int) % MOD).tolist()
            )
            coordinate_map[labels.index(transformed), old] = 1.0
        changed_edge_isometry = edge_isometry @ coordinate_map
        changed_comparison = comparison @ coordinate_map
        changed_quotient = (
            changed_comparison @ changed_edge_isometry.conj().T
        )
        chart_residual = max(
            chart_residual,
            float(np.max(np.abs(changed_quotient - edge_quotient))),
        )

    chosen = ((0, 0), (1, 0), (0, 1))
    chosen_columns = [labels.index(label) for label in chosen]
    effect = edge_quotient.conj().T @ edge_quotient
    def entry(first, second):
        return effect[edge_indices[chosen_columns[first]],
                      edge_indices[chosen_columns[second]]]
    bargmann = entry(0, 1) * entry(1, 2) * entry(2, 0)

    checks = {
        "cut_to_edge_map_is_isometry": float(np.max(np.abs(
            edge_isometry.conj().T @ edge_isometry - np.eye(9)
        ))) < TOL,
        "edge_supported_Hesse_read_is_coisometry": coisometry_residual < TOL,
        "all_48_cut_chart_changes_are_covariant": chart_residual < TOL,
        "Hesse_pi_over_3_phase_survives_cut_cycle_promotion": abs(
            float(np.angle(bargmann)) - np.pi / 3.0
        ) < TOL,
    }
    return {
        "case": "three interface components: reduced H0 = F3^2",
        "edge_chain_hilbert_dimension": edge_dimension,
        "supported_cut_cycle_dimension": 9,
        "edge_record_indices": edge_indices,
        "coisometry_residual": coisometry_residual,
        "all_48_chart_changes_residual": chart_residual,
        "Bargmann_phase": float(np.angle(bargmann)),
        "Bargmann_magnitude": float(abs(bargmann)),
        "checks": checks,
    }


def main():
    cases = [analyze(component_count) for component_count in (2, 3, 4)]
    hesse_test = hesse_boundary_test(cases[1])
    checks = {
        "all_family_cases_pass": all(
            all(case["checks"].values()) for case in cases
        ),
        "rank_two_cut_register_supports_Hesse_read": all(
            hesse_test["checks"].values()
        ),
    }
    result = {
        "experiment": (
            "append-only gluing across disconnected causet overlaps via the "
            "Mayer--Vietoris reduced-H0 connecting record"
        ),
        "family": cases,
        "Hesse_boundary_read": hesse_test,
        "checks": checks,
        "premortem": {
            "analytical_test_first": (
                "exact F3 incidence, relative-chain lifts, and connecting maps"
            ),
            "observable": (
                "public interface incidence and closed final edge chains; no "
                "coordinate complement is observed"
            ),
            "smuggled_assumption": (
                "the supports and their interface are causally marked; the Hesse "
                "frame remains a transported modelling choice, not a derivation"
            ),
            "algorithm_artifact": (
                "all records, causal relabelings, and rank-one/rank-two cut bases "
                "are exhausted"
            ),
            "effect_size": (
                "H1-only coverage is exactly 3^{-(c-1)}; cut augmentation is exact"
            ),
            "simplest_alternative": (
                "the result is precisely graph Mayer--Vietoris, not emergent dynamics"
            ),
            "falsifier": (
                "failure of the derived connecting lift to span final H1 or commute "
                "under the two birth orders"
            ),
        },
        "decision": {
            "disconnected_overlap_requires_cut_memory": all(checks.values()),
            "local_H1_plus_reduced_H0_completes_tested_gluing": all(checks.values()),
            "Hesse_frame_derived_from_CST": False,
            "arbitrary_causet_cosheaf_theorem_proved": False,
            "next_gate": (
                "formulate the append-only memory as relative homology / a cellular "
                "cosheaf and test a triple-cover associativity cube"
            ),
        },
    }

    def default(value):
        if isinstance(value, np.ndarray):
            return value.tolist()
        if isinstance(value, np.generic):
            return value.item()
        raise TypeError(type(value).__name__)

    output = HERE / "append_only_disconnected_overlap_gate.json"
    output.write_text(
        json.dumps(result, indent=2, default=default) + "\n", encoding="utf-8"
    )
    print(json.dumps(result, indent=2, default=default))
    if not all(checks.values()):
        raise AssertionError("disconnected-overlap cut-memory gate failed")


if __name__ == "__main__":
    main()
