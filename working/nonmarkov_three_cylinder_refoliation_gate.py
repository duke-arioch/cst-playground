"""Three-cylinder projective/refoliation gate for non-Markov CST measures.

Ordinary last-birth projective extension is analytically automatic for every
positive D2.  The nontrivial gate is whether a fixed-diagonal D3 can also be
invariant under both adjacent independent-birth swaps while its last-cylinder
marginal remains a nonclassical D2 with the exact first-cylinder marginal.

The full three-birth space has 4,018 histories and millions of pair orbitals.
For a rigorous existence/lower-bound test we use a deterministic 2,500-orbital
invariant sector.  A null vector in that sector is an exact witness in the full
space; its nullity is only reported as a lower bound on the full freedom.
"""

from __future__ import annotations

import json
import math
import sys
from collections import defaultdict
from pathlib import Path

import numpy as np


HERE = Path(__file__).resolve().parent
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))

import append_only_all_birth_wilson_kernel_gate as all_birth  # noqa: E402
import bond2_cap_covariance_gate as cap  # noqa: E402
import nonmarkov_whole_history_two_cylinder_gate as two  # noqa: E402
import unlabeled_morita_amplitude_cylinder_gate as cylinder  # noqa: E402


peer = cap.peer
TOL = 1.0e-10
SECTOR_SIZE = 2500
JSON_PATH = HERE / "nonmarkov_three_cylinder_refoliation_gate.json"
TWO_JSON_PATH = HERE / "nonmarkov_whole_history_two_cylinder_gate.json"


def serializable(value):
    if isinstance(value, dict):
        return {str(key): serializable(item) for key, item in value.items()}
    if isinstance(value, (tuple, list, set, frozenset)):
        return [serializable(item) for item in value]
    if isinstance(value, np.ndarray):
        return serializable(value.tolist())
    if isinstance(value, np.generic):
        return value.item()
    return value


def max_abs(value):
    array = np.asarray(value)
    return float(np.max(np.abs(array))) if array.size else 0.0


def endpoint_signature(relation, size):
    """Cheap unlabeled invariant; nonzero coarse effect implies full effect."""
    local = tuple(sorted(
        (
            sum(second == event for _, second in relation),
            sum(first == event for first, _ in relation),
        )
        for event in range(size)
    ))
    return (len(relation), local)


def build_three_path_space(two_paths):
    paths = []
    index = {}
    children = [[] for _ in two_paths]
    for parent_index, parent in enumerate(two_paths):
        third_ideals = tuple(
            all_birth.order_ideals(parent["final"], tuple(range(7)))
        )
        for third in third_ideals:
            final = peer.add_birth(parent["final"], 7, third)
            path_index = len(paths)
            key = (parent["first"], parent["second"], third)
            index[key] = path_index
            children[parent_index].append(path_index)
            paths.append({
                "first": parent["first"],
                "second": parent["second"],
                "third": third,
                "parent_index": parent_index,
                "first_index": parent["first_index"],
                "final": final,
                "endpoint_signature": endpoint_signature(final, 8),
                "all_nonneutral": (
                    0 < len(parent["first"]) < 5
                    and 0 < len(parent["second"]) < 6
                    and 0 < len(third) < 7
                ),
            })
    return paths, index, tuple(tuple(row) for row in children)


def swap_first_second(paths, index):
    permutation = np.arange(len(paths), dtype=int)
    for path_index, path in enumerate(paths):
        if 5 in path["second"]:
            continue
        third = frozenset(
            6 if event == 5 else 5 if event == 6 else event
            for event in path["third"]
        )
        permutation[path_index] = index[(
            frozenset(path["second"]),
            frozenset(path["first"]),
            third,
        )]
    return permutation


def swap_second_third(paths, index):
    permutation = np.arange(len(paths), dtype=int)
    for path_index, path in enumerate(paths):
        if 6 in path["third"]:
            continue
        permutation[path_index] = index[(
            frozenset(path["first"]),
            frozenset(path["third"]),
            frozenset(path["second"]),
        )]
    return permutation


