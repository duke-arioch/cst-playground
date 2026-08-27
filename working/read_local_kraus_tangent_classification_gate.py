"""Read-local decorated Kraus tangent classification on the first Wilson parent.

Scope is deliberately finite and complete for the certified decorated Markov
state.  The local state contains a zero/nonzero Wilson-record orbit and the
durable three-archive family, whose births form two geometry classes.  It does
not contain a locally generated future-geometry qubit.

Two tangent sectors are classified:

1. constant-total probability/effect redistributions between the two geometry
   classes, with record-blind redistribution quotiented;
2. scalar or matrix-component phase connections on the complete 17-birth
   independent-diamond complex, with endpoint basis coboundaries quotiented.

The probability contrast is explicitly integrated and checked against every
local diamond, Bell comparison, record symmetry, and completed cap.  Phase
cohomology is computed from the exact cellular boundary matrices.
"""

from __future__ import annotations

import itertools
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
import append_only_archive_joint_kernel_gate as joint  # noqa: E402
import append_only_eight_event_wilson_cylinder_gate as peer  # noqa: E402
import bond2_cap_covariance_gate as cap  # noqa: E402
import completed_region_decoherence_functional_gate as completed  # noqa: E402


TOL = 1.0e-10
JSON_PATH = HERE / "read_local_kraus_tangent_classification_gate.json"
ROOT_RELATION = peer.X_RELATION
ROOT_VERTICES = peer.X_VERTICES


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


def mod_rank(matrix, modulus):
    array = np.asarray(matrix, dtype=int).copy() % modulus
    row = 0
    for column in range(array.shape[1]):
        pivot = next(
            (candidate for candidate in range(row, array.shape[0])
             if array[candidate, column] % modulus),
            None,
        )
        if pivot is None:
            continue
        array[[row, pivot]] = array[[pivot, row]]
        inverse = pow(int(array[row, column]), -1, modulus)
        array[row] = (array[row] * inverse) % modulus
        for other in range(array.shape[0]):
            if other != row and array[other, column] % modulus:
                array[other] = (
                    array[other] - array[other, column] * array[row]
                ) % modulus
        row += 1
        if row == array.shape[0]:
            break
    return row


def diamond_complex(move_count):
    root = ("root",)
    children = [("child", move) for move in range(move_count)]
    faces = [
        ("final", first, second)
        for first in range(move_count)
        for second in range(first + 1, move_count)
    ]
    vertices = [root] + children + faces
    vertex_index = {vertex: index for index, vertex in enumerate(vertices)}
    edges = []
    root_edge = {}
    second_edge = {}
    for move in range(move_count):
        root_edge[move] = len(edges)
        edges.append((root, ("child", move), ("first", move)))
    for first in range(move_count):
        for second in range(first + 1, move_count):
            final = ("final", first, second)
            second_edge[(first, second)] = len(edges)
            edges.append((("child", first), final, ("second", second)))
            second_edge[(second, first)] = len(edges)
            edges.append((("child", second), final, ("second", first)))

    boundary_one = np.zeros((len(vertices), len(edges)), dtype=int)
    for edge_index, (source, target, _label) in enumerate(edges):
        boundary_one[vertex_index[source], edge_index] = -1
        boundary_one[vertex_index[target], edge_index] = 1

    boundary_two = np.zeros((len(edges), len(faces)), dtype=int)
    for face_index, (_name, first, second) in enumerate(faces):
        # root->first->final minus root->second->final
        boundary_two[root_edge[first], face_index] = 1
        boundary_two[second_edge[(first, second)], face_index] = 1
        boundary_two[second_edge[(second, first)], face_index] = -1
        boundary_two[root_edge[second], face_index] = -1
    return {
        "vertices": vertices,
        "edges": edges,
        "faces": faces,
        "root_edge": root_edge,
        "second_edge": second_edge,
        "boundary_one": boundary_one,
        "boundary_two": boundary_two,
    }


def intrinsic_phase(ideal, relation):
    cardinality, maximal_count = peer.signature(ideal, relation)
    return float((cardinality + 2 * maximal_count) % 3)


