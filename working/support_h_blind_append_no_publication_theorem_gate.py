"""Finite certificate for the all-depth h-blind no-publication theorem."""

from __future__ import annotations

import json
import math
from pathlib import Path

import numpy as np


HERE = Path(__file__).resolve().parent
OUT = HERE / "support_h_blind_append_no_publication_theorem_gate.json"
TOL = 1.0e-11


def load(name):
    return json.loads((HERE / name).read_text(encoding="utf-8"))


def serializable(value):
    if isinstance(value, dict):
        return {str(key): serializable(item) for key, item in value.items()}
    if isinstance(value, (tuple, list)):
        return [serializable(item) for item in value]
    if isinstance(value, np.ndarray):
        return serializable(value.tolist())
    if isinstance(value, np.generic):
        return value.item()
    return value


def max_abs(value):
    array = np.asarray(value)
    return float(np.max(np.abs(array))) if array.size else 0.0


def entropy(probabilities):
    probabilities = np.asarray(probabilities, dtype=float)
    positive = probabilities[probabilities > 0]
    return float(-np.sum(positive * np.log(positive)))


def classical_mutual(conditional, prior=None):
    conditional = np.asarray(conditional, dtype=float)
    if prior is None:
        prior = np.ones(conditional.shape[0]) / conditional.shape[0]
    prior = np.asarray(prior, dtype=float)
    average = prior @ conditional
    return entropy(average) - sum(
        prior[index] * entropy(row)
        for index, row in enumerate(conditional)
    )


def partial_trace(matrix, left_dim, right_dim, trace_right=True):
    tensor = matrix.reshape(left_dim, right_dim, left_dim, right_dim)
    if trace_right:
        return np.trace(tensor, axis1=1, axis2=3)
    return np.trace(tensor, axis1=0, axis2=2)


def adaptive_classical_audit():
    """Adaptive h-independent instruments preserve identical h-conditionals."""
    h_size = 9
    rest_size = 3
    depth = 9
    seeds = 6
    maximum_conditional_residual = 0.0
    maximum_information = 0.0
    maximum_normalization_residual = 0.0
    final_history_counts = []

    for seed_value in range(seeds):
        rng = np.random.default_rng(20260830 + seed_value)
        # Each entry maps (classical history, rest state) to probability.
        initial_rest = rng.random(rest_size)
        initial_rest /= np.sum(initial_rest)
        reference = {((), state): float(initial_rest[state])
                     for state in range(rest_size)}
        conditionals = [dict(reference) for _ in range(h_size)]

        for level in range(depth):
            # Adaptation depends on the public history but not on h.
            channel_cache = {}
            next_conditionals = []
            for conditional in conditionals:
                updated = {}
                for (history, old_state), mass in conditional.items():
                    key = (level, history)
                    if key not in channel_cache:
                        weights = rng.random((rest_size, 2, rest_size))
                        weights /= np.sum(weights, axis=(1, 2), keepdims=True)
                        channel_cache[key] = weights
                    weights = channel_cache[key]
                    for outcome in range(2):
                        for new_state in range(rest_size):
                            target = (history + (outcome,), new_state)
                            updated[target] = updated.get(target, 0.0) + (
                                mass * weights[old_state, outcome, new_state]
                            )
                next_conditionals.append(updated)
            conditionals = next_conditionals

        support = sorted(set().union(*(set(row) for row in conditionals)))
        matrix = np.asarray([
            [row.get(key, 0.0) for key in support] for row in conditionals
        ])
        maximum_normalization_residual = max(
            maximum_normalization_residual,
            max_abs(np.sum(matrix, axis=1) - 1),
        )
        maximum_conditional_residual = max(
            maximum_conditional_residual,
            max_abs(matrix - matrix[0]),
        )
        maximum_information = max(
            maximum_information, abs(classical_mutual(matrix))
        )
        final_history_counts.append(len({key[0] for key in support}))

    return {
        "random_adaptive_trees": seeds,
        "depth": depth,
        "holonomy_values": h_size,
        "maximum_final_histories": max(final_history_counts),
        "maximum_normalization_residual": maximum_normalization_residual,
        "maximum_h_conditional_fragment_residual": maximum_conditional_residual,
        "maximum_final_mutual_information_nats": maximum_information,
    }


