# Incidence-flow heat-kernel result

## Kinematic and covariance gates

The corrected same-sign incidence shift

```text
(q_i,q_j) -> (q_i+g,q_j+g)
```

passes every prerequisite tested.  It closes on `100%` of reachable moves at
stages 2--4, whereas the opposite-sign neutral shift closes on `0%`.  A broader
single-register control, including isolated vertices, closes on `0/161,688`
moves.  Over exponent-two decorations the neutral and incidence rules collapse,
confirming that the `Z3 x Z3` carrier is needed to expose the distinction.

The growth weights obey the locality statement predicted by the fusion arm:

| stage | disjoint comparisons | maximum disjoint residual | overlap comparisons | changed on overlap |
|---:|---:|---:|---:|---:|
| 2 | 72 | `0` | 1,296 | `37.037%` |
| 3 | 28,080 | `0` | 178,848 | `37.037%` |

Thus incidence changes outside an event's maximal support are exactly invisible
to that event, while overlapping changes can alter its weight by as much as a
factor-level relative change of `3.0552`.

## Correction to the proposed homology identification

`coker(B)` for the unsigned edge-to-vertex incidence map classifies ambient
vertex-register constraints.  It is not generally ordinary graph `H1`.  The
one-edge causet already gives `9` vertex-cokernel characters over `Z3 x Z3` but
only `1` edge-cycle character.  These objects should not be identified without
an additional chain-complex theorem.

Every reachable geometry block through stage 4 is connected under incidence
flow.  The interpretation is therefore sharper: growth selects the trivial
cokernel coset `Im(B)`, and legal edge changes act transitively inside the
reachable quotient.  The cokernel is a superselection label for ambient sectors,
not a multiplicity of disconnected sectors inside the generated state space.

## Free heat-kernel test

For every fixed causet geometry, the reachable states were made into a weighted
graph whose links are all legal nonzero incidence shifts.  Positive
`h_sigma=(parent count, grandparent flag)` rates weight the links.  The tested
kernel was the normalized graph heat kernel

```text
H_C(t) = exp(-t L_C),
```

with an identity floor and a bounded rank-one cross-geometry completion.  It is
positive definite and can be read as `Phi(I)` for the single-Kraus CP map with
Kraus operator `sqrt(H_C)`.  Stage-2 anatomy and recursion through stage 3 were
fit; stage-3 anatomy and stage-4 recursion remained sealed.

| model | trained stage-3 error | held-out stage-4 error | held-out same-geometry retention | held-out cross ratio |
|---|---:|---:|---:|---:|
| zero-flow control | `28.699%` | `75.282%` | `7.04%` | `28.97` |
| fixed-time incidence heat | `27.732%` | `79.198%` | `0.934%` | `3.59e-6` |
| accumulated `t_n=(n-1)t` heat | `27.437%` | `79.046%` | `3.91%` | `3.53e-6` |

All versions are full rank, well conditioned, `J`-closed, and preserve the
previous physical clock `M2`.  The failure is therefore not positivity,
conditioning, symmetry, closure, or clock loss.  Free incidence heat slightly
helps the fitted recursion but generalizes worse than no flow and misses both
held-out coherence sectors.

## The new obstruction: dynamical acceleration

Choosing heat time independently at each stage isolates the scale needed to
match exact same-geometry coherence:

| rates | time matching stage 2 | time matching stage 3 | required ratio | stage-3 coherence at `2 t_2` |
|---|---:|---:|---:|---:|
| uniform | `0.20792` | `2.20447` | `10.60` | `0.01502` |
| fitted `h_sigma` | `0.20792` | `1.95575` | `9.41` | `0.0199` |

A stationary semigroup predicts ratio `1`; one heat step per growth step predicts
ratio `2`.  The exact future kernel requires an effective acceleration near a
factor of ten.  An arbitrary stage-dependent heat coefficient could interpolate
this, but would explain nothing and would not be an all-stage law.

## Consequence

The conserved incidence law remains the correct kinematic skeleton, but the
generator cannot be free diffusion on the reachable state graph.  The next
minimal generator must be conditioned on growth events whose consumption support
overlaps the shifted Hasse edge.  Its rates should be derived from the measured
change in growth weight, with disjoint rates exactly factored, rather than fitted
as an explicit function of stage.  This is the first point where the fusion
light-cone mechanism becomes a required dynamical term rather than motivation.

## Reproduction

```powershell
python working/incidence_flow_kinematics.py
python working/incidence_flow_heat_kernel.py
python working/incidence_heat_timescale.py
```
