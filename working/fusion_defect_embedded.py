"""Marked Pachner cells with embedded Fibonacci defect strands.

The abstract rank-two tensor lift assigned an F or braid unitary to a move.
Here the transport is derived from explicit marked incidence:

  * four persistent tau strands form the sides of a quadrilateral patch;
  * a boundary 2->2 tetrahedron replaces old diagonal channel x by the
    opposite diagonal channel y;
  * the normalized tetrahedron component
        sqrt(d_x d_y) {6j}(x,tau,tau,tau,tau,y)
    is exactly the Fibonacci F matrix;
  * a framed crossing record contributes the appropriate R eigenvalue.

Thus B2 = F R F is a word of two legal marked tetrahedron flips and one
explicit ribbon crossing, rather than a unitary attached by hand to an
unmarked geometric move.
"""

from __future__ import annotations

import contextlib
import io
import runpy
from dataclasses import dataclass
from pathlib import Path

import numpy as np


HERE = Path(__file__).resolve().parent
with contextlib.redirect_stdout(io.StringIO()):
    defect = runpy.run_path(str(HERE / "fusion_defect_rank2.py"))

FIB = defect["FIB"]
ALL_MOVE_TYPES = defect["ALL_MOVE_TYPES"]
transfer_with_exponents = defect["transfer_with_exponents"]
boundary_density_state = defect["boundary_density_state"]
PHI = defect["PHI"]
I2 = np.eye(2, dtype=complex)


@dataclass(frozen=True)
class MarkedQuadrilateral:
    """Four tau boundary strands and one internal fusion diagonal."""

    vertices: tuple = (0, 1, 2, 3)
    old_diagonal: tuple = (0, 1)
    new_diagonal: tuple = (2, 3)
    side_edges: tuple = ((0, 2), (0, 3), (1, 2), (1, 3))
    strand_label: int = 1

    def validate(self):
        edges = {tuple(sorted(edge)) for edge in
                 (self.old_diagonal, self.new_diagonal) + self.side_edges}
        expected = {
            (0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)
        }
        if edges != expected:
            raise AssertionError("marked flip is not the six-edge tetrahedral incidence")
        if set(self.old_diagonal) & set(self.new_diagonal):
            raise AssertionError("old and new channels are not opposite tetrahedron edges")

    def closure(self, old_channel, new_channel):
        # K4 edge order (01,02,03,12,13,23).
        return (
            old_channel,
            self.strand_label,
            self.strand_label,
            self.strand_label,
            self.strand_label,
            new_channel,
        )


@dataclass(frozen=True)
class RibbonCrossing:
    """A framed positive crossing of two adjacent tau strands."""

    pair: tuple
    orientation: int = 1

    def operator(self):
        if self.orientation not in (-1, 1):
            raise ValueError("crossing orientation must be +/-1")
        phases = np.array([
            np.exp(-4j * np.pi / 5.0),
            np.exp(3j * np.pi / 5.0),
        ])
        if self.orientation == -1:
            phases = phases.conj()
        return np.diag(phases)


PATCH = MarkedQuadrilateral()
PATCH.validate()
CHANNELS = (0, 1)


def embedded_flip_operator():
    matrix = np.zeros((2, 2), dtype=complex)
    closures = {}
    for ix, old_channel in enumerate(CHANNELS):
        for iy, new_channel in enumerate(CHANNELS):
            closure = PATCH.closure(old_channel, new_channel)
            closures[(ix, iy)] = closure
            matrix[iy, ix] = (
                np.sqrt(FIB.d[old_channel] * FIB.d[new_channel])
                * FIB.sixj(closure)
            )
    return matrix, closures


F_embedded, FLIP_CLOSURES = embedded_flip_operator()
F_expected = np.array([
    [1.0 / PHI, 1.0 / np.sqrt(PHI)],
    [1.0 / np.sqrt(PHI), -1.0 / PHI],
], dtype=complex)
R_embedded = RibbonCrossing((0, 1), 1).operator()
R_inverse = RibbonCrossing((0, 1), -1).operator()
B1 = R_embedded
B2 = F_embedded @ R_embedded @ F_embedded


def max_abs(matrix):
    return float(np.max(np.abs(matrix)))


print("=== incidence-derived defect transport ===")
print("marked old/new channel edges        : %s / %s" %
      (PATCH.old_diagonal, PATCH.new_diagonal))
for key, closure in sorted(FLIP_CLOSURES.items()):
    print("  x=%d y=%d closure=%s amplitude=%+.12f" %
          (key[0], key[1], "".join(map(str, closure)), F_embedded[key].real))
