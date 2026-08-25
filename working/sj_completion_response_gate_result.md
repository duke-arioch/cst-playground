# A state-first completion selector exists, but its strength is not fixed

## Result

The first algebra--state--response gate passes its structural target.

On the old `K2,2` boundary, let

```text
o = (phi_2 - phi_3)/sqrt(2)
```

be the completion-odd field mode.  The Sorkin--Johnston state gives

```text
response(S_+) = 0,
response(S_-) > 0,
```

for every one of the 162 retarded kernels tested.  This is not a numerical
accident.  It follows from the causal symmetry:

* the parent and the `S_+={0,1,2,3}` child couple identically to maxima 2 and
  3, so `o` remains an exact null mode of their commutators and SJ states;
* the `S_-={0,1,2}` child has a new link from 2 but not 3, so `o` is no longer
  a commutator null mode and acquires strictly positive SJ variance.

The reflected support `{0,1,3}` gives exactly the permutation-conjugate state.

## Numerical audit

The link coefficient was fixed to one while two covariant choices for the
long-distance part of the retarded kernel were varied:

```text
R(k)  = L + k(C-L),       0 <= k <= 2,
R(mu) = C + mu C^2,      -1 <= mu <= 1.
```

| kernel | parameter | `S_-` odd activation | `S_+` odd activation |
|---|---:|---:|---:|
| link only | `k=0` | `0.342076418646` | `1.68e-18` |
| causal matrix | `k=1` | `0.305294079596` | `-5.47e-17` |
| interval | `k=2` | `0.240570024672` | `5.82e-16` |
| path | `mu=-1` | `0.342076418646` | `-5.47e-17` |
| path | `mu=0` | `0.305294079596` | `-5.47e-17` |
| path | `mu=1` | `0.240570024672` | `6.70e-17` |

Across the full grid:

```text
maximum |S_+ activation|                 1.06e-15
S_- activation range          0.240570024672 .. 0.342076418646
S_- strength variation                           factor 1.421941
maximum old-commutator change                         0.0
maximum positivity violation                       1.03e-15
maximum exchange-covariance residual               2.55e-15
maximum disconnected-spectator residual            2.39e-15
```

All residuals are at floating-point eigensolver precision.

## Why this is more than relation counting

Neither birth changes any causal relation among the four old events, and the
old commutator block is identical before and after the birth.  Nevertheless,
restricting the **new global SJ state** to that unchanged old algebra changes
its covariance.  In the asymmetric child this specifically activates a mode
that was previously null.

Thus the signal belongs to the state assignment, not to a rewritten old
algebra or an inserted archive coefficient.  It is a finite causal-set version
of background response: changing the future geometry changes the state seen
on an embedded earlier algebra.

The `S_+` child does change exchange-even sectors of the state; it is only the
completion-odd sector that remains exactly dark.  The selector is therefore
specific rather than a claim that the symmetric birth produces no response.

## What has and has not been selected

Selected without fitting:

* the field mode that carries completion asymmetry;
* the exact zero/nonzero distinction between the two persistent cylinders;
* its exchange transformation law;
* positivity and disconnected-spectator locality.

Not selected:

* the retarded propagator or field dynamics;
* the numerical strength of the activation;
* a map from covariance response to growth probability;
* full register-aware Bell causality with causally connected common
  spectators;
* an all-stage or continuum state.

The 42% kernel variation is the correct warning: assigning a numerical
backreaction coefficient now would reintroduce an arbitrary modelling choice.

## Interpretation for the CST programme

This is the first clean bridge on this line between the exact CST cylinder
law and a quantum state response:

```text
K2,2 completion geometry
        -> completion-odd field mode
        -> SJ state activation
        -> potential quantum source for the S_-/S_+ cylinder contrast.
```

It avoids the failed architecture in which a finite archive was given an
ad-hoc feedback operator.  The causal geometry itself determines whether the
odd sector is dark or active; the quantum state supplies the response.

It is not yet backreaction.  Backreaction begins only if a scalar or operator
constructed from this response can enter the growth law while preserving
normalization, covariance, positivity and register-aware Bell causality.

## Next gate

Do **not** fit a coefficient to the activation magnitude.  The next minimal
question is whether the symmetry-protected response can be inserted into the
already proved two-cylinder martingale without breaking Bell causality.

A safe ansatz is to keep its amplitude symbolic and classify all covariant
linear reads of the old covariance response.  The gate should then test:

1. cancellation between `S_-` and `S_+` after the CSG normalization;
2. invariance under removal of common causally connected spectators;
3. positivity for a nonzero interval of the symbolic coupling;
4. whether sewing two births gives a path-independent state transport.

Failure would mean the SJ response is a legitimate diagnostic of geometry but
cannot drive Bell-causal growth.  Passage would produce the first actual
state-derived backreaction channel in the project.

Machine-readable output: `sj_completion_response_gate.json`.
Implementation: `sj_completion_response_gate.py`.
