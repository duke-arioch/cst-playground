# Causal-S3 two-orbit stationarity gate

## Required observable correction

Once full `GL(2,3)` is weakened to causal `S3 x J`, line and transverse marks
are different physical symmetry orbits. The first-birth cylinder must therefore
resolve four outcomes:

```text
unlinked, neutral linked, line linked, transverse linked.
```

Recombining the last two into “nonneutral” would hide a physical distinction
and could create artificial stationarity.

## Analytic horizon-three result

Let `x=r_L^2>0` and `y=r_T^2>0`. The two decoration-ratio stationarity
conditions have signed cross products

```text
Delta_neutral/line
 = -[lambda(1,1)+lambda(2,1)]
   [0.01516006863 x + 0.01502186753 y],

Delta_neutral/transverse
 = -[lambda(1,1)+lambda(2,1)]
   [0.01502186753 x + 0.07552394095 y].
```

Every factor in brackets is strictly positive for a positive CSG law and
positive full-support edge amplitudes. Both cross products are therefore
strictly negative. There is no interior horizon-two to horizon-three root, so
no fit and no horizon-four prediction are licensed.

This failure is not caused by fine sewing or coordinates:

```text
fine-V sewing residual             1.25e-17
coordinate-convention law residual 5.55e-17
```

The shared nonzero-modulus `GL` control also fails and approaches the trivial
zero-weight boundary.

## Decision

```text
second causal-orbit scalar modulus exists          YES
parent-charge scalar beyond edge + boundary        NO
two-orbit modifier preserves sewing                YES
resolved H3 stationarity                           ANALYTICALLY IMPOSSIBLE
minimal positive scalar dynamics                   CLOSED
multi-leg/context-dependent tensor                 NEXT OPEN DYNAMICAL CLASS.
```

The important distinction is that the new modulus is kinematically real but
dynamically unable to cure the cylinder drift. We have now closed the scalar
branch under the actual causal symmetry, rather than only under the stronger
full-`GL` assumption.

Reproduce with:

```text
python working/causal_s3_orbit_stationarity_gate.py
```

