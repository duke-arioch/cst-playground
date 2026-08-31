# S5 same-carrier resolution-profile gate

## Verdict

**THE FIVE-CAP CARRIER HAS A STRICTLY DESCENDING BUT RAPIDLY SATURATING
CONTEXTUAL-RESOLUTION PROFILE.**

All pair, triple, quadruple, and quintuple thresholds were computed on the
same eight-position carrier. Strict primal parents and balanced PSD upper
witnesses certify

\[
 \eta_2>\eta_3>\eta_4>\eta_5.
\]

The quantitative profile is

```text
eta2  = 0.882923885360... exactly
eta3 in [0.867248360000, 0.867248510000)
eta4 in [0.867230020000, 0.867230080000)
eta5 in [0.867229720000, 0.867229840000)
```

The four- and five-context intervals are disjoint by `1.8e-7`.

## One carrier, not four geometries

The carrier contains five cap rays with mutual overlap `-1/7`. Its reduced
operator space is five-dimensional; the full active natural-order carrier is

\[
 \mathbf1\oplus(\mathbb R^7\otimes\mathbb R^5),
\]

of dimension 36. Every threshold above uses this same geometry and the same
canonical pair-correlation law. Therefore the descent measures enlargement of
the joint context, not a simultaneous change in cap overlap.

The exact pair ceiling is

\[
 \eta_2={7\over1+\sqrt{48}}=0.882923885360\ldots .
\]

## Complete S5 higher-correlation freedom

For an `r`-element correlation, ambient `S5` covariance requires the
representative operator to commute with `S_r x S_(5-r)`. Averaging the full
15-dimensional real symmetric operator space over those stabilizers gives

```text
triple correlations       5 parameters
quadruple correlations    4 parameters
quintuple correlation     2 parameters
total                     11 parameters
```

The computed dimensions are exactly `5,4,2`, and every averaged basis matrix
is stabilizer invariant to `4.44e-16`. Thus each optimization uses the full
covariant commutant, not a selected ansatz.

## Certificates

At every lower endpoint, all parent effects were checked directly—not only
their Hamming-weight representatives. The smallest effect eigenvalues are

```text
k=3    1.32945e-8
k=4    2.61139e-9
k=5    2.50574e-9
```

Completeness and all canonical pair marginals hold to `2.22e-16`; direct
stabilizer covariance holds to `1.44e-15` or better.

At every upper endpoint, a log-determinant central path supplies candidate
dual eigenrays. A sparse linear solve then enforces exact cancellation of all
free higher-correlation parameters. The upper witnesses have

```text
                         k=3          k=4          k=5
dual objective       -1.277e-8    -1.899e-9    -2.028e-9
balance residual      3.46e-17     1.38e-16     1.69e-16
trace residual        0             1.33e-15     1.78e-15
minimum eigenvalue   -6.96e-17    -8.89e-18    -8.37e-18
```

For each fixed dual witness, its objective is an exact quadratic in `eta`.
Maximizing that quadratic analytically from the stated upper endpoint through
the pair ceiling gives the same endpoint value shown in the table. It remains
strictly negative throughout. The witnesses therefore exclude every larger
`eta`, not merely the single sampled upper points; disconnected re-entrant
feasible branches are ruled out.

## Scale of the descent

The certified losses are

```text
pair to triple        about 1.56754e-2
triple to quadruple   between 1.828e-5 and 1.849e-5
quadruple to quintuple between 1.8e-7 and 3.6e-7
```

The cost therefore decreases by roughly two orders of magnitude at each of
the last two enlargements. This is evidence for rapid saturation, not for a
resolution collapse.

The most boring explanation is also the correct control: the earlier simple
scheduler was far from the optimized higher-correlation completion. Once the
complete commutant is allowed, almost all of the contextuality cost is already
paid on passing from pairwise to triple compatibility.

## Interpretation boundary

This is stronger evidence than the four-cap gate that a nonzero all-depth
resolution may exist. It is not a proof. Four finite thresholds cannot select
between a positive limit, very slow decay, or a later obstruction. Nor does
the calculation derive the canonical pair law from CST.

**Subsequent scope correction.** The `n=10` Hamming-orbit gate proves that the
pointwise canonical pair laws are re-entrant in `eta`: parents exist at `0.5`
and `0.9`, while `0.8` is forbidden. The finite `S5` brackets above remain
correct because their upper duals exclude every larger `eta` on this carrier.
What must be withdrawn is the interpretation of these finite brackets as
samples from one globally monotone noise family. The apparent saturation is
now local evidence only; an all-depth law must first be made closed under
classical postprocessing.

The next mathematical target should therefore be an analytic all-`n`
construction or lower bound, not an indefinite sequence of numerical
optimizations. The shrinking losses suggest looking for a limiting symmetric
parent and treating finite-`n` corrections representation-theoretically.

## Premortem audit

| check | status | note |
|---|---|---|
| Analytical test first | CLEAN | Pair compatibility is exact and the `5,4,2` commutant count is obtained before optimization. |
| Observable well-defined | CLEAN | Every threshold uses one carrier, one common eta, and the same six/ten pair laws as appropriate. |
| Smuggled assumptions | PRICED | The canonical pair law is declared observer structure; ambient `S5` covariance is the consistency requirement being tested. |
| Physical vs artifact | CLEAN | Strict primal matrices and independently balanced PSD duals replace optimizer convergence as the decision rule; exact quadratic dual objectives exclude re-entry above each boundary. |
| Effect size | CLEAN | The `eta4-eta5` loss is only `1.8e-7` to `3.6e-7` and is reported as such. |
| Simplest alternative | CLEAN | Same-carrier recomputation rules out changing Gram geometry as the cause of the descent. |
| Falsifiability | CLEAN | A positive parent at any upper endpoint, a nonpositive lower parent, or a missing commutant direction refutes the profile. |

## Reproduction

```text
python working/support_s5_same_carrier_resolution_profile_gate.py
```

All 34 machine gates pass.
