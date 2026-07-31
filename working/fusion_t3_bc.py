"""T3, smallest categorical Bell-causality decision: Fibonacci F-descent.

The scalar Bell-causality normal form from qsg_core survives unchanged on a
*resolved supported web*: a nonzero event component is gauge times a function
of its read closure.  The new categorical question is whether such a closure
read descends through reassociation gauge.

This script decides the first nontrivial instance exactly (up to floating
roundoff): four tau charges, all five binary parenthesizations, at fixed total
charge 1 or tau.  It constructs every elementary associator from the standard
Fibonacci F-symbol, checks the pentagon, and solves two naturality problems.

  diagonal reads:
      U_T'T diag(x_T) = diag(x_T') U_T'T

  general channel operators:
      U_T'T X_T = X_T' U_T'T.

Result: at each fixed total charge the F-support graph is connected.  Hence a
read that is diagonal in every fusion-tree basis is scalar.  With both total
charges present there are exactly two freedoms, one per conserved total
charge.  General (non-diagonal) natural operator families do not collapse:
their dimensions are dim(V_z)^2 = 4 and 9.

Interpretation for categorical BC: an intrinsic multiplicative scalar factor
cannot read a basis-dependent internal Fibonacci channel while also treating
F-related logs as gauge.  Persistent diagonal data must label a genuine
superselection/defect sector.  Alternatively the law must be tensor/operator
valued and transform by F-conjugacy rather than remain diagonal.

This is not yet the full causal spectator web.  It is the necessary F-descent
gate that any proposed categorical BC normal form must pass.
"""

import itertools
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from z4core import Checks


chk = Checks("fusion_t3_bc: Fibonacci diagonal reads descend only by total charge")

VAC, TAU = 0, 1
LABELS = (VAC, TAU)
phi = (1.0 + np.sqrt(5.0)) / 2.0
F_NONTRIVIAL = np.array(
    [[1.0 / phi, 1.0 / np.sqrt(phi)],
     [1.0 / np.sqrt(phi), -1.0 / phi]],
    dtype=float,
)


def outcomes(a, b):
    if a == VAC:
        return (b,)
    if b == VAC:
        return (a,)
    return (VAC, TAU)


def admissible(a, b, c):
    return c in outcomes(a, b)


def f_basis(a, b, c, total, side):
    """Intermediate labels for ((a b)c) or (a(b c))."""
    if side == "left":
        return tuple(x for x in LABELS if admissible(a, b, x) and admissible(x, c, total))
    if side == "right":
        return tuple(x for x in LABELS if admissible(b, c, x) and admissible(a, x, total))
    raise ValueError(side)


def f_matrix(a, b, c, total):
    """Rows are right-associated channels; columns are left-associated."""
    left = f_basis(a, b, c, total, "left")
    right = f_basis(a, b, c, total, "right")
    if len(left) != len(right):
        raise AssertionError("associator source and target dimensions differ")
    if len(left) == 1:
        return np.ones((1, 1)), left, right
    if (a, b, c, total) != (TAU, TAU, TAU, TAU):
        raise AssertionError("unexpected multidimensional Fibonacci F-block")
    # Standard display has left channels as rows and right channels as
    # columns.  It is symmetric, so the target-row/source-column convention
    # is numerically identical.
    return F_NONTRIVIAL.copy(), left, right


TREE_NAMES = ("A=(((ab)c)d)", "B=((ab)(cd))", "C=(a(b(cd)))",
              "D=((a(bc))d)", "E=(a((bc)d))")


def tree_bases(a, b, c, d, total):
    A = tuple(
        (e, f)
        for e in outcomes(a, b)
        for f in outcomes(e, c)
        if admissible(f, d, total)
    )
    B = tuple(
        (e, g)
        for e in outcomes(a, b)
        for g in outcomes(c, d)
        if admissible(e, g, total)
    )
    C = tuple(
        (g, h)
        for g in outcomes(c, d)
        for h in outcomes(b, g)
        if admissible(a, h, total)
    )
    D = tuple(
        (i, k)
        for i in outcomes(b, c)
        for k in outcomes(a, i)
        if admissible(k, d, total)
    )
    E = tuple(
        (i, j)
        for i in outcomes(b, c)
        for j in outcomes(i, d)
        if admissible(a, j, total)
    )
    return (A, B, C, D, E)


