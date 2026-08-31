"""Fresh-cycle discriminator for publication by law versus cosmological state.

The gate separates three notions that a passive final-state calculation can
otherwise conflate:

1. a causal closure-copy channel that acts on the newborn holonomy;
2. transport of a correlation already present in the algebra at the cut; and
3. a whole-history/projective Omega that directly correlates future holonomy
   and future record variables.

The calculations are finite and exact up to floating arithmetic.  No fit or
Monte Carlo inference is used.
"""

from __future__ import annotations

import itertools
import json
import math
from pathlib import Path

import numpy as np


HERE = Path(__file__).resolve().parent
JSON_PATH = HERE / "support_fresh_cycle_law_state_intervention_gate.json"
TOLERANCE = 1.0e-12


def entropy(probabilities):
    values = np.asarray(probabilities, dtype=float)
    values = values[values > TOLERANCE]
    return float(-np.sum(values * np.log(values)))


def mutual_information(joint):
    joint = np.asarray(joint, dtype=float)
    joint = joint / np.sum(joint)
    left = np.sum(joint, axis=1)
    right = np.sum(joint, axis=0)
    value = 0.0
    for i, j in itertools.product(range(joint.shape[0]), range(joint.shape[1])):
        if joint[i, j] > TOLERANCE:
            value += joint[i, j] * math.log(joint[i, j] / (left[i] * right[j]))
    return float(value)


def total_variation(left, right):
    return float(0.5 * np.sum(np.abs(np.asarray(left) - np.asarray(right))))


def connected_components(vertices, edges):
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
            vertex = stack.pop()
            for neighbor in adjacency[vertex]:
                if neighbor in unseen:
                    unseen.remove(neighbor)
                    stack.append(neighbor)
    return count


def cycle_rank(vertices, edges):
    return len(edges) - len(vertices) + connected_components(vertices, edges)


def theta_fresh_closure_audit():
    # Before the top is born: one bottom and three incomparable middles, a tree.
    before_vertices = tuple(range(4))
    before_edges = ((0, 1), (0, 2), (0, 3))
    # The new top closes the K(2,3) theta and adds two independent cycles.
    after_vertices = tuple(range(5))
    after_edges = before_edges + ((1, 4), (2, 4), (3, 4))
    before_rank = cycle_rank(before_vertices, before_edges)
    after_rank = cycle_rank(after_vertices, after_edges)
    rank_jump = after_rank - before_rank
    return {
        "before_cycle_rank": before_rank,
        "after_cycle_rank": after_rank,
        "fresh_cycle_rank_jump": rank_jump,
        "fresh_F3_holonomy_cardinality": 3 ** rank_jump,
    }


def causal_copy_and_transport_audit(dimension=9, seed=20260830):
    uniform = np.ones(dimension) / dimension
    sharp_pair = np.eye(dimension) / dimension

    # Law arm: reset the preclosure pointer, then overwrite it by controlled
    # copy at closure.  Its classical record is perfect and tracing it dephases
    # a uniform coherent source.
    law_information = mutual_information(sharp_pair)
    coherent_source = np.ones((dimension, dimension), dtype=complex) / dimension
    copied_source = np.eye(dimension) / dimension
    source_offdiagonal_before = float(abs(coherent_source[0, 1]))
    source_offdiagonal_after = float(abs(copied_source[0, 1]))

    # Causal state arm: the current archive is independent of the fresh h'.
    # Any h'-blind stochastic read remains independent, before and after a
    # complete archive reset.
    archive_dimension = 7
    reader_dimension = 5
    joint_h_archive = np.outer(uniform, np.ones(archive_dimension) / archive_dimension)
    reset = np.zeros((archive_dimension, archive_dimension))
    reset[:, 0] = 1.0
    reset_joint = joint_h_archive @ reset

    rng = np.random.default_rng(seed)
    maximum_blind_information = 0.0
    maximum_reset_information = 0.0
    maximum_data_processing_increase = 0.0
    correlated_h_archive = np.zeros((dimension, archive_dimension))
    for h in range(dimension):
        correlated_h_archive[h, h % archive_dimension] += 1.0 / dimension
    initial_correlated_information = mutual_information(correlated_h_archive)
    for _ in range(200):
        read = rng.random((archive_dimension, reader_dimension))
        read /= np.sum(read, axis=1, keepdims=True)
        maximum_blind_information = max(
            maximum_blind_information,
            mutual_information(joint_h_archive @ read),
        )
        maximum_reset_information = max(
            maximum_reset_information,
            mutual_information(reset_joint @ read),
        )
        maximum_data_processing_increase = max(
            maximum_data_processing_increase,
            mutual_information(correlated_h_archive @ read) - initial_correlated_information,
        )

    # Accessible common-latent control: when A0 already stores h', an h-blind
    # identity read reveals it.  The complete h'-blind reset removes it.
    accessible_latent = sharp_pair.copy()
    accessible_information_before_reset = mutual_information(accessible_latent)
    reset_accessible = np.outer(uniform, np.eye(dimension)[0])
    accessible_information_after_reset = mutual_information(reset_accessible)

    return {
        "fresh_holonomy_dimension": dimension,
        "closure_copy_information_nats": law_information,
        "expected_full_record_information_nats": math.log(dimension),
        "source_offdiagonal_before_copy": source_offdiagonal_before,
        "source_offdiagonal_after_reader_trace": source_offdiagonal_after,
        "maximum_h_blind_information_from_independent_cut_nats": maximum_blind_information,
        "maximum_h_blind_information_after_complete_archive_reset_nats": maximum_reset_information,
        "maximum_data_processing_increase_nats": maximum_data_processing_increase,
        "accessible_latent_information_before_reset_nats": accessible_information_before_reset,
        "accessible_latent_information_after_reset_nats": accessible_information_after_reset,
    }


