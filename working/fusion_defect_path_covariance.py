"""Pentagon and locality gate for geometry-controlled Fibonacci defects.

The first backreaction witness used a resolved tetrahedron closure ``r`` to
control a defect-qubit rotation.  Pullback consistency alone cannot decide
whether that rule is intrinsic: two legal reassociation paths may reach the
same marked boundary.  Here we put the coupling on the smallest complete
coherence cell, the Fibonacci pentagon for four tau labels.

For every nonzero associator entry we retain its six-edge tetrahedron closure

    (e, a, d, b, c, f),

where e and f are the old and new intermediate channels of
``((a b) c -> a (b c))`` with total d.  The coupled entry is

    F[f,e] exp(i theta q(r) sigma_z).

We test the closure charge used by ``fusion_defect_backreaction.py``, solve
the complete 15-closure x su(2) infinitesimal pentagon system, and compare its
kernel with multiplicity-free trivalent-vertex gauge coboundaries.
"""

from __future__ import annotations

import contextlib
import io
import runpy
from pathlib import Path

import numpy as np


HERE = Path(__file__).resolve().parent
with contextlib.redirect_stdout(io.StringIO()):
    t3 = runpy.run_path(str(HERE / "fusion_t3_bc.py"))
    selection = runpy.run_path(str(HERE / "fusion_selection_general.py"))

VAC, TAU = t3["VAC"], t3["TAU"]
associators = t3["associators"]
RAW_CLOSURES = selection["RAW_CLOSURES"]
RAW_NUMBER = selection["RAW_NUMBER"]
svd_decision = selection["svd_decision"]

I2 = np.eye(2, dtype=complex)
PAULIS = (
    np.array([[0, 1], [1, 0]], dtype=complex),
    np.array([[0, -1j], [1j, 0]], dtype=complex),
    np.array([[1, 0], [0, -1]], dtype=complex),
)


def max_abs(value):
    return float(np.max(np.abs(value)))


def local_closure(a, b, c, total, old, new):
    """K4 order compatible with the four fusion admissibility triangles."""
    closure = (old, a, total, b, c, new)
    if closure not in RAW_NUMBER:
        raise AssertionError("associator produced an unsupported tetrahedron")
    return closure


def pentagon_data(a, b, c, d, total):
    """Return bases, associators, and one closure for each supported entry."""
    bases, edges = associators(a, b, c, d, total)
    A, B, C, D, E = bases
    closures = {}

    # A -> B: ((e c) d) -> (e (c d)), total z.
    table = np.empty(edges[(0, 1)].shape, dtype=object)
    for s, (e, f) in enumerate(A):
        for t, (ep, g) in enumerate(B):
            if abs(edges[(0, 1)][t, s]) > 1e-14:
                if ep != e:
                    raise AssertionError("A->B spectator channel changed")
                table[t, s] = local_closure(e, c, d, total, f, g)
    closures[(0, 1)] = table

    # B -> C: ((a b) g) -> (a (b g)), total z.
    table = np.empty(edges[(1, 2)].shape, dtype=object)
    for s, (e, g) in enumerate(B):
        for t, (gp, h) in enumerate(C):
            if abs(edges[(1, 2)][t, s]) > 1e-14:
                if gp != g:
                    raise AssertionError("B->C spectator channel changed")
                table[t, s] = local_closure(a, b, g, total, e, h)
    closures[(1, 2)] = table

    # A -> D: ((a b) c) -> (a (b c)), total f; d is a spectator.
    table = np.empty(edges[(0, 3)].shape, dtype=object)
    for s, (e, f) in enumerate(A):
        for t, (i, k) in enumerate(D):
            if abs(edges[(0, 3)][t, s]) > 1e-14:
                if k != f:
                    raise AssertionError("A->D spectator channel changed")
                table[t, s] = local_closure(a, b, c, f, e, i)
    closures[(0, 3)] = table

    # D -> E: ((a i) d) -> (a (i d)), total z.
    table = np.empty(edges[(3, 4)].shape, dtype=object)
    for s, (i, k) in enumerate(D):
        for t, (ip, j) in enumerate(E):
            if abs(edges[(3, 4)][t, s]) > 1e-14:
                if ip != i:
                    raise AssertionError("D->E spectator channel changed")
                table[t, s] = local_closure(a, i, d, total, k, j)
    closures[(3, 4)] = table

    # E -> C: ((b c) d) -> (b (c d)), total j; a is a spectator.
    table = np.empty(edges[(4, 2)].shape, dtype=object)
    for s, (i, j) in enumerate(E):
        for t, (g, h) in enumerate(C):
            if abs(edges[(4, 2)][t, s]) > 1e-14:
                if h != j:
                    raise AssertionError("E->C spectator channel changed")
                table[t, s] = local_closure(b, c, d, j, i, g)
    closures[(4, 2)] = table
    return bases, edges, closures


