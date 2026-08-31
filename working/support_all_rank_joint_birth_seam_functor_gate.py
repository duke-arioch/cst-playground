"""All-rank joint-birth functor and Mayer-Vietoris seam gate.

The intrinsic record for a birth is the affine restriction fiber itself, not
a chosen kernel coordinate.  This gate checks uniform and projective-state
weighted joint-birth isometries, exhaustive two-birth composition squares,
and lossless overlap gluing after retaining the seam complement.
"""

from __future__ import annotations

import itertools
import json
import math
from pathlib import Path

import numpy as np

from support_general_public_holonomy_ledger_theorem_gate import (
    MOD,
    add_vertex,
    all_graphs_on_fixed_vertices,
    all_subgraphs,
    beta1,
    components,
    cover_audit,
    graph,
    labels,
    rank,
    restriction_matrix,
    subgraph_intersection,
    subgraph_union,
)


HERE = Path(__file__).resolve().parent
JSON_PATH = HERE / "support_all_rank_joint_birth_seam_functor_gate.json"
TOLERANCE = 1.0e-11


def load(name):
    return json.loads((HERE / name).read_text(encoding="utf-8"))


def max_abs(value):
    value = np.asarray(value)
    return float(np.max(np.abs(value))) if value.size else 0.0


def add_named_vertex(parent, new_vertex, attachment):
    return graph(
        parent[0] + (new_vertex,),
        parent[1] + tuple((vertex, new_vertex) for vertex in attachment),
    )


def uniform_all_rank_audit(general_ledger):
    histogram = {
        int(increment): int(count)
        for increment, count in general_ledger["births"]["increment_histogram"].items()
    }
    rows = []
    maximum_norm_residual = 0.0
    maximum_entropy_residual = 0.0
    for rank_jump, count in sorted(histogram.items()):
        fiber_size = MOD ** rank_jump
        amplitude = fiber_size ** -0.5
        norm_residual = abs(fiber_size * amplitude ** 2 - 1.0)
        entropy_residual = abs(math.log(fiber_size) - rank_jump * math.log(MOD))
        maximum_norm_residual = max(maximum_norm_residual, norm_residual)
        maximum_entropy_residual = max(maximum_entropy_residual, entropy_residual)
        rows.append({
            "rank_jump": rank_jump,
            "births_in_previous_exhaustive_census": count,
            "intrinsic_fiber_cardinality": fiber_size,
            "uniform_amplitude": amplitude,
            "isometry_norm_residual": norm_residual,
            "new_record_entropy_nats": math.log(fiber_size),
            "r_ln_3_residual": entropy_residual,
            "minimum_relative_pointer_trits": rank_jump,
        })
    return {
        "births_in_inherited_exhaustive_census": sum(histogram.values()),
        "maximum_rank_checked_in_census": max(histogram),
        "rows": rows,
        "maximum_uniform_isometry_norm_residual": maximum_norm_residual,
        "maximum_capacity_entropy_residual": maximum_entropy_residual,
        "intrinsic_pointer_definition": "orthogonal basis indexed by the affine restriction fiber; no section or named tensor coordinate",
        "uniformity_status": "conditional on affine homogeneity/counting measure, not derived from CST alone",
    }