def permutation_from_parent_mapping(paths, index, mapping):
    permutation = np.zeros(len(paths), dtype=int)
    for path_index, path in enumerate(paths):
        first = frozenset(mapping[event] for event in path["first"])
        second = frozenset(
            event if event == 5 else mapping[event]
            for event in path["second"]
        )
        third = frozenset(
            event if event in (5, 6) else mapping[event]
            for event in path["third"]
        )
        permutation[path_index] = index[(first, second, third)]
    return permutation


def pair_orbit(left, right, group):
    return tuple(sorted({
        tuple(sorted((int(permutation[left]), int(permutation[right]))))
        for permutation in group
    }))


def reconstruct_two_witness(two_paths, two_index, relation):
    swap = two.swap_permutation(two_paths, two_index)
    automorphisms = peer.seven.poset_automorphisms(
        relation, tuple(range(5))
    )
    automorphism_permutations = tuple(
        two.permutation_from_mapping(two_paths, two_index, mapping)
        for mapping in automorphisms
    )
    group = two.permutation_group(
        (swap,) + automorphism_permutations, len(two_paths)
    )
    orbitals = two.unordered_pair_orbitals(len(two_paths), group)
    saved = json.loads(TWO_JSON_PATH.read_text(encoding="utf-8"))
    coefficients = np.asarray(saved["witness"]["orbital_coefficients"])
    if len(coefficients) != len(orbitals):
        raise RuntimeError("saved two-cylinder orbital basis does not match")
    witness = two.orbital_matrix(coefficients, orbitals, len(two_paths))
    return witness, group


def build_candidate_sector(
    paths, children, group, old_witness, target_size=SECTOR_SIZE
):
    orbitals = {}

    def add(left, right):
        if left == right:
            return
        if not (paths[left]["all_nonneutral"] and paths[right]["all_nonneutral"]):
            return
        orbit = pair_orbit(left, right, group)
        orbitals.setdefault(orbit, orbit)

    old_pairs = [
        (abs(old_witness[left, right]), left, right)
        for left in range(old_witness.shape[0])
        for right in range(left + 1, old_witness.shape[1])
        if abs(old_witness[left, right]) > 1.0e-12
    ]
    old_pairs.sort(reverse=True)
    for _, left_parent, right_parent in old_pairs:
        left_children = children[left_parent]
        right_children = children[right_parent]
        for left in left_children[:3]:
            for right in right_children[:3]:
                add(left, right)
                if len(orbitals) >= target_size:
                    return tuple(orbitals)

    rng = np.random.default_rng(260700096)
    attempts = 0
    while len(orbitals) < target_size and attempts < 2_000_000:
        left = int(rng.integers(0, len(paths)))
        right = int(rng.integers(0, len(paths)))
        add(left, right)
        attempts += 1
    if len(orbitals) < target_size:
        raise RuntimeError("could not populate deterministic orbital sector")
    return tuple(orbitals)


def build_exact_target_sector(paths, children, group, old_witness):
    """Target-guided sector large enough to extend the saved D2 exactly."""
    orbitals = {}
    old_pairs = [
        (abs(old_witness[left, right]), left, right)
        for left in range(old_witness.shape[0])
        for right in range(left + 1, old_witness.shape[1])
        if abs(old_witness[left, right]) > 1.0e-12
    ]
    old_pairs.sort(reverse=True)
    for _, left_parent, right_parent in old_pairs:
        for left in children[left_parent][:2]:
            for right in children[right_parent][:2]:
                orbit = pair_orbit(left, right, group)
                orbitals.setdefault(orbit, orbit)
    return tuple(orbitals)


