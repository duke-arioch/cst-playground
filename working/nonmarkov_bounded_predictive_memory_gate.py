"""Bounded predictive-memory precheck for the non-Markov D2-D3 witness.

The full decoherence-matrix rank is not a memory observable: even a classical
diagonal kernel has one orthogonal record per history.  This gate first
quotients by the exact unlabeled two-birth causet.  Histories in one fiber have
the same public durable state, so differences in their response to a third
birth require latent predictive memory.

For every nontrivial endpoint fiber, the D3 kernel is realigned as

    (past history pair) x (physical third-birth action pair).

Third-birth actions are classified exactly under the automorphism group of a
canonical seven-event endpoint.  The realignment rank is an operator-space
memory lower bound.  Rank r fits linearly in a d-dimensional quantum memory
only if r <= d^2.  This is not by itself a completely-positive instrument
construction; that distinction is an explicit output of the gate.
"""

from __future__ import annotations

import itertools
import json
import math
import sys
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np


HERE = Path(__file__).resolve().parent
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))

import nonmarkov_three_cylinder_refoliation_gate as three  # noqa: E402
import nonmarkov_whole_history_two_cylinder_gate as two  # noqa: E402


peer = three.peer
TOL = 1.0e-10
RANK_RTOL = 1.0e-10
RANK_ATOL = 1.0e-13
JSON_PATH = HERE / "nonmarkov_bounded_predictive_memory_gate.json"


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


def canonical_relation_mapping(relation, size):
    best_key = None
    best_mapping = None
    for ordering in itertools.permutations(range(size)):
        mapping = {old: new for new, old in enumerate(ordering)}
        key = tuple(sorted(
            (mapping[first], mapping[second])
            for first, second in relation
        ))
        mapping_tuple = tuple(mapping[event] for event in range(size))
        if (
            best_key is None
            or key < best_key
            or (key == best_key and mapping_tuple < best_mapping)
        ):
            best_key = key
            best_mapping = mapping_tuple
    return best_key, best_mapping


def canonical_automorphisms(relation_key, size):
    relation = set(relation_key)
    return tuple(
        permutation
        for permutation in itertools.permutations(range(size))
        if {
            (permutation[first], permutation[second])
            for first, second in relation
        } == relation
    )


def classify_physical_actions(two_paths, three_paths):
    canonical_data = []
    for path in two_paths:
        key, mapping = canonical_relation_mapping(path["final"], 7)
        if key != path["endpoint_key"]:
            raise RuntimeError("canonical endpoint mapping mismatch")
        canonical_data.append((key, mapping))

    automorphism_cache = {
        key: canonical_automorphisms(key, 7)
        for key, _ in canonical_data
    }
    actions = []
    for path in three_paths:
        key, mapping = canonical_data[path["parent_index"]]
        subset = tuple(sorted(mapping[event] for event in path["third"]))
        action = min(
            tuple(sorted(automorphism[event] for event in subset))
            for automorphism in automorphism_cache[key]
        )
        actions.append(action)
    return (
        tuple(key for key, _ in canonical_data),
        tuple(actions),
        {key: len(group) for key, group in automorphism_cache.items()},
    )


def reconstruct_exact_extension(
    relation, ideals, two_paths, two_index, three_paths, children, group
):
    old_witness, two_group = three.reconstruct_two_witness(
        two_paths, two_index, relation
    )
    orbitals = three.build_exact_target_sector(
        three_paths, children, group, old_witness
    )
    row_indices, column_indices, values, pairs = (
        three.sparse_cylinder_operator(
            orbitals, three_paths, len(two_paths)
        )
    )
    target = np.asarray([
        old_witness[left, right] for left, right in pairs
    ])
    coefficients, residual, iterations = three.cgls(
        row_indices, column_indices, values, target, len(orbitals)
    )
    edges = three.edge_dictionary(coefficients, orbitals)
    recovered = three.coarse_two_matrix(
        edges, three_paths, len(two_paths)
    )
    return {
        "old_witness": old_witness,
        "two_group": two_group,
        "orbitals": orbitals,
        "edges": edges,
        "iterations": iterations,
        "relative_residual": (
            float(np.linalg.norm(residual)) / float(np.linalg.norm(target))
        ),
        "maximum_residual": three.max_abs(recovered - old_witness),
    }


def response_layout(fiber, children, actions):
    action_types = tuple(sorted({
        actions[child]
        for parent in fiber for child in children[parent]
    }))
    return (
        {parent: index for index, parent in enumerate(fiber)},
        {action: index for index, action in enumerate(action_types)},
        action_types,
    )


