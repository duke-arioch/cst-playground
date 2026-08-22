# Causal-transparency archive-boundary gate

## Candidate principle

Add the explicit bridge postulate:

> An undecorated birth is vacuum-condensable with trivial twist, and the
> archive boundary carries the trivial character of the causal invariant
> Heisenberg line.

This is stronger than current CST, but it is not an arbitrary state choice.
It first selects the unique twist-one full-flux label `m=0`. The causal `S3`
action then has nonzero archive orbits of sizes two and six; adjoining the
identity to the unique two-element orbit gives the additive line

```text
L={(0,0),(0,1),(0,2)}.
```

The trivial character of `L` selects a unique rank-one qutrit stabilizer
projector.

## What passes

- `m=0` is the unique twist-one center extension.
- All three center labels restrict identically to the support qutrit, so the
  twist condition is genuinely needed.
- `L` is the unique causal invariant nonzero line and is closed under addition.
- The trivial stabilizer projector is rank one and nontrivial.
- Its archive-label weights are exactly

  ```text
  (1,1,1,0,0,0,0,0,0),
  ```

  selecting precisely `L`.
- The incidence ledger identifies the terminal Weyl label with minus the sum
  of vertex charges on all 15,069 checked birth events, so the finite-horizon
  boundary calculation is exact.

Thus causal transparency conditionally selects a genuine finite-boundary
effect rather than merely the identity.

## Why it does not complete the dynamics

The existing linked-mark archive channel has probabilities

```text
p(0)=0.8606331241,
p(g!=0)=0.01742085949.
```

Its fixed-effect space is one-dimensional and scalar. The nontrivial spectral
radius is `0.8432123`; the selected projector leaves its own ray after one
step with residual `0.0739104` and contracts toward `I/3`.

The exact boundary-conditioned first-birth laws also drift strongly:

| Horizon | Unlinked | Neutral linked | Nonneutral linked |
|---:|---:|---:|---:|
| 2 | 0.49008 | 0.49008 | 0.01984 |
| 3 | 0.55808 | 0.40561 | 0.03631 |
| 4 | 0.60921 | 0.33422 | 0.05657 |

Relative to horizon two, the horizon-four log-ratio drifts are

```text
unlinked/linked       +0.4836753
neutral/nonneutral    -1.4306058.
```

Both greatly exceed the declared `0.02` projective-stationarity gate.

## Core tradeoff

The transverse six-label sector has strictly positive total probability
`0.1045252`. The stabilizer projector is a fixed ray only if that sector is
removed completely. But the three Weyl operators on `L` commute and span only
a three-dimensional algebra, whereas all nine Weyl operators span `M3` and
are noncommutative. Stabilizing the pure transparent boundary by deleting
transverse marks would therefore destroy the full quantum archive structure
we were trying to retain.

```text
full noncommuting archive + positive transverse growth
    -> transparent projector is forgotten;

exact transparent-projector stability
    -> transverse marks vanish -> commuting line archive.
```

## Verdict

```text
unique finite causal-transparent projector        YES, conditionally
nontrivial finite boundary reweighting             YES
archive fixed ray                                  NO
projectively stationary cylinder law               NO
full M3 archive retained if projector stabilized   NO
boundary principle alone completes dynamics        NO.
```

Causal transparency gives a meaningful boundary condition, but not a
scale-independent cosmological law for the present bulk amplitudes. Reimposing
the projector at every scale is repeated postselection; suppressing transverse
marks changes and classicalizes the bulk theory.

The remaining genuinely new possibility is a nonunitary,
quantum-measure-specific transfer tensor whose intrinsic left/right Perron
objects select a nontrivial mixed archive state while retaining the full
noncommuting algebra. Its coefficients would be new dynamics and cannot be
claimed as a consequence of the current CST axioms.

## Premortem effect

The premortem prevented a horizon fit from obscuring the one-step fixed-effect
failure. It also exposed the strongest alternative—the unique causal
polarization—rather than incorrectly imposing full Weyl invariance from the
start.

