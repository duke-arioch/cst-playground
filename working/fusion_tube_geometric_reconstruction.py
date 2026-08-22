"""Reconstruct the seven-dimensional Fibonacci tube algebra from F-gluing.

Tube basis elements are enumerated directly from

    Hom(A tensor X, Y tensor A).

For multiplicity-free Fibonacci fusion, a basis element is a tuple
``(X,Y,A,c)`` where c is a common fusion output of ``A*X`` and ``Y*A``.
Multiplication glues two annuli and resolves ``A*B`` with three associator
moves.  The published seven-generator table is encoded only as an independent
oracle after the geometric computation.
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
    t3 = runpy.run_path(str(HERE / "fusion_t3_bc.py"))

VAC, TAU = t3["VAC"], t3["TAU"]
LABELS = (VAC, TAU)
outcomes = t3["outcomes"]
f_matrix = t3["f_matrix"]
PHI = (1.0 + np.sqrt(5.0)) / 2.0
A_COEFF = -1.0 / PHI


def max_abs(value):
    return float(np.max(np.abs(value)))


@dataclass(frozen=True)
class Tube:
    source: int
    target: int
    around: int
    channel: int

    def short(self):
        label = lambda x: "1" if x == VAC else "t"
        return "T[%s->%s;%s|%s]" % tuple(
            label(x) for x in (self.source, self.target, self.around, self.channel)
        )


def enumerate_tubes():
    tubes = []
    for source in LABELS:
        for target in LABELS:
            for around in LABELS:
                common = sorted(
                    set(outcomes(around, source))
                    & set(outcomes(target, around))
                )
                for channel in common:
                    tubes.append(Tube(source, target, around, channel))
    return tuple(tubes)


RAW_TUBES = enumerate_tubes()
EXPECTED_ORDER = (
    Tube(VAC, VAC, VAC, VAC),
    Tube(VAC, VAC, TAU, TAU),
    Tube(VAC, TAU, TAU, TAU),
    Tube(TAU, VAC, TAU, TAU),
    Tube(TAU, TAU, VAC, TAU),
    Tube(TAU, TAU, TAU, VAC),
    Tube(TAU, TAU, TAU, TAU),
)
if set(RAW_TUBES) != set(EXPECTED_ORDER) or len(RAW_TUBES) != 7:
    raise AssertionError("fusion-Hom enumeration did not produce seven tubes")
TUBES = EXPECTED_ORDER
TUBE_NUMBER = {tube: number for number, tube in enumerate(TUBES)}


def f_entry(a, b, c, total, right_channel, left_channel):
    matrix, left, right = f_matrix(a, b, c, total)
    if left_channel not in left or right_channel not in right:
        return 0.0
    return float(matrix[right.index(right_channel), left.index(left_channel)])


def geometric_product(upper, lower):
    """Glue upper after lower and return coefficients in the simple tube basis."""
    result = np.zeros(len(TUBES), dtype=float)
    if lower.target != upper.source:
        return result

    x = lower.source
    y = lower.target
    z = upper.target
    a = upper.around
    b = lower.around
    c = upper.channel
    d = lower.channel

    for number, tube in enumerate(TUBES):
        if tube.source != x or tube.target != z:
            continue
        capital_c = tube.around
        total = tube.channel
        if capital_c not in outcomes(a, b):
            continue
        # ((A B)_C X)_e -> (A (B X)_d)_e
        first = f_entry(a, b, x, total, d, capital_c)
        # A (Y B)_d -> ((A Y)_c B)_e: inverse associator.  Fib F is real.
        second = f_entry(a, y, b, total, d, c)
        # ((Z A)_c B)_e -> (Z (A B)_C)_e
        third = f_entry(z, a, b, total, capital_c, c)
        result[number] = first * second * third
    return result


STRUCTURE = np.zeros((7, 7, 7), dtype=float)
for upper_number, upper in enumerate(TUBES):
    for lower_number, lower in enumerate(TUBES):
        STRUCTURE[:, upper_number, lower_number] = geometric_product(upper, lower)


print("=== fusion-Hom tube enumeration ===")
for number, tube in enumerate(TUBES):
    print("  e%d = %s" % (number, tube.short()))
print("tube count                           : %d" % len(TUBES))


print("\n=== tetrahedral state-sum anchor ===")


def admissible(a, b, c):
    return c in outcomes(a, b)


def sixj(closure):
    faces = ((0, 1, 3), (0, 2, 4), (1, 2, 5), (3, 4, 5))
    if not all(admissible(*(closure[index] for index in face)) for face in faces):
        return 0.0
    return {
        0: 1.0,
        3: PHI ** -0.5,
        4: PHI ** -1.0,
        5: PHI ** -1.0,
        6: -PHI ** -2.0,
    }[sum(closure)]


state_sum_anchor = 0.0
for a in LABELS:
    for b in LABELS:
        for c in LABELS:
            for total in LABELS:
                if not t3["f_basis"](a, b, c, total, "left"):
                    continue
                matrix, left, right = f_matrix(a, b, c, total)
                for left_number, left_channel in enumerate(left):
                    for right_number, right_channel in enumerate(right):
                        closure = (left_channel, a, total, b, c, right_channel)
                        tetrahedral = (
                            np.sqrt(
                                (PHI if left_channel else 1.0)
                                * (PHI if right_channel else 1.0)
                            )
                            * sixj(closure)
                        )
                        state_sum_anchor = max(
                            state_sum_anchor,
                            abs(matrix[right_number, left_number] - tetrahedral),
                        )
print("F = sqrt(d_left d_right){6j} residual: %.3e" % state_sum_anchor)
if state_sum_anchor > 1e-12:
    raise AssertionError("associator entries do not match normalized tetrahedra")


print("\n=== independent primary-table comparison ===")
EXPECTED = np.zeros_like(STRUCTURE)


def set_product(upper, lower, terms):
    for output, coefficient in terms.items():
        EXPECTED[output, upper, lower] = coefficient


# Local units e0 in the 1-boundary corner and e4 in the tau-boundary corner.
for number, tube in enumerate(TUBES):
    source_unit = 0 if tube.source == VAC else 4
    target_unit = 0 if tube.target == VAC else 4
    set_product(number, source_unit, {number: 1.0})
    set_product(target_unit, number, {number: 1.0})

# Equation (82) of Bartsch, in the unitary Fibonacci gauge a=-1/phi.
a = A_COEFF
set_product(1, 1, {0: 1.0, 1: 1.0})
set_product(2, 1, {2: a})
set_product(3, 2, {0: 1.0, 1: a})
set_product(5, 2, {2: -a})
set_product(6, 2, {2: a * a})
set_product(1, 3, {3: a})
set_product(2, 3, {4: -a, 5: 1.0, 6: a * a})
set_product(3, 5, {3: -a})
set_product(3, 6, {3: a * a})
set_product(5, 5, {4: -a ** 3, 6: a * a})
set_product(6, 6, {4: -a * a, 5: 1.0, 6: a ** 3})
set_product(5, 6, {4: a * a, 6: -a * a})
set_product(6, 5, {4: a * a, 6: -a * a})

table_residual = max_abs(STRUCTURE - EXPECTED)
print("geometric-vs-primary residual       : %.3e" % table_residual)
if table_residual > 1e-12:
    worst = np.unravel_index(np.argmax(np.abs(STRUCTURE - EXPECTED)), STRUCTURE.shape)
    print("worst (output,upper,lower)           : %s geometric=%+.12f expected=%+.12f" %
          (worst, STRUCTURE[worst], EXPECTED[worst]))
    raise AssertionError("F-gluing does not reproduce the primary tube table")


def multiply(left, right):
    return np.einsum("kij,i,j->k", STRUCTURE, left, right)


print("\n=== algebra axioms ===")
identity = np.zeros(7)
identity[0] = identity[4] = 1.0
worst_identity = 0.0
worst_associativity = 0.0
for i in range(7):
    ei = np.eye(7)[i]
    worst_identity = max(
        worst_identity,
        max_abs(multiply(identity, ei) - ei),
        max_abs(multiply(ei, identity) - ei),
    )
    for j in range(7):
        ej = np.eye(7)[j]
        for k in range(7):
            ek = np.eye(7)[k]
            worst_associativity = max(
                worst_associativity,
                max_abs(
                    multiply(multiply(ei, ej), ek)
                    - multiply(ei, multiply(ej, ek))
                ),
            )
print("identity / associativity residual   : %.3e / %.3e" %
      (worst_identity, worst_associativity))
if max(worst_identity, worst_associativity) > 1e-11:
    raise AssertionError("derived tube multiplication is not associative/unital")


print("\n=== derived star algebra ===")
STAR = np.zeros((7, 7), dtype=float)
STAR[0, 0] = STAR[4, 4] = STAR[1, 1] = 1.0
STAR[3, 2] = -1.0 / a
STAR[2, 3] = -a
STAR[5, 5] = STAR[6, 5] = -a
STAR[5, 6] = 1.0
STAR[6, 6] = a


def star(vector):
    return STAR @ np.conj(vector)


star_involution = max_abs(STAR @ STAR - np.eye(7))
star_product = 0.0
for i in range(7):
    ei = np.eye(7)[i]
    for j in range(7):
        ej = np.eye(7)[j]
        star_product = max(
            star_product,
            max_abs(star(multiply(ei, ej)) - multiply(star(ej), star(ei))),
        )
print("star involution / anti-product       : %.3e / %.3e" %
      (star_involution, star_product))
if max(star_involution, star_product) > 1e-11:
    raise AssertionError("derived product is incompatible with the tube star")


print("\n=== center and primitive block decomposition ===")
LEFT = tuple(STRUCTURE[:, number, :] for number in range(7))
RIGHT = tuple(STRUCTURE[:, :, number] for number in range(7))
center_system = np.column_stack([
    (LEFT[number] - RIGHT[number]).reshape(-1) for number in range(7)
])
_u, singular, vh = np.linalg.svd(center_system)
center_rank = int(np.sum(singular > 1e-10))
center_basis = vh[center_rank:].T
center_dimension = center_basis.shape[1]

# Work in the real Hermitian center.  A real center vector can be star-even or
# star-odd; multiplying the latter by i produces the missing Hermitian
# direction.
candidate_list = []
for index in range(center_dimension):
    vector = center_basis[:, index].astype(complex)
    candidate_list.append(0.5 * (vector + star(vector)))
    ivector = 1j * vector
    candidate_list.append(0.5 * (ivector + star(ivector)))
candidate_matrix = np.column_stack(candidate_list)
realified = np.vstack((candidate_matrix.real, candidate_matrix.imag))
_u, hsingular, hvh = np.linalg.svd(realified, full_matrices=False)
hermitian_rank = int(np.sum(hsingular > 1e-10))
hermitian_candidates = candidate_matrix @ hvh[:hermitian_rank].T
if hermitian_rank != 4:
    raise AssertionError("Hermitian center does not have dimension four")

# Pick a deterministic generic Hermitian central element with four distinct
# eigenvalues in the left regular representation.
coefficients = np.array([0.37, -0.81, 1.29, 2.13])
hcenter = hermitian_candidates @ coefficients
left_hcenter = sum(hcenter[index] * LEFT[index] for index in range(7))
raw_eigenvalues = np.linalg.eigvals(left_hcenter)
clusters = []
for value in sorted(raw_eigenvalues.real):
    if not clusters or abs(value - clusters[-1][0]) > 1e-8:
        clusters.append([value, 1])
    else:
        clusters[-1][1] += 1
if len(clusters) != 4 or any(abs(value.imag) > 1e-8 for value in raw_eigenvalues):
    raise AssertionError("generic central element did not split four real blocks")

central_idempotents = []
block_dimensions = []
for eigenvalue, _multiplicity in clusters:
    projector = np.eye(7)
    for other, _other_multiplicity in clusters:
        if other == eigenvalue:
            continue
        projector = projector @ (
            (left_hcenter - other * np.eye(7)) / (eigenvalue - other)
        )
    vector = projector @ identity
    central_idempotents.append(np.real_if_close(vector, tol=1000).astype(complex))
    block_dimensions.append(int(np.linalg.matrix_rank(projector, tol=1e-8)))

order = np.argsort(block_dimensions)
central_idempotents = [central_idempotents[index] for index in order]
block_dimensions = [block_dimensions[index] for index in order]
central_sum = sum(central_idempotents)
central_residual = max_abs(central_sum - identity)
for i, first in enumerate(central_idempotents):
    central_residual = max(
        central_residual,
        max_abs(multiply(first, first) - first),
        max_abs(star(first) - first),
    )
    for j, second in enumerate(central_idempotents):
        if i != j:
            central_residual = max(
                central_residual,
                max_abs(multiply(first, second)),
            )

print("center dimension                     : %d" % center_dimension)
print("primitive ideal dimensions          : %s" % block_dimensions)
print("central-idempotent residual          : %.3e" % central_residual)
if center_dimension != 4 or block_dimensions != [1, 1, 1, 4]:
    raise AssertionError("tube blocks were not derived as 1,1,1,2")
if central_residual > 1e-9:
    raise AssertionError("primitive central idempotents failed")


print("\n=== matrix units in the four-dimensional ideal ===")
p_matrix = central_idempotents[-1]
e0 = np.eye(7)[0]
e2 = np.eye(7)[2]
e4 = np.eye(7)[4]
p00 = multiply(p_matrix, e0)
p11 = multiply(p_matrix, e4)
off10_raw = multiply(p_matrix, e2)
norm_square = multiply(star(off10_raw), off10_raw)
normalization = float(np.vdot(p00, norm_square).real / np.vdot(p00, p00).real)
if normalization <= 0:
    raise AssertionError("off-diagonal tube has nonpositive star norm")
e10 = off10_raw / np.sqrt(normalization)
e01 = star(e10)

matrix_units = (p00, e01, e10, p11)
matrix_labels = ((0, 0), (0, 1), (1, 0), (1, 1))
matrix_residual = max_abs(p00 + p11 - p_matrix)
for left_number, (i, j) in enumerate(matrix_labels):
    for right_number, (k, ell) in enumerate(matrix_labels):
        expected = np.zeros(7)
        if j == k:
            expected = matrix_units[matrix_labels.index((i, ell))]
        matrix_residual = max(
            matrix_residual,
            max_abs(multiply(matrix_units[left_number], matrix_units[right_number]) - expected),
        )
print("off-diagonal star norm              : %.12f" % normalization)
print("matrix-unit multiplication residual  : %.3e" % matrix_residual)
if matrix_residual > 1e-9:
    raise AssertionError("derived four-dimensional ideal is not M2")


print("\n=== entrywise Wedderburn regular-action certificate ===")
W = np.column_stack(central_idempotents[:3] + list(matrix_units))
W_inverse = np.linalg.inv(W)

# The derived basis must multiply as C^3 + M2 without using that structure as
# input.  This is the exact basis gauge used by the tube-retention prototype.
wedderburn_residual = 0.0
for left_number in range(7):
    for right_number in range(7):
        actual = W_inverse @ multiply(W[:, left_number], W[:, right_number])
        expected = np.zeros(7)
        if left_number < 3 and right_number == left_number:
            expected[left_number] = 1.0
        elif left_number >= 3 and right_number >= 3:
            i, j = matrix_labels[left_number - 3]
            k, ell = matrix_labels[right_number - 3]
            if j == k:
                expected[3 + matrix_labels.index((i, ell))] = 1.0
        wedderburn_residual = max(wedderburn_residual, max_abs(actual - expected))

regular_residual = 0.0
for number in range(7):
    coordinates = W_inverse @ np.eye(7)[number]
    matrix_block = np.array([
        [coordinates[3], coordinates[4]],
        [coordinates[5], coordinates[6]],
    ])
    transformed_left = W_inverse @ LEFT[number] @ W
    transformed_right = W_inverse @ RIGHT[number] @ W
    expected_left = np.zeros((7, 7), dtype=complex)
    expected_right = np.zeros((7, 7), dtype=complex)
    expected_left[:3, :3] = np.diag(coordinates[:3])
    expected_right[:3, :3] = np.diag(coordinates[:3])
    expected_left[3:, 3:] = np.kron(matrix_block, np.eye(2))
    expected_right[3:, 3:] = np.kron(np.eye(2), matrix_block.T)
    regular_residual = max(
        regular_residual,
        max_abs(transformed_left - expected_left),
        max_abs(transformed_right - expected_right),
    )

left_right_commutator = max(
    max_abs(LEFT[i] @ RIGHT[j] - RIGHT[j] @ LEFT[i])
    for i in range(7) for j in range(7)
)
print("C3+M2 multiplication residual        : %.3e" % wedderburn_residual)
print("left/right block-action residual     : %.3e" % regular_residual)
print("left/right regular commutator        : %.3e" % left_right_commutator)
if max(wedderburn_residual, regular_residual, left_right_commutator) > 1e-8:
    raise AssertionError("derived regular actions do not match C3+M2")


print("\nVERDICT")
print("The seven Fibonacci tubes are reconstructed from fusion-Hom incidence.")
print("Three normalized tetrahedral F moves reproduce every multiplication")
print("coefficient in the independent primary table.  The resulting star algebra")
print("derives, rather than assumes, four blocks of ideal dimensions 1,1,1,4;")
print("explicit matrix units identify the last block as M2.  In the derived basis")
print("the left and right regular actions agree entrywise with C3 + M2 and commute.")
print("ALL CHECKS PASSED")
