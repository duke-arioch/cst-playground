# Incidence rates and finite-size tube-network scaling

## Question

Can actual append-only tetrahedral growth select the relative abundance of
fixed-tree and tree-advancing events, and therefore remove the final rate from
the causal tube network?

The answer has two parts:

1. incidence gives a reproducible benchmark mixture and an exact local
   sweep-time generator;
2. incidence and the currently proved kernel identities do **not** uniquely
   select the mixture.  Its recoupling fraction remains a physical dynamical
   coupling unless another principle is added.

## Explicit boundary incidence

The boundary is a simplicial triangulated two-sphere.  Attaching one fresh
tetrahedron along one, two, or three connected boundary faces induces:

```text
one face    1 -> 3    fixed-tree expansion
two faces   2 -> 2    diagonal flip, requiring F recoupling
three faces 3 -> 1    fixed-tree contraction.
```

The classifier is purely combinatorial and invariant under vertex relabeling.
On the first five-vertex sample its opportunity counts are `(6,3,2)`, with
zero relabeling residual.

Relabeling covariance equates embeddings within a closure class but cannot
equate the three inequivalent closure hazards.  On that sample, three positive
local covariant laws give recoupling probabilities

```text
flip-slow   0.157895
equal       0.272727
flip-fast   0.428571.
```

Thus the finite selection gap is `0.270677` before any large-size limit.

## Incidence-only benchmark

Six deterministic-seed runs of 500 events for each law give:

```text
law         selected 1->3 / 2->2 / 3->1       recoupling
flip-slow   0.6246 / 0.2762 / 0.0992           0.2762
equal       0.4737 / 0.4483 / 0.0779           0.4483
flip-fast   0.3117 / 0.6437 / 0.0446           0.6437.
```

For the equal law, the opportunity-count prediction and observed recoupling
fraction agree within `7.834e-4`.  The value `r_F=0.448333` is therefore a
reproducible incidence-only benchmark, not a theorem-selected constant.

## Sweep-time generator and finite-size scaling

For `N` homogeneous edges, one event chooses an edge with probability `1/N`.
For any recoupling mixture `r`, the averaged channel satisfies exactly

```text
E_N = I + L_N/N,
L_N = sum_e (C_e(r) - I).
```

The verified identity residual is `4.441e-16`; the generator is trace
preserving at `1.377e-14`.  Sweep time `tau=t/N` is therefore the natural local
Poisson-jump time.  The conversion from sweeps to physical seconds remains an
overall clock choice.

All slow/equal/fast mixtures on `N=4,5,6` retain a machine-zero causal-cone
leakage.  But their observable transport differs.  At `N=6`, `tau=2`, the
local-signal radius statistic is

```text
flip-slow   0.070967
equal       0.138476
flip-fast   0.238956,
```

a spread of `0.167989`.  The corresponding global trace distances are
`0.512061`, `0.357415`, and `0.269203`.  Hence the hazard ambiguity changes
both propagation and decoherence and cannot be absorbed into the common clock.
The sizes are too small to claim a hydrodynamic exponent; these tables are the
baseline a proposed selector must reproduce.

## Why kernel consistency does not close the gap

The tempting shortcut is to identify the full-density TV pullback factor with
a Born event probability.  The executable audit refutes that identification.
For the four elementary representatives:

```text
move          Euclidean forward gain   pullback alpha   orthogonal fraction
1 -> 3        1.349048                  3.618034         0.324732
2 -> 2        1.089802                  1.000000         0.287058
3 -> 1        0.829608                  0.276393         0.034084.
```

The exact statement is backward:

```text
T^dag w_after = alpha w_before
```

with residual `4.298e-16`.  It is not a forward isometry.  On the same sample,
using Euclidean gains, pull amplitudes, or squared kernel rates gives
recoupling probabilities `0.251050`, `0.118760`, or `0.036722`: a gap
`0.214328`.  Moreover the consistency-preserving buried-vertex exponent moves
the last value by `2.287e-4` without changing the kernel shape.  Calling any
one of these a probability requires an additional record/instrument rule.