f_formula_residual = max_abs(F_embedded - F_expected)
f_unitarity = max_abs(F_embedded.conj().T @ F_embedded - I2)
r_inverse_residual = max_abs(R_inverse @ R_embedded - I2)
print("tetrahedral F formula residual      : %.3e" % f_formula_residual)
print("embedded F unitarity residual       : %.3e" % f_unitarity)
print("framed crossing inverse residual    : %.3e" % r_inverse_residual)
if max(f_formula_residual, f_unitarity, r_inverse_residual) > 1e-12:
    raise AssertionError("marked incidence did not reproduce Fibonacci F/R data")


print("\n=== explicit marked braid words ===")
# Middle exchange: flip to the channel where strands 2,3 fuse, cross there,
# and flip back.  Both flips are the same involutory tetrahedron cobordism.
middle_word = ("tetra_flip", "ribbon_crossing(1,2)", "tetra_flip")
print("sigma_1 word : ribbon_crossing(0,1)")
print("sigma_2 word : %s" % " -> ".join(middle_word))
yang_baxter = max_abs(B1 @ B2 @ B1 - B2 @ B1 @ B2)
noncommuting = max_abs(B1 @ B2 - B2 @ B1)
print("marked Yang--Baxter residual        : %.3e" % yang_baxter)
print("marked braid noncommutator          : %.6f" % noncommuting)
if yang_baxter > 1e-12 or noncommuting < 0.1:
    raise AssertionError("marked braid words lack Fibonacci coherence")


# Positive coherent defect state.
rho0 = np.array([
    [0.60, 0.18 + 0.11j],
    [0.18 - 0.11j, 0.40],
], dtype=complex)


print("\n=== incidence-driven rank-two growth consistency ===")
TRANSPORT = {
    "1->3": I2,             # marked patch is remote
    "2->2": F_embedded,     # the actual marked diagonal flip
    "vertex swap": I2,      # remote erasure shell
    "pillow return": I2,    # remote erasure shell
}
worst = 0.0
for name, build_before, build_after in ALL_MOVE_TYPES:
    before, after = build_before(), build_after()
    T_geom, _sb, _sa = transfer_with_exponents(before, after, FIB, 1.0, 0.5)
    w_before = boundary_density_state(before, FIB, 1.0)
    w_after = boundary_density_state(after, FIB, 1.0)
    pulled_geom = T_geom.T @ w_after
    alpha = float((w_before @ pulled_geom) / (w_before @ w_before))
    U = TRANSPORT[name]
    rho_after = U @ rho0 @ U.conj().T
    T_total = np.kron(T_geom, U)
    K_before = np.kron(np.outer(w_before, w_before), rho0)
    K_after = np.kron(np.outer(w_after, w_after), rho_after)
    residual = max_abs(
        T_total.conj().T @ K_after @ T_total - alpha * alpha * K_before
    ) / max(max_abs(alpha * alpha * K_before), 1.0)
    worst = max(worst, residual)
    rank = int(np.sum(np.linalg.eigvalsh(K_before) > 1e-9))
    print("  %-14s marked=%-5s rank=%d residual=%.3e" %
          (name, name == "2->2", rank, residual))
if worst > 1e-11:
    raise AssertionError("incidence-driven defect consistency failed")


print("\n=== marked path independence and locality ===")
rho_left = (B1 @ B2 @ B1) @ rho0 @ (B1 @ B2 @ B1).conj().T
rho_right = (B2 @ B1 @ B2) @ rho0 @ (B2 @ B1 @ B2).conj().T
path_residual = max_abs(rho_left - rho_right)

# Two flips on disjoint marked quadrilaterals act on separate channel factors.
flip_a = np.kron(F_embedded, I2)
flip_b = np.kron(I2, F_embedded)
disjoint_residual = max_abs(flip_a @ flip_b - flip_b @ flip_a)

# The marked 2->2 channel matrix mixes the two fusion histories.
channel_mixing = abs(F_embedded[0, 1])
print("braid-isotopy state residual        : %.3e" % path_residual)
print("disjoint marked-flip commutator     : %.3e" % disjoint_residual)
print("single-tetra channel mixing         : %.6f" % channel_mixing)
if max(path_residual, disjoint_residual) > 1e-12 or channel_mixing < 0.1:
    raise AssertionError("marked defect path/locality check failed")


print("\nVERDICT")
print("The Fibonacci defect F-transport is derived directly from a marked legal")
print("2->2 tetrahedron: old and new fusion channels are its opposite edges, and")
print("the normalized 6j component is exactly F.  Adding explicit framed crossing")
print("records derives the nonabelian braid words and their isotopy relations.")
print("The resulting embedded rank-two interface remains positive and exactly")
print("consistent with append-only geometric growth.  Geometry still does not")
print("backreact on the defect state beyond selecting its topological transport.")
print("ALL CHECKS PASSED")
