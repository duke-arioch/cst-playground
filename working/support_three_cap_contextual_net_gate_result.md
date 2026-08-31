# Three-cap contextual-net gate

## Verdict

**PASS, WITH A REAL CONTEXTUALITY THRESHOLD.**  The smallest cycle of three
overlapping completed support regions admits a nonzero, covariant,
projectively consistent global instrument.  However, taking the previously
certified canonical two-cap law independently on every edge of the cycle
fails at its maximal pairwise strength.  Pairwise compatibility is therefore
not enough to define the observer functor.

This is the first gate in this arm that both constructs a genuine cyclic
observer net and exhibits a finite-support obstruction to gluing locally
legal observer laws.

## Geometry and exact reduction

The conditioned union has six incomparable tops

```text
(AL,F,P,Q,R,AR)
```

and hence `6!=720` natural-order presentations.  The three completed support
regions omit `AL`, `F`, and `AR`, respectively.  Each cap fold is the rank-six
projector that retains the position of its omitted top.  Every distinct pair
has overlap matrix

```text
(J6-I6)/5,
```

so the earlier two-cap compatibility boundary remains

```text
eta_pair = 5/(1+2 sqrt(6)) = 0.847604235992686...
```

The concatenated support of all three cap projectors has rank only 16.  All
calculations were therefore performed exactly on this active subspace.  The
remaining 704 natural-order directions carry the scalar product law, while
the certified 216-dimensional incidence decoration tensors with the
identity.  Thus the full `720*216=155520` carrier introduces no hidden
approximation or decoration selector.

## Question 1: do the canonical pair laws glue?

For signs `s_i=+/-1`, write `X_i=2A_i-I` and let `C_ij` be the correlation
operator of the canonical two-cap joint law.  Every possible eight-outcome
refinement has the Fourier form

```text
G_s = (I + sum_i s_i X_i + sum_ij s_i s_j C_ij
         + s_1 s_2 s_3 Z)/8,
```

where the only free datum is one Hermitian triple-correlation operator `Z`.
This turns extension into eight affine matrix inequalities.

The weakest necessary operator-valued Boole inequalities remain positive at
`eta_pair`; their minimum eigenvalue is `0.0153439027752`.  This was an
important premortem catch: the obvious inequality does **not** prove
contextuality.

A direct projection onto all eight matrix half-spaces constructs a common
refinement at

```text
eta = 0.8,
pair-marginal residual = 6.66e-16,
completeness residual = 2.22e-16,
minimum effect eigenvalue = -1.77e-12.
```

At maximal pair strength, the same feasibility problem has a semidefinite
Farkas obstruction.  Positive rank-one witness rays were balanced by a linear
program so that their signed sum vanishes.  The certificate has

```text
balance residual                 1.16e-13
trace-normalization residual     5.32e-14
minimum witness eigenvalue      -2.17e-17
dual objective                  -0.0413034873
```

The negative objective with a balanced positive witness excludes **every**
choice of `Z`. Thus the canonical pair laws extend at `eta=0.8` but not at
their individually allowed maximum. The follow-up symmetry reduction fixes
the exact onset:

```text
eta_c = 0.819630042192028...
```

It is the unique physical root of the degree-eight polynomial certified in
`support_three_cap_exact_threshold_gate_result.md`.

## Question 2: does any global cap instrument exist?

Yes.  Two explicit scheduler-retaining constructions work.

1. At `eta=1/3`, choose one cap uniformly, read it sharply, and fair-sample
   the other two output bits.
2. More strongly, choose one of the three cap pairs uniformly, apply its
   canonical compatible instrument at strength just below `eta_pair`, and
   fair-sample the unselected bit.

The second construction gives the effective one-cap strength

```text
eta_global = (2/3) eta_pair = 0.565069489328...
```

Its eight effects are positive with minimum eigenvalue `0.0012792`, sum to the
identity to `2.22e-16`, and reproduce all three one-cap marginals to
`4.44e-16`.  Keeping the scheduler and Kraus branches makes every pair and
single instrument a literal classical coarse-graining of the same global CP
instrument; the associativity residual is `2.22e-16`.  Outcome spectra are
`S3`-covariant to `7.77e-16`.

The scheduled pair marginal differs from the independently selected canonical
law at the diluted strength by operator norm `0.0550799`.  That difference is
the point: the one-cap data permit several global correlation laws.  A global
observer net exists, but local marginals and bulk decoration do not select it.

## What this changes

The previous open item was too coarse.  We can now say:

- a cyclic completed-region observer instrument exists on the smallest
  genuine overlap;
- projective consistency requires a shared durable scheduler/context record,
  exactly as the append-only architecture anticipated;
- choosing pairwise laws independently can cross a genuine contextuality
  boundary even while every pair remains legal;
- the observer law is additional boundary structure, not a decoration or
  cosmological-state effect.

What remains open is extension from this one overlap cycle to an all-causet
net, compatibility among many cycles and restriction maps, and selection (if
any) of the scheduler/correlation law.  This gate does not derive a unique
measurement law or an all-causet quantum growth functor.

## Premortem audit

- **Pairwise versus global:** treated as separate feasibility problems.
- **Effect versus instrument:** the positive POVM result is supplemented by a
  branch-resolved CP construction whose marginals are actual coarse-grainings.
- **Numerical nonconvergence:** not used as a no-go; the negative result uses a
  balanced PSD dual witness.
- **Carrier truncation:** the 16-dimensional reduction is the exact joint
  support of the three projectors; inactive and decoration factors are
  analytic spectators.
- **Law selection:** existence is not promoted to uniqueness or derivation.

## Reproduction

```text
python working/support_three_cap_contextual_net_gate.py
```

The machine-readable certificate is
`support_three_cap_contextual_net_gate.json`.  All 22 declared gates pass.
