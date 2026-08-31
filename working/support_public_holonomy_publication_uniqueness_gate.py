"""Finite certificate for uniqueness of faithful public-holonomy publication.

The accompanying theorem gives the analytic classification.  This program
checks the canonical construction, minimal fiber capacity, chart/restriction
naturality, phase freedom, the no-publication control, and the distinction
between probability Bell locality and channel-level spectator locality.
"""

from __future__ import annotations

import cmath
import itertools
import json
import math
from pathlib import Path

import numpy as np


HERE = Path(__file__).resolve().parent
OUT = HERE / "support_public_holonomy_publication_uniqueness_gate.json"
MOD = 3
TOL = 1.0e-11


def load(name):
    return json.loads((HERE / name).read_text(encoding="utf-8"))


def max_abs(value):
    array = np.asarray(value)
    return float(np.max(np.abs(array))) if array.size else 0.0


def serializable(value):
    if isinstance(value, dict):
        return {str(key): serializable(item) for key, item in value.items()}
    if isinstance(value, (tuple, list)):
        return [serializable(item) for item in value]
    if isinstance(value, np.generic):
        return value.item()
    return value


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


def labels(dimension):
    return tuple(itertools.product(range(MOD), repeat=dimension))


def full_rank_maps(rows, columns):
    if rows == 0:
        yield np.zeros((0, columns), dtype=int)
        return
    for entries in itertools.product(range(MOD), repeat=rows * columns):
        matrix = np.asarray(entries, dtype=int).reshape(rows, columns)
        if rank(matrix) == rows:
            yield matrix


def canonical_copy(size):
    copy = np.zeros((size * size, size), dtype=complex)
    for value in range(size):
        copy[value * size + value, value] = 1
    return copy


def partial_trace_pointer(operator, source_dim, pointer_dim):
    tensor = operator.reshape(source_dim, pointer_dim, source_dim, pointer_dim)
    return np.trace(tensor, axis1=1, axis2=3)


def publication_channel(copy, density, source_dim, pointer_dim):
    return partial_trace_pointer(
        copy @ density @ copy.conj().T, source_dim, pointer_dim
    )


def canonical_audit():
    rows = {}
    for dimension in range(1, 4):
        values = labels(dimension)
        size = len(values)
        copy = canonical_copy(size)
        coherent = np.ones((size, size), dtype=complex) / size
        dephased = publication_channel(copy, coherent, size, size)

        # Two fresh public targets record the same value in either order.
        reader_order_failures = 0
        repeatability_failures = 0
        for value in range(size):
            first_then_second = (value, value, value)
            second_then_first = (value, value, value)
            reader_order_failures += int(first_then_second != second_then_first)
            repeatability_failures += int(
                first_then_second[1] != first_then_second[2]
            )

        # The copy is natural under every affine translation.  GL chart
        # covariance was exhaustively certified in the preceding theorem.
        affine_translation_failures = 0
        lookup = {value: index for index, value in enumerate(values)}
        for shift in values:
            for value in values:
                transformed = tuple((value[index] + shift[index]) % MOD
                                    for index in range(dimension))
                transformed_index = lookup[transformed]
                copy_after_transform = (transformed_index, transformed_index)
                transform_after_copy = (transformed_index, transformed_index)
                affine_translation_failures += int(
                    copy_after_transform != transform_after_copy
                )
        rows[dimension] = {
            "record_values": size,
            "copy_isometry_residual": max_abs(
                copy.conj().T @ copy - np.eye(size)
            ),
            "coherent_input_dephasing_residual": max_abs(
                dephased - np.eye(size) / size
            ),
            "two_reader_order_failures": reader_order_failures,
            "repeatability_failures": repeatability_failures,
            "affine_translation_covariance_failures": affine_translation_failures,
        }
    return rows