def block_edge(U, closure_table, rotations):
    """Lift a scalar associator to geometry tensor defect blocks."""
    out = np.zeros((2 * U.shape[0], 2 * U.shape[1]), dtype=complex)
    for target in range(U.shape[0]):
        for source in range(U.shape[1]):
            if abs(U[target, source]) < 1e-14:
                continue
            closure = closure_table[target, source]
            block = U[target, source] * rotations(closure)
            out[2 * target:2 * target + 2, 2 * source:2 * source + 2] = block
    return out


def lifted_pentagon(a, b, c, d, total, rotations):
    _bases, edges, closures = pentagon_data(a, b, c, d, total)
    lifted = {
        edge: block_edge(U, closures[edge], rotations)
        for edge, U in edges.items()
    }
    upper = lifted[(1, 2)] @ lifted[(0, 1)]
    lower = lifted[(4, 2)] @ lifted[(3, 4)] @ lifted[(0, 3)]
    return upper, lower, edges, closures


def all_pentagon_cells():
    cells = []
    for a in (VAC, TAU):
        for b in (VAC, TAU):
            for c in (VAC, TAU):
                for d in (VAC, TAU):
                    for total in (VAC, TAU):
                        bases, _edges = associators(a, b, c, d, total)
                        if all(len(basis) for basis in bases):
                            cells.append((a, b, c, d, total))
    return tuple(cells)


ALL_CELLS = all_pentagon_cells()


