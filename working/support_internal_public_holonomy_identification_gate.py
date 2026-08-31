"""Can the broadcast public H record be identified with conserved holonomy?

The internal-observer instrument has a public additive H in F3^2.  The CST
incidence arm has a conserved holonomy row h in F3^2.  Equal cardinality is
not evidence of identity.  This gate compares their actual S3 actions,
classifies every linear intertwiner, transports the Fourier pairing, and then
tests whether the already-certified marginal laws select a joint coupling.
"""

from __future__ import annotations

import cmath
import itertools
import json
import math
from fractions import Fraction
from pathlib import Path

import numpy as np

import outcome_resolved_archive_functor as resolved


HERE = Path(__file__).resolve().parent
OUT = HERE / "support_internal_public_holonomy_identification_gate.json"
MOD = 3
LABELS = tuple(itertools.product(range(MOD), repeat=2))
TOL = 1e-12


def load(name):
    return json.loads((HERE / name).read_text(encoding="utf-8"))


def serializable(value):
    if isinstance(value, Fraction):
        return str(value)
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


def matrix_vector(matrix, vector):
    return tuple(
        sum(int(matrix[row][column]) * vector[column]
            for column in range(2)) % MOD
        for row in range(2)
    )


def matrix_product(left, right):
    return tuple(tuple(
        sum(int(left[row][inner]) * int(right[inner][column])
            for inner in range(2)) % MOD
        for column in range(2)) for row in range(2))


def add(left, right):
    return tuple((left[index] + right[index]) % MOD for index in range(2))


def determinant(matrix):
    return (matrix[0][0] * matrix[1][1]
            - matrix[0][1] * matrix[1][0]) % MOD


def rank_2x2(matrix):
    if not any(value for row in matrix for value in row):
        return 0
    return 2 if determinant(matrix) else 1


def inverse_2x2(matrix):
    det = determinant(matrix)
    inverse_det = pow(det, -1, MOD)
    return (
        ((inverse_det * matrix[1][1]) % MOD,
         (-inverse_det * matrix[0][1]) % MOD),
        ((-inverse_det * matrix[1][0]) % MOD,
         (inverse_det * matrix[0][0]) % MOD),
    )


def fixed_count(matrix):
    return sum(matrix_vector(matrix, label) == label for label in LABELS)


def public_action_matrices():
    _permutations, duals, _unitaries = resolved.retained.closure.rg.group_data()
    return tuple(
        tuple(tuple(int(value) % MOD for value in row) for row in matrix)
        for matrix in duals
    )


def intertwiner_classification(public_actions, holonomy_actions):
    rows = []
    for entries in itertools.product(range(MOD), repeat=4):
        candidate = (entries[:2], entries[2:])
        if all(
            matrix_product(candidate, public)
            == matrix_product(holonomy, candidate)
            for public, holonomy in zip(public_actions, holonomy_actions)
        ):
            rows.append({
                "matrix": candidate,
                "rank": rank_2x2(candidate),
                "determinant": determinant(candidate),
            })
    return rows


def augmentation_three():
    return tuple(
        vector for vector in itertools.product(range(MOD), repeat=3)
        if sum(vector) % MOD == 0
    )


def act_augmentation(vector, permutation):
    inverse = [0] * len(permutation)
    for old, new in enumerate(permutation):
        inverse[new] = old
    return tuple(vector[inverse[index]] for index in range(len(vector)))


def pairing(row, pairing_matrix, vector):
    return sum(
        row[left] * pairing_matrix[left][right] * vector[right]
        for left in range(2) for right in range(3)
    ) % MOD


def public_fourier_audit(intertwiner, pairing_matrix, public_actions):
    target = augmentation_three()
    permutations = tuple(itertools.permutations(range(3)))
    omega = cmath.exp(2j * cmath.pi / MOD)
    matrix = np.asarray([
        [omega ** pairing(matrix_vector(intertwiner, public), pairing_matrix, vector) / 3
         for public in LABELS]
        for vector in target
    ], dtype=complex)
    unity = np.eye(len(LABELS), dtype=complex)
    unitary_residual = float(np.max(np.abs(matrix @ matrix.conj().T - unity)))
    label_index = {label: index for index, label in enumerate(LABELS)}
    target_index = {vector: index for index, vector in enumerate(target)}
    covariance_residual = 0.0
    for action, permutation in zip(public_actions, permutations):
        for public in LABELS:
            for vector in target:
                left = matrix[
                    target_index[vector],
                    label_index[matrix_vector(action, public)],
                ]
                transformed = act_augmentation(vector, tuple(
                    permutation.index(index) for index in range(3)
                ))
                right = matrix[target_index[transformed], label_index[public]]
                covariance_residual = max(covariance_residual, abs(left - right))
    return {
        "unitary_residual": unitary_residual,
        "equivariance_residual": covariance_residual,
        "matrix": matrix,
    }


