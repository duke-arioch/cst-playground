# Common CP ledger: cross-arm bridge test

## Question

Can one stage-shared completely positive boundary rule serve as the missing
metric recursion for decorated `Z3 x Z3` causal-set growth, while using the
same language that cleanly describes Fibonacci expansion and a pointed clock?

This is a stricter question than whether a positive kernel can be fitted at
each size.  The auxiliary metric must be selected by one local CP channel, the
rule must be fixed across stages, and stage 4 is held out.

## Exact controls

Two controls separate three ideas that had previously been too easy to blend:

- Fibonacci pair creation is an exact isometry (residual `0`) and its ranks
  grow as `2, 5, 13, 34, 89, 233`, with entropy rate `log(phi)`.
- A pointed `Z4` sector with scalar transfer `i` has exact metric consistency
  (residual `0`) and a period-four clock, but its rank remains one.

Thus a complex doubled sector is enough for a clock.  Non-pointed fusion is not
necessary for time; its separate role is nonabelian state-space expansion.  In
particular, the earlier slogan "clock iff non-pointed" is false.  The precise
distinction is **clock versus expansion**.

## CST ansatz and protocol

The test uses exact `Z3 x Z3` decorated sectors of dimensions

```text
1, 10, 181, 4912.
```

The local charge Gram matrix ranges over the complete ten-dimensional real
`S3 x J`-invariant positive cone already identified in the nonstationary scan.
Its feature map is averaged over all vertex permutations before forming the
Gram matrix, so positivity and covariance are structural rather than numerical
checks.

For bond dimension two, a charge label `alpha=(x,y)` inserts a real auxiliary
matrix.  Neutral labels insert the identity; nonneutral labels insert
`I + s Q_j`, where the three `Q_j` are the standard `S3` reflections.  The
induced channel is normalized to fix `I/2`.  An explicit identity-geometry
component keeps every finite-stage kernel full rank.

Only stages 1--3 are used in the fit.  Stage 4 is predicted without refitting.
The bond-dimension-one restriction is fitted separately as an ablation.  The
predeclared gates require:

- stage-4 recursion residual below `5%`;
- full rank and condition bound below `1e8`;
- `J` residual below `1e-10`;
- a unique auxiliary fixed point and CP spectral gap above `1e-3`; and
- a genuine improvement over the dimension-one control.

## Result

| model | stage-2 residual | stage-3 residual | held-out stage-4 residual |
|---|---:|---:|---:|
| `D=1` | `8.3e-21` | `0.201143` | `0.499505` |
| noncommuting `D=2` | `1.4e-16` | `0.201143` | `0.499505` |

The optimizer drives the noncommuting bond strength to `1.42e-5`, so the
`D=2` construction collapses to its `D=1` control.  Correspondingly, the
auxiliary channel has a four-dimensional fixed algebra and zero mixing gap:
it does not select a unique Perron metric.

The rejection is not caused by loss of positivity or numerical singularity.
At stage 4 the kernel has full rank `4912/4912`, condition bound `4.78e2`, and
`J`-closure residual `1.56e-19`.  The symmetry and health checks pass while the
recursive prediction fails by almost `50%`.

## Cross-arm conclusion

The two arms now fail in the same place:

- on the CST arm, a charge-only CP memory does not produce the boundary metric;
- on the Fibonacci arm, a defect-only CPTP map cannot remove pentagon holonomy.

The successful Fibonacci conditional expectation has to act jointly on fusion
geometry and defect charge.  This makes the next CST target much narrower:
the Kraus operators must also act jointly on causal geometry and conserved
charge.  Merely enlarging a charge bond is not motivated by the data.

This does **not** retract the S&S escape.  Rectangular conserved growth still
lies outside the no-go theorem's fixed-space endomorphism hypotheses.  What
fails is the stronger proposal that conservation by itself also supplies a
stage-independent physical metric.  A geometry-sensitive coarse-graining law
is additionally required.

## Next falsifiable model

Use one stage-shared, permutation-covariant joint channel

```text
R_joint : geometry x charge x M2_aux -> geometry x charge x M2_aux
```

whose local Kraus coefficients may depend on a bounded causal shape signature
`h_sigma`, but not on stage number or global history.  Require its positive
Perron metric to be unique and evaluate its response only after projection to
the retained physical `M2`/tube algebra.  The raw consistency defect
`h_sigma` is an input feature, not by itself an observable.

Fit stages 1--3 and keep stage 4 untouched, with the same rank, conditioning,
symmetry, fixed-point, gap and ablation gates used here.  Only if that joint
metric survives should the finite Bateman--Turok null/orthogonality test be run.

## Reproduction

```powershell
python working/common_cp_ledger.py
```

Machine-readable output is in `common_cp_ledger.json`.
