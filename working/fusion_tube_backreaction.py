"""Bidirectional backreaction using the retained Fibonacci tube M2 subsystem.

The tube-retention channel protected a right-regular M2 algebra, but that
algebra could still have been a spectator.  Here a common causal interaction
V couples a two-channel geometry to the retained right index before two
alternative pentagon logs.  The path-dependent holonomy continues to act on
geometry and the LEFT tube index, so the relative holonomy and the exact CPTP
repair are unchanged, while V creates genuine geometry/right entanglement.
"""

from __future__ import annotations

import contextlib
import io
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
tube_edge = retained["tube_edge"]
pentagon_data = retained["pentagon_data"]
DATA = retained["DATA"]

CELL = (TAU, TAU, TAU, TAU, VAC)
GEOM_DIM = 2
DIMENSION = GEOM_DIM * TUBE_DIM
CHI = 0.27


def max_abs(value):
    return float(np.max(np.abs(value)))


def trace_distance(first, second):
    difference = first - second
    return 0.5 * float(np.sum(np.abs(np.linalg.eigvalsh(difference))))


def geometry_right_interaction():
    out = np.eye(DIMENSION, dtype=complex)
    signs = (-1.0, 1.0)
    for geometry in range(GEOM_DIM):
        phase = np.diag([
            np.exp(1j * CHI * signs[geometry]),
            np.exp(-1j * CHI * signs[geometry]),
        ])
        for left in range(2):
            for right_out in range(2):
                row = TUBE_DIM * geometry + matrix_tube_index(left, right_out)
                for right_in in range(2):
                    col = TUBE_DIM * geometry + matrix_tube_index(left, right_in)
                    out[row, col] = phase[right_out, right_in]
    return out


V = geometry_right_interaction()
if max_abs(V.conj().T @ V - np.eye(DIMENSION)) > 1e-12:
    raise AssertionError("geometry/right interaction is not unitary")


_bases, scalar_edges, closures = pentagon_data(*CELL)
edges = {
    edge: tube_edge(operator, closures[edge])
    for edge, operator in scalar_edges.items()
}
upper_log = (edges[(0, 1)], edges[(1, 2)])
lower_log = (edges[(0, 3)], edges[(3, 4)], edges[(4, 2)])


def compose(log):
    out = np.eye(log[0].shape[1], dtype=complex)
    for event in log:
        out = event @ out
    return out


upper = compose(upper_log)
lower = compose(lower_log)
if max_abs(upper - DATA[CELL][0]) > 1e-12 or max_abs(lower - DATA[CELL][1]) > 1e-12:
    raise AssertionError("event logs do not reproduce the retained pentagon paths")
upper_physical = upper @ V
lower_physical = lower @ V


print("=== common interaction plus alternative causal logs ===")
relative_before = upper @ np.linalg.inv(lower)
relative_after = upper_physical @ np.linalg.inv(lower_physical)
relative_residual = max_abs(relative_after - relative_before)
print("event counts interaction+upper/lower: 1+%d / 1+%d" %
      (len(upper_log), len(lower_log)))
print("raw physical path discrepancy       : %.6e" %
      max_abs(upper_physical - lower_physical))
print("relative-holonomy preservation      : %.3e" % relative_residual)
if relative_residual > 1e-12:
    raise AssertionError("common interaction changed the relative holonomy")


print("\n=== full-basis renormalized path covariance ===")
worst_covariance = 0.0
for row in range(DIMENSION):
    for col in range(DIMENSION):
        unit = np.zeros((DIMENSION, DIMENSION), dtype=complex)
        unit[row, col] = 1.0
        renormalized = tube_expectation(unit, GEOM_DIM)
        pulled_upper = upper_physical.conj().T @ renormalized @ upper_physical
        pulled_lower = lower_physical.conj().T @ renormalized @ lower_physical
        worst_covariance = max(worst_covariance, max_abs(pulled_upper - pulled_lower))