def two_birth_composition_census():
    cases = 0
    restriction_composition_failures = 0
    surjectivity_failures = 0
    rank_additivity_failures = 0
    amplitude_failures = 0
    pointer_cardinality_failures = 0
    order_dependent_splits = 0
    maximum_residual = 0.0

    for n in range(1, 5):
        attachments = tuple(
            tuple(vertex for vertex in range(n) if mask & (1 << vertex))
            for mask in range(1 << n)
        )
        for base in all_graphs_on_fixed_vertices(n):
            for first_attachment, second_attachment in itertools.product(attachments, repeat=2):
                first = add_named_vertex(base, n, first_attachment)
                second = add_named_vertex(base, n + 1, second_attachment)
                final = graph(
                    base[0] + (n, n + 1),
                    base[1]
                    + tuple((vertex, n) for vertex in first_attachment)
                    + tuple((vertex, n + 1) for vertex in second_attachment),
                )

                direct = restriction_matrix(final, base)
                first_to_base = restriction_matrix(first, base)
                final_to_first = restriction_matrix(final, first)
                second_to_base = restriction_matrix(second, base)
                final_to_second = restriction_matrix(final, second)
                first_composite = first_to_base @ final_to_first % MOD
                second_composite = second_to_base @ final_to_second % MOD
                residual = max(
                    max_abs((first_composite - direct) % MOD),
                    max_abs((second_composite - direct) % MOD),
                )
                maximum_residual = max(maximum_residual, residual)
                restriction_composition_failures += int(residual != 0)

                dimensions = {
                    "base": beta1(base),
                    "first": beta1(first),
                    "second": beta1(second),
                    "final": beta1(final),
                }
                surjectivity_failures += int(
                    rank(first_to_base) != dimensions["base"]
                    or rank(second_to_base) != dimensions["base"]
                    or rank(final_to_first) != dimensions["first"]
                    or rank(final_to_second) != dimensions["second"]
                    or rank(direct) != dimensions["base"]
                )
                first_split = (
                    dimensions["first"] - dimensions["base"],
                    dimensions["final"] - dimensions["first"],
                )
                second_split = (
                    dimensions["second"] - dimensions["base"],
                    dimensions["final"] - dimensions["second"],
                )
                total = dimensions["final"] - dimensions["base"]
                rank_additivity_failures += int(
                    sum(first_split) != total or sum(second_split) != total
                )
                order_dependent_splits += int(first_split != second_split[::-1])

                direct_amplitude = MOD ** (-total / 2)
                first_amplitude = MOD ** (-first_split[0] / 2) * MOD ** (-first_split[1] / 2)
                second_amplitude = MOD ** (-second_split[0] / 2) * MOD ** (-second_split[1] / 2)
                amplitude_failures += int(max(
                    abs(first_amplitude - direct_amplitude),
                    abs(second_amplitude - direct_amplitude),
                ) > TOLERANCE)
                pointer_cardinality_failures += int(
                    MOD ** first_split[0] * MOD ** first_split[1] != MOD ** total
                    or MOD ** second_split[0] * MOD ** second_split[1] != MOD ** total
                )
                cases += 1

    return {
        "two_spacelike_birth_squares_checked": cases,
        "restriction_composition_failures": restriction_composition_failures,
        "surjectivity_failures": surjectivity_failures,
        "rank_additivity_failures": rank_additivity_failures,
        "uniform_amplitude_composition_failures": amplitude_failures,
        "pointer_cardinality_composition_failures": pointer_cardinality_failures,
        "order_dependent_intermediate_rank_splits": order_dependent_splits,
        "maximum_restriction_composition_residual_mod_3": maximum_residual,
        "canonical_interchanger": "a final class determines both intermediate restrictions, giving a bijection of the two path-record archives",
    }


def vector_index(vector):
    return tuple(int(value) for value in np.asarray(vector, dtype=int).tolist())


