"""Minimal non-Markov whole-history decoherence functional on two CSG births.

The path space starts at the certified five-event completed chain/V common
future and contains every legal two-birth history (175 paths).  For each CSG
family the classical diagonal is fixed exactly.  Real symmetric perturbations
must:

* have zero diagonal;
* coarse-grain to zero at the first-birth cylinder;
* be invariant under parent automorphisms and swapping incomparable births.

The invariant linear space is classified by orbitals.  A deterministic witness
supported on the nullspace is scaled so both signs remain positive for all four
CSG families.  The result is an existence/nonuniqueness gate, not a dynamical
selection principle.
"""

from __future__ import annotations

import itertools
import json
import math
import sys
from pathlib import Path

import numpy as np


HERE = Path(__file__).resolve().parent
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))

import append_only_all_birth_wilson_kernel_gate as all_birth  # noqa: E402
import bond2_cap_covariance_gate as cap  # noqa: E402
import completed_region_decoherence_functional_gate as completed  # noqa: E402
import unlabeled_morita_amplitude_cylinder_gate as cylinder  # noqa: E402


peer = cap.peer
TOL = 1.0e-10
JSON_PATH = HERE / "nonmarkov_whole_history_two_cylinder_gate.json"


def max_abs(value):
    array = np.asarray(value)
    return float(np.max(np.abs(array))) if array.size else 0.0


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


def quantum_measure(kernel):
    return float(np.real_if_close(np.sum(kernel)))


def minimum_eigenvalue(matrix):
    hermitian = (matrix + matrix.conj().T) / 2.0
    return float(np.linalg.eigvalsh(hermitian).min())


def build_path_space():
    census = cap.common_future_representatives(5)
    future = census["rows"][0]
    relation = future["relation"]
    ideals = tuple(all_birth.order_ideals(relation, tuple(range(5))))
    paths = []
    index = {}
    for first_index, first in enumerate(ideals):
        child = peer.add_birth(relation, 5, first)
        second_ideals = tuple(
            all_birth.order_ideals(child, tuple(range(6)))
        )
        for second in second_ideals:
            final = peer.add_birth(child, 6, second)
            key = (first, second)
            index[key] = len(paths)
            paths.append({
                "first": first,
                "second": second,
                "first_index": first_index,
                "child": child,
                "final": final,
                "endpoint_key": cap.geometry.canonical_induced(
                    final, tuple(range(7))
                ),
                "first_nonneutral": 0 < len(first) < 5,
                "second_nonneutral": 0 < len(second) < 6,
                "independent": 5 not in second,
            })
    return relation, ideals, paths, index, future


def path_probabilities(relation, ideals, paths, couplings):
    first_probabilities = np.asarray([
        cylinder.csg_probability(relation, 5, ideal, couplings)
        for ideal in ideals
    ])
    weights = np.zeros(len(paths))
    for path_index, path in enumerate(paths):
        second_probability = cylinder.csg_probability(
            path["child"], 6, path["second"], couplings
        )
        weights[path_index] = (
            first_probabilities[path["first_index"]] * second_probability
        )
    return first_probabilities, weights


def permutation_from_mapping(paths, index, mapping):
    output = np.zeros(len(paths), dtype=int)
    for path_index, path in enumerate(paths):
        first = frozenset(mapping[event] for event in path["first"])
        second = frozenset(
            5 if event == 5 else mapping[event]
            for event in path["second"]
        )
        output[path_index] = index[(first, second)]
    return output


def swap_permutation(paths, index):
    output = np.arange(len(paths), dtype=int)
    for path_index, path in enumerate(paths):
        if not path["independent"]:
            continue
        output[path_index] = index[(
            frozenset(path["second"]),
            frozenset(path["first"]),
        )]
    return output


def compose(first, second):
    """Permutation composition: apply second, then first."""
    return first[second]


