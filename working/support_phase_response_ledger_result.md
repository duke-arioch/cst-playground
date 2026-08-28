# Operational phase-response ledger

## Verdict

**The free phase is measurable boundary data, not an empty parameter.**

The invariant one-top projector `P_plus` has expectation `s` and therefore
separates `s=1/3` from `s=1` immediately.  More generally, the complete
lawful collective response has generic differential ranks

| collective tops | response rank | phase dimension |
|---:|---:|---:|
| 1 | 1 | 8 |
| 2 | 7 | 8 |
| 3 | 8 | 8 |

Thus three tops are the first depth at which the existing boundary algebra is
**locally complete** for all eight generic directions of `D3/S3`.  This is a
local-identifiability theorem, not yet a proof that no widely separated
phases share the same three-top response.  Twelve additional random full-rank
states reproduce the rank sequence `1,7,8` exactly.

## A genuine cubic witness

The missing two-top direction is not just dimension counting.  At the generic
control state, the two-top Jacobian has a null direction with residual
`8.928e-12`.  The two positive states

```text
sigma_plus/minus = sigma_generic +/- 0.05 v_null
```

are not related by `S3`; their minimum one-copy orbit distance is
`0.071510`.  Nevertheless their *complete* invariant
responses obey

| tops | maximum entry difference | trace distance |
|---:|---:|---:|
| 1 | 7.319e-14 | 0.000000000 |
| 2 | 3.955e-14 | 0.000000000 |
| 3 | 5.767e-04 | 0.014986613 |

So every one- and two-top physical observable is blind to this pair, while a
three-top observable separates it.  Constructively, the positive Helstrom
projector of their three-top difference lies in the certified commutant with
invariance residual `6.384e-15` and gives response
gap `0.014986613`.  Even the simple symmetric three-cycle read detects
the pair, with gap `0.000867224`.  This is a genuine cubic
collective effect, not merely an optimized tomography witness.

## Named physical responses

The simplest invariant reads already have transparent meanings:

```text
<P_plus>                    = Tr(sigma P_plus)
<E_equal(12)>               = sum_a sigma_aa^2
<Swap(12)>                  = Tr(sigma^2)
<E_equal(123)>              = sum_a sigma_aa^3
<(Cycle_123+Cycle_132)/2>   = Tr(sigma^3).
```

Their benchmark responses are

| phase | `P_plus` | pair equality | purity/swap | triple equality | cubic cycle |
|---|---:|---:|---:|---:|---:|
| standard_sector | 0.000000 | 0.333333 | 0.500000 | 0.111111 | 0.250000 |
| maximally_mixed | 0.333333 | 0.333333 | 0.333333 | 0.111111 | 0.111111 |
| coherent_uniform | 1.000000 | 0.333333 | 1.000000 | 0.111111 | 1.000000 |
| generic_phase | 0.397941 | 0.362324 | 0.459074 | 0.139917 | 0.254124 |

For the unbroken family `sigma_s`, pair and triple equality remain exactly
`1/3` and `1/9`; they cannot see `s`.  But `P_plus=s`,
`Swap=s^2+(1-s)^2/2`, and the symmetric cycle is
`s^3+(1-s)^3/4`.  The coherent coordinate is therefore visible without a raw
label frame.

Because each twirled state is itself invariant, its optimal Helstrom effect
also belongs to the lawful commutant.  Operational trace distances are

| phase pair | one top | two tops | three tops |
|---|---:|---:|---:|
| standard_sector / maximally_mixed | 0.333333 | 0.555556 | 0.703704 |
| standard_sector / coherent_uniform | 1.000000 | 1.000000 | 1.000000 |
| standard_sector / generic_phase | 0.397941 | 0.643423 | 0.788237 |
| maximally_mixed / coherent_uniform | 0.666667 | 0.888889 | 0.962963 |
| maximally_mixed / generic_phase | 0.064608 | 0.141202 | 0.166924 |
| coherent_uniform / generic_phase | 0.602059 | 0.842748 | 0.937506 |

These trace distances determine the equal-prior single-shot success
probability `(1+D)/2`; they are not asymptotic or fitted effects.

## Prediction ledger

| read | minimum tops | status | what it distinguishes |
|---|---:|---|---|
| P_plus | 1 | intrinsic | the complete unbroken one-parameter family |
| pair equality E12 | 2 | intrinsic | part of the diagonal classical shadow; blind to s on sigma_s |
| swap S12 | 2 | intrinsic | purity and part of the coherent phase |
| complete A2 commutant response | 2 | intrinsic | generic differential rank 7 of 8; one continuous direction remains |
| triple equality E123 | 3 | intrinsic | third diagonal moment; blind to s on sigma_s |
| symmetric three-cycle | 3 | intrinsic | a cubic spectral coordinate |
| complete A3 commutant response | 3 | intrinsic | all eight generic phase directions locally |
| history K_t, Q, and current caps | 1 | intrinsic null response | no phases through growth probability or current cap conditioning |
| named-label projectors | 1 | excluded | not a physical read without a retained reference frame |
| durable label pointer or scalar singlet cap | 1 | new structure | changes/selects the state rather than merely reading it |

The crucial null row is dynamical: present `K_t`, `Q`, and caps factor as the
identity on the internal qutrit (factorization residual
`0.000e+00`).  They transport the phase but do not
feed it into visible growth probabilities.  Consequently the present model
predicts phase-dependent **collective boundary interference**, not
phase-dependent causal-set geometry.

## Consequence for the programme

The global state input now has an operational specification:

```text
one top    -> reads the unbroken coordinate s
two tops   -> supplies quadratic/equality/purity data, generic rank 7
three tops -> supplies the first locally complete generic phase response
growth     -> presently phase transparent.
```

This is enough to package the finite theory without choosing a vacuum.  A
benchmark state may be selected for a later continuum experiment, but its
status remains a boundary condition.  The next physics question is no longer
which state the frozen axioms secretly choose; it is whether a lawful
coarse-grained observable can carry one of these certified boundary response
coordinates into scalable geometric phenomenology.

No pointer, scalar cap, raw-label frame, backreaction law, or state-selection
axiom was added.
