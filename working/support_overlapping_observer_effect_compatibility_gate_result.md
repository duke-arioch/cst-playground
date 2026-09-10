# Overlapping-observer geometry-effect compatibility gate

## Decision

**OVERLAP NATURALITY CONTRACTS THE EFFECT CONE BUT DOES NOT SCALARIZE IT.**

For the overlapping theta records `A=(a,b)` and `B=(b,c)`, literal equality
of the two pulled-back `GL(2,3)`-invariant read operators leaves only scalars.
That is not the correct observer requirement: the two observers occupy
different causal carriers.  The physical compatibility question is whether
their effects are conditional marginals of one positive effect on the glued
27-state record `J=(a,b,c)`.

For one binary geometry question, this exact joint-lift condition contracts
the D53 square `0<=alpha_zero,alpha_nonzero<=1` to the hexagon

`(0,0), (1/3,0), (1,1/3), (1,1), (2/3,1), (0,2/3)`.

Non-scalar effects therefore survive with exact maximum sector contrast
`2/3`.  The incompatible sharp points `(1,0)` and `(0,1)` are
removed.

## Three distinct notions of agreement

1. **Same literal operator.** The two two-dimensional invariant algebras have
   a one-dimensional intersection.  Requiring a read to lie in both forces
   `alpha_zero=alpha_nonzero` and therefore fibre blindness.
2. **Same overlap marginal.** Haar restriction to the shared trit gives
   `((alpha_zero+2 alpha_nonzero)/3, alpha_nonzero, alpha_nonzero)`.  Agreement
   identifies the two observers' coefficient pairs but leaves a full square.
3. **One positive glued effect.** At `b=0`, overlap symmetry gives
   `[[x,y,y],[y,u,u],[y,u,u]]`, with
   `x+2y=3 alpha_zero` and `y+2u=3 alpha_nonzero`.  Requiring every entry to
   lie in `[0,1]` gives exactly

   `alpha_zero-2 alpha_nonzero <= 1/3`,

   `-alpha_zero+2 alpha_nonzero <= 4/3`,

   together with the unit square.  This is the six-vertex cone above.

The complement `I-E` is automatically positive and has the complementary
local marginals, so every point of the hexagon defines a complete binary
effect family on the glued record.  The witnesses are covariant under all 72
linear chart transformations preserving the shared-coordinate overlap.

## Sharp negative control and surviving witness

At `(alpha_zero,alpha_nonzero)=(1,0)`, the cell `b=0,a=0,c=1` is forced to be
both one by observer A's deterministic row and zero by observer B's
deterministic column.  No positive joint effect exists.

At `(1,1/3)`, by contrast, an exact joint effect exists.  For `b=0` its
matrix is `[[1,1,1],[1,0,0],[1,0,0]]`; for `b!=0` it is constantly `1/3`.
It has the required two chart marginals and realizes the maximal surviving
contrast `2/3`.

## Meaning for the programme

Conditional on the canonical Haar restriction, this is the first actual
contraction of the D53 observer-readable effect
freedom by causal overlap.  It rules out the most contextually contradictory
sharp backreaction rules.  It does **not** choose a unique coupling, restore
fibre blindness, or derive growth: a two-dimensional continuum remains.

The result is at the **effect level**.  It certifies one global binary read on
the fiber-product record, not two independent sequential Lueder instruments;
the latter already fail on overlapping theta charts.  The subsequent C55
multioutcome gate proves that simultaneous five-orbit completeness is exactly
the family of all binary subset constraints. It excludes every sharp
non-scalar D53 extreme while retaining unsharp non-scalar response.

## Premortem

All seven checks are clean.  The effect and conditional expectations are
gauge-invariant record observables; the calculation is analytic; no growth
law is adopted; and the exact falsifiers are a feasible sharp corner or a
joint-lift cone different from the stated hexagon.

Reproduce with:

```text
python working/support_overlapping_observer_effect_compatibility_gate.py
```