print("physical full-basis path residual   : %.3e" % worst_covariance)
if worst_covariance > 1e-10:
    raise AssertionError("interaction destroyed fixed-channel path covariance")


print("\n=== positive kernel through two-vs-three event logs ===")
terminal_vector = np.arange(1, DIMENSION + 1, dtype=float)
terminal_vector = terminal_vector + 1j * terminal_vector[::-1]
terminal_vector /= np.linalg.norm(terminal_vector)
terminal_kernel = np.outer(terminal_vector, terminal_vector.conj())
renormalized_kernel = tube_expectation(terminal_kernel, GEOM_DIM)


def pull_log(kernel, log):
    out = kernel
    for event in reversed(log):
        out = event.conj().T @ out @ event
    return V.conj().T @ out @ V


kernel_upper = pull_log(renormalized_kernel, upper_log)
kernel_lower = pull_log(renormalized_kernel, lower_log)
kernel_residual = max_abs(kernel_upper - kernel_lower)
kernel_eigenvalues = np.linalg.eigvalsh(kernel_upper)


def operator_schmidt_rank(operator):
    tensor = operator.reshape(GEOM_DIM, TUBE_DIM, GEOM_DIM, TUBE_DIM)
    flattened = tensor.transpose(0, 2, 1, 3).reshape(
        GEOM_DIM * GEOM_DIM, TUBE_DIM * TUBE_DIM
    )
    singular = np.linalg.svd(flattened, compute_uv=False)
    return int(np.sum(singular > 1e-9 * singular[0])), singular


kernel_osr, kernel_singular = operator_schmidt_rank(kernel_upper)
print("positive-kernel path residual       : %.3e" % kernel_residual)
print("kernel min eigenvalue / rank        : %.3e / %d" %
      (kernel_eigenvalues[0], np.sum(kernel_eigenvalues > 1e-9)))
print("geometry/tube operator-Schmidt rank : %d" % kernel_osr)
if kernel_residual > 1e-10 or kernel_eigenvalues[0] < -1e-10 or kernel_osr <= 1:
    raise AssertionError("positive interacting kernel failed")


def state_vector(geometry, left, right):
    vector = np.zeros(DIMENSION, dtype=complex)
    for g, gvalue in enumerate(geometry):
        for l, lvalue in enumerate(left):
            for r, rvalue in enumerate(right):
                index = TUBE_DIM * g + matrix_tube_index(l, r)
                vector[index] = gvalue * lvalue * rvalue
    return vector


def geometry_density(vector):
    tensor = vector.reshape(GEOM_DIM, TUBE_DIM)
    return tensor @ tensor.conj().T


def right_density(vector):
    tensor = vector.reshape(GEOM_DIM, TUBE_DIM)
    matrix = np.zeros((GEOM_DIM, 2, 2), dtype=complex)
    for g in range(GEOM_DIM):
        for left in range(2):
            for right in range(2):
                matrix[g, left, right] = tensor[g, matrix_tube_index(left, right)]
    return np.einsum("glr,gls->rs", matrix, matrix.conj())


plus = np.array([1.0, 1.0], dtype=complex) / np.sqrt(2.0)
basis0 = np.array([1.0, 0.0], dtype=complex)
basis1 = np.array([0.0, 1.0], dtype=complex)


print("\n=== bidirectional operational response ===")
# Right M2 state -> geometry.
forward_r0 = upper_physical @ state_vector(plus, basis0, basis0)
forward_r1 = upper_physical @ state_vector(plus, basis0, basis1)
geometry_response = trace_distance(
    geometry_density(forward_r0), geometry_density(forward_r1)
)

# Geometry state -> retained right M2 state.
forward_g0 = upper_physical @ state_vector(basis0, basis0, plus)
forward_g1 = upper_physical @ state_vector(basis1, basis0, plus)
right_response = trace_distance(right_density(forward_g0), right_density(forward_g1))