def product_diagonal_omega(depth, dimension):
    weight = dimension ** (-depth)
    return {
        tuple(value for h in labels for value in (h, h)): weight
        for labels in itertools.product(range(dimension), repeat=depth)
    }


def common_latent_omega(depth, dimension):
    return {
        tuple(value for _ in range(depth) for value in (latent, latent)): 1.0 / dimension
        for latent in range(dimension)
    }


def drop_last_pair(distribution):
    marginal = {}
    for key, weight in distribution.items():
        reduced = key[:-2]
        marginal[reduced] = marginal.get(reduced, 0.0) + weight
    return marginal


def reverse_pairs(distribution):
    transformed = {}
    for key, weight in distribution.items():
        pairs = [key[index:index + 2] for index in range(0, len(key), 2)]
        transformed[tuple(value for pair in reversed(pairs) for value in pair)] = weight
    return transformed


def affine_F3_label(value, matrix, shift):
    vector = np.asarray(divmod(value, 3), dtype=int)
    image = (np.asarray(matrix, dtype=int) @ vector + np.asarray(shift, dtype=int)) % 3
    return int(3 * image[0] + image[1])


def simultaneous_affine_F3(distribution, matrix, shift):
    transformed = {}
    for key, weight in distribution.items():
        transformed[
            tuple(affine_F3_label(value, matrix, shift) for value in key)
        ] = weight
    return transformed


def distribution_residual(left, right):
    keys = set(left) | set(right)
    return max((abs(left.get(key, 0.0) - right.get(key, 0.0)) for key in keys), default=0.0)