def associators(a, b, c, d, total):
    """Return target-row/source-column matrices for the pentagon edges."""
    bases = tree_bases(a, b, c, d, total)
    A, B, C, D, E = bases

    U_BA = np.zeros((len(B), len(A)))
    for sc, (e, f) in enumerate(A):
        block, left, right = f_matrix(e, c, d, total)
        for tr, (ep, g) in enumerate(B):
            if ep == e:
                U_BA[tr, sc] = block[right.index(g), left.index(f)]

    U_CB = np.zeros((len(C), len(B)))
    for sc, (e, g) in enumerate(B):
        block, left, right = f_matrix(a, b, g, total)
        for tr, (gp, h) in enumerate(C):
            if gp == g:
                U_CB[tr, sc] = block[right.index(h), left.index(e)]

    U_DA = np.zeros((len(D), len(A)))
    for sc, (e, f) in enumerate(A):
        block, left, right = f_matrix(a, b, c, f)
        for tr, (i, k) in enumerate(D):
            if k == f:
                U_DA[tr, sc] = block[right.index(i), left.index(e)]

    U_ED = np.zeros((len(E), len(D)))
    for sc, (i, k) in enumerate(D):
        block, left, right = f_matrix(a, i, d, total)
        for tr, (ip, j) in enumerate(E):
            if ip == i:
                U_ED[tr, sc] = block[right.index(j), left.index(k)]

    U_CE = np.zeros((len(C), len(E)))
    for sc, (i, j) in enumerate(E):
        block, left, right = f_matrix(b, c, d, j)
        for tr, (g, h) in enumerate(C):
            if h == j:
                U_CE[tr, sc] = block[right.index(g), left.index(i)]

    return bases, {
        (0, 1): U_BA,
        (1, 2): U_CB,
        (0, 3): U_DA,
        (3, 4): U_ED,
        (4, 2): U_CE,
    }


def matrix_rank(matrix, tol=1e-10):
    return int(np.linalg.matrix_rank(matrix, tol=tol)) if matrix.size else 0


def diagonal_naturality_dimension(bases, edges):
    """Solve U diag(x_source) = diag(x_target) U."""
    offsets = np.cumsum((0,) + tuple(len(basis) for basis in bases))
    rows = []
    for (source, target), U in edges.items():
        for t in range(U.shape[0]):
            for s in range(U.shape[1]):
                if abs(U[t, s]) > 1e-14:
                    row = np.zeros(offsets[-1])
                    row[offsets[source] + s] += U[t, s]
                    row[offsets[target] + t] -= U[t, s]
                    rows.append(row)
    A = np.array(rows)
    return offsets[-1] - matrix_rank(A), A


def full_naturality_dimension(bases, edges):
    """Solve U X_source = X_target U for one full matrix per tree."""
    dims = tuple(len(basis) for basis in bases)
    block_sizes = tuple(dim * dim for dim in dims)
    offsets = np.cumsum((0,) + block_sizes)
    rows = []
    for (source, target), U in edges.items():
        ds, dt = dims[source], dims[target]
        assert ds == dt
        for r in range(dt):
            for c in range(ds):
                row = np.zeros(offsets[-1])
                # (U X_source)[r,c]
                for k in range(ds):
                    row[offsets[source] + k * ds + c] += U[r, k]
                # -(X_target U)[r,c]
                for k in range(dt):
                    row[offsets[target] + r * dt + k] -= U[k, c]
                rows.append(row)
    A = np.array(rows)
    return offsets[-1] - matrix_rank(A), A


def components_of_support(bases, edges):
    vertices = [(tree, state) for tree, basis in enumerate(bases) for state in range(len(basis))]
    parent = {vertex: vertex for vertex in vertices}

    def find(v):
        while parent[v] != v:
            parent[v] = parent[parent[v]]
            v = parent[v]
        return v

    def union(a, b):
        ra, rb = find(a), find(b)
        if ra != rb:
            parent[rb] = ra

    for (source, target), U in edges.items():
        for t, s in itertools.product(range(U.shape[0]), range(U.shape[1])):
            if abs(U[t, s]) > 1e-14:
                union((source, s), (target, t))
    return len({find(v) for v in vertices})


