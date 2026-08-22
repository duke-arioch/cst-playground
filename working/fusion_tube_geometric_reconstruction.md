# Geometric reconstruction of the Fibonacci tube algebra

## Objective

The first tube-retention experiment used the known block form

```text
Tube(Fib) ~= C^3 + M_2.
```

This note removes that input.  It reconstructs the seven tube basis elements,
their complete multiplication, the star operation, primitive central blocks,
and left/right regular actions from Fibonacci fusion incidence and normalized
tetrahedral amplitudes.

The independent oracle is equation (82) of
[Bartsch, *Unitary Categorical Symmetries*](https://arxiv.org/abs/2502.04440),
which prints the full seven-generator product table.  That table is compared
only after the state-sum calculation; it is not used to build the products.

## Seven tubes from incidence

A multiplicity-free tube basis is indexed by

```text
(X, Y, A, c),    c in outcomes(A*X) intersect outcomes(Y*A),
```

representing a basis morphism in

```text
Hom(A tensor X, Y tensor A).
```

For Fibonacci labels `1,tau`, direct enumeration gives exactly

```text
e0 = T[1   -> 1;   1   | 1]
e1 = T[1   -> 1;   tau | tau]
e2 = T[1   -> tau; tau | tau]
e3 = T[tau -> 1;   tau | tau]
e4 = T[tau -> tau; 1   | tau]
e5 = T[tau -> tau; tau | 1]
e6 = T[tau -> tau; tau | tau].
```

The last two are the distinct internal channels of
`Hom(tau*tau,tau*tau)`.  The off-diagonal tubes `e2,e3` are what eventually
complete the matrix block; keeping only endomorphism tubes would miss the
quantum algebra.

## Multiplication by three tetrahedral moves

Compose an upper tube `(Y,Z,A,c)` with a lower tube `(X,Y,B,d)`.  Resolving
`A*B` through simple label `C` and final channel `e` requires three
reassociations:

```text
((A B)_C X)_e
   -> (A (B X)_d)_e
   -> ((A Y)_c B)_e
   -> (Z (A B)_C)_e.
```

In the real unitary Fibonacci gauge, the coefficient of output tube
`(X,Z,C,e)` is

```text
F(A,B,X;e)[d,C]
F(A,Y,B;e)[d,c]
F(Z,A,B;e)[C,c].
```

Every associator entry is independently checked against the normalized
tetrahedron law

```text
F[right,left] = sqrt(d_left d_right) {6j}
```

with residual `1.11e-16`.  Thus every tube product is a three-tetrahedron
state-sum gluing calculation, not a fitted algebra coefficient.

All `7 x 7` products agree with the independent primary table to
`5.55e-17`.  The derived identity is `e0+e4`; all 343 associativity tests pass
to `1.11e-16`.

## Star algebra and automatic block discovery

The annular reflection star from the same primary convention is checked
against the reconstructed product:

```text
(xy)* = y* x*,    ** = identity,
```

both to `1.11e-16`.

No block sizes are then supplied.  Solving the central commutator equations
gives center dimension four.  A generic Hermitian central element splits the
left regular representation into primitive ideal dimensions

```text
1, 1, 1, 4.
```

The central idempotent residual is `2.33e-15`.  Since the final ideal has
dimension four, its simple block size is two.

## Explicit matrix units

Intersect the four-dimensional central ideal with the two boundary local
units `e0` and `e4` to obtain diagonal projectors `E00,E11`.  Project the
off-diagonal tube `e2` into the ideal and normalize it by its derived star norm

```text
2.236067977500 = sqrt(5).
```

Its adjoint supplies the opposite off-diagonal unit.  The four resulting
elements satisfy

```text
E_ij E_kl = delta_jk E_il
```

to `2.33e-15`.  This identifies the ideal as `M_2` without using an external
representation table.

## Entrywise regular-action certificate

Let `W` have columns consisting of the three scalar central idempotents and
the four derived matrix units in order `E00,E01,E10,E11`.  In this basis:

```text
Tube(Fib) = C^3 + M_2,
L(a)|M2 = a tensor I,
R(a)|M2 = I tensor a^T.
```

The transformed multiplication has residual `5.00e-15`; the left/right block
actions agree entrywise with the displayed forms to `1.14e-14`; and every
left action commutes with every right action to `1.11e-16`.

`fusion_defect_tube_retention.py` now imports this reconstruction before
running its pentagon and CPTP tests.  The retained right-`M_2` subsystem is
therefore a consequence of the derived state-sum algebra rather than a
hand-supplied block.

## Scope and next replication

The algebraic/geometric gate is closed: fusion-Hom incidence plus normalized
tetrahedral gluing derives the complete tube algebra and its regular actions.
The remaining replication opportunity is more literal rather than more
fundamental: realize each `e_i` as an explicit triangulated annulus in the
E2/E3 flag engine, stack two annuli, contract the intervening boundary, and
recover the same 49 products entrywise.  That would provide an independent
mesh-level implementation of the categorical calculation above.

## Reproduction

```powershell
python working/fusion_tube_geometric_reconstruction.py
python working/fusion_defect_tube_retention.py
```