def permutation_group(generators, size):
    identity = np.arange(size, dtype=int)
    group = {tuple(identity): identity}
    frontier = [identity]
    while frontier:
        current = frontier.pop()
        for generator in generators:
            for candidate in (
                compose(generator, current), compose(current, generator)
            ):
                key = tuple(int(value) for value in candidate)
                if key not in group:
                    group[key] = candidate
                    frontier.append(candidate)
    return tuple(group.values())


def unordered_pair_orbitals(size, group):
    unseen = {
        (first, second)
        for first in range(size) for second in range(first + 1, size)
    }
    orbitals = []
    while unseen:
        seed = next(iter(unseen))
        orbit = {
            tuple(sorted((
                int(permutation[seed[0]]), int(permutation[seed[1]])
            )))
            for permutation in group
        }
        orbitals.append(tuple(sorted(orbit)))
        unseen -= orbit
    return tuple(orbitals)


def coarse_constraint_matrix(orbitals, paths, first_count):
    coarse_pairs = [
        (first, second)
        for first in range(first_count)
        for second in range(first, first_count)
    ]
    coarse_index = {pair: index for index, pair in enumerate(coarse_pairs)}
    matrix = np.zeros((len(coarse_pairs), len(orbitals)))
    for orbital_index, orbital in enumerate(orbitals):
        for left, right in orbital:
            first = paths[left]["first_index"]
            second = paths[right]["first_index"]
            pair = tuple(sorted((first, second)))
            matrix[coarse_index[pair], orbital_index] += (
                2.0 if first == second else 1.0
            )
    return matrix, coarse_pairs


def orbital_matrix(coefficients, orbitals, size):
    matrix = np.zeros((size, size))
    for coefficient, orbital in zip(coefficients, orbitals):
        if abs(coefficient) < 1.0e-15:
            continue
        for left, right in orbital:
            matrix[left, right] = coefficient
            matrix[right, left] = coefficient
    return matrix


def coarse_matrix(paths, first_count):
    matrix = np.zeros((first_count, len(paths)))
    for path_index, path in enumerate(paths):
        matrix[path["first_index"], path_index] = 1.0
    return matrix


def endpoint_matrix(paths):
    keys = tuple(sorted({path["endpoint_key"] for path in paths}))
    key_index = {key: index for index, key in enumerate(keys)}
    matrix = np.zeros((len(keys), len(paths)))
    for path_index, path in enumerate(paths):
        matrix[key_index[path["endpoint_key"]], path_index] = 1.0
    return matrix, keys


def select_witness(orbitals, constraints, paths, endpoint):
    gram = constraints @ constraints.T
    gram_inverse = np.linalg.pinv(gram, rcond=1.0e-12)
    candidates = []
    for orbital_index, orbital in enumerate(orbitals):
        if not any(
            paths[left]["first_nonneutral"]
            and paths[left]["second_nonneutral"]
            and paths[right]["first_nonneutral"]
            and paths[right]["second_nonneutral"]
            and paths[left]["first_index"] != paths[right]["first_index"]
            and paths[left]["endpoint_key"] != paths[right]["endpoint_key"]
            for left, right in orbital
        ):
            continue
        unit = np.zeros(len(orbitals))
        unit[orbital_index] = 1.0
        projected = unit - (
            constraints.T @ gram_inverse @ (constraints @ unit)
        )
        norm = float(np.linalg.norm(projected))
        if norm < 1.0e-9:
            continue
        projected /= norm
        matrix = orbital_matrix(projected, orbitals, len(paths))
        endpoint_effect = endpoint @ matrix @ endpoint.T
        score = float(np.linalg.norm(endpoint_effect))
        cross_first = max(
            abs(matrix[left, right])
            for left in range(len(paths)) for right in range(len(paths))
            if paths[left]["first_index"] != paths[right]["first_index"]
        )
        candidates.append((score * max(cross_first, 1.0e-12), orbital_index,
                           projected, matrix, endpoint_effect))
    if not candidates:
        raise RuntimeError("no non-neutral symmetry-invariant witness found")
    return max(candidates, key=lambda row: row[0])


def symmetry_residual(matrix, group):
    return max(
        max_abs(matrix[np.ix_(permutation, permutation)] - matrix)
        for permutation in group
    )


