"""Theta-like Hasse network: cycle-basis covariance and minimal memory.

The five-element causet 0 < {1,2,3} < 4 has Hasse graph K_{2,3}.  Its three
minimal four-cycles obey c13=c12+c23, so path permutations realize genuine
changes of a rank-two H1 basis.  This is stronger than the shared-edge bow-tie,
whose only automorphism exchanged two already distinguished cycles.

The audit compares:

* two Fibonacci tube qubits tied to a chosen cycle basis;
* the minimal qutrit M3 whose basis states are the three causal branches.

It also constructs a nine-outcome Hesse SIC instrument on the qutrit to show
that all fixed-charge H1 histories can still receive positive, normalized,
branch-permutation-covariant quantum weights.
"""

from __future__ import annotations

import itertools
import json
from collections import Counter
from pathlib import Path

import numpy as np


HERE = Path(__file__).resolve().parent
MOD = 3
OMEGA = np.exp(2j * np.pi / 3.0)
I3 = np.eye(3, dtype=complex)

# Edges: bottom-to-middle (01,02,03), then middle-to-top (14,24,34).
INCIDENCE = np.array([
    [1, 1, 1, 0, 0, 0],
    [1, 0, 0, 1, 0, 0],
    [0, 1, 0, 0, 1, 0],
    [0, 0, 1, 0, 0, 1],
    [0, 0, 0, 1, 1, 1],
], dtype=int)
C12 = np.array([1, -1, 0, -1, 1, 0], dtype=int) % MOD
C23 = np.array([0, 1, -1, 0, -1, 1], dtype=int) % MOD
C13 = (C12 + C23) % MOD
CYCLES = np.column_stack((C12, C23))


def max_abs(value):
    return float(np.max(np.abs(value)))


def mod_rank(matrix, modulus=MOD):
    a = np.asarray(matrix, dtype=int).copy() % modulus
    rows, cols = a.shape
    rank = 0
    for col in range(cols):
        pivot = next((row for row in range(rank, rows)
                      if a[row, col] % modulus), None)
        if pivot is None:
            continue
        a[[rank, pivot]] = a[[pivot, rank]]
        a[rank] = (a[rank] * pow(int(a[rank, col]), -1, modulus)) % modulus
        for row in range(rows):
            if row != rank and a[row, col]:
                a[row] = (a[row] - a[row, col] * a[rank]) % modulus
        rank += 1
    return rank


def path_edge_permutation(path_permutation):
    """Matrix sending the old path i to the new path p(i)."""
    operator = np.zeros((6, 6), dtype=int)
    for old, new in enumerate(path_permutation):
        operator[new, old] = 1
        operator[3 + new, 3 + old] = 1
    return operator


def cycle_coordinates(vector):
    vector = np.asarray(vector, dtype=int) % MOD
    for a, b in itertools.product(range(MOD), repeat=2):
        if np.array_equal((a * C12 + b * C23) % MOD, vector):
            return np.array([a, b], dtype=int)
    raise ValueError("vector is not in the displayed cycle space")


def induced_h1_matrix(path_permutation):
    edge_action = path_edge_permutation(path_permutation)
    return np.column_stack([
        cycle_coordinates(edge_action @ C12),
        cycle_coordinates(edge_action @ C23),
    ]) % MOD


def inverse_transpose_2x2(matrix):
    """Contragredient action on H1 characters / cohomological holonomies."""
    a, b = (int(x) for x in matrix[0])
    c, d = (int(x) for x in matrix[1])
    determinant = (a * d - b * c) % MOD
    inverse = (pow(determinant, -1, MOD)
               * np.array([[d, -b], [-c, a]], dtype=int)) % MOD
    return inverse.T % MOD


def multiset_covariant(characters, matrices):
    """Projective covariance of a diagonal character representation."""
    original = Counter(tuple(x) for x in characters)
    witnesses = []
    for matrix in matrices:
        transformed = [tuple((matrix.T @ np.asarray(char)) % MOD)
                       for char in characters]
        witness = None
        for shift in itertools.product(range(MOD), repeat=2):
            shifted = Counter(
                tuple((np.asarray(char) + np.asarray(shift)) % MOD)
                for char in characters
            )
            if Counter(transformed) == shifted:
                witness = shift
                break
        witnesses.append(witness)
    return all(witness is not None for witness in witnesses), witnesses


def faithful_adjoint(characters):
    base = np.asarray(characters[0], dtype=int)
    differences = np.asarray([
        (np.asarray(char, dtype=int) - base) % MOD
        for char in characters[1:]
    ])
    return mod_rank(differences, MOD) == 2


def representation(characters, h):
    return np.diag([
        OMEGA ** (int(np.asarray(char) @ np.asarray(h)) % MOD)
        for char in characters
    ])