def phase_control_audit(complex_data, ideals):
    phase = np.zeros(len(complex_data["edges"]), dtype=float)
    for move, ideal in enumerate(ideals):
        phase[complex_data["root_edge"][move]] = intrinsic_phase(
            ideal, ROOT_RELATION
        )
    children = {
        move: peer.add_birth(ROOT_RELATION, 6, ideal)
        for move, ideal in enumerate(ideals)
    }
    for first in range(len(ideals)):
        for second in range(first + 1, len(ideals)):
            phase[complex_data["second_edge"][(first, second)]] = (
                intrinsic_phase(ideals[second], children[first])
            )
            phase[complex_data["second_edge"][(second, first)]] = (
                intrinsic_phase(ideals[first], children[second])
            )
    closure = complex_data["boundary_two"].T @ phase
    coboundary = complex_data["boundary_one"].T
    potential, *_ = np.linalg.lstsq(coboundary, phase, rcond=None)
    reconstructed = coboundary @ potential
    return {
        "maximum_diamond_phase_residual": max_abs(closure),
        "coboundary_reconstruction_residual": max_abs(
            reconstructed - phase
        ),
        "potential_norm": float(np.linalg.norm(potential)),
    }


def gl2_orbits():
    group = tuple(itertools.product(range(3), repeat=2))
    matrices = []
    for entries in itertools.product(range(3), repeat=4):
        matrix = np.asarray(entries, dtype=int).reshape(2, 2)
        determinant = (
            int(matrix[0, 0]) * int(matrix[1, 1])
            - int(matrix[0, 1]) * int(matrix[1, 0])
        ) % 3
        if determinant:
            matrices.append(matrix)
    unseen = set(group)
    orbits = []
    while unseen:
        seed = next(iter(unseen))
        orbit = {
            tuple(int(value) % 3 for value in matrix @ np.asarray(seed))
            for matrix in matrices
        }
        orbits.append(tuple(sorted(orbit)))
        unseen -= orbit
    reversal_failures = sum(
        tuple((-entry) % 3 for entry in value) not in orbit
        for orbit in orbits for value in orbit
    )
    return {
        "matrix_count": len(matrices),
        "orbits": orbits,
        "orbit_sizes": sorted(len(orbit) for orbit in orbits),
        "cycle_reversal_orbit_failures": reversal_failures,
    }


def kernel_with_probability(relation, vertices, couplings, probability,
                            archives, classes):
    ideals, baseline = peer.csg_raw_weights(relation, vertices, couplings)
    trivial, nontrivial = classes
    trivial_total = sum(baseline[archive] for archive in trivial)
    nontrivial_total = sum(baseline[archive] for archive in nontrivial)
    archive_total = trivial_total + nontrivial_total
    raw = dict(baseline)
    for archive in trivial:
        raw[archive] = (
            archive_total * probability
            * baseline[archive] / trivial_total
        )
    for archive in nontrivial:
        raw[archive] = (
            archive_total * (1.0 - probability)
            * baseline[archive] / nontrivial_total
        )
    denominator = peer.lambda_value(len(vertices), 0, couplings)
    probabilities = {ideal: raw[ideal] / denominator for ideal in ideals}
    return {
        "baseline": baseline,
        "raw": raw,
        "probabilities": probabilities,
        "normalization_residual": abs(sum(probabilities.values()) - 1.0),
        "minimum_probability": min(probabilities.values()),
    }


def multiplier(kernel, move):
    return kernel["raw"][move] / kernel["baseline"][move]


