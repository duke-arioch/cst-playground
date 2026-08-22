# Geometry-block-controlled `D=4` result

## Protocol

The factorized physical/metric carrier was direct-summed over exact unlabeled
causet geometries.  Within each block, joint charge/shape features were averaged
only over that causet's automorphism group.  A second positive feature supplied
a bounded cross-geometry component.

The local `S3 x J` charge Gram matrix was frozen to the previous common-ledger
optimum.  The fit used:

- recursion through stage 3; and
- coherence anatomy at stage 2, computable without stage-4 growth.

Stage-3 coherence anatomy and stage-4 recursion remained sealed holdouts.  The
physical factor was the actual clock `M2`; the metric factor was kept primitive
at gap `0.005`.

## Results

| model | stage-3 error | held-out stage-4 error | held-out same-geometry retention | held-out cross fraction |
|---|---:|---:|---:|---:|
| geometry blocks only | `6.124%` | `8.273%` | `3.56e-20` | `0` |
| weak cross completion | `5.696%` | `7.665%` | `5.98e-18` | `0.1528%` |

The exact held-out cross-geometry fraction is `0.2664%`, so geometry blocking
repairs the previous model's gross `17.77%` cross-sector excess.  The completed
model's cross fraction is within a factor `0.573` of the exact value.

It nevertheless fails both decisive gates.  Stage-4 recursion remains above
`5%`, and the exact future kernel's `52.205%` same-geometry off-diagonal content
is replaced by essentially zero.  The candidate is `99.847%` diagonal at stage
3.  The physical clock `M2`, metric gap, positivity, full rank and `J` closure
all remain healthy; they are not the cause of failure.

## What was isolated

The previous factorized carrier put coherence in the wrong geometry sectors.
The direct-sum construction corrects that sector error but exposes a deeper one:
the inherited local charge feature acts almost as a measurement in the charge
basis inside every fixed causet.  Future growth instead selects large coherence
between distinct conserved-charge assignments on the same geometry.

This result is deliberately scoped.  The charge Gram matrix was frozen, so the
test does **not** exclude every local `S3 x J` invariant charge metric.  It
excludes the earlier recursion-optimal Gram when placed in the now-correct
geometry-block architecture.

## Next minimal test

Before adding a new mechanism, release the full ten-dimensional real
`S3 x J`-invariant positive Gram cone **inside the geometry blocks**.  Fit that
cone, the two `h_sigma` coefficients and weak cross weight using only stages
1--3 plus stage-2 anatomy.  Keep stage-3 anatomy and stage-4 recursion sealed.
Retain the same acceptance gates.

If that full local cone also predicts negligible within-geometry coherence,
the next structural move is no longer a larger static Gram matrix.  It is a
local conserved charge-redistribution channel on each Hasse link,

```text
(q_i, q_j) -> (q_i + g, q_j - g),
```

whose heat kernel creates coherent neutral flows within a fixed causet.  That
would be the first explicitly geometry-coupled charge dynamics, rather than a
boundary similarity kernel.

## Reproduction

```powershell
python working/geometry_block_d4.py
```
