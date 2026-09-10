# K_(2,6) overlap-context refoliation gate result

## Verdict

**PASS: intrinsic support context restores conditional refoliation, but only through a new context-first instrument; the old global phase branches do not secretly refoliate conditionally**

## Intrinsic context

Each D58 basis character has one minimal four-branch support, equivalently an
unordered pair of containing five-branch parent faces.  All fifteen incidence
signatures are distinct.  Exhaustion finds

```text
S6-equivariant deterministic choices of one parent from each pair: 0.
```

The obstruction is elementary: the pair stabilizer contains its swap.  A
single-parent pointer would break covariance; the unordered pair is the
minimal intrinsic context.

## Does the old instrument already work conditionally?

No.  Its effect off-context Frobenius fractions range from
`0.407688` to `0.966092`.  The
positive roots of its worst noncommuting pair leak across support cells by
fractions `0.357498` and
`0.244988`.  Merely block-compressing the old roots
does make them commute, but the complete compressed family has survival
fraction only `0.791643` and completeness
residual `2.084e-01`.  It is therefore a
heralded no-context-change branch, not a normalized instrument.

Thus "condition on context" cannot be used as a reinterpretation of D59's
existing branches.

## Canonical support conditional expectation

Apply the intrinsic block expectation

```text
Delta_T(E) = sum_T P_T E P_T.
```

The 23 conditioned effects normalize to residual
`4.441e-16`, span dimension
4, generate dimension 5, and
commute to residual `1.735e-18`.

**LOCAL-ALGEBRA COLLAPSE: support conditioning removes coherent inter-support recoupling and leaves one symmetry-diagonal copy of D55's five-dimensional Abelian algebra.**  Rebuilding the positive roots after this expectation makes
the old worst pair commute to `1.388e-17`.

## Constructive context-first instrument

Every one of the fifteen support cells projects literally to D55's 24-state
carrier.  On each cell, use C58's seven phase-orbit effects.  This gives

```text
15 support contexts x 7 local phase outcomes = 105 outcomes,
observable algebra = direct-sum_(15 cells) C^5,
dimension = 75.
```

It normalizes, its effects commute, all 720 `S6` covariance checks pass, and
the internal `GL(2,3)` generator checks pass.

This is a valid conditional construction, not a selected law.  It requires
support to be published or superselected before the phase read.  The D59
global coherent instrument and this context-first instrument are physically
different.
