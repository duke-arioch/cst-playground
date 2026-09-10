"""Exact restriction and Haar-descent gate for the intrinsic 24 carrier.

The gate separates three notions which must not be conflated:

1. descent through a chosen linear section of H^1(K_2,4) -> H^1(K_2,3),
2. canonical descent by Haar marginalization over the missing holonomy, and
3. literal retention of the old four-path M4 character simplex.

All finite-field statements are exhaustive over F3.  Floating point is used
only for normalized phase-effect residuals and operator-span dimensions.
"""

from __future__ import annotations

import contextlib
import io
import itertools
import json
import runpy
from collections import Counter, defaultdict, deque
from pathlib import Path

import numpy as np


HERE = Path(__file__).resolve().parent
JSON_PATH = HERE / "support_intrinsic_carrier_theta_descent_gate.json"
REPORT_PATH = HERE / "support_intrinsic_carrier_theta_descent_gate_result.md"

with contextlib.redirect_stdout(io.StringIO()):
    parent = runpy.run_path(
        str(HERE / "support_minimal_joint_covariant_coherent_carrier_gate.py")
    )

MOD = 3
OMEGA = np.exp(2j * np.pi / 3.0)
TOL = 5e-8
GL2 = parent["gl2"]()
PATH4 = tuple(np.asarray(row, dtype=int) for row in parent["sewing"]["PATH_CHARACTERS"])
PATH3 = tuple(np.asarray(row, dtype=int) for row in ((1, 1), (0, 1), (0, 0)))


def vector_key(value):
    return tuple(int(item) for item in np.asarray(value).reshape(-1))


def canonical_line(value):
    value = np.asarray(value, dtype=int) % MOD
    first = next(int(item) for item in value if item)
    return vector_key(value * pow(first, -1, MOD) % MOD)


def action_matrix(component, causal):
    rows = component.shape[0]
    columns = causal.shape[0]
    dimension = rows * columns
    result = np.zeros((dimension, dimension), dtype=int)
    for index in range(dimension):
        vector = np.zeros(dimension, dtype=int)
        vector[index] = 1
        matrix = vector.reshape(rows, columns)
        result[:, index] = (component @ matrix @ causal.T % MOD).reshape(-1)
    return result


def affine_path_action(permutation, characters):
    """Unique linear part and translation permuting an affine simplex."""
    for matrix in GL2:
        for translation_tuple in itertools.product(range(MOD), repeat=2):
            translation = np.asarray(translation_tuple, dtype=int)
            if all(
                np.array_equal(
                    (matrix @ characters[index] + translation) % MOD,
                    characters[permutation[index]],
                )
                for index in range(len(characters))
            ):
                return matrix, translation
    raise AssertionError("affine path action not found")


def generic_cocycle_dimensions(generators):
    dimension = generators[0].shape[0]
    identity = np.eye(dimension, dtype=int)
    variable_count = dimension * len(generators)
    identity_key = vector_key(identity)
    values = {identity_key: np.zeros((dimension, variable_count), dtype=int)}
    matrices = {identity_key: identity}
    queue = deque([identity_key])
    constraints = []
    generator_values = []
    for index in range(len(generators)):
        value = np.zeros((dimension, variable_count), dtype=int)
        value[:, index * dimension:(index + 1) * dimension] = identity
        generator_values.append(value)
    while queue:
        key = queue.popleft()
        current = matrices[key]
        current_value = values[key]
        for generator, generator_value in zip(generators, generator_values):
            product = current @ generator % MOD
            product_key = vector_key(product)
            candidate = (current_value + current @ generator_value) % MOD
            if product_key not in values:
                values[product_key] = candidate
                matrices[product_key] = product
                queue.append(product_key)
            else:
                constraints.extend((candidate - values[product_key]) % MOD)
    constraint_rank = parent["mod_rank"](np.asarray(constraints, dtype=int))
    z1_dimension = variable_count - constraint_rank
    coboundary_rank = parent["mod_rank"](
        np.row_stack([(identity - generator) % MOD for generator in generators])
    )
    return {
        "generated_group_order": len(values),
        "Z1_dimension": z1_dimension,
        "B1_dimension": coboundary_rank,
        "H1_dimension": z1_dimension - coboundary_rank,
    }


def chart_map(omitted_branch):
    retained = tuple(index for index in range(4) if index != omitted_branch)
    return np.row_stack((
        (PATH4[retained[0]] - PATH4[retained[1]]) % MOD,
        (PATH4[retained[1]] - PATH4[retained[2]]) % MOD,
    )) % MOD


