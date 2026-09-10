# Covariant exact-sum purity theorem: finite certificate

## Verdict

**The purity obstruction is universal at the output-diagonal level, not an
artifact of the relative-character completion.**  Every deterministic CPTP
channel that maps `(x,y)` to `x+y` has the classical convolution diagonal.
For finite heat, that diagonal differs from the selected coherent-fold diagonal
by total variation `0.064177967`.  Therefore no
exact-sum trace-preserving environment—not merely no affine correction—can
produce that heralded state deterministically.

Nothing is adopted into the programme.

## Classification certificate

- The 81 input pairs map bijectively to 81 `(sum,relative)` pairs.
- All `81` linear record shears `e_(s,q)=|q+Ls>` have Gram rank
  `9`, saturating the environment lower bound.
- Every fixed-sum Gram block is the identity to `0.000e+00`.
- Direct environment contraction and the Gram-channel formula agree to
  `2.776e-17`.
- Translation covariance/difference-kernel residual is
  `0.000e+00`.

Translation covariance is not uniqueness.  The 81 minimal linear shears are
distinct record identifications, while full provenance is a covariant rank-81
channel.  Convex combinations add a continuous family:

| relative-record weight | Gram rank | finite-heat purity | diagonal residual |
|---:|---:|---:|---:|
| 0.00 | 81 | 0.122840 | 5.551e-17 |
| 0.25 | 81 | 0.152625 | 5.551e-17 |
| 0.50 | 81 | 0.241980 | 5.551e-17 |
| 0.75 | 81 | 0.390906 | 5.551e-17 |
| 1.00 | 9 | 0.599402 | 5.551e-17 |

## Purity obstruction

For any pure input, define `E_s=sum_q c_(s,q)e_(s,q)`.  The output is the Gram
matrix of the `E_s`, so it is pure exactly when these vectors are collinear.

Across all 81 minimal linear shears, finite heat has:

```text
pure outputs                         0
minimum output purity                0.576817071
minimum-purity shear                 ((1, 1), (1, 2))
maximum output purity                0.785320677
maximum-purity shear                 ((1, 0), (0, 1))
sum-blind relative-record purity     0.599401685
sum-blind environment-vector rank    4
full-provenance purity               0.122840022
```

The coherent Haar product is exceptional: all 81 minimal shears fix it with
residual `0.000e+00`.  Full provenance instead sends even Haar
to `I/9`, with trace-distance residual `0.000e+00`.  Thus
translation covariance alone selects neither a unique channel nor coherent
Haar.

## What has actually been proved

```text
exact sum + CPTP:
    Gram-record normal form
    environment dimension >= 9
    universal classical-convolution diagonal
    exact environment-collinearity purity criterion

+ translation covariance:
    positive-definite difference-kernel classification
    still many inequivalent channels

+ sum-blind minimal relative record:
    the tested partial-trace completion
```

The theorem does not say that CPTP evolution can never yield a pure coarse
state.  It says that doing so requires cross-fiber record alignment, and the
current axioms do not select that alignment.  Designing it around finite heat
would put the state into the law.

The theorem and proof are in
`working/covariant_exact_sum_channel_purity_theorem.md`.

Reproduce with:

```text
python working/support_covariant_exact_sum_purity_theorem_gate.py
```