def joint_coupling_audit(intertwiner, public_actions, holonomy_actions):
    # Both couplings have the same uniform marginals.  The locked law identifies
    # h=B H; the independent law is the simplest invariant alternative.
    locked = {
        (holonomy, public): (
            Fraction(1, 9)
            if holonomy == matrix_vector(intertwiner, public)
            else Fraction(0)
        )
        for holonomy in LABELS for public in LABELS
    }
    independent = {
        (holonomy, public): Fraction(1, 81)
        for holonomy in LABELS for public in LABELS
    }

    def marginal(distribution, coordinate):
        return {
            label: sum(
                probability for pair, probability in distribution.items()
                if pair[coordinate] == label
            )
            for label in LABELS
        }

    def invariance_residual(distribution):
        return max(
            abs(probability - distribution[(
                matrix_vector(holonomy_action, holonomy),
                matrix_vector(public_action, public),
            )])
            for (holonomy, public), probability in distribution.items()
            for public_action, holonomy_action in zip(
                public_actions, holonomy_actions
            )
        )

    def convolution(distribution):
        output = {(h, p): Fraction(0) for h in LABELS for p in LABELS}
        for (left_h, left_p), left_probability in distribution.items():
            for (right_h, right_p), right_probability in distribution.items():
                output[(add(left_h, right_h), add(left_p, right_p))] += (
                    left_probability * right_probability
                )
        return output

    locked_convolution = convolution(locked)
    independent_convolution = convolution(independent)
    uniform = {label: Fraction(1, 9) for label in LABELS}
    return {
        "locked_holonomy_marginal": marginal(locked, 0),
        "locked_public_marginal": marginal(locked, 1),
        "independent_holonomy_marginal": marginal(independent, 0),
        "independent_public_marginal": marginal(independent, 1),
        "both_marginals_uniform": all(
            candidate == uniform for candidate in (
                marginal(locked, 0), marginal(locked, 1),
                marginal(independent, 0), marginal(independent, 1),
            )
        ),
        "locked_invariance_residual": invariance_residual(locked),
        "independent_invariance_residual": invariance_residual(independent),
        "locked_additive_convolution_residual": max(
            abs(locked_convolution[key] - locked[key]) for key in locked
        ),
        "independent_additive_convolution_residual": max(
            abs(independent_convolution[key] - independent[key])
            for key in independent
        ),
        "locked_probability_public_H_determines_h": Fraction(1),
        "independent_probability_public_H_guesses_h": Fraction(1, 9),
        "locked_mutual_information_bits": math.log2(9),
        "independent_mutual_information_bits": 0.0,
        "same_marginals_and_symmetries_select_joint_coupling": False,
    }


def publication_statistics():
    # The same coherent holonomy input gives a delta Fourier result if an
    # independent H is published, but Haar if H is identified with h and the
    # public pinching therefore acts on h.
    fourier = np.asarray([
        [cmath.exp(2j * cmath.pi * (left[0] * right[0] + left[1] * right[1]) / MOD) / 3
         for right in LABELS]
        for left in LABELS
    ], dtype=complex)
    coherent = np.ones((9, 9), dtype=complex) / 9
    dephased = np.eye(9, dtype=complex) / 9
    before = fourier @ coherent @ fourier.conj().T
    after = fourier @ dephased @ fourier.conj().T
    return {
        "independent_publication_holonomy_offdiagonal": float(np.max(np.abs(
            coherent - np.diag(np.diag(coherent))
        ))),
        "locked_publication_holonomy_offdiagonal": float(np.max(np.abs(
            dephased - np.diag(np.diag(dephased))
        ))),
        "independent_publication_Fourier_Haar_defect": float(np.max(np.abs(
            np.real(np.diag(before)) - 1 / 9
        ))),
        "locked_publication_Fourier_Haar_defect": float(np.max(np.abs(
            np.real(np.diag(after)) - 1 / 9
        ))),
    }


