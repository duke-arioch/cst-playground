"""Two overlapping theta cells inside the K2,4 Hasse network.

Four parallel length-two causal paths have H1(Z3)=Z3^3.  The theta charts on
paths (0,1,2) and (1,2,3) share one holonomy coordinate.  This audit compares
an independent/sequential local-instrument ansatz with the global phase-frame
instrument on the minimal four-branch M4 memory.
"""

from __future__ import annotations

import contextlib
import io
import itertools
import json
import runpy
from pathlib import Path

import numpy as np


HERE = Path(__file__).resolve().parent
with contextlib.redirect_stdout(io.StringIO()):
    collective = runpy.run_path(str(HERE / "collective_qutrit_backreaction.py"))

MOD = 3
OMEGA = np.exp(2j * np.pi / 3.0)
I3 = np.eye(3, dtype=complex)
I4 = np.eye(4, dtype=complex)
TOL = 8e-10

# Edge order: bottom-to-middle e0..e3, then middle-to-top f0..f3.
INCIDENCE = np.array([
    [1, 1, 1, 1, 0, 0, 0, 0],
    [1, 0, 0, 0, 1, 0, 0, 0],
    [0, 1, 0, 0, 0, 1, 0, 0],
    [0, 0, 1, 0, 0, 0, 1, 0],
    [0, 0, 0, 1, 0, 0, 0, 1],
    [0, 0, 0, 0, 1, 1, 1, 1],
], dtype=int)


def cycle(first, second):
    result = np.zeros(8, dtype=int)
    result[first] = 1
    result[4 + first] = -1
    result[second] = -1
    result[4 + second] = 1
    return result % MOD


CYCLES = np.column_stack((cycle(0, 1), cycle(1, 2), cycle(2, 3)))
PATH_CHARACTERS = (
    (1, 1, 1),
    (0, 1, 1),
    (0, 0, 1),
    (0, 0, 0),
)


def max_abs(value):
    return float(np.max(np.abs(value)))


def mod_rank(matrix, modulus=MOD):
    a = np.asarray(matrix, dtype=int).copy() % modulus
    rows, cols = a.shape
    rank = 0
    for col in range(cols):
        pivot = next((row for row in range(rank, rows) if a[row, col]), None)
        if pivot is None:
            continue
        a[[rank, pivot]] = a[[pivot, rank]]
        a[rank] = a[rank] * pow(int(a[rank, col]), -1, modulus) % modulus
        for row in range(rows):
            if row != rank and a[row, col]:
                a[row] = (a[row] - a[row, col] * a[rank]) % modulus
        rank += 1
    return rank


def mod_inverse(matrix, modulus=MOD):
    matrix = np.asarray(matrix, dtype=int) % modulus
    n = matrix.shape[0]
    augmented = np.concatenate((matrix.copy(), np.eye(n, dtype=int)), axis=1)
    for col in range(n):
        pivot = next(row for row in range(col, n) if augmented[row, col])
        augmented[[col, pivot]] = augmented[[pivot, col]]
        augmented[col] = (augmented[col]
                          * pow(int(augmented[col, col]), -1, modulus)) % modulus
        for row in range(n):
            if row != col and augmented[row, col]:
                augmented[row] = (augmented[row]
                                  - augmented[row, col] * augmented[col]) % modulus
    return augmented[:, n:] % modulus


def path_edge_permutation(permutation):
    operator = np.zeros((8, 8), dtype=int)
    for old, new in enumerate(permutation):
        operator[new, old] = 1
        operator[4 + new, 4 + old] = 1
    return operator


def cycle_coordinates(vector):
    vector = np.asarray(vector, dtype=int) % MOD
    for coordinates in itertools.product(range(MOD), repeat=3):
        if np.array_equal((CYCLES @ np.asarray(coordinates)) % MOD, vector):
            return np.asarray(coordinates, dtype=int)
    raise ValueError("not in cycle space")


def induced_h1(permutation):
    action = path_edge_permutation(permutation)
    return np.column_stack([
        cycle_coordinates(action @ CYCLES[:, column])
        for column in range(3)
    ]) % MOD


def branch_permutation(permutation):
    operator = np.zeros((4, 4), dtype=complex)
    for old, new in enumerate(permutation):
        operator[new, old] = 1.0
    return operator


def commutant_dimension(generators):
    columns = []
    for row in range(4):
        for col in range(4):
            unit = np.zeros((4, 4), dtype=complex)
            unit[row, col] = 1.0
            columns.append(np.concatenate([
                (unit @ generator - generator @ unit).reshape(-1)
                for generator in generators
            ]))
    rank = int(np.linalg.matrix_rank(np.column_stack(columns), tol=1e-10))
    return 16 - rank


