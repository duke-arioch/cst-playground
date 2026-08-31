# General vertex-overlap incidence-multinerve theorem

## Theorem

Let `G` be a finite connected graph written as a union of finite connected
subgraphs

```text
G = union_i U_i,
```

such that distinct cells have disjoint edge sets.  Thus cells may overlap on
vertices, including multiple and higher-order overlaps, but never on an edge.
Let `S` be the set of global vertices belonging to at least two cells.

Define the **incidence multinerve** `K` to be the bipartite graph with

- one node `c_i` for every cell `U_i`;
- one node `s_v` for every shared vertex `v in S`;
- one edge `(c_i,s_v)` whenever `v in U_i`.

Then, over any field `k`, there is a natural isomorphism

```text
H_1(G;k) / direct_sum_i H_1(U_i;k)  ~=  H_1(K;k).
```

For a connected cover this gives

```text
dim seam(G,{U_i})
  = sum_(v in S) (m_v-1) - number_of_cells + 1,
```

where `m_v` is the number of cells containing `v`.

The isomorphism is independent of cell geometry, seam basis, cell ordering,
and gluing parenthesization.  It classifies the complete conserved-flow seam
archive for every finite connected edge-disjoint vertex-overlap cover.

## Proof

Fix a field `k`.  Because the cell edge sets are disjoint,

```text
C_1(G;k) = direct_sum_i C_1(U_i;k).
```

Let `partial_i` be the incidence boundary on cell `U_i`.  Quotienting each
cell edge space by its local cycle kernel gives

```text
C_1(U_i;k) / ker(partial_i) ~= image(partial_i).
```

Since `U_i` is connected, `image(partial_i)` is exactly the zero-total-sum
subspace of `C_0(U_i;k)`.  Therefore a global cycle modulo local cycles is a
tuple of cell divergence assignments satisfying:

1. the divergences within each cell sum to zero;
2. divergences at each global vertex sum to zero across all incident cells.

At a vertex belonging to only one cell, the second condition forces its cell
divergence to vanish.  Hence only shared vertices can carry nonzero relative
allocations.  Write `a_(i,v)` for the divergence allocated by cell `i` at
shared vertex `v`.  The remaining constraints are

```text
sum_(v in U_i intersect S) a_(i,v) = 0       for every cell i,
sum_(i: v in U_i) a_(i,v) = 0               for every shared vertex v.
```

Orient every edge of `K` from its cell node to its shared-vertex node.  The
two displayed families of equations are precisely zero incidence divergence
at every node of `K`.  Thus the allocation kernel is `ker(partial_K)`.  Since
`K` is a graph and has no two-chains,

```text
ker(partial_K) = H_1(K;k).
```

This identifies the global-cycle quotient naturally with `H_1(K;k)`.

Because `G` is connected and every `U_i` is connected, `K` is connected after
irrelevant unshared vertices are removed.  Consequently

```text
dim H_1(K)
 = |E(K)|-|V(K)|+1
 = sum_v m_v - (number_of_cells + |S|) + 1
 = sum_v (m_v-1) - number_of_cells + 1.
```

This proves the dimension formula.

## Explicit lift

A cycle flow on `K` assigns a coefficient to each incidence `(i,v)`.  For
every cell, its incident coefficients sum to zero.  Connectivity of `U_i`
therefore guarantees a cell edge flow whose boundary realizes those
coefficients at the shared vertices and vanishes at private vertices.  Any two
such realizations differ by a local cycle.  The sum of the chosen cell flows
has zero global divergence because the coefficients also sum to zero at every
shared vertex.

Hence every multinerve cycle lifts to a global cycle, uniquely modulo local
cycles.  Conversely, the proof above sends every global cycle class to its
shared-vertex allocation flow on `K`.  The two maps are inverse.

For the canonical star-cell representatives used in the finite gate, the lift
is literal: the edges of `K` are the cell-center-to-shared-vertex edges.

## Order-independent Mayer–Vietoris form

Add one connected cell `U` to a previous union `A`.  Because overlaps are
vertex-only, `A intersection U` is a discrete set of shared vertices.  The
new seam dimension is

```text
Delta beta_seam
 = c(A intersection U) - c(A) - c(U) + c(A union U)
 = c(A intersection U) - c(A) - 1 + c(A union U).
```

This is also the change in `beta_1(K)` when the cell node and its incidence
edges are added.  Summing over any insertion order telescopes to the same
final `beta_1(K)`.  Different gluing trees are therefore coordinate charts on
one intrinsic multinerve cycle space rather than different physical
constructions.

## Recovery of the earlier seam theorems

### Two-cell disconnected overlap

Two cells sharing two vertices give `K=K_(2,2)` and

```text
beta_1(K)=1.
```

This is the C35 Mayer–Vietoris seam trit.

### Common source/cap family

For `n` cells sharing two vertices, `K=K_(n,2)` and

```text
beta_1(K)=n-1.
```

This is the C36–C38 allocation torsor.

### Empty triangle

The C39 cover has six shared vertices, two for each cell pair.  Every shared
vertex has multiplicity two, so

```text
beta_1(K)=6(2-1)-3+1=4.
```

Three directions are pairwise reduced-`H0` seams and one is the cover-cycle
direction.

### Filled triangle

The C40 cover has three pair-specific shared vertices of multiplicity two and
one common vertex of multiplicity three.  Therefore

```text
beta_1(K)=3(2-1)+(3-1)-3+1=3.
```

The common higher-overlap vertex automatically imposes the filled-face
relation and removes the independent cover-cycle direction.

## Why an ordinary nerve is insufficient

The ordinary nerve records only whether an intersection is nonempty.  It
forgets how many disconnected overlap components exist.  Two cells sharing
one vertex and two cells sharing ten vertices have the same ordinary nerve,
but seam dimensions zero and nine respectively.  The incidence multinerve
retains each shared vertex—or, more generally, each relevant intersection
component—as a separate allocation channel.

The name “multinerve” emphasizes this component sensitivity.  In the present
vertex-only setting, the bipartite incidence graph is the complete degree-one
object needed for conserved-flow descent.

## Finite certificate

The machine gate checks:

- every connected multiset of shared-vertex memberships for two through four
  cells and one through four shared vertices;
- every independent choice of tree or private one-cycle geometry in each
  cell;
- a lifted multinerve cycle basis in every geometry branch;
- every cell insertion order and every incremental Mayer–Vietoris count;
- four structured families through seven cells;
- named regressions for C35, C38, C39, and C40.

The census contains 1,167 connected cover patterns, 18,872 local geometry
branches, and 50,126 insertion orders.  All exact rank and order checks pass.
It also finds 869 patterns where the ordinary simple nerve one-skeleton has a
different cycle rank, demonstrating that component sensitivity is
load-bearing.

See
[support_general_vertex_overlap_incidence_multinerve_gate_result.md](support_general_vertex_overlap_incidence_multinerve_gate_result.md).

## Scope

This theorem closes conserved-flow descent for every finite connected cover
of connected edge-disjoint cells with vertex-only overlaps.  It applies over
`F3`, `F3^2` character by character, or any other coefficient field.

It does not cover shared-edge or higher-chain intersections.  In that case
local chain groups are no longer a direct sum, and the appropriate object is
the full Čech–cellular double complex or homotopy colimit.  The theorem also
does not select a quantum comparison cocycle, cosmological state, publication
law, endpoint kernel, all-causet growth functor, or continuum limit.
