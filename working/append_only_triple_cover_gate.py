"""Triple-cover associativity gate for append-only causal memory.

Three incomparable maximal events are appended above (possibly different)
subsets of a common antichain.  Each one-top support is a star tree.  Durable
records are kept at chain level together with their public boundary on the
antichain.  The closed final sector is the kernel of the sum of those boundary
maps.

The gate compares that zero-sum relative-boundary ledger with final H1, tests
all birth orders and binary parenthesizations, and audits the Cech redundancy
of using independent pairwise cut registers.  All arithmetic is over F3.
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

from append_only_disconnected_overlap_gate import (  # noqa: E402
    MOD,
    cut_basis,
    incidence,
    mod_rank,
    nullspace_mod,
    solve_unique_mod,
    span_set,
)


def embed_columns(row_count, row_indices):
    operator = np.zeros((row_count, len(row_indices)), dtype=int)
    operator[list(row_indices), np.arange(len(row_indices))] = 1
    return operator


def star_data(minimum_count, support, top_index, edge_offset, edge_count):
    support = tuple(support)
    local_edges = tuple((local, len(support)) for local in range(len(support)))
    local_boundary = incidence(len(support) + 1, local_edges)
    local_cuts = cut_basis(len(support))
    local_lifts = []
    for column in range(local_cuts.shape[1]):
        target = np.concatenate((local_cuts[:, column], np.zeros(1, dtype=int)))
        local_lifts.append(solve_unique_mod(local_boundary, target))
    local_lifts = np.column_stack(local_lifts)

    boundary_embedding = embed_columns(minimum_count, support)
    edge_embedding = np.zeros((edge_count, len(support)), dtype=int)
    edge_embedding[
        np.arange(edge_offset, edge_offset + len(support)),
        np.arange(len(support)),
    ] = 1
    return {
        "support": support,
        "top": top_index,
        "edge_offset": edge_offset,
        "local_boundary": local_boundary,
        "cut_basis": local_cuts,
        "global_cut_map": boundary_embedding @ local_cuts % MOD,
        "global_chain_map": edge_embedding @ local_lifts % MOD,
        "local_H1_rank": nullspace_mod(local_boundary).shape[1],
    }


def split_vector(vector, widths):
    pieces = []
    offset = 0
    for width in widths:
        pieces.append(vector[offset:offset + width])
        offset += width
    return pieces


def merge_records(left, right):
    if left["tops"] & right["tops"]:
        raise ValueError("merge supports must be event-disjoint")
    return {
        "tops": left["tops"] | right["tops"],
        "edge_chain": (left["edge_chain"] + right["edge_chain"]) % MOD,
        "cut_boundary": (left["cut_boundary"] + right["cut_boundary"]) % MOD,
    }


def intersection_cut(minimum_count, support_first, support_second):
    intersection = tuple(sorted(set(support_first) & set(support_second)))
    if len(intersection) <= 1:
        return intersection, np.zeros((minimum_count, 0), dtype=int)
    embedding = embed_columns(minimum_count, intersection)
    return intersection, embedding @ cut_basis(len(intersection)) % MOD


def chain_for_global_cut(star, global_cut, minimum_count):
    support = star["support"]
    local_cut = np.asarray([global_cut[index] for index in support], dtype=int)
    target = np.concatenate((local_cut, np.zeros(1, dtype=int))) % MOD
    local_chain = solve_unique_mod(star["local_boundary"], target)
    edge_count = star["global_chain_map"].shape[0]
    chain = np.zeros(edge_count, dtype=int)
    offset = star["edge_offset"]
    chain[offset:offset + len(support)] = local_chain
    # The target is a valid reduced-H0 cut on this star.
    if int(np.sum(global_cut) % MOD) != 0:
        raise AssertionError("global cut is not reduced H0")
    return chain % MOD


def pairwise_cech_data(minimum_count, stars, final_h1):
    oriented_pairs = ((0, 1), (1, 2), (2, 0))
    pair_blocks = []
    pair_intersections = []
    pair_cut_maps = []
    for first, second in oriented_pairs:
        intersection, cuts = intersection_cut(
            minimum_count, stars[first]["support"], stars[second]["support"]
        )
        pair_intersections.append(intersection)
        pair_cut_maps.append(cuts)
        columns = []
        for column in range(cuts.shape[1]):
            global_cut = cuts[:, column]
            columns.append((
                chain_for_global_cut(stars[first], global_cut, minimum_count)
                - chain_for_global_cut(stars[second], global_cut, minimum_count)
            ) % MOD)
        pair_blocks.append(
            np.column_stack(columns)
            if columns
            else np.zeros((final_h1.shape[0], 0), dtype=int)
        )
    pair_map = np.column_stack(pair_blocks)

    triple_intersection = tuple(sorted(
        set(stars[0]["support"])
        & set(stars[1]["support"])
        & set(stars[2]["support"])
    ))
    if len(triple_intersection) <= 1:
        triple_cuts = np.zeros((minimum_count, 0), dtype=int)
    else:
        triple_cuts = (
            embed_columns(minimum_count, triple_intersection)
            @ cut_basis(len(triple_intersection))
        ) % MOD

    pair_widths = [cuts.shape[1] for cuts in pair_cut_maps]
    relation_columns = []
    for column in range(triple_cuts.shape[1]):
        cut = triple_cuts[:, column]
        coordinates = []
        for cuts in pair_cut_maps:
            coordinates.append(solve_unique_mod(cuts, cut))
        relation_columns.append(np.concatenate(coordinates) % MOD)
    relation_map = (
        np.column_stack(relation_columns)
        if relation_columns
        else np.zeros((sum(pair_widths), 0), dtype=int)
    )
    pair_kernel = nullspace_mod(pair_map)

    checks = {
        "pairwise_cut_cycles_span_final_H1": (
            mod_rank(pair_map) == final_h1.shape[1]
            and span_set(pair_map) == span_set(final_h1)
        ),
        "triple_overlap_relations_are_in_pairwise_kernel": np.all(
            pair_map @ relation_map % MOD == 0
        ),
        "triple_overlap_relations_are_complete": (
            relation_map.shape[1] == pair_kernel.shape[1]
            and mod_rank(relation_map) == pair_kernel.shape[1]
            and span_set(relation_map) == span_set(pair_kernel)
        ),
    }
    return {
        "oriented_pairs": oriented_pairs,
        "pairwise_intersections": pair_intersections,
        "pairwise_reduced_H0_ranks": pair_widths,
        "triple_intersection": triple_intersection,
        "triple_reduced_H0_rank": triple_cuts.shape[1],
        "raw_pairwise_register_rank": pair_map.shape[1],
        "pairwise_cycle_map_rank": mod_rank(pair_map),
        "pairwise_kernel_rank": pair_kernel.shape[1],
        "final_H1_rank": final_h1.shape[1],
        "relation_map": relation_map,
        "checks": checks,
    }


def causal_automorphisms(minimum_count, supports, edges, final_span):
    edge_index = {edge: index for index, edge in enumerate(edges)}
    residual = 0
    count = 0
    for minimum_permutation in itertools.permutations(range(minimum_count)):
        transformed_supports = [
            frozenset(minimum_permutation[minimum] for minimum in support)
            for support in supports
        ]
        for top_permutation in itertools.permutations(range(3)):
            if any(
                transformed_supports[top]
                != frozenset(supports[top_permutation[top]])
                for top in range(3)
            ):
                continue
            mapping = []
            valid = True
            for minimum, top in edges:
                transformed = (
                    minimum_permutation[minimum], top_permutation[top]
                )
                if transformed not in edge_index:
                    valid = False
                    break
                mapping.append(edge_index[transformed])
            if not valid:
                continue
            operator = np.zeros((len(edges), len(edges)), dtype=int)
            operator[mapping, np.arange(len(edges))] = 1
            transformed_span = {
                tuple((operator @ np.asarray(cycle, dtype=int) % MOD).tolist())
                for cycle in final_span
            }
            if transformed_span != final_span:
                residual = 1
            count += 1
    return count, residual


def analyze_case(name, minimum_count, supports):
    supports = tuple(tuple(support) for support in supports)
    if len(supports) != 3:
        raise ValueError("the associativity gate requires three top births")
    edge_blocks = [tuple((minimum, top) for minimum in support)
                   for top, support in enumerate(supports)]
    edges = tuple(edge for block in edge_blocks for edge in block)
    # Incidence uses minima 0..n-1 and relabels top j as n+j.
    incidence_edges = tuple(
        (minimum, minimum_count + top) for minimum, top in edges
    )
    final_boundary = incidence(minimum_count + 3, incidence_edges)
    final_h1 = nullspace_mod(final_boundary)
    edge_count = len(edges)

    stars = []
    offset = 0
    for top, support in enumerate(supports):
        stars.append(star_data(
            minimum_count,
            support,
            minimum_count + top,
            offset,
            edge_count,
        ))
        offset += len(support)

    widths = [star["cut_basis"].shape[1] for star in stars]
    global_boundary_map = np.column_stack([
        star["global_cut_map"] for star in stars
    ])
    global_chain_map = np.column_stack([
        star["global_chain_map"] for star in stars
    ])
    closed_ledger_basis = nullspace_mod(global_boundary_map)
    ledger_to_cycles = global_chain_map @ closed_ledger_basis % MOD
    final_span = span_set(final_h1)
    ledger_span = span_set(ledger_to_cycles)

    # Exhaust every closed ledger value.  Atomic records remain open relative
    # chains; merge stores both their edge sum and their net public boundary.
    order_parenthesization_residual = 0
    boundary_tracking_residual = 0
    final_boundary_residual = 0
    enumerated_records = set()
    path_count = 0
    for coefficients in itertools.product(
        range(MOD), repeat=closed_ledger_basis.shape[1]
    ):
        direct_coordinates = (
            closed_ledger_basis @ np.asarray(coefficients, dtype=int) % MOD
        )
        coordinate_blocks = split_vector(direct_coordinates, widths)
        atoms = []
        for top, (star, coordinates) in enumerate(zip(stars, coordinate_blocks)):
            edge_chain = star["global_chain_map"] @ coordinates % MOD
            cut_boundary = star["global_cut_map"] @ coordinates % MOD
            atoms.append({
                "tops": frozenset((top,)),
                "edge_chain": edge_chain,
                "cut_boundary": cut_boundary,
            })
            actual = (final_boundary @ edge_chain)[:minimum_count] % MOD
            boundary_tracking_residual = max(
                boundary_tracking_residual,
                int(np.max((actual - cut_boundary) % MOD)),
            )
        expected = global_chain_map @ direct_coordinates % MOD
        for order in itertools.permutations(range(3)):
            left = merge_records(
                merge_records(atoms[order[0]], atoms[order[1]]),
                atoms[order[2]],
            )
            right = merge_records(
                atoms[order[0]],
                merge_records(atoms[order[1]], atoms[order[2]]),
            )
            for result in (left, right):
                difference = (result["edge_chain"] - expected) % MOD
                order_parenthesization_residual = max(
                    order_parenthesization_residual,
                    int(np.max(np.minimum(difference, (-difference) % MOD))),
                    int(np.max(result["cut_boundary"] % MOD)),
                )
                actual_boundary = (
                    final_boundary @ result["edge_chain"]
                )[:minimum_count] % MOD
                boundary_tracking_residual = max(
                    boundary_tracking_residual,
                    int(np.max((actual_boundary - result["cut_boundary"]) % MOD)),
                )
                final_boundary_residual = max(
                    final_boundary_residual,
                    int(np.max(final_boundary @ result["edge_chain"] % MOD)),
                )
                path_count += 1
        enumerated_records.add(tuple(expected.tolist()))

    cech = pairwise_cech_data(minimum_count, stars, final_h1)
    automorphism_count, automorphism_residual = causal_automorphisms(
        minimum_count, supports, edges, final_span
    )

    expected_rank = edge_count - (minimum_count + 3) + 1
    checks = {
        "all_one_birth_supports_are_trees": all(
            star["local_H1_rank"] == 0 for star in stars
        ),
        "final_cycle_rank_matches_connected_graph_count": (
            final_h1.shape[1] == expected_rank
        ),
        "closed_relative_boundary_ledger_has_correct_rank": (
            closed_ledger_basis.shape[1] == final_h1.shape[1]
        ),
        "closed_ledger_is_isomorphic_to_final_H1": (
            mod_rank(ledger_to_cycles) == final_h1.shape[1]
            and ledger_span == final_span
        ),
        "all_closed_records_are_enumerated_once": (
            len(enumerated_records) == MOD ** final_h1.shape[1]
        ),
        "all_six_orders_and_two_parenthesizations_agree": (
            order_parenthesization_residual == 0
            and path_count == 12 * MOD ** final_h1.shape[1]
        ),
        "public_boundary_is_tracked_and_closes": (
            boundary_tracking_residual == 0 and final_boundary_residual == 0
        ),
        "all_causal_automorphisms_preserve_cycle_ledger": (
            automorphism_count > 0 and automorphism_residual == 0
        ),
        "cech_pair_and_triple_relations_are_exact": all(
            cech["checks"].values()
        ),
    }
    return {
        "name": name,
        "minimum_count": minimum_count,
        "top_supports": supports,
        "edges_by_top": edge_blocks,
        "ranks": {
            "local_reduced_H0": widths,
            "direct_open_ledger": sum(widths),
            "global_boundary_map": mod_rank(global_boundary_map),
            "closed_ledger": closed_ledger_basis.shape[1],
            "final_H1": final_h1.shape[1],
        },
        "closed_ledger_basis_in_local_cut_coordinates": closed_ledger_basis,
        "ledger_to_final_edge_cycles": ledger_to_cycles,
        "census": {
            "closed_records": len(enumerated_records),
            "merge_paths": path_count,
            "causal_automorphisms": automorphism_count,
        },
        "residuals": {
            "order_and_parenthesization": order_parenthesization_residual,
            "boundary_tracking": boundary_tracking_residual,
            "final_boundary": final_boundary_residual,
            "causal_automorphism": automorphism_residual,
        },
        "cech_audit": cech,
        "checks": checks,
    }


def main():
    cases = (
        analyze_case(
            "two-component common cut",
            2,
            ((0, 1), (0, 1), (0, 1)),
        ),
        analyze_case(
            "three-component common cut / rank-two decoration",
            3,
            ((0, 1, 2), (0, 1, 2), (0, 1, 2)),
        ),
        analyze_case(
            "heterogeneous nested pair intersections",
            4,
            ((0, 1, 2), (0, 1, 2, 3), (0, 1, 3)),
        ),
        analyze_case(
            "heterogeneous cyclic pair intersections",
            4,
            ((0, 1, 2), (1, 2, 3), (0, 2, 3)),
        ),
    )
    checks = {
        "all_four_triple_covers_pass": all(
            all(case["checks"].values()) for case in cases
        ),
        "at_least_one_nontrivial_triple_relation_tested": any(
            case["cech_audit"]["triple_reduced_H0_rank"] > 0
            for case in cases
        ),
        "heterogeneous_pairwise_overlap_patterns_tested": len({
            tuple(case["cech_audit"]["pairwise_reduced_H0_ranks"])
            for case in cases
        }) > 1,
    }
    result = {
        "experiment": (
            "triple-cover associativity and Cech-coherence gate for append-only "
            "relative causal memory"
        ),
        "cases": cases,
        "checks": checks,
        "premortem": {
            "analytical_test_first": (
                "finite-field kernels of public boundary and Cech maps"
            ),
            "observable": (
                "event-indexed edge chains and their public incidence; H1 is read "
                "only after total incidence closes"
            ),
            "smuggled_assumption": (
                "no top or pairwise overlap is selected as a reference; support "
                "marking comes from causal attachment"
            ),
            "algorithm_artifact": (
                "all six orders, both parenthesizations, all closed records, and "
                "all causal automorphisms are exhausted"
            ),
            "effect_size": (
                "exact equality of the closed-ledger and final-H1 spaces"
            ),
            "simplest_alternative": (
                "strict chain addition and the Cech boundary identity explain the result"
            ),
            "falsifier": (
                "a heterogeneous cover for which the closed boundary ledger fails "
                "to equal final H1 or the triple relations fail to remove pair overcounting"
            ),
        },
        "decision": {
            "triple_cover_associativity_passes": all(checks.values()),
            "chain_complex_not_H1_alone_is_the_cosheaf_like_memory": all(
                checks.values()
            ),
            "independent_pairwise_cut_registers_are_valid": False,
            "general_arbitrary_causet_cover_theorem_proved": False,
            "Hesse_read_is_coherent_under_triple_cover": "not tested",
            "next_gate": (
                "test whether a terminal Hesse comparison descends through the "
                "triple-cover Cech quotient without choosing a top or spanning tree"
            ),
        },
    }

    def default(value):
        if isinstance(value, np.ndarray):
            return value.tolist()
        if isinstance(value, np.generic):
            return value.item()
        raise TypeError(type(value).__name__)

    output = HERE / "append_only_triple_cover_gate.json"
    output.write_text(
        json.dumps(result, indent=2, default=default) + "\n", encoding="utf-8"
    )
    print(json.dumps(result, indent=2, default=default))
    if not all(checks.values()):
        raise AssertionError("triple-cover associativity gate failed")


if __name__ == "__main__":
    main()
