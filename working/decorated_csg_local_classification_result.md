# Bell-local decorated CSG classification

## Verdict

The decorated theory is consistent with the full positive CSG family, but conservation does **not** select a subfamily. Geometry and normalized local decoration data factorize.

```text
W(I,phi) = lambda_t(|I|,m) D_m([phi])
lambda_t(varpi,m) = sum_{k=m}^{varpi} C(varpi-m,k-m) t_k.
```

The CSG Markov sum rule passed coefficient-by-coefficient on **2450** causets and **54723** birth events through stage 7, with **0** mismatches. Bell removal preserved the exact local signatures on **694941** precursor pairs, with **0** mismatches.

## Assumption audit

- This is a classification of classical positive weights, not coherent amplitudes.
- Exact `varpi` and `m` are retained; the five-state `h_sigma` read is not assumed sufficient.
- `D_m` is the full positive `GL(2,3) x S_m` orbit simplex. Independent edge weights are an optional extra axiom.
- Incidence conservation is tested as deterministic closure, not assumed to select probabilities.

## Decoration freedom

| parent count m | tuples | GL orbits/moduli | SL orbits/moduli |
|---:|---:|---:|---:|
| 0 | 1 | 1 / 0 | 1 / 0 |
| 1 | 9 | 2 / 1 | 2 / 1 |
| 2 | 81 | 5 / 4 | 5 / 4 |
| 3 | 729 | 11 / 10 | 12 / 11 |
| 4 | 6561 | 25 / 24 | 30 / 29 |

Across `m=0,...,4`, the general normalized star kernels retain **39** moduli under full additive `GL(2,3)` covariance and **45** under `SL(2,3)` covariance of the oriented Heisenberg archive. Requiring one shared iid edge law collapses either choice to **1** modulus, but Bell causality does not justify that collapse because edges sharing a newborn are not disjoint supports.

## Conservation and covariance

The incidence update commuted in all **729** `F_3^2` overlap checks, with **0** mismatches. Every decoration tuple is a legitimate new edge assignment and therefore remains in the incidence image. This imposes zero equations on the normalized orbit probabilities.

For incomparable births, the CSG factors commute as scalars, the normalized star kernels commute as scalars, and overlapping parent charges commute because `F_3^2` is Abelian. Hence the product over a completed decorated causet is independent of the order of incomparable births.

## Why h_sigma is not the dynamical state

The first exact collision occurs at stage 3 in parent mask `0`: the same `h_sigma=(2, 0)` represents `(varpi,m)=(2,2)` and `(3,3)`, with different `lambda` coefficient vectors. Thus `h_sigma` is a qualitative control read, not sufficient Bell-local growth data.

## Coupling ledger

- Geometry through this cutoff: **7** independent positive `t_k` moduli after fixing overall scale.
- General decoration stars through `m=4`: **39** normalized moduli.
- With only orientation-preserving symplectic covariance: **45** normalized moduli.
- Equations mixing the two sectors: **0**.
- CSG directions removed by conservation, Bell causality or covariance: **0**.

The honest conclusion is therefore structural rather than selective: decorated conservation is compatible with CSG and supplies the coherent/incidence sector needed for the S&S escape, but it does not explain the numerical growth couplings. A further principle must connect the coherent archive to exact Bell-local precursor observables without reintroducing spectator dependence.
