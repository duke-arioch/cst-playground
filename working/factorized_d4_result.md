# Factorized `D=4` carrier result

## Test

The minimal repair of the `D=2` fixed-algebra obstruction was tested as

```text
R4 = id_M2(physical) tensor R_M2(metric).
```

The physical factor was not an arbitrary spectator.  It was embedded into the
actual dominant `Z3 x Z3` clock branch, whose transfer eigenvalue is

```text
mu = 0.2589701769 - 0.7832898534 i
```

and whose `S3` characters are `(2,0,-1)`.  The metric factor was the successful
radius-two `h_sigma` completion with CP gap fixed to `0.005` independently of
the stage-4 residual.

## Algebraic success

The tensor factorization resolves the exact `D=2` conflict:

- the metric channel has fixed dimension one and gap `0.005`;
- the full `D=4` channel has fixed dimension four;
- its fixed algebra is `M2_physical tensor I_metric`;
- the `M2` fixed residual is `3.14e-16` and multiplication residual is zero;
- the actual clock-doublet `M2` residual is `5.43e-15`; and
- cross-clock dyads rotate by
  `-0.802924742 - 0.596080413 i`, as in the earlier carrier test.

The metric Pauli directions contract by `0.995, 0.990, 0.995`, while all four
physical matrix units remain fixed.  Thus the physical qubit and metric mixing
are genuinely separated.

The CST recursion is also inherited exactly under tensoring.  The extended
stage-3 residual is `0.002642` and the untouched stage-4 residual is `0.025527`,
identical to the scalar metric result.  The stage-4 kernel remains full rank
with condition bound `8.84e3`.

## Coherence-anatomy failure

These successes are insufficient.  A relabeling-invariant Hilbert--Schmidt
decomposition of the stage-3 kernels gives

| normalized kernel content | exact future pullback | `D=4` candidate |
|---|---:|---:|
| diagonal | `47.528%` | `82.234%` |
| same-geometry off-diagonal | `52.205%` | `1.33e-9%` |
| cross-geometry | `0.266%` | `17.766%` |

The retained same-geometry coherence ratio is only `2.54e-11`, far below the
predeclared `0.1` threshold.  The candidate obtains a small recursion residual
while moving coherence into the wrong geometric sectors.  Tensoring on the
correct clock qubit therefore does not make the metric a quantum geometry; it
merely transports a protected qubit beside it.

This is a stronger diagnosis than the raw-weight erasure audit.  The exact
future kernel says the desired quantum information is predominantly coherence
among different conserved-charge states on the **same causet**.  The
joint-multiset metric instead correlates states across different causets and
nearly diagonalizes the charge sector inside each one.

## Verdict and next minimal model

The factorized `D=4` carrier is rejected as a CST-to-QG bridge, despite passing
the algebra, clock, positivity and recursion gates.  Metric recursion error
alone is now known to be an incomplete discriminator; kernel anatomy must be a
permanent acceptance gate.

The smallest next class is a geometry-block-controlled `D=4` channel:

```text
boundary = direct sum over causet-geometry sectors
           (M2_physical tensor M2_metric),

R = direct sum_C [id_physical tensor R_metric(h_sigma, charge)]_C.
```

Within each geometry block, the full absolute-charge Gram cone and causet
automorphism projection should retain the required same-geometry charge
coherence.  A separately controlled weak cross-geometry component may be added,
but its normalized weight must remain comparable to the exact `0.266%`, not
the candidate's `17.77%`.  Fit stages 1--3 and require, on stage 4:

- recursion residual below `5%`;
- physical `M2` residual below `1e-10`;
- metric gap above `1e-3`;
- same-geometry coherence retention above `10%` of the exact pullback; and
- cross-geometry coherence within one order of magnitude of the exact value.

The Bateman--Turok process test remains gated on this geometry-coupled carrier.

## Reproduction

```powershell
python working/factorized_d4_carrier.py
```
