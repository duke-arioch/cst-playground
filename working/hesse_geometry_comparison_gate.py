"""Minimal off-diagonal comparison gate for decorated causal fillings.

The strict two-filling comparison is classified first: it is a valid local CP
instrument, but its only phase is removable by a branch rephasing.  The minimal
repair uses the already-certified rank-two theta-cycle memory.  The nine
Z3^2-labelled Hesse states define a synthesis/coarse-graining map

    R : C^9_history -> C^3_boundary.

Its effect R^dagger R is a rank-three projector with nonzero, gauge-invariant
Bargmann phases.  This script audits incidence closure, disjoint spectators,
common cycle translations, path-basis covariance, complete positivity, and the
remaining physical-assignment caveat.
"""

from __future__ import annotations

import itertools
import json
import math
import sys
from collections import Counter
from pathlib import Path

import numpy as np


HERE = Path(__file__).resolve().parent
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))

import theta_hasse_basis_change as theta  # noqa: E402


MOD = 3
OMEGA = np.exp(2j * np.pi / MOD)
TOL = 1.0e-10


def max_abs(value):
    return float(np.max(np.abs(value)))


def permutation_matrix(mapping):
    """Return P with P|old> = |mapping[old]>."""
    size = len(mapping)
    operator = np.zeros((size, size), dtype=complex)
    for old, new in enumerate(mapping):
        operator[new, old] = 1.0
    return operator


def hesse_states():
    shift = np.roll(np.eye(3, dtype=complex), 1, axis=0)
    clock = np.diag([1.0, OMEGA, OMEGA ** 2])
    fiducial = np.array([0.0, 1.0, -1.0], dtype=complex) / np.sqrt(2.0)
    labels = tuple(itertools.product(range(MOD), repeat=2))
    states = tuple(
        np.linalg.matrix_power(shift, a)
        @ np.linalg.matrix_power(clock, b)
        @ fiducial
        for a, b in labels
    )
    return labels, states, shift, clock


def transitive_closure(vertex_count, hasse_edges):
    closure = np.zeros((vertex_count, vertex_count), dtype=int)
    for source, target in hasse_edges:
        closure[source, target] = 1
    for middle in range(vertex_count):
        for source in range(vertex_count):
            if closure[source, middle]:
                closure[source] |= closure[middle]
    return closure


def filling_signature(vertex_count, hasse_edges):
    closure = transitive_closure(vertex_count, hasse_edges)
    incoming = [sum(source == edge[1] for edge in hasse_edges)
                for source in range(vertex_count)]
    outgoing = [sum(source == edge[0] for edge in hasse_edges)
                for source in range(vertex_count)]
    ranks = []
    for vertex in range(vertex_count):
        ancestors = [source for source in range(vertex_count)
                     if closure[source, vertex]]
        rank = 0
        for source in ancestors:
            rank = max(rank, 1 + ranks[source])
        ranks.append(rank)
    rank_profile = tuple(Counter(ranks)[rank] for rank in range(max(ranks) + 1))
    return {
        "hasse_edge_count": len(hasse_edges),
        "relation_count": int(np.sum(closure)),
        "rank_profile": rank_profile,
        "degree_pairs": tuple(sorted(zip(incoming, outgoing))),
        "maximal_vertices": tuple(i for i, degree in enumerate(outgoing)
                                  if degree == 0),
    }


def operator_schmidt_rank(operator, left_dimension, right_dimension):
    tensor = np.asarray(operator).reshape(
        left_dimension, right_dimension, left_dimension, right_dimension
    )
    reshaped = tensor.transpose(0, 2, 1, 3).reshape(
        left_dimension ** 2, right_dimension ** 2
    )
    return int(np.linalg.matrix_rank(reshaped, tol=TOL))


