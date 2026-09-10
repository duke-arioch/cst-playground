"""Exact K_(2,5) intrinsic-carrier and Haar-tower compatibility gate."""

from __future__ import annotations

import contextlib
import io
import itertools
import json
import runpy
from collections import Counter, defaultdict, deque
from fractions import Fraction
from pathlib import Path

import numpy as np


HERE = Path(__file__).resolve().parent
JSON_PATH = HERE / "support_k25_intrinsic_carrier_tower_gate.json"
REPORT_PATH = HERE / "support_k25_intrinsic_carrier_tower_gate_result.md"
with contextlib.redirect_stdout(io.StringIO()):
    previous = runpy.run_path(str(HERE / "support_intrinsic_carrier_theta_descent_gate.py"))
base = previous["parent"]

MOD = 3
OMEGA = np.exp(2j * np.pi / 3.0)
TOL = 8e-8
GL2 = base["gl2"]()
VECTORS8 = tuple(itertools.product(range(MOD), repeat=8))


def key(value):
    return tuple(int(item) for item in np.asarray(value).reshape(-1))


def path_characters(branch_count):
    dimension = branch_count - 1
    return np.asarray([
        [0] * index + [1] * (dimension - index)
        for index in range(dimension)
    ] + [[0] * dimension], dtype=int)


PATH5 = path_characters(5)


def causal_action(permutation):
    translation = PATH5[permutation[4]]
    targets = np.column_stack([
        (PATH5[permutation[index]] - translation) % MOD for index in range(4)
    ])
    return targets @ base["mod_inverse"](PATH5[:4].T) % MOD


def action_matrix(component, causal):
    result = np.zeros((8, 8), dtype=int)
    for column in range(8):
        vector = np.zeros(8, dtype=int)
        vector[column] = 1
        result[:, column] = (
            component @ vector.reshape(2, 4) @ causal.T % MOD
        ).reshape(-1)
    return result


COMPONENT_GENERATORS = (
    np.asarray(((1, 1), (0, 1)), dtype=int),
    np.asarray(((0, 1), (1, 0)), dtype=int),
)
CAUSAL_GENERATOR_PERMUTATIONS = (
    (1, 0, 2, 3, 4),
    (1, 2, 3, 4, 0),
)
GENERATORS = tuple(
    action_matrix(component, np.eye(4, dtype=int))
    for component in COMPONENT_GENERATORS
) + tuple(
    action_matrix(np.eye(2, dtype=int), causal_action(permutation))
    for permutation in CAUSAL_GENERATOR_PERMUTATIONS
)


def orbit(seed, generators):
    result = {seed}
    queue = deque([seed])
    while queue:
        current = np.asarray(queue.popleft(), dtype=int)
        for generator in generators:
            transformed = key(generator @ current % MOD)
            if transformed not in result:
                result.add(transformed)
                queue.append(transformed)
    return frozenset(result)


def all_orbits(vectors, generators):
    unseen = set(vectors)
    result = []
    while unseen:
        current = orbit(min(unseen), generators)
        result.append(current)
        unseen.difference_update(current)
    return tuple(result)


def affine_rank(points):
    points = tuple(points)
    if len(points) <= 1:
        return 0
    anchor = np.asarray(points[0], dtype=int)
    return base["mod_rank"](np.asarray([
        (np.asarray(point, dtype=int) - anchor) % MOD for point in points[1:]
    ]))


def chart_map(retained_branches):
    return np.row_stack([
        (PATH5[retained_branches[index]] - PATH5[retained_branches[index + 1]]) % MOD
        for index in range(len(retained_branches) - 1)
    ]) % MOD


def kernel_basis(map_matrix):
    ambient_dimension = map_matrix.shape[1]
    null_vectors = [
        np.asarray(values, dtype=int)
        for values in itertools.product(range(MOD), repeat=ambient_dimension)
        if any(values) and np.all(map_matrix @ np.asarray(values, dtype=int) % MOD == 0)
    ]
    result = []
    for vector in null_vectors:
        trial = (
            np.column_stack((*result, vector))
            if result else vector.reshape(ambient_dimension, 1)
        )
        if base["mod_rank"](trial) > len(result):
            result.append(vector)
        if len(result) == ambient_dimension - map_matrix.shape[0]:
            break
    return np.column_stack(result)