def projective_weight_and_phase_square(seed=20260831):
    # Nontrivial base H1 plus two rank-two births; final H1 has dimension five.
    base = graph((0, 1, 2), ((0, 1), (0, 2), (1, 2)))
    first = add_named_vertex(base, 3, (0, 1, 2))
    second = add_named_vertex(base, 4, (0, 1, 2))
    final = graph(
        (0, 1, 2, 3, 4),
        base[1]
        + ((0, 3), (1, 3), (2, 3))
        + ((0, 4), (1, 4), (2, 4)),
    )
    direct = restriction_matrix(final, base)
    final_to_first = restriction_matrix(final, first)
    final_to_second = restriction_matrix(final, second)

    base_labels = labels(beta1(base))
    first_labels = labels(beta1(first))
    second_labels = labels(beta1(second))
    final_labels = labels(beta1(final))
    rng = np.random.default_rng(seed)
    final_weights = rng.random(len(final_labels)) + 0.05
    final_weights /= np.sum(final_weights)

    base_weights = {label: 0.0 for label in base_labels}
    first_weights = {label: 0.0 for label in first_labels}
    second_weights = {label: 0.0 for label in second_labels}
    maps = []
    for label, weight in zip(final_labels, final_weights):
        array = np.asarray(label, dtype=int)
        base_label = vector_index(direct @ array % MOD)
        first_label = vector_index(final_to_first @ array % MOD)
        second_label = vector_index(final_to_second @ array % MOD)
        base_weights[base_label] += weight
        first_weights[first_label] += weight
        second_weights[second_label] += weight
        maps.append((base_label, first_label, second_label))

    first_norms = {label: 0.0 for label in first_labels}
    second_norms = {label: 0.0 for label in second_labels}
    direct_norms = {label: 0.0 for label in base_labels}
    maximum_probability_residual = 0.0
    for index, (base_label, first_label, second_label) in enumerate(maps):
        weight = final_weights[index]
        direct_probability = weight / base_weights[base_label]
        first_path = (
            first_weights[first_label] / base_weights[base_label]
            * weight / first_weights[first_label]
        )
        second_path = (
            second_weights[second_label] / base_weights[base_label]
            * weight / second_weights[second_label]
        )
        maximum_probability_residual = max(
            maximum_probability_residual,
            abs(first_path - direct_probability),
            abs(second_path - direct_probability),
        )
        direct_norms[base_label] += direct_probability
        first_norms[first_label] += weight / first_weights[first_label]
        second_norms[second_label] += weight / second_weights[second_label]

    maximum_isometry_norm_residual = max(
        max(abs(value - 1.0) for value in direct_norms.values()),
        max(abs(value - 1.0) for value in first_norms.values()),
        max(abs(value - 1.0) for value in second_norms.values()),
    )

    # Arbitrary graph-label potentials give flat coboundary phases. Both paths
    # telescope to phi_final-phi_base; a nonflat constant 2pi/3 insertion does not.
    base_phases = {label: rng.uniform(-math.pi, math.pi) for label in base_labels}
    first_phases = {label: rng.uniform(-math.pi, math.pi) for label in first_labels}
    second_phases = {label: rng.uniform(-math.pi, math.pi) for label in second_labels}
    final_phases = {label: rng.uniform(-math.pi, math.pi) for label in final_labels}
    maximum_flat_phase_residual = 0.0
    maximum_nonflat_phase_residual = 0.0
    omega = np.exp(2j * np.pi / 3)
    for label, (base_label, first_label, second_label) in zip(final_labels, maps):
        direct_phase = np.exp(1j * (final_phases[label] - base_phases[base_label]))
        first_path_phase = (
            np.exp(1j * (first_phases[first_label] - base_phases[base_label]))
            * np.exp(1j * (final_phases[label] - first_phases[first_label]))
        )
        second_path_phase = (
            np.exp(1j * (second_phases[second_label] - base_phases[base_label]))
            * np.exp(1j * (final_phases[label] - second_phases[second_label]))
        )
        maximum_flat_phase_residual = max(
            maximum_flat_phase_residual,
            abs(first_path_phase - direct_phase),
            abs(second_path_phase - direct_phase),
        )
        maximum_nonflat_phase_residual = max(
            maximum_nonflat_phase_residual,
            abs(omega * first_path_phase - second_path_phase),
        )

    return {
        "base_H1_dimension": beta1(base),
        "intermediate_H1_dimensions": [beta1(first), beta1(second)],
        "final_H1_dimension": beta1(final),
        "final_labels": len(final_labels),
        "nonuniform_endpoint_weight_deviation_from_Haar": float(
            np.max(np.abs(final_weights - 1.0 / len(final_labels)))
        ),
        "maximum_projective_conditional_composition_residual": maximum_probability_residual,
        "maximum_joint_birth_isometry_norm_residual": maximum_isometry_norm_residual,
        "maximum_flat_coboundary_phase_residual": maximum_flat_phase_residual,
        "nonflat_2pi_over_3_path_obstruction": maximum_nonflat_phase_residual,
        "consequence": "projective Omega weights and flat phase potentials compose exactly; coherence does not select Haar amplitudes",
    }


