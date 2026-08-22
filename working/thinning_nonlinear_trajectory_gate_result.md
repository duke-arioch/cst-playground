# Nonlinear projected-thinning trajectory gate

## Question

Does the finite tangent result extend to a nonlinear running CSG trajectory
that can be tested for manifoldlike interval structure?

## Premortem decision rule

The trajectory had to survive five checks before an interval simulation:

1. resolved nonlinear fixed points;
2. local attraction;
3. small error after closing to low cumulants;
4. agreement across horizons and root starts;
5. agreement between Hellinger and Euclidean projection controls.

The interval simulation was not authorized to proceed if this kinematic gate
failed.

## The fixed-dimensional closure fails

The smallest explicit lift was

```text
log t_k = k log s + C(k,2) A + C(k,3) B,
```

where `A=delta_2` and `B=delta_3-3 delta_2`.  After a thinning step, the fitted
`t_1` was reset to the continuum-selected density `s`, and the output `(A,B)`
was lifted back to all source couplings.

This is a modelling choice, not a CST identity.  It failed its primary gate:
the `N=5,6` Hellinger roots retained residuals of order `0.003--0.012`, moved
substantially with horizon and density, and became marginal at small `s`.  The
costly `N=7` root sweep was stopped once the predeclared failure condition was
met.  No fixed trajectory may be inferred from this closure.

## Closure-independent nonlinear cascade

A weaker nonlinear test is exact and needs no lift: pass each best-CSG target
law directly into the next map in the finite cascade
`7 -> 6 -> 5 -> 4 -> 3`.

| `s` | affine Hellinger final `delta_2` | nonlinear Hellinger | nonlinear Euclidean | metric separation |
|---:|---:|---:|---:|---:|
| 0.02 | 0.02479 | 0.02505 | 0.02683 | 0.00177 |
| 0.05 | 0.05573 | 0.05701 | 0.09018 | 0.03316 |
| 0.10 | 0.09389 | 0.09759 | 0.15244 | 0.05485 |

All projections succeeded, the worst projection TV was `0.002853`, and the
normalization residual was `1.1e-15`.  The primary Hellinger nonlinear result
stays within `0.00370` of the affine prediction.  Euclidean projection becomes
scheme-sensitive away from the sparse cell because it underweights rare
causet sectors.

Thus the finite driven displacement is real, but it does not define an
infinite trajectory: every direct step loses one coupling.

## The surviving coherent direction

Changing `A` coherently changes all source coordinates as

```text
delta_k = C(k,2) A.
```

The full linear rectangular cascade predicts gains

```text
s=0.02: 1.010
s=0.05: 1.025
s=0.10: 1.044.
```

At `s=0.05`, direct nonlinear perturbations `A=+/-0.1` give response ratios
`1.054` and `1.023`, agreeing with that prediction.  The cubic direction has
linear gain `0.129`; nonlinear `B=+/-0.1` gives `0.151` and `0.129`.

This corrects the interpretation of the tangent norm.  Generic perturbations
contract, but a coherently extended pair cumulant is near-marginal and can be
slightly amplified.  It is not a freely adjustable high-dimensional archive
mode.

## Positive moment-lift connection

The hierarchy

```text
t_k = sum_a w_a s_a^k
```

is a positive mixture of TP rates.  For `B=0`,
`log t_k=k log s+C(k,2)A` is exactly a lognormal rate mixture, with `A` the
variance of the log-rate.  This supplies a concrete interpretation: forgetting
archive information can appear in the bare geometry as fluctuating local
growth rate.

Naively truncating the generated hierarchy after positive `B` violates
infinite Hankel positivity, explaining why the cubic cumulant lift failed.
The actual finite projected moments are better behaved.  Three-node Gaussian
quadrature reconstructs the first `7 -> 6` Hellinger target exactly at the two
moderate densities:

| `s` | normalized rate nodes `s_a/t_1` | weights |
|---:|---|---|
| 0.05 | `(0.5132, 0.9925, 1.8037)` | `(0.0112, 0.9729, 0.0159)` |
| 0.10 | `(0.4991, 0.9880, 1.7673)` | `(0.0185, 0.9545, 0.0270)` |

Two nodes miss the fifth moment by roughly `1.6%--2.3%`.  At `s=0.02`, the
three-node reconstruction assigns weight `2.4e-11` to a negative node because
the weakly constrained highest coupling bends outside the Stieltjes cone; the
all-density positive-lift gate therefore does not pass.

The observed rank three fits inside the nine-dimensional coherent archive,
but archive capacity is not a derivation.  No map from the `M9` instrument to
these rate nodes and weights has yet been obtained.

## Decision and next gate

The nonlinear finite drift and coherent pair channel are established.  An
infinite nonlinear trajectory is not.  Consequently the interval simulation
was correctly withheld.

The next minimal construction is to project thinning **directly onto the
positive rank-three moment cone**, rather than onto arbitrary CSG couplings and
then extrapolating cumulants.  This gives an infinite positive sequence at
every step and a finite archive-sized lift.  Only if its nodes and weights run
robustly across density, horizon and projection controls should its large-`N`
interval profile be tested.

Reproduction:

```text
python working/thinning_nonlinear_direct_cascade.py
python working/thinning_archive_moment_lift.py
```
