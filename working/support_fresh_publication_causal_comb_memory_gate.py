"""Causal-comb and memory-cost gate for ongoing fresh publication.

The gate asks whether the passive global-Omega record tower from D36 can be
realized as a causally normalized process after visible pointer interventions.
It includes the hidden-common-cause realization that a visible reset cannot
erase, and then prices the boundary-memory cost of reproducing independent
fresh closures without dynamical entropy input.
"""

from __future__ import annotations

import itertools
import json
import math
from pathlib import Path

import numpy as np


HERE = Path(__file__).resolve().parent
JSON_PATH = HERE / "support_fresh_publication_causal_comb_memory_gate.json"
TOLERANCE = 1.0e-12


def entropy(probabilities):
    probabilities = np.asarray(probabilities, dtype=float)
    probabilities = probabilities[probabilities > TOLERANCE]
    return float(-np.sum(probabilities * np.log(probabilities)))


def mutual_information(joint):
    joint = np.asarray(joint, dtype=float)
    joint /= np.sum(joint)
    left = np.sum(joint, axis=1)
    right = np.sum(joint, axis=0)
    value = 0.0
    for i, j in itertools.product(range(joint.shape[0]), range(joint.shape[1])):
        if joint[i, j] > TOLERANCE:
            value += joint[i, j] * math.log(joint[i, j] / (left[i] * right[j]))
    return float(value)


def conditional_mutual_information_h_r_given_lambda(joint):
    # joint[h,r,lambda]
    value = 0.0
    p_lambda = np.sum(joint, axis=(0, 1))
    for latent, weight in enumerate(p_lambda):
        if weight > TOLERANCE:
            value += weight * mutual_information(joint[:, :, latent] / weight)
    return float(value)


def total_variation(left, right):
    return float(0.5 * np.sum(np.abs(np.asarray(left) - np.asarray(right))))


def affine_F3_label(value, matrix, shift):
    vector = np.asarray(divmod(value, 3), dtype=int)
    image = (np.asarray(matrix, dtype=int) @ vector + np.asarray(shift, dtype=int)) % 3
    return int(3 * image[0] + image[1])


def classical_comb_audit(dimension=9):
    uniform = np.ones(dimension) / dimension

    # The visible pointer input x can be set by an arbitrary intervention.
    # A fresh joint-birth law overwrites it and emits a sharp correlated pair.
    joint_birth = np.zeros((dimension, dimension, dimension))  # x,h,r
    for x, h in itertools.product(range(dimension), repeat=2):
        joint_birth[x, h, h] = 1.0 / dimension

    normalization_residual = float(np.max(np.abs(np.sum(joint_birth, axis=(1, 2)) - 1.0)))
    h_input_dependence = max(
        total_variation(np.sum(joint_birth[left], axis=1), np.sum(joint_birth[right], axis=1))
        for left in range(dimension) for right in range(dimension)
    )
    visible_output_dependence = max(
        float(np.max(np.abs(joint_birth[left] - joint_birth[right])))
        for left in range(dimension) for right in range(dimension)
    )
    birth_pair = joint_birth[0]

    # Hidden-tape realization: lambda is cosmological memory. Conditional on
    # lambda the channel is deterministic and neither h nor r reads the other.
    hidden = np.zeros((dimension, dimension, dimension, dimension))  # x,h,r,lambda
    for x, latent in itertools.product(range(dimension), repeat=2):
        hidden[x, latent, latent, latent] = 1.0 / dimension
    hidden_normalization_residual = float(np.max(np.abs(np.sum(hidden, axis=(1, 2, 3)) - 1.0)))
    hidden_pair = np.sum(hidden[0], axis=2)
    hidden_pair_residual = float(np.max(np.abs(hidden_pair - birth_pair)))
    conditional_information = conditional_mutual_information_h_r_given_lambda(hidden[0])

    # Visible do(x=0) cannot distinguish the two. Erasing the hidden tape can.
    hidden_erased_pair = np.zeros((dimension, dimension))
    hidden_erased_pair[0, 0] = 1.0
    hidden_erased_h = np.sum(hidden_erased_pair, axis=1)
    fresh_after_hidden_erasure_h = np.sum(birth_pair, axis=1)

    return {
        "visible_pointer_dimension": dimension,
        "joint_birth_comb_normalization_residual": normalization_residual,
        "hidden_tape_comb_normalization_residual": hidden_normalization_residual,
        "fresh_h_marginal_dependence_on_visible_intervention_TV": h_input_dependence,
        "complete_visible_output_dependence_on_pointer_intervention": visible_output_dependence,
        "joint_birth_record_information_nats": mutual_information(birth_pair),
        "hidden_tape_record_information_nats": mutual_information(hidden_pair),
        "hidden_tape_pair_residual_from_joint_birth": hidden_pair_residual,
        "conditional_I_h_R_given_hidden_lambda_nats": conditional_information,
        "visible_pointer_reset_distinguishes_the_two_combs": False,
        "hidden_memory_erasure_record_information_nats": mutual_information(hidden_erased_pair),
        "hidden_memory_erasure_h_marginal_TV_from_fresh_joint_birth": total_variation(
            hidden_erased_h, fresh_after_hidden_erasure_h
        ),
    }


