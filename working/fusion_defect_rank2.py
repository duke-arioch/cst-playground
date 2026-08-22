"""Persistent Fibonacci defects: the first rank-two matter interface.

Four tau punctures on S^2 with total vacuum have a two-dimensional fusion
space.  This script couples that space to the verified append-only
Turaev--Viro sphere moves.  Geometry grows by one tetrahedron; persistent
defect worldlines are transported by unitary F/braid operators.  The total
kernel is the geometric rank-one kernel tensored with a positive rank-two
defect density matrix.

The construction is deliberately minimal.  It proves exact consistency,
strong positivity, nonabelian coherence, and Markov locality for a structured
defect extension.  It is topological anyonic matter, not yet propagating
massive matter or a backreacting geometry/defect coupling.
"""

from __future__ import annotations

import contextlib
import io
import runpy
from pathlib import Path

import numpy as np


HERE = Path(__file__).resolve().parent
with contextlib.redirect_stdout(io.StringIO()):
    exponents = runpy.run_path(str(HERE / "fusion_selection_exponents.py"))

FIB = exponents["FIB"]
ALL_MOVE_TYPES = exponents["ALL_MOVE_TYPES"]
transfer_with_exponents = exponents["transfer_with_exponents"]
boundary_density_state = exponents["boundary_density_state"]

PHI = (1.0 + np.sqrt(5.0)) / 2.0


def fusion_dimension_fibonacci(n_tau, total):
    counts = {0: 1}
    for _ in range(n_tau):
        new = {0: 0, 1: 0}
        for charge, multiplicity in counts.items():
            if charge == 0:
                new[1] += multiplicity
            else:
                new[0] += multiplicity
                new[1] += multiplicity
        counts = new
    return counts.get(total, 0)


def fusion_dimension_pointed(n, charge, count, total=0):
    accumulated = 0
    for _ in range(count):
        accumulated ^= charge
    return int(accumulated == total)


# Basis x in {1,tau} for ((tau tau)_x (tau tau)_x) -> 1.
F = np.array([
    [1.0 / PHI, 1.0 / np.sqrt(PHI)],
    [1.0 / np.sqrt(PHI), -1.0 / PHI],
], dtype=complex)
R = np.diag([
    np.exp(-4j * np.pi / 5.0),
    np.exp(3j * np.pi / 5.0),
])
B1 = R
B2 = F @ R @ F
B3 = R
I2 = np.eye(2, dtype=complex)


def max_abs(matrix):
    return float(np.max(np.abs(matrix)))


print("=== four-puncture Fibonacci defect space ===")
fib_dim = fusion_dimension_fibonacci(4, 0)
z2_dim = fusion_dimension_pointed(2, 1, 4)
klein_dim = fusion_dimension_pointed(4, 1, 4)
print("fusion dimensions Fib / Z2 / Klein : %d / %d / %d" %
      (fib_dim, z2_dim, klein_dim))
if (fib_dim, z2_dim, klein_dim) != (2, 1, 1):
    raise AssertionError("four-defect pointed anchor dimensions changed")

f_unitarity = max_abs(F.conj().T @ F - I2)
f_involution = max_abs(F @ F - I2)
braid_residual = max_abs(B1 @ B2 @ B1 - B2 @ B1 @ B2)
far_braid_residual = max_abs(B1 @ B3 - B3 @ B1)
braid_commutator = max_abs(B1 @ B2 - B2 @ B1)
print("F unitary/involution residuals       : %.3e / %.3e" %
      (f_unitarity, f_involution))
print("Yang--Baxter / far-braid residuals  : %.3e / %.3e" %
      (braid_residual, far_braid_residual))
print("nonabelian braid commutator          : %.6f" % braid_commutator)
if max(f_unitarity, f_involution, braid_residual, far_braid_residual) > 1e-12:
    raise AssertionError("Fibonacci defect coherence failed")
if braid_commutator < 0.1:
    raise AssertionError("defect braid representation became abelian")


# A positive, full-rank coherent defect state.  Its off-diagonal entry is the
# interference between the two fusion-channel alternatives.
rho0 = np.array([
    [0.60, 0.18 + 0.11j],
    [0.18 - 0.11j, 0.40],
], dtype=complex)
rho_eigs = np.linalg.eigvalsh(rho0)
if rho_eigs[0] <= 0 or abs(np.trace(rho0) - 1.0) > 1e-12:
    raise AssertionError("chosen defect state is not positive full rank")