def constraint_matrix(orbitals, paths, two_count, first_count):
    first_pairs = [
        (left, right)
        for left in range(first_count)
        for right in range(left, first_count)
    ]
    first_pair_index = {pair: i for i, pair in enumerate(first_pairs)}
    matrix = np.zeros((two_count + len(first_pairs), len(orbitals)))
    for orbital_index, orbital in enumerate(orbitals):
        for left, right in orbital:
            left_parent = paths[left]["parent_index"]
            right_parent = paths[right]["parent_index"]
            if left_parent == right_parent:
                matrix[left_parent, orbital_index] += 2.0
            left_first = paths[left]["first_index"]
            right_first = paths[right]["first_index"]
            pair = tuple(sorted((left_first, right_first)))
            matrix[
                two_count + first_pair_index[pair], orbital_index
            ] += 2.0 if left_first == right_first else 1.0
    return matrix, first_pairs


def old_alignment_vector(orbitals, paths, old_witness):
    alignment = np.zeros(len(orbitals))
    for orbital_index, orbital in enumerate(orbitals):
        for left, right in orbital:
            left_parent = paths[left]["parent_index"]
            right_parent = paths[right]["parent_index"]
            if left_parent != right_parent:
                alignment[orbital_index] += (
                    2.0 * old_witness[left_parent, right_parent]
                )
    return alignment


def project_to_nullspace(vector, constraints):
    gram = constraints @ constraints.T
    inverse = np.linalg.pinv(gram, rcond=1.0e-12)
    projected = vector - constraints.T @ inverse @ (constraints @ vector)
    norm = float(np.linalg.norm(projected))
    if norm < 1.0e-12:
        raise RuntimeError("candidate sector has no aligned null vector")
    return projected / norm


def edge_dictionary(coefficients, orbitals):
    edges = defaultdict(float)
    for coefficient, orbital in zip(coefficients, orbitals):
        if abs(coefficient) < 1.0e-14:
            continue
        for edge in orbital:
            edges[edge] += float(coefficient)
    return {
        edge: value for edge, value in edges.items()
        if abs(value) > 1.0e-13
    }


def sparse_cylinder_operator(orbitals, paths, two_count):
    pairs = [
        (left, right)
        for left in range(two_count)
        for right in range(left, two_count)
    ]
    pair_index = {pair: index for index, pair in enumerate(pairs)}
    row_indices = []
    column_indices = []
    values = []
    for column, orbital in enumerate(orbitals):
        column_values = defaultdict(float)
        for left, right in orbital:
            left_parent = paths[left]["parent_index"]
            right_parent = paths[right]["parent_index"]
            pair = tuple(sorted((left_parent, right_parent)))
            column_values[pair_index[pair]] += (
                2.0 if left_parent == right_parent else 1.0
            )
        for row, value in column_values.items():
            row_indices.append(row)
            column_indices.append(column)
            values.append(value)
    return (
        np.asarray(row_indices, dtype=np.int32),
        np.asarray(column_indices, dtype=np.int32),
        np.asarray(values),
        pairs,
    )


def cgls(row_indices, column_indices, values, target, column_count):
    """Sparse conjugate-gradient least squares without a SciPy dependency."""
    def forward(vector):
        return np.bincount(
            row_indices,
            weights=values * vector[column_indices],
            minlength=len(target),
        )

    def transpose(vector):
        return np.bincount(
            column_indices,
            weights=values * vector[row_indices],
            minlength=column_count,
        )

    solution = np.zeros(column_count)
    residual = target.copy()
    gradient = transpose(residual)
    direction = gradient.copy()
    gradient_norm_squared = float(gradient @ gradient)
    target_norm = float(np.linalg.norm(target))
    iterations = 0
    for iteration in range(1500):
        image = forward(direction)
        denominator = float(image @ image)
        if denominator < 1.0e-30:
            break
        step = gradient_norm_squared / denominator
        solution += step * direction
        residual -= step * image
        new_gradient = transpose(residual)
        new_norm_squared = float(new_gradient @ new_gradient)
        iterations = iteration + 1
        if float(np.linalg.norm(residual)) / target_norm < 1.0e-12:
            gradient = new_gradient
            break
        direction = (
            new_gradient
            + (new_norm_squared / gradient_norm_squared) * direction
        )
        gradient = new_gradient
        gradient_norm_squared = new_norm_squared
    return solution, residual, iterations


