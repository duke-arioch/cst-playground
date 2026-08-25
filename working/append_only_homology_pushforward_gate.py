"""Functorial append-only homology on the mixed full/partial-top diamond.

The diamond has intermediate H1 ranks 2 and 1 and final rank 3.  Rather than
choosing coordinate complements, this gate embeds each intermediate cycle
space into the final edge-chain space by zero extension.  It tests whether the
two images form an intrinsic direct sum, whether both birth orders give the
same final record, and whether the rank-two full-top summand supports the Hesse
boundary quotient with the partial-top summand as a spectator.
"""

from __future__ import annotations

import itertools
import json
import sys
from pathlib import Path

import numpy as np


HERE = Path(__file__).resolve().parent
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))

import hesse_geometry_comparison_gate as hesse  # noqa: E402
import mixed_partial_top_diamond as mixed  # noqa: E402


MOD = 3
TOL = 1.0e-10


def max_abs_mod(matrix):
    values = np.asarray(matrix, dtype=int) % MOD
    return int(np.max(np.minimum(values, MOD - values))) if values.size else 0


def mod_inverse(value):
    value %= MOD
    if value == 0:
        raise ZeroDivisionError
    return pow(int(value), -1, MOD)


def mod_rref(matrix):
    a = np.asarray(matrix, dtype=int).copy() % MOD
    rows, columns = a.shape
    pivots = []
    pivot_row = 0
    for column in range(columns):
        pivot = next((row for row in range(pivot_row, rows)
                      if a[row, column] % MOD), None)
        if pivot is None:
            continue
        a[[pivot_row, pivot]] = a[[pivot, pivot_row]]
        a[pivot_row] = (a[pivot_row] * mod_inverse(a[pivot_row, column])) % MOD
        for row in range(rows):
            if row != pivot_row and a[row, column] % MOD:
                a[row] = (a[row] - a[row, column] * a[pivot_row]) % MOD
        pivots.append(column)
        pivot_row += 1
        if pivot_row == rows:
            break
    return a, tuple(pivots)


def mod_rank(matrix):
    return len(mod_rref(matrix)[1])


def nullspace_mod(matrix):
    rref, pivots = mod_rref(matrix)
    column_count = rref.shape[1]
    free = [column for column in range(column_count) if column not in pivots]
    basis = []
    for free_column in free:
        vector = np.zeros(column_count, dtype=int)
        vector[free_column] = 1
        for row, pivot in enumerate(pivots):
            vector[pivot] = -rref[row, free_column]
        basis.append(vector % MOD)
    return np.column_stack(basis) if basis else np.zeros((column_count, 0), dtype=int)


def span_set(basis):
    return {
        tuple((basis @ np.asarray(coefficients, dtype=int) % MOD).tolist())
        for coefficients in itertools.product(range(MOD), repeat=basis.shape[1])
    }


def gl2():
    matrices = []
    for entries in itertools.product(range(MOD), repeat=4):
        matrix = np.asarray(entries, dtype=int).reshape(2, 2)
        if mod_rank(matrix) == 2:
            matrices.append(matrix)
    return tuple(matrices)


def permutation_matrix(mapping):
    operator = np.zeros((len(mapping), len(mapping)), dtype=complex)
    operator[mapping, np.arange(len(mapping))] = 1.0
    return operator


