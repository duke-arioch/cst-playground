# Legal branch growth and rectangular top-closure transfers

## Correction to the proposed test

The suggested cross-geometry move

```text
completed K_(2,3) -> completed K_(2,4)
```

is not a legal sequential-growth transition.  The fourth middle element of
`K_(2,4)` lies below the common top.  If that top already exists, adding the
middle element would insert a new event into its causal past rather than append
a new maximal event.

This was an important premortem catch, not a minor convention.  A constraint
obtained from that transfer would not be a CST constraint.

## Exact order audit

`K_(2,4)` has 24 natural labelings, corresponding to the permutations of its
four incomparable middle births.  Every one has the order

```text
bottom -> four middle branches -> common top.
```

The subset consisting of the bottom, three branches and the top is a completed
`K_(2,3)`, but it is not a stem: the omitted fourth branch is in the past of the
included top.  Accordingly:

| check | result |
|---|---:|
| natural labelings of `K_(2,4)` | `24` |
| completed `K_(2,3)` subset is a stem | `false` |
| natural labelings with completed `K_(2,3)` prefix | `0` |
| natural labelings with open four-branch fan prefix | `24` |

The legal sequence is

```text
open fan3 -> open fan4 -> completed K_(2,4).
```

## When the cycle memory appears

The open fans are trees.  Their homology is trivial:

| geometry | `dim H1(Z3)` |
|---|---:|
| open fan3 | `0` |
| open fan4 | `0` |
| completed theta3 | `2` |
| completed theta4 | `3` |

Thus the legal fourth-branch birth occurs before an `M3` cycle memory exists.
The later common-top birth creates all `n-1` cycle coordinates at once.  There
is no physical stage at which a completed `M3` is enlarged to the completed
`M4` of the same two endpoints.

## Rectangular closure maps

For each `n`, the collective POVM supplies a Stinespring top-closure isometry

```text
V_n(lambda): C^n -> C^(3^(n-1)) tensor C^n.
```

For `n=3,4`, these were tested at five values of `lambda`:

| lambda | `||V3^dag V3-I||` | `||V4^dag V4-I||` | probability-marginal residual |
|---:|---:|---:|---:|
| 0 | `3.33e-16` | `6.66e-16` | `0` |
| 0.25 | `2.22e-16` | `1.55e-15` | `1.39e-17` |
| 0.50 | `6.66e-16` | `1.33e-15` | `2.78e-17` |
| 0.75 | `2.22e-16` | `6.66e-16` | `3.47e-17` |
| 1 | `6.66e-16` | `7.77e-16` | `5.55e-17` |

The natural Hilbert metric-adjoint/co-isometry identity therefore passes for
every coupling.  The four-branch closure probabilities marginalize exactly to
the three-branch probabilities for every coupling as well.  Neither condition
selects `lambda`.

## Falsifying projection control

One can manufacture a nontrivial residual by embedding a three-branch input
into `C4`, performing four-branch closure, coherently forgetting the third
holonomy coordinate, and then projecting the output memory back to `C3`:

| lambda | projected-state residual |
|---:|---:|
| 0 | `0` |
| 0.25 | `0.009285` |
| 0.50 | `0.029781` |
| 0.75 | `0.060077` |
| 1 | `0.133975` |

This is not a growth-consistency defect.  It is the cost of deleting the fourth
branch from the post-growth state.  Treating it as a selector would confuse a
chosen coarse-graining with physical dynamics.

## Verdict

The legal rectangular transfer strengthens the main architecture but does not
fix the coupling:

```text
acyclic open fan
    --common-top birth-->
global branch memory + correlated holonomy outcomes.
```

The quantum memory is created at cycle closure rather than enlarged one branch
at a time after closure.  This fits the S&S escape especially well: the physical
growth map is a rectangular Stinespring isometry between changing boundary
spaces, not an invertible endomorphism of a fixed transition algebra.

The next legal cross-geometry discriminator must append a genuinely new maximal
event to an already completed cycle geometry.  The minimal example is a second
future top above the three existing middle elements, incomparable with the old
top.  That move is legal and raises the cycle rank without inserting anything
into an existing causal past.

