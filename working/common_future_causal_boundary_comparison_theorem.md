# Common-future causal-boundary comparison theorem

## Statement

Work in the positive counting/Haar branch of C45.  Let two finite causets
`P` and `P'` occur as stems of a specified finite common future `R`.  Their
inclusions induce injective maps on the durable cycle archives and hence
surjective restrictions

```text
r : H^1(R;F3) -> H^1(P;F3),
s : H^1(R;F3) -> H^1(P';F3).
```

Let `Q_r` and `Q_s` be the normalized Haar pushforwards from C45.  Then

```text
K_R(P,P') = Q_r Q_s^*
```

is a canonical comparison operator for the **specified cospan**

```text
P -> R <- P'.
```

It is a partial isometry.  If

```text
p = dim H^1(P),
q = dim H^1(P'),
j = rank(r,s),
c = p + q - j,
```

then `c` is the dimension of the cycle information shared by the two
embeddings and

```text
rank K_R(P,P') = 3^c.
```

Every nonzero singular value of `K_R` is one.  Consequently `K_R` is a
contraction and

```text
E_yes = K_R^* K_R,
E_no  = I - E_yes
```

is a positive, outcome-complete binary instrument on the `P'` boundary
carrier.

## Fiber-count proof

For endpoint records `a in H^1(P)` and `b in H^1(P')`, the matrix element is
the normalized number of common extensions:

```text
<a|K_R|b>
  = #{x in H^1(R) : r(x)=a, s(x)=b}
    / sqrt(|ker r| |ker s|).
```

The joint affine fiber is empty unless `(a,b)` belongs to the image of
`(r,s)`.  When nonempty it is a torsor for `ker(r,s)`, so every compatible
entry has the same value

```text
3^((p+q)/2-j).
```

After unitary changes of basis, the joint map separates into `c` shared
coordinates, `p-c` left-only coordinates and `q-c` right-only coordinates.
The cross operator is therefore the identity on the `3^c` shared-character
carrier tensored with rank-one normalized Haar maps on the private
coordinates.  This proves the rank formula and the unit singular spectrum.

## Independence of later common growth

Suppose `R` grows by any further sequence of common appends to `R+`.  The
new restriction has C45 coisometry `Q_t`, and both endpoint maps factor
through it.  Since `Q_t Q_t^*=I`,

```text
K_R+(P,P') = Q_r Q_t Q_t^* Q_s^* = Q_r Q_s^*.
```

The comparison is therefore independent of a distinguished terminal cap.
It is available as soon as the chosen common future exists and survives all
later common growth.  C44/C45 also make it independent of the refoliation or
coordinate charts used to construct that common future.

## What is and is not canonical

The construction is canonical **relative to the cospan**.  The abstract
endpoint causets do not select their embeddings into a common future.  Two
abstract one-cycle boundaries can be embedded as the same cycle, producing
`c=1` and a rank-three identity comparison, or as independent cycles,
producing `c=0` and the rank-one uniform comparison.

Thus C47 does not define an inner product between arbitrary completed
universes.  It defines the finite causal-cobordism comparison associated
with an actual shared future.  A law or cosmological state would still be
needed to select or sum over alternative common-future cospans.

## Finite certificate

The exhaustive naturally labelled causet census through five common-future
events contains 8,852 pairs of nonisomorphic incomparable stems across 1,040
intrinsic shadow complexes.  Every rank, singular-spectrum, exact-amplitude,
contraction, completed-instrument and further-common-cap test passes.  There
are 115 cospans with a nonzero endpoint cycle rank.  No support this small
contains two inequivalent incomparable stems sharing a nontrivial cycle;
that first phenomenon is therefore tested separately by an eight-event
example.

The two named controls are:

- two inequivalent stems sharing a complete diamond cycle: `c=1`, rank 3;
- a diamond and a `K(2,3)` theta sharing only a tree vertex: `c=0`, rank 1.

The direct endpoint control embeds the same pair of abstract one-cycle
carriers in those two ways and obtains the same rank-three versus rank-one
distinction.  All twelve registered tests pass.

## Scope

This is an exact all-finite algebraic theorem once the C34--C45
Gauss/counting/Haar bridge and a common-future cospan are supplied.  It does
not select the positive branch, the cospan, a sum over common futures, a
cosmological state, a publication trigger, or a continuum limit.

Machine certificate:

- `support_common_future_cross_comparison_gate.py`
- `support_common_future_cross_comparison_gate.json`
- `support_common_future_cross_comparison_gate_result.md`