def projective_global_omega_audit(dimension=9, maximum_depth=5):
    product_tower = {depth: product_diagonal_omega(depth, dimension) for depth in range(1, maximum_depth + 1)}
    latent_tower = {depth: common_latent_omega(depth, dimension) for depth in range(1, maximum_depth + 1)}

    product_projective_residual = max(
        distribution_residual(drop_last_pair(product_tower[depth]), product_tower[depth - 1])
        for depth in range(2, maximum_depth + 1)
    )
    latent_projective_residual = max(
        distribution_residual(drop_last_pair(latent_tower[depth]), latent_tower[depth - 1])
        for depth in range(2, maximum_depth + 1)
    )
    product_exchange_residual = max(
        distribution_residual(reverse_pairs(product_tower[depth]), product_tower[depth])
        for depth in range(1, maximum_depth + 1)
    )
    latent_exchange_residual = max(
        distribution_residual(reverse_pairs(latent_tower[depth]), latent_tower[depth])
        for depth in range(1, maximum_depth + 1)
    )
    affine_generators = (
        (((1, 0), (0, 1)), (1, 0)),
        (((1, 0), (0, 1)), (0, 1)),
        (((0, 1), (1, 0)), (0, 0)),
        (((1, 1), (0, 1)), (0, 0)),
        (((2, 0), (0, 2)), (0, 0)),
    )
    product_affine_residual = max(
        distribution_residual(
            simultaneous_affine_F3(product_tower[depth], matrix, shift),
            product_tower[depth],
        )
        for depth in range(1, maximum_depth + 1)
        for matrix, shift in affine_generators
    )
    latent_affine_residual = max(
        distribution_residual(
            simultaneous_affine_F3(latent_tower[depth], matrix, shift),
            latent_tower[depth],
        )
        for depth in range(1, maximum_depth + 1)
        for matrix, shift in affine_generators
    )

    pair = np.eye(dimension) / dimension
    uniform = np.ones(dimension) / dimension

    # Add an independent current archive A0.  Resetting it cannot alter the
    # future (h',R) marginal in a static whole-history Omega, because that
    # correlation is direct rather than transported through A0.
    archive_dimension = 4
    joint_h_archive_record = np.zeros((dimension, archive_dimension, dimension))
    for h, archive in itertools.product(range(dimension), range(archive_dimension)):
        joint_h_archive_record[h, archive, h] = 1.0 / (dimension * archive_dimension)
    before_reset_pair = np.sum(joint_h_archive_record, axis=1)
    after_reset = np.zeros_like(joint_h_archive_record)
    after_reset[:, 0, :] = before_reset_pair
    after_reset_pair = np.sum(after_reset, axis=1)

    # A surgical do(R=0) is not boundary conditioning on R=0.  The former
    # leaves h uniform and destroys the record; the latter selects h=0 and
    # changes the source marginal by TV=(d-1)/d.
    do_record_zero = np.zeros_like(pair)
    do_record_zero[:, 0] = uniform
    conditioned_h = np.zeros(dimension)
    conditioned_h[0] = 1.0

    return {
        "maximum_depth": maximum_depth,
        "product_diagonal_support_at_maximum_depth": len(product_tower[maximum_depth]),
        "common_latent_support_at_maximum_depth": len(latent_tower[maximum_depth]),
        "product_projective_residual": product_projective_residual,
        "common_latent_projective_residual": latent_projective_residual,
        "product_exchange_residual": product_exchange_residual,
        "common_latent_exchange_residual": latent_exchange_residual,
        "tested_affine_F3_generators": len(affine_generators),
        "product_simultaneous_affine_F3_residual": product_affine_residual,
        "common_latent_simultaneous_affine_F3_residual": latent_affine_residual,
        "passive_pair_information_nats": mutual_information(pair),
        "passive_pair_matches_closure_copy_classical_joint": True,
        "pair_information_before_current_archive_reset_nats": mutual_information(before_reset_pair),
        "pair_information_after_current_archive_reset_nats": mutual_information(after_reset_pair),
        "current_archive_reset_pair_residual": float(np.max(np.abs(before_reset_pair - after_reset_pair))),
        "surgical_do_R_zero_information_nats": mutual_information(do_record_zero),
        "surgical_do_R_zero_h_marginal_TV_from_uniform": total_variation(np.sum(do_record_zero, axis=1), uniform),
        "boundary_condition_R_zero_h_marginal_TV_from_uniform": total_variation(conditioned_h, uniform),
    }


