"""Fibonacci F/R gluing audit for the theta-network qutrit corner.

The theta Hasse audit selected two rank-three coordinate corners inside the
factorized tube-right M2 x M2 carrier.  This script asks whether categorical
data actually produce such a corner.

Two mechanisms are separated deliberately:

1. the ordinary swap / cup-cap (Jones-Wenzl-like) 3+1 split;
2. a channel pinching built from the spectral idempotents of the derived
   Fibonacci right-R action, transported covariantly by F.

The fourth channel is never thrown away.  The accepted map must be the unital
CP pinching onto M3 + C, with the one-dimensional complement confined and
central.  The qutrit sector is then tested against all theta path-basis changes.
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
    embedded = runpy.run_path(str(HERE / "fusion_defect_embedded.py"))
    tube = runpy.run_path(str(HERE / "fusion_tube_geometric_reconstruction.py"))
    theta = runpy.run_path(str(HERE / "theta_hasse_basis_change.py"))

F = embedded["F_embedded"]
R = embedded["R_embedded"]
W = tube["W"]
W_INVERSE = tube["W_inverse"]
RIGHT = tube["RIGHT"]

MOD = 3
OMEGA = np.exp(2j * np.pi / 3.0)
I2 = np.eye(2, dtype=complex)
I4 = np.eye(4, dtype=complex)
X2 = np.array([[0, 1], [1, 0]], dtype=complex)
TOL = 2e-10


def max_abs(value):
    return float(np.max(np.abs(value)))


def phase_stripped_r():
    root = np.sqrt(np.linalg.det(R))
    candidates = (R / root, R / (-root))
    result = min(candidates, key=lambda matrix: abs(np.angle(matrix[0, 0])))
    if np.angle(result[0, 0]) < 0:
        result = result.conj().T
    return result


def spectral_projector(operator, keep, remove):
    return (operator - remove * np.eye(operator.shape[0])) / (keep - remove)


def matrix_rank(matrix, tolerance=1e-10):
    return int(np.linalg.matrix_rank(matrix, tol=tolerance))


def superoperator(action):
    columns = []
    for row in range(4):
        for col in range(4):
            unit = np.zeros((4, 4), dtype=complex)
            unit[row, col] = 1.0
            columns.append(action(unit).reshape(-1))
    return np.column_stack(columns)


def generated_star_algebra(generators, tolerance=1e-10):
    """Orthonormal Hilbert-Schmidt basis for the generated unital star algebra."""
    basis = []

    def add(candidate):
        vector = np.asarray(candidate, dtype=complex).reshape(-1).copy()
        for old in basis:
            vector -= np.vdot(old.reshape(-1), vector) * old.reshape(-1)
        norm = np.linalg.norm(vector)
        if norm <= tolerance:
            return False
        basis.append((vector / norm).reshape(4, 4))
        return True

    steps = [I4, *generators, *(g.conj().T for g in generators)]
    for step in steps:
        add(step)
    changed = True
    while changed:
        changed = False
        current = tuple(basis)
        for element in current:
            for generator in steps[1:]:
                changed |= add(element @ generator)
                changed |= add(generator @ element)
    return tuple(basis)


def projection_residual(operator, algebra_basis):
    projection = sum(
        np.vdot(element.reshape(-1), operator.reshape(-1)) * element
        for element in algebra_basis
    )
    return float(np.linalg.norm(operator - projection))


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
    rank = matrix_rank(np.column_stack(columns))
    return 16 - rank


def swap_operator():
    result = np.zeros((4, 4), dtype=complex)
    for first, second in itertools.product(range(2), repeat=2):
        old = 2 * first + second
        new = 2 * second + first
        result[new, old] = 1.0
    return result


def holonomy(r_projectors, first, second):
    plus, minus = r_projectors
    r_first = OMEGA ** first * plus + OMEGA ** (-first) * minus
    r_second = OMEGA ** second * plus + OMEGA ** (-second) * minus
    return np.kron(r_first, r_second)


def theta_dual_matrices():
    permutations = tuple(itertools.permutations(range(3)))
    homology = tuple(theta["induced_h1_matrix"](p) for p in permutations)
    dual = tuple(theta["inverse_transpose_2x2"](matrix) for matrix in homology)
    return permutations, homology, dual


def embed_corner_operator(operator, allowed, forbidden):
    result = np.zeros((4, 4), dtype=complex)
    result[np.ix_(allowed, allowed)] = operator
    result[forbidden, forbidden] = 1.0
    return result


def embed_corner_matrix(matrix, allowed):
    result = np.zeros((4, 4), dtype=complex)
    result[np.ix_(allowed, allowed)] = matrix
    return result


def main():
    print("=== derived Fibonacci right-channel idempotents ===")
    r_su = phase_stripped_r()
    eigenvalues = (r_su[0, 0], r_su[1, 1])
    channel_zero = spectral_projector(r_su, eigenvalues[0], eigenvalues[1])
    channel_one = spectral_projector(r_su, eigenvalues[1], eigenvalues[0])
    channel_projectors = (channel_zero, channel_one)
    projector_residual = max(
        max_abs(channel_zero @ channel_zero - channel_zero),
        max_abs(channel_one @ channel_one - channel_one),
        max_abs(channel_zero @ channel_one),
        max_abs(channel_zero + channel_one - I2),
        max_abs(channel_zero - channel_zero.conj().T),
        max_abs(channel_one - channel_one.conj().T),
    )
    # Certify that this R is a right action of an element in the F-derived tube
    # algebra, rather than an operator introduced only in the qubit coordinates.
    coordinates = np.array([
        1.0, 1.0, 1.0,
        r_su[0, 0], r_su[0, 1], r_su[1, 0], r_su[1, 1],
    ], dtype=complex)
    tube_coordinates = W @ coordinates
    right_action = sum(tube_coordinates[i] * RIGHT[i] for i in range(7))
    transformed = W_INVERSE @ right_action @ W
    expected = np.zeros((7, 7), dtype=complex)
    expected[:3, :3] = np.eye(3)
    expected[3:, 3:] = np.kron(I2, r_su.T)
    tube_residual = max_abs(transformed - expected)
    conjugation_residual = max_abs(X2 @ channel_zero @ X2 - channel_one)
    print("phase-stripped R eigenphases / pi   : %.6f / %.6f" %
          (np.angle(eigenvalues[0]) / np.pi,
           np.angle(eigenvalues[1]) / np.pi))
    print("spectral-idempotent residual        : %.3e" % projector_residual)
    print("F-derived tube right-action residual: %.3e" % tube_residual)
    print("channel-conjugation residual        : %.3e" % conjugation_residual)
    if max(projector_residual, tube_residual, conjugation_residual) > TOL:
        raise AssertionError("Fibonacci channel idempotents were not derived exactly")

    print("\n=== theta-selected channel gluing ===")
    # Basis order is (++,+-,-+,--), matching the theta character square.
    q_21 = np.kron(channel_one, channel_zero)
    q_12 = np.kron(channel_zero, channel_one)
    p_21 = I4 - q_21
    p_12 = I4 - q_12
    ranks = (matrix_rank(p_21), matrix_rank(p_12))
    j_two = np.kron(X2, X2)
    j_pair_residual = max_abs(j_two @ p_21 @ j_two - p_12)
    holonomy_commutator = max(
        max_abs(p_21 @ holonomy(channel_projectors, a, b)
                - holonomy(channel_projectors, a, b) @ p_21)
        for a, b in itertools.product(range(MOD), repeat=2)
    )
    # F transports channel projectors to another fusion basis without changing
    # their algebraic relations or the rank-three gluing support.
    f_two = np.kron(F, F)
    transported_p = I4 - np.kron(
        F @ channel_one @ F.conj().T,
        F @ channel_zero @ F.conj().T,
    )
    f_transport_residual = max_abs(f_two @ p_21 @ f_two.conj().T - transported_p)
    print("two conjugate gluing-support ranks  : %d / %d" % ranks)
    print("J exchanges the two corners         : %.3e" % j_pair_residual)
    print("independent-holonomy commutator      : %.3e" % holonomy_commutator)
    print("F-transport covariance               : %.3e" % f_transport_residual)
    if ranks != (3, 3) or max(j_pair_residual, holonomy_commutator,
                              f_transport_residual) > TOL:
        raise AssertionError("channel gluing does not realize the theta corners")

    print("\n=== normalized M3 + C conditional expectation ===")
    def pinching(operator):
        return p_21 @ operator @ p_21 + q_21 @ operator @ q_21

    pinching_super = superoperator(pinching)
    pinching_rank = matrix_rank(pinching_super)
    tp_residual = max_abs(p_21.conj().T @ p_21 + q_21.conj().T @ q_21 - I4)
    unital_residual = max_abs(pinching(I4) - I4)
    idempotence = max_abs(pinching_super @ pinching_super - pinching_super)
    # Q is the identity of the one-dimensional complementary block and hence
    # commutes with every element in the M3 + C range.
    central_residual = 0.0
    for row in range(4):
        for col in range(4):
            unit = np.zeros((4, 4), dtype=complex)
            unit[row, col] = 1.0
            coarse = pinching(unit)
            central_residual = max(
                central_residual,
                max_abs(q_21 @ coarse - coarse @ q_21),
            )
    complement_trace = float(np.trace(q_21).real)
    print("superoperator range rank (M3+C)     : %d" % pinching_rank)
    print("TP / unital / idempotent residual   : %.3e / %.3e / %.3e" %
          (tp_residual, unital_residual, idempotence))
    print("complement central residual / trace : %.3e / %.1f" %
          (central_residual, complement_trace))
    if pinching_rank != 10 or max(tp_residual, unital_residual,
                                 idempotence, central_residual) > TOL:
        raise AssertionError("gluing is not a normalized M3+C expectation")
    if abs(complement_trace - 1.0) > TOL:
        raise AssertionError("complement was silently made null")

    print("\n=== all six theta path-basis changes ===")
    permutations, homology_matrices, dual_matrices = theta_dual_matrices()
    # The preferred support indices (++,+-,--) have precisely these weights.
    allowed = (0, 1, 3)
    forbidden = 2
    corner_characters = ((1, 1), (1, 2), (2, 2))
    worst_intertwiner = 0.0
    pinching_covariance = 0.0
    physical_holonomy_covariance = 0.0
    intertwiners = []
    for dual in dual_matrices:
        u3, shift, residual = theta["find_intertwiner"](
            corner_characters, dual
        )
        if u3 is None:
            raise AssertionError("theta basis change lacks a corner intertwiner")
        u4 = embed_corner_operator(u3, allowed, forbidden)
        intertwiners.append(u4)
        worst_intertwiner = max(worst_intertwiner, residual)
        for row in range(4):
            for col in range(4):
                unit = np.zeros((4, 4), dtype=complex)
                unit[row, col] = 1.0
                pinching_covariance = max(
                    pinching_covariance,
                    max_abs(
                        pinching(u4 @ unit @ u4.conj().T)
                        - u4 @ pinching(unit) @ u4.conj().T
                    ),
                )
        for h in itertools.product(range(MOD), repeat=2):
            source = holonomy(channel_projectors, *h)
            target_h = tuple((dual @ np.asarray(h, dtype=int)) % MOD)
            target = holonomy(channel_projectors, *target_h)
            phase = OMEGA ** (int(np.asarray(shift) @ np.asarray(h)) % MOD)
            physical_holonomy_covariance = max(
                physical_holonomy_covariance,
                max_abs(
                    p_21 @ (u4 @ source @ u4.conj().T - phase * target) @ p_21
                ),
            )
    print("worst qutrit intertwiner residual   : %.3e" % worst_intertwiner)
    print("pinching path covariance             : %.3e" % pinching_covariance)
    print("physical holonomy covariance         : %.3e" %
          physical_holonomy_covariance)
    if max(worst_intertwiner, pinching_covariance,
           physical_holonomy_covariance) > TOL:
        raise AssertionError("M3+C gluing is not theta-basis covariant")

    print("\n=== normalized covariant outcome read ===")
    labels, sic_projectors = theta["hesse_sic"]()
    effects3 = tuple(projector / 3.0 for projector in sic_projectors)
    effects4 = tuple(embed_corner_matrix(effect, allowed) for effect in effects3)
    effects4 = effects4 + (q_21,)
    effect_completeness = max_abs(sum(effects4) - I4)
    effect_covariance = 0.0
    for u4 in intertwiners:
        for effect in effects4[:-1]:
            transformed_effect = u4 @ effect @ u4.conj().T
            effect_covariance = max(
                effect_covariance,
                min(max_abs(transformed_effect - target)
                    for target in effects4[:-1]),
            )
        effect_covariance = max(
            effect_covariance,
            max_abs(u4 @ q_21 @ u4.conj().T - q_21),
        )
    print("nine-qutrit + central outcome sum    : %.3e" % effect_completeness)
    print("ten-outcome path covariance          : %.3e" % effect_covariance)
    if max(effect_completeness, effect_covariance) > TOL:
        raise AssertionError("glued outcome read is not normalized/covariant")

    print("\n=== Jones-Wenzl / swap falsifying control ===")
    swap = swap_operator()
    antisymmetric = np.array([0.0, 1.0, -1.0, 0.0], dtype=complex) / np.sqrt(2.0)
    cup = np.array([1.0, 0.0, 0.0, 1.0], dtype=complex) / np.sqrt(2.0)
    p_swap = I4 - np.outer(antisymmetric, antisymmetric.conj())
    p_cup = I4 - np.outer(cup, cup.conj())
    jw_holonomy_defect = max(
        max_abs(candidate @ holonomy(channel_projectors, a, b)
                - holonomy(channel_projectors, a, b) @ candidate)
        for candidate in (p_swap, p_cup)
        for a, b in itertools.product(range(MOD), repeat=2)
    )
    jw_corner_distance = min(
        np.linalg.norm(candidate - target)
        for candidate in (p_swap, p_cup)
        for target in (p_21, p_12)
    )
    complement_schmidt_ranks = (
        matrix_rank(antisymmetric.reshape(2, 2)),
        matrix_rank(cup.reshape(2, 2)),
        matrix_rank(np.array([0.0, 0.0, 1.0, 0.0]).reshape(2, 2)),
    )

    collective_generators = (np.kron(F, F), np.kron(r_su, r_su))
    collective_algebra = generated_star_algebra(collective_generators)
    collective_commutant = commutant_dimension(collective_generators)
    collective_jw_residual = projection_residual(p_swap, collective_algebra)
    collective_corner_residual = min(
        projection_residual(p_21, collective_algebra),
        projection_residual(p_12, collective_algebra),
    )
    local_generators = (
        np.kron(F, I2), np.kron(r_su, I2),
        np.kron(I2, F), np.kron(I2, r_su),
    )
    local_algebra = generated_star_algebra(local_generators)
    local_corner_residual = projection_residual(p_21, local_algebra)
    print("JW/swap independent-holonomy defect : %.6f" % jw_holonomy_defect)
    print("nearest theta-corner distance        : %.6f" % jw_corner_distance)
    print("complement Schmidt ranks swap/cup/theta: %s" %
          (complement_schmidt_ranks,))
    print("collective F/R algebra / commutant dims: %d / %d" %
          (len(collective_algebra), collective_commutant))
    print("collective JW / theta residual       : %.3e / %.6f" %
          (collective_jw_residual, collective_corner_residual))
    print("local two-tube algebra / corner residual: %d / %.3e" %
          (len(local_algebra), local_corner_residual))
    if jw_holonomy_defect < 0.1 or jw_corner_distance < 0.1:
        raise AssertionError("JW control accidentally realizes the theta corner")
    if complement_schmidt_ranks != (2, 2, 1):
        raise AssertionError("JW-vs-coordinate Schmidt obstruction disappeared")
    if len(collective_algebra) != 10 or collective_commutant != 2:
        raise AssertionError("collective F/R algebra lacks the expected 3+1 split")
    if collective_jw_residual > TOL or collective_corner_residual < 0.1:
        raise AssertionError("collective F/R unexpectedly selects the theta corner")
    if len(local_algebra) != 16 or local_corner_residual > TOL:
        raise AssertionError("two derived tube factors do not contain the corner")

    result = {
        "experiment": "Fibonacci F/R gluing for theta-network memory",
        "derived_channels": {
            "r_eigenphases_over_pi": [float(np.angle(x) / np.pi)
                                       for x in eigenvalues],
            "spectral_idempotent_residual": projector_residual,
            "tube_right_action_residual": tube_residual,
            "f_transport_residual": f_transport_residual,
        },
        "gluing": {
            "support_rank": 3,
            "conjugate_support_rank": 3,
            "j_pair_residual": j_pair_residual,
            "holonomy_commutator": holonomy_commutator,
            "pinching_range_rank": pinching_rank,
            "tp_residual": tp_residual,
            "unital_residual": unital_residual,
            "idempotence_residual": idempotence,
            "complement_fate": "one-dimensional confined central sector",
            "complement_trace": complement_trace,
        },
        "theta_covariance": {
            "path_changes": len(permutations),
            "intertwiner_residual": worst_intertwiner,
            "pinching_covariance_residual": pinching_covariance,
            "holonomy_covariance_residual": physical_holonomy_covariance,
            "outcome_completeness_residual": effect_completeness,
            "outcome_covariance_residual": effect_covariance,
        },
        "controls": {
            "jw_holonomy_defect": jw_holonomy_defect,
            "jw_nearest_corner_distance": jw_corner_distance,
            "complement_schmidt_ranks_swap_cup_theta":
                complement_schmidt_ranks,
            "collective_fr_algebra_dimension": len(collective_algebra),
            "collective_fr_commutant_dimension": collective_commutant,
            "collective_fr_theta_corner_residual": collective_corner_residual,
            "local_two_tube_algebra_dimension": len(local_algebra),
            "local_two_tube_corner_residual": local_corner_residual,
        },
        "verdict": (
            "The ordinary Jones-Wenzl/swap 3+1 split is not the theta qutrit: "
            "its entangled complementary channel fails independent Z3^2 "
            "holonomy covariance. The correct combined gluing uses the spectral "
            "channel idempotents of the F-derived Fibonacci right-R action. "
            "Theta covariance selects exclusion of one mixed channel, up to its "
            "J-conjugate. Pinching by that projector is a normalized CP "
            "conditional expectation onto M3+C; the fourth state is confined and "
            "central rather than discarded. F/R alone supplies the channel "
            "projectors but does not select which mixed channel: that selection "
            "comes from the incidence-holonomy/path-covariance structure."
        ),
    }
    output = HERE / "fibonacci_fr_theta_gluing.json"
    output.write_text(json.dumps(result, indent=2), encoding="utf-8")

    print("\nVERDICT")
    print("The naive Jones-Wenzl/swap qutrit is rejected: its complementary state is")
    print("entangled and it fails independent-cycle holonomy covariance.  The passing")
    print("gluing is instead the R-channel pinching selected jointly by Fibonacci")
    print("channel structure and theta path covariance.  Its range is M3 + C, with the")
    print("fourth state retained as a confined central sector; the two choices form a")
    print("J-conjugate pair.  F transports the construction between fusion bases.")
    print("saved", output)
    print("ALL CHECKS PASSED")


if __name__ == "__main__":
    main()
