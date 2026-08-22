"""Symbolic certificate for the golden marginal coupling and fixed line.

This script derives kappa(r)=1-(sqrt(5)-1)r directly from exact Fibonacci F
data and proves symbolically that the reconstructed six-coupling Q(sqrt(5))
recursion reaches its fixed line after two blocks.  It does not yet derive all
eleven reconstructed coefficients from a symbolic tube-algebra multiplication;
that remaining provenance step is stated explicitly in the verdict.
"""

from __future__ import annotations

import sympy as sp


q = sp.sqrt(5)
phi = (1 + q) / 2
root_phi = sp.sqrt(phi)
I = sp.I

I2 = sp.eye(2)
Z = sp.diag(1, -1)
F = sp.Matrix([
    [1 / phi, 1 / root_phi],
    [1 / root_phi, -1 / phi],
])


def clean(value):
    return sp.simplify(sp.radsimp(sp.expand_complex(value)))


def matrix_residual(matrix):
    simplified = matrix.applyfunc(clean)
    return simplified, all(value == 0 for value in simplified)


print("=== exact Fibonacci recoupling identities ===")
f_unitarity, f_unitary_ok = matrix_residual(F.T * F - I2)
f_involution, f_involution_ok = matrix_residual(F * F - I2)
conjugated_z = (F * Z * F).applyfunc(clean)
kappa_f = clean(sp.trace(Z * conjugated_z) / 2)
offdiagonal_f = clean(sp.trace(sp.Matrix([[0, 1], [1, 0]]) * conjugated_z) / 2)
expected_kappa_f = 2 - q
print("F orthogonal / involutive            : %s / %s" %
      (f_unitary_ok, f_involution_ok))
print("PTM(Z <- Z) under F                  : %s" % kappa_f)
print("PTM(X <- Z) under F                  : %s" % offdiagonal_f)
print("golden endpoint residual             : %s" % clean(kappa_f - expected_kappa_f))
if not (f_unitary_ok and f_involution_ok) or clean(kappa_f - expected_kappa_f) != 0:
    raise AssertionError("exact Fibonacci F identities failed")


print("\n=== exact microscopic-to-infrared map ===")
r = sp.symbols("r", real=True)
# The fixed-tree event is diagonal and unital, so it fixes IZ.  The advancing
# event differs by target F transport, whose Z response was derived above.
kappa_r = clean((1 - r) + r * kappa_f)
expected_kappa_r = 1 - (q - 1) * r
print("kappa(r)                            : %s" % kappa_r)
print("linear golden-map residual           : %s" % clean(kappa_r - expected_kappa_r))
if clean(kappa_r - expected_kappa_r) != 0:
    raise AssertionError("golden microscopic map failed symbolically")


print("\n=== symbolic six-coupling recursion ===")
x0, x1, x2, x3, x4, x5 = sp.symbols("x0:6")


def flow(values):
    _x0, _x1, _x2, _x3, _x4, _x5 = values
    return sp.Matrix([
        (65 - 29 * q) / 32 * _x1 ** 2
        + (-25 + 11 * q) / 32 * _x1 * _x3
        + (5 - q) / 4 * _x4 * _x5
        - (q - 1) / 4 * _x5 ** 2,
        _x1 ** 2,
        (47 * q - 105) / 32 * _x1 ** 2
        + (65 - 29 * q) / 32 * _x1 * _x3
        + (3 * q - 5) / 4 * _x4 ** 2
        + (5 * q - 13) / 4 * _x4 * _x5
        + (q - 2) / 2 * _x5 ** 2,
        _x1 * _x3,
        0,
        0,
    ])


first = flow((x0, 1, x2, x3, x4, x5)).applyfunc(clean)
second = flow(tuple(first)).applyfunc(clean)
third = flow(tuple(second)).applyfunc(clean)
fixed_residual, fixed_ok = matrix_residual(third - second)
marginal_residual = clean(first[3] - x3)
transient_residual = (clean(first[4]), clean(first[5]))
old_coordinate_dependence = tuple(
    clean(sp.diff(first[index], variable))
    for index in (0, 2) for variable in (x0, x2)
)

print("kappa'=kappa residual                : %s" % marginal_residual)
print("transient x4',x5'                    : %s" % (transient_residual,))
print("old x0,x2 dependence                 : %s" % (old_coordinate_dependence,))
print("block-three minus block-two          : %s" % fixed_residual)
if marginal_residual != 0 or transient_residual != (0, 0):
    raise AssertionError("marginal/transient symbolic hierarchy failed")
if any(value != 0 for value in old_coordinate_dependence) or not fixed_ok:
    raise AssertionError("symbolic two-block fixed-line proof failed")


print("\n=== fixed-line formula ===")
kappa = sp.symbols("kappa", real=True)
fixed = flow((0, 1, 0, kappa, 0, 0)).applyfunc(clean)
fixed_again = flow(tuple(fixed)).applyfunc(clean)
fixed_line_residual, fixed_line_ok = matrix_residual(fixed_again - fixed)
print("x0*(kappa)                          : %s" % fixed[0])
print("x2*(kappa)                          : %s" % fixed[2])
print("fixed-line residual                  : %s" % fixed_line_residual)
if not fixed_line_ok:
    raise AssertionError("fixed-line formula failed symbolically")


print("\nVERDICT")
print("Exact Fibonacci recoupling gives PTM(Z<-Z)=2-sqrt(5), hence")
print("kappa(r)=1-(sqrt(5)-1)r symbolically.  The Q(sqrt(5)) six-coupling")
print("recursion then proves exact marginality, one-block removal of x4,x5,")
print("overwriting of x0,x2, and a two-block fixed line.  Remaining provenance")
print("work: derive all eleven reconstructed coefficients directly from symbolic")
print("tube-event multiplication rather than importing their recognized values.")
print("ALL CHECKS PASSED")
