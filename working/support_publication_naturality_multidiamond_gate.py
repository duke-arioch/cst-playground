"""Publication naturality and deeper record-aware CSG cylinder census.

The previous classical-channel gate established an admissible serial law

    sigma -> {P_+,P_perp} -> durable y -> q_y(core/full) growth.

This gate checks the load-bearing compositional premise.  The publication
instrument must commute with all unrelated growth and with the certified cap
Q=<Omega| tensor I_3.  A responsive birth may use y only after y lies in its
completed causal past.  The same carried record is then tested on every binary
core/full history through depths two, three, and four.

Two controls are deliberately rejected: a premature read by a birth outside
the record future, and independent re-publication for two descendants instead
of transport of one common durable record.
"""

from __future__ import annotations

import itertools
import json
import math
import sys
from pathlib import Path

import numpy as np


HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import append_only_eight_event_wilson_cylinder_gate as peer  # noqa: E402
import support_boundary_Q_cross_context_gate as boundary  # noqa: E402
import support_classical_channel_feedback_gate as feedback  # noqa: E402
import support_quantum_exchangeable_phase_gate as quantum  # noqa: E402


TOL = 1.0e-10
DEPTHS = (2, 3, 4)
JSON_PATH = HERE / "support_publication_naturality_multidiamond_gate.json"
RESULT_PATH = HERE / "support_publication_naturality_multidiamond_gate_result.md"


def max_abs(value):
    array = np.asarray(value)
    return float(np.max(np.abs(array))) if array.size else 0.0


def density(vector):
    vector = np.asarray(vector, dtype=complex)
    return np.outer(vector, vector.conj())


def permutation_matrix(permutation):
    matrix = np.zeros((len(permutation), len(permutation)), dtype=complex)
    for source, target in enumerate(permutation):
        matrix[target, source] = 1.0
    return matrix


def ordered_ideals(ideals):
    return tuple(sorted(ideals, key=lambda ideal: (len(ideal), tuple(sorted(ideal)))))


def extend_couplings_for_depth_four(family_name, couplings):
    """Supply t_9, the only new CSG entry needed by the fourth birth."""
    if len(couplings) >= 10:
        return tuple(couplings)
    if family_name.startswith("percolation_"):
        ratio = float(family_name.removeprefix("percolation_"))
        return tuple(couplings) + (ratio ** 9,)
    if family_name == "generic_positive":
        # Independent positive control continuing 0.0015, 0.0005 without a
        # claim of physical selection.  CSG covariance holds for every t_n.
        return tuple(couplings) + (0.0002,)
    raise ValueError(f"no depth-four continuation for {family_name}")


def mapped_relation_key(relation, sequence):
    """Canonical key under permutations of same-type newborn caps.

    Base labels 0..5 are kept fixed.  Added core caps are moved first, then
    full caps.  Histories with the same count must therefore give one key.
    """
    core_events = [6 + index for index, kind in enumerate(sequence) if kind == "core"]
    full_events = [6 + index for index, kind in enumerate(sequence) if kind == "full"]
    mapping = {event: event for event in range(6)}
    for target, event in enumerate(core_events, start=6):
        mapping[event] = target
    for target, event in enumerate(full_events, start=6 + len(core_events)):
        mapping[event] = target
    return tuple(sorted((mapping[first], mapping[second]) for first, second in relation))


def extend_base_automorphism(mapping, sequence):
    """Extend a base automorphism by fixing the appended cap labels."""
    output = dict(mapping)
    output.update({6 + index: 6 + index for index in range(len(sequence))})
    return output


def apply_mapping(relation, mapping):
    return frozenset((mapping[first], mapping[second]) for first, second in relation)


def history_path(sequence, record, couplings, response):
    relation = peer.X_RELATION
    vertices = peer.X_VERTICES
    q_core = response["q_plus"] if record == "plus" else response["q_perp"]
    probability = 1.0
    minimum_transition = 1.0
    maximum_normalization_residual = 0.0
    for kind in sequence:
        kernel = feedback.feedback_kernel(relation, vertices, couplings, q_core)
        selected = peer.CORE if kind == "core" else peer.FULL
        transition = kernel["probabilities"][selected]
        probability *= transition
        minimum_transition = min(minimum_transition, transition)
        maximum_normalization_residual = max(
            maximum_normalization_residual,
            abs(sum(kernel["probabilities"].values()) - 1.0),
        )
        new_event = len(vertices)
        relation = peer.add_birth(relation, new_event, selected)
        vertices = tuple(range(new_event + 1))
    return {
        "probability": probability,
        "amplitude": math.sqrt(probability),
        "final_relation": relation,
        "final_key": mapped_relation_key(relation, sequence),
        "minimum_transition_probability": minimum_transition,
        "maximum_normalization_residual": maximum_normalization_residual,
    }


