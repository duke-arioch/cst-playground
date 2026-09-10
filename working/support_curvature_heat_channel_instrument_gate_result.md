# Curvature heat-kernel qutrit instrument

## Verdict

**The channel construction passes exactly; integration with the recent event
kernel fails.**  Conditional on the already available qutrit clock action, the
`Z3` curvature heat law defines a CPTP random-unitary instrument

```text
I_phi,t(rho) = q_t(phi) Z^phi rho Z^-phi.
```

Its unread channel is

```text
Phi_t(rho) = exp(-t) rho + (1-exp(-t)) Diag(rho),
```

with worst canonical residual `4.441e-16`.  Thus the
curvature heat semigroup is exactly Fourier-dual to the ordinary qutrit
dephasing/visibility semigroup already encountered in the Hesse arm.

This is a real cross-connection, but not a derivation of the coupling or its
rate.  It says that **if** the selected cycle character acts by the existing
clock, the curvature diffusion exponent and quantum visibility exponent are
the same parameter.

## Channel and retained record

The minimal dilation is

```text
V_t|psi> = sum_phi sqrt(q_t(phi)) |phi> tensor Z^phi|psi>.
```

It is an isometry, not collapse.  Keeping `|phi>` retains a coherent flux
archive; dephasing or reading that archive is the separately classified
publication operation.

For every tested pair of face areas:

| Gate | Worst residual |
|---|---:|
| channel composition | `2.291e-16` |
| heat probability convolution | `2.220e-16` |
| archive coisometry | `2.220e-16` |
| coarsened Stinespring map | `4.157e-16` |
| forward/reverse face order | `2.220e-16` |

The archive coisometry groups two retained increments by
`phi_total=phi_1+phi_2`; no character label is resampled or discarded.

## What backreacts?

At unit area, a clock-basis state is fixed.  A uniform coherent qutrit becomes
mixed with

```text
purity       = 0.423557
entropy      = 1.403520 bits.
```

The complementary geometry record changes by trace distance
`0.610253` between those two qutrit inputs.  Hence the
interaction is reciprocal at the level of **geometry coherence**.  But every
input gives the same flux probabilities, to residual
`1.110e-16`.  The qutrit does not change
which curvature outcome occurs.  This is coherent-record backreaction, not a
modified classical growth law and not yet an escape from the S&S probability
obstruction.

## Hard control: actual factorized history weights

Multiplying the recent scalar complete-history weights by the heat face factor
does not leave the bare heat marginal.  It induces:

| area | induced `P(Phi=0)` | effective visibility | `exp(-t)` |
|---:|---:|---:|---:|
| 0.0 | 1.000000 | 1.000000 | 1.000000 |
| 0.1 | 0.991637 | 0.987456 | 0.904837 |
| 0.5 | 0.957607 | 0.936411 | 0.606531 |
| 1.0 | 0.916861 | 0.875292 | 0.367879 |
| 2.0 | 0.855114 | 0.782671 | 0.135335 |
| 5.0 | 0.803841 | 0.705761 | 0.006738 |

The induced channel fails composition:

```text
maximum probability-semigroup residual = 0.099495
maximum channel-semigroup residual     = 0.149242
```

Its infinite-area limit is nonuniform by
`0.467311` and is not convolution-idempotent by
`0.139742`.  Therefore this is not a harmless change
of rate or parameterization.  The factorized event kernel and the curvature
heat semigroup are different dynamics.

## Consequence

We have gained an exact bridge:

```text
Z3 curvature heat flow
    <Fourier duality>
qutrit dephasing / Hesse visibility flow.
```

But the bridge also exposes the outstanding architectural choice.  The heat
semigroup works with the canonical independent cycle law; the recent
factorized event weights destroy it.  We cannot keep both unchanged.

The next foundational gate should therefore stop adding quantum machinery and
classify the smallest replacement of the scalar event weight whose induced
cycle marginal is the heat semigroup while preserving incidence conservation,
diamond birth-order covariance, reflection, and spectator Bell ratios.  If no
such local replacement exists, the heat action belongs at completed-history
level only and the underlying event process must remain different.

## Premortem status

The clock coupling is an explicit conditional bridge and is not adopted as a
new law.  The retained environment is not called a published fact.  The boring
explanation—ordinary dephasing noise—is the correct one until a reverse change
in growth probabilities is lawfully derived.

Reproduce with:

```text
python working/support_curvature_heat_channel_instrument_gate.py
```
