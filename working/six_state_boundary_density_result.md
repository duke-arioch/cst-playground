# Positive density on the six-state qualitative carrier

## Verdict

The abstract carrier admits a positive stochastic channel, but its only stationary density under any strictly-positive edge rule is the non-faithful absorbing density `diag(0,0,0,1,0,0)` on **T4, the multi-root mixed order**.  More importantly, no strictly-positive stage-independent weighting depending only on newborn `h_sigma` lifts this channel to exact causet growth.

Thus the six-state object is an exact qualitative control automaton, not an autonomous replacement for the causet geometry.

## Equal-qualitative-outcome channel

Rows are parent types and columns are child types in the order `T1,...,T6`.

```text
[0.25, 0.25, 0.00, 0.50, 0.00, 0.00]
[0.00, 0.00, 0.25, 0.75, 0.00, 0.00]
[0.00, 0.00, 0.20, 0.80, 0.00, 0.00]
[0.00, 0.00, 0.00, 1.00, 0.00, 0.00]
[0.00, 0.00, 0.00, 0.25, 0.25, 0.50]
[0.00, 0.00, 0.00, 0.25, 0.00, 0.75]
```

Stationary residual: `0.000e+00`. Fixed-eigenvalue multiplicity: `1`. Full-support stationary density: **False**.

Mean absorption times into T4 for this illustrative equal-outcome channel:

- T1 (antichain): `1.77083` steps
- T2 (one-top cone over an antichain): `1.3125` steps
- T3 (antichain feeding a chain of length at least two): `1.25` steps
- T5 (chain): `4` steps
- T6 (rooted non-chain): `4` steps

## Exact antichain obstruction

For the antichain `A_n`, positive shape weights give the unnormalized type rates

```text
T1: w_(0,0)
T2: w_(2,0)
T4: n w_(1,0) + (2^n-n-2) w_(2,0).
```

Requiring the normalized row to agree for `A_n` and `A_(n+1)` forces

```text
w_(1,0) + (2^n-1) w_(2,0) = 0,
```

which has no strictly-positive solution.  Discarding precursor multiplicities does not help: canonical-edge equality forces `w_(2,0)=0`. Exhaustive stages 4--7 reproduce the antichain formula with 0 mismatches.

## Finite-stage positive marginals

The `exact` column uses the diagnostic full-causet process that chooses precursor ideals uniformly. The `six-state` column starts from its stage-4 marginal and then uses the abstract channel.

| stage | exact T4 mass | six-state T4 mass | total variation |
|---:|---:|---:|---:|
| 4 | 0.68541667 | 0.68541667 | 0.00000000 |
| 5 | 0.77382399 | 0.78953125 | 0.02665344 |
| 6 | 0.80459290 | 0.84997656 | 0.05042254 |
| 7 | 0.82063118 | 0.88973164 | 0.07074182 |
| 8 | 0.83101471 | 0.91791947 | 0.08737517 |

## What survives

The carrier remains useful and exact as a qualitative control factor. Its density must be conditioned on, or driven by, the full causet geometry and multiplicities. The six types are mutually exclusive order predicates, so the derived density here is classical (diagonal). Adding off-diagonal coherence between distinct order types would be new, presently unsupported structure. The coherent `M9` archive remains a separate factor; this test neither creates nor removes its coherence.

```text
full causet geometry and multiplicity
    x six-state qualitative control automaton
    x M9 coherent qutrit archive
```