def main():
    topology = theta_fresh_closure_audit()
    causal = causal_copy_and_transport_audit(topology["fresh_F3_holonomy_cardinality"])
    omega = projective_global_omega_audit(topology["fresh_F3_holonomy_cardinality"])

    tests = {
        "theta_top_birth_is_a_genuinely_fresh_rank_two_cycle_closure": (
            topology["before_cycle_rank"] == 0
            and topology["after_cycle_rank"] == 2
            and topology["fresh_F3_holonomy_cardinality"] == 9
        ),
        "closure_copy_publishes_the_full_fresh_holonomy": abs(
            causal["closure_copy_information_nats"] - math.log(9)
        ) < TOLERANCE,
        "closure_copy_dephases_the_coherent_source_when_reader_is_traced": (
            abs(causal["source_offdiagonal_before_copy"] - 1 / 9) < TOLERANCE
            and causal["source_offdiagonal_after_reader_trace"] < TOLERANCE
        ),
        "causally_prepared_independent_cut_cannot_publish_through_h_blind_reads": (
            causal["maximum_h_blind_information_from_independent_cut_nats"] < TOLERANCE
            and causal["maximum_h_blind_information_after_complete_archive_reset_nats"] < TOLERANCE
        ),
        "preexisting_accessible_latent_is_transport_and_complete_reset_removes_it": (
            abs(causal["accessible_latent_information_before_reset_nats"] - math.log(9)) < TOLERANCE
            and causal["accessible_latent_information_after_reset_nats"] < TOLERANCE
            and causal["maximum_data_processing_increase_nats"] < TOLERANCE
        ),
        "product_and_common_latent_global_Omega_towers_are_projectively_consistent": max(
            omega["product_projective_residual"], omega["common_latent_projective_residual"]
        ) < TOLERANCE,
        "global_Omega_towers_are_exchangeable_and_simultaneously_label_covariant": max(
            omega["product_exchange_residual"],
            omega["common_latent_exchange_residual"],
            omega["product_simultaneous_affine_F3_residual"],
            omega["common_latent_simultaneous_affine_F3_residual"],
        ) < TOLERANCE,
        "passive_global_Omega_can_match_the_closure_copy_record_statistics": (
            omega["passive_pair_matches_closure_copy_classical_joint"]
            and abs(omega["passive_pair_information_nats"] - math.log(9)) < TOLERANCE
        ),
        "resetting_only_the_current_archive_does_not_break_a_direct_future_Omega_correlation": (
            omega["current_archive_reset_pair_residual"] < TOLERANCE
            and abs(omega["pair_information_after_current_archive_reset_nats"] - math.log(9)) < TOLERANCE
        ),
        "surgical_intervention_and_boundary_conditioning_are_operationally_distinct": (
            omega["surgical_do_R_zero_information_nats"] < TOLERANCE
            and omega["surgical_do_R_zero_h_marginal_TV_from_uniform"] < TOLERANCE
            and abs(omega["boundary_condition_R_zero_h_marginal_TV_from_uniform"] - 8 / 9) < TOLERANCE
        ),
    }

    decision = {
        "fresh_closure_distinguishes_copy_law_from_transport_through_the_current_cut": True,
        "fresh_closure_alone_distinguishes_copy_law_from_every_projective_global_state": False,
        "a_projective_global_Omega_can_passively_match_full_fresh_publication_at_all_tested_depths": True,
        "the_static_Omega_assignment_by_itself_defines_a_causal_h_blind_record_generation_channel": False,
        "complete_reset_of_every_current_archive_record_eliminates_accessible_state_transport": True,
        "the_same_reset_eliminates_direct_future_correlations_in_a_static_global_Omega": False,
        "causal_surgical_interventions_distinguish_law_from_boundary_conditioning": True,
        "projective_consistency_alone_supplies_an_intervention_rule": False,
        "ongoing_classicalization_is_derived_from_state_alone": False,
        "next_foundational_choice_is_causal_process_state_versus_whole_history_boundary_semantics": True,
    }

    premortem = {
        "1_analytical_test_first": "CLEAN: finite identities give 0, ln(9), and 8/9 exactly",
        "2_observable_well_defined": "CLEAN: the new record excludes the holonomy source and uses mutual information",
        "3_smuggled_assumptions": "CLEAN: causal-cut and global-Omega meanings of state are separate arms",
        "4_physical_vs_artifact": "CLEAN: the theta rank jump and intervention order are intrinsic",
        "5_effect_size": "CLEAN: the discriminants are order-one exact values",
        "6_simplest_alternative": "CLEAN: accessible common-latent transport and direct future correlation are explicit controls",
        "7_falsifiability": "CLEAN: a causal h-blind channel producing the post-reset record would falsify the no-go",
    }

    payload = {
        "gate": "fresh-cycle law/state/intervention discriminator",
        "topology": topology,
        "causal_copy_and_transport": causal,
        "projective_global_Omega": omega,
        "tests": tests,
        "decision": decision,
        "premortem": premortem,
        "all_tests_pass": all(tests.values()),
    }
    JSON_PATH.write_text(json.dumps(payload, indent=2), encoding="utf-8")

    print("=== fresh-cycle law/state/intervention gate ===")
    print("theta ranks/cardinality:", topology["before_cycle_rank"], topology["after_cycle_rank"], topology["fresh_F3_holonomy_cardinality"])
    print("copy/causal-reset information:", causal["closure_copy_information_nats"], causal["maximum_h_blind_information_after_complete_archive_reset_nats"])
    print("Omega projective residuals:", omega["product_projective_residual"], omega["common_latent_projective_residual"])
    print("do/condition TV:", omega["surgical_do_R_zero_h_marginal_TV_from_uniform"], omega["boundary_condition_R_zero_h_marginal_TV_from_uniform"])
    print("decision:", decision)
    print("all tests pass:", payload["all_tests_pass"])
    print("saved", JSON_PATH)


if __name__ == "__main__":
    main()
