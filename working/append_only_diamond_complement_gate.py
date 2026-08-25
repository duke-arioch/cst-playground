"""Quantum-information audit of the causal-diamond complementary record.

For the affine diamond k=g+h-B, introduce relative branch increments
a=g-B, b=h-B and the invertible coordinates

    s = a+b = k-B,    d = a-b.

The visible join plus d is a lossless re-coordinate of the complete durable
branch ledger.  This gate tests whether d alone retains the CP1/Hesse data,
whether joint (s,d) access recovers it, and how d records sew across two
adjacent diamonds.
"""

from __future__ import annotations

import itertools
import json
import sys
from collections import Counter
from pathlib import Path

import numpy as np


HERE = Path(__file__).resolve().parent
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))

from append_only_hesse_cech_descent_gate import (  # noqa: E402
    MOD,
    closed_histories,
    gl2,
    hesse_frame,
    quotient_fold,
)
from append_only_kernel_rg_gate import normalize_coupling  # noqa: E402


N = 9
TOL = 1.0e-10


def max_abs(value):
    array = np.asarray(value)
    return float(np.max(np.abs(array))) if array.size else 0.0


def add(first, second):
    return tuple((a + b) % MOD for a, b in zip(first, second))


def subtract(first, second):
    return tuple((a - b) % MOD for a, b in zip(first, second))


def scale(coefficient, label):
    return tuple((coefficient * entry) % MOD for entry in label)


def radial_state(u, v):
    state = np.full(N, v / np.sqrt(8.0), dtype=complex)
    state[0] = u
    return state


def sum_difference_transform(labels):
    """Permutation U: |a,b> -> |s=a+b,d=a-b>."""
    index = {label: position for position, label in enumerate(labels)}
    transform = np.zeros((N * N, N * N), dtype=complex)
    for first in range(N):
        for second in range(N):
            summed = index[add(labels[first], labels[second])]
            difference = index[subtract(labels[first], labels[second])]
            transform[summed * N + difference, first * N + second] = 1.0
    return transform


def partial_states(joint_state):
    matrix = joint_state.reshape(N, N)
    rho_sum = matrix @ matrix.conj().T
    rho_difference = matrix.conj().T @ matrix
    return rho_sum, rho_difference


def entropy_bits(density):
    eigenvalues = np.linalg.eigvalsh(density)
    eigenvalues = eigenvalues[eigenvalues > TOL]
    return float(-np.sum(eigenvalues * np.log2(eigenvalues)))


def trace_distance(first, second):
    return float(0.5 * np.sum(np.abs(np.linalg.eigvalsh(first - second))))


def projective_distance(first, second):
    overlap = abs(np.vdot(first, second))
    overlap /= np.linalg.norm(first) * np.linalg.norm(second)
    return float(np.sqrt(max(0.0, 1.0 - min(1.0, overlap) ** 2)))


def linear_mapping(labels, matrix):
    index = {label: position for position, label in enumerate(labels)}
    return tuple(
        index[tuple((matrix @ np.asarray(label, dtype=int)) % MOD)]
        for label in labels
    )


def permutation_matrix(mapping):
    result = np.zeros((len(mapping), len(mapping)), dtype=complex)
    for old, new in enumerate(mapping):
        result[new, old] = 1.0
    return result


def one_append_hesse_effect(labels, histories, terminal_effect):
    """Pull the terminal history effect back to the relative append a=g-B."""
    label_index = {label: position for position, label in enumerate(labels)}
    history_index = {history: position for position, history in enumerate(histories)}
    embedding = np.zeros((len(histories), N), dtype=complex)
    for relative in labels:
        column = label_index[relative]
        for base in labels:
            appended = add(base, relative)
            closing = scale(-1, add(base, appended))
            embedding[history_index[(base, appended, closing)], column] += 1 / 3
    effect = embedding.conj().T @ terminal_effect @ embedding
    return effect, embedding


def hermitian_features(density):
    features = [float(density[index, index].real) for index in range(N)]
    for row in range(N):
        for column in range(row + 1, N):
            features.append(float(2.0 * density[row, column].real))
            features.append(float(2.0 * density[row, column].imag))
    return np.asarray(features)


