# Causal-shadow append homotopy-naturality theorem

## Statement

Let `P` be a finite causal set and let `G(P)` be its Hasse graph.  For every
maximal event `b`, define the intrinsic causal-shadow cell

```text
U_b = G(P) restricted to J^-(b).
```

The cells `{U_b : b in Max(P)}` cover `G(P)`.  Form their full
Čech--cellular total complex

```text
T(P) = Tot[ direct_sum_(|J|=p+1) C_q(U_J) ],
d = partial_cellular + (-1)^q partial_Cech.
```

Over any field, and in particular over `F3`, the following hold.

1. **Single-append naturality.** Every append `a:P->P+e` canonically defines
   a subordinate cover map and hence a chain map

   ```text
   T(a):T(P)->T(P+e).
   ```

2. **Disjoint-refoliation homotopy.** If `e` and `f` are disjoint births from
   old precursors, with no relation between the newborns, then the two maps

   ```text
   T(P) -> T(P+e+f)
   ```

   obtained from the two birth orders are chain-homotopic.

3. **Strict physical archive transport.** Under the augmentation

   ```text
   epsilon_P:T(P)->C_*(G(P)),
   ```

   both paths induce the same map on homology.  The map on `H1` is injective.
   Therefore no append erases a previously closed incidence-flow class.

Consequently the causal-shadow total complex is a functor from finite causal
sets and append growth to the **homotopy category** of chain complexes.  Its
conserved-flow `H1` archive is an ordinary refoliation-independent functor.

## Proof

### 1. The shadow family covers the Hasse graph

Every event in a finite causal set lies below at least one maximal event, so
every vertex lies in some `U_b`.  If `(x,y)` is a Hasse edge, extend `y` to a
maximal event `b`.  Then both `x` and `y` lie in `J^-(b)`, so the edge lies in
`U_b`.  Thus the shadow cells cover the complete Hasse graph.

### 2. A single append gives a subordinate cover map

Append a new maximal event `e` with downward-closed precursor `A`.  An old
maximum `b` has only two possibilities.

- If `b` is not in `A`, it remains maximal and its shadow is unchanged.  Send
  the index `b` to the target index `b`.
- If `b` is in `A`, it ceases to be maximal.  Since `A` is downward closed,
  `J^-(b)` is contained in `A`, hence

  ```text
  U_b subset U_e.
  ```

  Send the index `b` to the target index `e`.

This index map is subordinate to the graph inclusion `G(P)->G(P+e)`.  On an
ordered Čech simplex, apply the index map; an image with a repeated index is
the zero normalized simplex, while a nondegenerate image receives the sign
of the sorting permutation.  Tensoring with the cellular simplex gives a
chain map of the total complexes.  It commutes with augmentation.

### 3. The two disjoint paths are contiguous

Let the disjoint births `e` and `f` have old precursors `A_e` and `A_f`.  For
an old maximal cell `U_b`, the two composite index maps agree unless

```text
b in A_e intersection A_f.
```

In that case one path sends `b` to `e` and the other sends it to `f`.  But
downward closure gives

```text
U_b subset U_e intersection U_f.
```

More generally, every source intersection is contained in the intersection
of all target cells appearing under the two index maps.  The maps are
therefore contiguous simplicial maps on every cellular-simplex membership
simplex.

The standard prism operator

```text
P[i_0,...,i_p]
 = sum_(r=0)^p (-1)^r
   [phi(i_0),...,phi(i_r),psi(i_r),...,psi(i_p)]
```

with degenerate terms set to zero satisfies

```text
T(phi)-T(psi) = partial_Cech P + P partial_Cech.
```

On a cellular `q`-chain take `H=(-1)^q P`.  The sign cancels the two mixed
cellular terms and yields the total-complex identity

```text
T(phi)-T(psi) = d H + H d.
```

This proves all-degree chain-homotopy refoliation covariance.  It also shows
why equality of raw cover-coordinate maps is the wrong demand: the first
higher-overlap coordinate is precisely the homotopy relating them.

### 4. The durable `H1` map is strict and injective

The C43 augmentation theorem makes every `epsilon_P` a quasi-isomorphism.
Because the single-append chain maps commute with augmentation, the induced
homology map is the one induced by the literal Hasse-graph inclusion.

Adding a maximal vertex and its incident Hasse edges does not alter old Hasse
edges.  A graph has no cellular two-boundaries, so a nonzero old one-cycle
cannot become a boundary after inclusion into the larger graph.  Hence

```text
H1(G(P)) -> H1(G(P+e))
```

is injective.  For disjoint births, the two graph inclusions compose to the
same named inclusion.  Therefore the transported conserved-flow archive is
strictly order independent.

## What is—and is not—canonical

Canonical:

- the maximal-shadow cover of each finite causet;
- the single-append subordinate cover map;
- its homotopy class under disjoint refoliation;
- the induced injective map on the global conserved-flow archive.

Not canonical or not yet derived:

- a preferred raw Čech representative of a global cycle;
- a preferred chain homotopy representative;
- a Hilbert-space inner product, amplitude or phase attached to the prism;
- a publication trigger or cosmological state;
- comparison of inequivalent final causal sets;
- a continuum metric or gravitational dynamics.

The raw cover chart is presentation data.  Its homotopy class and induced
global archive map are the physical kinematic content.

## Finite certificate

The companion machine gate exhausts every naturally labelled old causet
through four events and every pair of distinct-name disjoint appends from
downward-closed old precursors.  It checks 3,645 append squares involving
4,510 distinct shadow complexes.

There are 1,275 squares whose two raw total-complex maps differ.  They are
exactly the squares with an old maximal event in both precursors.  Every one
has an explicit nonzero prism homotopy; every induced `H1` map agrees and has
rank equal to the complete old `H1`.  All total differentials square to zero
and all shadow-total `H1` dimensions equal their global Hasse-graph values.

See `support_causal_shadow_append_naturality_gate_result.md`.

## Programme consequence

C43 closed static finite graph-chain descent for any supplied cover.  This
theorem supplies the first CST-derived dynamical comparison for the intrinsic
maximal-shadow cover.  The remaining comparison gap is no longer a missing
classical chain map.  It is the quantum lift: whether quotient Hilbert spaces,
instruments and coherent `Q` maps respect the same prism without an
additional unselected phase cocycle.