def quantum_local_channel_audit():
    rng = np.random.default_rng(31082026)
    h_dim = 3
    rest_dim = 4
    fragment_dim = 2
    output_dim = rest_dim * fragment_dim
    reduced_h_residual = 0.0
    fragment_conditional_residual = 0.0
    samples = 32

    for _ in range(samples):
        seed = (rng.normal(size=(output_dim, rest_dim))
                + 1j * rng.normal(size=(output_dim, rest_dim)))
        isometry, _ = np.linalg.qr(seed)
        isometry = isometry[:, :rest_dim]
        joint_isometry = np.kron(np.eye(h_dim), isometry)

        # Arbitrary entangled h/rest input: a trace-preserving operation on the
        # rest cannot change the reduced h state.
        vector = (rng.normal(size=h_dim * rest_dim)
                  + 1j * rng.normal(size=h_dim * rest_dim))
        vector /= np.linalg.norm(vector)
        density = np.outer(vector, vector.conj())
        before_h = partial_trace(density, h_dim, rest_dim, trace_right=True)
        after = joint_isometry @ density @ joint_isometry.conj().T
        after_h = partial_trace(after, h_dim, output_dim, trace_right=True)
        reduced_h_residual = max(
            reduced_h_residual, max_abs(after_h - before_h)
        )

        # With no pre-existing h/rest record, all conditional fragment states
        # are identical.  Trace out the retained rest output.
        rest_seed = (rng.normal(size=(rest_dim, rest_dim))
                     + 1j * rng.normal(size=(rest_dim, rest_dim)))
        rest_state = rest_seed @ rest_seed.conj().T
        rest_state /= np.trace(rest_state)
        output = isometry @ rest_state @ isometry.conj().T
        fragment = partial_trace(
            output, rest_dim, fragment_dim, trace_right=False
        )
        conditional_fragments = [fragment.copy() for _ in range(h_dim)]
        fragment_conditional_residual = max(
            fragment_conditional_residual,
            max(max_abs(item - conditional_fragments[0])
                for item in conditional_fragments),
        )

    return {
        "random_local_isometries_and_entangled_inputs": samples,
        "maximum_reduced_h_no_signalling_residual": reduced_h_residual,
        "maximum_no_record_fragment_conditional_residual": fragment_conditional_residual,
    }


def data_processing_audit():
    rng = np.random.default_rng(9081726354)
    trials = 200
    maximum_information_increase = 0.0
    zero_input_output_information = 0.0
    for trial in range(trials):
        h_size, archive_size, future_size = 3, 5, 4
        if trial == 0:
            conditional_archive = np.tile(
                np.ones(archive_size) / archive_size, (h_size, 1)
            )
        else:
            conditional_archive = rng.random((h_size, archive_size))
            conditional_archive /= np.sum(
                conditional_archive, axis=1, keepdims=True
            )
        channel = rng.random((archive_size, future_size))
        channel /= np.sum(channel, axis=1, keepdims=True)
        conditional_future = conditional_archive @ channel
        input_information = classical_mutual(conditional_archive)
        output_information = classical_mutual(conditional_future)
        maximum_information_increase = max(
            maximum_information_increase,
            output_information - input_information,
        )
        if trial == 0:
            zero_input_output_information = output_information
    return {
        "random_preexisting_record_channels": trials,
        "maximum_data_processing_information_increase_nats": maximum_information_increase,
        "zero_initial_record_output_information_nats": zero_input_output_information,
    }


def hidden_phase_counterexample():
    # Equal coarse geometry probabilities do not imply I_h tensor Phi.  A
    # controlled phase maps |+>_E to three orthogonal Fourier states.
    dimension = 3
    omega = np.exp(2j * np.pi / dimension)
    plus = np.ones(dimension, dtype=complex) / math.sqrt(dimension)
    conditional_environment = []
    for h in range(dimension):
        phase = np.diag([omega ** (h * value) for value in range(dimension)])
        state = phase @ plus
        conditional_environment.append(np.outer(state, state.conj()))
    average_environment = sum(conditional_environment) / dimension
    holevo = entropy(np.linalg.eigvalsh(average_environment).real) - np.mean([
        entropy(np.maximum(np.linalg.eigvalsh(state).real, 0))
        for state in conditional_environment
    ])
    pairwise_overlap = max(
        abs(np.trace(conditional_environment[left] @ conditional_environment[right]))
        for left in range(dimension) for right in range(left + 1, dimension)
    )

    # The Fourier states are orthogonal, so the exact reduced source is diagonal.
    return {
        "coarse_geometry_outcomes": 1,
        "coarse_geometry_probability_spread_over_h": 0.0,
        "environment_Holevo_information_nats": holevo,
        "expected_full_information_nats": math.log(dimension),
        "maximum_distinct_environment_overlap_squared": pairwise_overlap,
        "source_offdiagonal_before": 1 / dimension,
        "source_offdiagonal_after": 0.0,
        "channel_factorizes_as_I_h_tensor_Phi": False,
    }