def integrated_contrast_audit(ideals, archives, classes):
    archive_set = frozenset(archives)
    responsive_pairs = tuple(
        (ideals[first], ideals[second])
        for first in range(len(ideals))
        for second in range(first, len(ideals))
        if ideals[first] in archive_set or ideals[second] in archive_set
    )
    responsive_distinct = tuple(
        pair for pair in responsive_pairs if pair[0] != pair[1]
    )
    parents = {
        spectator: peer.add_birth(ROOT_RELATION, 6, spectator)
        for spectator in ideals
    }
    parent_classes = {
        spectator: joint.geometry_classes(
            relation, tuple(range(7)), archives
        )
        for spectator, relation in parents.items()
    }
    epsilon_rows = []
    maximum_normalization = 0.0
    maximum_dgc = 0.0
    maximum_bell = 0.0
    minimum_probability = math.inf
    dgc_instances = 0
    bell_instances = 0

    for epsilon in (-0.10, -0.05, 0.05, 0.10):
        epsilon_max_dgc = 0.0
        epsilon_max_bell = 0.0
        for family, couplings in peer.coupling_families().items():
            for record in peer.GROUP:
                record_is_zero = tuple(record) == peer.ZERO
                probability = (
                    0.75 + epsilon if record_is_zero
                    else 0.25 - epsilon
                )
                root = kernel_with_probability(
                    ROOT_RELATION, ROOT_VERTICES, couplings, probability,
                    archives, classes,
                )
                parent = {
                    spectator: kernel_with_probability(
                        relation, tuple(range(7)), couplings, probability,
                        archives, parent_classes[spectator],
                    )
                    for spectator, relation in parents.items()
                }
                maximum_normalization = max(
                    maximum_normalization, root["normalization_residual"],
                    *(row["normalization_residual"] for row in parent.values())
                )
                minimum_probability = min(
                    minimum_probability, root["minimum_probability"],
                    *(row["minimum_probability"] for row in parent.values())
                )
                for first, second in responsive_pairs:
                    first_second = (
                        root["probabilities"][first]
                        * parent[first]["probabilities"][second]
                    )
                    second_first = (
                        root["probabilities"][second]
                        * parent[second]["probabilities"][first]
                    )
                    residual = abs(first_second - second_first)
                    maximum_dgc = max(maximum_dgc, residual)
                    epsilon_max_dgc = max(epsilon_max_dgc, residual)
                    dgc_instances += 1
                for spectator in ideals:
                    for first, second in responsive_distinct:
                        root_ratio = (
                            multiplier(root, first) / multiplier(root, second)
                        )
                        parent_ratio = (
                            multiplier(parent[spectator], first)
                            / multiplier(parent[spectator], second)
                        )
                        residual = abs(root_ratio - parent_ratio)
                        maximum_bell = max(maximum_bell, residual)
                        epsilon_max_bell = max(epsilon_max_bell, residual)
                        bell_instances += 1
        epsilon_rows.append({
            "epsilon": epsilon,
            "maximum_DGC_residual": epsilon_max_dgc,
            "maximum_Bell_residual": epsilon_max_bell,
        })
    return {
        "epsilon_rows": epsilon_rows,
        "DGC_instances": dgc_instances,
        "Bell_instances": bell_instances,
        "maximum_normalization_residual": maximum_normalization,
        "maximum_DGC_residual": maximum_dgc,
        "maximum_Bell_residual": maximum_bell,
        "minimum_transition_probability": minimum_probability,
    }


def cap_compatibility_audit():
    cap_census = cap.common_future_representatives(5)
    future = cap_census["rows"][0]
    chain = next(row for row in future["stems"] if row["kind"] == "chain")
    vee = next(row for row in future["stems"] if row["kind"] == "vee")
    minimum_eigenvalue = math.inf
    maximum_unread_residual = 0.0
    for epsilon in (-0.10, -0.05, 0.05, 0.10):
        for family, couplings in peer.coupling_families().items():
            rows = cap.pair_cap_rows(
                chain, vee, future["relation"], couplings
            )
            effect = cap.normalized_effect(rows["representative"])
            for record_is_zero in (True, False):
                probability = (
                    0.75 + epsilon if record_is_zero
                    else 0.25 - epsilon
                )
                state = np.asarray((
                    math.sqrt(probability),
                    math.sqrt(1.0 - probability),
                ), dtype=complex)
                yes = completed.decoherence_kernel(effect, state)
                no = completed.decoherence_kernel(
                    np.eye(2) - effect, state
                )
                minimum_eigenvalue = min(
                    minimum_eigenvalue,
                    completed.minimum_eigenvalue(yes),
                    completed.minimum_eigenvalue(no),
                )
                maximum_unread_residual = max(
                    maximum_unread_residual,
                    max_abs(yes + no - np.diag(np.abs(state) ** 2)),
                )
    return {
        "minimum_boundary_kernel_eigenvalue": minimum_eigenvalue,
        "maximum_unread_classical_residual": maximum_unread_residual,
    }


