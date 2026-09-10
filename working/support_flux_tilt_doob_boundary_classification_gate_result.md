# Flux tilt: homogeneous Doob law or boundary state?

## Verdict

**The homogeneous Doob interpretation fails; the fixed-horizon boundary
interpretation passes exactly.**  The measured flux tilt is

```text
b = [1.03595148295, 0.128972817541, 0.128972817541],
b(0)/b(+-1) = 8.032324.
```

It is strictly positive and nonconstant.  For the irreducible `Z3` heat
semigroup, Perron--Frobenius makes the constant vector the unique strictly
positive eigenfunction.  Directly,

```text
best Lb=lambda b residual          = 0.366250
relative eigen residual            = 0.605720
homogeneous Chapman-Kolmogorov max  = 0.075551.
```

Therefore `b` is not a harmonic function of the bare heat generator and does
not define a time-homogeneous Doob transform.

## What does work: a terminal bridge

For any fixed horizon `T`, define

```text
h_s = Q_(T-s)b,
K_(s,t)(x,y) = Q_(t-s)(x,y) h_t(y)/h_s(x).
```

This is an exact time-inhomogeneous Markov bridge.  It composes at arbitrary
intermediate cuts and its endpoint from flat flux is precisely

```text
r_T(phi) = q_T(phi)b(phi)/sum_psi q_T(psi)b(psi).
```

Across four horizons:

| bridge audit | worst residual |
|---|---:|
| Chapman--Kolmogorov composition | `2.220e-16` |
| row stochasticity | `2.220e-16` |
| endpoint tilted law | `1.110e-16` |
| reflection covariance | `1.665e-16` |

The same early `0.1` step depends on the terminal horizon:

| horizon | probability remain flat | TV from bare heat step |
|---:|---:|---:|
| 0.5 | 0.981824 | 0.045265 |
| 1.0 | 0.970073 | 0.033515 |
| 2.0 | 0.952266 | 0.015708 |
| 5.0 | 0.937480 | 0.000922 |
| 10.0 | 0.936565 | 0.000006 |

The diameter between those early-step laws is `0.045259`.
That is future-boundary dependence, not a stationary local law.

## It is not merely an initial distribution

Starting the heat process in normalized `b` gives convolution `b* q_t`.
Endpoint conditioning gives the pointwise product `b q_t / Z_t`.  Their TV
separation ranges from `0.235463` to
`0.467359`.  Thus the correct reading is a
terminal likelihood/postselection, not an ordinary primordial probability
distribution.

## Microscopic ablation

The aggregate tilt should not be overinterpreted.  It combines two pieces of
the old complete-history weight:

| retained factor | flat/each-curved flux weight | TV from Haar |
|---|---:|---:|
| uniform_counting | 1.000000 | 0.000000 |
| edge_only | 1.079223 | 0.017152 |
| terminal_charge_only | 1.000000 | 0.000000 |
| full_factorized | 8.032324 | 0.467311 |
| direct_history_amplitude | 8.032324 | 0.467311 |

The charge factor is the already-classified terminal coboundary.  But the
charge-only marginal is exactly Haar; its correlation with the edge factor
amplifies the edge-only flat/curved ratio from
`1.079223` to
`8.032324`.  Removing the
known charge coboundary changes the flux law by TV
`0.450159`.  Thus most of the
apparent flat preference is boundary-potential amplification, while a smaller
edge-only bias remains.

## Unexpected exact identity after the Doob gauge

The remaining edge-only bias is not an arbitrary competitor.  The normalized
one-edge squared amplitude is itself a `Z3` heat kernel with Fourier retention
`0.400500` and effective area `0.915043`.  The
alternating sum of four independent edge marks therefore has area

```text
t_edge,diamond = 4 t_edge = 3.660171.
```

Its measured flux marginal agrees with the fourfold convolution and with
`q_(t_edge,diamond)` to residual `2.220e-16`.

This explains why adding another heat factor by **pointwise multiplication**
caused trouble.  Two independent heat increments compose by convolution:

```text
q_(t_edge) * q_t = q_(t_edge+t),
```

verified here to `1.110e-16`.  The pointwise
product used in the recent face insertion differs from that convolution by as
much as TV `0.592087`.

This is an exact marginal identity, not yet a microscopic equivalence.  The
edge law is factorized over links; the restored face term was proven
non-coboundary at fixed boundary data.  Treating the extra heat factor as an
independent additive increment would require a new retained variable or layer.
Nevertheless, we were combining the two heat-shaped objects with the wrong
composition law if we intended them to represent successive diffusion.

Consequently the exact bridge representation of the **full marginal** does not
make the entire old event kernel boundary data.  It separates the architecture:

```text
charge potential                      terminal/boundary coboundary
independent-edge flux marginal        existing heat-semigroup member
genuine fixed-boundary face action    additional interaction, not yet integrated
```

## Price of a homogeneous repair

One can always add a diagonal Feynman--Kac potential

```text
V(phi)=-(Lb)(phi)/b(phi)
```

so that `(L+V)b=0`.  Here its spread is
`2.927777` and the harmonic residual is
`9.476e-17`.  Its Doob transform is a valid Markov
generator, but its unit-time endpoint differs from the conditioned family by
TV `0.054974`.  This is a genuinely new
flatness-dependent bulk law, not a reinterpretation of the existing one.

## Consequence for the programme

The earlier intuition was close, but the ablation changes the next move:

- the factorized flux family has an exact boundary-state/bridge presentation;
- the large nonstationarity is produced by the charge coboundary amplifying the
  edge law under marginalization;
- after the correct Doob gauge, the edge-only flux marginal is already exactly
  on the curvature heat semigroup.

The next gate should therefore return to fixed charge fibres and ask whether
the edge-derived heat marginal and the genuine non-coboundary face action can
be related by a lawful coarse-graining map.  If they can, the old edge fugacity
may be the microscopic diffusion whose coarse face description is the heat
action.  If they cannot, they are distinct couplings and one must be selected
or assigned to different scales.  No programme adoption is made here.

## Premortem scope

This theorem concerns the scalar cycle marginal only.  Aggregation discards
the fixed-charge fibre information, so it cannot by itself reclassify the full
decorated event kernel.  The ablation prevents that overclaim.

Reproduce with:

```text
python working/support_flux_tilt_doob_boundary_classification_gate.py
```