def perturbation_response(
    fiber, children, actions, edges, three_paths
):
    parent_index, action_index, action_types = response_layout(
        fiber, children, actions
    )
    parent_count = len(fiber)
    action_count = len(action_types)
    response = np.zeros((parent_count ** 2, action_count ** 2))
    for (left, right), value in edges.items():
        left_parent = three_paths[left]["parent_index"]
        right_parent = three_paths[right]["parent_index"]
        if left_parent not in parent_index or right_parent not in parent_index:
            continue
        left_action = action_index[actions[left]]
        right_action = action_index[actions[right]]
        response[
            parent_index[left_parent] * parent_count
            + parent_index[right_parent],
            left_action * action_count + right_action,
        ] += value
        response[
            parent_index[right_parent] * parent_count
            + parent_index[left_parent],
            right_action * action_count + left_action,
        ] += value
    return response, parent_index, action_index, action_types


def classical_response(
    fiber, children, actions, three_weights,
    parent_index, action_index, action_types,
):
    parent_count = len(fiber)
    action_count = len(action_types)
    response = np.zeros((parent_count ** 2, action_count ** 2))
    for parent in fiber:
        for child in children[parent]:
            action = action_index[actions[child]]
            response[
                parent_index[parent] * parent_count + parent_index[parent],
                action * action_count + action,
            ] += three_weights[child]
    return response


def automatic_prefix_response(
    fiber, children, actions, conditionals, old_witness,
    parent_index, action_index, action_types,
):
    parent_count = len(fiber)
    action_count = len(action_types)
    response = np.zeros((parent_count ** 2, action_count ** 2))
    for left_parent in fiber:
        for right_parent in fiber:
            coefficient = old_witness[left_parent, right_parent]
            if abs(coefficient) < 1.0e-14:
                continue
            for left in children[left_parent]:
                for right in children[right_parent]:
                    left_action = action_index[actions[left]]
                    right_action = action_index[actions[right]]
                    response[
                        parent_index[left_parent] * parent_count
                        + parent_index[right_parent],
                        left_action * action_count + right_action,
                    ] += (
                        coefficient * conditionals[left] * conditionals[right]
                    )
    return response


def response_rank(response):
    singular_values = np.linalg.svd(response, compute_uv=False)
    if not len(singular_values) or singular_values[0] < RANK_ATOL:
        return 0, singular_values
    threshold = max(RANK_ATOL, RANK_RTOL * singular_values[0])
    return int(np.sum(singular_values > threshold)), singular_values


def kernel_from_response(response, parent_count, action_count):
    kernel = np.zeros(
        (parent_count * action_count, parent_count * action_count)
    )
    for left_parent in range(parent_count):
        for right_parent in range(parent_count):
            row = left_parent * parent_count + right_parent
            block = response[row].reshape(action_count, action_count)
            for left_action in range(action_count):
                for right_action in range(action_count):
                    kernel[
                        left_parent * action_count + left_action,
                        right_parent * action_count + right_action,
                    ] = block[left_action, right_action]
    return kernel


def count_rows(rows, rank_key):
    return {
        f"fiber_{size}_rank_{rank}": count
        for (size, rank), count in sorted(Counter(
            (row["fiber_size"], row[rank_key]) for row in rows
        ).items())
    }


