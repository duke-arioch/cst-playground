# Covariant evaluation-state backreaction cone gate

## Verdict

**PASS for existence; FAIL for derivation.**  The smallest exact covariant
archive cone contains a positive nonfactorizing evaluation state that produces
a real charge-conditioned geometry response while preserving normalization and
DGC.  But a second equally covariant full-support cap produces zero response.
The existing law therefore permits backreaction without selecting it.

Nothing is promoted into the programme by this gate.

This is a theorem about the positive/Born-weight sequential process.  It does
not construct a quantum decoherence functional, Hilbert-space operator, or
quantum geometry state.

## Why this is the smallest honest cone

At stage 3 all Hasse graphs are forests (at most
2 Hasse edges), so the `Z3 x Z3` vertex charges still
determine the complete Hasse-edge archive.  After quotienting vertex relabeling
and the 48-element `GL(2,3)` internal symmetry, the terminal positive cone has
19
covariant rays.  Its backward image has rank
3
on the 3
stage-2 invariant sectors: the full covariant stage-2 span is reached.

The stage-4 calculation is only a charge-coarse horizon check because cycle
fibers first appear there; it is not counted as a full-archive theorem.

## Two preregistered caps

For each cap `Omega`, backward completion defines

```text
h_n(s) = sum_t Q_n(t|s) h_(n+1)(t),
P_n(t|s) = Q_n(t|s) h_(n+1)(t)/h_n(s).
```

### Constant canonical-state cap

The full-support invariant choice `Omega=1` produces, at exact horizon 3,

```text
TV[next geometry | neutral chain,
   next geometry | nonneutral chain] = 0.122641473179.
```

All eight nonzero charges agree internally to TV
8.327e-17.  The completed evaluation
state is strongly nonfactorizing: on the chain sectors, `h_2 V` spans a
max/min ratio 12.6052174267.

At the charge-coarse horizon-4 check the response is
0.114138887869, a change of
0.00850258531015.  The root probability
of producing a relation also changes across horizons 2, 3 and 4:

```text
0.279181488939,
0.283976939018,
0.289272981743.
```

Because stage 4 omits cycle-memory fibers, these changes do not prove genuine
full-archive horizon dependence.  They show that projective consistency has
not been certified by the available coarse extension.

### Inverse-potential control

The equally invariant full-support choice `Omega=1/V` gives exact-horizon-3
geometry-response TV 8.327e-17 and charge-coarse horizon-4 TV
1.082e-15.  It cancels charge context, as predicted by the
factorized Doob theorem.

## Normalization and DGC

All completed transition rows normalize to maximum residual
4.330e-15; cap and backward-state `GL(2,3)` covariance holds to
1.137e-13.  Along any event history,

```text
product P = product Q * Omega(final)/h_1(root).
```

The `h` factors telescope.  Since the raw TP-plus-decoration history weight
and both caps depend only on the final decorated causet, DGC follows
analytically at the primary exact-archive horizon.

## Meaning

The remaining branch is nonempty: a state can make conserved incidence context
backreact on geometry without sacrificing DGC.  But the result is not a new
law.  The response changes from 8.327e-17 to
0.122641 solely by changing the terminal evaluation state,
and the charge-coarse stage-4 extension does not reproduce the stage-3
magnitude.  Since that extension omits cycle memory, full-archive projective
horizon consistency remains open.

Thus the honest classification is:

```text
contextual covariant backreaction: state-available, not law-derived.
```

The next scientific question is no longer existence.  It is whether an
independent state principle selects a projectively consistent nonfactorizing
ray.  Without such a principle, choosing the responsive cap would be a boundary
condition, not an explanation.

## Premortem ledger

| check | status | note |
|---|---|---|
| Analytical test first | CLEAN AFTER REDESIGN | Arbitrary-cap existence rejected as tautological. |
| Observable | CLEAN | Charge-conditioned next-geometry marginal. |
| New assumption | CLEAN | Both caps remain explicit state choices. |
| Algorithm artifact | CLEAN | Deterministic state sums; horizon drift reported. |
| Effect size | CLEAN | Nonzero TV, zero control and drift all quantified. |
| Simplest alternative | CLEAN | Terminal-state reweighting is the interpretation. |
| Falsifiability | CLEAN | A rank-one image or universal zero response would have closed the branch. |
