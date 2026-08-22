# Four-object pentagon and the nontrivial Z3³ associator class

## Legal four-birth geometry

Start with one full top above three middle events.  Add four incomparable
maximal births:

- a second full top `F`;
- the three two-middle partial tops `P={01}`, `Q={12}`, and `R={20}`.

The final Hasse graph has nine vertices, fifteen edges, and

```text
dim H1(Z3) = 15 - 9 + 1 = 7.
```

An explicit seven-cycle basis has zero incidence residual.  All `4!=24` birth
orders were checked; every path starts at rank two, gains two cycles at the
full birth and one at each partial birth, and ends at rank seven.

The inherited carrier

```text
M72 = M3(A) x M3(F) x M2(P) x M2(Q) x M2(R)
```

has affine rank seven.  It is covariant under middle rotation, middle
reflection, and exchange of the two full tops.  This makes the pentagon a
legal CST growth-coherence test.  It does not by itself prove that dimension
72 is minimal.

## Unique causal extension of the local associator

Let `C_ST` be the exponent of the associator between partial support colors
`S,T`.  All `3^9=19683` coefficient matrices were enumerated subject to:

1. zero diagonal and antisymmetry;
2. invariance under the cyclic middle permutation;
3. sign reversal under causal reflection.

Exactly three systems survive:

```text
C0 = [[0,0,0], [0,0,0], [0,0,0]],
C+ = [[0,1,2], [2,0,1], [1,2,0]],
C- = [[0,2,1], [1,0,2], [2,1,0]].
```

Their local `P-Q` coefficients are respectively `0,1,2`.  Consequently each
local Yang--Baxter defect has exactly one extension compatible with the full
causal `S3` action.  The cyclic oriented coefficients are equal:

```text
j=1: C_PQ=C_QR=C_RP=2,
j=2: C_PQ=C_QR=C_RP=1.
```

## Pentagon result

For a block of partial labels `b` and `c`, the bilinear associator is

```text
A_j(F,b,c) = omega^(b^T C_j c).
```

The two pentagon paths from `(((FP)Q)R)` to `F(P(QR))` are

```text
upper: A(F,P,Q) A(F,P+Q,R) A(P,Q,R),
lower: A(F+P,Q,R) A(F,P,Q+R).
```

All eight physical memory-label sectors pass with exactly zero residual for
`j=0,1,2`.  Thus the two orientation-conjugate Yang--Baxter repairs are genuine
normalized associators in this four-object test.

## Full group-cohomology audit

The bilinear rule extends to `G=Z3^3`, whose coordinates are one full charge
and two support charges:

```text
alpha_j(g,h,k)
  = omega^(-g_F Omega_j(h_support,k_support)).
```

For each of the three sectors, every quadruple in `G^4` was checked:

```text
|G|^4 = 27^4 = 531441 pentagon equations per sector.
```

All pass exactly in exponent arithmetic.

To decide whether the associator is a removable 2-cochain gauge, evaluate the
fully alternating tricharacter on the full, `P`, and `Q` generators.  This
quantity vanishes for every 3-coboundary because all 2-cochain terms cancel.
The measured exponents are

```text
j=0: 0,
j=1: 1,
j=2: 2=-1 mod 3.
```

Therefore the two oriented associators represent nontrivial complex-conjugate
classes in the `Z3^3` group-cohomology completion.  Their phase tables are
complex conjugates to `6.48e-16`.

## Interpretation

The associator has now passed the decisive gate:

- it is forced uniquely by the local support defect plus causal `S3`;
- it satisfies the four-object pentagon;
- it extends to a normalized finite-group 3-cocycle;
- its nonzero sectors are not coboundaries.

Within the stated Weyl/support construction, CST growth has therefore produced
genuine `F`-like coherence data rather than an adjustable path-rephasing.  The
orientation pair is mandatory: a reflection exchanges the two nontrivial
classes, so a reflection-invariant theory must double them, sum over them, or
provide a physical orientation selector.

This remains a topological/coherence result, not yet gravity.  The
newborn-locality and complementary Weyl realization remain modelling inputs,
`lambda` is still free, and no continuum or metric dynamics has been derived.

## Next gate

The scalar pointed hexagon test is now complete, and it fails in both nonzero
orientation sectors.  The first hexagon already requires one symmetric scalar
expression to equal `+j` and `-j`; the full audit finds 11,232 exchange
violations in each hexagon.  Thus the nontrivial associator cannot support a
braided pointed completion.

The obstruction forces the operator-valued route.  Slanting the cocycle by the
full generator yields a nondegenerate projective multiplier on `Z3^2`; its
twisted algebra is `M3(C)` and its minimal irreducible sector has dimension
three.  The next gate is therefore the non-pointed center/twisted-double
completion and its operator-valued hexagons.

Machine source and certificate:

- `support_associator_pentagon.py`
- `support_associator_pentagon.json`
- `support_pointed_hexagon.py`
- `support_pointed_hexagon.json`
- `support_twisted_qutrit_sector.py`
- `support_twisted_qutrit_sector.json`