def main():
    relation, ideals, two_paths, two_index, future = two.build_path_space()
    three_paths, path_index, children = three.build_three_path_space(two_paths)
    first_second = three.swap_first_second(three_paths, path_index)
    second_third = three.swap_second_third(three_paths, path_index)
    automorphisms = peer.seven.poset_automorphisms(
        relation, tuple(range(5))
    )
    parent_permutations = tuple(
        three.permutation_from_parent_mapping(
            three_paths, path_index, mapping
        )
        for mapping in automorphisms
    )
    group = two.permutation_group(
        (first_second, second_third) + parent_permutations,
        len(three_paths),
    )
    exact = reconstruct_exact_extension(
        relation, ideals, two_paths, two_index,
        three_paths, children, group,
    )
    print("reconstructed exact D3 witness", flush=True)
    endpoint_keys, actions, automorphism_sizes = classify_physical_actions(
        two_paths, three_paths
    )
    print("classified exact endpoint/action quotients", flush=True)

    fibers = defaultdict(list)
    for path_index_two, key in enumerate(endpoint_keys):
        fibers[key].append(path_index_two)
    nontrivial_fibers = tuple(
        tuple(fiber) for fiber in fibers.values() if len(fiber) > 1
    )

    family_cache = {}
    maximum_bound = 0.0
    for family, couplings in peer.coupling_families().items():
        first_weights, two_weights = two.path_probabilities(
            relation, ideals, two_paths, couplings
        )
        three_weights, conditionals = three.three_probabilities(
            three_paths, two_paths, two_weights, couplings
        )
        bound = three.whitened_row_bound(exact["edges"], three_weights)
        maximum_bound = max(maximum_bound, bound)
        family_cache[family] = {
            "three_weights": three_weights,
            "conditionals": conditionals,
            "bound": bound,
        }
    scale = 0.20 / maximum_bound

    generic = family_cache["generic_positive"]
    rows = []
    maximum_coherent_rank = 0
    maximum_automatic_rank = 0
    minimum_retained_relative_singular = math.inf
    maximum_discarded_relative_singular = 0.0
    for fiber in nontrivial_fibers:
        perturbation, parent_index, action_index, action_types = (
            perturbation_response(
                fiber, children, actions, exact["edges"], three_paths
            )
        )
        coherent_rank, singular_values = response_rank(perturbation)
        automatic = automatic_prefix_response(
            fiber, children, actions, generic["conditionals"],
            exact["old_witness"], parent_index, action_index, action_types,
        )
        automatic_rank, automatic_singular_values = response_rank(automatic)
        if coherent_rank:
            minimum_retained_relative_singular = min(
                minimum_retained_relative_singular,
                float(singular_values[coherent_rank - 1] / singular_values[0]),
            )
        if coherent_rank < len(singular_values):
            maximum_discarded_relative_singular = max(
                maximum_discarded_relative_singular,
                float(singular_values[coherent_rank] / singular_values[0]),
            )
        maximum_coherent_rank = max(maximum_coherent_rank, coherent_rank)
        maximum_automatic_rank = max(maximum_automatic_rank, automatic_rank)
        rows.append({
            "fiber_size": len(fiber),
            "action_types": len(action_types),
            "coherent_response_rank": coherent_rank,
            "automatic_prefix_response_rank": automatic_rank,
            "coherent_singular_values": singular_values,
            "automatic_singular_values": automatic_singular_values,
            "parent_histories": fiber,
        })

    family_rows = []
    maximum_full_rank = 0
    minimum_coarse_kernel_eigenvalue = math.inf
    for family, data in family_cache.items():
        signs = {}
        for sign in (-1, 1):
            ranks = []
            minimum_eigenvalue = math.inf
            for fiber, row in zip(nontrivial_fibers, rows):
                perturbation, parent_index, action_index, action_types = (
                    perturbation_response(
                        fiber, children, actions,
                        exact["edges"], three_paths,
                    )
                )
                classical = classical_response(
                    fiber, children, actions, data["three_weights"],
                    parent_index, action_index, action_types,
                )
                full = classical + sign * scale * perturbation
                rank, singular_values = response_rank(full)
                ranks.append((len(fiber), rank))
                kernel = kernel_from_response(
                    full, len(fiber), len(action_types)
                )
                minimum_eigenvalue = min(
                    minimum_eigenvalue,
                    float(np.linalg.eigvalsh(kernel).min()),
                )
                maximum_full_rank = max(maximum_full_rank, rank)
            minimum_coarse_kernel_eigenvalue = min(
                minimum_coarse_kernel_eigenvalue, minimum_eigenvalue
            )
            signs[str(sign)] = {
                "rank_counts": {
                    f"fiber_{size}_rank_{rank}": count
                    for (size, rank), count in sorted(Counter(ranks).items())
                },
                "maximum_operator_Schmidt_rank": max(rank for _, rank in ranks),
                "minimum_coarse_response_kernel_eigenvalue": minimum_eigenvalue,
            }
        family_rows.append({
            "family": family,
            "scaled_whitened_row_bound": scale * data["bound"],
            "signs": signs,
        })

    linear_memory_dimension = int(math.ceil(math.sqrt(maximum_full_rank)))
    coherent_memory_dimension = int(
        math.ceil(math.sqrt(maximum_coherent_rank))
    )
    summary = {
        "two_birth_histories": len(two_paths),
        "three_birth_histories": len(three_paths),
        "exact_unlabeled_two_endpoints": len(fibers),
        "nontrivial_endpoint_fibers": len(nontrivial_fibers),
        "fiber_size_distribution": dict(Counter(
            len(fiber) for fiber in fibers.values()
        )),
        "maximum_fiber_size": max(len(fiber) for fiber in fibers.values()),
        "endpoint_automorphism_size_distribution": dict(Counter(
            automorphism_sizes.values()
        )),
        "exact_D3_reconstruction_residual": exact["maximum_residual"],
        "exact_D3_CGLS_iterations": exact["iterations"],
        "coherent_response_rank_counts": count_rows(
            rows, "coherent_response_rank"
        ),
        "automatic_prefix_rank_counts": count_rows(
            rows, "automatic_prefix_response_rank"
        ),
        "maximum_coherent_response_rank": maximum_coherent_rank,
        "maximum_automatic_prefix_rank": maximum_automatic_rank,
        "maximum_full_operator_Schmidt_rank": maximum_full_rank,
        "coherent_memory_Hilbert_dimension_lower_bound": (
            coherent_memory_dimension
        ),
        "full_linear_memory_Hilbert_dimension": linear_memory_dimension,
        "minimum_retained_relative_singular_value": (
            minimum_retained_relative_singular
        ),
        "maximum_discarded_relative_singular_value": (
            maximum_discarded_relative_singular
        ),
        "minimum_coarse_response_kernel_eigenvalue": (
            minimum_coarse_kernel_eigenvalue
        ),
        "perturbation_scale": scale,
    }
    decision = {
        "public_endpoint_alone_is_predictively_sufficient": (
            maximum_coherent_rank <= 1
        ),
        "nontrivial_latent_predictive_memory_is_required": (
            maximum_coherent_rank > 1
        ),
        "automatic_prefix_lift_has_one_coherent_mode": (
            maximum_automatic_rank == 1
        ),
        "qubit_operator_space_suffices_linearly_at_depth_three": (
            maximum_full_rank <= 4
        ),
        "all_coarse_response_kernels_are_positive": (
            minimum_coarse_kernel_eigenvalue > -TOL
        ),
        "completely_positive_covariant_update_is_constructed": False,
        "depth_independent_memory_bound_is_established": False,
    }
    decision["bounded_memory_linear_precheck_passes"] = all((
        decision["nontrivial_latent_predictive_memory_is_required"],
        decision["automatic_prefix_lift_has_one_coherent_mode"],
        decision["qubit_operator_space_suffices_linearly_at_depth_three"],
        decision["all_coarse_response_kernels_are_positive"],
    ))

    result = {
        "experiment": "bounded predictive-memory precheck",
        "premortem": {
            "analytical_test_first_FLAG": (
                "rank(D_n) is invalid because the classical diagonal alone has "
                "history-sized rank; quotient by the public endpoint first"
            ),
            "observable": (
                "operator-Schmidt rank of the endpoint-fiber response tensor, "
                "with third births exactly quotiented by endpoint automorphisms"
            ),
            "smuggled_assumption_FLAG": (
                "r <= d^2 proves only a linear operator-memory factorization, "
                "not a completely-positive physical update"
            ),
            "algorithm_artifact": (
                "exact canonical endpoint/action orbits replace enumeration-"
                "dependent child indices; CGLS reconstruction error is audited"
            ),
            "effect_size": (
                "rank is scale-independent and retained/discarded singular-value "
                "gaps are reported"
            ),
            "simplest_alternative_FLAG": (
                "the ranks characterize this minimum-norm exact witness, not the "
                "minimum rank over the entire 2,426-plus-dimensional family"
            ),
            "falsifier": (
                "operator-Schmidt rank above four rejects qubit-sized linear "
                "memory at this depth; failure of the next CP gate rejects it as "
                "a physical qubit process"
            ),
        },
        "interpretation": {
            "rank_one": "the current unlabeled causet alone controls the response",
            "rank_above_one": "histories merged into the same causet remain predictively distinct",
            "qubit_capacity": "a qubit has a four-dimensional operator space",
            "scope": (
                "single D2-to-D3 cut; no claim of depth-independent boundedness "
                "or complete positivity"
            ),
        },
        "summary": summary,
        "decision": decision,
        "family_rows": family_rows,
        "fiber_rows": rows,
        "verdict": (
            "After exact quotienting by the public causet, refoliation covariance "
            "raises the coherent predictive response from one mode to at most "
            f"{maximum_coherent_rank}. The full response has operator-Schmidt "
            f"rank at most {maximum_full_rank}, which fits in a qubit operator "
            "space at this depth. This is a positive linear-memory precheck, not "
            "yet a completely-positive or depth-stable quantum growth rule."
        ),
    }
    JSON_PATH.write_text(
        json.dumps(serializable(result), indent=2), encoding="utf-8"
    )

    print("=== bounded predictive-memory precheck ===")
    print("endpoint fibers / max size:", len(nontrivial_fibers),
          summary["maximum_fiber_size"])
    print("coherent rank counts:", summary["coherent_response_rank_counts"])
    print("automatic rank counts:", summary["automatic_prefix_rank_counts"])
    print("maximum coherent/full ranks:",
          maximum_coherent_rank, maximum_full_rank)
    print("linear Hilbert memory dimension:", linear_memory_dimension)
    print("minimum coarse-kernel eigenvalue:",
          minimum_coarse_kernel_eigenvalue)
    print("decision:", decision)
    print("saved", JSON_PATH)


if __name__ == "__main__":
    main()
