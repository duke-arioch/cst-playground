# Relational pair-anchor gate

## Verdict

**The append domain contains a perfect relational pair anchor, but the
present completed-carrier quotient erases it.**

The resolved newborn **value** and the newborn **sector identity** are not
the same register.  Pure permutations of the three indistinguishable full
tops leave a detached qutrit value without a top index.  Exhausting all 27
maps from its three values to the three pair choices finds
`0` equivariant deterministic
anchors.  The only covariant three-outcome POVM is

```text
(I/3, I/3, I/3),
```

which chooses a pair randomly and carries no relation to the causet.

Before quotienting, however, the direct-sum sector

```text
K = span{|A newborn>, |F newborn>, |G newborn>}
```

transforms in the natural `S3_full-top` representation.  Sector `s`
relationally selects the complementary old pair.  Transporting the certified
`A+F` seed algebra around this register is representative-independent to
`0.000e+00` and
produces a globally invariant algebra on `K tensor H_AFG` of dimension
`10`:

```text
2 C + 2 M_2(C).
```

Its maximum covariance residual under all 36 causal automorphisms is
`0.000e+00`.
It acts on the complementary pair in every sector and requires no state or
preferred top.

## Why it does not survive the current law

In the common child gauge, the top-sector part of the passing raw map is

```text
Q_top = (1/sqrt(3)) [I  I  I] : K tensor H_AFG -> H_AFG.
```

For a controlled relational observable
`Xhat=diag(X_A,X_F,X_G)` to descend, one child operator `X` must satisfy

```text
Q_top Xhat = X Q_top.
```

Blockwise this is exactly `X_A=X_F=X_G`.  The machine calculation imposes
those equalities on all ten anchored directions.  The descent space has
dimension `1` and is scalar to residual
`8.327e-17`.
Thus the quotient reproduces the previous global-commutant result: the
noncommutative pair algebra is lost, while only the collective completed
carrier remains.

This is not a numerical near miss.  The ten-to-one reduction is an exact
consequence of identifying the three provenance sectors.

## Interpretation

The current architecture makes a definite choice:

```text
resolved newborn value retained in child carrier     yes
which-top-was-newborn sector retained after Q_raw    no
```

The sector is available while constructing the append, so a transient
relational pair instrument is mathematically legal there.  But calling it a
durable completed-region observable would require changing the output of
`Q_raw` to retain a three-state reference/provenance register.  That is new
structure, not a boundary state and not a value of `x`; it is a modification
of what the growth law regards as physical after refoliation.

It is also exactly the database-log choice: does the completed object retain
which commutative append route produced it, or does it quotient that route as
gauge?  The present support functor takes the latter option.

## Consequence for the fixed-point route

The all-root equation

```text
x^2 + (1-x)^2/2 = x
```

is **not licensed on the current completed carrier**.  It becomes a legal
next gate only in the explicitly modified theory which retains `K`.  On the
frozen theory the honest object is the 31-dimensional collective `A+F+G`
algebra, not three simultaneously physical pair reads.

The programme now has a clean architectural decision:

1. retain a bounded relational reference sector at reconvergence and then
   test the all-root Markov law; or
2. preserve the existing DGC quotient and pursue the collective triple
   evaluation state instead.

The second is the minimal continuation.  The first is viable, but it must be
declared as a new edge-mode/reference-frame postulate rather than discovered
inside the resolved qutrit value.

## Premortem ledger

| Check | Status | Note |
|---|---|---|
| Analytical test first | CLEAN | Equivariance and descent reduce to finite group actions and a ten-column nullspace. |
| Observable well-defined | FLAG | The sector-anchored observable exists before `Q_raw`, not on its present completed output. |
| Smuggled assumptions | CAUGHT | Retaining the sector after reconvergence would modify the law. |
| Physical vs algorithmic | CLEAN | Natural-label names disappear; only the jointly transformed relational sector is used. |
| Effect size | CLEAN | Quotient descent reduces the algebra dimension exactly from 10 to 1. |
| Simplest alternative | CLEAN | The collective triple algebra requires no new reference register. |
| Falsifiability | CLEAN | Any non-scalar anchored operator satisfying the displayed `Q_top` intertwiner would reverse the result. |

The FLAG stops the pair fixed-point calculation on the frozen carrier.

Reproduction:

```text
python working/support_relational_pair_anchor_gate.py
```