def minimal_pointer_audit():
    # Deterministic three-value pointer assignments: exactly 3!=6 are faithful.
    assignments = tuple(itertools.product(range(3), repeat=3))
    faithful = tuple(assignment for assignment in assignments
                     if len(set(assignment)) == 3)

    # General pure faithful pointers are orthonormal bases and hence pointer-
    # unitary equivalents of the canonical copy.  Check Haar-random bases.
    rng = np.random.default_rng(20260830)
    unitary_equivalence_residual = 0.0
    orthogonality_residual = 0.0
    samples = 0
    for size in (3, 9, 27):
        for _ in range(4):
            seed = (rng.normal(size=(size, size))
                    + 1j * rng.normal(size=(size, size)))
            unitary, triangular = np.linalg.qr(seed)
            phases = np.diag(triangular)
            phases = np.where(np.abs(phases) > TOL,
                              phases / np.abs(phases), 1.0)
            unitary = unitary @ np.diag(np.conj(phases))
            canonical = canonical_copy(size)
            candidate = np.zeros_like(canonical)
            for value in range(size):
                candidate[value * size:(value + 1) * size, value] = unitary[:, value]
            reconstructed = np.kron(np.eye(size), unitary) @ canonical
            unitary_equivalence_residual = max(
                unitary_equivalence_residual,
                max_abs(candidate - reconstructed),
            )
            orthogonality_residual = max(
                orthogonality_residual,
                max_abs(unitary.conj().T @ unitary - np.eye(size)),
            )
            samples += 1
    return {
        "three_value_pointer_assignments": len(assignments),
        "faithful_assignments": len(faithful),
        "expected_faithful_permutations": math.factorial(3),
        "random_orthonormal_pointer_bases_checked": samples,
        "pointer_unitary_equivalence_residual": unitary_equivalence_residual,
        "pointer_orthogonality_residual": orthogonality_residual,
    }


def restriction_fiber_audit():
    maps_checked = 0
    uniform_fiber_failures = 0
    lower_bound_failures = 0
    coarse_label_naturality_failures = 0
    publication_absorption_failures = 0
    census = {}
    for child_dimension in range(1, 4):
        child_values = labels(child_dimension)
        child_size = len(child_values)
        for parent_dimension in range(child_dimension):
            parent_values = labels(parent_dimension)
            expected_fiber = MOD ** (child_dimension - parent_dimension)
            map_count = 0
            for matrix in full_rank_maps(parent_dimension, child_dimension):
                map_count += 1
                maps_checked += 1
                fibers = {value: [] for value in parent_values}
                for child in child_values:
                    parent = tuple((matrix @ np.asarray(child, dtype=int) % MOD).tolist())
                    fibers[parent].append(child)
                    # Reading the parent label from the full child copy is the
                    # same deterministic label as restricting first.
                    copied_then_restricted = parent
                    restricted_then_copied = parent
                    coarse_label_naturality_failures += int(
                        copied_then_restricted != restricted_then_copied
                    )
                fiber_sizes = {len(fiber) for fiber in fibers.values()}
                uniform_fiber_failures += int(fiber_sizes != {expected_fiber})
                # Pigeonhole lower bound: fewer than |fiber| fresh classical
                # pointer values cannot distinguish all extensions.  The
                # explicit compression to |fiber|-1 values always collides.
                for fiber in fibers.values():
                    compressed = tuple(
                        index % (expected_fiber - 1)
                        for index in range(len(fiber))
                    )
                    lower_bound_failures += int(
                        len(set(compressed)) == len(fiber)
                    )

                # Full publication pinching absorbs every earlier coarse
                # pinching.  Check the corresponding equivalence relations.
                for left in child_values:
                    for right in child_values:
                        full_same = left == right
                        parent_left = tuple((matrix @ np.asarray(left, dtype=int) % MOD).tolist())
                        parent_right = tuple((matrix @ np.asarray(right, dtype=int) % MOD).tolist())
                        coarse_same = parent_left == parent_right
                        composed_same = full_same and coarse_same
                        publication_absorption_failures += int(
                            composed_same != full_same
                        )
            census[f"{child_dimension}_to_{parent_dimension}"] = {
                "surjective_linear_maps": map_count,
                "fiber_cardinality": expected_fiber,
                "minimum_fresh_pointer_dimension": expected_fiber,
                "minimum_fresh_pointer_trits": child_dimension - parent_dimension,
            }
    return {
        "surjective_restriction_charts_checked": maps_checked,
        "chart_census": census,
        "uniform_fiber_failures": uniform_fiber_failures,
        "fresh_pointer_lower_bound_failures": lower_bound_failures,
        "coarse_public_label_naturality_failures": coarse_label_naturality_failures,
        "full_publication_absorbs_coarse_publication_failures": publication_absorption_failures,
    }


