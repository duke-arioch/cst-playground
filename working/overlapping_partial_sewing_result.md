# Overlapping partial-top three-event sewing

## Geometry

Begin with one full top `A` above three middle events.  Add three incomparable
maximal events:

- a second full top `F` above all three middles;
- `P` above `{m0,m1}`;
- `Q` above `{m1,m2}`.

The final Hasse graph has eight vertices, thirteen edges, and

```text
dim H1(Z3) = 13 - 8 + 1 = 6.
```

An explicit six-cycle basis has zero incidence residual.  All six birth orders
have the expected ranks:

```text
FPQ, FQP:  2 -> 4 -> 5 -> 6
PFQ, QFP:  2 -> 3 -> 5 -> 6
PQF, QPF:  2 -> 3 -> 4 -> 6.
```

Thus the three-event comparison is a legal CST growth problem, not an exchange
of labels on a fixed graph.

## Kinematic carrier

The product carrier

```text
M36 = M3(A) x M3(F) x M2(P) x M2(Q)
```

has affine rank six.  It is covariant under both nontrivial causal symmetries:

1. exchange of the two full tops;
2. reflection `m0 <-> m2`, which exchanges `P <-> Q`.

This proves that `M36` is a legal full-rank carrier for the geometry.  It is
not yet a proof that dimension 36 is minimal outside the inherited product
construction.

## Six coherent birth orders

Each newborn factor uses the minimal retained-record Stinespring isometry from
the previous test.  After moving all record-bearing factors to the same
canonical order, all six product isometries agree over
`lambda=0,0.01,...,1`.

```text
maximum factor/effect/isometry residual   9.99e-16
maximum six-order record-swap residual    1.43e-17.
```

The connection assigns independent clock couplings `k_P,k_Q in Z3`.  A local
interchanger `R_(F,S)=omega^(k_S f s)` is applied whenever the full birth is
moved past partial birth `S`.  Every adjacent exchange agrees with the direct
path amplitude, and every path transports to the common reference order.

## Permutohedron holonomy

All nine coupling pairs were tested around the six-edge order hexagon

```text
FPQ -> PFQ -> PQF -> QPF -> QFP -> FQP -> FPQ.
```

The result is

```text
all nine coupling pairs flat             true
maximum canonical-transport residual     6.74e-16
maximum local-edge residual               6.01e-16
maximum closed-hexagon holonomy residual  1.36e-15.
```

Reflection exchanges the two partial supports, so a causally invariant fixed
coupling assignment requires

```text
(k_P,k_Q) = (0,0), (1,1), or (2,2).
```

The nonzero choices remain a complex-conjugate pair.  Overlapping causal
support therefore does **not** force the connection back to the product class.

## Interpretation

This test changes the interpretation of `k`.  The present diagonal
bicharacter gives a nontrivial exchange/cohomology class, but it is a **flat
connection** on the growth-order permutohedron.  It produces no gauge-invariant
curvature around a contractible loop of equivalent birth orders.  That is the
correct naturality result, not a failure: independent linear extensions of the
same causet should agree after their prescribed interchangers.

The boring explanation also survives: all clocks are diagonal and commute,
so flatness is algebraically inevitable.  The result establishes global
sewability of the model, not emergent gravitational dynamics.

## Next gate

The support-sensitive Weyl gate has now been run.  The theta support
representation has exactly two nonzero alternating forms, exchanged by causal
reflection.  Assigning their complementary `Z/X` actions produces a projective
colored Yang--Baxter defect of magnitude `sqrt(3)`.  None of the 81 possible
label-preserving diagonal `P-Q` phases repairs it.  The exact route ratio is an
orientation-conjugate associator `A_j=omega^(-j p q)`, which restores sewing
below `6.5e-16`.

Thus support overlap does generate a noncommuting quantum connection, but it
requires three-object `F`-like data rather than pairwise `R`-data alone.  The
next gate is the four-object pentagon for this associator.

Machine source and certificate:

- `overlapping_partial_sewing.py`
- `overlapping_partial_sewing.json`
- `support_weyl_yang_baxter.py`
- `support_weyl_yang_baxter.json`
