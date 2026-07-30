"""E1a: the minimal Fibonacci relation audit.

This is deliberately smaller than a disk or a Pachner-state-sum test.  It
separates two relations that a growth model must not conflate:

1. swapping independent local events is literal commutation on tensor
   factors;
2. reassociating three Fibonacci charges is an F-move, hence a change of
   fusion-tree basis.

For the nontrivial two-dimensional space Hom(tau, tau^3), an operator D that
reads the intermediate channel transforms as D_R = F D_L F^dagger.  The
covariance square then closes exactly.  Requiring D_R = D_L instead is an
extra physical invariance condition.  If D is channel-diagonal, that extra
condition forces D to be scalar, erasing the channel read.

This is the smallest exact version of the causality/Pachner fork: F-related
descriptions may be gauge, but gauge means conjugate representations, not
componentwise equality of amplitudes in two bases.
"""

import numpy as np

from z4core import Checks


chk = Checks("fusion_fmove_audit: covariance is not literal invariance")

phi = (1.0 + np.sqrt(5.0)) / 2.0
F = np.array(
    [
        [1.0 / phi, 1.0 / np.sqrt(phi)],
        [1.0 / np.sqrt(phi), -1.0 / phi],
    ],
    dtype=complex,
)
identity = np.eye(2)


print("\n=== A. Fibonacci reassociation is a nontrivial unitary basis change ===")
chk.zero("F is unitary", np.linalg.norm(F.conj().T @ F - identity))
chk.zero("F is involutive in the standard real gauge", np.linalg.norm(F @ F - identity))
chk.greater("F genuinely mixes the two intermediate channels", abs(F[0, 1]), 0.5)


print("\n=== B. an independent-event swap is a different relation ===")
A = np.array([[1.0, 0.3j], [-0.2, 0.7]], dtype=complex)
B = np.array([[0.4, -0.1], [0.6j, 1.2]], dtype=complex)
left_then_right = np.kron(A, identity) @ np.kron(identity, B)
right_then_left = np.kron(identity, B) @ np.kron(A, identity)
chk.zero(
    "operators on independent tensor factors commute literally",
    np.linalg.norm(left_then_right - right_then_left),
)


print("\n=== C. the F-move closes a covariance square, not an equality test ===")
D_left = np.diag([1.0 + 0.2j, -0.7 + 0.4j])
D_right = F @ D_left @ F.conj().T
covariance_residual = np.linalg.norm(F @ D_left - D_right @ F)
literal_invariance_defect = np.linalg.norm(D_left - D_right)
print(f"  covariance residual: {covariance_residual:.3e}")
print(f"  defect from incorrectly demanding D_L = D_R: {literal_invariance_defect:.6f}")
chk.zero("transported channel read is exactly F-covariant", covariance_residual)
chk.greater("a generic channel read is not literally F-invariant", literal_invariance_defect, 0.1)


print("\n=== D. diagonal plus literal F-invariance erases channel information ===")
# Linear map (d_1,d_tau) -> [diag(d),F].  Its nullspace is the set of
# channel-diagonal reads that have the same matrix in both fusion-tree bases.
columns = []
for k in range(2):
    E = np.zeros((2, 2), dtype=complex)
    E[k, k] = 1.0
    columns.append((E @ F - F @ E).reshape(-1))
diagonal_commutator_map = np.column_stack(columns)
singular_values = np.linalg.svd(diagonal_commutator_map, compute_uv=False)
rank = int(np.sum(singular_values > 1e-12))
diagonal_commutant_dimension = 2 - rank
chk.near(
    "F-invariant channel-diagonal laws form only the scalar line",
    diagonal_commutant_dimension,
    1,
    tol=0.1,
)
chk.zero("the scalar channel read survives", np.linalg.norm(identity @ F - F @ identity))


print("\n=== E. dropping diagonality leaves a two-dimensional commutant ===")
# The full commutant is span{I,F}, as expected for a 2x2 involution with two
# distinct eigenvalues.  This distinguishes 'channel data are impossible'
# from the correct statement: fixed diagonal channel data are impossible.
columns = []
for row in range(2):
    for col in range(2):
        E = np.zeros((2, 2), dtype=complex)
        E[row, col] = 1.0
        columns.append((E @ F - F @ E).reshape(-1))
commutator_map = np.column_stack(columns)
singular_values = np.linalg.svd(commutator_map, compute_uv=False)
rank = int(np.sum(singular_values > 1e-12))
full_commutant_dimension = 4 - rank
chk.near("the unrestricted F commutant has dimension two", full_commutant_dimension, 2, tol=0.1)
chk.zero("F itself lies in its commutant", np.linalg.norm(F @ F - F @ F))


chk.finish()