def audit_total(total):
    a = b = c = d = TAU
    bases, edges = associators(a, b, c, d, total)
    dims = tuple(len(basis) for basis in bases)
    expected_dim = 2 if total == VAC else 3
    chk.is_true(
        "all five tree bases have dimension %d [total=%s]" %
        (expected_dim, "1" if total == VAC else "tau"),
        dims == (expected_dim,) * 5,
        str(dims),
    )
    worst_unitarity = max(
        np.linalg.norm(U.T @ U - np.eye(U.shape[1])) for U in edges.values()
    )
    chk.zero(
        "all elementary F moves unitary [total=%s]" % ("1" if total == VAC else "tau"),
        worst_unitarity,
    )
    upper = edges[(1, 2)] @ edges[(0, 1)]
    lower = edges[(4, 2)] @ edges[(3, 4)] @ edges[(0, 3)]
    pentagon_residual = np.linalg.norm(upper - lower)
    chk.zero(
        "pentagon closes [total=%s]" % ("1" if total == VAC else "tau"),
        pentagon_residual,
    )

    component_count = components_of_support(bases, edges)
    diagonal_dim, diagonal_system = diagonal_naturality_dimension(bases, edges)
    full_dim, full_system = full_naturality_dimension(bases, edges)
    chk.near(
        "F-support graph connected [total=%s]" % ("1" if total == VAC else "tau"),
        component_count,
        1,
        tol=0.1,
    )
    chk.near(
        "diagonal natural reads are scalar [total=%s]" % ("1" if total == VAC else "tau"),
        diagonal_dim,
        1,
        tol=0.1,
    )
    chk.near(
        "general natural operators retain dim(V)^2 [total=%s]" %
        ("1" if total == VAC else "tau"),
        full_dim,
        expected_dim ** 2,
        tol=0.1,
    )
    return {
        "bases": bases,
        "edges": edges,
        "dimension": expected_dim,
        "diagonal_dim": diagonal_dim,
        "full_dim": full_dim,
        "diagonal_system": diagonal_system,
        "full_system": full_system,
        "upper": upper,
        "lower": lower,
    }


print("\n=== A. resolve all five four-tau fusion trees and the pentagon ===")
vacuum = audit_total(VAC)
tau = audit_total(TAU)


print("\n=== B. distinguish matrix coherence from pathwise scalar products ===")
# In the three-dimensional total-tau sector, at least one matrix element of
# one side receives multiple nonzero intermediate-channel contributions.
U_CB = tau["edges"][(1, 2)]
U_BA = tau["edges"][(0, 1)]
U_CE = tau["edges"][(4, 2)]
U_ED = tau["edges"][(3, 4)]
U_DA = tau["edges"][(0, 3)]
multi = []
for t in range(U_CB.shape[0]):
    for s in range(U_BA.shape[1]):
        terms = np.array([U_CB[t, k] * U_BA[k, s] for k in range(U_CB.shape[1])])
        nz = terms[np.abs(terms) > 1e-14]
        if len(nz) > 1:
            multi.append(("upper", t, s, nz, np.sum(nz)))
        terms = np.array([
            U_CE[t, e] * U_ED[e, d] * U_DA[d, s]
            for e in range(U_CE.shape[1])
            for d in range(U_DA.shape[0])
        ])
        nz = terms[np.abs(terms) > 1e-14]
        if len(nz) > 1:
            multi.append(("lower", t, s, nz, np.sum(nz)))
chk.is_true("pentagon amplitudes contain genuine sums over channels", bool(multi))
if multi:
    side0, t0, s0, terms0, total0 = multi[0]
    print("  example %s path (%d -> %d): terms=%s, sum=%.12g" %
          (side0, s0, t0, np.array2string(terms0, precision=6), total0))
    chk.greater(
        "no single scalar path equals the coherent matrix element",
        min(abs(term - total0) for term in terms0),
        1e-3,
    )


print("\n=== C. combine total-charge sectors ===")
combined_diagonal_dim = vacuum["diagonal_dim"] + tau["diagonal_dim"]
combined_full_dim = vacuum["full_dim"] + tau["full_dim"]
chk.near("diagonal reads have one freedom per conserved total charge",
         combined_diagonal_dim, 2, tol=0.1)
chk.near("general natural operator families retain 4+9 dimensions",
         combined_full_dim, 13, tol=0.1)


print("\n=== D. a local F-commutant is not the Drinfeld center ===")