def exact_previous_witness_extension(
    paths, children, group, old_witness, two_paths, relation, ideals
):
    orbitals = build_exact_target_sector(
        paths, children, group, old_witness
    )
    row_indices, column_indices, values, pairs = sparse_cylinder_operator(
        orbitals, paths, len(two_paths)
    )
    target = np.asarray([old_witness[left, right] for left, right in pairs])
    coefficients, residual, iterations = cgls(
        row_indices, column_indices, values, target, len(orbitals)
    )
    edges = edge_dictionary(coefficients, orbitals)
    recovered = coarse_two_matrix(edges, paths, len(two_paths))
    endpoint_norm, endpoint_count, endpoint_support = endpoint_effect_norm(
        edges, paths
    )

    maximum_bound = 0.0
    family_cache = {}
    for family, couplings in peer.coupling_families().items():
        first_weights, two_weights = two.path_probabilities(
            relation, ideals, two_paths, couplings
        )
        three_weights, _ = three_probabilities(
            paths, two_paths, two_weights, couplings
        )
        bound = whitened_row_bound(edges, three_weights)
        maximum_bound = max(maximum_bound, bound)
        family_cache[family] = (two_weights, three_weights, bound)
    scale = 0.20 / maximum_bound
    minimum_two_eigenvalue = math.inf
    minimum_three_bound = math.inf
    maximum_normalization_residual = 0.0
    for two_weights, three_weights, bound in family_cache.values():
        for sign in (-1, 1):
            kernel = np.diag(two_weights) + sign * scale * old_witness
            minimum_two_eigenvalue = min(
                minimum_two_eigenvalue,
                float(np.linalg.eigvalsh(kernel).min()),
            )
            minimum_three_bound = min(
                minimum_three_bound,
                (1.0 - scale * bound) * float(three_weights.min()),
            )
            maximum_normalization_residual = max(
                maximum_normalization_residual,
                abs(
                    float(three_weights.sum())
                    + sign * scale * 2.0 * sum(edges.values())
                    - 1.0
                ),
            )
    return {
        "target_guided_invariant_orbitals": len(orbitals),
        "sparse_operator_nonzeros": len(values),
        "CGLS_iterations": iterations,
        "relative_two_kernel_residual": (
            float(np.linalg.norm(residual)) / float(np.linalg.norm(target))
        ),
        "maximum_two_kernel_residual": max_abs(recovered - old_witness),
        "three_DGC_residual": sparse_symmetry_residual(edges, group),
        "nonzero_three_history_edges": len(edges),
        "nonneutral_three_history_edges": sum(
            paths[left]["all_nonneutral"]
            and paths[right]["all_nonneutral"]
            for left, right in edges
        ),
        "positivity_scale": scale,
        "maximum_scaled_whitened_row_bound": 0.20,
        "minimum_two_kernel_eigenvalue": minimum_two_eigenvalue,
        "minimum_certified_three_kernel_eigenvalue": minimum_three_bound,
        "maximum_normalization_residual": maximum_normalization_residual,
        "three_endpoint_signature_classes": endpoint_count,
        "three_endpoint_signature_effect_support": endpoint_support,
        "three_endpoint_signature_effect_norm": scale * endpoint_norm,
    }


def coarse_two_matrix(edges, paths, two_count):
    matrix = np.zeros((two_count, two_count))
    for (left, right), value in edges.items():
        left_parent = paths[left]["parent_index"]
        right_parent = paths[right]["parent_index"]
        if left_parent == right_parent:
            matrix[left_parent, left_parent] += 2.0 * value
        else:
            matrix[left_parent, right_parent] += value
            matrix[right_parent, left_parent] += value
    return matrix


def sparse_symmetry_residual(edges, group):
    maximum = 0.0
    for permutation in group:
        for (left, right), value in edges.items():
            transformed = tuple(sorted((
                int(permutation[left]), int(permutation[right])
            )))
            maximum = max(maximum, abs(value - edges.get(transformed, 0.0)))
    return maximum


