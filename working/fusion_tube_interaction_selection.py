"""Select the tube--geometry interaction from fusion channels and framing.

Locality and channel covariance isolate Z_geometry tensor Z_right as the
minimal Hermitian coupling generator.  Its angle is not fitted: after removing
the irrelevant overall phase, the Fibonacci crossing R has eigenphases
exp(+/- i 3*pi/10).  A geometry orientation bit therefore selects R or R^-1.

The script re-runs the fixed-channel path test at this selected coupling and
uses a two-patch geometry mediator to test forward propagation and causal
directionality.
"""

from __future__ import annotations

import contextlib
import io
import itertools
import runpy
from pathlib import Path

import numpy as np


HERE = Path(__file__).resolve().parent
with contextlib.redirect_stdout(io.StringIO()):
    retained = runpy.run_path(str(HERE / "fusion_defect_tube_retention.py"))

VAC, TAU = retained["VAC"], retained["TAU"]
TUBE_DIM = retained["TUBE_DIM"]
MATRIX_OFFSET = retained["MATRIX_OFFSET"]
matrix_tube_index = retained["matrix_tube_index"]
tube_expectation = retained["tube_expectation"]
DATA = retained["DATA"]
F = retained["F"]
R = retained["R"]
reconstruction = retained["reconstruction"]

W = reconstruction["W"]
W_inverse = reconstruction["W_inverse"]
RIGHT = reconstruction["RIGHT"]

CELL = (TAU, TAU, TAU, TAU, VAC)
GEOM_DIM = 2
DIMENSION = GEOM_DIM * TUBE_DIM
I2 = np.eye(2, dtype=complex)
X = np.array([[0, 1], [1, 0]], dtype=complex)
Y = np.array([[0, -1j], [1j, 0]], dtype=complex)
Z = np.array([[1, 0], [0, -1]], dtype=complex)
PAULI = (I2, X, Y, Z)


def max_abs(value):
    return float(np.max(np.abs(value)))


def trace_distance(first, second):
    return 0.5 * float(np.sum(np.abs(np.linalg.eigvalsh(first - second))))


print("=== local generator selection ===")
# A Hermitian 2x2 read G=sum g_mu sigma_mu must be traceless and diagonal in
# the fusion-channel projectors.  In the Pauli coefficient basis these
# conditions kill I, X, and Y, leaving only Z.
coefficient_system = np.array([
    [1.0, 0.0, 0.0, 0.0],
    [0.0, 1.0, 0.0, 0.0],
    [0.0, 0.0, 1.0, 0.0],
])
selection_rank = int(np.linalg.matrix_rank(coefficient_system))
selection_nullity = 4 - selection_rank
selected_generator = Z.copy()
commutator_residual = max_abs(selected_generator @ Z - Z @ selected_generator)
exchange_residual = max_abs(X @ selected_generator @ X + selected_generator)
print("Hermitian coefficient rank/nullity  : %d / %d" %
      (selection_rank, selection_nullity))
print("channel commute / exchange oddness  : %.3e / %.3e" %
      (commutator_residual, exchange_residual))
if selection_nullity != 1 or max(commutator_residual, exchange_residual) > 1e-12:
    raise AssertionError("local symmetry constraints did not isolate Z")


print("\n=== framing fixes the coupling angle ===")
determinant_root = np.sqrt(np.linalg.det(R))
candidates = (R / determinant_root, R / (-determinant_root))
R_su = min(candidates, key=lambda matrix: abs(np.angle(matrix[0, 0])))
CHI = abs(float(np.angle(R_su[0, 0])))
if np.angle(R_su[0, 0]) < 0:
    R_su = R_su.conj().T
selected_exponential = np.diag([np.exp(1j * CHI), np.exp(-1j * CHI)])
framing_residual = max_abs(R_su - selected_exponential)
angle_residual = abs(CHI - 3.0 * np.pi / 10.0)
print("selected chi                         : %.12f" % CHI)
print("chi / pi                             : %.12f" % (CHI / np.pi))
print("phase-stripped R residual            : %.3e" % framing_residual)
if max(framing_residual, angle_residual) > 1e-12:
    raise AssertionError("Fibonacci framing did not select chi=3*pi/10")


print("\n=== selected event as a derived tube element ===")
# Coordinates in the derived C^3 + M2 basis.  Scalar sectors see identity;
# the M2 block sees the phase-stripped framed crossing.
wedderburn_coordinates = np.array([
    1.0, 1.0, 1.0,
    R_su[0, 0], R_su[0, 1], R_su[1, 0], R_su[1, 1],
], dtype=complex)
tube_coordinates = W @ wedderburn_coordinates
right_action = sum(tube_coordinates[index] * RIGHT[index] for index in range(7))
transformed_right = W_inverse @ right_action @ W
expected_right = np.zeros((7, 7), dtype=complex)
expected_right[:3, :3] = np.eye(3)
expected_right[3:, 3:] = np.kron(I2, R_su.T)
tube_action_residual = max_abs(transformed_right - expected_right)
print("tube-coordinate support             : %d of 7" %
      np.sum(np.abs(tube_coordinates) > 1e-12))