# Product input becomes entangled across geometry and tube.
entangled = V @ state_vector(plus, basis0, plus)
geom_reduced = geometry_density(entangled)
entanglement_eigenvalues = np.linalg.eigvalsh(geom_reduced)
entanglement_entropy = -sum(
    value * np.log2(value) for value in entanglement_eigenvalues if value > 1e-14
)
print("right-state -> geometry trace dist  : %.6e" % geometry_response)
print("geometry-state -> right trace dist  : %.6e" % right_response)
print("interaction entanglement entropy    : %.6f bits" % entanglement_entropy)
if min(geometry_response, right_response, entanglement_entropy) < 1e-5:
    raise AssertionError("tube/geometry interaction is operationally one-way or trivial")


print("\n=== repeated renormalized event cycles ===")


def density_with_right(right_state):
    environment = state_vector(plus, basis0, basis0)
    # Replace the dummy pure right factor by a general right density.
    out = np.zeros((DIMENSION, DIMENSION), dtype=complex)
    for r in range(2):
        for s in range(2):
            ket = state_vector(plus, basis0, np.eye(2)[r])
            bra = state_vector(plus, basis0, np.eye(2)[s])
            out += right_state[r, s] * np.outer(ket, bra.conj())
    return out


def extract_right(operator):
    # Works for any density supported in the M2 tube block.
    tensor = operator.reshape(
        GEOM_DIM, TUBE_DIM, GEOM_DIM, TUBE_DIM
    )
    out = np.zeros((2, 2), dtype=complex)
    for g in range(GEOM_DIM):
        for left in range(2):
            for r in range(2):
                for s in range(2):
                    out[r, s] += tensor[
                        g, matrix_tube_index(left, r),
                        g, matrix_tube_index(left, s),
                    ]
    return out


def cycle(right_state, path_operator):
    initial = density_with_right(right_state)
    evolved = path_operator @ V @ initial @ V.conj().T @ path_operator.conj().T
    coarse = tube_expectation(evolved, GEOM_DIM)
    return extract_right(coarse), coarse


right_state = np.outer(plus, plus.conj())
coherences = [abs(right_state[0, 1])]
cycle_path_residual = 0.0
for _step in range(10):
    upper_right, upper_coarse = cycle(right_state, upper)
    lower_right, lower_coarse = cycle(right_state, lower)
    cycle_path_residual = max(
        cycle_path_residual,
        max_abs(upper_coarse - lower_coarse),
        max_abs(upper_right - lower_right),
    )
    right_state = upper_right
    coherences.append(abs(right_state[0, 1]))
expected_ratio = abs(np.cos(2.0 * CHI))
measured_ratio = coherences[1] / coherences[0]
print("cycle path residual                 : %.3e" % cycle_path_residual)
print("one-cycle coherence ratio           : %.12f (cos(2chi)=%.12f)" %
      (measured_ratio, expected_ratio))
print("right coherence n=0/1/5/10          : %.6f / %.6f / %.6f / %.6f" %
      (coherences[0], coherences[1], coherences[5], coherences[10]))
if cycle_path_residual > 1e-10 or abs(measured_ratio - expected_ratio) > 1e-10:
    raise AssertionError("renormalized cycles are path-dependent or mis-scaled")
if not (coherences[0] > coherences[1] > coherences[10] > 1e-4):
    raise AssertionError("cycles do not show controlled gradual decoherence")


print("\nVERDICT")
print("The retained right-M2 algebra is no longer a spectator.  A common local")
print("interaction produces bidirectional geometry/memory response and positive")
print("geometry-tube entanglement before alternative two- and three-event logs.")
print("Because the interaction is common, relative holonomy remains left-acting;")
print("the same universal CPTP expectation restores exact path covariance on a")
print("full basis.  Repeated cycles retain quantum coherence with the controlled")
print("factor cos(2 chi) per cycle, giving a concrete quantum-to-classical scale.")
print("ALL CHECKS PASSED")
