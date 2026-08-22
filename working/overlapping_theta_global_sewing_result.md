# Overlapping-theta sewing on the four-branch Hasse network

## Geometry and question

The minimal nontrivial sewing test is the six-element causet

```text
          top
       / / | \ \
      1  2  3  4
       \ \ | / /
         bottom
```

whose Hasse graph is `K_(2,4)`.  It contains the theta charts on branches
`(0,1,2)` and `(1,2,3)`, sharing two branches and therefore one cycle
coordinate.  Unlike two theta cells sharing only a vertex, this overlap can
constrain their outcome labels.

The test asked whether composing the two previously derived local qutrit
instruments fixes the collective sharpness `lambda`, and compared that ansatz
with a global branch-memory construction.

## Homology forces a four-branch memory

Over `Z3`, the unsigned incidence matrix has rank five, so

```text
H1(K_(2,4); Z3) = Z3^3.
```

All 24 permutations of the four causal branches induce distinct homology-basis
changes.  Their contragredient action is implemented projectively on the four
branch characters

```text
((1,1,1), (0,1,1), (0,0,1), (0,0,0))
```

with worst residual `6.74e-16`.  The character differences have rank three,
and phases together with the `S4` branch permutations have scalar commutant;
the protected algebra is full `M4`.

This dimension is minimal without enumeration: `d` characters have at most
`d-1` independent adjoint differences, so faithful `Z3^3` memory requires
`d>=4`.

## The global phase-frame instrument

Let `|s>=(1,1,1,1)/2`.  Acting with all 27 holonomies gives

```text
|psi_h> = U(h)|s>,  h in Z3^3,
E_h* = (4/27)|psi_h><psi_h|.
```

These effects sum to identity within `6.66e-16` and are permuted by every
element of `S4` within `2.80e-17`.  Their operator-span rank is 13: the identity
plus all 12 directed off-diagonal branch coherences.  As in the qutrit
three-MUB endpoint, diagonal population differences are not measured.

The collective unsharp family

```text
E_h(lambda) = (1-lambda)I/27 + lambda E_h*
```

is positive, normalized and `S4` covariant for the whole interval.

## Exact sewing of the two theta charts

The first theta chart sees local holonomy `(h01,h12)`; the second sees
`(h12,h23)`.  Summing the global effects over the coordinate invisible to a
chart and restricting to its three branch states reproduces the previously
derived qutrit collective family for every tested `lambda`, with worst residual
`5.57e-17`.

Therefore the two local outcome labels cannot be chosen independently.  They
must satisfy

```text
(a,b) on the first theta and (b,c) on the second theta.
```

Only 27 of the apparent 81 pairs are compatible.  The global outcome space is
the fiber product of the local outcome spaces over their shared holonomy.

## Why sequential local instruments fail

Embedding a local qutrit Lueder instrument into each three-branch subspace and
applying the two instruments sequentially is not the same construction.  The
nonselective channel order defects are

| lambda | channel-order defect | worst Kraus-order defect |
|---:|---:|---:|
| 0 | 0 | 0 |
| 0.25 | `8.18e-4` | `3.18e-3` |
| 0.50 | `1.23e-2` | `1.23e-2` |
| 0.75 | `6.75e-2` | `2.89e-2` |
| 1 | `0.444444` | `0.074074` |

Thus no nonzero `lambda` makes the independent sequential-local ansatz sew.
This does not reject collective backreaction; it demonstrates that the local
theta memories are overlapping charts, not tensor factors.

## Global quantum window

The collective global Lueder channel remains `S4` covariant and preserves
entanglement throughout the interior:

| lambda | four-level Bell negativity |
|---:|---:|
| 0 | `1.500000` |
| 0.25 | `1.421733` |
| 0.50 | `1.213525` |
| 0.75 | `0.863541` |
| 1 | `0` |

The rank-one endpoint is entanglement-breaking, while every sampled interior
point retains a nonzero quantum channel.

## Verdict

Larger-network sewing does not fix `lambda`.  It fixes a more basic structural
rule:

```text
local cycle memories are overlapping charts
    -> glue Hilbert spaces by branch union, not tensor product
    -> glue outcomes by a fiber product over shared holonomy
    -> use one collective instrument on the global branch memory.
```

For `K_(2,4)`, the local `M3` grows to global `M4`, and 9-outcome local reads
are marginals of one 27-outcome read.  The evident general pattern for
`K_(2,n)` is a minimal branch memory `M_n`, holonomy group `Z3^(n-1)`, and
`3^(n-1)` phase-frame outcomes.  The dimension bound and character construction
extend analytically, although only `n=3,4` have been machine-audited here.

This reconciles two earlier observations: the microscopic future record grows
with causal alternatives, yet its physical organization is not arbitrary or
extensive noise.  It is a structured branch algebra whose local qutrits are
compatible marginals.

The remaining free strength cannot be selected by another symmetry or local
sewing equation of this type.  The next possible selector must involve dynamics
across genuinely different causal geometries, or an independently derived CST
boundary metric/density.

## Subsequent legality correction

The initially proposed `M3 -> M4` branch-addition transfer is not such a legal
geometry change. A completed `K_(2,3)` is not a stem of completed `K_(2,4)`;
adding the fourth branch afterward would place it below an existing top. In all
24 natural labelings, the four-branch fan is completed first and the common top
is born last.

The legal top-closure Stinespring maps for `n=3,4` are isometric and have exact
probability marginals for every `lambda`, so they do not select it. The next
legal test must add a new maximal event to an already completed cycle geometry,
such as a second incomparable future top over the existing middle layer.