## Why simple equilibrium does not close the gap

Both the fixed-tree and tree-advancing local channels are already unital at
`1.11e-15/8.88e-16`.  Their difference on the identity is `6.66e-16`, so
unitality has rank zero: every mixture passes.

No mixture is Hilbert--Schmidt reversible.  The least-squares point is
`r=0.654139`, but its detailed-balance residual remains `1.101101`.  Exact
reversibility would require an added inverse or thermal event sector; it cannot
be obtained by tuning the existing recoupling rate.

## Spatial RG decision

An explicit blocking map now eliminates the middle memory of `A--B--C` in its
common unital fixed state `I/2`, averages the two causal orders, and traces it
out.  The one-parameter microscopic family is not closed: one block raises the
interior Choi rank from four to eight and misses the original family by
`0.4960...0.7232`, even after allowing an independent clock strength.  The
blocked family has affine rank two and exact quadratic dependence on `r`.

The full, unprojected channel flow reaches an RG-fixed family after two blocks
at residual below `1.1e-14`.  It is not universal: the slow/equal/fast channel
spread falls `0.472707 -> 0.238073` and then remains there.  A random-unitary
control continues to change by `2.259e-2`, ruling out generic idempotence of the
blocking prescription.

All three infrared channels share the fixed algebra

```text
span{I, Z tensor I},
```

with cross-law overlap one and fixed-space residual below `2.4e-14`.  Thus one
classical upstream charge is universally retained.  The complete channels are
not classical: normalized Choi negativities `0.185103/0.160686/0.160686` prove
that quantum correlations survive in transient modes.  Spatial RG therefore
turns the scalar microscopic ambiguity into a higher-rank fixed-channel
family; it neither selects nor erases it.

Polarizing the block closes the exact effective theory in six PTM couplings,
with dimensions `2 -> 5 -> 6 -> 6` and closure residual `3.471e-17`.  The
quadratic recursion has only 11 nonzero terms.  On normalized physical
channels, two transient couplings vanish after one block, two generated
couplings are slaved after the second, and

```text
kappa = PTM(IZ <- IZ),
kappa' = kappa,
kappa(r_F) = 1 - (sqrt(5)-1) r_F
```

at residual `2.665e-15`.  The infrared fixed family is therefore a line of
exactly marginal response coefficients, not an attractive universal point.

The golden map is now derived symbolically from the exact Fibonacci `F`
matrix: `PTM(Z<-Z)=2-sqrt(5)`, so the displayed `kappa(r_F)` identity has zero
symbolic residual.  The recognized six-coupling recursion also proves
symbolically that `kappa` is marginal and the fixed line is reached after two
blocks.  A five-scheme audit (symmetric/forward/backward order and middle
`Z=+1/-1`) preserves both `ZI` and `kappa` at worst `1.665e-15`.  The other
fixed-channel data remain scheme-dependent.

## Status and next target

The finite causal model now has:

- a selected microscopic Fibonacci coupling and angle;
- a selected equal edge frequency inside each homogeneous event class;
- an exact incidence classifier and local continuous-time generator;
- an explicit rate-sensitive finite-size baseline.

It does **not** have a parameter-free ratio between inequivalent closure
classes.  That ratio is a coupling constant, not a labeling ambiguity, and a
scalar beta function is insufficient because blocking first generates new
channel directions.  The closed PTM recursion, golden symbolic certificate,
and first scheme audit are now known.  Remaining: derive all eleven
coefficients directly from symbolic tube multiplication, compute alternative-
scheme closure dimensions, and prove charge-conditioned marginality
analytically.  Adding inverse/thermal events or coherent closure control
remains a physical model enlargement.

## Reproduce

```text
python working/fusion_growth_incidence_rates.py
python working/fusion_tube_network_scaling.py
python working/fusion_growth_kernel_hazards.py
python working/fusion_tube_detailed_balance_audit.py
python working/fusion_tube_rate_rg.py
python working/fusion_tube_rg_coordinates.py
python working/fusion_tube_rg_symbolic.py
python working/fusion_tube_rg_scheme_audit.py
```