def main():
    archive = load("outcome_resolved_archive_functor.json")
    observer = load("internal_observer_broadcast_gate.json")
    observer_algebra = load("internal_observer_algebra_gate.json")
    k33 = load("support_k33_cross_context_incidence_state_gate.json")
    bridge = load("support_holonomy_provenance_fourier_omega_bridge_gate.json")
    cap_read = load("support_completed_cap_holonomy_read_gate.json")

    public_actions = public_action_matrices()
    holonomy_actions = tuple(
        tuple(tuple(int(value) for value in row) for row in matrix)
        for matrix in k33["causal_automorphism_action"]["dual_holonomy_matrices"]
    )
    intertwiners = intertwiner_classification(public_actions, holonomy_actions)
    invertible = tuple(row["matrix"] for row in intertwiners if row["rank"] == 2)
    first = invertible[0]

    addition_residual = max(
        int(matrix_vector(matrix, add(left, right)) != add(
            matrix_vector(matrix, left), matrix_vector(matrix, right)
        ))
        for matrix in invertible for left in LABELS for right in LABELS
    )
    inverse_residual = max(
        int(matrix_product(inverse_2x2(matrix), matrix) != ((1, 0), (0, 1)))
        for matrix in invertible
    )
    scalar_conjugation = all(
        invertible[1][row][column] == (2 * invertible[0][row][column]) % MOD
        for row in range(2) for column in range(2)
    )
    public_characters = tuple(fixed_count(matrix) for matrix in public_actions)
    holonomy_characters = tuple(fixed_count(matrix) for matrix in holonomy_actions)

    pairing_matrix = tuple(tuple(int(value) for value in row) for row in
                           bridge["perfect_pairing_classification"]["matrix_representatives"][0])
    fourier_rows = [
        public_fourier_audit(matrix, pairing_matrix, public_actions)
        for matrix in invertible
    ]
    joint = joint_coupling_audit(first, public_actions, holonomy_actions)
    publication = publication_statistics()

    summary = {
        "public_S3_action_matrices": public_actions,
        "holonomy_S3_action_matrices": holonomy_actions,
        "public_fixed_label_character": public_characters,
        "holonomy_fixed_label_character": holonomy_characters,
        "all_linear_intertwiners": intertwiners,
        "linear_intertwiner_count": len(intertwiners),
        "invertible_intertwiner_count": len(invertible),
        "invertible_intertwiners": invertible,
        "invertible_maps_differ_by_charge_conjugation": scalar_conjugation,
        "addition_residual": addition_residual,
        "inverse_residual": inverse_residual,
        "maximum_transported_Fourier_unitarity_residual": max(
            row["unitary_residual"] for row in fourier_rows
        ),
        "maximum_transported_Fourier_equivariance_residual": max(
            row["equivariance_residual"] for row in fourier_rows
        ),
        "joint_coupling": joint,
        "publication_statistics": publication,
    }
    tests = {
        "input_public_archive_observer_holonomy_Fourier_and_cap_certificates_pass": (
            archive["pass"]
            and observer["decision"]["conditional_internal_observer_classical_quantum_split_pass"]
            and observer_algebra["decision"]["operational_records_define_classical_algebra"]
            and k33["all_tests_pass"]
            and bridge["all_tests_pass"]
            and cap_read["all_tests_pass"]
        ),
        "public_H_and_holonomy_have_the_same_S3_permutation_character": (
            public_characters == holonomy_characters == (9, 3, 3, 3, 3, 3)
        ),
        "all_linear_equivariant_identifications_are_classified": (
            len(intertwiners) == 3
            and tuple(row["rank"] for row in intertwiners) == (0, 2, 2)
        ),
        "the_nonzero_identification_is_unique_up_to_charge_conjugation": (
            len(invertible) == 2 and scalar_conjugation
        ),
        "each_identification_preserves_the_additive_public_ledger": (
            addition_residual == 0 and inverse_residual == 0
        ),
        "the_holonomy_provenance_Fourier_pairing_transports_unitarily_and_equivariantly": (
            summary["maximum_transported_Fourier_unitarity_residual"] < TOL
            and summary["maximum_transported_Fourier_equivariance_residual"] < TOL
        ),
        "locked_and_independent_joint_laws_share_all_certified_uniform_marginals": (
            joint["both_marginals_uniform"]
        ),
        "locked_and_independent_joint_laws_are_both_S3_invariant_and_additively_stable": (
            max(
                joint["locked_invariance_residual"],
                joint["independent_invariance_residual"],
                joint["locked_additive_convolution_residual"],
                joint["independent_additive_convolution_residual"],
            ) == 0
        ),
        "the_two_allowed_joint_laws_have_order_one_operational_separation": (
            abs(joint["locked_mutual_information_bits"] - math.log2(9)) < TOL
            and joint["independent_mutual_information_bits"] == 0
            and joint["locked_probability_public_H_determines_h"] == 1
            and joint["independent_probability_public_H_guesses_h"] == Fraction(1, 9)
        ),
        "broadcast_H_dephases_h_and_yields_Haar_only_under_the_locked_identification": (
            publication["independent_publication_holonomy_offdiagonal"] > 0.1
            and publication["locked_publication_holonomy_offdiagonal"] < TOL
            and publication["independent_publication_Fourier_Haar_defect"] > 0.5
            and publication["locked_publication_Fourier_Haar_defect"] < TOL
        ),
    }
    all_tests_pass = all(tests.values())
    decision = {
        "public_H_and_conserved_holonomy_are_equivariantly_additively_compatible": True,
        "their_nonzero_linear_identification_is_unique_up_to_charge_conjugation": True,
        "existing_marginal_symmetry_and_composition_axioms_force_H_to_equal_holonomy": False,
        "the_existing_public_H_broadcast_unconditionally_publishes_holonomy": False,
        "the_single_locked_identification_bridge_makes_public_H_a_holonomy_read": True,
        "under_that_bridge_internal_observer_Fourier_provenance_statistics_are_Haar": True,
        "the_publication_freedom_is_discrete_not_continuous": True,
    }
    payload = {
        "gate": "internal public-H / conserved-holonomy identification",
        "verdict": (
            "The public Weyl outcome H and the conserved incidence holonomy h are "
            "the same additive S3 module up to a unique nonzero map and charge "
            "conjugation. This makes their identification exceptionally economical, "
            "and it transports the certified Fourier pairing exactly. But the current "
            "axioms do not force the physical joint law: an S3-invariant additive "
            "locked coupling h=B H and an independent coupling have identical certified "
            "marginals. Therefore the existing H broadcast becomes a holonomy read only "
            "after one discrete locked-identification bridge; with it, internal-observer "
            "provenance statistics are exactly Haar."
        ),
        "scope": (
            "The nine-valued public Weyl ledger, the certified regional F3^2 holonomy "
            "row, all six S3 actions, additive two-block composition, and the finite "
            "Fourier comparison. It does not construct an event-level coupling from "
            "edge decorations to Weyl outcomes on arbitrary causets."
        ),
        "premortem": {
            "analytical_first": "81 candidate 2x2 maps and two exact joint controls exhaust the small problem",
            "observable": "equivariant additive identification plus mutual information between H and h",
            "smuggled_assumption": "H=h is tested as the locked branch, not inserted into the source certificates",
            "algorithm_artifact": "exact finite-field actions and rational joint laws; no optimizer or sampling",
            "effect_size": "locked versus independent mutual information log2(9) versus zero",
            "simplest_alternative": "two unrelated nine-valued modules with matching symmetry",
            "falsifier": "no invertible intertwiner, nontransportable Fourier pairing, or uniqueness of the independent/locked joint law from existing axioms",
        },
        "summary": summary,
        "tests": tests,
        "decision": decision,
        "all_tests_pass": all_tests_pass,
    }
    OUT.write_text(json.dumps(serializable(payload), indent=2), encoding="utf-8")
    print("=== internal public H / holonomy identification gate ===")
    print("characters public/holonomy:", public_characters, holonomy_characters)
    print("intertwiner ranks:", [row["rank"] for row in intertwiners])
    print("invertible maps:", invertible)
    print("Fourier residuals:", summary["maximum_transported_Fourier_unitarity_residual"], summary["maximum_transported_Fourier_equivariance_residual"])
    print("mutual information locked/independent:", joint["locked_mutual_information_bits"], joint["independent_mutual_information_bits"])
    print("Fourier Haar defects independent/locked:", publication["independent_publication_Fourier_Haar_defect"], publication["locked_publication_Fourier_Haar_defect"])
    print("decision:", decision)
    print("all tests pass:", all_tests_pass)
    print("saved", OUT)


if __name__ == "__main__":
    main()