def partial_trace_spectator(matrix, system_dimension, spectator_dimension):
    tensor = matrix.reshape(
        system_dimension, spectator_dimension,
        system_dimension, spectator_dimension,
    )
    return np.trace(tensor, axis1=1, axis2=3)


def grade_two_singleton_residual(matrix):
    maximum = 0.0
    instances = 0
    diagonal = np.diag(matrix)
    for first in range(matrix.shape[0]):
        for second in range(first + 1, matrix.shape[0]):
            pair_first_second = (
                diagonal[first] + diagonal[second]
                + 2.0 * matrix[first, second]
            )
            for third in range(second + 1, matrix.shape[0]):
                triple = (
                    diagonal[first] + diagonal[second] + diagonal[third]
                    + 2.0 * (
                        matrix[first, second]
                        + matrix[first, third]
                        + matrix[second, third]
                    )
                )
                pair_first_third = (
                    diagonal[first] + diagonal[third]
                    + 2.0 * matrix[first, third]
                )
                pair_second_third = (
                    diagonal[second] + diagonal[third]
                    + 2.0 * matrix[second, third]
                )
                rhs = (
                    pair_first_second + pair_first_third + pair_second_third
                    - diagonal[first] - diagonal[second] - diagonal[third]
                )
                maximum = max(maximum, abs(triple - rhs))
                instances += 1
    return instances, maximum


def boundary_composition_audit(path_kernel, future, couplings):
    chain = next(row for row in future["stems"] if row["kind"] == "chain")
    vee = next(row for row in future["stems"] if row["kind"] == "vee")
    rows = cap.pair_cap_rows(
        chain, vee, future["relation"], couplings
    )
    effect = cap.normalized_effect(rows["representative"])
    maximum_pullback = 0.0
    minimum_joint_eigenvalue = math.inf
    path_sum = quantum_measure(path_kernel)
    ones = np.ones((1, path_kernel.shape[0]))
    for record in (peer.ZERO, next(h for h in peer.GROUP if h != peer.ZERO)):
        state = completed.carrier(record)
        for boundary_effect in (effect, np.eye(2) - effect):
            boundary = completed.decoherence_kernel(boundary_effect, state)
            joint = np.kron(boundary, path_kernel)
            coarse = np.kron(np.eye(2), ones)
            recovered = coarse @ joint @ coarse.T
            maximum_pullback = max(
                maximum_pullback, max_abs(recovered - boundary)
            )
            minimum_joint_eigenvalue = min(
                minimum_joint_eigenvalue, minimum_eigenvalue(joint)
            )
    return {
        "path_quantum_measure_residual": abs(path_sum - 1.0),
        "maximum_boundary_pullback_residual": maximum_pullback,
        "minimum_joint_boundary_eigenvalue": minimum_joint_eigenvalue,
    }