def kernel_vector(map_matrix):
    candidates = []
    for value in itertools.product(range(MOD), repeat=3):
        vector = np.asarray(value, dtype=int)
        if np.any(vector) and np.all(map_matrix @ vector % MOD == 0):
            candidates.append(vector)
    lines = {canonical_line(vector) for vector in candidates}
    if len(lines) != 1:
        raise AssertionError("chart map does not have a one-dimensional kernel")
    return np.asarray(next(iter(lines)), dtype=int)


def sections(map_matrix):
    rank = map_matrix.shape[0]
    return tuple(
        matrix
        for values in itertools.product(range(MOD), repeat=3 * rank)
        for matrix in (np.asarray(values, dtype=int).reshape(3, rank),)
        if np.array_equal(map_matrix @ matrix % MOD, np.eye(rank, dtype=int))
    )


def cohomology_action(permutation):
    homology = parent["sewing"]["induced_h1"](permutation)
    return parent["sewing"]["mod_inverse"](homology).T.astype(int) % MOD


def induced_local_action(map_matrix, global_action, section):
    local = map_matrix @ global_action @ section % MOD
    if not np.array_equal(map_matrix @ global_action % MOD, local @ map_matrix % MOD):
        raise AssertionError("restriction map does not intertwine the subgroup")
    return local


def independent_orthonormal_vectors(operators, tolerance=1e-9):
    basis = []
    for operator in operators:
        vector = np.asarray(operator, dtype=complex).reshape(-1).copy()
        for existing in basis:
            vector -= existing * np.vdot(existing, vector)
        norm = np.linalg.norm(vector)
        if norm > tolerance:
            basis.append(vector / norm)
    return basis


def generated_algebra_dimension(operators):
    size = operators[0].shape[0]
    generators = independent_orthonormal_vectors(operators)
    generator_matrices = [vector.reshape(size, size) for vector in generators]
    basis = independent_orthonormal_vectors((np.eye(size), *operators))
    while True:
        matrices = [vector.reshape(size, size) for vector in basis]
        enlarged = independent_orthonormal_vectors((
            *matrices,
            *(matrix @ generator for matrix in matrices for generator in generator_matrices),
        ))
        if len(enlarged) == len(basis):
            return len(basis)
        basis = enlarged


def marginal_effects(carrier, map_matrix):
    """Canonical Haar marginal of the 729-outcome phase frame."""
    rank = map_matrix.shape[0]
    section = sections(map_matrix)[0]
    kernel = kernel_vector(map_matrix) if rank == 2 else None
    weights = [np.asarray(weight, dtype=int).reshape(2, 3) for weight in carrier]
    outcomes = tuple(itertools.product(range(MOD), repeat=2 * rank))
    effects = []
    for outcome_values in outcomes:
        outcome = np.asarray(outcome_values, dtype=int).reshape(2, rank)
        phases = [
            OMEGA ** (int(np.sum((weight @ section % MOD) * outcome)) % MOD)
            for weight in weights
        ]
        effect = np.zeros((len(weights), len(weights)), dtype=complex)
        for first, second in itertools.product(range(len(weights)), repeat=2):
            difference = (weights[first] - weights[second]) % MOD
            annihilates_kernel = (
                np.all(difference @ kernel % MOD == 0)
                if rank == 2
                else all(
                    vector_key(difference[row]) in {
                        vector_key(scale * map_matrix[0] % MOD)
                        for scale in range(MOD)
                    }
                    for row in range(2)
                )
            )
            if annihilates_kernel:
                effect[first, second] = (
                    phases[first] * np.conjugate(phases[second]) / (MOD ** (2 * rank))
                )
        effects.append(effect)
    return outcomes, tuple(effects)


def phase_signature(local_weights, outcome):
    phases = tuple(
        int(np.sum(weight * outcome)) % MOD for weight in local_weights
    )
    return tuple((first - second) % MOD for first in phases for second in phases)


def qutrit_witness(local_weight_set):
    local_weight_set = frozenset(vector_key(weight) for weight in local_weight_set)
    for internal_values in itertools.product(range(MOD), repeat=2):
        if internal_values == (0, 0):
            continue
        internal = np.asarray(internal_values, dtype=int).reshape(2, 1)
        for causal_basis in GL2:
            base = tuple(
                internal @ ((character @ causal_basis) % MOD).reshape(1, 2) % MOD
                for character in PATH3
            )
            for translation_values in itertools.product(range(MOD), repeat=4):
                translation = np.asarray(translation_values, dtype=int).reshape(2, 2)
                candidate = frozenset(
                    vector_key((weight + translation) % MOD) for weight in base
                )
                if candidate == local_weight_set:
                    return {
                        "internal_direction": vector_key(internal),
                        "causal_basis": vector_key(causal_basis),
                        "translation": vector_key(translation),
                    }
    return None