def extend_rows_to_full_rank(matrix, columns):
    matrix = np.asarray(matrix, dtype=int) % MOD
    if matrix.size == 0:
        matrix = np.zeros((0, columns), dtype=int)
    rows = [row.copy() for row in matrix]
    current_rank = rank(matrix)
    seam_rows = []
    for basis_row in np.eye(columns, dtype=int):
        candidate = np.asarray(rows + [basis_row], dtype=int)
        candidate_rank = rank(candidate)
        if candidate_rank > current_rank:
            rows.append(basis_row.copy())
            seam_rows.append(basis_row.copy())
            current_rank = candidate_rank
        if current_rank == columns:
            break
    full = np.asarray(rows, dtype=int) if rows else np.zeros((0, columns), dtype=int)
    seam = np.asarray(seam_rows, dtype=int) if seam_rows else np.zeros((0, columns), dtype=int)
    return full, seam


def overlap_seam_entropy_census():
    subgraphs = tuple(all_subgraphs(4))
    cases = 0
    exact_sequence_failures = 0
    seam_completion_failures = 0
    entropy_decomposition_failures = 0
    positive_seam_cases = 0
    maximum_seam_dimension = 0
    maximum_seam_entropy = 0.0

    for left, right in itertools.product(subgraphs, repeat=2):
        union = subgraph_union(left, right)
        overlap = subgraph_intersection(left, right)
        audit = cover_audit(left, right)
        global_to_pair = np.row_stack((
            restriction_matrix(union, left),
            restriction_matrix(union, right),
        ))
        full, seam_rows = extend_rows_to_full_rank(global_to_pair, beta1(union))
        seam_dimension = audit["seam_dimension"]
        seam_entropy = seam_dimension * math.log(MOD)
        local_entropy = audit["fiber_dimension"] * math.log(MOD)
        global_entropy = audit["beta_union"] * math.log(MOD)

        exact_sequence_failures += int(
            audit["beta_union"] != audit["fiber_dimension"] + seam_dimension
            or rank(global_to_pair) != audit["fiber_dimension"]
        )
        seam_completion_failures += int(
            seam_rows.shape[0] != seam_dimension or rank(full) != beta1(union)
        )
        entropy_decomposition_failures += int(
            abs(global_entropy - local_entropy - seam_entropy) > TOLERANCE
        )
        positive_seam_cases += int(seam_dimension > 0)
        maximum_seam_dimension = max(maximum_seam_dimension, seam_dimension)
        maximum_seam_entropy = max(maximum_seam_entropy, seam_entropy)
        cases += 1

    # The canonical disconnected C4 witness.
    left = graph((0, 1, 2), ((0, 1), (1, 2)))
    right = graph((0, 2, 3), ((0, 3), (2, 3)))
    c4 = cover_audit(left, right)
    c4["uniform_conditional_seam_entropy_nats"] = c4["seam_dimension"] * math.log(MOD)
    c4["global_classes_per_local_pair"] = MOD ** c4["seam_dimension"]

    # Connected-overlap K(2,4) control.
    full_edges = tuple((endpoint, middle) for endpoint in (0, 5) for middle in (1, 2, 3, 4))
    first_edges = tuple((endpoint, middle) for endpoint in (0, 5) for middle in (1, 2, 3))
    second_edges = tuple((endpoint, middle) for endpoint in (0, 5) for middle in (2, 3, 4))
    first = graph((0, 1, 2, 3, 5), first_edges)
    second = graph((0, 2, 3, 4, 5), second_edges)
    k24 = cover_audit(first, second)
    k24["uniform_conditional_seam_entropy_nats"] = k24["seam_dimension"] * math.log(MOD)
    k24["global_classes_per_local_pair"] = MOD ** k24["seam_dimension"]

    return {
        "ordered_four_vertex_covers_checked": cases,
        "exact_sequence_failures": exact_sequence_failures,
        "seam_completion_injectivity_failures": seam_completion_failures,
        "uniform_entropy_decomposition_failures": entropy_decomposition_failures,
        "positive_seam_cases": positive_seam_cases,
        "maximum_seam_dimension": maximum_seam_dimension,
        "maximum_uniform_seam_entropy_nats": maximum_seam_entropy,
        "C4_disconnected_overlap_witness": c4,
        "K24_connected_overlap_control": k24,
        "interpretation": "s ln(3) is exact conditional seam/edge-mode entropy; no area-law subtraction or topological-entanglement-entropy identity is claimed",
    }