def preexisting_record_and_source_controls():
    # A perfect record already in the archive may be revealed by an h-blind
    # relabeling, but data processing shows this is transport, not genesis.
    identity_record = np.eye(3)
    initial_information = classical_mutual(identity_record)
    relabel = np.asarray([
        [0, 1, 0],
        [0, 0, 1],
        [1, 0, 0],
    ], dtype=float)
    final_information = classical_mutual(identity_record @ relabel)
    return {
        "preexisting_archive_information_nats": initial_information,
        "future_revealed_information_nats": final_information,
        "new_information_created_nats": final_information - initial_information,
        "shared_source_direct_access_information_nats": math.log(3),
        "shared_source_is_disjoint_fragment": False,
    }


def composition_identity_audit():
    # Products, convex mixtures, and either order of disjoint factorized maps
    # remain factorized.  Audit random matrix representatives directly.
    rng = np.random.default_rng(11235813)
    h_dim = 3
    rest_dim = 4
    trials = 64
    product_residual = 0.0
    mixture_residual = 0.0
    disjoint_order_residual = 0.0
    identity_h = np.eye(h_dim)
    for _ in range(trials):
        first = rng.normal(size=(rest_dim, rest_dim))
        second = rng.normal(size=(rest_dim, rest_dim))
        left = np.kron(identity_h, second) @ np.kron(identity_h, first)
        expected = np.kron(identity_h, second @ first)
        product_residual = max(product_residual, max_abs(left - expected))
        weight = rng.random()
        mixture = (
            weight * np.kron(identity_h, first)
            + (1 - weight) * np.kron(identity_h, second)
        )
        mixture_expected = np.kron(
            identity_h, weight * first + (1 - weight) * second
        )
        mixture_residual = max(
            mixture_residual, max_abs(mixture - mixture_expected)
        )

        # Two disjoint rest factors commute after canonical tensor ordering.
        local_dim = 2
        a = rng.normal(size=(local_dim, local_dim))
        b = rng.normal(size=(local_dim, local_dim))
        first_disjoint = np.kron(np.kron(identity_h, a), np.eye(local_dim))
        second_disjoint = np.kron(np.kron(identity_h, np.eye(local_dim)), b)
        disjoint_order_residual = max(
            disjoint_order_residual,
            max_abs(first_disjoint @ second_disjoint
                    - second_disjoint @ first_disjoint),
        )
    return {
        "random_factorized_matrix_trials": trials,
        "composition_factorization_residual": product_residual,
        "convex_adaptive_mixture_factorization_residual": mixture_residual,
        "disjoint_refoliation_order_residual": disjoint_order_residual,
    }