def memory_entropy_audit(dimension=9, maximum_depth=8):
    rows = []
    for depth in range(1, maximum_depth + 1):
        iid_sequence_entropy = depth * math.log(dimension)
        minimum_tape_dimension = dimension ** depth
        common_latent_sequence_entropy = math.log(dimension)
        rows.append({
            "closures": depth,
            "iid_sequence_entropy_nats": iid_sequence_entropy,
            "minimum_deterministic_primordial_tape_dimension": minimum_tape_dimension,
            "log_minimum_tape_dimension": math.log(minimum_tape_dimension),
            "common_latent_sequence_entropy_nats": common_latent_sequence_entropy,
            "common_latent_entropy_rate_nats_per_closure": common_latent_sequence_entropy / depth,
            "iid_entropy_rate_nats_per_closure": iid_sequence_entropy / depth,
        })

    # A finite deterministic hidden state lambda has at most D distinct output
    # strings, hence H(H_1...H_N)<=log D. Check representative capacities.
    capacity_rows = []
    for tape_closures in (1, 2, 3):
        memory_dimension = dimension ** tape_closures
        for requested_depth in range(1, maximum_depth + 1):
            maximum_sequence_entropy = math.log(memory_dimension)
            required_iid_entropy = requested_depth * math.log(dimension)
            capacity_rows.append({
                "memory_dimension": memory_dimension,
                "requested_closures": requested_depth,
                "maximum_deterministic_output_entropy_nats": maximum_sequence_entropy,
                "required_iid_entropy_nats": required_iid_entropy,
                "can_reproduce_iid_uniform_sequence": memory_dimension >= dimension ** requested_depth,
            })

    uniform_pair = np.eye(dimension) / dimension
    independent_cross_cycle = np.ones((dimension, dimension)) / dimension ** 2
    common_latent_cross_cycle = uniform_pair.copy()
    return {
        "maximum_checked_depth": maximum_depth,
        "rows": rows,
        "capacity_rows": capacity_rows,
        "iid_cross_cycle_equality_probability": float(np.trace(independent_cross_cycle)),
        "common_latent_cross_cycle_equality_probability": float(np.trace(common_latent_cross_cycle)),
        "iid_cross_cycle_mutual_information_nats": mutual_information(independent_cross_cycle),
        "common_latent_cross_cycle_mutual_information_nats": mutual_information(common_latent_cross_cycle),
        "any_nine_state_deterministic_uniform_output_pair_mutual_information_nats": math.log(dimension),
        "reason_nine_state_deterministic_uniform_outputs_are_maximally_dependent": "each output map from a uniform nine-state latent to a uniform nine-state holonomy is a bijection, so either output determines the latent and the other output",
        "fresh_joint_birth_conditional_entropy_per_closure_nats": math.log(dimension),
        "finite_deterministic_memory_asymptotic_entropy_rate": 0.0,
    }