def main():
    relation, ideals, paths, path_index, future = build_path_space()
    swap = swap_permutation(paths, path_index)
    automorphisms = peer.seven.poset_automorphisms(
        relation, tuple(range(5))
    )
    automorphism_permutations = tuple(
        permutation_from_mapping(paths, path_index, mapping)
        for mapping in automorphisms
    )
    group = permutation_group(
        (swap,) + automorphism_permutations, len(paths)
    )
    orbitals = unordered_pair_orbitals(len(paths), group)
    constraints, coarse_pairs = coarse_constraint_matrix(
        orbitals, paths, len(ideals)
    )
    constraint_rank = int(np.linalg.matrix_rank(constraints, tol=TOL))
    extension_dimension = len(orbitals) - constraint_rank
    coarse = coarse_matrix(paths, len(ideals))
    endpoint, endpoint_keys = endpoint_matrix(paths)
    score, selected_orbital, coefficients, perturbation, endpoint_effect = (
        select_witness(orbitals, constraints, paths, endpoint)
    )

    family_data = {}
    maximum_whitened_radius = 0.0
    for family, couplings in peer.coupling_families().items():
        first_probabilities, weights = path_probabilities(
            relation, ideals, paths, couplings
        )
        inverse_sqrt = np.diag(1.0 / np.sqrt(weights))
        whitened = inverse_sqrt @ perturbation @ inverse_sqrt
        radius = float(np.max(np.abs(np.linalg.eigvalsh(whitened))))
        maximum_whitened_radius = max(maximum_whitened_radius, radius)
        family_data[family] = {
            "couplings": couplings,
            "first_probabilities": first_probabilities,
            "weights": weights,
            "whitened_radius": radius,
        }
    scale = 0.20 / maximum_whitened_radius
    scaled_perturbation = scale * perturbation
    scaled_endpoint_effect = scale * endpoint_effect

    rows = []
    maximum_diagonal_residual = 0.0
    maximum_cylinder_residual = 0.0
    maximum_symmetry_residual = 0.0
    maximum_normalization_residual = 0.0
    maximum_exterior_residual = 0.0
    minimum_eigenvalue_all = math.inf
    minimum_endpoint_effect_norm = math.inf
    maximum_cross_first_coherence = 0.0
    minimum_frobenius_separation = math.inf
    maximum_boundary_pullback = 0.0
    minimum_joint_boundary_eigenvalue = math.inf

    coherent_two = np.asarray((math.sqrt(0.37), math.sqrt(0.63) * np.exp(0.4j)))
    spectator = np.outer(coherent_two, coherent_two.conj())
    for family, data in family_data.items():
        couplings = data["couplings"]
        classical = np.diag(data["weights"])
        expected_first = np.diag(data["first_probabilities"])
        signs = {}
        for sign in (-1, 1):
            kernel = classical + sign * scaled_perturbation
            endpoint_kernel = endpoint @ kernel @ endpoint.T
            cylinder_residual = max_abs(
                coarse @ kernel @ coarse.T - expected_first
            )
            diagonal_residual = max_abs(
                np.diag(kernel) - data["weights"]
            )
            normalization_residual = abs(quantum_measure(kernel) - 1.0)
            symmetry = symmetry_residual(kernel, group)
            extended = np.kron(kernel, spectator)
            recovered = partial_trace_spectator(
                extended, len(paths), spectator.shape[0]
            )
            exterior_residual = max_abs(recovered - kernel)
            boundary = boundary_composition_audit(kernel, future, couplings)
            signs[str(sign)] = {
                "minimum_eigenvalue": minimum_eigenvalue(kernel),
                "diagonal_residual": diagonal_residual,
                "first_cylinder_residual": cylinder_residual,
                "normalization_residual": normalization_residual,
                "symmetry_residual": symmetry,
                "exterior_pullback_residual": exterior_residual,
                "endpoint_kernel_minimum_eigenvalue": minimum_eigenvalue(
                    endpoint_kernel
                ),
                "endpoint_perturbation_norm": float(
                    np.linalg.norm(endpoint_kernel - endpoint @ classical @ endpoint.T)
                ),
                "boundary_composition": boundary,
            }
            maximum_diagonal_residual = max(
                maximum_diagonal_residual, diagonal_residual
            )
            maximum_cylinder_residual = max(
                maximum_cylinder_residual, cylinder_residual
            )
            maximum_symmetry_residual = max(
                maximum_symmetry_residual, symmetry
            )
            maximum_normalization_residual = max(
                maximum_normalization_residual, normalization_residual
            )
            maximum_exterior_residual = max(
                maximum_exterior_residual, exterior_residual
            )
            minimum_eigenvalue_all = min(
                minimum_eigenvalue_all, signs[str(sign)]["minimum_eigenvalue"]
            )
            minimum_endpoint_effect_norm = min(
                minimum_endpoint_effect_norm,
                signs[str(sign)]["endpoint_perturbation_norm"],
            )
            maximum_boundary_pullback = max(
                maximum_boundary_pullback,
                boundary["maximum_boundary_pullback_residual"],
            )
            minimum_joint_boundary_eigenvalue = min(
                minimum_joint_boundary_eigenvalue,
                boundary["minimum_joint_boundary_eigenvalue"],
            )
        separation = float(np.linalg.norm(
            (classical + scaled_perturbation)
            - (classical - scaled_perturbation)
        ))
        minimum_frobenius_separation = min(
            minimum_frobenius_separation, separation
        )
        rows.append({
            "family": family,
            "whitened_perturbation_radius": data["whitened_radius"] * scale,
            "signs": signs,
            "plus_minus_Frobenius_separation": separation,
        })

    for left in range(len(paths)):
        for right in range(len(paths)):
            if paths[left]["first_index"] != paths[right]["first_index"]:
                maximum_cross_first_coherence = max(
                    maximum_cross_first_coherence,
                    abs(scaled_perturbation[left, right]),
                )

    grade_instances, grade_residual = grade_two_singleton_residual(
        np.diag(family_data[next(iter(family_data))]["weights"])
        + scaled_perturbation
    )
    nonneutral_witness_pairs = sum(
        1 for left in range(len(paths)) for right in range(left + 1, len(paths))
        if abs(scaled_perturbation[left, right]) > 1.0e-12
        and paths[left]["first_nonneutral"]
        and paths[left]["second_nonneutral"]
        and paths[right]["first_nonneutral"]
        and paths[right]["second_nonneutral"]
    )
    summary = {
        "first_birth_outcomes": len(ideals),
        "two_birth_histories": len(paths),
        "nonneutral_two_birth_histories": sum(
            path["first_nonneutral"] and path["second_nonneutral"]
            for path in paths
        ),
        "endpoint_classes": len(endpoint_keys),
        "parent_automorphisms": len(automorphisms),
        "history_symmetry_group_size": len(group),
        "offdiagonal_pair_orbitals": len(orbitals),
        "cylinder_constraint_rank": constraint_rank,
        "invariant_fixed_diagonal_extension_dimension": extension_dimension,
        "selected_orbital": selected_orbital,
        "selected_projection_score": score,
        "unscaled_constraint_residual": max_abs(constraints @ coefficients),
        "perturbation_scale": scale,
        "maximum_diagonal_residual": maximum_diagonal_residual,
        "maximum_first_cylinder_residual": maximum_cylinder_residual,
        "maximum_symmetry_residual": maximum_symmetry_residual,
        "maximum_normalization_residual": maximum_normalization_residual,
        "maximum_exterior_pullback_residual": maximum_exterior_residual,
        "minimum_kernel_eigenvalue": minimum_eigenvalue_all,
        "minimum_endpoint_perturbation_norm": minimum_endpoint_effect_norm,
        "maximum_cross_first_coherence": maximum_cross_first_coherence,
        "nonneutral_witness_pairs": nonneutral_witness_pairs,
        "minimum_plus_minus_Frobenius_separation": minimum_frobenius_separation,
        "grade_two_singleton_instances": grade_instances,
        "maximum_grade_two_residual": grade_residual,
        "maximum_boundary_pullback_residual": maximum_boundary_pullback,
        "minimum_joint_boundary_eigenvalue": minimum_joint_boundary_eigenvalue,
    }
    decision = {
        "nontrivial_invariant_extension_space_exists": extension_dimension > 0,
        "strong_positivity_passes_for_both_signs_and_all_families": (
            minimum_eigenvalue_all > -TOL
        ),
        "classical_CSG_diagonal_is_exact": maximum_diagonal_residual < TOL,
        "first_cylinder_marginal_is_exact": maximum_cylinder_residual < TOL,
        "DGC_swap_and_parent_covariance_pass": maximum_symmetry_residual < TOL,
        "quantum_measure_normalizes": maximum_normalization_residual < TOL,
        "grade_two_additivity_passes": grade_residual < TOL,
        "exterior_Bell_pullback_passes": maximum_exterior_residual < TOL,
        "completed_boundary_composition_passes": (
            maximum_boundary_pullback < TOL
            and minimum_joint_boundary_eigenvalue > -TOL
        ),
        "witness_is_nonMarkov_and_nonneutral": (
            maximum_cross_first_coherence > TOL
            and nonneutral_witness_pairs > 0
        ),
        "endpoint_observable_changes": minimum_endpoint_effect_norm > TOL,
        "constraints_select_unique_whole_history_law": extension_dimension == 0,
        "nonMarkov_whole_history_existence_gate_passes": False,
    }
    decision["nonMarkov_whole_history_existence_gate_passes"] = all(
        value for key, value in decision.items()
        if key not in (
            "constraints_select_unique_whole_history_law",
            "nonMarkov_whole_history_existence_gate_passes",
        )
    )
    result = {
        "experiment": "two-cylinder non-Markov whole-history quantum measure",
        "premortem": {
            "analytical_test_first": (
                "positive classical diagonal admits small offdiagonal extensions; "
                "the discriminating result is invariant nullity and endpoint effect"
            ),
            "observable": (
                "two-birth history decoherence functional with fixed CSG diagonal, "
                "first-cylinder marginal, and completed endpoint coarse graining"
            ),
            "smuggled_assumption_FLAG": (
                "whole-history coherence is an added non-Markov law; this gate tests "
                "existence and nonuniqueness, not derivation or selection"
            ),
            "algorithm_artifact": (
                "all 175 histories, all parent automorphisms, and the incomparable-"
                "birth swap are included"
            ),
            "effect_size": (
                "PSD margin, cross-first coherence, endpoint norm, and affine dimension"
            ),
            "simplest_alternative": (
                "linear-algebraic PSD freedom rather than a selected physical mechanism"
            ),
            "falsifier": (
                "zero invariant nullity, forced negativity, failed cylinder marginal, "
                "or zero endpoint effect would reject the route"
            ),
        },
        "construction": {
            "classical_diagonal": "exact two-step CSG path probabilities",
            "cylinder_map": "sum over the second birth to the 11 first-birth outcomes",
            "symmetry": (
                "parent automorphisms plus swapping incomparable newborns"
            ),
            "whole_history_extension": "D_plus/minus=diag(w) plus/minus epsilon H",
            "selection_status": (
                "H is a deterministic nullspace witness; no claim that physics selects it"
            ),
        },
        "summary": summary,
        "decision": decision,
        "family_rows": rows,
        "witness": {
            "orbital_coefficients": coefficients,
            "scaled_endpoint_effect": scaled_endpoint_effect,
        },
        "verdict": (
            "Non-Markov whole-history decoherence functionals with the exact same "
            "CSG path probabilities and first-cylinder marginal exist, are strongly "
            "positive, symmetric, grade-2 additive, exterior-local, and compatible "
            "with the completed boundary. They are highly nonunique; the tested "
            "principles establish compatibility, not a quantum dynamics selection."
        ),
    }
    JSON_PATH.write_text(
        json.dumps(serializable(result), indent=2), encoding="utf-8"
    )

    print("=== non-Markov whole-history two-cylinder gate ===")
    print("histories/endpoints/symmetry group:",
          summary["two_birth_histories"], summary["endpoint_classes"],
          summary["history_symmetry_group_size"])
    print("orbitals/constraint rank/extension dimension:",
          summary["offdiagonal_pair_orbitals"],
          summary["cylinder_constraint_rank"],
          summary["invariant_fixed_diagonal_extension_dimension"])
    print("minimum eigenvalue:", summary["minimum_kernel_eigenvalue"])
    print("cylinder/symmetry residuals:",
          summary["maximum_first_cylinder_residual"],
          summary["maximum_symmetry_residual"])
    print("cross-first coherence/endpoint norm:",
          summary["maximum_cross_first_coherence"],
          summary["minimum_endpoint_perturbation_norm"])
    print("grade-2/boundary residuals:",
          summary["maximum_grade_two_residual"],
          summary["maximum_boundary_pullback_residual"])
    print("decision:", decision)
    print("saved", JSON_PATH)


if __name__ == "__main__":
    main()