def json_ready(value):
    if isinstance(value, dict):
        return {str(key): json_ready(item) for key, item in value.items()}
    if isinstance(value, (list, tuple)):
        return [json_ready(item) for item in value]
    if isinstance(value, np.ndarray):
        return json_ready(value.tolist())
    if isinstance(value, np.generic):
        return json_ready(value.item())
    if isinstance(value, complex):
        return [float(value.real), float(value.imag)]
    if isinstance(value, float):
        return float(value)
    return value


def main():
    labels, states, shift, clock = hesse_states()
    state_matrix = np.column_stack(states)

    # The tight-frame synthesis map is a coisometry.  It is being reinterpreted
    # here as a physical boundary quotient rather than as a POVM preparation.
    comparison = state_matrix / np.sqrt(3.0)
    effect = comparison.conj().T @ comparison
    complement = np.eye(9, dtype=complex) - effect
    effect_eigenvalues = np.linalg.eigvalsh(effect)
    complement_eigenvalues = np.linalg.eigvalsh(complement)

    coisometry_residual = max_abs(
        comparison @ comparison.conj().T - np.eye(3)
    )
    projector_residual = max_abs(effect @ effect - effect)
    completeness_residual = max_abs(effect + complement - np.eye(9))
    kraus_completeness_residual = max_abs(
        effect.conj().T @ effect
        + complement.conj().T @ complement
        - np.eye(9)
    )

    # Strict two-history control.  Any one pair phase can be made real and
    # positive by a diagonal change of branch basis.
    pair_indices = (labels.index((1, 0)), labels.index((0, 1)))
    pair = effect[np.ix_(pair_indices, pair_indices)]
    pair_phase = pair[0, 1] / abs(pair[0, 1])
    pair_gauge = np.diag([1.0, pair_phase])
    flattened_pair = pair_gauge @ pair @ pair_gauge.conj().T
    pair_phase_flattening_residual = abs(flattened_pair[0, 1].imag)

    # A three-history Bargmann product cannot be changed by independent branch
    # phases.  Choose a non-collinear affine triangle in Z3^2.
    triangle_labels = ((0, 0), (1, 0), (0, 1))
    triangle_indices = tuple(labels.index(label) for label in triangle_labels)
    i, j, k = triangle_indices
    bargmann = effect[i, j] * effect[j, k] * effect[k, i]
    bargmann_phase = float(np.angle(bargmann))
    rng = np.random.default_rng(271828)
    phase_gauge = np.diag(np.exp(1j * rng.uniform(0.0, 2.0 * np.pi, 9)))
    gauged_effect = phase_gauge @ effect @ phase_gauge.conj().T
    gauged_bargmann = (
        gauged_effect[i, j] * gauged_effect[j, k] * gauged_effect[k, i]
    )
    bargmann_gauge_residual = abs(gauged_bargmann - bargmann)

    # Twirling independent branch phases removes every comparison, making clear
    # that the Hesse synthesis map is extra relational structure, not a matrix
    # living in the diagonal retained-record algebra.
    independent_phase_twirl = np.diag(np.diag(effect))
    twirl_offdiagonal = max_abs(
        independent_phase_twirl - np.diag(np.diag(independent_phase_twirl))
    )

    # The theta K2,3 cycle coordinates lie exactly in the kernel of unsigned
    # incidence for every Z3^2 label.
    incidence_residual = 0
    cycle_flows = {}
    for label in labels:
        flow = (theta.CYCLES @ np.asarray(label, dtype=int)) % MOD
        charge = (theta.INCIDENCE @ flow) % MOD
        incidence_residual = max(incidence_residual, int(np.max(charge)))
        cycle_flows[str(label)] = flow.tolist()

    # Three explicit nonisomorphic fillings share a marked K2,2 subpatch and a
    # one-point future boundary.  The comparison triangle assigns the three
    # displayed kernel labels to these branches.  The assignment is deliberately
    # reported as the remaining modelling input rather than as a CST theorem.
    common_patch = ((0, 2), (0, 3), (1, 2), (1, 3))
    fillings = {
        "F0_three_minima": common_patch + ((2, 5), (3, 5), (4, 5)),
        "F1_one_delayed_arm": common_patch + ((2, 4), (4, 5), (3, 5)),
        "F2_join_before_top": common_patch + ((2, 4), (3, 4), (4, 5)),
    }
    filling_signatures = {
        name: filling_signature(6, edges) for name, edges in fillings.items()
    }
    signature_keys = {
        json.dumps(json_ready(signature), sort_keys=True)
        for signature in filling_signatures.values()
    }
    fillings_nonisomorphic_by_invariants = len(signature_keys) == len(fillings)
    common_one_point_boundary = all(
        signature["maximal_vertices"] == (5,)
        for signature in filling_signatures.values()
    )

    # Disjoint spectators factor exactly.  A common translation of the local
    # cycle register is implemented on the output qutrit up to branch phases.
    spectator_dimension = 2
    spectator_comparison = np.kron(comparison, np.eye(spectator_dimension))
    spectator_coisometry_residual = max_abs(
        spectator_comparison @ spectator_comparison.conj().T
        - np.eye(3 * spectator_dimension)
    )
    spectator_effect = np.kron(effect, np.eye(spectator_dimension))
    spectator_schmidt_rank = operator_schmidt_rank(
        spectator_effect, 9, spectator_dimension
    )

    label_to_index = {label: index for index, label in enumerate(labels)}
    translation_residual = 0.0
    translation_effect_residual = 0.0
    for translation in labels:
        mapping = [
            label_to_index[((label[0] + translation[0]) % MOD,
                            (label[1] + translation[1]) % MOD)]
            for label in labels
        ]
        history_translation = permutation_matrix(mapping)
        output_translation = (
            np.linalg.matrix_power(shift, translation[0])
            @ np.linalg.matrix_power(clock, translation[1])
        )
        shifted = comparison @ history_translation
        transported = output_translation @ comparison
        phases = []
        for column in range(9):
            phases.append(
                np.vdot(transported[:, column], shifted[:, column])
                / np.vdot(transported[:, column], transported[:, column])
            )
        phase_section = np.diag(phases)
        translation_residual = max(
            translation_residual,
            max_abs(shifted - transported @ phase_section),
        )
        translation_effect_residual = max(
            translation_effect_residual,
            max_abs(
                history_translation.conj().T @ effect @ history_translation
                - phase_section.conj().T @ effect @ phase_section
            ),
        )

    # Reuse the previously classified six theta-path basis changes.  They must
    # permute the nine Hesse rays and transport the synthesis map projectively.
    path_permutations = tuple(itertools.permutations(range(3)))
    h1_matrices = tuple(theta.induced_h1_matrix(p) for p in path_permutations)
    dual_matrices = tuple(theta.inverse_transpose_2x2(matrix)
                          for matrix in h1_matrices)
    path_characters = ((1, 1), (0, 1), (0, 0))
    path_covariance_residual = 0.0
    path_effect_residual = 0.0
    for matrix in dual_matrices:
        operator, _shift, residual = theta.find_intertwiner(
            path_characters, matrix
        )
        if operator is None or residual > TOL:
            raise AssertionError("theta path change lacks qutrit intertwiner")
        mapping = []
        for state in states:
            transformed_projector = np.outer(
                operator @ state, (operator @ state).conj()
            )
            distances = [
                max_abs(transformed_projector - np.outer(target, target.conj()))
                for target in states
            ]
            mapping.append(int(np.argmin(distances)))
            path_covariance_residual = max(
                path_covariance_residual, min(distances)
            )
        history_permutation = permutation_matrix(mapping)
        transported = operator @ comparison
        permuted = comparison @ history_permutation
        phases = []
        for column in range(9):
            phases.append(
                np.vdot(permuted[:, column], transported[:, column])
                / np.vdot(permuted[:, column], permuted[:, column])
            )
        phase_section = np.diag(phases)
        path_covariance_residual = max(
            path_covariance_residual,
            max_abs(transported - permuted @ phase_section),
        )
        path_effect_residual = max(
            path_effect_residual,
            max_abs(
                effect
                - phase_section.conj().T
                @ history_permutation.conj().T
                @ effect
                @ history_permutation
                @ phase_section
            ),
        )

    # Incidence-sector block control: the operator may be copied into separate
    # public sectors, but contains no matrix elements between them.
    sector_effect = np.kron(np.eye(3), effect)
    sector_charge = np.kron(np.diag([0.0, 1.0, 2.0]), np.eye(9))
    sector_commutator = max_abs(
        sector_effect @ sector_charge - sector_charge @ sector_effect
    )

    # Complex conjugation reverses the oriented Bargmann phase.  CST reflection
    # therefore pairs two sectors; it does not choose one orientation.
    conjugate_bargmann = (
        effect.conj()[i, j] * effect.conj()[j, k] * effect.conj()[k, i]
    )
    conjugation_residual = abs(conjugate_bargmann - np.conjugate(bargmann))

    checks = {
        "comparison_is_coisometry": coisometry_residual < TOL,
        "comparison_effect_is_projector": projector_residual < TOL,
        "two_outcome_instrument_is_cp_and_complete": (
            min(effect_eigenvalues) > -TOL
            and min(complement_eigenvalues) > -TOL
            and max(completeness_residual, kraus_completeness_residual) < TOL
        ),
        "two_history_phase_is_gauge": pair_phase_flattening_residual < TOL,
        "three_history_phase_is_gauge_invariant": (
            abs(bargmann) > TOL and bargmann_gauge_residual < TOL
        ),
        "all_cycle_labels_preserve_public_incidence": incidence_residual == 0,
        "three_nonisomorphic_fillings_share_boundary": (
            fillings_nonisomorphic_by_invariants and common_one_point_boundary
        ),
        "disjoint_spectator_factorization": (
            spectator_coisometry_residual < TOL and spectator_schmidt_rank == 1
        ),
        "common_cycle_translation_covariance": (
            max(translation_residual, translation_effect_residual) < TOL
        ),
        "theta_path_basis_covariance": (
            max(path_covariance_residual, path_effect_residual) < TOL
        ),
        "public_incidence_sectors_do_not_mix": sector_commutator < TOL,
        "reflection_conjugates_orientation": conjugation_residual < TOL,
        "filling_to_cycle_label_assignment_derived_from_growth": False,
    }

    if not all(value for key, value in checks.items()
               if key != "filling_to_cycle_label_assignment_derived_from_growth"):
        failed = [key for key, value in checks.items()
                  if not value and key != "filling_to_cycle_label_assignment_derived_from_growth"]
        raise AssertionError(f"comparison gate failed: {failed}")

    result = {
        "experiment": "Hesse boundary quotient for decorated geometry comparison",
        "strict_two_history_control": {
            "effect": pair,
            "phase_flattening_residual": pair_phase_flattening_residual,
            "conclusion": (
                "A single off-diagonal pair can be local and CP, but its phase "
                "is removable by independent branch rephasing."
            ),
        },
        "hesse_comparison": {
            "history_dimension": 9,
            "boundary_dimension": 3,
            "coisometry_residual": coisometry_residual,
            "effect_projector_residual": projector_residual,
            "effect_eigenvalues": effect_eigenvalues,
            "complement_eigenvalues": complement_eigenvalues,
            "kraus_completeness_residual": kraus_completeness_residual,
            "maximum_offdiagonal_effect_magnitude": max(
                abs(effect[row, column])
                for row in range(9) for column in range(9) if row != column
            ),
            "triangle_labels": triangle_labels,
            "bargmann_invariant": bargmann,
            "bargmann_phase_radians": bargmann_phase,
            "bargmann_phase_units_of_pi": bargmann_phase / math.pi,
            "branch_rephasing_residual": bargmann_gauge_residual,
            "independent_phase_twirl_offdiagonal": twirl_offdiagonal,
        },
        "decorated_cst_anchor": {
            "theta_incidence_kernel_residual": incidence_residual,
            "cycle_flows": cycle_flows,
            "fillings": {name: list(edges) for name, edges in fillings.items()},
            "filling_signatures": filling_signatures,
            "fillings_nonisomorphic_by_invariants": fillings_nonisomorphic_by_invariants,
            "common_one_point_boundary": common_one_point_boundary,
            "displayed_filling_to_cycle_labels": dict(
                zip(fillings.keys(), triangle_labels)
            ),
            "assignment_status": (
                "conditional modelling input: the current growth axioms do not "
                "yet force this correlation between filling geometry and hidden "
                "cycle coordinate"
            ),
        },
        "locality_and_covariance": {
            "spectator_coisometry_residual": spectator_coisometry_residual,
            "spectator_operator_schmidt_rank": spectator_schmidt_rank,
            "cycle_translation_residual": translation_residual,
            "cycle_translation_effect_residual": translation_effect_residual,
            "path_covariance_residual": path_covariance_residual,
            "path_effect_residual": path_effect_residual,
            "public_sector_commutator": sector_commutator,
            "conjugation_residual": conjugation_residual,
        },
        "checks": checks,
        "premortem": {
            "analytical_test_first": "CLEAN: 2x2 gauge and 9x3 tight-frame identities decide the gate exactly.",
            "observable_well_defined": "CLEAN: the nonzero observable is the branch-gauge-invariant Bargmann product.",
            "smuggled_assumption": "FLAG: assigning distinct fillings to the nine theta-cycle labels is not yet derived from sequential growth.",
            "algorithm_artifact": "CLEAN: finite exact linear algebra; no sampling or update order.",
            "effect_size": "CLEAN: off-diagonal effect magnitude is 1/6 and the displayed phase is pi/3.",
            "simplest_alternative": "CLEAN: the pairwise phase is exposed as gauge; only the triangular invariant is interpreted.",
            "falsifiability": "CLEAN: failure of multi-horizon naturality or connected-spectator Bell covariance rejects the physical quotient.",
        },
        "decision": {
            "minimal_pair_sufficient": False,
            "hesse_qutrit_quotient_is_algebraically_valid": True,
            "nonremovable_cross_history_phase_exists": True,
            "fundamental_cst_comparison_functor_derived": False,
            "novel_connection": (
                "The previously constructed Hesse SIC synthesis map can be read "
                "in reverse as a rank-9 to rank-3 boundary quotient. Its Gram "
                "projector compares erased decorated fillings with a nontrivial "
                "Bargmann phase while preserving the incidence sector."
            ),
            "next_gate": (
                "Promote this one-boundary quotient to a natural transformation "
                "on actual sequential-growth cylinders. Test connected register-aware "
                "spectators and ask whether growth itself forces the filling-to-cycle "
                "label correlation; otherwise the construction remains an allowed "
                "boundary law rather than a derived one."
            ),
        },
    }

    output = HERE / "hesse_geometry_comparison_gate.json"
    output.write_text(json.dumps(json_ready(result), indent=2), encoding="utf-8")

    print("HESSE GEOMETRY-COMPARISON GATE")
    print("comparison dimensions          : 9 -> 3")
    print("coisometry / projector residual:",
          f"{coisometry_residual:.3e} / {projector_residual:.3e}")
    print("effect spectrum                :",
          np.round(effect_eigenvalues, 12).tolist())
    print("max off-diagonal               :",
          f"{result['hesse_comparison']['maximum_offdiagonal_effect_magnitude']:.12f}")
    print("Bargmann phase / pi            :",
          f"{bargmann_phase / math.pi:.12f}")
    print("incidence residual             :", incidence_residual)
    print("spectator Schmidt rank         :", spectator_schmidt_rank)
    print("translation/path residual      :",
          f"{translation_residual:.3e} / {path_covariance_residual:.3e}")
    print("physical assignment derived    : False")
    print("saved", output)


if __name__ == "__main__":
    main()