def hermitian_from_coefficients(coefficients):
    result = np.zeros((N, N), dtype=complex)
    cursor = 0
    for index in range(N):
        result[index, index] = coefficients[cursor]
        cursor += 1
    for row in range(N):
        for column in range(row + 1, N):
            real = coefficients[cursor]
            imaginary = coefficients[cursor + 1]
            cursor += 2
            result[row, column] = real + 1j * imaginary
            result[column, row] = real - 1j * imaginary
    return result


def cp1_grid(theta_count=13, phase_count=24):
    rows = []
    for theta_index in range(theta_count):
        theta = np.pi * theta_index / (theta_count - 1)
        phases = (0.0,) if theta_index in (0, theta_count - 1) else tuple(
            2.0 * np.pi * phase_index / phase_count
            for phase_index in range(phase_count)
        )
        for phase in phases:
            u = np.cos(theta / 2.0)
            v = np.exp(1j * phase) * np.sin(theta / 2.0)
            rows.append((theta, phase, u, v))
    return rows


def main():
    labels, _states, comparison, _parity = hesse_frame()
    histories = closed_histories(labels)
    fold, _quotient_labels = quotient_fold(histories, labels)
    terminal_map = comparison @ fold
    terminal_effect = terminal_map.conj().T @ terminal_map
    relative_hesse_effect, relative_embedding = one_append_hesse_effect(
        labels, histories, terminal_effect
    )
    transform = sum_difference_transform(labels)

    transform_unitarity_residual = max_abs(
        transform.conj().T @ transform - np.eye(N * N)
    )
    relative_embedding_residual = max_abs(
        relative_embedding.conj().T @ relative_embedding - np.eye(N)
    )

    # Exact covariance of the coordinate change and branch swap d -> -d.
    maximum_linear_covariance_residual = 0.0
    maximum_difference_state_covariance_residual = 0.0
    linear_permutations = []
    for matrix in gl2():
        mapping = linear_mapping(labels, matrix)
        permutation = permutation_matrix(mapping)
        pair = np.kron(permutation, permutation)
        maximum_linear_covariance_residual = max(
            maximum_linear_covariance_residual,
            max_abs(transform @ pair - pair @ transform),
        )
        linear_permutations.append(permutation)
    negate_mapping = linear_mapping(labels, -np.eye(2, dtype=int) % MOD)
    negate = permutation_matrix(negate_mapping)
    branch_swap = np.zeros((N * N, N * N), dtype=complex)
    for first in range(N):
        for second in range(N):
            branch_swap[second * N + first, first * N + second] = 1.0
    sum_difference_swap_residual = max_abs(
        transform @ branch_swap - np.kron(np.eye(N), negate) @ transform
    )

    sqrt72 = np.sqrt(72.0)
    samples = {
        "copy": (1.0 + 0j, 0.0 + 0j),
        "all_distinct": (0.0 + 0j, 1.0 + 0j),
        "Haar": (1.0 / 3.0, np.sqrt(8.0) / 3.0),
        "generic_real": normalize_coupling(np.sqrt(0.4), np.sqrt(0.6)),
        "phase_twisted": normalize_coupling(
            1.0 / np.sqrt(2.0), 1j / np.sqrt(2.0)
        ),
        "contrast_complement": (-8.0 / sqrt72, np.sqrt(8.0) / sqrt72),
    }

    sample_rows = []
    maximum_joint_hesse_recovery_residual = 0.0
    maximum_full_state_recovery_residual = 0.0
    maximum_difference_covariance_residual = 0.0
    maximum_direct_difference_hesse_gap = 0.0
    branch_symmetric_effect = 0.5 * (
        np.kron(relative_hesse_effect, np.eye(N))
        + np.kron(np.eye(N), relative_hesse_effect)
    )
    joint_hesse_effect = (
        transform @ branch_symmetric_effect @ transform.conj().T
    )
    joint_effect_eigenvalues = np.linalg.eigvalsh(joint_hesse_effect)
    joint_effect_positivity_violation = max(
        0.0,
        float(-np.min(joint_effect_eigenvalues)),
        float(np.max(joint_effect_eigenvalues) - 1.0),
    )
    joint_effect_branch_swap_residual = max_abs(
        np.kron(np.eye(N), negate) @ joint_hesse_effect
        @ np.kron(np.eye(N), negate).conj().T
        - joint_hesse_effect
    )
    effect4 = joint_hesse_effect.reshape(N, N, N, N)
    effect_reshuffled = np.transpose(effect4, (0, 2, 1, 3)).reshape(
        N * N, N * N
    )
    joint_effect_operator_schmidt_rank = int(np.linalg.matrix_rank(
        effect_reshuffled, tol=TOL
    ))
    for name, (u, v) in samples.items():
        state = radial_state(u, v)
        two_branch = np.kron(state, state)
        joint = transform @ two_branch
        rho_sum, rho_difference = partial_states(joint)
        recovered_two_branch = transform.conj().T @ joint
        recovered_matrix = recovered_two_branch.reshape(N, N)
        recovered_one = recovered_matrix @ recovered_matrix.conj().T
        original_density = np.outer(state, state.conj())
        original_hesse = float(np.vdot(
            state, relative_hesse_effect @ state
        ).real)
        joint_hesse = float(np.vdot(
            joint, joint_hesse_effect @ joint
        ).real)
        difference_hesse = float(np.trace(
            relative_hesse_effect @ rho_difference
        ).real)
        covariance_residual = max(
            max_abs(
                permutation @ rho_difference @ permutation.conj().T
                - rho_difference
            )
            for permutation in linear_permutations
        )
        maximum_joint_hesse_recovery_residual = max(
            maximum_joint_hesse_recovery_residual,
            abs(joint_hesse - original_hesse),
        )
        maximum_full_state_recovery_residual = max(
            maximum_full_state_recovery_residual,
            max_abs(recovered_two_branch - two_branch),
            max_abs(recovered_one - original_density),
        )
        maximum_difference_covariance_residual = max(
            maximum_difference_covariance_residual, covariance_residual
        )
        maximum_direct_difference_hesse_gap = max(
            maximum_direct_difference_hesse_gap,
            abs(difference_hesse - original_hesse),
        )
        sample_rows.append({
            "kernel": name,
            "original_one_append_Hesse_probability": original_hesse,
            "joint_sum_difference_Hesse_probability": joint_hesse,
            "difference_only_same_effect_probability": difference_hesse,
            "sum_difference_entanglement_bits": entropy_bits(rho_difference),
            "difference_state_purity": float(np.trace(
                rho_difference @ rho_difference
            ).real),
            "difference_GL_covariance_residual": covariance_residual,
            "joint_recovery_residual": max_abs(recovered_one - original_density),
        })

    # Determine whether a single Hermitian effect on d can reproduce the
    # one-append Hesse probability throughout CP1.  Fit on alternating grid
    # points and test on the held-out points; then audit positivity.
    grid = cp1_grid()
    grid_rows = []
    hashes = {}
    nontrivial_collisions = []
    minimum_separated_difference_trace_distance = float("inf")
    minimum_separated_pair = None
    for position, (theta, phase, u, v) in enumerate(grid):
        state = radial_state(u, v)
        joint = transform @ np.kron(state, state)
        _rho_sum, rho_difference = partial_states(joint)
        target = float(np.vdot(
            state, relative_hesse_effect @ state
        ).real)
        key = tuple(np.round(np.concatenate((
            rho_difference.real.ravel(), rho_difference.imag.ravel()
        )), 10))
        if key in hashes:
            earlier = hashes[key]
            earlier_state = earlier["state"]
            separation = projective_distance(state, earlier_state)
            if separation > 1.0e-5:
                nontrivial_collisions.append({
                    "first": earlier["coordinates"],
                    "second": [theta, phase],
                    "projective_separation": separation,
                    "Hesse_probability_difference": abs(
                        target - earlier["target"]
                    ),
                })
        else:
            hashes[key] = {
                "state": state,
                "coordinates": [theta, phase],
                "target": target,
            }
        grid_rows.append({
            "position": position,
            "coordinates": [theta, phase],
            "state": state,
            "rho_difference": rho_difference,
            "features": hermitian_features(rho_difference),
            "target": target,
        })

    # A coarse global separation check away from neighboring CP1 points.
    for first_position in range(len(grid_rows)):
        first = grid_rows[first_position]
        for second_position in range(first_position + 1, len(grid_rows)):
            second = grid_rows[second_position]
            separation = projective_distance(first["state"], second["state"])
            if separation < 0.2:
                continue
            distance = trace_distance(
                first["rho_difference"], second["rho_difference"]
            )
            if distance < minimum_separated_difference_trace_distance:
                minimum_separated_difference_trace_distance = distance
                minimum_separated_pair = {
                    "first": first["coordinates"],
                    "second": second["coordinates"],
                    "CP1_projective_separation": separation,
                    "difference_trace_distance": distance,
                    "Hesse_probability_difference": abs(
                        first["target"] - second["target"]
                    ),
                }

    training = [row for row in grid_rows if row["position"] % 2 == 0]
    testing = [row for row in grid_rows if row["position"] % 2 == 1]
    design = np.asarray([row["features"] for row in training])
    targets = np.asarray([row["target"] for row in training])
    coefficients, _residuals, fit_rank, singular_values = np.linalg.lstsq(
        design, targets, rcond=1.0e-12
    )
    fitted_effect = hermitian_from_coefficients(coefficients)
    training_residual = max(
        abs(float(row["features"] @ coefficients) - row["target"])
        for row in training
    )
    testing_residual = max(
        abs(float(row["features"] @ coefficients) - row["target"])
        for row in testing
    )
    fitted_eigenvalues = np.linalg.eigvalsh(fitted_effect)
    fitted_effect_positivity_violation = max(
        0.0, float(-np.min(fitted_eigenvalues)),
        float(np.max(fitted_eigenvalues) - 1.0),
    )
    # Twirling does not change its response on GL-invariant d states.
    twirled_effect = sum(
        permutation @ fitted_effect @ permutation.conj().T
        for permutation in linear_permutations
    ) / len(linear_permutations)
    twirled_testing_residual = max(
        abs(float(np.trace(
            twirled_effect @ row["rho_difference"]
        ).real) - row["target"])
        for row in testing
    )
    twirled_eigenvalues = np.linalg.eigvalsh(twirled_effect)
    twirled_effect_positivity_violation = max(
        0.0, float(-np.min(twirled_eigenvalues)),
        float(np.max(twirled_eigenvalues) - 1.0),
    )

    # Direct no-observable witness on the complete grid.  If c^T D=0 but
    # c^T p is nonzero, no Hermitian F can satisfy Tr(F rho_d)=p for all rows.
    full_design = np.asarray([row["features"] for row in grid_rows])
    full_targets = np.asarray([row["target"] for row in grid_rows])
    full_coefficients, _full_residuals, full_rank, _full_singular = (
        np.linalg.lstsq(full_design, full_targets, rcond=1.0e-12)
    )
    target_residual_vector = full_targets - full_design @ full_coefficients
    witness = target_residual_vector / np.max(abs(target_residual_vector))
    witness_density_relation_residual = float(
        np.linalg.norm(witness @ full_design)
    )
    witness_probability_mismatch = float(abs(witness @ full_targets))
    augmented_rank = int(np.linalg.matrix_rank(
        np.column_stack((full_design, full_targets)), tol=1.0e-10
    ))

    # Adjacent-diamond sewing.  Two d registers alone miss the intermediate
    # sum s1; (final visible l, d1, d2, s1) is exactly bijective.
    coordinate_counts = Counter()
    full_coordinate_count = 0
    reconstruction_residual = 0
    two_inverse = 2  # 2*2=1 mod 3
    for base, first_a, second_a, first_b, second_b in itertools.product(
        labels, repeat=5
    ):
        first_sum = add(first_a, second_a)
        first_difference = subtract(first_a, second_a)
        middle = add(base, first_sum)
        second_sum = add(first_b, second_b)
        second_difference = subtract(first_b, second_b)
        final = add(middle, second_sum)
        reduced_key = (base, final, first_difference, second_difference)
        coordinate_counts[reduced_key] += 1
        full_coordinate_count += 1

        # Reconstruct all four relative increments from the complete fiber.
        reconstructed_second_sum = subtract(subtract(final, base), first_sum)
        reconstructed_first_a = scale(
            two_inverse, add(first_sum, first_difference)
        )
        reconstructed_second_a = scale(
            two_inverse, subtract(first_sum, first_difference)
        )
        reconstructed_first_b = scale(
            two_inverse, add(reconstructed_second_sum, second_difference)
        )
        reconstructed_second_b = scale(
            two_inverse, subtract(
                reconstructed_second_sum, second_difference
            )
        )
        expected = (first_a, second_a, first_b, second_b)
        found = (
            reconstructed_first_a,
            reconstructed_second_a,
            reconstructed_first_b,
            reconstructed_second_b,
        )
        reconstruction_residual = max(
            reconstruction_residual,
            max(
                abs(a - b)
                for expected_label, found_label in zip(expected, found)
                for a, b in zip(expected_label, found_label)
            ),
        )

    multiplicities = tuple(coordinate_counts.values())
    adjacent_rows = {
        "microscopic_two_diamond_ledgers": full_coordinate_count,
        "distinct_coordinates_without_bridge_sum": len(coordinate_counts),
        "minimum_missing_bridge_multiplicity": min(multiplicities),
        "maximum_missing_bridge_multiplicity": max(multiplicities),
        "complete_coordinates": "(B, final, d1, d2, s1)",
        "bridge_coordinate": "s1=k-B",
        "full_reconstruction_residual": reconstruction_residual,
    }

    result = {
        "experiment": (
            "complementary quantum-memory and adjacent-sewing audit for the "
            "append-only causal diamond"
        ),
        "coordinate_change": {
            "relative_branches": "a=g-B, b=h-B",
            "visible_sum": "s=a+b=k-B",
            "diamond_fiber": "d=a-b=g-h",
            "inverse": "a=2(s+d), b=2(s-d) over F3",
            "unitarity_residual": transform_unitarity_residual,
            "maximum_GL_covariance_residual": maximum_linear_covariance_residual,
            "branch_swap_rule": "s fixed, d -> -d",
            "branch_swap_residual": sum_difference_swap_residual,
        },
        "joint_information_recovery": {
            "samples": sample_rows,
            "relative_append_embedding_residual": relative_embedding_residual,
            "maximum_full_state_recovery_residual": (
                maximum_full_state_recovery_residual
            ),
            "maximum_joint_Hesse_recovery_residual": (
                maximum_joint_hesse_recovery_residual
            ),
            "joint_Hesse_effect_minimum_eigenvalue": float(
                np.min(joint_effect_eigenvalues)
            ),
            "joint_Hesse_effect_maximum_eigenvalue": float(
                np.max(joint_effect_eigenvalues)
            ),
            "joint_Hesse_effect_positivity_violation": (
                joint_effect_positivity_violation
            ),
            "joint_Hesse_effect_branch_swap_residual": (
                joint_effect_branch_swap_residual
            ),
            "joint_Hesse_effect_operator_Schmidt_rank": (
                joint_effect_operator_schmidt_rank
            ),
            "interpretation": (
                "the complete (visible sum, diamond fiber) ledger retains the "
                "original CP1 state and Hesse response exactly through a positive "
                "branch-symmetric joint effect"
            ),
        },
        "difference_fiber_only": {
            "maximum_GL_invariance_residual": (
                maximum_difference_covariance_residual
            ),
            "maximum_gap_using_the_same_Hesse_effect": (
                maximum_direct_difference_hesse_gap
            ),
            "CP1_grid_size": len(grid_rows),
            "nontrivial_rounded_state_collisions": nontrivial_collisions,
            "minimum_trace_distance_for_grid_pairs_separated_by_at_least_0_2": (
                minimum_separated_difference_trace_distance
            ),
            "closest_separated_pair": minimum_separated_pair,
            "fitted_Hermitian_read": {
                "training_max_residual": training_residual,
                "held_out_max_residual": testing_residual,
                "design_rank": int(fit_rank),
                "smallest_retained_singular_value": float(
                    singular_values[fit_rank - 1]
                ),
                "effect_minimum_eigenvalue": float(np.min(fitted_eigenvalues)),
                "effect_maximum_eigenvalue": float(np.max(fitted_eigenvalues)),
                "effect_positivity_violation": (
                    fitted_effect_positivity_violation
                ),
                "GL_twirled_held_out_residual": twirled_testing_residual,
                "GL_twirled_minimum_eigenvalue": float(
                    np.min(twirled_eigenvalues)
                ),
                "GL_twirled_maximum_eigenvalue": float(
                    np.max(twirled_eigenvalues)
                ),
                "GL_twirled_effect_positivity_violation": (
                    twirled_effect_positivity_violation
                ),
                "full_grid_density_span_rank": int(full_rank),
                "density_plus_target_augmented_rank": augmented_rank,
                "no_observable_witness_density_residual": (
                    witness_density_relation_residual
                ),
                "no_observable_witness_probability_mismatch": (
                    witness_probability_mismatch
                ),
            },
        },
        "adjacent_diamond_sewing": adjacent_rows,
        "premortem": {
            "analytical_test_first": (
                "the sum/difference bijection and missing bridge-coordinate count "
                "are exact finite-field identities"
            ),
            "observable": (
                "state recovery, effect probabilities, trace distance, covariance, "
                "and exact ledger reconstruction"
            ),
            "smuggled_assumption": (
                "the d register is tested both alone and jointly with visible s; "
                "no subsystem factorization is silently identified with the other"
            ),
            "algorithm_artifact": (
                "all adjacent ledgers are exhausted; the CP1 grid only probes "
                "global injectivity and held-out readout"
            ),
            "effect_size": (
                "exact recovery is distinguished from approximate or merely "
                "nonzero fiber distinguishability"
            ),
            "simplest_alternative": (
                "the dilation conserves information by unitarity; the nontrivial "
                "question is its localization and composability"
            ),
            "falsifier": (
                "failure of joint recovery, a fiber-only collision with different "
                "Hesse response, or nonuniform sewing multiplicity changes the claim"
            ),
        },
    }

    fiber_fit_is_physical = (
        testing_residual < 1.0e-8
        and twirled_testing_residual < 1.0e-8
        and twirled_effect_positivity_violation < 1.0e-8
    )
    result["gates"] = {
        "sum_difference_is_a_canonical_covariant_ledger_bijection": (
            transform_unitarity_residual < TOL
            and maximum_linear_covariance_residual < TOL
            and sum_difference_swap_residual < TOL
        ),
        "joint_visible_plus_fiber_ledger_recovers_CP1_and_Hesse_exactly": (
            maximum_full_state_recovery_residual < TOL
            and maximum_joint_hesse_recovery_residual < TOL
            and joint_effect_positivity_violation < TOL
            and joint_effect_branch_swap_residual < TOL
        ),
        "difference_fiber_is_GL_invariant_for_covariant_CP1_inputs": (
            maximum_difference_covariance_residual < TOL
        ),
        "difference_fiber_alone_has_a_physical_Hesse_read": fiber_fit_is_physical,
        "two_diamond_fibers_require_an_additional_bridge_coordinate": (
            min(multiplicities) == N
            and max(multiplicities) == N
            and reconstruction_residual == 0
        ),
    }
    result["all_gates_pass"] = all(result["gates"].values())
    result["decision"] = (
        "the complete (visible sum, difference fiber) diamond ledger retains the "
        "CP1 state and Hesse response exactly, but d alone and the pair (d1,d2) "
        "across adjacent diamonds must be judged by the physical-effect and bridge "
        "tests rather than assumed to be self-sufficient"
    )

    output_path = HERE / "append_only_diamond_complement_gate.json"
    output_path.write_text(json.dumps(result, indent=2), encoding="utf-8")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
