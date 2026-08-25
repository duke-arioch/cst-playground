# Intrinsic annular causet cobordism

## Verdict

There is a minimal height-three causet whose order complex is a genuine
annulus with causal past and future boundary circles.

It supplies three things intrinsically:

```text
annular topology                         yes
flat Z3 flux transport                   yes
automorphism-covariant product seam      yes
```

It does **not** yet supply an operation that winds the seam:

```text
causal +1 framing change                 no
order-three topological-spin operator    no
```

Thus we now have a CST-derived, product-seamed flux cylinder. We do not yet
have a CST-derived Dehn twist.

## Why this is not an imported triangulation

The census begins only with primitive rank-adjacent order relations

```text
rank 0 < rank 1 < rank 2.
```

Every three-chain becomes a triangle in the order complex. No annulus, cell
decomposition or face-poset incidence is supplied beforehand.

For a pure two-manifold order complex, every rank-1 event can have only one or
two lower neighbours and one or two upper neighbours: otherwise a comparable
edge belongs to more than two triangles. This makes the finite search
exhaustive.

The search through seven events finds no annulus. At eight events:

```text
primitive labelled relation systems examined   16,552
annular past/future systems                         24
causet isomorphism classes                           1
minimal rank sizes                               2,4,2
```

## The eight-event causet

Use ranks

```text
rank 0:  0,1
rank 1:  2,3,4,5
rank 2:  6,7.
```

Its Hasse covers divide naturally into two boundary cycles and four radial
seams:

```text
past boundary:    0-4, 1-4, 0-5, 1-5
future boundary:  2-6, 3-6, 2-7, 3-7
causal seams:     0-2, 1-3, 4-6, 5-7.
```

Consequently the boundary cycles are

```text
past:    0 -> 4 -> 1 -> 5 -> 0
future:  2 -> 6 -> 3 -> 7 -> 2.
```

The past component `{0,1,4,5}` is a down-set, so it can occur as a legal
initial stem. The future component `{2,3,6,7}` is an up-set. The two interfaces
are disjoint and isomorphic.

## Topology certificate

The complete order complex has

```text
C0,C1,C2                      = 8,16,8
rank boundary_1               = 7
rank boundary_2               = 8
Betti numbers (b0,b1,b2)      = (1,1,0)
Euler characteristic          = 0
boundary components           = 2
boundary lengths              = 4,4.
```

Every interior edge lies in two triangles, every boundary edge lies in one,
every interior vertex link is a circle and every boundary vertex link is an
interval. This is an exact compact-manifold certificate for the annulus.

## Z3 holonomy transfer

For unrestricted curved edge connections, the two boundary holonomies remain
independent:

```text
allowed (h_past,h_future) pairs = all 9.
```

This agrees with the earlier result that coherence does not force flatness.

On the flat subspace, the connection quotient has one `H1` trit and boundary
restriction gives

```text
(0,0), (1,1), (2,2).
```

Therefore the annulus transports flat flux by

```text
h_future = h_past.
```

This is a conditional topological sector, not a claim that the full CST
dynamics has selected flatness.

## The causal seam is real

Cycle topology alone admits eight dihedral identifications between the two
four-cycles. The full causal order removes that ambiguity.

The four cross-boundary Hasse covers form a perfect matching

```text
0 -> 2,  1 -> 3,  4 -> 6,  5 -> 7
```

and carry the displayed past cycle to the future cycle with orientation `+1`.
All four causet automorphisms act with the same sign on both boundaries, so
this matching is exactly automorphism-covariant. The only automorphism fixing
the past boundary pointwise is the identity; the future matching is therefore
not movable while the input is held fixed.

Adjacent seams cut the annulus into four strips. Each strip is exactly a
two-triangle disk with Betti numbers `(1,0,0)` and a four-edge boundary. This
certifies a product seam rather than merely guessing one from the drawing.

This corrects the preliminary interpretation that an external relative
marking was still required. CST supplies a canonical product seam here.

## Why this is still not a Dehn twist

The causet has `152` natural linear extensions, including `16` in which the
complete past boundary is born first and the complete future boundary last.
They are natural labellings of one unlabelled final causet, not 152 physical
winding histories. Discrete general covariance therefore forbids using their
birth order as a twist counter.

The Hasse matching supplies the reference product seam, but the census finds
no causal operation

```text
seam -> seam + one winding.
```

Without that operation, applying

```text
|h,c> -> chi_c(h)|h,c>
```

would still insert the already-certified Wilson/Aharonov-Bohm phase rather
than derive it as a response to self-framing.

## Premortem ledger

| Check | Status | Note |
|---|---|---|
| Analytical first | CLEAN | Finite exhaustive primitive-order search. |
| Observable | CLEAN | Manifold boundary, stem status and holonomy restriction are exact. |
| Extra structure | CLEAN | No annulus or face poset was supplied. |
| Algorithm artifact | CLEAN | Poset isomorphisms and all natural labels are quotiented. |
| Effect size | CLEAN | All ranks and topology are exact over `F3`. |
| Simple alternative | CLEAN | A supplied Wilson phase is not counted as a twist. |
| Falsifier | CLEAN | A twist requires a covariant nonzero seam-winding operation. |

## Next gate

Classify larger intrinsic annular causets and composable cylinders by their
Hasse-seam homotopy class. The decisive target is a nonzero winding class that

1. is fixed by the causal order rather than natural labels;
2. adds under cylinder composition;
3. reverses under orientation reversal;
4. survives disjoint spectators; and
5. is represented by the existing character cylinder.

If no such class exists, CST gives canonical flux propagation but not ribbon
spin. If it does exist, we will finally have the missing causal origin of the
candidate quantum-double `T` operator.

Reproduction:

```text
python working/annular_poset_cobordism_census.py
```

Machine-readable output is in `annular_poset_cobordism_census.json`.