def representation(h):
    return np.diag([
        OMEGA ** (int(np.asarray(char) @ np.asarray(h)) % MOD)
        for char in PATH_CHARACTERS
    ])


def projective_intertwiner_residual(operator, dual):
    best = np.inf
    best_shift = None
    for shift in itertools.product(range(MOD), repeat=3):
        residual = 0.0
        for h in itertools.product(range(MOD), repeat=3):
            phase = OMEGA ** (int(np.asarray(shift) @ np.asarray(h)) % MOD)
            residual = max(
                residual,
                max_abs(operator @ representation(h) @ operator.conj().T
                        - phase * representation((dual @ np.asarray(h)) % MOD)),
            )
        if residual < best:
            best, best_shift = residual, shift
    return best, best_shift


def global_endpoint_effects():
    fiducial = np.ones(4, dtype=complex) / 2.0
    labels = tuple(itertools.product(range(MOD), repeat=3))
    projectors = []
    for h in labels:
        state = representation(h) @ fiducial
        projectors.append(np.outer(state, state.conj()))
    effects = tuple((4.0 / 27.0) * projector for projector in projectors)
    return labels, tuple(projectors), effects


def global_family(lam, endpoint):
    return tuple((1.0 - lam) * I4 / 27.0 + lam * effect
                 for effect in endpoint)


def local_canonical_endpoint():
    characters = ((1, 1), (0, 1), (0, 0))
    fiducial = np.ones(3, dtype=complex) / np.sqrt(3.0)
    labels = tuple(itertools.product(range(MOD), repeat=2))
    effects = []
    for h in labels:
        diagonal = np.diag([
            OMEGA ** (int(np.asarray(char) @ np.asarray(h)) % MOD)
            for char in characters
        ])
        state = diagonal @ fiducial
        effects.append(np.outer(state, state.conj()) / 3.0)
    return labels, tuple(effects)


def local_family(lam, endpoint):
    return tuple((1.0 - lam) * I3 / 9.0 + lam * effect
                 for effect in endpoint)


def set_distance(first, second):
    worst = 0.0
    mapping = []
    for item in first:
        distances = [max_abs(item - target) for target in second]
        mapping.append(int(np.argmin(distances)))
        worst = max(worst, min(distances))
    return worst, len(set(mapping)) == len(first)


def positive_sqrt(operator):
    values, vectors = np.linalg.eigh(operator)
    return ((vectors * np.sqrt(np.maximum(values, 0.0))) @ vectors.conj().T)


def super_from_kraus(kraus, dimension):
    columns = []
    for row in range(dimension):
        for col in range(dimension):
            unit = np.zeros((dimension, dimension), dtype=complex)
            unit[row, col] = 1.0
            output = sum(k @ unit @ k.conj().T for k in kraus)
            columns.append(output.reshape(-1))
    return np.column_stack(columns)


def local_full_kraus(effects, paths):
    complement = next(index for index in range(4) if index not in paths)
    result = []
    for effect in effects:
        operator = np.zeros((4, 4), dtype=complex)
        operator[np.ix_(paths, paths)] = positive_sqrt(effect)
        operator[complement, complement] = 1.0 / 3.0
        result.append(operator)
    return tuple(result)


def negativity(kraus, dimension):
    bell = np.zeros(dimension * dimension, dtype=complex)
    for index in range(dimension):
        bell[dimension * index + index] = 1.0 / np.sqrt(dimension)
    density = np.outer(bell, bell.conj())
    output = np.zeros_like(density)
    identity = np.eye(dimension)
    for operator in kraus:
        full = np.kron(operator, identity)
        output += full @ density @ full.conj().T
    partial = output.reshape(dimension, dimension, dimension, dimension)
    partial = partial.transpose(0, 3, 2, 1).reshape(dimension ** 2, dimension ** 2)
    values = np.linalg.eigvalsh(partial)
    return float(-np.sum(values[values < 0.0]))


