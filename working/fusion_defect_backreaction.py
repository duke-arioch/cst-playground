"""First non-factorizing geometry/defect coupling and backreaction test.

On the marked 2->2 move, decompose the full-density geometric transfer into
its 15 resolved tetrahedron closures T_r.  Replace the factorized defect
transport F by a closure-controlled unitary U_r.  This makes

    T_coupled = sum_r T_r tensor U_r

non-factorizing.

Part A linearizes arbitrary closure-dependent SU(2) rotations and asks whether
the old product kernel can survive.  Part B accepts the coherent pullback
kernel demanded by the coupled transfer and tests positivity, rank, operator
Schmidt rank, and state-dependent geometry marginals.
"""

from __future__ import annotations

import contextlib
import io
import runpy
from pathlib import Path

import numpy as np


HERE = Path(__file__).resolve().parent
with contextlib.redirect_stdout(io.StringIO()):
    selection = runpy.run_path(str(HERE / "fusion_selection_general.py"))
    embedded = runpy.run_path(str(HERE / "fusion_defect_embedded.py"))

FIB = selection["FIB"]
RAW_CLOSURES = selection["RAW_CLOSURES"]
RAW_NUMBER = selection["RAW_NUMBER"]
transfer_basis = selection["transfer_basis"]
boundary_state = selection["boundary_state"]
svd_decision = selection["svd_decision"]
ALL_MOVE_TYPES = selection["ALL_MOVE_TYPES"]
F = embedded["F_embedded"]
I2 = np.eye(2, dtype=complex)
PAULIS = (
    np.array([[0, 1], [1, 0]], dtype=complex),
    np.array([[0, -1j], [1j, 0]], dtype=complex),
    np.array([[1, 0], [0, -1]], dtype=complex),
)


def max_abs(matrix):
    return float(np.max(np.abs(matrix)))


move_22 = next(move for move in ALL_MOVE_TYPES if move[0] == "2->2")
_name, build_before, build_after = move_22
before, after = build_before(), build_after()
T_parts, states_before, states_after = transfer_basis(
    before, after, lambda closure: RAW_NUMBER[closure], len(RAW_CLOSURES)
)
check_before, w_before = boundary_state(before)
check_after, w_after = boundary_state(after)
if states_before != check_before or states_after != check_after:
    raise AssertionError("2->2 state ordering mismatch")
T_geom = sum(T_parts)
pulled_geom = T_geom.T @ w_after
alpha = float((w_before @ pulled_geom) / (w_before @ w_before))
if max_abs(pulled_geom - alpha * w_before) > 1e-11:
    raise AssertionError("baseline 2->2 geometry is inconsistent")


print("=== matrix-valued product-kernel rigidity ===")
rho_mixed = I2 / 2.0
K_after_product = np.kron(np.outer(w_after, w_after), rho_mixed)
K_before_product = np.kron(np.outer(w_before, w_before), rho_mixed)
T0 = np.kron(T_geom, F)

# Unknowns: h_(closure,Pauli) for U_r = exp(i h.Pauli) F, plus rate change.
derivative_columns = []
for closure_number in range(len(RAW_CLOSURES)):
    for pauli in PAULIS:
        dT = np.kron(T_parts[closure_number], 1j * pauli @ F)
        dK = dT.conj().T @ K_after_product @ T0
        dK += T0.conj().T @ K_after_product @ dT
        derivative_columns.append(dK)
derivative_columns.append(-K_before_product)

# Real coupling coefficients must annihilate both real and imaginary parts.
linear_matrix = np.column_stack([
    np.concatenate((column.real.ravel(), column.imag.ravel()))
    for column in derivative_columns
])
rank, nullity, singular, null_basis = svd_decision(linear_matrix)
expected_common = []
for pauli_number in range(3):
    vector = np.zeros(15 * 3 + 1)
    for closure_number in range(15):
        vector[closure_number * 3 + pauli_number] = 1.0
    expected_common.append(vector)
