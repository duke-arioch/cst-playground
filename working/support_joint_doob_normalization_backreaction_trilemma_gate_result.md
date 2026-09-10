# Joint Doob-normalization/backreaction trilemma gate

## Verdict

**A normalized covariant completion exists after a read boundary is fixed, but
it gauges away the charge context and returns the causally inert decorated
model.**  Retaining contextual mark probabilities breaks DGC; strict row
normalization of the raw joint transfer also breaks DGC.  Contextual covariant
backreaction is therefore not supplied by the present factorized ingredients.

No construction in this gate is admitted into the programme.

## Analytic result

For the existing event weight, define

```text
r(phi)=|af(phi)|^2,
H(q)=cf(q)^2,
V(C)=product_v H(q_v).
```

Then every append event satisfies

```text
|W(C -> C'; phi_e)|^2
  = [product_e r(phi_e)] V(C')/V(C).
```

Thus the charge dependence is a multiplicative potential.  The positive
Doob gauge `h(C)=1/V(C)` cancels it.  In the reduced one-active-register
sector, the newborn potential has left the retained state, so the reduced edge
weight is `rho(phi)=r(phi)H(phi)`.  Its raw transfer matrix is strictly
positive, and Perron-Frobenius makes the positive harmonic ray unique after
that read boundary is fixed.  Its eigenvalue is

```text
S_reduced=sum_phi rho(phi)=1.65667998899.
```

After stochastic normalization,

```text
P_Doob,reduced(phi|q)=rho(phi)/S_reduced,
```

independent of `q`.  On the full retained archive, `h=1/V` instead leaves
`r(phi)` and its link normalization `r(phi)/sum(r)`.  These two context-free
laws differ because they retain different boundaries; neither retains charge
backreaction.  The measured reduced context TV diameter is
5.551e-17 and the analytic/numerical Perron-vector
residual is 1.776e-15.

## Full finite event census

Every one of 15,069 decorated append events
through parent stage 3 satisfies the potential factorization.  Residuals are:

| check | maximum residual |
|---|---:|
| raw event = edge product times potential ratio | 6.661e-16 |
| Doob cancellation leaves edge product | 1.665e-16 |
| factorized joint rows normalize | 1.776e-14 |
| unmarked geometry marginal equals vanilla TP | 1.752e-16 |

The normalized covariant construction therefore exists, but it is exactly the
already-classified inert-decoration control: conservation survives in the
marked state space and does not change unmarked geometry.

Its complete history probability is

```text
p^(number of Hasse links)
(1-p)^(number of incomparable pairs)
product_Hasse_edges kappa(phi_e),
```

which depends only on the final decorated causet and therefore satisfies DGC
analytically.  Summing all edge marks removes the last product and returns
ordinary transitive percolation exactly.

## Why strict row normalization does not rescue backreaction

If the raw edge fugacity `S` is retained and only one outgoing partition is
used per parent, the partition depends on parent geometry.  Already at two
events,

```text
Z(two-antichain) = 2.77469696824
Z(two-chain)     = 2.16504879294.
```

The two natural birth orders of the same three-event `2-chain + isolated`
causet pass through these different intermediates, producing normalized path
ratio 1.28158634451 and absolute log discrepancy
0.248098642245.  Hence ordinary parent-row
normalization fails DGC.  At stage 2 the outgoing partitions span a ratio
1.28158634451; by stage 3 the span is
1.81999503637.

## The resulting trilemma

1. **Naively normalized contextual marks:** charge-sensitive, but fail DGC.
2. **Positive Doob normalization after fixing a read boundary:** normalized
   and covariant, but charge-blind after gauge cancellation; the full-archive
   factorized completion has vanilla-TP unmarked geometry.
3. **Contextual covariant backreaction:** still possible only through a
   nonfactorizing geometry-archive evaluation state or a genuinely new joint
   transition law.

This does not say that all contextual backreaction is impossible.  It says
that the existing `cf(child)/cf(parent)` incidence potential cannot supply it:
as a stochastic law it is either curvature-producing or gauge-removable.

## Premortem ledger

| check | status | note |
|---|---|---|
| Analytical test first | CLEAN | Potential identity and Perron vector derived first. |
| Observable well-defined | CLEAN | Stochasticity, DGC ratio and geometry marginal are explicit. |
| Smuggled assumptions | CLEAN | TP and Doob completion remain controls only. |
| Algorithm artifact | CLEAN | Exhaustive deterministic finite census. |
| Effect size | CLEAN | Exact-zero controls plus finite path-ratio obstruction. |
| Simplest alternative | CLEAN | Pure-potential explanation tested directly. |
| Falsifiability | CLEAN | Nonconstant Doob rows or a geometry shift would overturn it. |