print("=== typed Fibonacci pentagon ===")
baseline_residuals = []
for total in (VAC, TAU):
    upper, lower, _edges, _closures = lifted_pentagon(
        TAU, TAU, TAU, TAU, total, lambda _r: I2
    )
    residual = max_abs(upper - lower)
    baseline_residuals.append(residual)
    print("  total=%-3s dimension=%d baseline residual=%.3e" %
          ("1" if total == VAC else "tau", upper.shape[0] // 2, residual))
if max(baseline_residuals) > 1e-12:
    raise AssertionError("typed uncoupled pentagon does not close")
global_baseline = []
used_closures = set()
for cell in ALL_CELLS:
    upper, lower, _edges, closures = lifted_pentagon(*cell, lambda _r: I2)
    global_baseline.append(max_abs(upper - lower))
    for table in closures.values():
        for closure in table.ravel():
            if closure is not None:
                used_closures.add(closure)
print("  all labeled cells / closures      : %d / %d" %
      (len(ALL_CELLS), len(used_closures)))
print("  all-cell worst baseline residual  : %.3e" % max(global_baseline))
if len(used_closures) != len(RAW_CLOSURES) or max(global_baseline) > 1e-12:
    raise AssertionError("full pentagon family lacks closure coverage or coherence")


print("\n=== current backreaction rule on the pentagon ===")
theta = 0.35
Z = PAULIS[2]


def geometry_charge(closure):
    # Exactly the local closure observable used in the first witness.
    return sum(closure) - 4


def current_rotation(closure):
    phase = theta * geometry_charge(closure)
    return np.diag([np.exp(1j * phase), np.exp(-1j * phase)])


current_residuals = []
current_kernel_residuals = []
rho_terminal = np.array([
    [0.60, 0.18 + 0.11j],
    [0.18 - 0.11j, 0.40],
], dtype=complex)
for total in (VAC, TAU):
    upper, lower, _edges, _closures = lifted_pentagon(
        TAU, TAU, TAU, TAU, total, current_rotation
    )
    residual = max_abs(upper - lower)
    relative = residual / max(max_abs(upper), max_abs(lower), 1.0)
    current_residuals.append(relative)
    terminal_kernel = np.kron(np.eye(upper.shape[0] // 2), rho_terminal)
    pulled_upper = upper.conj().T @ terminal_kernel @ upper
    pulled_lower = lower.conj().T @ terminal_kernel @ lower
    kernel_relative = max_abs(pulled_upper - pulled_lower) / max(
        max_abs(pulled_upper), max_abs(pulled_lower), 1.0
    )
    current_kernel_residuals.append(kernel_relative)
    print("  total=%-3s relative coupled residual=%.6e" %
          ("1" if total == VAC else "tau", relative))
    print("             pulled-kernel residual=%.6e" % kernel_relative)
if max(current_residuals) < 1e-5:
    raise AssertionError("the selected coupling unexpectedly passed the pentagon")
if max(current_kernel_residuals) < 1e-5:
    raise AssertionError("transfer holonomy is invisible to the positive kernel")
global_current = []
for cell in ALL_CELLS:
    upper, lower, _edges, _closures = lifted_pentagon(*cell, current_rotation)
    global_current.append(max_abs(upper - lower))
print("  all-cell worst coupled residual   : %.6e" % max(global_current))


print("\n=== finite one-parameter holonomy scan ===")


def worst_q_residual(angle):
    def rotation(closure):
        phase = angle * geometry_charge(closure)
        return np.diag([np.exp(1j * phase), np.exp(-1j * phase)])

    return max(
        max_abs(upper - lower)
        for cell in ALL_CELLS
        for upper, lower, _edges, _closures in
        (lifted_pentagon(*cell, rotation),)
    )


special_angles = (0.0, 0.5 * np.pi, np.pi, 1.5 * np.pi, 2.0 * np.pi)
special_residuals = tuple(worst_q_residual(angle) for angle in special_angles)
grid_angles = np.linspace(0.0, 2.0 * np.pi, 721)
grid_residuals = np.array([worst_q_residual(angle) for angle in grid_angles])
interior = [
    (grid_angles[index], grid_residuals[index])
    for index in range(1, len(grid_angles) - 1)
    if grid_residuals[index] <= grid_residuals[index - 1]
    and grid_residuals[index] <= grid_residuals[index + 1]
]
zeros = [(angle, residual) for angle, residual in interior if residual < 1e-10]
print("special-angle residuals            : %s" %
      ", ".join("%.3e" % value for value in special_residuals))
print("interior grid minima / zeros       : %d / %d" % (len(interior), len(zeros)))
if special_residuals[0] > 1e-12 or special_residuals[-1] > 1e-12:
    raise AssertionError("period endpoints do not recover the uncoupled law")
if any(abs(angle - np.pi) > 1e-8 for angle, _residual in zeros):
    raise AssertionError("unexpected isolated exact q-coupling on the scan")


print("\n=== complete infinitesimal su(2) pentagon classification ===")


def derivative_edge(U, closure_table, closure_number, pauli):
    return block_edge(
        U,
        closure_table,
        lambda closure: 1j * pauli if RAW_NUMBER[closure] == closure_number
        else np.zeros((2, 2), dtype=complex),
    )


columns = []
for closure_number in range(len(RAW_CLOSURES)):
    for pauli in PAULIS:
        sector_derivatives = []
        for cell in ALL_CELLS:
            _bases, edges, closures = pentagon_data(*cell)
            base = {
                edge: block_edge(U, closures[edge], lambda _r: I2)
                for edge, U in edges.items()
            }
            deriv = {
                edge: derivative_edge(U, closures[edge], closure_number, pauli)
                for edge, U in edges.items()
            }
            d_upper = (
                deriv[(1, 2)] @ base[(0, 1)]
                + base[(1, 2)] @ deriv[(0, 1)]
            )
            d_lower = (
                deriv[(4, 2)] @ base[(3, 4)] @ base[(0, 3)]
                + base[(4, 2)] @ deriv[(3, 4)] @ base[(0, 3)]
                + base[(4, 2)] @ base[(3, 4)] @ deriv[(0, 3)]
            )
            sector_derivatives.append((d_upper - d_lower).ravel())
        value = np.concatenate(sector_derivatives)
        columns.append(np.concatenate((value.real, value.imag)))

linear_system = np.column_stack(columns)
rank, nullity, singular, null_basis = svd_decision(linear_system)
print("constraint shape/rank/nullity       : %s / %d / %d" %
      (linear_system.shape, rank, nullity))
print("smallest nonzero singular values    : %s" %
      ", ".join("%.3e" % value for value in singular[max(0, rank - 4):rank]))


print("\n=== trivalent-gauge coboundaries ===")
VERTICES = tuple(
    (a, b, c)
    for a in (VAC, TAU)
    for b in (VAC, TAU)
    for c in t3["outcomes"](a, b)
)
VERTEX_NUMBER = {vertex: number for number, vertex in enumerate(VERTICES)}


def scalar_coboundary_matrix():
    """delta g for F^{abc}_d[e,f] in the chosen convention."""
    matrix = np.zeros((len(RAW_CLOSURES), len(VERTICES)))
    for row, closure in enumerate(RAW_CLOSURES):
        e, a, d, b, c, f = closure
        terms = (
            ((b, c, f), +1.0),
            ((a, f, d), +1.0),
            ((a, b, e), -1.0),
            ((e, c, d), -1.0),
        )
        for vertex, sign in terms:
            matrix[row, VERTEX_NUMBER[vertex]] += sign
    return matrix


coboundary = scalar_coboundary_matrix()
coboundary_rank = int(np.linalg.matrix_rank(coboundary, tol=1e-10))
gauge_vectors = []
for pauli_number in range(3):
    for vertex_number in range(len(VERTICES)):
        vector = np.zeros(len(RAW_CLOSURES) * 3)
        for closure_number in range(len(RAW_CLOSURES)):
            vector[3 * closure_number + pauli_number] = coboundary[
                closure_number, vertex_number
            ]
        gauge_vectors.append(vector)
gauge_matrix = np.column_stack(gauge_vectors)
gauge_rank = int(np.linalg.matrix_rank(gauge_matrix, tol=1e-10))
gauge_residual = max_abs(linear_system @ gauge_matrix)
projector = null_basis @ null_basis.T if nullity else np.zeros((45, 45))
gauge_projection = max_abs(projector @ gauge_matrix - gauge_matrix)
physical_nullity = nullity - gauge_rank
print("fusion vertices / scalar gauge rank : %d / %d" %
      (len(VERTICES), coboundary_rank))
print("su(2) gauge rank / residual         : %d / %.3e" %
      (gauge_rank, gauge_residual))
print("gauge-nullspace projection residual : %.3e" % gauge_projection)
print("infinitesimal non-gauge nullity      : %d" % physical_nullity)
if gauge_residual > 1e-10 or gauge_projection > 1e-8:
    raise AssertionError("trivalent gauge coboundaries failed the pentagon")
if physical_nullity < 0:
    raise AssertionError("gauge rank exceeds the pentagon nullity")


print("\n=== exact finite-field rank certificate ===")
sixj_mod = selection["sixj_mod"]
mod_power = selection["mod_power"]
SparseRowSpace = selection["SparseRowSpace"]


def modular_edges(cell, t, prime):
    """Reconstruct the normalized Fibonacci associators in F_p."""
    _bases, float_edges, closures = pentagon_data(*cell)
    edges = {}
    for edge, float_edge in float_edges.items():
        matrix = np.zeros(float_edge.shape, dtype=object)
        for target in range(float_edge.shape[0]):
            for source in range(float_edge.shape[1]):
                if abs(float_edge[target, source]) < 1e-14:
                    continue
                closure = closures[edge][target, source]
                old, new = closure[0], closure[5]
                dimension_sqrt = mod_power(t, old + new, prime)
                matrix[target, source] = (
                    dimension_sqrt * sixj_mod(closure, t, prime)
                ) % prime
        edges[edge] = matrix
    return edges, closures


def modular_scalar_rank(t, prime):
    rows = []
    worst_baseline = 0
    for cell in ALL_CELLS:
        edges, closures = modular_edges(cell, t, prime)
        upper = (edges[(1, 2)] @ edges[(0, 1)]) % prime
        lower = (
            edges[(4, 2)] @ edges[(3, 4)] @ edges[(0, 3)]
        ) % prime
        difference = (upper - lower) % prime
        worst_baseline = max(worst_baseline, max(map(int, difference.ravel())))

        derivatives = []
        for closure_number in range(len(RAW_CLOSURES)):
            deriv = {}
            for edge, matrix in edges.items():
                dmatrix = np.zeros(matrix.shape, dtype=object)
                table = closures[edge]
                for target in range(matrix.shape[0]):
                    for source in range(matrix.shape[1]):
                        closure = table[target, source]
                        if (closure is not None
                                and RAW_NUMBER[closure] == closure_number):
                            dmatrix[target, source] = matrix[target, source]
                deriv[edge] = dmatrix
            d_upper = (
                deriv[(1, 2)] @ edges[(0, 1)]
                + edges[(1, 2)] @ deriv[(0, 1)]
            ) % prime
            d_lower = (
                deriv[(4, 2)] @ edges[(3, 4)] @ edges[(0, 3)]
                + edges[(4, 2)] @ deriv[(3, 4)] @ edges[(0, 3)]
                + edges[(4, 2)] @ edges[(3, 4)] @ deriv[(0, 3)]
            ) % prime
            derivatives.append((d_upper - d_lower) % prime)
        for target in range(upper.shape[0]):
            for source in range(upper.shape[1]):
                row = {
                    closure_number: int(derivatives[closure_number][target, source])
                    for closure_number in range(len(RAW_CLOSURES))
                    if int(derivatives[closure_number][target, source]) % prime
                }
                if row:
                    rows.append(row)

    if worst_baseline:
        raise AssertionError("modular Fibonacci pentagon did not close")
    space = SparseRowSpace(prime)
    for row in rows:
        space.add(row)
    for row in rows:
        for vertex_number in range(len(VERTICES)):
            value = sum(
                coefficient * int(coboundary[column, vertex_number])
                for column, coefficient in row.items()
            ) % prime
            if value:
                raise AssertionError("integer gauge witness failed modulo prime")
    return space.rank, len(RAW_CLOSURES) - space.rank


modular_results = []
for prime in (101, 181):
    roots = [
        value for value in range(1, prime)
        if (value ** 4 - value ** 2 - 1) % prime == 0
    ]
    if len(roots) != 4:
        raise AssertionError("finite-field certificate prime does not split Fib")
    for t in roots:
        decision = modular_scalar_rank(t, prime)
        modular_results.append((prime, t, decision))
        print("  F_%-3d t=%-3d scalar rank/nullity %d/%d; su(2) %d/%d" %
              (prime, t, decision[0], decision[1],
               3 * decision[0], 3 * decision[1]))
if any(decision != (12, 3) for _prime, _t, decision in modular_results):
    raise AssertionError("exact pentagon rank depends on field embedding")


q_vector = np.array([geometry_charge(closure) for closure in RAW_CLOSURES], dtype=float)
q_fit, *_ = np.linalg.lstsq(coboundary, q_vector, rcond=None)
q_gauge_residual = max_abs(coboundary @ q_fit - q_vector)
q_lift = np.zeros(45)
q_lift[2::3] = q_vector
q_linear_residual = max_abs(linear_system @ q_lift)
print("current q gauge-fit residual        : %.6e" % q_gauge_residual)
print("current q linear pentagon residual  : %.6e" % q_linear_residual)
if q_linear_residual < 1e-8:
    raise AssertionError("current q should be rejected already at first order")


print("\n=== exact exponentiation of a pure-gauge direction ===")
gauge_seed = np.array([0.0, 0.17, -0.23, 0.31, -0.11])
h_gauge = coboundary @ gauge_seed


def gauge_rotation(closure):
    phase = h_gauge[RAW_NUMBER[closure]]
    return np.diag([np.exp(1j * phase), np.exp(-1j * phase)])


gauge_exact_residuals = []
for total in (VAC, TAU):
    upper, lower, _edges, _closures = lifted_pentagon(
        TAU, TAU, TAU, TAU, total, gauge_rotation
    )
    gauge_exact_residuals.append(max_abs(upper - lower))
for cell in ALL_CELLS:
    upper, lower, _edges, _closures = lifted_pentagon(*cell, gauge_rotation)
    gauge_exact_residuals.append(max_abs(upper - lower))
print("exact abelian gauge worst residual  : %.3e" %
      max(gauge_exact_residuals))
if max(gauge_exact_residuals) > 1e-11:
    raise AssertionError("an abelian trivalent coboundary did not exponentiate")


print("\n=== independent marked-square locality ===")
# Two edge-disjoint patches must carry distinct local defect factors.  Their
# controlled rotations then commute exactly.  If both are instead made to
# touch one global qubit, even two representative closure values fail the
# independent-event square; this diagnoses the required locality typing.
q_a, q_b = 1, 2
u_a = np.diag([np.exp(1j * theta * q_a), np.exp(-1j * theta * q_a)]) @ t3["F_NONTRIVIAL"]
u_b = np.diag([np.exp(1j * theta * q_b), np.exp(-1j * theta * q_b)]) @ t3["F_NONTRIVIAL"]
shared_qubit_residual = max_abs(u_a @ u_b - u_b @ u_a)
separate_a = np.kron(u_a, I2)
separate_b = np.kron(I2, u_b)
separate_residual = max_abs(separate_a @ separate_b - separate_b @ separate_a)
print("shared-global-qubit commutator      : %.6e" % shared_qubit_residual)
print("separate-local-factor commutator    : %.3e" % separate_residual)
if shared_qubit_residual < 1e-5 or separate_residual > 1e-12:
    raise AssertionError("independent-square locality discriminator failed")


print("\nVERDICT")
print("The original closure charge gives genuine geometry/defect response but")
print("fails the first complete Fibonacci pentagon, already at first order.")
if physical_nullity == 0:
    print("Every infinitesimal closure-local su(2) coupling that survives this cell")
    print("is a trivalent fusion-basis coboundary, hence gauge rather than physical")
    print("backreaction.  Commuting coboundaries exponentiate and close exactly.")
else:
    print("The cell leaves %d non-gauge infinitesimal directions for nonlinear tests." %
          physical_nullity)
print("Independent patches must act on local defect factors, not one global qubit.")
print("ALL CHECKS PASSED")
