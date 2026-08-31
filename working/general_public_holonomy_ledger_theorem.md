# Public-holonomy ledger theorem for append-only causal growth

## Purpose and status

This theorem determines the invariant form and minimum capacity of a public
holonomy record under arbitrary finite Hasse-graph growth. It does **not**
derive the dynamical law saying that nature publishes that record. The
closure-copy rule remains a conditional extension of the decorated CST model.

The key correction to the isolated-theta picture is that “append `r` trits”
is a statement about information capacity, not a canonical ordered tensor
factor. The intrinsic new datum is a restriction fiber, generally a torsor.
A second correction is that ordinary local `H^1` records do not satisfy naive
fiber-product gluing on covers with disconnected overlaps. The missing datum
is fixed exactly by the Mayer–Vietoris seam space.

## Setup

Let `k` be a finite field; the current model uses `k=F3`. Let `G` be a finite
Hasse graph, with an arbitrary orientation used only to write its incidence
matrix. An Abelian edge decoration modulo vertex gauge is a class

\[
 h\in H^1(G;k)=C^1(G;k)/\operatorname{im}d.
\]

Changing the edge orientation or a cycle basis changes only the presentation
of this vector space. Its dimension is

\[
 \beta_1(G)=|E(G)|-|V(G)|+c(G),
\]

where `c(G)` is the number of connected components.

Consider one append-only birth `G -> G'`. The newborn vertex has `d` new Hasse
edges whose old endpoints lie in `s` distinct connected components of `G`.
For `d=0`, set `s=0`.

## The theorem

### 1. Exact capacity added by a birth

The cycle-rank jump is

\[
 r=\beta_1(G')-\beta_1(G)=d-s.
\]

Indeed, for `d>0` the birth merges the `s` touched components into one, so
`Delta c=1-s`, while `Delta E=d` and `Delta V=1`. For `d=0`, both sides are
zero.

Restriction of edge decorations induces a surjection

\[
 \operatorname{res}:H^1(G';k)\longrightarrow H^1(G;k).
\]

Surjectivity follows by extending any old edge cochain arbitrarily to the new
edges. Its kernel has dimension `r`. Consequently, for every old class `h`,
the extension fiber

\[
 \operatorname{res}^{-1}(h)
\]

has exactly `|k|^r` elements. A faithful append record therefore needs exactly
`r` field symbols of new capacity—`r` trits for `F3`.

### 2. Why the new symbols are a torsor, not canonical coordinates

Each extension fiber is an affine torsor for `ker(res)`. It has no preferred
zero unless a section of `res` is chosen, and `ker(res)` has no preferred
ordered basis. Hence an isomorphism

\[
 \operatorname{res}^{-1}(h)\cong k^r
\]

is a chart choice, not intrinsic growth data.

The invariant public register is instead indexed by the abstract class
`h' in H^1(G';k)`, together with its canonical restriction to every earlier
stage. A minimal implementation may use any local fiber chart, provided chart
changes act on the public target as well as the geometric source.

### 3. Natural publication and quantum consequence

For every completed graph define the controlled copy

\[
 W_G|h\rangle|0\rangle=|h\rangle|h\rangle.
\]

For any graph isomorphism or basis change `A`,

\[
 (U_A\otimes U_A)W_G=W_GU_A.
\]

Thus the operation is basis covariant even though no nonzero coordinate label
is basis invariant. The copy is an isometry. Tracing the public target applies
the diagonal conditional expectation to the published `H^1` class. The
Pontryagin-dual Fourier read is then uniform. Over `F3`, a rank-`r` closure has
`3^r` equally likely conjugate outcomes after publication.

This is an operational implication of the copy law, not a derivation of that
law from the CST growth measure.

### 4. Sequential growth and refoliation

For inclusions `G0 subset G1 subset G2`, restriction composes exactly:

\[
 \operatorname{res}_{20}
 =\operatorname{res}_{10}\circ\operatorname{res}_{21}.
\]

The fiber cardinalities multiply, and the rank jumps add. For two spacelike
births, the intermediate torsor charts and even the allocation of rank to the
two individual steps can depend on the order, but the final graph and its full
`H^1` record do not. Therefore the refoliation-safe object is the final
cohomology class with restriction maps, not a permanently named tensor factor
assigned independently to each birth.

### 5. General overlap gluing and the seam correction

Let `G=U union V` and `W=U intersection V`. Mayer–Vietoris gives

\[
 H^0(U)\oplus H^0(V)\to H^0(W)\to H^1(G)
 \to H^1(U)\oplus H^1(V)\to H^1(W)\to0.
\]

Let

\[
 S_{UV}=\operatorname{coker}\bigl(H^0(U)\oplus H^0(V)\to H^0(W)\bigr)
\]

and let

\[
 F_{UV}=H^1(U)\times_{H^1(W)}H^1(V)
\]

be the compatible local-record fiber product. Exactness produces

\[
 0\longrightarrow S_{UV}\longrightarrow H^1(G)
 \longrightarrow F_{UV}\longrightarrow0.
\]

Its seam dimension is

\[
 \dim S_{UV}=c(W)-c(U)-c(V)+c(G).
\]

Therefore local `H^1` records glue by an ordinary fiber product exactly when
the seam space vanishes. If `U` and `V` are connected and their overlap is
connected, it vanishes. This is why the two overlapping theta charts in
`K(2,4)` correctly produced the 27-value fiber product.

The statement fails for disconnected overlaps. Split a four-cycle into two
paths joining the same endpoints. Each path has trivial `H^1`, while their
two-vertex overlap is disconnected and the union has one cycle. The local
fiber product is a singleton but the global record has three values. The
missing trit is precisely `S_UV`.

Thus the general object is not an ordinary “homology cosheaf.” It is either:

1. the full intrinsic `H^1(G;k)` record with all restriction maps; or
2. a derived Čech/chain ledger retaining local classes **and** seam data.

These are equivalent descriptions of the same global information.

### 6. Spectator locality

If a core and spectator meet along a connected acyclic subgraph, the seam and
overlap `H^1` both vanish, giving

\[
 H^1(G;k)\cong H^1(G_{\rm core};k)\oplus H^1(G_{\rm spectator};k).
\]

A core publication effect must then extend as `E tensor I`. Its probabilities
depend only on the reduced core state, even for entangled core/spectator
states. This is the register-aware Bell condition.

If the intersection is disconnected, new seam cycles can join core and
spectator. Such an attachment is not boundary-neutral and should not be
classified as a spectator.

## Minimality and falsifiers

The capacity bound is sharp: a restriction fiber contains `|k|^r` physically
distinct extensions, so any faithful public record has at least that many
values. Copying the full class attains the bound relative to the retained old
record.

The theorem would fail if any of the following occurred:

- a one-vertex birth violated `r=d-s`;
- cohomology restriction to the parent were not surjective;
- the copy failed covariance under a change of cycle chart;
- a two-birth final class depended on birth order;
- an overlap violated the seam exact sequence; or
- a connected acyclic spectator failed the direct-sum/Bell reduction.

None occurs in the finite certificate.

## Programme consequence

The theta result was not an isolated coincidence. Its delayed copy is the
rank-two instance of a general finite construction. But the naive global
story was too simple in two ways:

```text
not:  every closure emits canonically named trits
but:  every closure opens an intrinsic extension torsor of size 3^r

not:  local H1 records always glue by ordinary fiber products
but:  disconnected overlaps contribute a Mayer–Vietoris seam register
```

The kinematic architecture is now classified. The remaining physical question
is singular and explicit: **what dynamical or state principle, if any, causes
an intrinsic closure class to become public?**