def permutation_matrix(permutation):
    dimension = len(permutation)
    operator = np.zeros((dimension, dimension), dtype=complex)
    for old, new in enumerate(permutation):
        operator[new, old] = 1.0
    return operator


def find_intertwiner(characters, h1_matrix):
    dimension = len(characters)
    for permutation in itertools.permutations(range(dimension)):
        operator = permutation_matrix(permutation)
        for shift in itertools.product(range(MOD), repeat=2):
            residual = 0.0
            for h in itertools.product(range(MOD), repeat=2):
                phase = OMEGA ** (int(np.asarray(shift) @ np.asarray(h)) % MOD)
                residual = max(
                    residual,
                    max_abs(
                        operator @ representation(characters, h) @ operator.conj().T
                        - phase * representation(characters,
                                                 (h1_matrix @ np.asarray(h)) % MOD)
                    ),
                )
            if residual < 1e-10:
                return operator, shift, residual
    return None, None, np.inf


def commutant_dimension(generators):
    columns = []
    for row in range(3):
        for col in range(3):
            unit = np.zeros((3, 3), dtype=complex)
            unit[row, col] = 1.0
            columns.append(np.concatenate([
                (unit @ generator - generator @ unit).reshape(-1)
                for generator in generators
            ]))
    rank = int(np.linalg.matrix_rank(np.column_stack(columns), tol=1e-10))
    return 9 - rank


def hesse_sic():
    shift = np.roll(np.eye(3, dtype=complex), 1, axis=0)
    clock = np.diag([1.0, OMEGA, OMEGA ** 2])
    fiducial = np.array([0.0, 1.0, -1.0], dtype=complex) / np.sqrt(2.0)
    projectors = []
    labels = []
    for a, b in itertools.product(range(MOD), repeat=2):
        state = (np.linalg.matrix_power(shift, a)
                 @ np.linalg.matrix_power(clock, b)
                 @ fiducial)
        projectors.append(np.outer(state, state.conj()))
        labels.append((a, b))
    return tuple(labels), tuple(projectors)


def mutual_information(channel):
    channel = np.asarray(channel, dtype=float)
    joint = channel / channel.shape[0]
    rows = np.sum(joint, axis=1)
    cols = np.sum(joint, axis=0)
    value = 0.0
    for i in range(joint.shape[0]):
        for j in range(joint.shape[1]):
            if joint[i, j] > 0:
                value += joint[i, j] * np.log2(
                    joint[i, j] / (rows[i] * cols[j])
                )
    return float(value)


