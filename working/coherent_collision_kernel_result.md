# Coherent same-child collision result

## Analytic gate

For incidence-neighbor parent decorations, raw next-growth histories were
restricted to events whose maximal support overlaps a realizing Hasse edge.
Histories were then grouped by their canonical child before parent overlaps were
formed.  This is the minimal burial map that can preserve cross-history phase.

The gate passes strongly:

| stage | incidence-neighbor pairs | pairs sharing a child | pairs with cross-event interference | active complex entries |
|---:|---:|---:|---:|---:|
| 2 | 36 | 36 | 36 | `75%` |
| 3 | 1,332 | 1,008 | 1,008 | `75%` |

The orthogonal-label contribution is exactly zero at both stages.  The entire
collision operator comes from distinct event labels being identified at the
same buried child.  Thus coherent burial is real and survives the incidence
projection; it is not a restatement of the classical affinity model.

## Positive exponential test

Within each exact geometry block, the Hermitian collision operator `A` was
exponentiated to a positive kernel.  A single stage-shared collision time was
fit using recursion through stage 3 and stage-2 anatomy.  Stage-3 anatomy and
stage-4 recursion remained sealed.  Because positivity permits either sign,
both `exp(+t A)` and `exp(-t A)` were tested.

Controls were:

```text
orthogonal         retain only identical raw event labels
aligned            erase physical phases and align all same-child histories
coherent           retain the physical complex growth amplitudes
```

| model | trained stage-3 error | stage-4 error | same-geometry retention | cross ratio |
|---|---:|---:|---:|---:|
| orthogonal / zero-flow | `28.6995%` | `75.2817%` | `7.04%` | `28.97` |
| aligned, positive sign | `28.6995%` | `75.2818%` | `7.04%` | `28.97` |
| aligned, negative sign | `28.6995%` | `75.2817%` | `7.04%` | `28.97` |
| coherent, positive sign | `28.6995%` | `75.2817%` | `7.04%` | `28.97` |
| coherent, negative sign | `28.6954%` | `74.5202%` | `7.13%` | `29.26` |

All positive-orientation fits drive the collision time to its zero boundary.
Only the negative coherent orientation produces a nonzero signal.  Its sealed
stage-4 gain is `0.00762`, below the predeclared `0.01` improvement gate; it
does not approach the `5%` recursion target, barely changes coherence retention,
and leaves cross-geometry content almost thirty times too large.  The
phase-aligned negative control has no effect, so the small gain is genuinely
phase-sensitive but physically insufficient.

Phase randomization was not run after this result.  It was conditional on a
passing coherent improvement: with no accepted signal to attribute, destroying
it cannot rescue or further validate the model.

## What failed

The burial collision itself did not fail.  The failure occurs one step later,
when the whole child/event fibre is compressed to a scalar pairwise adjacency
`A(q,q')` and then exponentiated.  That compression retains one complex number
per incidence-neighbor pair but discards the operator-valued pattern of which
children and histories carry the correlation.

The narrowed hierarchy is now

```text
incidence image          reachable conserved sector
support overlap          causal propagation gate
same-child burial        source of genuine cross-history interference
event/child bond space   unresolved carrier of the recursive metric
```

The next minimal object is not another scalar boundary kernel.  It is a retained
event/child auxiliary index with a CP recursion: a Stinespring map or tensor bond
whose components are the overlapping child fibres.  Its dimension should first
be measured by an SVD/rank audit, then truncated without using the stage-4
holdout.  The orthogonal-label, aligned-phase and physical-phase variants remain
the mandatory controls.

## Reproduction

```powershell
python working/coherent_collision_gate.py
python working/coherent_collision_kernel.py
```
