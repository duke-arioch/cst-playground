# Filled-triangle junction Čech-boundary theorem

## Statement

Let `U`, `V`, and `W` be connected finite directed graphs with disjoint edge
sets and disjoint internal vertices.  Suppose each pairwise intersection has
two isolated vertices and all three pairwise intersections meet in one common
triple-intersection vertex:

```text
U intersection V = {z, x_UV},
V intersection W = {z, x_VW},
W intersection U = {z, x_WU},
U intersection V intersection W = {z}.
```

Assume the union is connected and impose internal Gauss neutrality on an
`F3` edge flow while retaining boundary divergences.

Then

```text
dim H1(U union V union W)
  - dim H1(U) - dim H1(V) - dim H1(W) = 3.
```

The three quotient dimensions are precisely the reduced-`H0` seam classes of
the pairwise intersections.  The apparent triangle-nerve cycle contributes no
fourth class because the nonempty triple intersection supplies the triangular
2-simplex: its oriented edge loop is a simplicial boundary and vanishes in
nerve `H1`.

Equivalently, a path lift of that edge loop is a linear combination of the
three pairwise seam cycles modulo embedded local cycles.  Thus the three
pairwise boundary-allocation reads reconstruct every global conserved-flow
fiber; no nerve-cycle register remains.

## Proof by Euler rank

The edge sets are disjoint.  Inclusion–exclusion gives

```text
|V(U union V union W)|
 = |V(U)|+|V(V)|+|V(W)|
   - |U intersection V|-|V intersection W|-|W intersection U|
   + |U intersection V intersection W|
 = sum_i |V_i| - 6 + 1
 = sum_i |V_i| - 5.
```

For a connected graph `X`, `beta_1(X)=|E(X)|-|V(X)|+1`.  Subtracting the
three local Euler formulas from the global one therefore yields

```text
beta_global - sum_i beta_i = 5 + 1 - 3 = 3.
```

Each two-component pairwise intersection has one reduced-`H0` class.  The
three associated seam cycles are independent modulo local cycles and already
have the full quotient dimension three.

The cover nerve has three vertices, three edges, and one 2-simplex.  Its
simplicial boundary map sends the oriented face to the oriented sum of its
three edges, so

```text
H1(nerve) = ker(partial_1) / image(partial_2) = 0.
```

Lifting the edge loop by paths inside the connected cells produces a closed
global edge flow.  The simplicial boundary identity implies that its quotient
class lies in the pairwise seam span; changing the chosen paths adds only
local cycles.  Hence it cannot supply a fourth archive coordinate.

## Iterated-gluing proof

Gluing any first pair contributes

```text
2 - 1 - 1 + 1 = 1
```

seam coordinate.  The intersection of that connected composite with the
third cell is the union of two pairwise interfaces meeting at `z`.  It has
three connected components rather than four.  The second gluing therefore
contributes

```text
3 - 1 - 1 + 1 = 2.
```

Every parenthesization has total seam dimension `1+2=3`.

## Boundary-allocation proof

There are nine local boundary entries, three local conservation equations,
and four global merge equations of which one is dependent.  Therefore the
allocation kernel has dimension

```text
9 - 3 - 3 = 3.
```

At zero global boundary, choose the three flows allocated at `x_UV`, `x_VW`,
and `x_WU`.  Local conservation and merging uniquely determine all remaining
entries, including the three contributions at `z`.  Thus the three original
pairwise reads are coordinates on the complete affine allocation torsor.

Every iterated-gluing chart consists of one first-pair seam and two independent
entries on the three-component composite intersection.  All such charts
encode and decode the same allocation; their transitions are affine
`GL(3,3)` maps and obey the strict chart cocycle.

## Finite certificate

The accompanying gate checks:

- all eight peer/linked geometry branches;
- explicit local, pairwise, and filled-triangle lifted cycles;
- the dependence of the lifted triangle boundary modulo local cycles;
- all 27 conserved global boundary labels;
- all 27 compatible local allocations per boundary, totaling 729 rows;
- all three parenthesizations, six directed `GL(3,3)` transitions, and every
  strict chart triple;
- exact endpoint normalization across 729 type sextuples and 5,832 weighted
  geometry branches.

See
[support_filled_triangle_geometry_junction_cech_boundary_gate_result.md](support_filled_triangle_geometry_junction_cech_boundary_gate_result.md).

## Interpretation and scope

Together with the empty-triple triangle theorem, this establishes the first
nontrivial higher-overlap correction to the junction ledger:

```text
empty triple:  3 pairwise seams + 1 nerve-H1 seam = 4,
filled triple: 3 pairwise seams + 0 nerve-H1 seam = 3.
```

The triple overlap removes one scalar seam trit, or two independent `F3`
coordinates for the full `F3^2` decoration.  This is a descent relation, not
a dynamical deletion and not a new physical constraint.

The theorem supports retaining the complete derived Čech/chain ledger rather
than a flat list of pairwise seams.  It is not a general arbitrary-cover
descent theorem, does not classify higher Čech degrees, and does not prove
physical gauge flatness or select a quantum comparison cocycle.
