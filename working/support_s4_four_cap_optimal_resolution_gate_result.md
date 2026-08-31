# Optimal S4 four-cap resolution gate

## Verdict

**THE OPTIMAL FOUR-CAP RESOLUTION IS TIGHTLY BRACKETED, AND IS STRICTLY
LOWER THAN THE ISOLATED THREE-CAP RESOLUTION.**

On the same seven-position carrier used by the shared-pair descent gate, one
global `S4`-covariant parent was required to reproduce all six canonical pair
laws at a common strength. A strictly positive construction and an
independent balanced PSD dual give

\[
 0.847015537132\leq \eta_4 < 0.847025537132.
\]

The numerical boundary estimate is

\[
 \eta_4^\ast=0.847020537132.
\]

This replaces the earlier scheduler value `0.433771744568` as our best
four-cap lower bound. The scheduler was a deliberately simple construction,
not close to optimal.

## Why the optimization is complete

The four cap rays lie in the seven-position natural-order carrier and have
mutual overlap `-1/6`. Averaging any feasible parent over `S4` preserves all
six canonical pair marginals, so restricting to `S4`-covariant parents loses
no solutions.

After that averaging, the unfixed higher correlations consist of:

```text
representative triple operator    4 real commutant parameters
quadruple operator                2 real invariant parameters
total                             6 real parameters
```

The triple stabilizer representation contains two trivial copies and one
standard doublet; the full four-cap representation is trivial plus standard.
These six parameters therefore span the complete symmetric higher-correlation
freedom. This is not a six-parameter ansatz inside a larger unknown family.

Hamming weight reduces the sixteen parent effects to five spectral
representatives without weakening positivity.

## Two-sided certificate

At the lower endpoint, the higher correlations were reoptimized rather than
copied from the boundary solution:

```text
eta                                      0.847015537132
optimized common positivity margin      4.079437e-7
minimum effect eigenvalue                4.079431e-7
completeness residual                    2.22e-16
six-pair marginal residual               1.11e-16
full 24-permutation covariance residual  6.66e-16
```

Thus the lower endpoint is a genuinely positive primal construction, not a
boundary matrix accepted through a numerical tolerance.

At the upper endpoint the optimized common margin is negative. The gate then
constructs positive dual eigenray weights whose parameter coefficients cancel:

```text
eta                                      0.847025537132
optimized common positivity margin     -4.014866e-7
balanced PSD dual objective             -3.806190e-7
active dual eigenrays                    7
parameter-balance residual               8.80e-17
trace-normalization residual             1.11e-16
minimum dual eigenvalue                 -2.08e-17
```

The negative balanced dual objective excludes every point in the complete
six-parameter family at the upper endpoint.

## Resolution sequence

The certified finite-support sequence is now

```text
maximal canonical pair law             eta2 = 0.867543491135
maximal isolated triple parent         eta3 = 0.847041446561
optimal four-cap parent                eta4 in [0.847015537132,
                                                 0.847025537132)
```

Consequently

\[
 \eta_2>\eta_3>\eta_4
\]

is certified, not merely suggested numerically. The pair-to-triple loss is
about `2.0502e-2`; the triple-to-four loss is much smaller, between
`1.5909e-5` and `2.5909e-5`.

## Interpretation

This is the first clean quantitative evidence in the program that requiring
one observer law across a larger overlap complex costs a little additional
resolution even after all allowed higher correlations are optimized. It also
shows that the dramatic loss in the pair-scheduler construction was an
artifact of that construction, not a fundamental four-cap cost.

The smallness matters. It is consistent with the possibility that the
resolution sequence approaches a positive limit, and also with slower decay;
three finite values cannot distinguish those behaviors. Nothing here derives
an all-causet observer functor, monotonicity for every larger context, or a
continuum scaling law.

The result is conditional on the declared canonical pair-correlation law. It
classifies the best global completion of that law on this carrier; CST alone
still does not select that observer law.

## Premortem audit

| check | status | note |
|---|---|---|
| Analytical test first | CLEAN | `S4` averaging and commutant decomposition reduce the full feasibility problem to six parameters and five spectral representatives. |
| Observable well-defined | CLEAN | All six pair effects live on one seven-position carrier and use one common resolution parameter. |
| Smuggled assumptions | PRICED | The canonical pair law is a declared observer-law input, not derived from bare CST. |
| Physical vs artifact | CLEAN | The upper no-go is a balanced PSD dual, not optimizer failure; the lower point is strictly positive. |
| Effect size | SMALL BUT RESOLVED | The three-to-four gap is only `1.59e-5` to `2.59e-5`, but the entire certified interval lies below `eta3`. |
| Simplest alternative | CLEAN | The earlier scheduler remains an explicit but highly conservative lower-bound construction. |
| Falsifiability | CLEAN | A positive parent at the upper endpoint, failure of dual balance, or a negative lower effect refutes the bracket. |

## Reproduction

```text
python working/support_s4_four_cap_optimal_resolution_gate.py
```

All 16 machine gates pass.