def main():
    incidence = mixed.oriented_incidence()
    final_basis_display = mixed.cycle_basis()

    full_edges = (0, 1, 2, 3, 4, 5)
    partial_edges = (0, 1, 2, 6, 7)
    base_edges = (0, 1, 2)
    full_vertices = (0, 1, 2, 3, 4)
    partial_vertices = (0, 1, 2, 3, 5)
    base_vertices = (0, 1, 2, 3)

    full_incidence = incidence[np.ix_(full_vertices, full_edges)]
    partial_incidence = incidence[np.ix_(partial_vertices, partial_edges)]
    base_incidence = incidence[np.ix_(base_vertices, base_edges)]
    full_local_basis = nullspace_mod(full_incidence)
    partial_local_basis = nullspace_mod(partial_incidence)
    final_derived_basis = nullspace_mod(incidence)

    full_embedding = np.zeros((8, len(full_edges)), dtype=int)
    full_embedding[list(full_edges), np.arange(len(full_edges))] = 1
    partial_embedding = np.zeros((8, len(partial_edges)), dtype=int)
    partial_embedding[list(partial_edges), np.arange(len(partial_edges))] = 1
    full_pushforward = full_embedding @ full_local_basis % MOD
    partial_pushforward = partial_embedding @ partial_local_basis % MOD
    combined_pushforward = np.column_stack((full_pushforward, partial_pushforward)) % MOD

    final_rank = final_derived_basis.shape[1]
    full_rank = full_local_basis.shape[1]
    partial_rank = partial_local_basis.shape[1]
    intersection_dimension = (
        full_rank + partial_rank - mod_rank(combined_pushforward)
    )
    combined_span = span_set(combined_pushforward)
    final_span = span_set(final_derived_basis)

    # Both orderings produce the same edge-chain map after the canonical swap
    # from (partial,full) record coordinates to (full,partial).
    reverse_pushforward = np.column_stack((partial_pushforward, full_pushforward)) % MOD
    reverse_to_canonical = np.zeros((3, 3), dtype=int)
    # reverse coordinates are (v,u0,u1); canonical coordinates are (u0,u1,v).
    # Applied to canonical (u0,u1,v), this produces reverse (v,u0,u1).
    reverse_to_canonical[0, 2] = 1
    reverse_to_canonical[1, 0] = 1
    reverse_to_canonical[2, 1] = 1
    path_map_residual = max_abs_mod(
        combined_pushforward - reverse_pushforward @ reverse_to_canonical
    )

    enumeration_residual = 0
    final_records = set()
    for u0, u1, v in itertools.product(range(MOD), repeat=3):
        canonical = combined_pushforward @ np.asarray((u0, u1, v)) % MOD
        reverse = reverse_pushforward @ np.asarray((v, u0, u1)) % MOD
        enumeration_residual = max(
            enumeration_residual, max_abs_mod(canonical - reverse)
        )
        final_records.add(tuple(canonical.tolist()))

    # Exhaust every local basis change.  The embedded subspaces and their direct
    # sum in final edge space cannot change.
    basis_rows = []
    base_combined_span = combined_span
    for full_change in gl2():
        for partial_scale in (1, 2):
            changed_full = full_pushforward @ full_change % MOD
            changed_partial = partial_pushforward * partial_scale % MOD
            changed_combined = np.column_stack((changed_full, changed_partial)) % MOD
            basis_rows.append({
                "full_change": full_change.tolist(),
                "partial_scale": partial_scale,
                "rank": mod_rank(changed_combined),
                "same_final_span": span_set(changed_combined) == base_combined_span,
            })

    # The causal automorphism m0<->m1 acts block-diagonally on the intrinsic
    # full and partial summands: it never mixes the Hesse core with its spectator.
    edge_swap = mixed.edge_swap_operator()
    displayed_action = mixed.induced_cycle_action(final_basis_display)
    off_block_residual = max_abs_mod(
        np.asarray((displayed_action[0, 2], displayed_action[1, 2],
                    displayed_action[2, 0], displayed_action[2, 1]))
    )
    automorphism_edge_residual = max_abs_mod(
        edge_swap @ final_basis_display
        - final_basis_display @ displayed_action
    )

    # Record-Hilbert factorization and boundary Hesse read.  The intrinsic
    # direct sum gives l2(H1_final) = l2(F3^2) tensor l2(F3).
    labels2, states, _shift, _clock = hesse.hesse_states()
    comparison = np.column_stack(states) / np.sqrt(3.0)
    boundary_quotient = np.kron(comparison, np.eye(3, dtype=complex))
    boundary_coisometry_numeric = float(np.max(np.abs(
        boundary_quotient @ boundary_quotient.conj().T - np.eye(9)
    )))

    canonical_labels = tuple(itertools.product(range(MOD), repeat=3))
    reverse_labels = tuple(
        (v, u0, u1)
        for v in range(MOD) for u0 in range(MOD) for u1 in range(MOD)
    )
    canonical_index = {label: index for index, label in enumerate(canonical_labels)}
    reverse_to_canonical_mapping = [
        canonical_index[(label[1], label[2], label[0])]
        for label in reverse_labels
    ]
    record_swap = permutation_matrix(reverse_to_canonical_mapping)
    # Both path Hilbert spaces are merely differently ordered tensor factors.
    record_swap_unitarity = float(np.max(np.abs(
        record_swap.conj().T @ record_swap - np.eye(27)
    )))
    reverse_boundary_quotient = np.kron(np.eye(3, dtype=complex), comparison)
    output_swap_mapping = [
        boundary * 3 + partial
        for partial in range(3) for boundary in range(3)
    ]
    output_swap = permutation_matrix(output_swap_mapping)
    quotient_order_residual = float(np.max(np.abs(
        boundary_quotient @ record_swap
        - output_swap @ reverse_boundary_quotient
    )))

    label_index2 = {label: index for index, label in enumerate(labels2)}
    chosen = ((0, 0), (1, 0), (0, 1))
    columns = [3 * label_index2[label] for label in chosen]  # partial spectator v=0
    effect_entries = lambda i, j: np.vdot(
        boundary_quotient[:, columns[i]], boundary_quotient[:, columns[j]]
    )
    bargmann = (
        effect_entries(0, 1) * effect_entries(1, 2) * effect_entries(2, 0)
    )

    checks = {
        "cycle_ranks_are_2_1_3": (full_rank, partial_rank, final_rank) == (2, 1, 3),
        "base_overlap_is_connected_and_acyclic": (
            len(base_edges) - mod_rank(base_incidence) == 0
            and mod_rank(base_incidence) == len(base_vertices) - 1
        ),
        "intermediate_homologies_embed_as_direct_sum": (
            intersection_dimension == 0 and mod_rank(combined_pushforward) == final_rank
        ),
        "direct_sum_equals_final_homology": combined_span == final_span,
        "all_27_final_cycles_have_unique_local_decomposition": (
            len(final_records) == 27 and enumeration_residual == 0
        ),
        "two_growth_orders_have_same_edge_chain_map": path_map_residual == 0,
        "all_96_local_basis_changes_preserve_pushout": (
            len(basis_rows) == 96
            and all(row["rank"] == 3 and row["same_final_span"] for row in basis_rows)
        ),
        "causal_automorphism_preserves_summands": (
            off_block_residual == 0 and automorphism_edge_residual == 0
        ),
        "boundary_Hesse_times_spectator_is_coisometry": boundary_coisometry_numeric < TOL,
        "record_factor_swap_is_unitary": record_swap_unitarity < TOL,
        "boundary_read_is_order_independent": quotient_order_residual < TOL,
        "Hesse_phase_survives_intrinsic_full_top_summand": abs(
            float(np.angle(bargmann)) - np.pi / 3.0
        ) < TOL,
    }

    result = {
        "experiment": "incidence-derived homology pushforward on mixed-top growth diamond",
        "geometry": {
            "full_edge_set": full_edges,
            "partial_edge_set": partial_edges,
            "intersection_edge_set": base_edges,
            "cycle_ranks": {"full": full_rank, "partial": partial_rank, "final": final_rank},
            "intersection_cycle_rank": len(base_edges) - mod_rank(base_incidence),
            "intersection_connected": mod_rank(base_incidence) == len(base_vertices) - 1,
        },
        "pushforward": {
            "full_local_basis": full_local_basis,
            "partial_local_basis": partial_local_basis,
            "full_edge_embedding": full_pushforward,
            "partial_edge_embedding": partial_pushforward,
            "combined_rank": mod_rank(combined_pushforward),
            "intersection_dimension": intersection_dimension,
            "final_cycle_count": len(final_records),
            "path_edge_map_residual": path_map_residual,
            "enumerated_record_residual": enumeration_residual,
        },
        "basis_and_covariance": {
            "local_basis_change_count": len(basis_rows),
            "all_basis_changes_preserve_final_span": all(
                row["same_final_span"] for row in basis_rows
            ),
            "causal_cycle_action": displayed_action,
            "summand_mixing_residual": off_block_residual,
            "edge_action_residual": automorphism_edge_residual,
        },
        "boundary_read": {
            "record_factorization": "l2(F3^2 full cycles) tensor l2(F3 partial cycle)",
            "quotient": "R_Hesse tensor I3",
            "coisometry_residual": boundary_coisometry_numeric,
            "record_swap_unitarity_residual": record_swap_unitarity,
            "growth_order_residual": quotient_order_residual,
            "Bargmann_phase": float(np.angle(bargmann)),
            "Bargmann_magnitude": float(abs(bargmann)),
        },
        "checks": checks,
        "premortem": {
            "analytical_test_first": "exact F3 incidence and nullspace calculation",
            "observable": (
                "cycle differences in a fixed public-incidence sector, represented "
                "as final edge chains before any coordinates are chosen"
            ),
            "smuggled_assumption": (
                "the full and partial supports are marked by their causal attachment; "
                "no arbitrary complement is chosen"
            ),
            "algorithm_artifact": "all 27 cycles and all 96 local basis changes are exhausted",
            "effect_size": "exact direct sum and exact pi/3 boundary phase",
            "simplest_alternative": (
                "the success follows from a connected acyclic overlap via the graph "
                "Mayer--Vietoris sequence"
            ),
            "falsifier": (
                "a disconnected support overlap creates an H0 connecting term not "
                "stored by the two local H1 records"
            ),
        },
        "decision": {
            "common_chart_assumption_removed_on_this_diamond": all(checks.values()),
            "append_only_homology_is_functorial_on_tested_overlap": all(checks.values()),
            "general_arbitrary_causet_functor_proved": False,
            "next_gate": (
                "repeat on the smallest disconnected-overlap diamond and test whether "
                "a relative H0/cut-flux record supplies the missing Mayer--Vietoris cycle"
            ),
        },
    }
    output = HERE / "append_only_homology_pushforward_gate.json"

    def default(value):
        if isinstance(value, np.ndarray):
            return value.tolist()
        if isinstance(value, np.generic):
            return value.item()
        raise TypeError(type(value).__name__)

    output.write_text(json.dumps(result, indent=2, default=default) + "\n", encoding="utf-8")
    print(json.dumps(result, indent=2, default=default))
    if not all(checks.values()):
        raise AssertionError("append-only homology pushforward gate failed")


if __name__ == "__main__":
    main()
