# Outcome-resolved finite-archive gate

## Result

The constructive gate passes.  The retained qutrit instrument admits a
scale-independent local blocking rule with

```text
public record:  Z3 x Z3,
hidden coherent archive:  M9,
block grade:  n mod 3.
```

The rule is associative at the full CP-instrument level, covariant under the
six `S3` relabellings, and unchanged by an unread entangled spectator.  It is
therefore stronger than the earlier statement that a nine-dimensional
minimal Stinespring environment merely exists at each scale.

## Why the public record and archive must be distinct

The unread sequential channel is exactly random-Weyl, and hence has a simple
nine-state convolution archive.  That statement does **not** hold outcome by
outcome.  At the representative interior point
`(scale,lambda)=(0.57,0.52)`, a coarse public outcome has Choi rank at most six
but its largest off-diagonal entry in the Weyl-Bell basis is

```text
1.844572277e-2.
```

Thus the hidden Weyl/archive label cannot be identified with the visible
growth outcome.  The correct object is their product: a public `Z3 x Z3`
record together with a hidden coherent `M9` leg.

## Canonical local construction

For each public block outcome `H`, expand its raw path Kraus operators in the
fixed qutrit Weyl basis:

```text
K_i = sum_g C_H[g,i] W_g.
```

Set

```text
G_H = C_H C_H*,
F_H = sqrt(G_H),
L_(H,j) = sum_g F_H[g,j] W_g,       j=1,...,9.
```

The nine `L_(H,j)` are the canonical archive Kraus operators.  This formula
is the same at every scale and uses no fitted coupling.  If
`C_H=U Sigma V*`, its explicit polar archive map is

```text
A_H = V U*,
C_H A_H = F_H.
```

Consequently the raw fine paths and the fixed `M9` archive define exactly the
same outcome-resolved CP map.  The positive square root makes the archive
gauge canonical rather than merely existential.

## Associativity

The underlying operations are associative:

1. path Kraus operators compose by matrix multiplication;
2. public totals compose by addition in `Z3 x Z3`;
3. the CP map fixes `G_H`, whose positive square root fixes `F_H` uniquely.

It follows analytically that any binary bracketing gives the same canonical
instrument.  The numerical gate checked all five bracketings of four unequal
interior leaf instruments, including every intermediate compression:

```text
CP-instrument pentagon residual       1.67e-16
canonical-Kraus pentagon residual     3.39e-16
largest intermediate Choi rank       9
largest Choi-factor residual          2.22e-16
```

For a binary block the largest outcome rank is seven, while later blocks can
occupy all nine archive directions.  Thus `M9` is not only sufficient but is
actually saturated in this test.

## The label-grade correction

Strict associativity exposes an important correction to the earlier informal
label rule.  The fundamental public ledger is

```text
(H,n) + (K,m) = (H+K, n+m mod 3).
```

The canonical averaged label is only the derived read

```text
h = n^(-1) H
```

when `n mod 3` is nonzero.  For a two-event block this is multiplication by
two, exactly the inverse-two pullback used in the effect RG.  For a
three-event block no inverse exists, so replacing the unscaled total by an
average would destroy associativity.  The total `H` and grade must be kept.

Equal-size recursive blocking agrees with global four-leaf blocking exactly,
and the two-leaf effect marginal reproduces the previously derived
tetrahedral RG map:

```text
recursive/global label residual       0
two-leaf effect-RG residual            4.72e-16
```

## Covariance and Bell locality

For every element of `S3`, conjugation permutes the Weyl basis by a unitary
archive action.  Blocking before or after the symmetry gives

```text
full CP-instrument covariance          3.61e-16
canonical archive naturality           4.17e-16
Weyl action residual                    8.15e-16
archive-action unitarity                4.45e-16.
```

The raw and compressed instruments were also applied to an entangled
qutrit--spectator input while the spectator was left unread.  The largest
outcome-resolved discrepancy over every tested intermediate block is

```text
7.29e-17.
```

Completeness holds to `2.78e-15`.  Hence the archive update acts only on the
locally available path/archive leg and commutes with a disjoint spectator.

## Interpretation and scope

This closes the constructive caveat in the retained-information experiment:
the decorated-CST escape is realizable as a finite-memory, outcome-resolved
instrument functor, not merely as a separate Stinespring dilation chosen at
each scale.

What has *not* been proved is that CST uniquely selects the microscopic point
in the tetrahedron, or that this toy instrument already yields continuum
gravity.  The result fixes the architecture of information retention and
sharpens its conserved bookkeeping.  The next physical question is what
local growth principle selects the remaining microscopic couplings and
whether the resulting archive observables possess a geometric continuum
interpretation.

## Reproduction

```text
python working/weyl_archive_functor.py
python working/weyl_archive_symbolic.py
python working/outcome_resolved_archive_functor.py
```

Machine-readable outputs are in `weyl_archive_functor.json` and
`outcome_resolved_archive_functor.json`.
