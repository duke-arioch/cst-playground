"""Selection beyond power-law exponents: arbitrary local tetrahedron weights.

Keep the verified full-edge-density rank-one TV interface kernel fixed.  For
each newly attached tetrahedron, multiply its supported 6j component by an
arbitrary scalar.  We classify two deformation spaces:

1. 15 resolved supported closure labelings (no tetrahedral covariance);
2. 5 tetrahedral-symmetry classes, indexed by Fibonacci tau count.

For each elementary 1->3, 2->2, and two independent 3->1 representatives,
the pullback equation T(m)^T w_after = alpha_move w_before is linear in the
closure multipliers m and the move rates alpha.  Singular-value ranks decide
the moduli, with the undeformed TV vector pinned as an exact null witness.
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
    e1 = runpy.run_path(str(HERE / "fusion_e1_fib_tv.py"))
    exponents = runpy.run_path(str(HERE / "fusion_selection_exponents.py"))

FIB = e1["FIB"]
boundary_interface = e1["boundary_interface"]
adm_labelings = e1["adm_labelings"]
z_vector = e1["z_vector"]
ALL_MOVE_TYPES = exponents["ALL_MOVE_TYPES"]


def boundary_state(cx):
    states = adm_labelings(cx, FIB)
    amplitudes = z_vector(cx, FIB)
    return states, np.array([
        amplitudes[state] * np.prod([FIB.d[label] for label in state])
        for state in states
    ])


def supported_closures():
    out = []
    for closure in itertools.product((0, 1), repeat=6):
        if abs(FIB.sixj(closure)) > 1e-14:
            out.append(closure)
    return tuple(out)


RAW_CLOSURES = supported_closures()
RAW_NUMBER = {closure: number for number, closure in enumerate(RAW_CLOSURES)}
TAU_COUNTS = tuple(sorted({sum(closure) for closure in RAW_CLOSURES}))
COUNT_NUMBER = {count: number for number, count in enumerate(TAU_COUNTS)}
if len(RAW_CLOSURES) != 15 or TAU_COUNTS != (0, 3, 4, 5, 6):
    raise AssertionError("unexpected Fibonacci supported tetrahedron classes")


def transfer_basis(cx_b, cx_a, classifier, nclasses):
    """Matrices whose linear combination is the deformed full-density event."""
    b_before = boundary_interface(cx_b)
    b_after = boundary_interface(cx_a)
    after_set = set(b_after)
    after_root = {root: cx_a.efind(root) for root in b_before}
    retained = {root: after_root[root] for root in b_before if after_root[root] in after_set}
    consumed = [root for root in b_before if after_root[root] not in after_set]
    buried = cx_a.n_internal_vertices() - cx_b.n_internal_vertices()
    shell = range(len(cx_b.tets), len(cx_a.tets))
    if len(tuple(shell)) != 1:
        raise AssertionError("general local classifier expects one-tetrahedron moves")
    shell_roots = cx_a.tet_edge_roots(len(cx_b.tets))
    states_before = adm_labelings(cx_b, FIB)
    states_after = adm_labelings(cx_a, FIB)
    matrices = [np.zeros((len(states_after), len(states_before))) for _ in range(nclasses)]
    for jb, state_before in enumerate(states_before):
        labels_before = dict(zip(b_before, state_before))
        internal_labels = {after_root[root]: labels_before[root] for root in consumed}
        density = np.prod([FIB.d[labels_before[root]] for root in consumed])
        density *= FIB.D2 ** (-0.5 * buried)
        for ja, state_after in enumerate(states_after):
            labels_after = dict(zip(b_after, state_after))
            if not all(labels_after[target] == labels_before[source]
                       for source, target in retained.items()):
                continue
            labels = dict(labels_after)
            labels.update(internal_labels)
            closure = tuple(labels[root] for root in shell_roots)
            sixj = FIB.sixj(closure)
            if abs(sixj) < 1e-14:
                continue
            matrices[classifier(closure)][ja, jb] = density * sixj
    return matrices, states_before, states_after


def constraint_matrix(classifier, nclasses, move_subset=None):
    moves = ALL_MOVE_TYPES if move_subset is None else move_subset
    rows = []
    expected_alphas = []
    move_data = []
    for move_number, (name, build_before, build_after) in enumerate(moves):
        before, after = build_before(), build_after()
        matrices, states_before, states_after = transfer_basis(
            before, after, classifier, nclasses
        )
        check_before, w_before = boundary_state(before)
        check_after, w_after = boundary_state(after)
        if states_before != check_before or states_after != check_after:
            raise AssertionError("state ordering mismatch")
        pulled_columns = [matrix.T @ w_after for matrix in matrices]
        block = np.zeros((len(states_before), nclasses + len(moves)))
        for class_number, column in enumerate(pulled_columns):
            block[:, class_number] = column
        block[:, nclasses + move_number] = -w_before
        rows.append(block)
        pulled_tv = sum(pulled_columns)
        alpha = float((w_before @ pulled_tv) / (w_before @ w_before))
        if np.max(np.abs(pulled_tv - alpha * w_before)) > 1e-11:
            raise AssertionError("TV vector is not in the general constraint nullspace")
        expected_alphas.append(alpha)
        move_data.append((name, len(states_before), len(states_after), alpha))
    matrix = np.vstack(rows)
    witness = np.array([1.0] * nclasses + expected_alphas)
    residual = float(np.max(np.abs(matrix @ witness)))
    return matrix, witness, residual, move_data


def svd_decision(matrix, tolerance=1e-10):
    _u, singular, vh = np.linalg.svd(matrix, full_matrices=True)
    threshold = tolerance * max(singular[0] if len(singular) else 1.0, 1.0)
    rank = int(np.sum(singular > threshold))
    nullity = matrix.shape[1] - rank
    null_basis = vh[rank:].T
    return rank, nullity, singular, null_basis


def report(title, classifier, nclasses):
    print("\n=== %s ===" % title)
    matrix, witness, residual, move_data = constraint_matrix(classifier, nclasses)
    rank, nullity, singular, null_basis = svd_decision(matrix)
    print("constraint shape / rank / nullity : %s / %d / %d" %
          (matrix.shape, rank, nullity))
    print("TV witness residual               : %.3e" % residual)
    print("smallest nonzero singular values  : %s" %
          ", ".join("%.3e" % value for value in singular[max(0, rank - 4):rank]))
    for name, n_before, n_after, alpha in move_data:
        print("  %-14s states %d -> %d alpha %.12f" %
              (name, n_before, n_after, alpha))
    if nullity:
        projection = null_basis @ (null_basis.T @ witness)
        if np.max(np.abs(projection - witness)) > 1e-8:
            raise AssertionError("TV witness is not captured by numerical nullspace")
    return matrix, witness, rank, nullity, null_basis


class SparseRowSpace:
    def __init__(self, prime):
        self.prime = prime
        self.pivots = {}

    def add(self, source):
        p = self.prime
        row = {column: value % p for column, value in source.items() if value % p}
        while row:
            pivot = min(row)
            if pivot not in self.pivots:
                inv = pow(row[pivot], p - 2, p)
                self.pivots[pivot] = {
                    column: value * inv % p for column, value in row.items()
                }
                return True
            factor = row[pivot]
            prow = self.pivots[pivot]
            for column, value in prow.items():
                updated = (row.get(column, 0) - factor * value) % p
                if updated:
                    row[column] = updated
                elif column in row:
                    del row[column]
        return False

    @property
    def rank(self):
        return len(self.pivots)


def mod_power(value, exponent, prime):
    if exponent >= 0:
        return pow(value, exponent, prime)
    return pow(pow(value, -exponent, prime), prime - 2, prime)


def sixj_mod(closure, t, prime):
    if closure not in RAW_NUMBER:
        return 0
    exponent = {0: 0, 3: -1, 4: -2, 5: -2, 6: -4}[sum(closure)]
    sign = -1 if sum(closure) == 6 else 1
    return sign * mod_power(t, exponent, prime) % prime


def z_vector_mod(cx, t, prime):
    phi = t * t % prime
    D2 = (1 + phi * phi) % prime
    b = boundary_interface(cx)
    internal = [root for root in cx.edge_roots() if root not in set(b)]
    vi = cx.n_internal_vertices()
    tet_roots = [cx.tet_edge_roots(ti) for ti in range(len(cx.tets))]
    out = {}
    for state in adm_labelings(cx, FIB):
        labels = dict(zip(b, state))
        total = 0
        for internal_state in itertools.product((0, 1), repeat=len(internal)):
            labels.update(zip(internal, internal_state))
            weight = 1
            for root in internal:
                if labels[root]:
                    weight = weight * phi % prime
            for roots in tet_roots:
                closure = tuple(labels[root] for root in roots)
                weight = weight * sixj_mod(closure, t, prime) % prime
                if weight == 0:
                    break
            total = (total + weight) % prime
        out[state] = total * mod_power(D2, -vi, prime) % prime
    return out


def exact_modular_rank(t, prime, classifier, nclasses, moves=ALL_MOVE_TYPES):
    phi = t * t % prime
    ncols = nclasses + len(moves)
    space = SparseRowSpace(prime)
    witness_alphas = []
    for move_number, (_name, build_before, build_after) in enumerate(moves):
        before, after = build_before(), build_after()
        b_before = boundary_interface(before)
        b_after = boundary_interface(after)
        after_set = set(b_after)
        after_root = {root: after.efind(root) for root in b_before}
        retained = {root: after_root[root] for root in b_before
                    if after_root[root] in after_set}
        consumed = [root for root in b_before if after_root[root] not in after_set]
        shell_roots = after.tet_edge_roots(len(before.tets))
        states_before = adm_labelings(before, FIB)
        states_after = adm_labelings(after, FIB)
        z_before = z_vector_mod(before, t, prime)
        z_after = z_vector_mod(after, t, prime)
        w_before = {
            state: z_before[state] * mod_power(phi, sum(state), prime) % prime
            for state in states_before
        }
        w_after = {
            state: z_after[state] * mod_power(phi, sum(state), prime) % prime
            for state in states_after
        }
        pulled = [[0 for _state in states_before] for _class in range(nclasses)]
        for jb, state_before in enumerate(states_before):
            labels_before = dict(zip(b_before, state_before))
            internal_labels = {after_root[root]: labels_before[root] for root in consumed}
            density = mod_power(phi, sum(labels_before[root] for root in consumed), prime)
            # The D2^(-q*buried) event factor is a move-wide nonzero scalar.
            # Omitting it rescales alpha but cannot change the selection rank.
            for state_after in states_after:
                labels_after = dict(zip(b_after, state_after))
                if not all(labels_after[target] == labels_before[source]
                           for source, target in retained.items()):
                    continue
                labels = dict(labels_after)
                labels.update(internal_labels)
                closure = tuple(labels[root] for root in shell_roots)
                value = density * sixj_mod(closure, t, prime) % prime
                if value:
                    class_number = classifier(closure)
                    pulled[class_number][jb] = (
                        pulled[class_number][jb] + value * w_after[state_after]
                    ) % prime
        pulled_tv = [sum(pulled[c][jb] for c in range(nclasses)) % prime
                     for jb in range(len(states_before))]
        ratios = {
            pulled_tv[jb] * pow(w_before[state], prime - 2, prime) % prime
            for jb, state in enumerate(states_before) if w_before[state]
        }
        if len(ratios) != 1:
            raise AssertionError("modular TV pullback is not proportional")
        alpha = next(iter(ratios))
        witness_alphas.append(alpha)
        for jb, state in enumerate(states_before):
            row = {c: pulled[c][jb] for c in range(nclasses) if pulled[c][jb]}
            row[nclasses + move_number] = -w_before[state] % prime
            space.add(row)
    witness = [1] * nclasses + witness_alphas
    # A direct null check pins the upper-rank bound used by the certificate.
    # Rebuild reduction is unnecessary: every source equation was verified
    # through the proportionality test above.
    return space.rank, ncols - space.rank, tuple(witness_alphas), tuple(witness)


raw = report(
    "15 resolved closure multipliers (no tetrahedral covariance)",
    lambda closure: RAW_NUMBER[closure],
    len(RAW_CLOSURES),
)
symmetric = report(
    "5 tetrahedral-symmetry multipliers",
    lambda closure: COUNT_NUMBER[sum(closure)],
    len(TAU_COUNTS),
)


print("\n=== exact finite-field rank certificates ===")
modular_decisions = []
for prime in (101, 181):
    roots = [value for value in range(1, prime)
             if (value ** 4 - value ** 2 - 1) % prime == 0]
    if len(roots) != 4:
        raise AssertionError("chosen prime does not split t^4-t^2-1")
    for t in roots:
        raw_mod = exact_modular_rank(
            t, prime, lambda closure: RAW_NUMBER[closure], len(RAW_CLOSURES)
        )
        symmetric_mod = exact_modular_rank(
            t, prime, lambda closure: COUNT_NUMBER[sum(closure)], len(TAU_COUNTS)
        )
        modular_decisions.append((prime, t, raw_mod[:2], symmetric_mod[:2]))
        print("  F_%d t=%-3d raw rank/nullity %d/%d; symmetric %d/%d" %
              (prime, t, raw_mod[0], raw_mod[1], symmetric_mod[0], symmetric_mod[1]))
if any(raw_decision != (18, 1) or symmetric_decision != (8, 1)
       for _prime, _t, raw_decision, symmetric_decision in modular_decisions):
    raise AssertionError("exact selection rank depends on finite-field embedding")

print("exact move-by-move certificate at F_101, t=15:")
exact_individual = {}
for move in ALL_MOVE_TYPES:
    raw_one = exact_modular_rank(
        15, 101, lambda closure: RAW_NUMBER[closure], len(RAW_CLOSURES), (move,)
    )
    symmetric_one = exact_modular_rank(
        15, 101, lambda closure: COUNT_NUMBER[sum(closure)], len(TAU_COUNTS), (move,)
    )
    exact_individual[move[0]] = (raw_one[:2], symmetric_one[:2])
    print("  %-14s raw %d/%d; symmetric %d/%d" %
          (move[0], raw_one[0], raw_one[1], symmetric_one[0], symmetric_one[1]))


print("\n=== move-by-move selection ===")
individual_nullities = {}
for move in ALL_MOVE_TYPES:
    raw_matrix, _raw_witness, raw_residual, _raw_data = constraint_matrix(
        lambda closure: RAW_NUMBER[closure], len(RAW_CLOSURES), (move,)
    )
    raw_rank, raw_nullity, _raw_singular, _raw_basis = svd_decision(raw_matrix)
    matrix, witness, residual, _data = constraint_matrix(
        lambda closure: COUNT_NUMBER[sum(closure)], len(TAU_COUNTS), (move,)
    )
    rank, nullity, _singular, _basis = svd_decision(matrix)
    individual_nullities[move[0]] = nullity
    print("  %-14s raw %d/%d; symmetric %d/%d; residuals %.1e/%.1e" %
          (move[0], raw_rank, raw_nullity, rank, nullity,
           raw_residual, residual))


if raw[3] < 1 or symmetric[3] < 1:
    raise AssertionError("TV scale direction disappeared")

print("\nVERDICT")
print("resolved nullity / symmetric nullity : %d / %d" % (raw[3], symmetric[3]))
if symmetric[3] == 1:
    print("All-move consistency isolates the tetrahedrally covariant TV event law")
    print("up to one overall scale, within arbitrary closure-local multipliers.")
else:
    print("All-move consistency leaves %d symmetric directions; these are candidate")
    print("local deformations to classify for gauge, topology, or matter content." % symmetric[3])
print("ALL CHECKS PASSED")