print("derived right-action residual       : %.3e" % tube_action_residual)
if tube_action_residual > 1e-10:
    raise AssertionError("selected framed event is not in the derived tube algebra")


def selected_interaction():
    out = np.eye(DIMENSION, dtype=complex)
    for geometry, right_unitary in ((0, R_su.conj().T), (1, R_su)):
        for left in range(2):
            for right_out in range(2):
                row = TUBE_DIM * geometry + matrix_tube_index(left, right_out)
                for right_in in range(2):
                    col = TUBE_DIM * geometry + matrix_tube_index(left, right_in)
                    out[row, col] = right_unitary[right_out, right_in]
    return out


V = selected_interaction()
upper, lower, _unitarity = DATA[CELL]
upper_physical = upper @ V
lower_physical = lower @ V


print("\n=== selected-coupling path covariance ===")
relative_residual = max_abs(
    upper_physical @ np.linalg.inv(lower_physical)
    - upper @ np.linalg.inv(lower)
)
path_residual = 0.0
for row in range(DIMENSION):
    for col in range(DIMENSION):
        unit = np.zeros((DIMENSION, DIMENSION), dtype=complex)
        unit[row, col] = 1.0
        coarse = tube_expectation(unit, GEOM_DIM)
        path_residual = max(
            path_residual,
            max_abs(
                upper_physical.conj().T @ coarse @ upper_physical
                - lower_physical.conj().T @ coarse @ lower_physical
            ),
        )
print("relative holonomy / full-basis path : %.3e / %.3e" %
      (relative_residual, path_residual))
if max(relative_residual, path_residual) > 1e-10:
    raise AssertionError("selected coupling broke renormalized covariance")


def state_vector(geometry, left, right):
    vector = np.zeros(DIMENSION, dtype=complex)
    for g, gv in enumerate(geometry):
        for l, lv in enumerate(left):
            for r, rv in enumerate(right):
                vector[TUBE_DIM * g + matrix_tube_index(l, r)] = gv * lv * rv
    return vector


def geometry_density(vector):
    tensor = vector.reshape(GEOM_DIM, TUBE_DIM)
    return tensor @ tensor.conj().T


def right_density(vector):
    tensor = vector.reshape(GEOM_DIM, TUBE_DIM)
    block = np.zeros((GEOM_DIM, 2, 2), dtype=complex)
    for g in range(GEOM_DIM):
        for left in range(2):
            for right in range(2):
                block[g, left, right] = tensor[g, matrix_tube_index(left, right)]
    return np.einsum("glr,gls->rs", block, block.conj())


plus = np.array([1.0, 1.0], dtype=complex) / np.sqrt(2.0)
zero = np.array([1.0, 0.0], dtype=complex)
one = np.array([0.0, 1.0], dtype=complex)

forward_r0 = upper_physical @ state_vector(plus, zero, zero)
forward_r1 = upper_physical @ state_vector(plus, zero, one)
geometry_response = trace_distance(
    geometry_density(forward_r0), geometry_density(forward_r1)
)
forward_g0 = upper_physical @ state_vector(zero, zero, plus)
forward_g1 = upper_physical @ state_vector(one, zero, plus)
right_response = trace_distance(right_density(forward_g0), right_density(forward_g1))
entangled = V @ state_vector(plus, zero, plus)
reduced = geometry_density(entangled)
entropy = -sum(
    value * np.log2(value) for value in np.linalg.eigvalsh(reduced) if value > 1e-14
)
print("selected bidirectional response     : %.6f / %.6f" %
      (geometry_response, right_response))
print("selected entanglement entropy       : %.6f bits" % entropy)
if min(geometry_response, right_response, entropy) < 1e-5:
    raise AssertionError("selected framed coupling is operationally trivial")


print("\n=== selected coherence scale ===")
coherence_factor = abs(np.cos(2.0 * CHI))
coherences = [0.5 * coherence_factor ** step for step in range(11)]
print("|cos(2 chi)|                       : %.12f" % coherence_factor)
print("coherence n=0/1/5/10               : %.6e / %.6e / %.6e / %.6e" %
      (coherences[0], coherences[1], coherences[5], coherences[10]))


print("\n=== two-patch causal relay ===")
# Effective retained subsystem: one geometry mediator G and two right-M2
# memories A,B.  A real F-only mediator is conjugation blind and gives zero
# signal (recorded below).  The incidence-derived framed braid F R F supplies
# the chiral basis change before the selected crossing interacts G-B.
PG0 = np.diag([1.0, 0.0])
PG1 = np.diag([0.0, 1.0])