def right_inverse(map_matrix):
    ambient_dimension = map_matrix.shape[1]
    columns = []
    identity = np.eye(map_matrix.shape[0], dtype=int)
    candidates = tuple(
        np.asarray(values, dtype=int)
        for values in itertools.product(range(MOD), repeat=ambient_dimension)
    )
    for column in range(map_matrix.shape[0]):
        columns.append(next(
            vector for vector in candidates
            if np.array_equal(map_matrix @ vector % MOD, identity[:, column])
        ))
    return np.column_stack(columns)


def block_partition(carrier_matrices, map_matrix):
    kernel = kernel_basis(map_matrix)
    blocks = defaultdict(list)
    for index, weight in enumerate(carrier_matrices):
        blocks[key(weight @ kernel % MOD)].append(index)
    return kernel, blocks


def projected_block(carrier_matrices, indices, map_matrix):
    section = right_inverse(map_matrix)
    return tuple(carrier_matrices[index] @ section % MOD for index in indices)


def marginal_effects(weights, map_matrix):
    weights = tuple(np.asarray(weight, dtype=int) for weight in weights)
    rank = map_matrix.shape[0]
    section = right_inverse(map_matrix)
    kernel = kernel_basis(map_matrix)
    projected = np.asarray([weight @ section % MOD for weight in weights], dtype=int)
    invisible = np.asarray([weight @ kernel % MOD for weight in weights], dtype=int)
    mask = np.all(
        invisible[:, None, :, :] == invisible[None, :, :, :], axis=(2, 3)
    )
    outcomes = tuple(itertools.product(range(MOD), repeat=2 * rank))
    effects = []
    for values in outcomes:
        outcome = np.asarray(values, dtype=int).reshape(2, rank)
        phases = OMEGA ** (
            np.sum(projected * outcome[None, :, :], axis=(1, 2)) % MOD
        )
        effects.append(mask * np.outer(phases, phases.conj()) / (MOD ** (2 * rank)))
    return outcomes, tuple(effects)


def translated_containment(block, local_carrier):
    block = set(key(weight) for weight in block)
    best = 0
    count = 0
    for translation_values in itertools.product(range(MOD), repeat=6):
        translation = np.asarray(translation_values, dtype=int)
        translated = {
            key((np.asarray(weight, dtype=int) + translation) % MOD)
            for weight in local_carrier
        }
        overlap = len(translated & block)
        best = max(best, overlap)
        count += int(translated <= block)
    return best, count


def carrier_face_audit(carrier, local_carrier, omitted_branch=4):
    matrices = tuple(np.asarray(weight, dtype=int).reshape(2, 4) for weight in carrier)
    retained = tuple(index for index in range(5) if index != omitted_branch)
    map_matrix = chart_map(retained)
    _kernel, blocks = block_partition(matrices, map_matrix)
    rows = []
    maximum_overlap = 0
    total_containments = 0
    for block_key, indices in sorted(blocks.items()):
        projected = projected_block(matrices, indices, map_matrix)
        if len(projected) >= len(local_carrier):
            best, count = translated_containment(projected, local_carrier)
        else:
            best, count = len(projected), 0
        maximum_overlap = max(maximum_overlap, best)
        total_containments += count
        rows.append({
            "kernel_character": block_key,
            "size": len(indices),
            "maximum_local24_translate_overlap": best,
            "local24_translate_containments": count,
        })
    return {
        "block_size_histogram": dict(sorted(Counter(len(indices) for indices in blocks.values()).items())),
        "maximum_local24_translate_overlap": maximum_overlap,
        "local24_translate_containments": total_containments,
        "blocks": rows,
    }


def pair_orbits(size, generator_maps):
    unseen = set(itertools.product(range(size), repeat=2))
    result = []
    while unseen:
        seed = min(unseen)
        current = {seed}
        queue = deque([seed])
        while queue:
            first, second = queue.popleft()
            for mapping in generator_maps:
                transformed = (mapping[first], mapping[second])
                if transformed not in current:
                    current.add(transformed)
                    queue.append(transformed)
        result.append(frozenset(current))
        unseen.difference_update(current)
    return tuple(result)