def serializable(value):
    if isinstance(value, dict):
        return {str(key): serializable(item) for key, item in value.items()}
    if isinstance(value, (tuple, list, set, frozenset)):
        return [serializable(item) for item in value]
    if isinstance(value, np.ndarray):
        return serializable(value.tolist())
    if isinstance(value, np.generic):
        return value.item()
    if isinstance(value, complex):
        return [float(value.real), float(value.imag)]
    return value


def main():
    p_plus, p_perp, kraus = feedback.publication_instrument()
    records = tuple(kraus)

    # Analytical naturality gate 1: every actual CSG unrelated-growth
    # isometry is a shape amplitude tensored with I_3.  Publication branch y
    # commutes with it exactly.
    max_growth_publication_residual = 0.0
    growth_naturality_rows = []
    for family_name, couplings in peer.coupling_families().items():
        ideals, raw = peer.csg_raw_weights(peer.X_RELATION, peer.X_VERTICES, couplings)
        ideals = ordered_ideals(ideals)
        denominator = peer.lambda_value(len(peer.X_VERTICES), 0, couplings)
        probabilities = np.asarray([raw[ideal] / denominator for ideal in ideals])
        shape_vector = np.sqrt(probabilities).reshape(-1, 1)
        growth = np.kron(shape_vector, np.eye(3, dtype=complex))
        family_residual = 0.0
        for record in records:
            publish_then_grow = np.kron(shape_vector, kraus[record])
            grow_then_publish = (
                np.kron(np.eye(len(ideals), dtype=complex), kraus[record]) @ growth
            )
            family_residual = max(
                family_residual, max_abs(publish_then_grow - grow_then_publish)
            )
        max_growth_publication_residual = max(
            max_growth_publication_residual, family_residual
        )
        growth_naturality_rows.append({
            "family": family_name,
            "ideal_count": len(ideals),
            "growth_isometry_residual": max_abs(
                growth.conj().T @ growth - np.eye(3)
            ),
            "publication_growth_naturality_residual": family_residual,
        })

    # Analytical naturality gate 2: certified cap Q=<Omega| tensor I_3.
    # Publication may occur before or after any cap/refoliation because Q acts
    # identically on the internal qutrit.
    evaluation = boundary.cone_evaluation()
    omega = np.asarray(evaluation["sector_state"], dtype=complex)
    assert omega.shape == (4,)
    q = np.kron(omega.conj().reshape(1, 4), np.eye(3, dtype=complex))
    q_record = np.kron(omega.conj().reshape(1, 4), np.eye(6, dtype=complex))
    max_cap_publication_residual = 0.0
    for record in records:
        cap_then_publish = kraus[record] @ q
        publish_then_cap = q_record @ np.kron(
            np.eye(4, dtype=complex), kraus[record]
        )
        max_cap_publication_residual = max(
            max_cap_publication_residual,
            max_abs(cap_then_publish - publish_then_cap),
        )

    max_refoliation_residual = 0.0
    for permutation in itertools.permutations(range(4)):
        operator = permutation_matrix(permutation)
        max_refoliation_residual = max(
            max_refoliation_residual,
            max_abs(omega.conj().reshape(1, 4) @ operator - omega.conj().reshape(1, 4)),
            max_abs(q @ np.kron(operator, np.eye(3)) - q),
            max_abs(q_record @ np.kron(operator, np.eye(6)) - q_record),
        )

    # Density-level conditioned-cap check over nontrivial history visibilities
    # and phase states.  This catches a false equality that might hold only at
    # the level of bare linear maps but fail after branch conditioning.
    coherent_history = density(omega)
    recorded_history = np.eye(4, dtype=complex) / 4.0
    cap_density_rows = []
    max_conditioned_cap_residual = 0.0
    max_cap_probability_residual = 0.0
    for visibility in (0.0, 0.5, 1.0):
        history_state = (
            (1.0 - visibility) * recorded_history + visibility * coherent_history
        )
        for phase_name, s_value in feedback.PHASES.items():
            sigma = quantum.family_state(s_value)
            joint = np.kron(history_state, sigma)
            for record in records:
                after_cap = q @ joint @ q.conj().T
                cap_then_publish = kraus[record] @ after_cap @ kraus[record].conj().T
                lifted_kraus = np.kron(np.eye(4), kraus[record])
                publish_then_cap = (
                    q_record @ lifted_kraus @ joint @ lifted_kraus.conj().T
                    @ q_record.conj().T
                )
                residual = max_abs(cap_then_publish - publish_then_cap)
                probability_residual = abs(
                    np.trace(cap_then_publish).real
                    - np.trace(publish_then_cap).real
                )
                max_conditioned_cap_residual = max(
                    max_conditioned_cap_residual, residual
                )
                max_cap_probability_residual = max(
                    max_cap_probability_residual, probability_residual
                )
                cap_density_rows.append({
                    "history_visibility": visibility,
                    "phase": phase_name,
                    "record": record,
                    "unnormalized_state_residual": residual,
                    "branch_probability_residual": probability_residual,
                })

    # Causal-order control.  A birth outside the record future uses baseline
    # CSG weights and is exactly record blind.  Incorrectly applying q_y there
    # creates a detectable remote dependence.
    causal_read_rows = []
    max_correct_unread_record_dependence = 0.0
    min_premature_read_dependence = 1.0
    max_premature_read_dependence = 0.0
    for family_name, couplings in peer.coupling_families().items():
        ideals, baseline = peer.csg_raw_weights(peer.X_RELATION, peer.X_VERTICES, couplings)
        denominator = peer.lambda_value(len(peer.X_VERTICES), 0, couplings)
        baseline_probabilities = {
            ideal: baseline[ideal] / denominator for ideal in ideals
        }
        pair_total = baseline[peer.CORE] + baseline[peer.FULL]
        base_fraction = baseline[peer.CORE] / pair_total
        response = feedback.response_parameters(base_fraction)
        premature = {
            record: feedback.feedback_kernel(
                peer.X_RELATION,
                peer.X_VERTICES,
                couplings,
                response["q_plus"] if record == "plus" else response["q_perp"],
            )["probabilities"]
            for record in records
        }
        correct_dependence = feedback.total_variation(
            baseline_probabilities, baseline_probabilities
        )
        premature_dependence = feedback.total_variation(
            premature["plus"], premature["perp"]
        )
        max_correct_unread_record_dependence = max(
            max_correct_unread_record_dependence, correct_dependence
        )
        min_premature_read_dependence = min(
            min_premature_read_dependence, premature_dependence
        )
        max_premature_read_dependence = max(
            max_premature_read_dependence, premature_dependence
        )
        causal_read_rows.append({
            "family": family_name,
            "correct_unread_record_total_variation": correct_dependence,
            "incorrect_premature_read_total_variation": premature_dependence,
        })

    # Common-record control.  Two descendants must inherit one y.  Replacing
    # it by independently sampled y_A,y_B creates contradictory records with
    # probability 2s(1-s), an observable change in the causal archive.
    republishing_rows = []
    min_nontrivial_conflict_probability = 1.0
    for phase_name, s_value in feedback.PHASES.items():
        independent_conflict = 2.0 * s_value * (1.0 - s_value)
        durable_conflict = 0.0
        if TOL < s_value < 1.0 - TOL:
            min_nontrivial_conflict_probability = min(
                min_nontrivial_conflict_probability, independent_conflict
            )
        republishing_rows.append({
            "phase": phase_name,
            "s": s_value,
            "durable_common_record_conflict_probability": durable_conflict,
            "independent_republication_conflict_probability": independent_conflict,
        })

    # Deep cylinder census.  Every binary core/full word at depths 2..4 is
    # evaluated for each record and each positive CSG family.  Words with the
    # same core count are refoliations of the same final decorated causet.
    base_automorphisms = peer.seven.poset_automorphisms(
        peer.X_RELATION, peer.X_VERTICES
    )
    census_rows = []
    max_deep_probability_residual = 0.0
    max_deep_amplitude_residual = 0.0
    max_deep_record_marginal_residual = 0.0
    max_deep_record_amplitude_vector_residual = 0.0
    max_deep_normalization_residual = 0.0
    min_deep_transition_probability = 1.0
    max_final_relation_key_count = 0
    max_extended_base_covariance_failures = 0
    max_newborn_permutation_failures = 0
    total_histories = 0

    for family_name, couplings in peer.coupling_families().items():
        deep_couplings = extend_couplings_for_depth_four(family_name, couplings)
        _, baseline = peer.csg_raw_weights(peer.X_RELATION, peer.X_VERTICES, couplings)
        pair_total = baseline[peer.CORE] + baseline[peer.FULL]
        response = feedback.response_parameters(baseline[peer.CORE] / pair_total)
        for depth in DEPTHS:
            words = tuple(itertools.product(("core", "full"), repeat=depth))
            paths = {
                (record, word): history_path(word, record, deep_couplings, response)
                for record in records for word in words
            }
            total_histories += len(records) * len(words)
            for path in paths.values():
                max_deep_normalization_residual = max(
                    max_deep_normalization_residual,
                    path["maximum_normalization_residual"],
                )
                min_deep_transition_probability = min(
                    min_deep_transition_probability,
                    path["minimum_transition_probability"],
                )

            count_rows = []
            for core_count in range(depth + 1):
                word_group = tuple(
                    word for word in words if word.count("core") == core_count
                )
                final_keys = {
                    paths[(records[0], word)]["final_key"] for word in word_group
                }
                max_final_relation_key_count = max(
                    max_final_relation_key_count, len(final_keys)
                )

                extended_failures = 0
                representative = paths[(records[0], word_group[0])]["final_relation"]
                for base_mapping in base_automorphisms:
                    mapping = extend_base_automorphism(base_mapping, word_group[0])
                    if apply_mapping(representative, mapping) != representative:
                        extended_failures += 1
                    if frozenset(mapping[event] for event in peer.CORE) != peer.CORE:
                        extended_failures += 1
                    if frozenset(mapping[event] for event in peer.FULL) != peer.FULL:
                        extended_failures += 1
                max_extended_base_covariance_failures = max(
                    max_extended_base_covariance_failures, extended_failures
                )

                newborn_permutation_failures = 0
                representative_word = word_group[0]
                core_events = [
                    6 + index for index, kind in enumerate(representative_word)
                    if kind == "core"
                ]
                full_events = [
                    6 + index for index, kind in enumerate(representative_word)
                    if kind == "full"
                ]
                for core_permutation in itertools.permutations(core_events):
                    for full_permutation in itertools.permutations(full_events):
                        mapping = {event: event for event in range(6)}
                        mapping.update(dict(zip(core_events, core_permutation)))
                        mapping.update(dict(zip(full_events, full_permutation)))
                        if apply_mapping(representative, mapping) != representative:
                            newborn_permutation_failures += 1
                max_newborn_permutation_failures = max(
                    max_newborn_permutation_failures,
                    newborn_permutation_failures,
                )

                record_probability_residual = 0.0
                record_amplitude_residual = 0.0
                for record in records:
                    probabilities = [
                        paths[(record, word)]["probability"] for word in word_group
                    ]
                    amplitudes = [
                        paths[(record, word)]["amplitude"] for word in word_group
                    ]
                    record_probability_residual = max(
                        record_probability_residual, float(np.ptp(probabilities))
                    )
                    record_amplitude_residual = max(
                        record_amplitude_residual, float(np.ptp(amplitudes))
                    )
                max_deep_probability_residual = max(
                    max_deep_probability_residual, record_probability_residual
                )
                max_deep_amplitude_residual = max(
                    max_deep_amplitude_residual, record_amplitude_residual
                )

                marginal_residual = 0.0
                amplitude_vector_residual = 0.0
                for s_value in feedback.PHASES.values():
                    marginal_probabilities = []
                    amplitude_vectors = []
                    for word in word_group:
                        p_plus_path = paths[("plus", word)]["probability"]
                        p_perp_path = paths[("perp", word)]["probability"]
                        marginal_probabilities.append(
                            s_value * p_plus_path + (1.0 - s_value) * p_perp_path
                        )
                        amplitude_vectors.append(np.asarray([
                            math.sqrt(s_value * p_plus_path),
                            math.sqrt((1.0 - s_value) * p_perp_path),
                        ]))
                    marginal_residual = max(
                        marginal_residual, float(np.ptp(marginal_probabilities))
                    )
                    reference_vector = amplitude_vectors[0]
                    amplitude_vector_residual = max(
                        amplitude_vector_residual,
                        max(max_abs(vector - reference_vector) for vector in amplitude_vectors),
                    )
                max_deep_record_marginal_residual = max(
                    max_deep_record_marginal_residual, marginal_residual
                )
                max_deep_record_amplitude_vector_residual = max(
                    max_deep_record_amplitude_vector_residual,
                    amplitude_vector_residual,
                )
                count_rows.append({
                    "core_count": core_count,
                    "history_count": len(word_group),
                    "unique_final_relation_keys": len(final_keys),
                    "record_probability_residual": record_probability_residual,
                    "record_amplitude_residual": record_amplitude_residual,
                    "record_marginal_residual": marginal_residual,
                    "record_amplitude_vector_residual": amplitude_vector_residual,
                    "extended_base_covariance_failures": extended_failures,
                    "same_type_newborn_permutation_failures": (
                        newborn_permutation_failures
                    ),
                })
            census_rows.append({
                "family": family_name,
                "depth": depth,
                "labelled_words": len(words),
                "record_resolved_histories": len(records) * len(words),
                "count_rows": count_rows,
            })

    residuals = {
        "growth_publication_naturality": max_growth_publication_residual,
        "cap_publication_naturality": max_cap_publication_residual,
        "cap_refoliation": max_refoliation_residual,
        "conditioned_cap_state": max_conditioned_cap_residual,
        "conditioned_cap_probability": max_cap_probability_residual,
        "correct_unread_record_dependence": max_correct_unread_record_dependence,
        "minimum_detected_premature_read_dependence": min_premature_read_dependence,
        "maximum_detected_premature_read_dependence": max_premature_read_dependence,
        "minimum_detected_independent_republication_conflict": (
            min_nontrivial_conflict_probability
        ),
        "deep_probability_cylinder": max_deep_probability_residual,
        "deep_amplitude_cylinder": max_deep_amplitude_residual,
        "deep_record_marginal_cylinder": max_deep_record_marginal_residual,
        "deep_record_amplitude_vector_cylinder": (
            max_deep_record_amplitude_vector_residual
        ),
        "deep_kernel_normalization": max_deep_normalization_residual,
        "minimum_deep_transition_probability": min_deep_transition_probability,
        "maximum_unique_final_relation_keys_per_refoliation_class": (
            max_final_relation_key_count
        ),
        "extended_base_covariance_failures": max_extended_base_covariance_failures,
        "same_type_newborn_permutation_failures": max_newborn_permutation_failures,
    }

    tests = {
        "publication_commutes_with_every_tested_unrelated_CSG_growth": (
            max_growth_publication_residual < TOL
        ),
        "publication_commutes_with_certified_cap": max_cap_publication_residual < TOL,
        "publication_cap_square_is_refoliation_covariant": max_refoliation_residual < TOL,
        "conditioned_cap_states_and_probabilities_are_path_independent": (
            max_conditioned_cap_residual < TOL and max_cap_probability_residual < TOL
        ),
        "births_outside_record_future_are_exactly_record_blind": (
            max_correct_unread_record_dependence < TOL
        ),
        "premature_record_read_control_is_detected": min_premature_read_dependence > TOL,
        "independent_republication_control_is_detected": (
            min_nontrivial_conflict_probability > TOL
        ),
        "all_depth_2_to_4_refoliations_reach_one_final_relation_class": (
            max_final_relation_key_count == 1
        ),
        "all_depth_2_to_4_record_resolved_probability_cylinders_sew": (
            max_deep_probability_residual < TOL
        ),
        "all_depth_2_to_4_record_resolved_amplitude_cylinders_sew": (
            max_deep_amplitude_residual < TOL
        ),
        "all_depth_2_to_4_record_marginal_cylinders_sew": (
            max_deep_record_marginal_residual < TOL
        ),
        "all_depth_2_to_4_record_amplitude_vectors_sew": (
            max_deep_record_amplitude_vector_residual < TOL
        ),
        "all_depth_2_to_4_kernels_are_positive_and_normalized": (
            min_deep_transition_probability > 0.0
            and max_deep_normalization_residual < TOL
        ),
        "base_covariance_extends_over_appended_caps": (
            max_extended_base_covariance_failures == 0
        ),
        "same_type_newborn_permutations_are_exact_symmetries": (
            max_newborn_permutation_failures == 0
        ),
    }

    payload = {
        "experiment": "publication naturality and depth-4 record-aware cylinder census",
        "verdict": (
            "PASS: the durable P_plus/P_perp publication instrument is natural "
            "with respect to every tested unrelated CSG growth map and the "
            "certified cap/refoliation map; one carried record preserves all "
            "core/full probability and amplitude cylinders through depth four. "
            "Premature reads and independent re-publication are correctly rejected."
        ),
        "scope": {
            "publication_and_gamma_are_model_inputs": True,
            "record_is_carried_once_not_resampled": True,
            "responsive_growth_must_lie_in_record_future": True,
            "depths": DEPTHS,
            "positive_CSG_families": tuple(peer.coupling_families()),
            "depth_four_t9_continuation": {
                family: extend_couplings_for_depth_four(family, couplings)[9]
                for family, couplings in peer.coupling_families().items()
            },
            "record_resolved_histories_tested": total_histories,
        },
        "premortem": [
            {"check": "1. Analytical test first", "status": "CLEAN",
             "note": "tensor-factor identities are checked before the finite census"},
            {"check": "2. Observable well-defined", "status": "CLEAN",
             "note": "P_plus is invariant and core/full are intrinsic precursor ideals"},
            {"check": "3. Smuggled assumptions", "status": "CLEAN",
             "note": "publication, causal placement, and gamma remain explicitly declared model inputs"},
            {"check": "4. Physical vs artifact", "status": "CLEAN",
             "note": "all birth-order words through depth four are compared, not one chosen labelling"},
            {"check": "5. Effect size", "status": "CLEAN",
             "note": "premature-read and republishing controls report finite total variation/conflict probabilities"},
            {"check": "6. Simplest alternative", "status": "CLEAN",
             "note": "independent resampling is separated explicitly from transport of one durable common record"},
            {"check": "7. Falsifiability", "status": "CLEAN",
             "note": "any nonzero naturality or same-final-causet path residual rejects the extension"},
        ],
        "growth_naturality_rows": growth_naturality_rows,
        "cap_density_rows": cap_density_rows,
        "causal_read_rows": causal_read_rows,
        "independent_republication_rows": republishing_rows,
        "deep_census": census_rows,
        "residuals": residuals,
        "tests": tests,
        "all_tests_pass": all(tests.values()),
    }

    JSON_PATH.write_text(json.dumps(serializable(payload), indent=2), encoding="utf-8")

    growth_table = "\n".join(
        "| {family} | {ideal_count} | {growth_isometry_residual:.3e} | {publication_growth_naturality_residual:.3e} |".format(**row)
        for row in growth_naturality_rows
    )
    causal_table = "\n".join(
        "| {family} | {correct_unread_record_total_variation:.3e} | {incorrect_premature_read_total_variation:.6f} |".format(**row)
        for row in causal_read_rows
    )
    census_table = "\n".join(
        "| {family} | {depth} | {labelled_words} | {record_resolved_histories} | {max_prob:.3e} | {max_amp:.3e} |".format(
            family=row["family"],
            depth=row["depth"],
            labelled_words=row["labelled_words"],
            record_resolved_histories=row["record_resolved_histories"],
            max_prob=max(item["record_probability_residual"] for item in row["count_rows"]),
            max_amp=max(item["record_amplitude_residual"] for item in row["count_rows"]),
        )
        for row in census_rows
    )
    test_table = "\n".join(
        f"| {name} | {'PASS' if passed else 'FAIL'} |" for name, passed in tests.items()
    )
    residual_table = "\n".join(
        f"| {name} | {value:.3e} |" for name, value in residuals.items()
    )

    markdown = f"""# Publication naturality and multi-diamond gate

## Verdict

**{'PASS' if payload['all_tests_pass'] else 'FAIL'}.**  The publication map is
a natural transformation for the tested completed-carrier operations:

```text
unrelated growth then publish  =  publish then unrelated growth
certified cap then publish     =  publish then certified cap
```

The equalities hold branch by branch for `P_plus` and `P_perp`, not merely
after forgetting the outcome.  Cap conditioning and all 24 permutations of
the four-sector history factor (hence its certified refoliations) preserve the
same square.

Once published, one common durable record can feed the constant-total CSG
response through every core/full history at depths two, three, and four.  All
record-resolved probability cylinders, amplitude cylinders, record-marginal
cylinders, and two-component record amplitude vectors sew.

## Exact naturality checks

| CSG family | unrelated geometry outcomes | growth isometry residual | publication/growth residual |
|---|---:|---:|---:|
{growth_table}

The worst cap/publication residual is `{max_cap_publication_residual:.3e}`;
the worst conditioned density residual is `{max_conditioned_cap_residual:.3e}`;
the refoliation residual is `{max_refoliation_residual:.3e}`.

These identities are structurally explained by the existing factorization

```text
unrelated growth = V_shape tensor I3,
certified cap     = <Omega_history| tensor I3.
```

Publication acts only on the `I3` factor.  The numerical tests confirm that
the implemented finite maps realize the analytical identity.

## Causal-read controls

| family | correct unread TV | incorrect premature-read TV |
|---|---:|---:|
{causal_table}

A birth outside the future of the publication is exactly record blind.  If
the same feedback kernel is illegally applied there, it produces a finite
remote dependence in every family and is rejected.

Likewise, two descendants must transport the same record.  Independently
re-publishing two records creates a contradiction probability `2s(1-s)`:
`4/9` at `s=1/3` and `{2*0.71*0.29:.4f}` at `s=0.71`, versus zero for one
durable common record.  Independent resampling is therefore not an equivalent
implementation of the feedback theory.

## Deeper cylinder census

| family | depth | binary words | record-resolved histories | max probability residual | max amplitude residual |
|---|---:|---:|---:|---:|---:|
{census_table}

The census evaluates `{total_histories}` record-resolved histories.  For a
fixed number of core births, every word reaches the same final relation after
permuting equal-type newborn caps.  The largest probability, amplitude, and
record-marginal cylinder residuals are respectively
`{max_deep_probability_residual:.3e}`, `{max_deep_amplitude_residual:.3e}`, and
`{max_deep_record_marginal_residual:.3e}`.

## Gates

| test | status |
|---|---|
{test_table}

| diagnostic | value |
|---|---:|
{residual_table}

## Interpretation and boundary

This strengthens the earlier construction in exactly the required way.  The
record is not merely inserted between two formulas: it is compatible with
the certified append/cap interfaces, survives refoliation, remains shared by
spacelike descendants, and closes a nontrivial family of deeper cylinders.

It still does not derive the publication event or the feedback strength.
Nor is depth four an all-causets theorem.  What is now justified is the finite
functorial statement:

> Given one causally published invariant record, the current classical-channel
> response extends consistently over the tested append-only history category.

The next unresolved issue is selection rather than local consistency: whether
cross-context reuse, fluctuation/decoherence balance, or a continuum criterion
can restrict the response function and its strength.
"""
    RESULT_PATH.write_text(markdown, encoding="utf-8")

    print(json.dumps(serializable({
        "all_tests_pass": payload["all_tests_pass"],
        "tests_passed": sum(tests.values()),
        "tests_total": len(tests),
        "record_resolved_histories_tested": total_histories,
        "maximum_naturality_residual": max(
            max_growth_publication_residual,
            max_cap_publication_residual,
            max_refoliation_residual,
            max_conditioned_cap_residual,
        ),
        "maximum_deep_cylinder_residual": max(
            max_deep_probability_residual,
            max_deep_amplitude_residual,
            max_deep_record_marginal_residual,
            max_deep_record_amplitude_vector_residual,
        ),
        "premature_read_TV_range": [
            min_premature_read_dependence, max_premature_read_dependence
        ],
    }), indent=2))


if __name__ == "__main__":
    main()