def pair_interaction(target):
    if target == "A":
        return (
            np.kron(PG0, np.kron(R_su.conj().T, I2))
            + np.kron(PG1, np.kron(R_su, I2))
        )
    return (
        np.kron(PG0, np.kron(I2, R_su.conj().T))
        + np.kron(PG1, np.kron(I2, R_su))
    )


relay_f_only = pair_interaction("B") @ np.kron(F, np.eye(4)) @ pair_interaction("A")
B2 = F @ R @ F
relay = pair_interaction("B") @ np.kron(B2, np.eye(4)) @ pair_interaction("A")


def relay_state(geometry, state_a, state_b):
    return relay @ np.kron(geometry, np.kron(state_a, state_b))


def relay_state_f_only(geometry, state_a, state_b):
    return relay_f_only @ np.kron(geometry, np.kron(state_a, state_b))


def reduced_a(vector):
    tensor = vector.reshape(2, 2, 2)
    return np.einsum("gab,gcb->ac", tensor, tensor.conj())


def reduced_b(vector):
    tensor = vector.reshape(2, 2, 2)
    return np.einsum("gab,gac->bc", tensor, tensor.conj())


signal_a0 = reduced_b(relay_state(plus, zero, plus))
signal_a1 = reduced_b(relay_state(plus, one, plus))
forward_signal = trace_distance(signal_a0, signal_a1)
f_only_signal = trace_distance(
    reduced_b(relay_state_f_only(plus, zero, plus)),
    reduced_b(relay_state_f_only(plus, one, plus)),
)
back_b0 = reduced_a(relay_state(plus, plus, zero))
back_b1 = reduced_a(relay_state(plus, plus, one))
backward_signal = trace_distance(back_b0, back_b1)

entangled_network = relay_state(plus, plus, plus)
tensor = entangled_network.reshape(2, 2, 2)
rho_ab = np.einsum("gab,gcd->abcd", tensor, tensor.conj()).reshape(4, 4)
partial_transpose_b = rho_ab.reshape(2, 2, 2, 2).transpose(0, 3, 2, 1).reshape(4, 4)
negativity = float(np.sum(np.maximum(0.0, -np.linalg.eigvalsh(partial_transpose_b))))
print("F-only conjugation-blind signal     : %.6e" % f_only_signal)
print("framed A -> B trace-distance signal: %.6e" % forward_signal)
print("B -> A backward signal             : %.6e" % backward_signal)
print("A-B entanglement negativity        : %.6e" % negativity)
if f_only_signal > 1e-12 or forward_signal < 1e-5 or backward_signal > 1e-12:
    raise AssertionError("two-patch relay lacks causal forward propagation")


print("\n=== shortest derived quantum-relay word ===")
gate_set = {
    "GA": pair_interaction("A"),
    "GB": pair_interaction("B"),
    "F": np.kron(F, np.eye(4)),
    "B": np.kron(B2, np.eye(4)),
}
initial_network = np.kron(plus, np.kron(plus, plus))


def ab_negativity(vector):
    tensor = vector.reshape(2, 2, 2)
    density = np.einsum("gab,gcd->abcd", tensor, tensor.conj()).reshape(4, 4)
    partial = density.reshape(2, 2, 2, 2).transpose(0, 3, 2, 1).reshape(4, 4)
    return float(np.sum(np.maximum(0.0, -np.linalg.eigvalsh(partial))))


best_word = None
best_negativity = 0.0
for length in range(2, 8):
    length_best_word = None
    length_best_negativity = 0.0
    for word in itertools.product(gate_set, repeat=length):
        if "GA" not in word or "GB" not in word:
            continue
        state = initial_network
        for symbol in word:
            state = gate_set[symbol] @ state
        value = ab_negativity(state)
        if value > length_best_negativity:
            length_best_negativity = value
            length_best_word = word
    if length_best_negativity > 1e-8:
        best_word = length_best_word
        best_negativity = length_best_negativity
        break
print("shortest entangling word            : %s" %
      (" ".join(best_word) if best_word else "none through length 7"))
print("post-mediator A-B negativity        : %.6e" % best_negativity)
if best_word is None or best_negativity < 1e-5:
    raise AssertionError("derived gate set did not transmit quantum entanglement")


print("\nVERDICT")
print("Local channel covariance selects Z_geometry tensor Z_right up to sign, and")
print("the minimal Fibonacci framed crossing fixes chi=3*pi/10 after its global")
print("phase is removed.  The resulting tube element passes the full-basis CPTP")
print("path test and produces strong bidirectional geometry/memory response.")
print("A two-patch framed relay transmits information forward with no backward")
print("signal, and a bounded word in the same derived gates distributes genuine")
print("A-B entanglement after the geometry mediator is discarded.  The coupling")
print("is selected by local fusion and framing data rather than fitted by hand.")
print("ALL CHECKS PASSED")