def orbital_matrices(size, orbits):
    result = []
    for current in orbits:
        matrix = np.zeros((size, size), dtype=complex)
        for row, column in current:
            matrix[row, column] = 1.0
        result.append(matrix)
    return tuple(result)


def phase_orbit_effects(carrier, holonomy_orbits):
    weights = np.asarray(carrier, dtype=int)
    effects = []
    for current in holonomy_orbits:
        effect = np.zeros((len(carrier), len(carrier)), dtype=complex)
        for holonomy in current:
            phases = OMEGA ** (weights @ np.asarray(holonomy, dtype=int) % MOD)
            effect += np.outer(phases, phases.conj()) / (MOD ** 8)
        effects.append(effect)
    return tuple(effects)


def simultaneous_sector_projectors(commuting_basis):
    hermitian_residual = max(
        float(np.max(np.abs(operator - operator.conj().T)))
        for operator in commuting_basis
    )
    hermitian = tuple(
        (operator + operator.conj().T) / 2 for operator in commuting_basis
    )
    probe = sum(
        (index + 1) * np.sqrt(index + 2) * operator
        for index, operator in enumerate(hermitian)
    )
    eigenvalues, eigenvectors = np.linalg.eigh(probe)
    clusters = []
    for index, eigenvalue in enumerate(eigenvalues):
        if not clusters or abs(eigenvalue - clusters[-1][0]) > 1e-7:
            clusters.append([eigenvalue, [index]])
        else:
            clusters[-1][1].append(index)
    projectors = tuple(
        eigenvectors[:, indices] @ eigenvectors[:, indices].conj().T
        for _eigenvalue, indices in clusters
    )
    scalar_sector_residual = 0.0
    for projector in projectors:
        rank = round(float(np.trace(projector).real))
        for operator in commuting_basis:
            scalar = np.trace(projector @ operator) / rank
            scalar_sector_residual = max(
                scalar_sector_residual,
                float(np.max(np.abs(
                    projector @ operator @ projector - scalar * projector
                ))),
            )
    return projectors, hermitian_residual, scalar_sector_residual


def permutation_components(carrier_matrices, face_sectors):
    carrier_index = {key(weight): index for index, weight in enumerate(carrier_matrices)}
    failures = 0
    for permutation in itertools.permutations(range(5)):
        causal = causal_action(permutation)
        for face, sector in enumerate(face_sectors):
            image = {
                carrier_index[key(carrier_matrices[index] @ causal.T % MOD)]
                for index in sector
            }
            failures += int(image != face_sectors[permutation[face]])
    return failures


def serializable(value):
    if isinstance(value, Fraction):
        return str(value)
    if isinstance(value, np.ndarray):
        return value.tolist()
    if isinstance(value, np.generic):
        return value.item()
    if isinstance(value, dict):
        return {str(name): serializable(item) for name, item in value.items()}
    if isinstance(value, (tuple, list, set, frozenset)):
        return [serializable(item) for item in value]
    return value


