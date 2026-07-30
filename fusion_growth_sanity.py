"""Small exact sanity checks for the fusion-growth proposal.

This is deliberately not part of run_all.py yet.  It checks four structural facts that
should be fixed before the larger Fibonacci/Turaev--Viro experiment is designed:

1. the nontrivial Fibonacci F matrix is unitary;
2. a PSD interface kernel gives a strongly positive Gram decoherence matrix;
3. exact non-stationary consistency exists on strictly growing spaces and does not
   entail a stationary peripheral-support statement;
4. fitting an unconstrained CP map to one kernel pair is non-identifying.
"""

from __future__ import annotations

import numpy as np


def require(name: str, condition: bool) -> None:
    if not condition:
        raise AssertionError(name)
    print(f"PASS  {name}")


def near_zero(name: str, value: float, tol: float = 1.0e-12) -> None:
    require(f"{name} (residual {value:.3e})", value < tol)


# 1. Fibonacci associator on the two-dimensional fusion space
phi = (1.0 + np.sqrt(5.0)) / 2.0
F = np.array(
    [
        [1.0 / phi, 1.0 / np.sqrt(phi)],
        [1.0 / np.sqrt(phi), -1.0 / phi],
    ],
    dtype=np.complex128,
)
near_zero("Fibonacci F is unitary", np.linalg.norm(F.conj().T @ F - np.eye(2)))
near_zero("Fibonacci F is involutive in this gauge", np.linalg.norm(F @ F - np.eye(2)))


# 2. Strong positivity is a Gram fact, independent of the category.
rng = np.random.default_rng(20260729)
boundary_vectors = rng.normal(size=(4, 6)) + 1j * rng.normal(size=(4, 6))
A = rng.normal(size=(4, 4)) + 1j * rng.normal(size=(4, 4))
kernel = A.conj().T @ A
D = boundary_vectors.conj().T @ kernel @ boundary_vectors
min_eval = float(np.linalg.eigvalsh((D + D.conj().T) / 2.0).min())
require("PSD boundary kernel gives a strongly positive history Gram matrix", min_eval > -1.0e-11)


# 3. Strictly growing exact consistency: tall isometries and identity kernels.
# T_n : C^n -> C^(n+1), T_n^dag I_(n+1) T_n = I_n exactly.
for n in range(1, 6):
    T = np.zeros((n + 1, n), dtype=np.complex128)
    T[:n, :] = np.eye(n)
    residual = np.linalg.norm(T.conj().T @ np.eye(n + 1) @ T - np.eye(n))
    near_zero(f"growing consistency C^{n} -> C^{n + 1}", residual)
print("INFO  ranks grow 1,2,...,6: exact consistency alone is not a peripheral-spectrum theorem")


# 4. An arbitrary CP repair can fit a prescribed pair and is therefore not identified.
# Let T be injective and choose X >= 0 with T^dag X T = K_old.  The CP map
# R(Y) = Tr(Y) X / Tr(K_new) is measure-and-prepare and fits the one tested input.
T = np.array([[1.0, 0.2], [0.0, 1.1], [0.3, -0.1]], dtype=np.complex128)
B = rng.normal(size=(2, 2)) + 1j * rng.normal(size=(2, 2))
K_old = B.conj().T @ B + 0.2 * np.eye(2)
C = rng.normal(size=(3, 3)) + 1j * rng.normal(size=(3, 3))
K_new = C.conj().T @ C + 0.2 * np.eye(3)
T_left = np.linalg.inv(T.conj().T @ T) @ T.conj().T
X = T_left.conj().T @ K_old @ T_left
R_of_K_new = np.trace(K_new) * X / np.trace(K_new)
fit_residual = np.linalg.norm(T.conj().T @ R_of_K_new @ T - K_old)
near_zero("unconstrained measure-and-prepare CP map fits one recursion pair", fit_residual)
require("prepared CP output is PSD", np.linalg.eigvalsh((X + X.conj().T) / 2.0).min() > -1.0e-11)

print("\nAll fusion-growth sanity checks passed.")