def endpoint_effect_norm(edges, paths):
    endpoint_keys = tuple(sorted({
        path["endpoint_signature"] for path in paths
    }))
    endpoint_index = {key: index for index, key in enumerate(endpoint_keys)}
    effect = defaultdict(float)
    for (left, right), value in edges.items():
        first = endpoint_index[paths[left]["endpoint_signature"]]
        second = endpoint_index[paths[right]["endpoint_signature"]]
        pair = tuple(sorted((first, second)))
        effect[pair] += 2.0 * value if first == second else value
    norm_squared = sum(
        value * value if left == right else 2.0 * value * value
        for (left, right), value in effect.items()
    )
    return math.sqrt(norm_squared), len(endpoint_keys), len(effect)


def three_probabilities(paths, two_paths, two_weights, couplings):
    weights = np.zeros(len(paths))
    conditionals = np.zeros(len(paths))
    for path_index, path in enumerate(paths):
        parent = two_paths[path["parent_index"]]
        conditional = cylinder.csg_probability(
            parent["final"], 7, path["third"], couplings
        )
        conditionals[path_index] = conditional
        weights[path_index] = two_weights[path["parent_index"]] * conditional
    return weights, conditionals


def whitened_row_bound(edges, weights):
    row_sums = np.zeros(len(weights))
    for (left, right), value in edges.items():
        whitened = abs(value) / math.sqrt(weights[left] * weights[right])
        row_sums[left] += whitened
        row_sums[right] += whitened
    return float(row_sums.max())