def main():
    orbits = all_orbits(VECTORS8, GENERATORS)
    orbit_rows = tuple(sorted((
        {
            "size": len(current),
            "matrix_rank": base["mod_rank"](
                np.asarray(next(iter(current)), dtype=int).reshape(2, 4)
            ),
            "affine_rank": affine_rank(current),
            "linear_rank": base["mod_rank"](np.asarray(tuple(current), dtype=int)),
            "representative": min(current),
        }
        for current in orbits
    ), key=lambda row: (row["size"], row["representative"])))
    minimum_orbit = next(current for current in orbits if len(current) == 40)
    tower_orbit = next(current for current in orbits if len(current) == 120)

    cocycles = previous["generic_cocycle_dimensions"](GENERATORS)

    local_actions = tuple(
        base["action_matrix"](component, causal)
        for component in GL2 for causal in base["s4_character_actions"]()
    )
    local_orbits = base["group_orbits"](base["VECTORS6"], local_actions)
    local_carrier = tuple(sorted(next(current for current in local_orbits if len(current) == 24)))

    small_orbits = tuple(
        current for current in orbits if len(current) <= 120
    )
    small_orbit_rows = []
    for current in sorted(small_orbits, key=lambda item: (len(item), min(item))):
        audit = carrier_face_audit(current, local_carrier)
        small_orbit_rows.append({
            "size": len(current),
            "representative": min(current),
            **audit,
        })

    compatible_unions = []
    for mask in range(1, 1 << len(small_orbits)):
        selected = tuple(
            small_orbits[index] for index in range(len(small_orbits))
            if mask & (1 << index)
        )
        size = sum(len(current) for current in selected)
        if size > 120:
            continue
        union = frozenset().union(*selected)
        if affine_rank(union) != 8:
            continue
        audit = carrier_face_audit(union, local_carrier)
        if audit["local24_translate_containments"]:
            compatible_unions.append({
                "size": size,
                "orbit_sizes": sorted(len(current) for current in selected),
                "containments": audit["local24_translate_containments"],
            })

    minimum_matrices = tuple(
        np.asarray(weight, dtype=int).reshape(2, 4) for weight in sorted(minimum_orbit)
    )
    minimum_face_rows = []
    for omitted in range(5):
        retained = tuple(index for index in range(5) if index != omitted)
        map_matrix = chart_map(retained)
        _kernel, blocks = block_partition(minimum_matrices, map_matrix)
        minimum_face_rows.append({
            "omitted_branch": omitted,
            "block_size_histogram": dict(sorted(Counter(len(indices) for indices in blocks.values()).items())),
            "zero_kernel_block_size": len(blocks.get((0, 0), ())),
        })

    tower_carrier = tuple(sorted(tower_orbit))
    tower_matrices = tuple(
        np.asarray(weight, dtype=int).reshape(2, 4) for weight in tower_carrier
    )
    face_rows = []
    face_sectors = []
    face_phase_residual = 0.0
    for omitted in range(5):
        retained = tuple(index for index in range(5) if index != omitted)
        map_matrix = chart_map(retained)
        _kernel, blocks = block_partition(tower_matrices, map_matrix)
        zero_indices = frozenset(blocks[(0, 0)])
        face_sectors.append(zero_indices)
        section = right_inverse(map_matrix)
        projected_pairs = sorted(
            (key(tower_matrices[index] @ section % MOD), index)
            for index in zero_indices
        )
        projected = tuple(pair[0] for pair in projected_pairs)
        ordered_indices = tuple(pair[1] for pair in projected_pairs)
        literal_match = projected == local_carrier
        for outcome_values in itertools.product(range(MOD), repeat=6):
            outcome = np.asarray(outcome_values, dtype=int).reshape(2, 3)
            global_phases = OMEGA ** np.asarray([
                int(np.sum((tower_matrices[index] @ section % MOD) * outcome)) % MOD
                for index in ordered_indices
            ])
            local_phases = OMEGA ** np.asarray([
                int(np.sum(np.asarray(weight).reshape(2, 3) * outcome)) % MOD
                for weight in local_carrier
            ])
            face_phase_residual = max(
                face_phase_residual,
                float(np.max(np.abs(
                    np.outer(global_phases, global_phases.conj()) / 729
                    - np.outer(local_phases, local_phases.conj()) / 729
                ))),
            )
        face_rows.append({
            "omitted_branch": omitted,
            "block_size_histogram": dict(sorted(Counter(len(indices) for indices in blocks.values()).items())),
            "zero_kernel_sector_size": len(zero_indices),
            "zero_sector_is_literal_D55_carrier": literal_match,
        })

    membership_histogram = Counter(
        sum(index in sector for sector in face_sectors) for index in range(120)
    )
    pair_intersection_histogram = Counter(
        len(first & second) for first, second in itertools.combinations(face_sectors, 2)
    )
    face_covariance_failures = permutation_components(tower_matrices, face_sectors)

    carrier_index = {weight: index for index, weight in enumerate(tower_carrier)}
    generator_maps = tuple(
        tuple(carrier_index[key(generator @ np.asarray(weight) % MOD)] for weight in tower_carrier)
        for generator in GENERATORS
    )
    carrier_pair_orbits = pair_orbits(120, generator_maps)
    orbitals = orbital_matrices(120, carrier_pair_orbits)
    commutant_commutator, _ = base["maximum_commutator"](orbitals)
    commutant_dimension = len(orbitals)
    center_dimension = base["commutant_center_dimension"](orbitals)

    dual_generators = tuple(base["mod_inverse"](generator).T % MOD for generator in GENERATORS)
    holonomy_orbits = all_orbits(VECTORS8, dual_generators)
    phase_effects = phase_orbit_effects(tower_carrier, holonomy_orbits)
    phase_normalization_residual = float(np.max(np.abs(sum(phase_effects) - np.eye(120))))
    phase_span = base["operator_span_rank"](phase_effects)
    phase_algebra_dimension = base["generated_algebra_dimension"](phase_effects)
    phase_commutator, _ = base["maximum_commutator"](phase_effects)
    sector_projectors, orbital_hermiticity_residual, scalar_sector_residual = (
        simultaneous_sector_projectors(orbitals)
    )
    sector_ranks = tuple(sorted(
        round(float(np.trace(projector).real)) for projector in sector_projectors
    ))
    distributions, rationalization_residual = base["sector_distributions"](
        phase_effects, sector_projectors
    )
    maximum_tv, maximum_tv_pair = base["maximum_sector_tv"](distributions)

    chain_rows = []
    maximum_chain_residual = 0.0
    parent_swap_failures = 0
    for retained_theta in itertools.combinations(range(5), 3):
        complement = tuple(index for index in range(5) if index not in retained_theta)
        swap = list(range(5))
        swap[complement[0]], swap[complement[1]] = complement[1], complement[0]
        swap_action = causal_action(tuple(swap))
        first_face = face_sectors[complement[0]]
        second_face = face_sectors[complement[1]]
        image = {
            carrier_index[key(tower_matrices[index] @ swap_action.T % MOD)]
            for index in first_face
        }
        parent_swap_failures += int(image != second_face)
        for omitted_face in complement:
            retained_face = tuple(index for index in range(5) if index != omitted_face)
            face_map = chart_map(retained_face)
            face_section = right_inverse(face_map)
            local_omitted_position = retained_face.index(next(
                branch for branch in retained_face if branch not in retained_theta
            ))
            local_theta_map = previous["chart_map"](local_omitted_position)
            direct_theta_map = chart_map(retained_theta)
            composition_residual = int(np.max(np.abs(
                local_theta_map @ face_map % MOD - direct_theta_map
            )))
            zero_indices = face_sectors[omitted_face]
            ordered_pairs = sorted(
                (key(tower_matrices[index] @ face_section % MOD), index)
                for index in zero_indices
            )
            ordered_global_weights = tuple(tower_matrices[pair[1]] for pair in ordered_pairs)
            local_outcomes, local_effects = marginal_effects(
                tuple(np.asarray(weight).reshape(2, 3) for weight in local_carrier),
                local_theta_map,
            )
            direct_outcomes, direct_effects = marginal_effects(
                ordered_global_weights, direct_theta_map
            )
            outcome_match = local_outcomes == direct_outcomes
            residual = max(
                float(np.max(np.abs(first - second)))
                for first, second in zip(local_effects, direct_effects)
            )
            maximum_chain_residual = max(maximum_chain_residual, residual)
            chain_rows.append({
                "retained_theta": retained_theta,
                "parent_face_omits": omitted_face,
                "map_composition_residual_mod3": composition_residual,
                "outcome_labels_match": outcome_match,
                "phase_effect_Fubini_residual": residual,
            })

    direct_theta_rows = []
    for retained_theta in itertools.combinations(range(5), 3):
        map_matrix = chart_map(retained_theta)
        _kernel, blocks = block_partition(tower_matrices, map_matrix)
        section = right_inverse(map_matrix)
        affine_rows = []
        for indices in blocks.values():
            weights = tuple(tower_matrices[index] @ section % MOD for index in indices)
            affine_rows.append((
                len(indices),
                0 if len(indices) == 1 else base["mod_rank"](np.asarray([
                    (weight - weights[0]).reshape(-1) % MOD for weight in weights[1:]
                ])),
            ))
        direct_theta_rows.append({
            "retained_theta": retained_theta,
            "block_size_histogram": dict(sorted(Counter(len(indices) for indices in blocks.values()).items())),
            "size_affine_rank_histogram": {
                str(pair): count for pair, count in sorted(Counter(affine_rows).items())
            },
        })

    decisions = {
        "K25_character_module_is_irreducible_with_projective_minimum_40": (
            len(orbits) == 12
            and sorted(len(current) for current in orbits)
            == [1, 40, 80, 80, 120, 480, 480, 720, 720, 960, 1440, 1440]
            and all(row["linear_rank"] == 8 for row in orbit_rows if row["size"] > 1)
            and cocycles["generated_group_order"] == 5760
            and cocycles["Z1_dimension"] == cocycles["B1_dimension"] == 8
            and cocycles["H1_dimension"] == 0
        ),
        "rankwise_minimum_40_fails_K24_support_locality": all(
            row["block_size_histogram"] == {5: 8}
            and row["zero_kernel_block_size"] == 0
            for row in minimum_face_rows
        ),
        "unique_minimum_tower_compatible_carrier_has_dimension_120": (
            compatible_unions == [{"size": 120, "orbit_sizes": [120], "containments": 1}]
        ),
        "tower_carrier_is_five_disjoint_literal_D55_face_carriers": (
            all(
                row["block_size_histogram"] == {12: 8, 24: 1}
                and row["zero_kernel_sector_size"] == 24
                and row["zero_sector_is_literal_D55_carrier"]
                for row in face_rows
            )
            and membership_histogram == {1: 120}
            and pair_intersection_histogram == {0: 10}
            and face_covariance_failures == 0
            and face_phase_residual < TOL
        ),
        "tower_carrier_invariant_algebra_is_abelian_dimension_11": (
            commutant_dimension == center_dimension == 11
            and commutant_commutator < TOL
            and orbital_hermiticity_residual < TOL
        ),
        "tower_phase_frame_is_normalized_informative_and_refoliating": (
            sorted(len(current) for current in holonomy_orbits)
            == [1, 40, 80, 80, 120, 480, 480, 720, 720, 960, 1440, 1440]
            and phase_normalization_residual < TOL
            and phase_span == 8
            and phase_algebra_dimension == 11
            and phase_commutator < TOL
            and sum(sector_ranks) == 120
            and len(sector_ranks) == 11
            and scalar_sector_residual < TOL
            and maximum_tv == Fraction(502, 729)
            and rationalization_residual < TOL
        ),
        "all_twenty_K25_K24_K23_Haar_squares_commute_with_parent_provenance": (
            len(chain_rows) == 20
            and all(
                row["map_composition_residual_mod3"] == 0
                and row["outcome_labels_match"]
                and row["phase_effect_Fubini_residual"] < TOL
                for row in chain_rows
            )
            and parent_swap_failures == 0
            and all(row["block_size_histogram"] == {3: 24, 6: 8} for row in direct_theta_rows)
        ),
    }

    result = {
        "title": "K_(2,5) intrinsic-carrier and Haar-tower gate",
        "scope": {
            "field": "F3",
            "global_graph": "K_(2,5)",
            "tower": "K_(2,5) -> K_(2,4) -> K_(2,3)",
            "separation": "rankwise minimum versus support-natural minimum versus conditional phase instrument",
        },
        "K25_character_classification": {
            "joint_group": "GL(2,3) x S5",
            "joint_group_order": 5760,
            "orbit_rows": orbit_rows,
            "cocycles": cocycles,
            "rankwise_minimum_dimension": 40,
        },
        "rankwise_minimum_face_audit": minimum_face_rows,
        "small_orbit_face_containment_audit": small_orbit_rows,
        "tower_minimum": {
            "dimension": 120,
            "compatible_invariant_unions_at_or_below_120": compatible_unions,
            "face_rows": face_rows,
            "face_membership_histogram": dict(membership_histogram),
            "face_pair_intersection_histogram": dict(pair_intersection_histogram),
            "S5_face_covariance_failures": face_covariance_failures,
            "D55_phase_compression_residual": face_phase_residual,
            "interpretation": "Induced five-face carrier: one disjoint 24-state D55 sector per K_(2,4) face",
        },
        "tower_phase_frame": {
            "outcome_count": MOD ** 8,
            "holonomy_orbit_sizes": sorted(len(current) for current in holonomy_orbits),
            "commutant_dimension": commutant_dimension,
            "center_dimension": center_dimension,
            "maximum_commutant_commutator": commutant_commutator,
            "phase_normalization_residual": phase_normalization_residual,
            "phase_effect_span": phase_span,
            "phase_generated_algebra_dimension": phase_algebra_dimension,
            "maximum_phase_effect_commutator": phase_commutator,
            "sector_ranks": sector_ranks,
            "maximum_sector_TV": maximum_tv,
            "maximum_sector_TV_pair": maximum_tv_pair,
            "rationalization_residual": rationalization_residual,
            "scalar_sector_residual": scalar_sector_residual,
        },
        "tower_composition": {
            "chain_rows": chain_rows,
            "maximum_phase_effect_Fubini_residual": maximum_chain_residual,
            "parent_face_swap_covariance_failures": parent_swap_failures,
            "parent_face_sector_overlap": 0,
            "direct_K23_marginal_rows": direct_theta_rows,
            "interpretation": "descent is Fubini-natural after retaining the intrinsic parent-face provenance sector; two parents of one theta are orthogonal but canonically S5-related",
        },
        "decisions": decisions,
        "all_tests_pass": all(decisions.values()),
        "verdict": (
            "PASS, WITH A PRINCIPLE CHANGE: minimum dimension at each rank is not "
            "functorial.  K_(2,5)'s intrinsic minimum has dimension 40 but no "
            "K_(2,4)-supported sector.  The unique minimum support-natural carrier "
            "has dimension 120 and is the S5-covariant direct sum of five literal "
            "24-state D55 face carriers.  Its invariant algebra remains Abelian, "
            "and all twenty Haar descent squares commute when the derived parent-"
            "face provenance is retained."
        ),
        "status": {
            "D57": "derived_contract: rankwise minimality fails locality; support-natural minimality selects the 120-state induced five-face carrier",
            "C60": "conditional_extension: the uniform 6561-outcome phase frame on the 120-carrier is normalized, informative, refoliating, and Haar-compatible with C58/C59 on all twenty chains",
            "adoption": "the 120-carrier is the current finite tower candidate, not yet an arbitrary-n theorem or growth law",
        },
        "limitations": [
            "one finite tower K_(2,5) -> K_(2,4) -> K_(2,3), not arbitrary n",
            "C60 inherits the unselected uniform-fiducial status of C58",
            "parent-face provenance is retained; strict identification of the two parent copies is neither derived nor imposed",
            "no publication trigger, geometry postprocessing, append amplitude, or cosmological state is selected",
        ],
        "premortem": {
            "analytic_test_first": "CLEAN: exact module, orbit, cocycle and support-block calculations precede phase effects",
            "observable": "CLEAN: support-local subcarriers and Haar conditional expectations are coordinate-free; section descent is not used",
            "smuggled_assumption": "CLEAN: rankwise and support-natural minima are separately classified; parent provenance is retained rather than erased",
            "physical_vs_algorithmic": "CLEAN: branch labels enter only through S5-covariant face incidence and are exhaustively permuted",
            "scale": "CLEAN WITH LIMIT: exact finite effects are order one, but no large-n scaling claim is made",
            "simplest_alternative": "CLEAN: the 40-state minimum is explicitly retained as the cheaper nonlocal alternative and rejected only by the named support criterion",
            "falsifier": "a sub-120 covariant carrier containing D55, a failed face compression, non-Abelian 120 commutant, or one noncommuting Haar square falsifies the result",
        },
    }

    if not all(decisions.values()):
        print("phase diagnostics:", {
            "holonomy_orbits": sorted(len(current) for current in holonomy_orbits),
            "normalization": phase_normalization_residual,
            "span": phase_span,
            "algebra": phase_algebra_dimension,
            "commutator": phase_commutator,
            "sector_ranks": sector_ranks,
            "maximum_tv": maximum_tv,
            "rationalization": rationalization_residual,
        })
        raise AssertionError("failed decisions: " + ", ".join(
            name for name, passed in decisions.items() if not passed
        ))

    JSON_PATH.write_text(json.dumps(serializable(result), indent=2) + "\n", encoding="utf-8")
    report = f"""# K_(2,5) intrinsic-carrier tower gate result

## Verdict

**{result['verdict']}**

## Rankwise classification

The joint `GL(2,3) x S5` group has order 5,760 on
`F3^2 tensor F3^4`.  Its twelve character orbits have sizes

```text
1, 40, 80, 80, 120, 480, 480, 720, 720, 960, 1440, 1440.
```

Every nonzero orbit spans all eight dimensions, while
`dim Z^1=dim B^1=8` and `H^1=0`.  The exact proper faithful projective
minimum is therefore 40.

That 40-state carrier fails the locality gate: on every four-branch face its
Haar blocks are `8 x 5`, and no block has complement character zero.  It
contains no character sector supported entirely on a `K_(2,4)` face.

## The support-natural minimum

Exhausting every joint orbit and every invariant orbit union of total size at
most 120 gives one compatible answer: the unique 120-state rank-one orbit.
For each of the five four-branch faces its Haar block census is

```text
one zero-complement block of size 24,
eight nonzero-complement blocks of size 12.
```

The zero block projects **literally**, not merely projectively, to D55's
24-character carrier.  The five zero blocks are pairwise disjoint and
partition all 120 states; `S5` permutes them with zero failures.  Thus

```text
H_120 = direct_sum_(five K_(2,4) faces) H_24(face).
```

This is the induced/provenance carrier.  Naturality, rather than absolute
rankwise minimality, changes the required capacity from 40 to 120.

## Coherent phase read

The 120-carrier permutation commutant is Abelian with dimension 11.  The
canonical 6,561-outcome uniform phase frame has twelve symmetry-orbit effects;
they normalize to residual `{phase_normalization_residual:.3e}`, span
dimension {phase_span}, generate all {phase_algebra_dimension} invariant
sectors, and commute to residual `{phase_commutator:.3e}`.  Sector ranks are

```text
{', '.join(str(rank) for rank in sector_ranks)}
```

and the maximum exact sector TV is `{maximum_tv}`.  Support naturality has not
revived the earlier noncommutative refoliation obstruction.

Haar marginalization to a face followed by compression to its canonical
zero-complement sector reproduces C58's complete 729-outcome phase frame with
maximum residual `{face_phase_residual:.3e}`.

## The complete three-level tower

There are ten theta subgraphs and two four-branch parents for each, hence
twenty chains

```text
K_(2,5) -> K_(2,4) -> K_(2,3).
```

All twenty restriction maps compose exactly over `F3`, and sequential Haar
descent agrees with direct descent after parent-sector compression with
maximum residual `{maximum_chain_residual:.3e}`.  The two parent sectors for a
common theta are orthogonal, while the transposition of the two complementary
branches maps them into one another with zero covariance failures.

The parent identity is therefore durable provenance already encoded by
character support.  Erasing it would be an additional quotient, not
naturality.  The uncompressed direct theta marginal honestly contains extra
context sectors: on every theta it has 24 blocks of size three and eight of
size six.

## Programme status

- `D57 derived_contract`: absolute rankwise minimality is not functorial;
  support-natural minimality selects the 120-state five-face induced carrier.
- `C60 conditional_extension`: conditional on the uniform phase fiducial, the
  120-carrier is normalized, informative, strictly refoliating, and compatible
  with C58/C59 on all twenty Haar squares.
- This is still one finite tower.  It selects no growth amplitudes,
  publication, geometry response, or cosmological state.

## Premortem

All seven checks are clean with the explicit finite-rank limitation.  The
gate tested rather than assumed rankwise minimality, used support and Haar
conditional expectations rather than a section, and retained the intrinsic
parent-context record.
"""
    REPORT_PATH.write_text(report, encoding="utf-8")

    print("=== K_(2,5) intrinsic-carrier tower gate ===")
    print("character orbit sizes             :", sorted(len(current) for current in orbits))
    print("cohomology Z/B/H                  :", cocycles["Z1_dimension"], cocycles["B1_dimension"], cocycles["H1_dimension"])
    print("rankwise / tower minimum          : 40 / 120")
    print("120 face decomposition            : 5 x 24, disjoint and S5-covariant")
    print("commutant / center                :", commutant_dimension, center_dimension)
    print("phase span / generated algebra    :", phase_span, phase_algebra_dimension)
    print("maximum sector TV                 :", maximum_tv)
    print("twenty-chain Fubini residual       : %.3e" % maximum_chain_residual)
    print("VERDICT:", result["verdict"])


if __name__ == "__main__":
    main()
