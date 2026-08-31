# Analytic projective frame-POVM tower gate

## Verdict

**PASS — A POSITIVE, PERMUTATION-COVARIANT PARENT-EFFECT TOWER EXISTS FOR
EVERY `n>=3` ON THE EQUIANGULAR NATIVE CAP CARRIERS.**

This closes the specific positivity hole left by the recursive-resolution
gate. It does not yet construct an arbitrary-causet CP instrument or select a
unique observer law.

## Closed construction

Let `P_i^(n)=|v_i><v_i|` be the `n` equiangular cap rays with

```text
<v_i,v_j> = -1/(n+2),  i != j.
```

Their frame operator has eigenvalues `(n+3)/(n+2)` on the standard sector and
`3/(n+2)` on the trivial sector. For any fixed `0<lambda<=1`, define

```text
F_i^(n) = lambda (n+2)/(n+3) P_i^(n),
F_0^(n) = I - sum_i F_i^(n).
```

The null effect has the exact spectrum

```text
1-lambda                    multiplicity n-1,
1-3 lambda/(n+3)            multiplicity 1.
```

Therefore this is a positive `(n+1)`-outcome POVM for every `n>=3`. It is
strictly positive for `lambda<1`; `lambda=1` lies on the natural rank-deficient
boundary.

## Exact projective descent

For the minimal native-carrier coisometry `V_n:H_(n+1)->H_n`, the retained-ray
factor satisfies

```text
alpha_n^2 = 1 - 1/(n+3)^2.
```

Consequently,

```text
lambda (n+3)/(n+4) alpha_n^2 = lambda (n+2)/(n+3).
```

Every retained frame outcome descends exactly. The deleted cap outcome merges
with the null outcome. Thus the durable primary record has the deterministic
projective map

```text
retained i -> i,
deleted i  -> 0,
0          -> 0.
```

Two-deletion composition and deletion-order independence agree below
`2.45e-15` in the `10->8` control.

## Binary cap reads

The binary cap observables are secondary classical reads of the frame record,
not `2^n` independently primitive outcomes. Given frame outcome `i`, bit `i`
reports plus with probability one and every other bit reports plus with
probability `(1-eta_n)/2`, where

```text
t_n       = lambda (n+2)/(n+3),
eta_n     = t_n/(2-t_n),
eta_inf   = lambda/(2-lambda) > 0.
```

This classical postprocessing gives a positive `2^n`-outcome parent at every
`n`. Explicit full matrices through `n=10` verify positivity, completeness,
the exact single law, and permutation covariance. The apparent numerical
negative floor is `-1.81e-15`, consistent with roundoff at exact zero.

The adjacent resolution ratios telescope. At the maximal boundary
`lambda=1`,

```text
eta_n = (n+2)/(n+4),
eta_3 = 5/7,
eta_inf = 1,
product_(n=3)^infinity eta_n/eta_(n+1) = 5/7.
```

So the tower retains nonzero all-depth resolution. This directly contrasts
with native re-anchoring to separately canonical pair laws, whose forced
`1/n` loss makes the resolution product vanish.

## What changed

The earlier search treated the binary joint law as primary and tried to repair
it separately at each carrier size. The closed solution instead makes one
covariant frame outcome the durable primary record and obtains every binary
context by classical reading of that record. Deletion then becomes literal
record coarse-graining, so positivity and all composition identities are
built in.

This is a genuine all-`n` effect/record theorem on the symmetric carrier
family. Its remaining prices are explicit:

- `lambda` and the frame observer law are bridge data, not selected by bare
  CST;
- only the equiangular cap-carrier tower is covered;
- a compatible family of CP state-update instruments is not yet constructed;
- extension to arbitrary causets and their complete growth 2-functor remains
  open.

## Machine certificate

```text
python working/support_frame_povm_projective_tower_gate.py
```

The gate passes `15/15` tests. Maximum residuals are `7.11e-15` for retained
frame descent, `6.44e-15` for null merging, `2.45e-15` for two-delete path
coherence, and `4.67e-15` for the explicit binary single law.