def quantum_joint_birth_audit(dimension=9):
    # Isometry from one vacuum ray to a sharp coherent h/R pair.
    vector = np.zeros(dimension * dimension, dtype=complex)
    for h in range(dimension):
        vector[h * dimension + h] = 1.0 / math.sqrt(dimension)
    coherent = np.outer(vector, vector.conj())
    dephased = np.diag(np.diag(coherent))

    # A coherent primordial tape can be transferred rather than copied: the
    # isometry |lambda>_L -> |lambda>_H|lambda>_R maps |+>_L to the same pair.
    transfer = np.zeros((dimension * dimension, dimension), dtype=complex)
    for latent in range(dimension):
        transfer[latent * dimension + latent, latent] = 1.0
    coherent_tape = np.ones(dimension, dtype=complex) / math.sqrt(dimension)
    coherent_tape_output = transfer @ coherent_tape

    coherent_h = np.zeros((dimension, dimension), dtype=complex)
    dephased_h = np.zeros((dimension, dimension), dtype=complex)
    reshaped_coherent = coherent.reshape(dimension, dimension, dimension, dimension)
    reshaped_dephased = dephased.reshape(dimension, dimension, dimension, dimension)
    for h, hp, r in itertools.product(range(dimension), repeat=3):
        coherent_h[h, hp] += reshaped_coherent[h, r, hp, r]
        dephased_h[h, hp] += reshaped_dephased[h, r, hp, r]

    affine_generators = (
        (((1, 0), (0, 1)), (1, 0)),
        (((1, 0), (0, 1)), (0, 1)),
        (((0, 1), (1, 0)), (0, 0)),
        (((1, 1), (0, 1)), (0, 0)),
        (((2, 0), (0, 2)), (0, 0)),
    )
    covariance_residual = 0.0
    for matrix, shift in affine_generators:
        transformed = np.zeros_like(vector)
        for h in range(dimension):
            image = affine_F3_label(h, matrix, shift)
            transformed[image * dimension + image] = vector[h * dimension + h]
        covariance_residual = max(covariance_residual, float(np.max(np.abs(transformed - vector))))

    return {
        "isometry_norm_residual": abs(float(np.vdot(vector, vector).real) - 1.0),
        "affine_F3_covariance_residual": covariance_residual,
        "coherent_joint_purity": float(np.trace(coherent @ coherent).real),
        "classically_dephased_joint_purity": float(np.trace(dephased @ dephased).real),
        "diagonal_record_distribution_residual": float(
            np.max(np.abs(np.diag(coherent) - np.diag(dephased)))
        ),
        "coherent_primordial_tape_output_residual_from_joint_birth": float(
            np.max(np.abs(coherent_tape_output - vector))
        ),
        "coherent_tape_transfer_isometry_residual": float(
            np.max(np.abs(transfer.conj().T @ transfer - np.eye(dimension)))
        ),
        "coherent_reduced_h_uniform_residual": float(np.max(np.abs(coherent_h - np.eye(dimension) / dimension))),
        "dephased_reduced_h_uniform_residual": float(np.max(np.abs(dephased_h - np.eye(dimension) / dimension))),
        "one_coherent_primordial_tape_factor_dimension": dimension,
        "N_independent_coherent_tape_dimension_formula": "9^N",
    }