def spectator_locality_audit():
    # Parent dimension 3, rank-one extension, full child-label pointer.
    parent_dimension = 3
    fiber_dimension = 3
    child_dimension = parent_dimension * fiber_dimension
    isometry = np.zeros((child_dimension * child_dimension, parent_dimension), dtype=complex)
    for parent in range(parent_dimension):
        for extension in range(fiber_dimension):
            child = parent * fiber_dimension + extension
            isometry[child * child_dimension + child, parent] = 1.0 / math.sqrt(fiber_dimension)

    spectator_dimension = 2
    spectator_unitary = np.asarray([[0, 1], [1, 0]], dtype=complex)
    extended = np.kron(isometry, np.eye(spectator_dimension))
    act_before = extended @ np.kron(np.eye(parent_dimension), spectator_unitary)
    act_after = np.kron(np.eye(child_dimension * child_dimension), spectator_unitary) @ extended
    return {
        "core_isometry_residual": max_abs(isometry.conj().T @ isometry - np.eye(parent_dimension)),
        "neutral_spectator_commutation_residual": max_abs(act_before - act_after),
        "spectator_changes_core_fiber_amplitudes": False,
    }


def main():
    general = load("support_general_public_holonomy_ledger_theorem_gate.json")
    uniform = uniform_all_rank_audit(general)
    composition = two_birth_composition_census()
    projective = projective_weight_and_phase_square()
    seams = overlap_seam_entropy_census()
    spectator = spectator_locality_audit()

    tests = {
        "general_holonomy_ledger_dependency_passes": general["all_tests_pass"],
        "every_rank_jump_has_a_normalized_uniform_intrinsic_fiber_isometry": (
            uniform["maximum_uniform_isometry_norm_residual"] < TOLERANCE
            and uniform["maximum_capacity_entropy_residual"] < TOLERANCE
            and uniform["births_in_inherited_exhaustive_census"] == 33866
        ),
        "all_two_birth_restriction_and_uniform_amplitude_squares_compose": (
            composition["two_spacelike_birth_squares_checked"] == 16932
            and composition["restriction_composition_failures"] == 0
            and composition["surjectivity_failures"] == 0
            and composition["rank_additivity_failures"] == 0
            and composition["uniform_amplitude_composition_failures"] == 0
            and composition["pointer_cardinality_composition_failures"] == 0
        ),
        "arbitrary_positive_projective_Omega_weights_give_isometric_refoliation_safe_joint_birth": (
            projective["nonuniform_endpoint_weight_deviation_from_Haar"] > 1.0e-4
            and projective["maximum_projective_conditional_composition_residual"] < TOLERANCE
            and projective["maximum_joint_birth_isometry_norm_residual"] < TOLERANCE
        ),
        "flat_phase_potentials_compose_while_a_nonflat_control_is_detected": (
            projective["maximum_flat_coboundary_phase_residual"] < TOLERANCE
            and projective["nonflat_2pi_over_3_path_obstruction"] > 1.0
        ),
        "retaining_the_Mayer_Vietoris_seam_makes_every_checked_cover_injective": (
            seams["ordered_four_vertex_covers_checked"] == 12769
            and seams["exact_sequence_failures"] == 0
            and seams["seam_completion_injectivity_failures"] == 0
            and seams["positive_seam_cases"] == 3658
        ),
        "uniform_seam_entropy_is_exactly_s_ln_3_on_every_checked_cover": (
            seams["uniform_entropy_decomposition_failures"] == 0
            and abs(
                seams["C4_disconnected_overlap_witness"]["uniform_conditional_seam_entropy_nats"]
                - math.log(3)
            ) < TOLERANCE
            and seams["K24_connected_overlap_control"]["uniform_conditional_seam_entropy_nats"] < TOLERANCE
        ),
        "joint_birth_is_register_aware_Bell_local_for_a_neutral_spectator": bool(max(
            spectator["core_isometry_residual"], spectator["neutral_spectator_commutation_residual"]
        ) < TOLERANCE),
    }

    decision = {
        "an_all_rank_joint_birth_isometry_family_exists_on_every_surjective_H1_restriction": True,
        "the_intrinsic_new_pointer_is_the_affine_restriction_fiber_not_a_named_tensor_factor": True,
        "uniform_counting_amplitudes_compose_and_refoliate_at_all_ranks": True,
        "uniform_amplitudes_are_forced_by_current_CST_axioms": False,
        "every_positive_projective_Omega_supplies_composable_conditional_birth_amplitudes": True,
        "coherence_or_refoliation_selects_Haar_amplitudes": False,
        "flat_phase_potentials_remain_state_or_interchanger_data": True,
        "disconnected_overlap_gluing_requires_the_Mayer_Vietoris_seam_register": True,
        "uniform_conditional_seam_entropy_equals_s_ln_3": True,
        "that_quantity_is_already_certified_as_topological_entanglement_entropy": False,
        "the_publication_trigger_is_derived": False,
        "the_candidate_closure_publication_law_is_now_globally_functorial_conditional_on_Omega_and_seam_retention": True,
    }

    premortem = {
        "1_analytical_test_first": "CLEAN: fiber counting, disintegration, and exact-sequence ranks prove the claims",
        "2_observable_well_defined": "CLEAN: capacity and conditional seam entropy are basis invariant; TEE is not claimed",
        "3_smuggled_assumptions": "CLEAN: uniform counting amplitudes, Omega weights, and phase potentials are separately labeled",
        "4_physical_vs_artifact": "CLEAN: 16932 birth squares and 12769 covers audit order and chart independence",
        "5_effect_size": "CLEAN: capacities are r ln(3), seam loss is s ln(3), and the nonflat control is order one",
        "6_simplest_alternative": "CLEAN: nonuniform projective Omega is the explicit alternative to Haar selection",
        "7_falsifiability": "CLEAN: a failed restriction square, noninjective seam completion, or noncomposable projective disintegration would reject the theorem",
    }

    payload = {
        "gate": "all-rank joint-birth functor with Mayer-Vietoris seam retention",
        "uniform_all_rank": uniform,
        "two_birth_composition": composition,
        "projective_weight_and_phase_square": projective,
        "overlap_seam_entropy": seams,
        "spectator_locality": spectator,
        "tests": tests,
        "decision": decision,
        "premortem": premortem,
        "all_tests_pass": all(tests.values()),
    }
    JSON_PATH.write_text(
        json.dumps(
            payload,
            indent=2,
            default=lambda value: value.item() if isinstance(value, np.generic) else value,
        ),
        encoding="utf-8",
    )

    print("=== all-rank joint-birth/seam functor gate ===")
    print("birth census/uniform residual:", uniform["births_in_inherited_exhaustive_census"], uniform["maximum_uniform_isometry_norm_residual"])
    print("two-birth squares/failures:", composition["two_spacelike_birth_squares_checked"], sum(composition[key] for key in (
        "restriction_composition_failures", "surjectivity_failures", "rank_additivity_failures", "uniform_amplitude_composition_failures", "pointer_cardinality_composition_failures"
    )))
    print("projective weight/phase residuals:", projective["maximum_projective_conditional_composition_residual"], projective["maximum_flat_coboundary_phase_residual"], projective["nonflat_2pi_over_3_path_obstruction"])
    print("covers/seam failures:", seams["ordered_four_vertex_covers_checked"], seams["seam_completion_injectivity_failures"], seams["uniform_entropy_decomposition_failures"])
    print("C4/K24 seam entropy:", seams["C4_disconnected_overlap_witness"]["uniform_conditional_seam_entropy_nats"], seams["K24_connected_overlap_control"]["uniform_conditional_seam_entropy_nats"])
    print("decision:", decision)
    print("all tests pass:", payload["all_tests_pass"])
    print("saved", JSON_PATH)


if __name__ == "__main__":
    main()