expected_common = np.column_stack(expected_common)
common_residual = max_abs(linear_matrix @ expected_common)
common_rank = int(np.linalg.matrix_rank(expected_common))
projector = null_basis @ null_basis.T
common_projection = max_abs(projector @ expected_common - expected_common)

print("linear constraint shape/rank/nullity : %s / %d / %d" %
      (linear_matrix.shape, rank, nullity))
print("smallest nonzero singular values     : %s" %
      ", ".join("%.3e" % value for value in singular[max(0, rank - 4):rank]))
print("common rotations rank/residual       : %d / %.3e" %
      (common_rank, common_residual))
print("common-nullspace projection residual : %.3e" % common_projection)
product_physical_nullity = nullity - common_rank
print("closure-dependent physical nullity   : %d" % product_physical_nullity)
if common_residual > 1e-10 or common_projection > 1e-8:
    raise AssertionError("factorized common defect rotations left the nullspace")
if product_physical_nullity != 0:
    raise AssertionError("a closure-dependent coupling unexpectedly preserves the product kernel")


print("\n=== exact positive entangled pullback ===")
theta = 0.35
Z = PAULIS[2]


def geometry_charge(closure):
    # Centered local geometric observable; several distinct values occur.
    return sum(closure) - 4


def controlled_unitary(closure):
    q = geometry_charge(closure)
    rotation = np.diag([np.exp(1j * theta * q), np.exp(-1j * theta * q)])
    return rotation @ F


T_coupled = sum(
    np.kron(T_parts[number], controlled_unitary(closure))
    for number, closure in enumerate(RAW_CLOSURES)
)
factorization_residual = max_abs(T_coupled - T0)
if factorization_residual < 1e-3:
    raise AssertionError("chosen controlled coupling is accidentally factorized")

rho_before_reference = np.array([
    [0.60, 0.18 + 0.11j],
    [0.18 - 0.11j, 0.40],
], dtype=complex)
rho_after = F @ rho_before_reference @ F.conj().T
K_after = np.kron(np.outer(w_after, w_after), rho_after)
K_before_entangled = T_coupled.conj().T @ K_after @ T_coupled

hermiticity = max_abs(K_before_entangled - K_before_entangled.conj().T)
eigenvalues = np.linalg.eigvalsh(K_before_entangled)
rank_entangled = int(np.sum(eigenvalues > 1e-9 * max(eigenvalues[-1], 1.0)))


def operator_schmidt_singulars(operator, n_geom):
    tensor = operator.reshape(n_geom, 2, n_geom, 2)
    flattened = tensor.transpose(0, 2, 1, 3).reshape(n_geom * n_geom, 4)
    return np.linalg.svd(flattened, compute_uv=False)


baseline_product = np.kron(np.outer(w_before, w_before), rho_before_reference)
baseline_schmidt = operator_schmidt_singulars(baseline_product, len(w_before))
coupled_schmidt = operator_schmidt_singulars(K_before_entangled, len(w_before))
baseline_osr = int(np.sum(baseline_schmidt > 1e-9 * baseline_schmidt[0]))
coupled_osr = int(np.sum(coupled_schmidt > 1e-9 * coupled_schmidt[0]))

print("controlled-transfer change            : %.6f" % factorization_residual)
print("kernel hermiticity / min eigenvalue   : %.3e / %.3e" %
      (hermiticity, eigenvalues[0]))
print("kernel rank                           : %d" % rank_entangled)
print("operator Schmidt rank product/coupled : %d / %d" %
      (baseline_osr, coupled_osr))
print("coupled Schmidt ratios                : %s" %
      ", ".join("%.3e" % (value / coupled_schmidt[0])
                for value in coupled_schmidt[:4]))
if hermiticity > 1e-10 or eigenvalues[0] < -1e-8 or rank_entangled != 2:
    raise AssertionError("pulled backreaction kernel lost positivity or rank")
if coupled_osr <= 1:
    raise AssertionError("pulled kernel did not entangle geometry and defect operators")