def main():
    ideals = tuple(all_birth.order_ideals(ROOT_RELATION, ROOT_VERTICES))
    archives = joint.eligible_archives(ROOT_RELATION, ROOT_VERTICES)
    classes = joint.geometry_classes(
        ROOT_RELATION, ROOT_VERTICES, archives
    )

    # Two record orbits x two geometry classes.  Constant-total normalization
    # supplies one equation per record orbit.
    normalization = np.asarray([
        [1.0, 1.0, 0.0, 0.0],
        [0.0, 0.0, 1.0, 1.0],
    ])
    normalization_rank = int(np.linalg.matrix_rank(normalization, tol=TOL))
    normalized_nullity = normalization.shape[1] - normalization_rank
    record_blind = np.asarray((1.0, -1.0, 1.0, -1.0))
    contrast = np.asarray((1.0, -1.0, -1.0, 1.0))
    record_blind_dimension = int(max_abs(normalization @ record_blind) < TOL)
    physical_probability_dimension = normalized_nullity - record_blind_dimension

    complex_data = diamond_complex(len(ideals))
    boundary_one = complex_data["boundary_one"]
    boundary_two = complex_data["boundary_two"]
    real_rank_one = int(np.linalg.matrix_rank(boundary_one, tol=TOL))
    real_rank_two = int(np.linalg.matrix_rank(boundary_two, tol=TOL))
    closed_phase_dimension = boundary_one.shape[1] - real_rank_two
    exact_phase_dimension = real_rank_one
    phase_cohomology_dimension = (
        closed_phase_dimension - exact_phase_dimension
    )
    modular_ranks = {
        modulus: {
            "boundary_one_rank": mod_rank(boundary_one, modulus),
            "boundary_two_rank": mod_rank(boundary_two, modulus),
        }
        for modulus in (2, 3, 5)
    }
    phase_control = phase_control_audit(complex_data, ideals)
    symmetry = gl2_orbits()
    contrast_audit = integrated_contrast_audit(ideals, archives, classes)
    cap_audit = cap_compatibility_audit()

    summary = {
        "root_births": len(ideals),
        "responsive_archives": len(archives),
        "geometry_class_sizes": [len(value) for value in classes],
        "record_orbit_sizes": symmetry["orbit_sizes"],
        "probability_variables": normalization.shape[1],
        "normalization_rank": normalization_rank,
        "normalized_probability_tangent_dimension": normalized_nullity,
        "record_blind_probability_dimension": record_blind_dimension,
        "physical_record_geometry_probability_dimension": (
            physical_probability_dimension
        ),
        "physical_probability_basis": contrast,
        "diamond_vertices": boundary_one.shape[0],
        "diamond_edges": boundary_one.shape[1],
        "diamond_faces": boundary_two.shape[1],
        "boundary_one_rank": real_rank_one,
        "boundary_two_rank": real_rank_two,
        "closed_phase_dimension": closed_phase_dimension,
        "coboundary_phase_dimension": exact_phase_dimension,
        "physical_phase_cohomology_dimension": phase_cohomology_dimension,
        "matrix_phase_dimension_for_two_record_orbits_and_u2": (
            phase_cohomology_dimension * 2 * 4
        ),
        "maximum_chain_complex_residual": max_abs(
            boundary_one @ boundary_two
        ),
        "modular_ranks": modular_ranks,
        "phase_control": phase_control,
        "contrast_integration": contrast_audit,
        "cap_compatibility": cap_audit,
    }
    decision = {
        "record_symmetry_reduces_to_zero_nonzero_orbits": (
            symmetry["matrix_count"] == 48
            and symmetry["orbit_sizes"] == [1, 8]
            and symmetry["cycle_reversal_orbit_failures"] == 0
        ),
        "one_physical_probability_backreaction_direction_survives": (
            physical_probability_dimension == 1
            and max_abs(normalization @ contrast) < TOL
        ),
        "probability_direction_integrates_with_Bell_and_DGC": (
            contrast_audit["minimum_transition_probability"] > 0.0
            and max(
                contrast_audit["maximum_normalization_residual"],
                contrast_audit["maximum_DGC_residual"],
                contrast_audit["maximum_Bell_residual"],
            ) < TOL
        ),
        "probability_direction_is_cap_positive": (
            cap_audit["minimum_boundary_kernel_eigenvalue"] > -TOL
            and cap_audit["maximum_unread_classical_residual"] < TOL
        ),
        "independent_birth_phase_cohomology_is_trivial": (
            phase_cohomology_dimension == 0
            and summary["maximum_chain_complex_residual"] == 0.0
            and all(
                row["boundary_one_rank"] == real_rank_one
                and row["boundary_two_rank"] == real_rank_two
                for row in modular_ranks.values()
            )
        ),
        "intrinsic_phase_control_is_pure_coboundary": (
            phase_control["maximum_diamond_phase_residual"] < TOL
            and phase_control["coboundary_reconstruction_residual"] < TOL
        ),
        "nontrivial_read_local_quantum_phase_direction_survives": (
            phase_cohomology_dimension > 0
        ),
        "classification_passes": False,
    }
    decision["classification_passes"] = all(
        value for key, value in decision.items()
        if key not in (
            "nontrivial_read_local_quantum_phase_direction_survives",
            "classification_passes",
        )
    )
    result = {
        "experiment": "read-local decorated Kraus tangent classification",
        "scope": {
            "included": (
                "zero/nonzero Wilson record orbit, durable archive family, two "
                "geometry classes, and all independent births from the first "
                "six-event Wilson parent"
            ),
            "excluded": (
                "non-Markov endpoint rules, a locally unavailable future-geometry "
                "qubit, timelike Weyl processes, and higher-categorical state"
            ),
        },
        "premortem": {
            "analytical_test_first": (
                "probability nullity and phase cohomology are finite rank problems"
            ),
            "observable": (
                "physical tangent means normalized read-local deformation modulo "
                "record-blind response and endpoint basis coboundaries"
            ),
            "smuggled_assumption_FLAG": (
                "the finite decorated Markov state is the declared scope; no local "
                "future-geometry carrier is added after its earlier genesis no-go"
            ),
            "algorithm_artifact": (
                "all 17 births and all 136 distinct independent-birth faces"
            ),
            "effect_size": "exact dimensions plus finite epsilon integrations",
            "simplest_alternative": (
                "the surviving direction may be classical record-conditioned "
                "redistribution rather than quantum dynamics"
            ),
            "falsifier": (
                "nonzero H1, failed contrast sewing, or an additional covariant "
                "carrier would change the classification"
            ),
        },
        "probability_tangent": {
            "normalization_matrix": normalization,
            "record_blind_basis": record_blind,
            "physical_contrast_basis": contrast,
        },
        "phase_complex": {
            "boundary_one": boundary_one,
            "boundary_two": boundary_two,
        },
        "symmetry": symmetry,
        "summary": summary,
        "decision": decision,
        "verdict": (
            "Exactly one physical read-local record/geometry probability "
            "contrast survives and integrates to positive Bell/DGC/cap-compatible "
            "kernels. The complete independent-birth phase complex has H1=0, so "
            "every DGC-flat scalar or linearized matrix phase is an endpoint-basis "
            "coboundary. No coherent quantum bulk tangent survives in the present "
            "decorated Markov state."
        ),
    }
    JSON_PATH.write_text(
        json.dumps(serializable(result), indent=2), encoding="utf-8"
    )

    print("=== read-local Kraus tangent classification ===")
    print("birth complex V/E/F:",
          summary["diamond_vertices"], summary["diamond_edges"],
          summary["diamond_faces"])
    print("boundary ranks/H1:",
          summary["boundary_one_rank"], summary["boundary_two_rank"],
          summary["physical_phase_cohomology_dimension"])
    print("probability tangent normalized/blind/physical:",
          summary["normalized_probability_tangent_dimension"],
          summary["record_blind_probability_dimension"],
          summary["physical_record_geometry_probability_dimension"])
    print("contrast DGC/Bell residuals:",
          contrast_audit["maximum_DGC_residual"],
          contrast_audit["maximum_Bell_residual"])
    print("phase control closure/gauge residuals:",
          phase_control["maximum_diamond_phase_residual"],
          phase_control["coboundary_reconstruction_residual"])
    print("decision:", decision)
    print("saved", JSON_PATH)


if __name__ == "__main__":
    main()