def commutant_dimension(matrices):
    dim = matrices[0].shape[0]
    columns = []
    for row in range(dim):
        for col in range(dim):
            E = np.zeros((dim, dim))
            E[row, col] = 1.0
            columns.append(np.concatenate([(E @ U - U @ E).reshape(-1) for U in matrices]))
    system = np.column_stack(columns)
    return dim * dim - matrix_rank(system)


local_f_commutant = commutant_dimension((F_NONTRIVIAL,))
chk.near("Comm(F_tau,tau,tau^tau) = span{I,F} has dimension two",
         local_f_commutant, 2, tol=0.1)

# Known sector counts used here as impossibility pins, not derived results:
# |Irr Z(Fib)|=4, while for an abelian pointed category Vec_G the quantum
# double has |G|^2 simple sectors.  Local reassociation sees only the |G|
# conserved total labels in the pointed case.  Therefore F-transport alone
# cannot be the structure whose simple sectors are the Drinfeld center.
FIB_CENTER_SECTORS = 4
Z2_TOTAL_CHARGES, Z2_CENTER_SECTORS = 2, 4
KLEIN_TOTAL_CHARGES, KLEIN_CENTER_SECTORS = 4, 16
chk.is_true("local Fibonacci F-commutant dimension is not its center-sector count",
            local_f_commutant != FIB_CENTER_SECTORS,
            "%d vs %d" % (local_f_commutant, FIB_CENTER_SECTORS))
chk.is_true("Vec_Z2 total-charge reads do not exhaust Z(Vec_Z2)",
            Z2_TOTAL_CHARGES != Z2_CENTER_SECTORS,
            "%d vs %d" % (Z2_TOTAL_CHARGES, Z2_CENTER_SECTORS))
chk.is_true("Vec_Klein total-charge reads do not exhaust Z(Vec_Klein)",
            KLEIN_TOTAL_CHARGES != KLEIN_CENTER_SECTORS,
            "%d vs %d" % (KLEIN_TOTAL_CHARGES, KLEIN_CENTER_SECTORS))


print("\n=== E. sector functions are not yet the constant-times-character torsion ===")
# A scalar assignment c_a to simple objects is a tensor automorphism of the
# identity only if c_1=1 and c_c=c_a*c_b whenever N_ab^c>0.  Fibonacci has
# tau*tau = 1 + tau, so c_tau^2=1 and c_tau^2=c_tau.  Nonzero c_tau is forced
# to 1: its universal grading, and hence its identity-functor torsion, is
# trivial even though there are two total-charge sectors.
roots4 = (1.0 + 0.0j, -1.0 + 0.0j, 1.0j, -1.0j)
fib_monoidal = [
    c_tau for c_tau in roots4
    if abs(c_tau * c_tau - 1.0) < 1e-12
    and abs(c_tau * c_tau - c_tau) < 1e-12
]
chk.near("Fibonacci monoidal scalar torsion is trivial", len(fib_monoidal), 1, tol=0.1)
chk.is_true("the unique Fibonacci tensor scalar has c_tau=1",
            abs(fib_monoidal[0] - 1.0) < 1e-12)
chk.is_true("two Fibonacci sector reads reduce to one monoidal torsion class",
            combined_diagonal_dim == 2 and len(fib_monoidal) == 1)

# Pointed anchors: the same fusion-composition equation is precisely the
# character equation chi(a*b)=chi(a)chi(b).
z2_characters = []
for c1 in roots4:
    values = (1.0 + 0.0j, c1)
    if all(abs(values[a ^ b] - values[a] * values[b]) < 1e-12
           for a, b in itertools.product(range(2), repeat=2)):
        z2_characters.append(values)
klein_characters = []
for c1, c2, c3 in itertools.product(roots4, repeat=3):
    values = (1.0 + 0.0j, c1, c2, c3)
    if all(abs(values[a ^ b] - values[a] * values[b]) < 1e-12
           for a, b in itertools.product(range(4), repeat=2)):
        klein_characters.append(values)
chk.near("Vec_Z2 monoidal scalar torsion recovers its two characters",
         len(z2_characters), 2, tol=0.1)
chk.near("Vec_Klein monoidal scalar torsion recovers its four characters",
         len(klein_characters), 4, tol=0.1)


chk.finish()
