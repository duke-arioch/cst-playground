# Projective and exchangeable gluing

## Verdict

Projective gluing does **not** select iid edges. Infinite exchangeability gives a mixture of iid laws; only the additional extremality/ergodicity postulate selects a single iid component. Applying that postulate to geometry selects transitive percolation `t_k=t^k`, but neither `t` nor the decoration bias is numerically fixed.

## Finite projective polytopes

| symmetry | independent levelwise moduli | projective dimension | top-level dimension |
|---|---:|---:|---:|
| GL(2,3) | 39 | 24 | 24 |
| SL(2,3) | 45 | 29 | 29 |

Finite projectivity makes every lower `D_m` a marginal of `D_4`; it does not constrain the top distribution beyond symmetry and positivity.

## Correlated projective control

The equal mixture of iid edge laws with `theta=1/5` and `theta=4/5` passes normalization, symmetry and every marginal equation with zero mismatches, yet `Cov(1_[phi1=0],1_[phi2=0])=9/100`. This is an explicit projective, exchangeable, non-iid family.

## Geometry moment cone

Exchangeable potential-link choices give

```text
t_k = integral s^k dmu(s).
```

The extreme rays have `mu=delta_s`, hence `t_k=s^k` and

```text
lambda(varpi,m)=s^m(1+s)^(varpi-m),
```

which is transitive percolation. This excludes some otherwise valid positive CSG sequences: the control `t=(1,1,1/2,...)` has first Hankel minor `-1/2` and cannot be a positive moment sequence.

## Minimal extremal marked model

With link probability `p`, odds `t=p/(1-p)`, and an automorphism-invariant iid decoration law with `P(phi=0)=theta`,

```text
P(I,phi | P_n)
  = p^m (1-p)^(n-varpi) product_i kappa_theta(phi_i).
```

For the exact control `p=2/5`, `theta=1/3`, all **2450** geometric Markov sums pass with **0** mismatches, and every decoration marginal passes. The model is positive, Bell-causal, generally covariant and incidence-conserving.

## Assumption ledger

- Projectivity: justified as cross-`m` gluing; insufficient for iid.
- Infinite exchangeability: a stationary-family assumption; yields mixtures.
- Extremality/ergodicity: new physical postulate; removes hidden global mixtures.
- Shared marked channel: new cross-sector postulate; makes geometry and decorations products of one local mechanism.
- No equation found fixes `p`, fixes `theta`, or relates them.

Thus we now have a minimal two-parameter toy dynamics all the way through the decorated CST architecture, but not a derivation of its numerical constants. The honest foundational question has narrowed to whether extremality and the shared-channel principle can be derived from the coherent archive/fixed-point structure rather than simply asserted.