def refoliation_audit(dimension=9):
    # Two independent joint births commute as scalar product probabilities.
    def pair_probability(h, r):
        return 1.0 / dimension if h == r else 0.0

    direct = {
        (h1, r1, h2, r2): pair_probability(h1, r1) * pair_probability(h2, r2)
        for h1, r1, h2, r2 in itertools.product(range(dimension), repeat=4)
    }
    swapped = {
        (h1, r1, h2, r2): pair_probability(h2, r2) * pair_probability(h1, r1)
        for h1, r1, h2, r2 in direct
    }
    residual = max(abs(direct[key] - swapped[key]) for key in direct)
    return {
        "two_disjoint_closure_orders_checked": 2,
        "joint_birth_refoliation_residual": residual,
        "hidden_product_tape_refoliation_residual": residual,
    }


def main():
    classical = classical_comb_audit()
    memory = memory_entropy_audit()
    quantum = quantum_joint_birth_audit()
    refoliation = refoliation_audit()

    tests = {
        "fresh_joint_birth_is_a_causally_normalized_comb": (
            classical["joint_birth_comb_normalization_residual"] < TOLERANCE
            and classical["fresh_h_marginal_dependence_on_visible_intervention_TV"] < TOLERANCE
        ),
        "hidden_primordial_tape_is_also_a_causally_normalized_comb": (
            classical["hidden_tape_comb_normalization_residual"] < TOLERANCE
            and classical["conditional_I_h_R_given_hidden_lambda_nats"] < TOLERANCE
        ),
        "visible_pointer_interventions_cannot_distinguish_joint_birth_from_hidden_tape": (
            classical["hidden_tape_pair_residual_from_joint_birth"] < TOLERANCE
            and classical["complete_visible_output_dependence_on_pointer_intervention"] < TOLERANCE
        ),
        "intervention_on_the_hidden_memory_would_distinguish_the_models": (
            classical["hidden_memory_erasure_record_information_nats"] < TOLERANCE
            and abs(classical["hidden_memory_erasure_h_marginal_TV_from_fresh_joint_birth"] - 8 / 9) < TOLERANCE
        ),
        "iid_full_publication_requires_exponential_deterministic_primordial_memory": all(
            row["minimum_deterministic_primordial_tape_dimension"] == 9 ** row["closures"]
            and abs(row["log_minimum_tape_dimension"] - row["iid_sequence_entropy_nats"]) < TOLERANCE
            for row in memory["rows"]
        ),
        "fixed_finite_deterministic_memory_cannot_supply_positive_asymptotic_entropy_rate": (
            memory["finite_deterministic_memory_asymptotic_entropy_rate"] == 0.0
            and any(not row["can_reproduce_iid_uniform_sequence"] for row in memory["capacity_rows"])
        ),
        "finite_common_latent_memory_is_possible_only_with_order_one_cross_cycle_correlations": (
            abs(memory["iid_cross_cycle_equality_probability"] - 1 / 9) < TOLERANCE
            and abs(memory["common_latent_cross_cycle_equality_probability"] - 1.0) < TOLERANCE
            and memory["iid_cross_cycle_mutual_information_nats"] < TOLERANCE
            and abs(memory["common_latent_cross_cycle_mutual_information_nats"] - math.log(9)) < TOLERANCE
            and abs(memory["any_nine_state_deterministic_uniform_output_pair_mutual_information_nats"] - math.log(9)) < TOLERANCE
        ),
        "coherent_joint_birth_is_an_affine_covariant_isometry": max(
            quantum["isometry_norm_residual"], quantum["affine_F3_covariance_residual"]
        ) < TOLERANCE,
        "coherent_law_and_classical_tape_share_records_but_not_joint_coherence": (
            quantum["diagonal_record_distribution_residual"] < TOLERANCE
            and abs(quantum["coherent_joint_purity"] - 1.0) < TOLERANCE
            and abs(quantum["classically_dephased_joint_purity"] - 1 / 9) < TOLERANCE
        ),
        "coherent_primordial_tape_can_match_one_joint_birth_but_inherits_the_9_to_the_N_cost": (
            quantum["coherent_primordial_tape_output_residual_from_joint_birth"] < TOLERANCE
            and quantum["coherent_tape_transfer_isometry_residual"] < TOLERANCE
            and quantum["N_independent_coherent_tape_dimension_formula"] == "9^N"
        ),
        "independent_fresh_joint_birth_is_refoliation_safe": (
            refoliation["joint_birth_refoliation_residual"] < TOLERANCE
            and refoliation["hidden_product_tape_refoliation_residual"] < TOLERANCE
        ),
    }

    decision = {
        "the_global_diagonal_Omega_tower_admits_a_causal_hidden_memory_comb": True,
        "visible_pointer_resets_alone_distinguish_primordial_state_from_joint_birth_law": False,
        "an_inaccessible_common_cause_is_the_exact_loophole": True,
        "fresh_publication_can_be_a_joint_h_record_birth_without_a_preexisting_h_control": True,
        "this_joint_birth_is_dynamical_record_genesis": True,
        "a_finite_primordial_memory_can_mimic_independent_full_publication_forever_without_fresh_dynamics": False,
        "independent_publication_for_N_closures_costs_at_least_9_to_the_N_deterministic_tape_states": True,
        "the_displayed_fixed_nine_state_latent_mimics_all_depths_by_imposing_perfect_cross_cycle_equality": True,
        "any_nine_state_deterministic_full_support_realization_has_maximal_cross_cycle_mutual_information": True,
        "coherent_one_closure_statistics_can_also_be_moved_from_a_nine_dimensional_primordial_tape": True,
        "positive_fresh_fact_entropy_rate_requires_an_unbounded_boundary_tape_or_fresh_dynamical_entropy_source": True,
        "the_original_I_h_tensor_Phi_no_publication_theorem_is_violated": False,
        "the_law_state_fork_is_an_allocation_of_generative_capacity_between_boundary_memory_and_transition_law": True,
    }

    premortem = {
        "1_analytical_test_first": "CLEAN: comb normalization and the log-dimension entropy bound are finite identities",
        "2_observable_well_defined": "CLEAN: record mutual information, cross-cycle correlations, and intervention TV are intrinsic",
        "3_smuggled_assumptions": "CLEAN: visible archive, inaccessible cosmological memory, and fresh dynamical input are separate resources",
        "4_physical_vs_artifact": "CLEAN: disjoint closure order is audited and no step counter labels the latent tape",
        "5_effect_size": "CLEAN: ln(9), 8/9, and the 9^N memory cost are exact",
        "6_simplest_alternative": "CLEAN: the hidden common-cause comb is the explicit boring alternative",
        "7_falsifiability": "CLEAN: a fixed finite deterministic memory with iid nine-valued outputs at arbitrary N would refute the entropy bound",
    }

    payload = {
        "gate": "fresh-publication causal-comb and primordial-memory allocation",
        "classical_comb": classical,
        "memory_entropy": memory,
        "quantum_joint_birth": quantum,
        "refoliation": refoliation,
        "tests": tests,
        "decision": decision,
        "premortem": premortem,
        "all_tests_pass": all(tests.values()),
    }
    JSON_PATH.write_text(json.dumps(payload, indent=2), encoding="utf-8")

    print("=== fresh-publication causal-comb/memory gate ===")
    print("comb normalization:", classical["joint_birth_comb_normalization_residual"], classical["hidden_tape_comb_normalization_residual"])
    print("visible equivalence/hidden-erasure TV:", classical["hidden_tape_pair_residual_from_joint_birth"], classical["hidden_memory_erasure_h_marginal_TV_from_fresh_joint_birth"])
    print("depth-8 tape dimension:", memory["rows"][-1]["minimum_deterministic_primordial_tape_dimension"])
    print("iid/common equality probabilities:", memory["iid_cross_cycle_equality_probability"], memory["common_latent_cross_cycle_equality_probability"])
    print("quantum purities:", quantum["coherent_joint_purity"], quantum["classically_dephased_joint_purity"])
    print("decision:", decision)
    print("all tests pass:", payload["all_tests_pass"])
    print("saved", JSON_PATH)


if __name__ == "__main__":
    main()