def connected_components(intersection):
    size = intersection.shape[0]
    adjacency = {
        (side, index): [] for side in (0, 1) for index in range(size)
    }
    for row, column in zip(*np.nonzero(intersection)):
        adjacency[(0, int(row))].append((1, int(column)))
        adjacency[(1, int(column))].append((0, int(row)))
    unseen = set(adjacency)
    components = []
    while unseen:
        seed = min(unseen)
        stack = [seed]
        unseen.remove(seed)
        component = []
        while stack:
            vertex = stack.pop()
            component.append(vertex)
            for neighbor in adjacency[vertex]:
                if neighbor in unseen:
                    unseen.remove(neighbor)
                    stack.append(neighbor)
        components.append(tuple(component))
    return tuple(components)


def serializable(value):
    if isinstance(value, np.ndarray):
        return value.tolist()
    if isinstance(value, np.generic):
        return value.item()
    if isinstance(value, dict):
        return {str(key): serializable(item) for key, item in value.items()}
    if isinstance(value, (tuple, list, set, frozenset)):
        return [serializable(item) for item in value]
    return value


def main():
    global_actions = tuple(
        parent["action_matrix"](component, causal)
        for component in GL2 for causal in parent["s4_character_actions"]()
    )
    global_orbits = parent["group_orbits"](parent["VECTORS6"], global_actions)
    carrier = tuple(sorted(next(orbit for orbit in global_orbits if len(orbit) == 24)))
    carrier_matrices = tuple(
        np.asarray(weight, dtype=int).reshape(2, 3) for weight in carrier
    )

    local_causal_actions = tuple(
        affine_path_action(permutation, PATH3)[0]
        for permutation in itertools.permutations(range(3))
    )
    local_actions = tuple(
        action_matrix(component, causal)
        for component in GL2 for causal in local_causal_actions
    )
    local_vectors = tuple(itertools.product(range(MOD), repeat=4))
    local_orbits = parent["group_orbits"](local_vectors, local_actions)
    local_orbit_rows = tuple(sorted((
        {
            "size": len(orbit),
            "affine_rank": parent["affine_rank"](orbit),
            "linear_rank": parent["mod_rank"](np.asarray(tuple(orbit), dtype=int)),
            "matrix_rank": parent["mod_rank"](
                np.asarray(next(iter(orbit)), dtype=int).reshape(2, 2)
            ),
        }
        for orbit in local_orbits
    ), key=lambda row: row["size"]))
    local_minimum = frozenset(next(
        orbit for orbit in local_orbits
        if len(orbit) == 24 and parent["affine_rank"](orbit) == 4
    ))

    component_generators = (
        np.asarray(((1, 1), (0, 1)), dtype=int),
        np.asarray(((0, 1), (1, 0)), dtype=int),
    )
    causal_generators = (
        affine_path_action((1, 0, 2), PATH3)[0],
        affine_path_action((1, 2, 0), PATH3)[0],
    )
    local_generators = tuple(
        action_matrix(component, np.eye(2, dtype=int))
        for component in component_generators
    ) + tuple(
        action_matrix(np.eye(2, dtype=int), causal)
        for causal in causal_generators
    )
    local_cocycles = generic_cocycle_dimensions(local_generators)

    chart_rows = []
    chart_blocks = {}
    representative_effects = None
    representative_effect_span = None
    representative_algebra_dimension = None
    for omitted in range(4):
        map_matrix = chart_map(omitted)
        kernel = kernel_vector(map_matrix)
        chart_sections = sections(map_matrix)
        section_rows = []
        subgroup = tuple(
            permutation
            for retained_permutation in itertools.permutations(
                tuple(index for index in range(4) if index != omitted)
            )
            for permutation in (
                tuple(
                    omitted if index == omitted
                    else retained_permutation[
                        tuple(j for j in range(4) if j != omitted).index(index)
                    ]
                    for index in range(4)
                ),
            )
        )
        reference_section = chart_sections[0]
        equivariant_count = 0
        for section in chart_sections:
            equivariant = True
            for permutation in subgroup:
                global_cohomology = cohomology_action(permutation)
                local_cohomology = induced_local_action(
                    map_matrix, global_cohomology, reference_section
                )
                equivariant &= np.array_equal(
                    global_cohomology @ section % MOD,
                    section @ local_cohomology % MOD,
                )
            equivariant_count += int(equivariant)
            projected = [matrix @ section % MOD for matrix in carrier_matrices]
            multiplicities = Counter(vector_key(weight) for weight in projected)
            projective_matches = 0
            if len(multiplicities) == 24:
                for causal_basis in GL2:
                    transformed = frozenset(
                        vector_key(weight @ causal_basis % MOD) for weight in projected
                    )
                    for translation_values in itertools.product(range(MOD), repeat=4):
                        translation = np.asarray(translation_values, dtype=int)
                        translated = frozenset(
                            vector_key((np.asarray(weight) + translation) % MOD)
                            for weight in transformed
                        )
                        projective_matches += int(translated == local_minimum)
            section_rows.append({
                "section": vector_key(section),
                "unique_projected_characters": len(multiplicities),
                "multiplicity_histogram": dict(sorted(Counter(multiplicities.values()).items())),
                "projective_local_minimum_matches": projective_matches,
                "equivariant": equivariant,
            })

        blocks = defaultdict(list)
        for index, matrix in enumerate(carrier_matrices):
            blocks[vector_key(matrix @ kernel % MOD)].append(index)
        block_rows = []
        for key, indices in sorted(blocks.items()):
            local_weights = tuple(
                carrier_matrices[index] @ reference_section % MOD for index in indices
            )
            difference_rank = parent["mod_rank"](np.asarray([
                (weight - local_weights[0]).reshape(-1) % MOD
                for weight in local_weights[1:]
            ]))
            signatures = Counter(
                phase_signature(local_weights, np.asarray(outcome).reshape(2, 2))
                for outcome in itertools.product(range(MOD), repeat=4)
            )
            witness = qutrit_witness(local_weights)
            block_rows.append({
                "kernel_character": key,
                "size": len(indices),
                "indices": indices,
                "affine_difference_rank": difference_rank,
                "distinct_phase_effects": len(signatures),
                "phase_effect_repetition_histogram": dict(sorted(Counter(signatures.values()).items())),
                "old_M3_witness": witness,
            })
        chart_blocks[omitted] = (kernel, blocks)

        outcomes, effects = marginal_effects(carrier, map_matrix)
        normalization_residual = float(np.max(np.abs(sum(effects) - np.eye(24))))
        effect_span = parent["operator_span_rank"](effects)
        if omitted == 3:
            representative_effects = effects
            representative_effect_span = effect_span
            representative_algebra_dimension = generated_algebra_dimension(effects)
        chart_rows.append({
            "omitted_branch": omitted,
            "map": map_matrix,
            "kernel": kernel,
            "section_count": len(chart_sections),
            "equivariant_section_count": equivariant_count,
            "section_unique_count_histogram": dict(sorted(Counter(
                row["unique_projected_characters"] for row in section_rows
            ).items())),
            "faithful_section_count": sum(
                row["projective_local_minimum_matches"] > 0 for row in section_rows
            ),
            "section_rows": section_rows,
            "block_size_histogram": dict(sorted(Counter(
                row["size"] for row in block_rows
            ).items())),
            "block_rows": block_rows,
            "marginal_outcome_count": len(outcomes),
            "marginal_normalization_residual": normalization_residual,
            "marginal_effect_span": effect_span,
        })

    # Internal GL2 covariance permutes the eight Haar blocks without choosing one.
    carrier_index = {vector_key(matrix): index for index, matrix in enumerate(carrier_matrices)}
    internal_block_covariance_failures = 0
    for omitted in range(4):
        kernel, blocks = chart_blocks[omitted]
        state_to_key = {
            state: key for key, states in blocks.items() for state in states
        }
        for component in GL2:
            for state, matrix in enumerate(carrier_matrices):
                transformed_state = carrier_index.get(vector_key(component @ matrix % MOD))
                expected_key = vector_key(component @ np.asarray(state_to_key[state], dtype=int) % MOD)
                if (
                    transformed_state is None
                    or state_to_key[transformed_state] != expected_key
                ):
                    internal_block_covariance_failures += 1

    # The two established overlapping theta charts omit branches 3 and 0.
    kernel_a, blocks_a = chart_blocks[3]
    kernel_b, blocks_b = chart_blocks[0]
    keys_a = tuple(sorted(blocks_a))
    keys_b = tuple(sorted(blocks_b))
    index_a = {key: index for index, key in enumerate(keys_a)}
    index_b = {key: index for index, key in enumerate(keys_b)}
    intersection = np.zeros((8, 8), dtype=int)
    projective_line_mismatch = 0
    for matrix in carrier_matrices:
        key_a = vector_key(matrix @ kernel_a % MOD)
        key_b = vector_key(matrix @ kernel_b % MOD)
        intersection[index_a[key_a], index_b[key_b]] += 1
        projective_line_mismatch += int(canonical_line(key_a) != canonical_line(key_b))
    components = connected_components(intersection)
    component_state_sizes = []
    for component in components:
        states = set()
        for side, index in component:
            states.update((blocks_a if side == 0 else blocks_b)[
                (keys_a if side == 0 else keys_b)[index]
            ])
        component_state_sizes.append(len(states))
    joint_local_algebra_dimension = sum(size * size for size in component_state_sizes)

    all_pair_rows = []
    for first_chart, second_chart in itertools.combinations(range(4), 2):
        first_kernel, first_blocks = chart_blocks[first_chart]
        second_kernel, second_blocks = chart_blocks[second_chart]
        first_keys = tuple(sorted(first_blocks))
        second_keys = tuple(sorted(second_blocks))
        first_index = {key: index for index, key in enumerate(first_keys)}
        second_index = {key: index for index, key in enumerate(second_keys)}
        pair_intersection = np.zeros((8, 8), dtype=int)
        pair_line_mismatches = 0
        for matrix in carrier_matrices:
            first_key = vector_key(matrix @ first_kernel % MOD)
            second_key = vector_key(matrix @ second_kernel % MOD)
            pair_intersection[first_index[first_key], second_index[second_key]] += 1
            pair_line_mismatches += int(
                canonical_line(first_key) != canonical_line(second_key)
            )
        pair_components = connected_components(pair_intersection)
        pair_state_sizes = []
        for component in pair_components:
            states = set()
            for side, index in component:
                states.update((first_blocks if side == 0 else second_blocks)[
                    (first_keys if side == 0 else second_keys)[index]
                ])
            pair_state_sizes.append(len(states))
        all_pair_rows.append({
            "omitted_branches": (first_chart, second_chart),
            "entry_histogram": dict(sorted(Counter(pair_intersection.reshape(-1)).items())),
            "projective_line_mismatches": pair_line_mismatches,
            "component_state_sizes": sorted(pair_state_sizes),
            "generated_algebra_dimension": sum(size * size for size in pair_state_sizes),
        })

    full_cover_adjacency = {state: set() for state in range(24)}
    for _kernel, blocks in chart_blocks.values():
        for states in blocks.values():
            for state in states:
                full_cover_adjacency[state].update(set(states) - {state})
    unseen_states = set(range(24))
    full_cover_component_sizes = []
    while unseen_states:
        seed = unseen_states.pop()
        stack = [seed]
        component = {seed}
        while stack:
            state = stack.pop()
            for neighbor in full_cover_adjacency[state]:
                if neighbor not in component:
                    component.add(neighbor)
                    unseen_states.discard(neighbor)
                    stack.append(neighbor)
        full_cover_component_sizes.append(len(component))
    full_cover_algebra_dimension = sum(
        size * size for size in full_cover_component_sizes
    )

    # Fubini/naturality check: both theta marginals further descend to h_12.
    shared_map = np.asarray(((0, 1, 0),), dtype=int)
    shared_outcomes, shared_effects = marginal_effects(carrier, shared_map)
    map_a = chart_map(3)
    map_b = chart_map(0)
    factor_a = next(
        np.asarray(values, dtype=int).reshape(1, 2)
        for values in itertools.product(range(MOD), repeat=2)
        if np.array_equal(np.asarray(values, dtype=int).reshape(1, 2) @ map_a % MOD, shared_map)
    )
    factor_b = next(
        np.asarray(values, dtype=int).reshape(1, 2)
        for values in itertools.product(range(MOD), repeat=2)
        if np.array_equal(np.asarray(values, dtype=int).reshape(1, 2) @ map_b % MOD, shared_map)
    )
    overlap_residual = 0.0
    for map_matrix, factor in ((map_a, factor_a), (map_b, factor_b)):
        local_outcomes, local_effects = marginal_effects(carrier, map_matrix)
        grouped = {outcome: np.zeros((24, 24), dtype=complex) for outcome in shared_outcomes}
        for outcome_values, effect in zip(local_outcomes, local_effects):
            outcome = np.asarray(outcome_values, dtype=int).reshape(2, 2)
            shared = vector_key(outcome @ factor.T % MOD)
            grouped[shared] += effect
        overlap_residual = max(
            overlap_residual,
            max(
                float(np.max(np.abs(grouped[outcome] - effect)))
                for outcome, effect in zip(shared_outcomes, shared_effects)
            ),
        )

    # Literal old-M4 subcarrier test after every nonzero internal scalar read.
    m4_rows = []
    maximum_m4_overlap = 0
    for internal_values in itertools.product(range(MOD), repeat=2):
        if internal_values == (0, 0):
            continue
        internal = np.asarray(internal_values, dtype=int)
        scalar_characters = Counter(
            vector_key(internal @ matrix % MOD) for matrix in carrier_matrices
        )
        best_overlap = 0
        containing_translates = 0
        for translation_values in itertools.product(range(MOD), repeat=3):
            translation = np.asarray(translation_values, dtype=int)
            translated_m4 = {
                vector_key((character + translation) % MOD) for character in PATH4
            }
            overlap = len(translated_m4 & set(scalar_characters))
            best_overlap = max(best_overlap, overlap)
            containing_translates += int(translated_m4 <= set(scalar_characters))
        maximum_m4_overlap = max(maximum_m4_overlap, best_overlap)
        m4_rows.append({
            "internal_read": internal_values,
            "distinct_scalar_characters": len(scalar_characters),
            "multiplicity_histogram": dict(sorted(Counter(scalar_characters.values()).items())),
            "maximum_M4_translate_overlap": best_overlap,
            "containing_M4_translates": containing_translates,
        })

    decisions = {
        "local_projective_minimum_is_24": (
            [row["size"] for row in local_orbit_rows] == [1, 8, 24, 48]
            and [row["linear_rank"] for row in local_orbit_rows] == [0, 2, 4, 4]
            and local_cocycles["generated_group_order"] == 288
            and local_cocycles["Z1_dimension"] == 4
            and local_cocycles["B1_dimension"] == 4
            and local_cocycles["H1_dimension"] == 0
        ),
        "section_descent_exists_but_is_not_natural": all(
            row["section_count"] == 9
            and row["faithful_section_count"] == 3
            and row["equivariant_section_count"] == 0
            and row["section_unique_count_histogram"] == {16: 3, 17: 3, 24: 3}
            for row in chart_rows
        ),
        "canonical_Haar_theta_marginal_is_eight_qutrit_blocks": all(
            row["block_size_histogram"] == {3: 8}
            and row["marginal_outcome_count"] == 81
            and row["marginal_normalization_residual"] < TOL
            and all(
                block["affine_difference_rank"] == 2
                and block["distinct_phase_effects"] == 9
                and block["phase_effect_repetition_histogram"] == {9: 9}
                and block["old_M3_witness"] is not None
                for block in row["block_rows"]
            )
            for row in chart_rows
        ) and internal_block_covariance_failures == 0,
        "representative_theta_marginal_generates_direct_sum_M3_power_8": (
            representative_effect_span == 25
            and representative_algebra_dimension == 72
        ),
        "two_theta_charts_sew_to_four_projective_axis_M6_sectors": (
            Counter(intersection.reshape(-1)) == {0: 48, 1: 8, 2: 8}
            and list(intersection.sum(axis=0)) == [3] * 8
            and list(intersection.sum(axis=1)) == [3] * 8
            and projective_line_mismatch == 0
            and sorted(len(component) for component in components) == [4, 4, 4, 4]
            and sorted(component_state_sizes) == [6, 6, 6, 6]
            and joint_local_algebra_dimension == 144
        ),
        "every_theta_pair_and_the_complete_cover_stabilize_at_M6_power_4": (
            all(
                row["entry_histogram"] == {0: 48, 1: 8, 2: 8}
                and row["projective_line_mismatches"] == 0
                and row["component_state_sizes"] == [6, 6, 6, 6]
                and row["generated_algebra_dimension"] == 144
                for row in all_pair_rows
            )
            and sorted(full_cover_component_sizes) == [6, 6, 6, 6]
            and full_cover_algebra_dimension == 144
        ),
        "theta_overlap_Haar_descent_is_Fubini_natural": overlap_residual < TOL,
        "old_global_M4_character_simplex_is_not_retained": (
            maximum_m4_overlap == 3
            and all(row["containing_M4_translates"] == 0 for row in m4_rows)
        ),
    }

    result = {
        "title": "Intrinsic 24-carrier theta restriction and Haar-descent gate",
        "scope": {
            "field": "F3",
            "global_graph": "K_(2,4)",
            "local_graph": "K_(2,3)",
            "global_carrier_dimension": 24,
            "distinction": "chosen section versus canonical Haar marginal versus literal old M4 retention",
        },
        "local_intrinsic_classification": {
            "joint_group_order": 288,
            "orbit_rows": local_orbit_rows,
            "cocycles": local_cocycles,
            "minimum_dimension": len(local_minimum),
            "translation_stabilizer_argument": (
                "the unique proper nonzero invariant subspace is the dimension-2 "
                "span of the size-8 orbit; a carrier stabilized by it is a union "
                "of 9-point cosets and needs at least three quotient points to "
                "affinely span dimension 4, hence has size at least 27; the zero-"
                "stabilizer branch translates to an invariant orbit union and has "
                "minimum 24"
            ),
        },
        "charts": chart_rows,
        "representative_local_algebra": {
            "effect_span": representative_effect_span,
            "generated_algebra_dimension": representative_algebra_dimension,
            "identified_as": "direct sum of eight M3 blocks",
            "internal_GL2_block_covariance_failures": internal_block_covariance_failures,
        },
        "overlap_sewing": {
            "chart_A_omits": 3,
            "chart_B_omits": 0,
            "intersection_matrix": intersection,
            "entry_histogram": dict(sorted(Counter(intersection.reshape(-1)).items())),
            "component_vertex_sizes": sorted(len(component) for component in components),
            "component_state_sizes": sorted(component_state_sizes),
            "projective_line_mismatches": projective_line_mismatch,
            "joint_generated_algebra_dimension": joint_local_algebra_dimension,
            "identified_as": "direct sum of four M6 blocks indexed by P1(F3)",
            "shared_cycle_Fubini_residual": overlap_residual,
            "all_six_chart_pairs": all_pair_rows,
            "complete_four_chart_cover_component_sizes": sorted(full_cover_component_sizes),
            "complete_four_chart_cover_algebra_dimension": full_cover_algebra_dimension,
        },
        "old_M4_test": {
            "rows": m4_rows,
            "maximum_translate_overlap": maximum_m4_overlap,
            "exact_containment_count": sum(row["containing_M4_translates"] for row in m4_rows),
        },
        "decisions": decisions,
        "all_tests_pass": all(decisions.values()),
        "verdict": (
            "PASS local observer recovery, FAIL literal M4 continuity: the section-free "
            "Haar marginal of the intrinsic 24-state phase frame is an internally "
            "covariant bundle of eight exact old-M3 qutrit observers.  Two overlapping "
            "theta charts sew into four six-state projective-decoration-axis sectors. "
            "No causal-equivariant linear section exists, and no scalar internal read "
            "contains the old four-path M4 character simplex."
        ),
        "status": {
            "D56": "derived_contract: the restriction sequence is nonsplit and literal M4 continuity fails",
            "C59": "conditional_extension: conditional on C58's phase frame, canonical Haar descent recovers eight covariant M3 sectors and exact overlap sewing",
            "adoption": "24 is sufficient for local qutrit phenomenology; 241 remains necessary only if literal old global-frame continuity is imposed",
        },
        "limitations": [
            "finite K_(2,4) with its four K_(2,3) theta subcharts only",
            "C59 inherits the conditional status of the chosen uniform phase fiducial in C58",
            "direct-sum recovery is operational, not a unitary identification with the irreducible local 24-character orbit",
            "the result selects neither publication nor geometry postprocessing",
        ],
        "premortem": {
            "analytic_test_first": "CLEAN: exact orbit, cocycle, section, kernel, and character calculations precede effect algebra numerics",
            "observable": "CLEAN: character multiplicities, normalized marginal effects, generated observable algebras, and overlap sectors are explicit",
            "smuggled_assumption": "CLEAN: every chosen section is enumerated and kept separate from section-free Haar descent",
            "physical_vs_algorithmic": "CLEAN: repeated effect labels are coarsened only when the effect operators are exactly identical",
            "scale": "CLEAN WITH LIMIT: theorem is finite-support K_(2,4), not an arbitrary-cover claim",
            "simplest_alternative": "CLEAN: direct-sum M3 recovery is reported instead of forcing a local irreducible-24 identification",
            "falsifier": "any equivariant section, a failed M3 block, non-Fubini overlap, or a contained M4 translate falsifies the verdict",
        },
    }

    if not all(decisions.values()):
        failed = [name for name, passed in decisions.items() if not passed]
        raise AssertionError("failed decisions: " + ", ".join(failed))

    JSON_PATH.write_text(json.dumps(serializable(result), indent=2) + "\n", encoding="utf-8")

    report = f"""# Intrinsic 24-carrier theta descent gate result

## Verdict

**{result['verdict']}**

## Exact local comparison

The independently intrinsic full-`F3^2` theta character problem has joint
group order `288`, orbit sizes `1, 8, 24, 48`, linear spans `0, 2, 4, 4`, and

```text
dim Z^1 = {local_cocycles['Z1_dimension']},
dim B^1 = {local_cocycles['B1_dimension']},
dim H^1 = {local_cocycles['H1_dimension']}.
```

The size-eight orbit spans the unique proper nonzero invariant subspace `T`,
of dimension two.  A carrier with translation stabilizer `T` is a union of
nine-point `T`-cosets and needs at least three quotient points to span the
remaining two dimensions, hence has size at least 27.  With zero translation
stabilizer, vanishing `H^1` translates projective covariance to literal
covariance, whose minimum faithful orbit has size 24.  Thus the proper faithful
projective minimum is also 24.  But restricting the
global carrier through a linear section is not canonical.  For every one of
the four theta subgraphs, the nine sections split exactly as

| distinct projected characters | number of sections |
|---:|---:|
| 16 | 3 |
| 17 | 3 |
| 24 | 3 |

Only the last three can be coordinate-matched to the local intrinsic orbit,
and **none of the nine sections is equivariant under the theta's causal
`S3`**.  Existence of a favorable section is therefore not natural descent.

## Canonical Haar descent

Summing the 729 global phase effects over the nine holonomies invisible to a
theta chart is section-free.  On every chart the resulting 81-outcome POVM:

- is normalized to residual below `{max(row['marginal_normalization_residual'] for row in chart_rows):.3e}`;
- partitions the carrier into eight blocks of rank three;
- has nine distinct qutrit effects on each block, each repeated exactly nine
  times before identical-effect coarse graining;
- and generates `dim = {representative_algebra_dimension} = 8 x 3^2`, namely
  `M3 direct-sum ... direct-sum M3` over the eight nonzero decoration
  covectors.

Every block is affine/coordinate equivalent to the previously certified old
theta-qutrit character simplex.  Internal `GL(2,3)` permutes the eight blocks;
no decoration direction is preferred.  This is exact recovery of the old
**local observer algebra**, not unitary equality with the irreducible local
24-character orbit.

## Sewing two overlapping theta charts

For the established charts on branches `012` and `123`, the two eight-block
partitions have intersection entries

```text
0 repeated 48 times,
1 repeated 8 times,
2 repeated 8 times.
```

The bipartite overlap graph has four connected components.  Each contains six
carrier states and is indexed by one projective decoration direction
`[u] in P1(F3)`.  Consequently the two local algebras jointly generate

```text
M6 direct-sum M6 direct-sum M6 direct-sum M6,
dimension = {joint_local_algebra_dimension}.
```

The same census holds for all six pairs of theta subgraphs.  Adding the third
and fourth charts does not merge the projective sectors: the complete
four-chart cover still generates `M6^4`, dimension
`{full_cover_algebra_dimension}`.  The projective-axis center is therefore a
stable cover invariant on this finite carrier, not a selected-pair artifact.

Further marginalization from either theta chart to their shared cycle agrees
with direct global marginalization to residual `{overlap_residual:.3e}`.  The
overlap is therefore Fubini/refoliation natural even though no linear section
is natural.

## What does not survive

After every one of the eight nonzero scalar internal reads, the 24 weights
restrict to seven scalar characters with multiplicities `6,3,3,3,3,3,3`.
No translate contains the old four-path `M4` simplex; the maximum overlap is
only `{maximum_m4_overlap}/4`.

So the 24-state construction preserves the old operational M3 observers but
does **not** preserve their old M4 sewing scaffold.  Requiring that literal
global frame remains the distinct 241-state continuity problem.  If the
physical continuity criterion is instead local readable algebra plus natural
overlap descent, the 24-state carrier passes.

## Programme status

- `D56 derived_contract`: the theta restriction sequence is nonsplit under
  causal `S3`, and literal old-M4 character continuity fails.
- `C59 conditional_extension`: conditional on C58's uniform phase frame,
  canonical Haar marginalization recovers eight covariant copies of the old
  M3 observer and sews two charts into four projective-axis M6 sectors.
- Nothing here selects publication, geometry response, or a growth law.

## Premortem

All checks are clean, with the explicit finite-support limitation.  The gate
enumerates all sections rather than choosing one, distinguishes character
restriction from operator marginalization, and treats exact repeated effects
as the only licensed coarse graining.
"""
    REPORT_PATH.write_text(report, encoding="utf-8")

    print("=== intrinsic carrier theta descent gate ===")
    print("local orbit sizes                  :", [row["size"] for row in local_orbit_rows])
    print("local H1 dimensions Z/B/H         :", local_cocycles["Z1_dimension"], local_cocycles["B1_dimension"], local_cocycles["H1_dimension"])
    print("section unique-count histogram    :", chart_rows[0]["section_unique_count_histogram"])
    print("equivariant sections per chart    :", [row["equivariant_section_count"] for row in chart_rows])
    print("Haar marginal blocks              : 8 x M3")
    print("representative effect span/algebra:", representative_effect_span, representative_algebra_dimension)
    print("overlap joint algebra             : 4 x M6, dim", joint_local_algebra_dimension)
    print("shared-cycle Fubini residual       : %.3e" % overlap_residual)
    print("maximum old-M4 overlap            :", maximum_m4_overlap, "/ 4")
    print("VERDICT:", result["verdict"])


if __name__ == "__main__":
    main()