def main():
    print("=== K2,4 homology and global branch memory ===")
    incidence_rank = mod_rank(INCIDENCE)
    h1_dimension = INCIDENCE.shape[1] - incidence_rank
    kernel_residual = max_abs((INCIDENCE @ CYCLES) % MOD)
    permutations = tuple(itertools.permutations(range(4)))
    homology = tuple(induced_h1(p) for p in permutations)
    dual = tuple(mod_inverse(matrix).T % MOD for matrix in homology)
    unique = len({tuple(matrix.reshape(-1)) for matrix in homology})
    intertwiner_residual = 0.0
    shifts = []
    branch_operators = []
    for permutation, matrix in zip(permutations, dual):
        operator = branch_permutation(permutation)
        residual, shift = projective_intertwiner_residual(operator, matrix)
        intertwiner_residual = max(intertwiner_residual, residual)
        shifts.append(shift)
        branch_operators.append(operator)
    character_rank = mod_rank(np.asarray(PATH_CHARACTERS[1:])
                              - np.asarray(PATH_CHARACTERS[0]))
    protected_commutant = commutant_dimension([
        representation((1, 0, 0)),
        representation((0, 1, 0)),
        representation((0, 0, 1)),
        *branch_operators,
    ])
    print("incidence rank / H1 dimension       : %d / %d" %
          (incidence_rank, h1_dimension))
    print("cycle-kernel residual               : %.3e" % kernel_residual)
    print("S4 automorphisms / induced matrices : %d / %d" %
          (len(permutations), unique))
    print("M4 character-difference rank        : %d" % character_rank)
    print("phase + S4 commutant dimension      : %d" % protected_commutant)
    print("worst projective intertwiner residual: %.3e" %
          intertwiner_residual)
    if (incidence_rank, h1_dimension, unique, character_rank,
            protected_commutant) != (5, 3, 24, 3, 1):
        raise AssertionError("K2,4 does not have the predicted minimal M4 memory")
    if max(kernel_residual, intertwiner_residual) > TOL:
        raise AssertionError("global branch memory is not S4 covariant")

    print("\n=== global 27-outcome phase frame ===")
    global_labels, global_states, global_endpoint = global_endpoint_effects()
    completeness = max_abs(sum(global_endpoint) - I4)
    endpoint_span = int(np.linalg.matrix_rank(
        np.column_stack([effect.reshape(-1) for effect in global_endpoint]),
        tol=1e-10,
    ))
    endpoint_covariance = 0.0
    endpoint_bijection = True
    for operator in branch_operators:
        transformed = tuple(operator @ effect @ operator.conj().T
                            for effect in global_endpoint)
        residual, bijection = set_distance(transformed, global_endpoint)
        endpoint_covariance = max(endpoint_covariance, residual)
        endpoint_bijection &= bijection
    print("completeness / operator-span rank   : %.3e / %d" %
          (completeness, endpoint_span))
    print("S4 outcome covariance               : %.3e" % endpoint_covariance)
    if max(completeness, endpoint_covariance) > TOL or not endpoint_bijection:
        raise AssertionError("global phase frame is not normalized/S4 covariant")
    if endpoint_span != 13:
        raise AssertionError("global phase frame has unexpected observable span")

    print("\n=== exact overlapping-theta marginals ===")
    local_labels, canonical_local = local_canonical_endpoint()
    derived_local, _states, _intertwiners, _residual, _p = collective["frame_data"]()
    derived_distance, derived_bijection = set_distance(canonical_local, derived_local)
    print("canonical-vs-derived local frame     : %.3e" % derived_distance)
    if derived_distance > TOL or not derived_bijection:
        raise AssertionError("global construction is not anchored to derived qutrit frame")

    marginal_residual = 0.0
    for lam in (0.0, 0.25, 0.5, 0.75, 1.0):
        global_effects = global_family(lam, global_endpoint)
        local_effects = local_family(lam, canonical_local)
        for a, b in local_labels:
            summed_a = sum(
                global_effects[global_labels.index((a, b, c))]
                for c in range(MOD)
            )
            marginal_a = summed_a[np.ix_((0, 1, 2), (0, 1, 2))]
            marginal_residual = max(
                marginal_residual,
                max_abs(marginal_a - local_effects[local_labels.index((a, b))]),
            )
            summed_b = sum(
                global_effects[global_labels.index((c, a, b))]
                for c in range(MOD)
            )
            marginal_b = summed_b[np.ix_((1, 2, 3), (1, 2, 3))]
            marginal_residual = max(
                marginal_residual,
                max_abs(marginal_b - local_effects[local_labels.index((a, b))]),
            )
    compatible_pairs = {
        ((h0, h1), (h1, h2))
        for h0, h1, h2 in global_labels
    }
    print("all-lambda marginal residual        : %.3e" % marginal_residual)
    print("compatible local outcome pairs      : %d / 81" % len(compatible_pairs))
    if marginal_residual > TOL or len(compatible_pairs) != 27:
        raise AssertionError("global frame does not sew the theta marginals")

    print("\n=== sequential-local ansatz control ===")
    print(" lambda  channel-order defect  worst Kraus-order defect")
    local_rows = []
    for lam in (0.0, 0.25, 0.5, 0.75, 1.0):
        local_effects = local_family(lam, canonical_local)
        kraus_a = local_full_kraus(local_effects, (0, 1, 2))
        kraus_b = local_full_kraus(local_effects, (1, 2, 3))
        super_a = super_from_kraus(kraus_a, 4)
        super_b = super_from_kraus(kraus_b, 4)
        channel_defect = float(np.linalg.norm(super_a @ super_b - super_b @ super_a))
        kraus_defect = max(
            max_abs(first @ second - second @ first)
            for first in kraus_a for second in kraus_b
        )
        local_rows.append({
            "lambda": lam,
            "channel_order_defect": channel_defect,
            "worst_kraus_order_defect": kraus_defect,
        })
        print("  %.2f       %.6e          %.6e" %
              (lam, channel_defect, kraus_defect))

    print("\n=== global collective quantum window ===")
    print(" lambda  negativity  S4 covariance")
    global_rows = []
    for lam in (0.0, 0.25, 0.5, 0.75, 1.0):
        effects = global_family(lam, global_endpoint)
        kraus = tuple(positive_sqrt(effect) for effect in effects)
        tp_residual = max_abs(sum(k.conj().T @ k for k in kraus) - I4)
        covariance = 0.0
        for operator in branch_operators:
            transformed = tuple(operator @ effect @ operator.conj().T
                                for effect in effects)
            residual, bijection = set_distance(transformed, effects)
            covariance = max(covariance, residual)
            if not bijection and lam > 1e-12:
                raise AssertionError("global family loses outcome permutation")
        value = negativity(kraus, 4)
        global_rows.append({
            "lambda": lam,
            "tp_residual": tp_residual,
            "s4_covariance_residual": covariance,
            "bell_negativity": value,
        })
        print("  %.2f     %.6f     %.3e" % (lam, value, covariance))
        if max(tp_residual, covariance) > TOL:
            raise AssertionError("global collective family is not CPTP/S4 covariant")
    if min(row["bell_negativity"] for row in global_rows[1:-1]) <= 1e-6:
        raise AssertionError("global family lacks an interior quantum window")
    if global_rows[-1]["bell_negativity"] > 1e-6:
        raise AssertionError("rank-one global endpoint is not entanglement-breaking")

    result = {
        "experiment": "overlapping theta sewing on K2,4",
        "homology": {
            "incidence_rank": incidence_rank,
            "h1_dimension": h1_dimension,
            "s4_basis_changes": unique,
            "minimal_branch_memory_dimension": 4,
            "protected_commutant_dimension": protected_commutant,
            "intertwiner_residual": intertwiner_residual,
        },
        "global_frame": {
            "outcomes": len(global_labels),
            "operator_span_rank": endpoint_span,
            "completeness_residual": completeness,
            "s4_covariance_residual": endpoint_covariance,
            "local_marginal_residual": marginal_residual,
        },
        "sewing": {
            "possible_independent_local_pairs": 81,
            "compatible_shared_holonomy_pairs": len(compatible_pairs),
            "constraint": "right coordinate of first theta equals left coordinate of second",
        },
        "sequential_local_control": local_rows,
        "global_collective_family": global_rows,
        "verdict": (
            "K2,4 has rank-three homology and forces a minimal four-branch M4 "
            "memory.  A global 27-outcome Z3^3 phase frame is exactly S4 "
            "covariant and has the two overlapping qutrit three-MUB families as "
            "marginals for every lambda.  Sewing correlates their labels through "
            "the shared holonomy, retaining only 27 of 81 local outcome pairs. "
            "Thus the correct construction is one global collective instrument, "
            "not two independent local measurements.  Larger-network sewing "
            "does not select lambda; it selects the correlation/colimit rule and "
            "raises the protected branch memory from M3 to M4."
        ),
    }
    output = HERE / "overlapping_theta_global_sewing.json"
    output.write_text(json.dumps(result, indent=2), encoding="utf-8")

    print("\nVERDICT")
    print("Overlapping theta sewing does not fix lambda.  It fixes something more")
    print("structural: the two local nine-outcome reads are correlated marginals of one")
    print("27-outcome Z3^3 phase frame, with only shared-holonomy-compatible pairs.")
    print("The minimal protected memory grows from the local M3 to a global branch M4;")
    print("the collective family remains S4 covariant and quantum for 0<lambda<1.")
    print("saved", output)
    print("ALL CHECKS PASSED")


if __name__ == "__main__":
    main()