print("\n=== state-dependent geometric response ===")


def partial_trace_defect(operator, n_geom):
    tensor = operator.reshape(n_geom, 2, n_geom, 2)
    return np.einsum("gdhe->gh", tensor * np.eye(2)[None, :, None, :])


rho_channel_0 = np.diag([1.0, 0.0]).astype(complex)
rho_channel_1 = np.diag([0.0, 1.0]).astype(complex)
K0_after = np.kron(np.outer(w_after, w_after), rho_channel_0)
K1_after = np.kron(np.outer(w_after, w_after), rho_channel_1)
G0 = partial_trace_defect(
    T_coupled.conj().T @ K0_after @ T_coupled, len(w_before)
)
G1 = partial_trace_defect(
    T_coupled.conj().T @ K1_after @ T_coupled, len(w_before)
)
G0 /= np.trace(G0)
G1 /= np.trace(G1)
geometry_response = max_abs(G0 - G1)
print("normalized geometry response          : %.6e" % geometry_response)
if geometry_response < 1e-5:
    raise AssertionError("geometry marginal is insensitive to the defect channel")


print("\n=== three-stage nonstationary coherent family ===")
move_13 = next(move for move in ALL_MOVE_TYPES if move[0] == "1->3")
_name13, build_stage0, build_stage1 = move_13
stage0, stage1 = build_stage0(), build_stage1()
T13_parts, states0, states1 = transfer_basis(
    stage0, stage1, lambda closure: RAW_NUMBER[closure], len(RAW_CLOSURES)
)
T13 = sum(T13_parts)
if len(states1) != len(w_before):
    raise AssertionError("1->3 endpoint is not the 2->2 parent interface")
T13_total = np.kron(T13, I2)
K_stage2 = K_after
K_stage1 = K_before_entangled
K_stage0 = T13_total.conj().T @ K_stage1 @ T13_total

stage0_eigs = np.linalg.eigvalsh(K_stage0)
stage0_rank = int(np.sum(stage0_eigs > 1e-9 * max(stage0_eigs[-1], 1.0)))
stage0_schmidt = operator_schmidt_singulars(K_stage0, len(states0))
stage0_osr = int(np.sum(stage0_schmidt > 1e-9 * stage0_schmidt[0]))
recursion_12 = max_abs(
    T_coupled.conj().T @ K_stage2 @ T_coupled - K_stage1
)
recursion_01 = max_abs(
    T13_total.conj().T @ K_stage1 @ T13_total - K_stage0
)
print("stage dimensions geometry x defect   : %d -> %d -> %d" %
      (len(states0) * 2, len(states1) * 2, len(states_after) * 2))
print("stage kernel ranks                   : %d -> %d -> %d" %
      (stage0_rank, rank_entangled, int(np.linalg.matrix_rank(K_stage2, tol=1e-8))))
print("stage-0 operator Schmidt rank        : %d" % stage0_osr)
print("two recursion residuals              : %.3e / %.3e" %
      (recursion_01, recursion_12))
if stage0_eigs[0] < -1e-8 or stage0_rank != 2 or stage0_osr <= 1:
    raise AssertionError("backreaction did not survive the preceding growth stage")
if max(recursion_01, recursion_12) > 1e-10:
    raise AssertionError("three-stage coherent family recursion failed")


print("\nVERDICT")
print("Closure-dependent SU(2) transport cannot preserve the old product kernel:")
print("only three closure-independent rotations survive at first order.")
print("Allowing the coherent kernel to respond produces an exact positive rank-two")
print("family with operator Schmidt rank > 1 and a geometry marginal that depends")
print("on the defect channel.  This is the first explicit backreaction witness.")
print("The entangled rank-two kernel persists through a three-stage 1->3 then")
print("controlled 2->2 growth sequence.  A local closed-form kernel law and")
print("multi-path covariance remain to be established.")
print("ALL CHECKS PASSED")