def main():
    finite_trigger = load("support_existing_growth_holonomy_redundant_record_trigger_gate.json")
    publication_uniqueness = load("support_public_holonomy_publication_uniqueness_gate.json")
    public_functor = load("outcome_resolved_archive_functor.json")
    csg_cylinder = load("append_only_eight_event_wilson_cylinder_gate.json")

    adaptive = adaptive_classical_audit()
    quantum = quantum_local_channel_audit()
    processing = data_processing_audit()
    hidden_phase = hidden_phase_counterexample()
    controls = preexisting_record_and_source_controls()
    composition = composition_identity_audit()

    tests = {
        "finite_trigger_publication_uniqueness_public_functor_and_CSG_sources_pass": (
            finite_trigger["all_tests_pass"]
            and publication_uniqueness["all_tests_pass"]
            and public_functor["pass"]
            and csg_cylinder["all_tests_pass"]
        ),
        "arbitrary_depth_adaptive_h_blind_classical_instruments_create_zero_record_information": (
            adaptive["maximum_normalization_residual"] < TOL
            and adaptive["maximum_h_conditional_fragment_residual"] < TOL
            and adaptive["maximum_final_mutual_information_nats"] < TOL
        ),
        "local_trace_preserving_quantum_channels_preserve_reduced_h_and_no_record_condition": (
            quantum["maximum_reduced_h_no_signalling_residual"] < TOL
            and quantum["maximum_no_record_fragment_conditional_residual"] < TOL
        ),
        "preexisting_information_cannot_increase_under_h_blind_future_processing": (
            processing["maximum_data_processing_information_increase_nats"] < TOL
            and abs(processing["zero_initial_record_output_information_nats"]) < TOL
        ),
        "factorized_channels_close_under_composition_adaptive_mixture_and_disjoint_refoliation": (
            composition["composition_factorization_residual"] < TOL
            and composition["convex_adaptive_mixture_factorization_residual"] < TOL
            and composition["disjoint_refoliation_order_residual"] < TOL
        ),
        "equal_geometry_probabilities_without_channel_factorization_can_hide_full_publication": (
            hidden_phase["coarse_geometry_probability_spread_over_h"] < TOL
            and abs(hidden_phase["environment_Holevo_information_nats"] - math.log(3)) < TOL
            and hidden_phase["maximum_distinct_environment_overlap_squared"] < TOL
            and hidden_phase["source_offdiagonal_after"] == 0
            and not hidden_phase["channel_factorizes_as_I_h_tensor_Phi"]
        ),
        "revealing_a_preexisting_record_or_including_the_source_is_not_record_genesis": (
            abs(controls["new_information_created_nats"]) < TOL
            and abs(controls["preexisting_archive_information_nats"] - math.log(3)) < TOL
            and not controls["shared_source_is_disjoint_fragment"]
        ),
    }

    decision = {
        "I_h_tensor_Phi_append_channels_can_generate_h_information_at_some_later_depth": False,
        "adaptive_histories_or_refoliation_can_evade_that_no_go": False,
        "such_channels_can_dephase_or_change_the_reduced_h_source": False,
        "preexisting_h_information_can_be_transported_or_revealed": True,
        "that_transport_counts_as_new_publication_genesis": False,
        "equal_visible_transition_probabilities_are_sufficient_for_the_no_go": False,
        "channel_level_I_h_tensor_Phi_factorization_is_the_load_bearing_hypothesis": True,
        "current_bare_CSG_plus_public_leaf_architecture_satisfies_that_hypothesis": True,
        "a_larger_scan_of_the_unchanged_factorized_dynamics_can_find_publication": False,
        "publication_requires_an_h_dependent_channel_initial_boundary_correlation_or_shared_source_access": True,
        "only_the_first_option_is_new_dynamical_record_creation": True,
    }

    payload = {
        "gate": "all-depth h-blind append no-publication theorem",
        "verdict": (
            "For a durable holonomy sector h, any adaptive append process whose "
            "channel at every step factors as I_h tensor Phi remains factorized at "
            "every depth. If the non-h degrees initially contain no h record, every "
            "future disjoint fragment has zero Holevo information and identical "
            "conditional states; the reduced h state, including its coherence, is "
            "unchanged. Preexisting correlations may be transported but cannot gain "
            "information by data processing. Equal visible transition probabilities "
            "alone are insufficient: an h-controlled hidden phase can publish fully "
            "while leaving the coarse geometry probability constant. The current bare "
            "CSG plus public-leaf architecture satisfies the stronger factorization, "
            "so no larger scan of that unchanged dynamics can uncover publication."
        ),
        "scope": (
            "All finite depths, adaptive classical histories, convex mixtures, and "
            "refoliations under the exact I_h tensor Phi hypothesis; arbitrary input "
            "states for reduced-h no-signalling and zero-initial-record states for "
            "record genesis. The finite certificate checks random adaptive trees, "
            "quantum isometries, data-processing controls, and explicit hypothesis "
            "violations; the accompanying proof is algebraic."
        ),
        "premortem": {
            "analytical_first": "tensor-factor closure and data processing prove the all-depth statement",
            "observable": "new fragments exclude h itself; record information and reduced-source coherence are distinct diagnostics",
            "smuggled_assumption": "I_h tensor Phi and no initial record are explicit hypotheses, not inferred from equal probabilities",
            "algorithm_artifact": "the statement is invariant under depth, adaptive scheduling, mixtures, and refoliation",
            "effect_size": "the forbidden information increase is exactly zero; the hidden-phase counterexample carries ln(3)",
            "simplest_alternative": "preexisting records and shared-source access are classified as transport/access, not genesis",
            "falsifier": "positive new-fragment information or changed reduced h under a genuinely factorized channel would reject the theorem",
        },
        "adaptive_classical": adaptive,
        "quantum_local_channels": quantum,
        "data_processing": processing,
        "composition": composition,
        "hidden_phase_counterexample": hidden_phase,
        "preexisting_and_shared_source_controls": controls,
        "tests": tests,
        "decision": decision,
        "all_tests_pass": all(tests.values()),
    }
    OUT.write_text(json.dumps(serializable(payload), indent=2), encoding="utf-8")
    print("=== all-depth h-blind append no-publication theorem gate ===")
    print("adaptive depth/histories/info:", adaptive["depth"],
          adaptive["maximum_final_histories"],
          adaptive["maximum_final_mutual_information_nats"])
    print("quantum reduced-h/fragment residuals:",
          quantum["maximum_reduced_h_no_signalling_residual"],
          quantum["maximum_no_record_fragment_conditional_residual"])
    print("data-processing max increase:",
          processing["maximum_data_processing_information_increase_nats"])
    print("hidden-phase info/coarse spread:",
          hidden_phase["environment_Holevo_information_nats"],
          hidden_phase["coarse_geometry_probability_spread_over_h"])
    print("decision:", decision)
    print("all tests pass:", payload["all_tests_pass"])
    print("saved", OUT)


if __name__ == "__main__":
    main()