def main():
    relation, ideals, two_paths, two_index, future = two.build_path_space()
    old_witness, two_group = reconstruct_two_witness(
        two_paths, two_index, relation
    )
    paths, path_index, children = build_three_path_space(two_paths)
    print("built three-history census:", len(paths), flush=True)

    first_second = swap_first_second(paths, path_index)
    second_third = swap_second_third(paths, path_index)
    automorphisms = peer.seven.poset_automorphisms(
        relation, tuple(range(5))
    )
    parent_permutations = tuple(
        permutation_from_parent_mapping(paths, path_index, mapping)
        for mapping in automorphisms
    )
    group = two.permutation_group(
        (first_second, second_third) + parent_permutations, len(paths)
    )
    print("built refoliation group:", len(group), flush=True)
    exact_extension = exact_previous_witness_extension(
        paths, children, group, old_witness, two_paths, relation, ideals
    )
    print(
        "exact previous-witness extension residual:",
        exact_extension["maximum_two_kernel_residual"],
        flush=True,
    )
    orbitals = build_candidate_sector(
        paths, children, group, old_witness
    )
    print("built invariant orbital sector:", len(orbitals), flush=True)
    constraints, first_pairs = constraint_matrix(
        orbitals, paths, len(two_paths), len(ideals)
    )
    constraint_rank = int(np.linalg.matrix_rank(constraints, tol=TOL))
    lower_bound = len(orbitals) - constraint_rank
    alignment = old_alignment_vector(orbitals, paths, old_witness)
    coefficients = project_to_nullspace(alignment, constraints)
    print("solved constraints: rank", constraint_rank, flush=True)
    edges = edge_dictionary(coefficients, orbitals)
    induced_two = coarse_two_matrix(edges, paths, len(two_paths))

    first_coarse = two.coarse_matrix(two_paths, len(ideals))
    endpoint_two, _ = two.endpoint_matrix(two_paths)
    endpoint_two_effect = endpoint_two @ induced_two @ endpoint_two.T
    endpoint_three_norm, endpoint_three_count, endpoint_three_support = (
        endpoint_effect_norm(edges, paths)
    )
    witness_overlap = float(np.sum(induced_two * old_witness))
    normalized_overlap = witness_overlap / (
        float(np.linalg.norm(induced_two)) * float(np.linalg.norm(old_witness))
    )

    family_rows = []
    family_cache = {}
    maximum_bound = 0.0
    maximum_classical_cylinder_residual = 0.0
    maximum_diagonal_dgc_residual = 0.0
    for family, couplings in peer.coupling_families().items():
        first_weights, two_weights = two.path_probabilities(
            relation, ideals, two_paths, couplings
        )
        three_weights, conditionals = three_probabilities(
            paths, two_paths, two_weights, couplings
        )
        child_sums = np.asarray([
            sum(three_weights[index] for index in child_row)
            for child_row in children
        ])
        classical_cylinder_residual = max_abs(child_sums - two_weights)
        diagonal_dgc_residual = max(
            max_abs(three_weights[permutation] - three_weights)
            for permutation in group
        )
        bound = whitened_row_bound(edges, three_weights)
        maximum_bound = max(maximum_bound, bound)
        maximum_classical_cylinder_residual = max(
            maximum_classical_cylinder_residual,
            classical_cylinder_residual,
        )
        maximum_diagonal_dgc_residual = max(
            maximum_diagonal_dgc_residual, diagonal_dgc_residual
        )
        family_cache[family] = {
            "couplings": couplings,
            "first_weights": first_weights,
            "two_weights": two_weights,
            "three_weights": three_weights,
            "conditionals": conditionals,
            "bound": bound,
            "classical_cylinder_residual": classical_cylinder_residual,
            "diagonal_dgc_residual": diagonal_dgc_residual,
        }

    scale = 0.20 / maximum_bound
    maximum_first_cylinder_residual = 0.0
    maximum_two_diagonal_residual = 0.0
    maximum_normalization_residual = 0.0
    minimum_two_eigenvalue = math.inf
    minimum_three_certified_eigenvalue = math.inf
    for family, data in family_cache.items():
        signs = {}
        for sign in (-1, 1):
            two_kernel = (
                np.diag(data["two_weights"])
                + sign * scale * induced_two
            )
            first_residual = max_abs(
                first_coarse @ two_kernel @ first_coarse.T
                - np.diag(data["first_weights"])
            )
            two_diagonal_residual = max_abs(
                np.diag(two_kernel) - data["two_weights"]
            )
            normalization_residual = abs(
                float(data["three_weights"].sum())
                + sign * scale * 2.0 * sum(edges.values())
                - 1.0
            )
            two_minimum = float(np.linalg.eigvalsh(two_kernel).min())
            certified_three_minimum = (
                (1.0 - scale * data["bound"])
                * float(data["three_weights"].min())
            )
            signs[str(sign)] = {
                "minimum_two_kernel_eigenvalue": two_minimum,
                "certified_three_kernel_eigenvalue_lower_bound": (
                    certified_three_minimum
                ),
                "first_cylinder_residual": first_residual,
                "two_diagonal_residual": two_diagonal_residual,
                "normalization_residual": normalization_residual,
            }
            maximum_first_cylinder_residual = max(
                maximum_first_cylinder_residual, first_residual
            )
            maximum_two_diagonal_residual = max(
                maximum_two_diagonal_residual, two_diagonal_residual
            )
            maximum_normalization_residual = max(
                maximum_normalization_residual, normalization_residual
            )
            minimum_two_eigenvalue = min(
                minimum_two_eigenvalue, two_minimum
            )
            minimum_three_certified_eigenvalue = min(
                minimum_three_certified_eigenvalue,
                certified_three_minimum,
            )
        family_rows.append({
            "family": family,
            "whitened_Gershgorin_bound_after_scaling": scale * data["bound"],
            "classical_last_cylinder_residual": (
                data["classical_cylinder_residual"]
            ),
            "classical_diagonal_DGC_residual": data["diagonal_dgc_residual"],
            "signs": signs,
        })

    perturbation_cylinder_residual = max_abs(
        constraints @ coefficients
    )
    two_diagonal_residual = max_abs(np.diag(induced_two))
    first_perturbation_residual = max_abs(
        first_coarse @ induced_two @ first_coarse.T
    )
    three_symmetry_residual = sparse_symmetry_residual(edges, group)
    two_symmetry_residual = two.symmetry_residual(
        induced_two, two_group
    )
    cross_first_coherence = max(
        abs(induced_two[left, right])
        for left in range(len(two_paths))
        for right in range(len(two_paths))
        if two_paths[left]["first_index"] != two_paths[right]["first_index"]
    )
    nonneutral_edges = sum(
        paths[left]["all_nonneutral"]
        and paths[right]["all_nonneutral"]
        for left, right in edges
    )

    summary = {
        "first_birth_outcomes": len(ideals),
        "two_birth_histories": len(two_paths),
        "three_birth_histories": len(paths),
        "three_birth_endpoint_signature_classes": endpoint_three_count,
        "three_history_symmetry_group_size": len(group),
        "candidate_invariant_orbitals": len(orbitals),
        "candidate_constraint_rank": constraint_rank,
        "extendible_family_dimension_lower_bound": lower_bound,
        "nonzero_three_history_edges": len(edges),
        "nonneutral_three_history_edges": nonneutral_edges,
        "constraint_residual": perturbation_cylinder_residual,
        "two_diagonal_perturbation_residual": two_diagonal_residual,
        "first_cylinder_perturbation_residual": first_perturbation_residual,
        "three_DGC_residual": three_symmetry_residual,
        "induced_two_DGC_residual": two_symmetry_residual,
        "maximum_classical_last_cylinder_residual": (
            maximum_classical_cylinder_residual
        ),
        "maximum_classical_diagonal_DGC_residual": (
            maximum_diagonal_dgc_residual
        ),
        "minimum_two_kernel_eigenvalue": minimum_two_eigenvalue,
        "minimum_certified_three_kernel_eigenvalue": (
            minimum_three_certified_eigenvalue
        ),
        "maximum_first_cylinder_residual": (
            maximum_first_cylinder_residual
        ),
        "maximum_two_diagonal_residual": maximum_two_diagonal_residual,
        "maximum_normalization_residual": maximum_normalization_residual,
        "maximum_scaled_whitened_row_bound": 0.20,
        "perturbation_scale": scale,
        "cross_first_coherence": scale * cross_first_coherence,
        "two_endpoint_effect_norm": (
            scale * float(np.linalg.norm(endpoint_two_effect))
        ),
        "three_endpoint_signature_effect_norm": scale * endpoint_three_norm,
        "three_endpoint_signature_effect_support": endpoint_three_support,
        "overlap_with_previous_two_cylinder_witness": witness_overlap,
        "normalized_overlap_with_previous_witness": normalized_overlap,
        "exact_previous_witness_extension": exact_extension,
    }
    decision = {
        "ordinary_projective_extension_is_selective": False,
        "depth_three_DGC_invariant_extension_exists": lower_bound > 0,
        "previous_two_cylinder_witness_extends_exactly": (
            exact_extension["maximum_two_kernel_residual"] < TOL
            and exact_extension["three_DGC_residual"] < TOL
        ),
        "exact_CSG_diagonals_and_cylinders_pass": (
            maximum_classical_cylinder_residual < TOL
            and maximum_two_diagonal_residual < TOL
            and maximum_first_cylinder_residual < TOL
        ),
        "all_depth_three_refoliations_pass": (
            maximum_diagonal_dgc_residual < TOL
            and three_symmetry_residual < TOL
            and two_symmetry_residual < TOL
        ),
        "strong_positivity_passes_for_both_signs_and_all_families": (
            minimum_two_eigenvalue > -TOL
            and minimum_three_certified_eigenvalue > -TOL
            and exact_extension["minimum_two_kernel_eigenvalue"] > -TOL
            and exact_extension[
                "minimum_certified_three_kernel_eigenvalue"
            ] > -TOL
        ),
        "normalization_passes": maximum_normalization_residual < TOL,
        "nonneutral_nonMarkov_coherence_survives": (
            nonneutral_edges > 0 and scale * cross_first_coherence > TOL
        ),
        "completed_endpoint_effect_survives_at_both_depths": (
            scale * float(np.linalg.norm(endpoint_two_effect)) > TOL
            and scale * endpoint_three_norm > TOL
            and exact_extension[
                "three_endpoint_signature_effect_norm"
            ] > TOL
        ),
        "projective_refoliation_constraints_select_unique_law": (
            lower_bound == 0
        ),
    }
    decision["three_cylinder_existence_gate_passes"] = all(
        value for key, value in decision.items()
        if key not in (
            "ordinary_projective_extension_is_selective",
            "projective_refoliation_constraints_select_unique_law",
            "three_cylinder_existence_gate_passes",
        )
    )

    result = {
        "experiment": "three-cylinder projective/refoliation consistency",
        "premortem": {
            "analytical_test_first_FLAG": (
                "last-birth projective extension alone is automatic for every "
                "positive D2; it cannot select dynamics"
            ),
            "observable": (
                "the image of depth-three DGC-invariant, fixed-diagonal "
                "perturbations under the canonical last-birth cylinder map"
            ),
            "smuggled_assumption_FLAG": (
                "whole-history coherence remains an added law; arbitrary "
                "interior-birth deletion was rejected as noncanonical"
            ),
            "algorithm_artifact": (
                "the 2,500-orbital sector proves existence and a lower bound "
                "only; a separate 34k-scale sparse solve tests exact extension of "
                "the previous witness, and no full-space dimension is claimed"
            ),
            "effect_size": (
                "the scale is chosen only for a positivity certificate; physical "
                "claims use nonzero endpoint effects, not its arbitrary magnitude"
            ),
            "simplest_alternative": (
                "survival may still be generic linear PSD freedom rather than a "
                "dynamical selection mechanism"
            ),
            "falsifier": (
                "zero invariant nullity, failed refoliation covariance, forced "
                "negativity, or zero endpoint image would reject this escape"
            ),
            "endpoint_observable": (
                "the eight-event relation count and sorted past/future-degree "
                "profile; it is isomorphism invariant, and a nonzero effect on "
                "this coarse signature implies a nonzero full unlabeled-endpoint "
                "effect"
            ),
        },
        "analytical_control": {
            "automatic_lift": (
                "v_(i,a)=p(a|i)V_i+noise_(i,a), with noise Gram "
                "w_i[diag(p_i)-p_i p_i^T], gives every PSD D2 an exact PSD D3"
            ),
            "why_revised_gate_is_nontrivial": (
                "the automatic lift depends on the chosen prefix tree and need "
                "not commute with swapping the second and third independent births"
            ),
            "exact_previous_witness_control": (
                "a target-guided invariant sparse CGLS solve requires the D3 "
                "cylinder to reproduce the saved two-cylinder witness itself, "
                "rather than merely a nearby nonclassical kernel"
            ),
        },
        "summary": summary,
        "decision": decision,
        "family_rows": family_rows,
        "witness": {
            "candidate_orbital_coefficients": coefficients,
        },
        "verdict": (
            "A nonneutral, endpoint-visible non-Markov decoherence functional "
            "extends through three births while satisfying all adjacent-birth "
            "refoliations, exact CSG diagonals, both cylinder marginals, and strong "
            "positivity. The saved two-cylinder witness also has an exact sparse "
            "extension. The surviving family is still highly nonunique: the "
            "tested 2,500-orbital sector alone gives the reported dimension lower "
            "bound, so projective/refoliation consistency does not select a law."
        ),
    }
    JSON_PATH.write_text(
        json.dumps(serializable(result), indent=2), encoding="utf-8"
    )

    print("=== non-Markov three-cylinder refoliation gate ===")
    print("histories/endpoints/group:", len(paths), endpoint_three_count, len(group))
    print("sector/rank/nullity lower bound:",
          len(orbitals), constraint_rank, lower_bound)
    print("constraint/DGC residuals:",
          perturbation_cylinder_residual, three_symmetry_residual)
    print("minimum D2 eigenvalue / certified D3 lower bound:",
          minimum_two_eigenvalue, minimum_three_certified_eigenvalue)
    print("endpoint norms D2/D3:",
          summary["two_endpoint_effect_norm"],
          summary["three_endpoint_signature_effect_norm"])
    print("previous-witness normalized overlap:", normalized_overlap)
    print("exact previous-witness extension:", exact_extension)
    print("decision:", decision)
    print("saved", JSON_PATH)


if __name__ == "__main__":
    main()
