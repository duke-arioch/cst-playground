# Four-top exchangeability and composition gate

## Verdict

**A fourth full top removes half of the three-top state triangle, but neither
finite nor infinite exchangeability selects a unique cosmological state.**

Adding `H` above the same three middle events is a legal CST extension.  The
11-event causet has 21 Hasse edges and cycle rank 11.  Its selected carrier
has dimension 648 and is closed under the full
`S3_middle x S4_full-top` group of order 144.  The incidence-cycle residual is
zero over `Z3`; the inherited `P/Q/R` associators are spectators under the
new top permutations.

## Exact four-to-three marginal

An `S4 x S3_label`-invariant four-top diagonal state has four equality-count
classes, with masses `(u,v,w,t)` for

```text
[4], [3,1], [2,2], [2,1,1].
```

Deleting a uniformly chosen top gives the three-top masses

```text
a = u + v/4
b = 3v/4 + w + t/2
c = t/2.
```

Therefore a three-top state extends iff

```text
b >= c,
```

or, in the intrinsic coordinates,

```text
6x - 5z >= 1.
```

The allowed triangle changes from

```text
three tops: (0,0), (1/3,0), (1,1)
four tops:  (1/6,0), (1/3,0), (1,1).
```

Its area falls from `1/6` to `1/12`, exactly a factor of two.  The
all-distinct vertex `(0,0)` is not four-extendible.  Independent uniform
labels `(1/3,1/9)` and the neutral state `(1,1)` both survive.

Extension is not unique: when it exists, the `[3,1]` mass obeys

```text
0 <= v <= min(4z, 4(b-c)/3),
```

with the other masses fixed affinely.  Four-top consistency constrains the
state but does not supply a dynamics.

## Repeated extension

For `n` exchangeable tops with label counts `(n1,n2,n3)`, the induced
three-top coordinates are exactly

```text
x = sum_i C(ni,2) / C(n,2),
z = sum_i C(ni,3) / C(n,3).
```

All count partitions through `n=60` were exhausted.  Every extension region
is a two-dimensional triangle whose vertices are the most balanced count
vectors supported on one, two, or three labels, and the regions are nested.

| n | count partitions | hull vertices `(x,z)` | area |
|---:|---:|---|---:|
| 3 | 3 | (0,0), (1/3,0), (1,1) | 1/6 |
| 4 | 4 | (1/6,0), (1/3,0), (1,1) | 1/12 |
| 5 | 5 | (1/5,0), (2/5,1/10), (1,1) | 3/50 |
| 6 | 7 | (1/5,0), (2/5,1/10), (1,1) | 3/50 |
| 10 | 14 | (4/15,1/20), (4/9,1/6), (1,1) | 1/24 |
| 20 | 44 | (3/10,3/38), (9/19,4/19), (1,1) | 49/1444 |
| 60 | 331 | (19/59,171/1711), (29/59,14/59), (1,1) | 3000/100949 |

The infinite-exchangeable limit is the moment triangle

```text
U3 = (1/3,1/9)   uniform on three labels
U2 = (1/2,1/4)   uniform on a latent pair of labels
U1 = (1,1)       one-label/neutral phase.
```

Its area is `1/36`, one sixth of the original three-top triangle.  Equivalently,

```text
1/3 <= x <= 1,
max((5x-1)/6, (3x-1)/2) <= z <= (4x-1)/3.
```

This limit is analytical, not extrapolated from `n=60`.  For an iid frequency
vector `p=(p1,p2,p3)`, let `e2` and `e3` be its second and third elementary
symmetric polynomials.  Then

```text
x = sum p_i^2,
z = sum p_i^3 = (3x-1)/2 + 3e3.
```

Positivity `e3>=0`, Schur's inequality `1+9e3>=4e2`, and `e2>=9e3`
give the three displayed sides.  Uniform distributions on one, two, and three
labels attain the vertices; convex mixtures therefore fill the whole
triangle.

The new `U2` vertex matters.  It is fully exchangeable after averaging over
which label pair is active, but it contains a latent global correlation and
is not the memoryless all-root Markov state.  Exchangeability is therefore
strictly weaker than conditional independence.

## Consequence

Repeated composition has accomplished something real:

```text
three-top prepared state space     area 1/6
four-extendible subspace           area 1/12
infinitely extendible subspace     area 1/36
```

But the affine dimension stays two.  The surviving state is an arbitrary
mixture of `U3`, `U2`, and `U1`; no present CST law chooses their weights.
The earlier pair-Markov fixed points `U3` and `U1` are two corners, while
exchangeability exposes the third correlated corner `U2`.

This narrows the cosmological boundary-state freedom substantially without
removing it.  The next honest question is whether an existing physical
principle—cluster decomposition, extremality/ergodicity, or a composition law
stronger than exchangeability—excludes mixtures or the latent-pair phase.
None should be imposed merely to select a preferred answer.

## Premortem ledger

| Check | Status | Note |
|---|---|---|
| Analytical test first | CLEAN | Four-top marginalization is an exact four-column linear map. |
| Observable well-defined | CLEAN | `x,z` are permutation-invariant closed-record probabilities. |
| Smuggled assumptions | FLAG | Exchangeability is a consistency condition, not a growth law. |
| Physical vs artifact | CLEAN | Natural labels are summed; only count partitions remain. |
| Effect size | CLEAN | Four-top and infinite area ratios are exactly `1/2` and `1/6`. |
| Simplest alternative | FLAG | A mixture over latent label frequencies explains every surviving point. |
| Falsifiability | CLEAN | A nonextendible `(x,z)` observation or a nonnested higher-top hull would reject the claim. |

The FLAGS stop exchangeability from being advertised as state selection.

Reproduction:

```text
python working/support_four_top_exchangeability_gate.py
```
