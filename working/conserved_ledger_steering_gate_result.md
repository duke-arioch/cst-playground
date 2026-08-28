# Conserved-ledger steering gate

## Verdict

**The proposed endpoint-cap/Wilson steering construction is not derived, and
the honest same-carrier control is unsteerable.**

The first obstruction is scope, not numerics.  The support endpoint cap and
the Wilson response were certified on different carriers.  On the first
cycle-supporting enlargement, every public incidence state has
`9` edge lifts carrying all
`9` Wilson holonomies.  Identifying the cap
ledger with the Wilson ledger would select one hidden lift by a new law.

The planned cross-carrier construction was therefore stopped.  The
carrier-correct control uses the mature completed-region/Wilson model only.

## Same-carrier result

Write `z=0` for zero Wilson record and `z=1` for its eight-element nonzero
orbit.  The existing model has

```text
P(z)       = (1/9, 8/9)
P(T | z)   = (3/4, 1/4)
P(y | z,s) = completed-region cap likelihood for setting s.
```

For every one of the 60 cap-family instances, the
joint outcome/future law is exactly

\[
 P(y,g\mid s)=\sum_z P(z)P(y\mid z,s)P(g\mid z).
\]

Thus the cap and future are conditionally independent given the durable
record.  The same nonnegative hidden variable `z` works simultaneously for
every cap setting.  Equivalently, every conditional ledger assemblage is
diagonal,

\[
 \sigma_{y|s}=\sum_z P(z)P(y|z,s)|z\rangle\langle z|,
\]

so this is Bayesian selection of a conserved classical record, not quantum
steering of the future.

The conditioning effect is real:

| quantity | range |
|---|---:|
| coherent `P(T|yes)-P(T)` | -0.0104313006131 to -0.00236555728987 |
| coherent `P(T|no)-P(T)` | 0.0439239319035 to 0.401313079569 |
| dephased `P(T|yes)-P(T)` | -0.0175273865415 to -0.00433604336043 |
| dephased `P(T|no)-P(T)` | 0.00465386852821 to 0.0242109814094 |

The coherent cap changes the *strength* of the posterior update, especially
for a rare `no` result, but it does not create record-sensitive quantum
coherence.  Because

\[
2\sqrt{(3/4)(1/4)}=2\sqrt{(1/4)(3/4)},
\]

the off-diagonal contribution is identical in the zero and nonzero record
blocks.  Dephasing leaves the record-likelihood contrast invariant to
`2.220e-16`.  A classical
record already accounts for the correlation.

Unread recovery is exact to `1.110e-16` and
the explicit common-cause factorization residual is
`1.110e-16`.

## General consequence

This finite calculation exposes a useful no-go theorem:

> If completed-region instruments are block diagonal in a conserved ledger
> and future growth reads only that ledger, every outcome-conditioned future
> assemblage has a local-hidden-ledger model.  Conservation supplies durable
> correlation, but not quantum steering.

To escape screening nonclassically, at least one current premise must change:

1. the physical observable algebra must contain operations mixing conserved
   ledger sectors;
2. a noncommutative quantum memory, rather than only the classical ledger
   value, must propagate into the future; or
3. the outcome must become a new causal record and enter an additional
   response law.

The third is ordinary feedback.  The first two are genuine extensions of the
present decorated-CST dynamics and must be derived or named as new physics.

## Premortem ledger

| Check | Status | Note |
|---|---|---|
| Analytical test first | CLEAN | The hidden-ledger factorization decides the steering claim. |
| Observable well-defined | FLAG/CLEAN | Cross-carrier steering is undefined; the Wilson-sector control is well-defined. |
| Smuggled assumptions | FLAG | Equating support/public data with Wilson holonomy chooses one of nine hidden lifts. |
| Physical vs algorithmic | CLEAN | Orbit records and intrinsic T/N geometries are enumeration-independent. |
| Effect size | CLEAN | Both coherent and dephased conditional shifts are reported. |
| Simplest alternative | FLAG | A common conserved record explains every cap setting simultaneously. |
| Falsifiability | CLEAN | Off-diagonal ledger assemblage or failure of a common nonnegative `z` model would have passed. |

Reproduction:

```text
python working/conserved_ledger_steering_gate.py
```