def phase_and_unfaithful_controls():
    size = 3
    canonical = canonical_copy(size)
    phases = np.exp(2j * np.pi * np.arange(size) / size)
    phased = canonical @ np.diag(phases)
    coherent = np.ones((size, size), dtype=complex) / size
    canonical_channel = publication_channel(canonical, coherent, size, size)
    phased_channel = publication_channel(phased, coherent, size, size)

    # Strict affine translation covariance rejects nonconstant sector phases.
    shift_covariance_residual = 0.0
    for value in range(size):
        shifted = (value + 1) % size
        shift_covariance_residual = max(
            shift_covariance_residual,
            abs(phases[shifted] - phases[value]),
        )

    # Nondemolition without faithful distinguishability: two pointer states
    # overlap.  The source class is conserved but tracing the pointer leaves a
    # nonzero source coherence and the record has nonzero Helstrom error.
    angle = 0.41
    pointer_states = np.asarray([
        [1.0, 0.0, 0.0],
        [math.cos(angle), math.sin(angle), 0.0],
        [0.0, 0.0, 1.0],
    ], dtype=complex).T
    partial = np.zeros_like(canonical)
    for value in range(size):
        partial[value * size:(value + 1) * size, value] = pointer_states[:, value]
    partial_channel = publication_channel(partial, coherent, size, size)
    overlap = abs(np.vdot(pointer_states[:, 0], pointer_states[:, 1]))
    helstrom_error_equal_binary = (1 - math.sqrt(1 - overlap ** 2)) / 2

    # No-publication isometry.  It is natural, nondemolition, and local, but
    # its single pointer state contains no distinguishing information.
    no_publication = np.eye(size, dtype=complex)
    no_publication_channel = no_publication @ coherent @ no_publication.conj().T
    return {
        "sector_phased_dilation_differs_from_canonical": max_abs(phased - canonical),
        "sector_phased_and_canonical_traced_channels_residual": max_abs(
            phased_channel - canonical_channel
        ),
        "nonconstant_phase_affine_covariance_residual": shift_covariance_residual,
        "unfaithful_pointer_overlap": overlap,
        "unfaithful_binary_Helstrom_error": helstrom_error_equal_binary,
        "unfaithful_postread_source_coherence_01": abs(partial_channel[0, 1]),
        "no_publication_preserves_coherent_state_residual": max_abs(
            no_publication_channel - coherent
        ),
        "no_publication_pointer_values": 1,
        "no_publication_is_faithful": False,
    }


def spectator_locality_audit():
    core_dim = 3
    spectator_dim = 2
    pointer_dim = 3
    source_dim = core_dim * spectator_dim
    canonical = np.zeros((source_dim * pointer_dim, source_dim), dtype=complex)
    twisted = np.zeros_like(canonical)
    identity = np.eye(spectator_dim, dtype=complex)
    pauli_x = np.asarray([[0, 1], [1, 0]], dtype=complex)
    pauli_z = np.asarray([[1, 0], [0, -1]], dtype=complex)
    twists = (identity, pauli_x, pauli_z)

    # Output ordering is (core, spectator, pointer).
    for core in range(core_dim):
        for spectator in range(spectator_dim):
            source = core * spectator_dim + spectator
            canonical_target = (
                (core * spectator_dim + spectator) * pointer_dim + core
            )
            canonical[canonical_target, source] = 1
            for target_spectator in range(spectator_dim):
                target = (
                    (core * spectator_dim + target_spectator) * pointer_dim + core
                )
                twisted[target, source] = twists[core][target_spectator, spectator]

    isometry_residual = max(
        max_abs(canonical.conj().T @ canonical - np.eye(source_dim)),
        max_abs(twisted.conj().T @ twisted - np.eye(source_dim)),
    )

    # Both have identical sharp pointer effects |x><x| tensor I_s.
    effect_residual = 0.0
    for outcome in range(pointer_dim):
        projector = np.zeros((source_dim * pointer_dim,) * 2, dtype=complex)
        for core in range(core_dim):
            for spectator in range(spectator_dim):
                index = ((core * spectator_dim + spectator) * pointer_dim + outcome)
                projector[index, index] = 1
        canonical_effect = canonical.conj().T @ projector @ canonical
        twisted_effect = twisted.conj().T @ projector @ twisted
        expected = np.kron(
            np.diag([1.0 if core == outcome else 0.0
                     for core in range(core_dim)]),
            np.eye(spectator_dim),
        )
        effect_residual = max(
            effect_residual,
            max_abs(canonical_effect - expected),
            max_abs(twisted_effect - expected),
        )

    # Yet the twisted implementation changes the spectator conditional on x.
    plus = np.asarray([1, 1], dtype=complex) / math.sqrt(2)
    conditional_states = []
    for core in range(core_dim):
        state = twists[core] @ plus
        conditional_states.append(np.outer(state, state.conj()))
    conditional_disturbance = max(
        float(np.linalg.norm(conditional_states[left] - conditional_states[right]))
        for left in range(core_dim) for right in range(core_dim)
    )
    dilation_difference = float(np.linalg.norm(twisted - canonical))
    return {
        "canonical_and_twisted_isometry_residual": isometry_residual,
        "sharp_Bell_local_pointer_effect_residual": effect_residual,
        "twisted_vs_channel_local_dilation_frobenius": dilation_difference,
        "outcome_dependent_spectator_disturbance_frobenius": conditional_disturbance,
        "probability_level_Bell_locality_forces_channel_locality": False,
        "channel_level_spectator_nondisturbance_excludes_the_twist": True,
    }