print("defect density eigenvalues           : %.6f / %.6f" % tuple(rho_eigs))
print("fusion-channel interference magnitude: %.6f" % abs(rho0[0, 1]))


# Each elementary growth event carries a marked topological transport of the
# persistent puncture worldlines.  Remote birth is identity; recoupling and
# the two erasure shells exercise F and the two braid generators.
DEFECT_TRANSPORT = {
    "1->3": I2,
    "2->2": F,
    "vertex swap": B1,
    "pillow return": B2,
}


print("\n=== rank-two kernel consistency under append-only growth ===")
worst_consistency = 0.0
kernel_ranks = []
for name, build_before, build_after in ALL_MOVE_TYPES:
    before, after = build_before(), build_after()
    T_geom, _states_before, _states_after = transfer_with_exponents(
        before, after, FIB, 1.0, 0.5
    )
    w_before = boundary_density_state(before, FIB, 1.0)
    w_after = boundary_density_state(after, FIB, 1.0)
    pulled_geom = T_geom.T @ w_after
    alpha = float((w_before @ pulled_geom) / (w_before @ w_before))
    if np.max(np.abs(pulled_geom - alpha * w_before)) > 1e-11:
        raise AssertionError("geometric TV pullback failed for %s" % name)

    U = DEFECT_TRANSPORT[name]
    rho_before = rho0
    rho_after = U @ rho_before @ U.conj().T
    T_total = np.kron(T_geom, U)
    K_before = np.kron(np.outer(w_before, w_before.conj()), rho_before)
    K_after = np.kron(np.outer(w_after, w_after.conj()), rho_after)
    pulled = T_total.conj().T @ K_after @ T_total
    expected = (alpha * alpha) * K_before
    scale = max(float(np.max(np.abs(expected))), 1.0)
    residual = max_abs(pulled - expected) / scale
    worst_consistency = max(worst_consistency, residual)

    eig_before = np.linalg.eigvalsh(K_before)
    rank_before = int(np.sum(eig_before > 1e-9 * max(eig_before[-1], 1.0)))
    kernel_ranks.append(rank_before)
    print("  %-14s lambda=% .12f rank=%d residual=%.3e" %
          (name, alpha * alpha, rank_before, residual))

if worst_consistency > 1e-11 or kernel_ranks != [2, 2, 2, 2]:
    raise AssertionError("rank-two defect kernel consistency failed")


print("\n=== covariance and Markov locality ===")
# A remote geometric move and any defect operation act on distinct tensor
# factors, even when both are conditioned on the same fixed read boundary.
sample_before, sample_after = ALL_MOVE_TYPES[0][1](), ALL_MOVE_TYPES[0][2]()
T_sample, states_b, states_a = transfer_with_exponents(
    sample_before, sample_after, FIB, 1.0, 0.5
)
left = np.kron(np.eye(len(states_a)), B2) @ np.kron(T_sample, I2)
right = np.kron(T_sample, I2) @ np.kron(np.eye(len(states_b)), B2)
locality_residual = max_abs(left - right)

# A diagonal read in one fusion basis becomes coherent after F transport.
read_left = np.diag([1.0, 0.0])
read_right = F @ read_left @ F.conj().T
f_mixing = abs(read_right[0, 1])

# Covariant state transport is path independent under the braid relation.
rho_path_a = (B1 @ B2 @ B1) @ rho0 @ (B1 @ B2 @ B1).conj().T
rho_path_b = (B2 @ B1 @ B2) @ rho0 @ (B2 @ B1 @ B2).conj().T
state_path_residual = max_abs(rho_path_a - rho_path_b)

print("remote geometry/defect commutator   : %.3e" % locality_residual)
print("F-transported diagonal-read mixing : %.6f" % f_mixing)
print("braid-related state-path residual   : %.3e" % state_path_residual)
if max(locality_residual, state_path_residual) > 1e-12 or f_mixing < 0.1:
    raise AssertionError("defect covariance/locality failed")


print("\nVERDICT")
print("Four persistent Fibonacci tau defects supply a positive rank-two quantum")
print("interface with exact full-density growth consistency, nonabelian braid")
print("coherence, fusion-channel interference, and tensor-factor Markov locality.")
print("Pointed Z2/Klein anchors have only one forced fusion path.  The extra")
print("matter-like qubit is genuinely non-pointed fusion data, not a scalar")
print("reweighting of the rank-one geometric vacuum.")
print("ALL CHECKS PASSED")
