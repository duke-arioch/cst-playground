# The unmarked six-type base collapses in the marked archive sector

## Decision

The proposed typed-fiber construction fails its analytical precheck. Every
canonical marked joint state from stages 4 through 9 belongs to qualitative
support type `T4`:

```text
stage                 4       5       6       7       8        9
joint states          1       5      32     243   2,315   27,862
whole-causet T4       1       5      32     243   2,315   27,862.
```

The reason is structural, not numerical. The permanent marked `K2,2` archive
already makes every later causet a multi-root mixed order, which is exactly
the closed-form definition of `T4`. Crossing the predictive fibers with this
base would add no information and any closure result would be tautological.

## Archive-relative diagnostic

Deleting the four fixed archive vertices and classifying only the induced
post-archive order gives a nontrivial result:

```text
stage 5: T1
stage 6: T1,T5
stage 7: T1,T2,T4,T5,T6
stage 8: all T1--T6
stage 9: all T1--T6.
```

At stage 8 the populations are

```text
T1 103, T2 87, T3 77, T4 1,581, T5 70, T6 397.
```

This shows that the six-type organization survives in the new region, but it
does not yet supply the required public control base. The induced suborder
forgets old-to-new boundary attachments and therefore forgets which archive
registers a birth can read.

## Corrected next gate

The correct object must be an **archive-relative support type** with two
components:

1. the intrinsic qualitative type of the post-archive induced order;
2. a canonical boundary-attachment/readability class describing how that
   region meets the marked archive.

This combined type must be derived intrinsically and then tested for
support-lumpability on the marked transitions before predictive fibers are
placed over it. It cannot be declared by crossing arbitrary feature labels.

## Premortem ledger

| Check | Status | Note |
|---|---|---|
| Analytical test first | TRIGGERED | Direct type census rejected the proposed construction before a fiber fit. |
| Observable well-defined | CORRECTED | Whole-causet type is trivial; induced-region type is only diagnostic. |
| Smuggled assumptions | CAUGHT | The unmarked six-type theorem cannot be imported unchanged into a permanently marked sector. |
| Physical vs algorithmic | CLEAN | Canonical marked representatives were used. |
| Effect size | CLEAN | The collapse is exact on all 30,458 joint states. |
| Simplest alternative | DECISIVE | The fixed archive alone explains the universal T4 label. |
| Falsifiability | TRIGGERED | No whole-causet type other than T4 occurs. |

