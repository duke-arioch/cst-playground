# Minimum joint-covariant coherent carrier gate

## Decision

**THE MINIMUM INTRINSIC COHERENT CHARACTER CARRIER HAS DIMENSION 24. ITS
INVARIANT ALGEBRA IS ALREADY ABELIAN, BUT IT DOES NOT CONTAIN THE OLD C57
TENSOR FRAME. PRESERVING THAT FRAME COSTS DIMENSION 241.**

The joint group `GL(2,3) x S4` acts faithfully with order 1,152 on the
six-dimensional holonomy-dual module. Its seven exact character orbits have
sizes

```text
1, 24, 32, 48, 144, 192, 288.
```

Every nonzero orbit spans all six dimensions, proving irreducibility. The
projective cocycle audit gives

```text
dim Z1=6, dim B1=6, dim H1=0.
```

A proper carrier therefore has trivial translation stabilizer, every allowed
projective shift is a removable coboundary, and the minimum reduces to the
smallest nonzero literal orbit. The unique size-24 orbit has affine rank six,
so 24 is exact—not an upper bound from a search.

## What the 24 states are

Every weight is a rank-one `2 x 3` character matrix. Structurally it pairs a
nonzero internal decoration covector with one of the three `S4`-related
branch-pairing directions, modulo the ordinary rank-one scaling redundancy.
The joint action is transitive.

Its permutation commutant has dimension five and equals its center. The five
sector ranks are `(1, 2, 3, 6, 12)`. Thus the representation is
multiplicity free: every jointly invariant positive effect commutes with every
other one.

## Canonical coherent phase read

Acting on the uniform carrier ray with all 729 holonomies gives a normalized
729-outcome phase frame. Joint symmetry groups those outcomes into seven
orbits of sizes

```text
(1, 24, 32, 48, 144, 192, 288).
```

Their orbit effects have linear span four and generate the complete
five-dimensional commutant. Effect commutators are below
`2.087e-16` and positive-square-root branch commutators
below `3.573e-09`. Analytically they vanish because the
whole invariant commutant is Abelian. Hence strict independent-branch
refoliation is automatic on the intrinsic carrier, without the extra center
projection required by the frame-relative C57 candidate.

The read is far from geometry blind. Its five sector-conditioned outcome
distributions are exact rationals and reach

```text
maximum TV = 64/81.
```

Symmetry and refoliation nevertheless leave arbitrary classical
postprocessings from those seven phase-orbit outcomes to the seven append
orbits. No growth law or sharpness is selected.

## The continuity fork

The 24-character carrier is not an enlargement of the old 16-character
`C x C` tensor frame: any translate overlaps it in at most
`3` characters. The smallest joint-symmetry
saturation containing the full old frame has orbit content
`(1, 48, 192)` and dimension

```text
1+48+192 = 241.
```

Exhausting all 729 common translations does not improve that number; exactly
4 translations attain it.

So there are now two honest constructions:

```text
24 states   intrinsic minimum; new observer carrier;
241 states  minimum covariant extension preserving the old tensor frame.
```

The present axioms do not decide which continuity requirement is physical.
Neither carrier is silently adopted in this gate.

All seven premortem checks are clean. Reproduce with:

```text
python working/support_minimal_joint_covariant_coherent_carrier_gate.py
```