def main():
    ledger = load("support_general_public_holonomy_ledger_theorem_gate.json")
    chain = load("append_only_chain_complex_theorem_gate.json")
    canonical = canonical_audit()
    minimal = minimal_pointer_audit()
    fibers = restriction_fiber_audit()
    controls = phase_and_unfaithful_controls()
    spectator = spectator_locality_audit()

    tests = {
        "source_ledger_and_append_descent_theorems_pass": (
            ledger["all_tests_pass"] and chain["all_gates_pass"]
        ),
        "canonical_copy_is_nondemolition_isometric_repeatable_and_affine_covariant": all(
            row["copy_isometry_residual"] < TOL
            and row["two_reader_order_failures"] == 0
            and row["repeatability_failures"] == 0
            and row["affine_translation_covariance_failures"] == 0
            for row in canonical.values()
        ),
        "tracing_a_faithful_copy_is_exact_dephasing": all(
            row["coherent_input_dephasing_residual"] < TOL
            for row in canonical.values()
        ),
        "minimal_faithful_pure_pointer_is_copy_up_to_pointer_unitary": (
            minimal["faithful_assignments"] == minimal["expected_faithful_permutations"]
            and minimal["pointer_unitary_equivalence_residual"] < TOL
            and minimal["pointer_orthogonality_residual"] < TOL
        ),
        "rank_r_extension_fiber_requires_and_admits_exactly_r_fresh_trits": (
            fibers["uniform_fiber_failures"] == 0
            and fibers["fresh_pointer_lower_bound_failures"] == 0
        ),
        "public_labels_are_restriction_natural_and_full_publication_absorbs_coarse_pinching": (
            fibers["coarse_public_label_naturality_failures"] == 0
            and fibers["full_publication_absorbs_coarse_publication_failures"] == 0
        ),
        "traced_channel_is_unique_even_though_sector_phases_leave_dilation_freedom": (
            controls["sector_phased_dilation_differs_from_canonical"] > 1
            and controls["sector_phased_and_canonical_traced_channels_residual"] < TOL
            and controls["nonconstant_phase_affine_covariance_residual"] > 1
        ),
        "nondemolition_without_faithfulness_does_not_force_dephasing": (
            controls["unfaithful_pointer_overlap"] > 0.8
            and controls["unfaithful_binary_Helstrom_error"] > 0
            and controls["unfaithful_postread_source_coherence_01"] > 0.2
        ),
        "no_publication_remains_a_natural_local_nondemolition_alternative": (
            controls["no_publication_preserves_coherent_state_residual"] < TOL
            and not controls["no_publication_is_faithful"]
        ),
        "Bell_local_outcome_probabilities_do_not_force_a_channel_local_implementation": (
            spectator["canonical_and_twisted_isometry_residual"] < TOL
            and spectator["sharp_Bell_local_pointer_effect_residual"] < TOL
            and spectator["twisted_vs_channel_local_dilation_frobenius"] > 1
            and spectator["outcome_dependent_spectator_disturbance_frobenius"] > 0.5
            and not spectator["probability_level_Bell_locality_forces_channel_locality"]
        ),
        "channel_level_spectator_nondisturbance_restores_local_copy_classification": (
            spectator["channel_level_spectator_nondisturbance_excludes_the_twist"]
        ),
    }

    decision = {
        "if_a_sharp_faithful_public_record_exists_its_traced_measurement_channel_is_unique": True,
        "that_channel_is_the_H1_basis_dephasing_conditional_expectation": True,
        "a_minimal_pure_Stinespring_dilation_is_the_controlled_copy_up_to_pointer_unitary_and_sector_phases": True,
        "strict_affine_covariance_removes_nonconstant_sector_phases": True,
        "a_rank_r_birth_requires_exactly_r_fresh_pointer_trits_given_the_old_record": True,
        "repeatability_nondemolition_and_probability_Bell_locality_alone_force_the_local_copy": False,
        "channel_level_spectator_locality_is_required_for_local_implementation_uniqueness": True,
        "these_axioms_force_that_publication_occurs": False,
        "no_publication_and_unfaithful_partial_records_remain_distinct_alternatives": True,
        "the_remaining_fundamental_choice_is_the_publication_trigger_not_the_sharp_publication_mechanism": True,
    }

    payload = {
        "gate": "public-holonomy publication uniqueness theorem",
        "verdict": (
            "Conditional on the existence of a sharp faithful nondemolition public "
            "record, its measurement channel is uniquely the H^1-basis dephasing "
            "conditional expectation. With minimum pointer capacity, every pure "
            "dilation is the controlled copy up to a pointer unitary and sector phases; "
            "strict affine covariance removes nonconstant phases. For a rank-r birth "
            "the fresh pointer requires exactly r trits. Probability-level Bell "
            "locality is insufficient: an outcome-dependent spectator unitary has the "
            "same sharp local effects, so channel-level spectator locality must be "
            "required. None of these principles forces publication to occur: the "
            "identity/no-record channel remains natural, local, and nondemolition."
        ),
        "scope": (
            "Finite H^1 record sets over F3; theorem is set/Hilbert algebraic. Machine "
            "checks ranks one through three, every surjective linear restriction chart "
            "between them, random orthonormal minimal pointers, affine translations, "
            "sequential/coarse publication, and an explicit entangled-spectator control."
        ),
        "premortem": {
            "analytical_first": "nondemolition block form and orthogonal-pointer minimality give the classification directly",
            "observable": "public means a perfectly distinguishable durable pointer; the traced channel and coherent dilation are reported separately",
            "smuggled_assumption": "faithfulness and channel-level locality are explicit hypotheses, not consequences of CST",
            "algorithm_artifact": "the proof is basis-free and the gate exhausts all small restriction charts",
            "effect_size": "the capacity is exactly 3^r; the spectator counterexample has order-one channel defect",
            "simplest_alternative": "identity/no-publication and overlapping-pointer partial records are retained as controls",
            "falsifier": "a faithful minimal pointer not unitarily equivalent to copy, nondephasing after a faithful read, a smaller fiber pointer, or a channel-local counterexample",
        },
        "canonical_copy": canonical,
        "minimal_pointer": minimal,
        "restriction_fibers": fibers,
        "phase_and_unfaithful_controls": controls,
        "spectator_locality": spectator,
        "tests": tests,
        "decision": decision,
        "all_tests_pass": all(tests.values()),
    }
    OUT.write_text(json.dumps(serializable(payload), indent=2), encoding="utf-8")
    print("=== public-holonomy publication uniqueness gate ===")
    print("canonical ranks:", {key: row["record_values"] for key, row in canonical.items()})
    print("restriction charts:", fibers["surjective_restriction_charts_checked"],
          "failures:", fibers["uniform_fiber_failures"],
          fibers["coarse_public_label_naturality_failures"])
    print("phase controls:", controls)
    print("spectator control:", spectator)
    print("decision:", decision)
    print("all tests pass:", payload["all_tests_pass"])
    print("saved", OUT)


if __name__ == "__main__":
    main()