def main():
    print("=== theta Hasse homology and basis changes ===")
    incidence_rank = mod_rank(INCIDENCE)
    h1_dimension = INCIDENCE.shape[1] - incidence_rank
    kernel_residual = max_abs((INCIDENCE @ CYCLES) % MOD)
    cycle_relation_residual = max_abs((C13 - C12 - C23) % MOD)
    path_permutations = tuple(itertools.permutations(range(3)))
    matrices = tuple(induced_h1_matrix(p) for p in path_permutations)
    dual_matrices = tuple(inverse_transpose_2x2(matrix) for matrix in matrices)
    unique_matrices = {tuple(matrix.reshape(-1)) for matrix in matrices}
    determinants = [int(round(np.linalg.det(matrix))) % MOD for matrix in matrices]
    non_monomial = sum(
        np.count_nonzero(matrix) > 2 for matrix in matrices
    )
    print("incidence rank / H1 dimension             : %d / %d" %
          (incidence_rank, h1_dimension))
    print("kernel / cycle-relation residual          : %.0f / %.0f" %
          (kernel_residual, cycle_relation_residual))
    print("path automorphisms / induced H1 matrices  : %d / %d" %
          (len(path_permutations), len(unique_matrices)))
    print("determinants 1/2 counts                   : %d / %d" %
          (determinants.count(1), determinants.count(2)))
    print("basis transformations with shear terms    : %d" % non_monomial)
    for permutation, matrix in zip(path_permutations, matrices):
        print("  paths %s -> H1 %s" % (permutation, matrix.tolist()))
    if incidence_rank != 4 or h1_dimension != 2:
        raise AssertionError("theta graph lacks rank-two homology")
    if max(kernel_residual, cycle_relation_residual) > 0:
        raise AssertionError("displayed cycle basis is inconsistent")
    if len(unique_matrices) != 6 or non_monomial == 0:
        raise AssertionError("path symmetry does not change cycle basis")

    print("\n=== minimal basis-covariant matrix memory ===")
    all_characters = tuple(itertools.product(range(MOD), repeat=2))
    counts = {}
    examples = {}
    for dimension in (2, 3, 4):
        valid = []
        for indices in itertools.combinations_with_replacement(
                range(len(all_characters)), dimension):
            chars = tuple(all_characters[index] for index in indices)
            if not faithful_adjoint(chars):
                continue
            covariant, _witnesses = multiset_covariant(chars, dual_matrices)
            if covariant:
                valid.append(chars)
        counts[dimension] = len(valid)
        examples[dimension] = None if not valid else valid[0]
        print("dimension %d faithful S3-covariant character multisets: %d" %
              (dimension, len(valid)))
        if valid:
            print("  first example: %s" % (valid[0],))
    # If c=(p0-p1,p1-p2), choose the projective section
    # (p0,p1,p2)=(c0+c1,c1,0).  A different section adds the same character
    # to all three entries and therefore only changes the global phase.
    path_characters = ((1, 1), (0, 1), (0, 0))
    path_covariant, path_witnesses = multiset_covariant(
        path_characters, dual_matrices
    )
    print("canonical three-path characters          : %s" %
          (path_characters,))
    print("canonical path-qutrit covariance          : %s" % path_covariant)
    path_faithful = faithful_adjoint(path_characters)
    print("canonical path-qutrit adjoint faithful    : %s" % path_faithful)
    if counts[2] != 0 or counts[3] == 0 or not path_covariant or not path_faithful:
        raise AssertionError("M3 is not the minimal basis-covariant memory")

    print("\n=== two cycle-qubits fail the shear ===")
    two_qubit_characters = ((1, 1), (1, 2), (2, 1), (2, 2))
    two_qubit_covariant, two_qubit_witnesses = multiset_covariant(
        two_qubit_characters, dual_matrices
    )
    implementable_two_qubit = sum(w is not None for w in two_qubit_witnesses)
    failed_indices = [i for i, witness in enumerate(two_qubit_witnesses)
                      if witness is None]
    print("basis changes projectively implementable  : %d / 6" %
          implementable_two_qubit)
    print("failed path permutations                  : %s" %
          [path_permutations[i] for i in failed_indices])
    if two_qubit_covariant or implementable_two_qubit == 6:
        raise AssertionError("cycle-tied qubits unexpectedly have full basis covariance")

    print("\n=== covariant qutrit corner inside two tubes ===")
    covariant_corners = []
    for corner in itertools.combinations(two_qubit_characters, 3):
        corner_covariant, _ = multiset_covariant(corner, dual_matrices)
        if faithful_adjoint(corner) and corner_covariant:
            covariant_corners.append(corner)
    print("faithful covariant rank-three corners     : %d / 4" %
          len(covariant_corners))
    print("corners (equivalently, excluded weights)  : %s" %
          (covariant_corners,))
    path_shift = np.array([1, 1], dtype=int)
    shifted_path_characters = Counter(
        tuple((np.asarray(char) + path_shift) % MOD)
        for char in path_characters
    )
    preferred_corner = ((1, 1), (1, 2), (2, 2))
    corner_matches_path_qutrit = (
        Counter(preferred_corner) == shifted_path_characters
    )
    print("preferred corner = path qutrit + (1,1) : %s" %
          corner_matches_path_qutrit)
    print("preferred corner excludes joint weight   : (2, 1)")
    if len(covariant_corners) != 2 or not corner_matches_path_qutrit:
        raise AssertionError("two-tube M4 lacks the predicted covariant M3 corner")

    print("\n=== canonical qutrit implementation ===")
    intertwiners = []
    intertwiner_residual = 0.0
    for matrix in dual_matrices:
        operator, shift, residual = find_intertwiner(path_characters, matrix)
        if operator is None:
            raise AssertionError("qutrit basis change lacks an intertwiner")
        intertwiners.append(operator)
        intertwiner_residual = max(intertwiner_residual, residual)
    generators = [
        representation(path_characters, (1, 0)),
        representation(path_characters, (0, 1)),
        *intertwiners,
    ]
    commutant_dim = commutant_dimension(generators)
    print("worst projective intertwiner residual     : %.3e" %
          intertwiner_residual)
    print("joint phase/path-permutation commutant dim : %d" % commutant_dim)
    if intertwiner_residual > 1e-10 or commutant_dim != 1:
        raise AssertionError("qutrit does not generate a full protected M3")

    print("\n=== nine-outcome qutrit backreaction ===")
    sic_labels, projectors = hesse_sic()
    effects = tuple(projector / 3.0 for projector in projectors)
    completeness = max_abs(sum(effects) - I3)
    overlaps = [
        float(np.trace(projectors[i] @ projectors[j]).real)
        for i in range(9) for j in range(i + 1, 9)
    ]
    sic_overlap_residual = max(abs(value - 0.25) for value in overlaps)
    sic_covariance = 0.0
    outcome_permutations = []
    for operator in intertwiners:
        mapping = []
        for projector in projectors:
            transformed = operator @ projector @ operator.conj().T
            distances = [max_abs(transformed - target) for target in projectors]
            mapping.append(int(np.argmin(distances)))
            sic_covariance = max(sic_covariance, min(distances))
        outcome_permutations.append(mapping)
        if len(set(mapping)) != 9:
            raise AssertionError("path permutation does not permute SIC outcomes")
    response = np.array([
        [np.trace(effect @ state).real for effect in effects]
        for state in projectors
    ])
    expected = np.full((9, 9), 1.0 / 12.0)
    np.fill_diagonal(expected, 1.0 / 3.0)
    response_residual = max_abs(response - expected)
    total_variation = max(
        0.5 * float(np.sum(np.abs(row - np.ones(9) / 9.0)))
        for row in response
    )
    information = mutual_information(response)
    print("SIC completeness / overlap residual       : %.3e / %.3e" %
          (completeness, sic_overlap_residual))
    print("path-permutation outcome covariance       : %.3e" %
          sic_covariance)
    print("response diagonal/off-diagonal            : %.6f / %.6f" %
          (response[0, 0], response[0, 1]))
    print("total variation / mutual information      : %.6f / %.6f bits" %
          (total_variation, information))
    if max(completeness, sic_overlap_residual, sic_covariance,
           response_residual) > 1e-10:
        raise AssertionError("qutrit backreaction is not positive/covariant")
    if total_variation < 0.1 or information < 0.1:
        raise AssertionError("qutrit outcome weights lack state dependence")

    result = {
        "experiment": "theta Hasse cycle-basis covariance",
        "homology": {
            "incidence_rank": incidence_rank,
            "h1_dimension": h1_dimension,
            "path_automorphisms": len(path_permutations),
            "induced_matrices": [matrix.tolist() for matrix in matrices],
            "dual_holonomy_matrices": [matrix.tolist()
                                         for matrix in dual_matrices],
            "shear_count": non_monomial,
        },
        "memory_classification": {
            "covariant_character_multisets_by_dimension": counts,
            "canonical_path_characters": path_characters,
            "canonical_path_qutrit_adjoint_faithful": path_faithful,
            "two_qubit_implementable_basis_changes": implementable_two_qubit,
            "two_qubit_failed_permutations": [path_permutations[i]
                                               for i in failed_indices],
            "two_tube_covariant_qutrit_corners": covariant_corners,
            "preferred_corner": preferred_corner,
            "preferred_corner_excluded_weight": (2, 1),
            "preferred_corner_matches_path_qutrit_up_to_shift":
                corner_matches_path_qutrit,
            "qutrit_intertwiner_residual": intertwiner_residual,
            "qutrit_commutant_dimension": commutant_dim,
        },
        "qutrit_backreaction": {
            "outcomes": 9,
            "completeness_residual": completeness,
            "sic_overlap_residual": sic_overlap_residual,
            "path_covariance": sic_covariance,
            "aligned_diagonal_probability": response[0, 0],
            "aligned_offdiagonal_probability": response[0, 1],
            "total_variation": total_variation,
            "mutual_information_bits": information,
        },
        "verdict": (
            "Theta-graph path permutations realize genuine H1 basis changes. "
            "Two cycle-tied Fibonacci qubits are faithful in one basis but their "
            "full factorized M4 fails these shears. Exactly two rank-three "
            "coordinate corners are covariant M3 sectors; the preferred one is "
            "obtained by excluding an oppositely signed joint weight and is exactly "
            "the path qutrit up to a global character. Thus two Fibonacci tubes "
            "can supply the minimal basis-covariant qutrit if gluing projects out "
            "one correlated joint weight. The qutrit supports "
            "a positive normalized nine-outcome Hesse-SIC backreaction instrument "
            "covariant under every path permutation."
        ),
    }
    output = HERE / "theta_hasse_basis_change.json"
    output.write_text(json.dumps(result, indent=2), encoding="utf-8")
    print("\nVERDICT")
    print("The theta Hasse network rules out cycle-tied qubits as a basis-independent")
    print("memory.  The minimal covariant memory is M3: a qutrit whose three basis")
    print("states are the causal branches.  Its nine-outcome Hesse instrument gives")
    print("positive, normalized, path-permutation-covariant weights to all H1 states.")
    print("A single Fibonacci tube does not contain M3, but two tubes contain the")
    print("needed M3 corner: correlated gluing must project out one joint weight.")
    print("saved", output)
    print("ALL CHECKS PASSED")


if __name__ == "__main__":
    main()
