# Triangle-nerve junction theorem

## Statement

Let `U`, `V`, and `W` be connected finite directed graphs whose edge sets and
internal vertices are disjoint.  Suppose their vertex overlaps are

```text
U intersection V = I_UV,
V intersection W = I_VW,
W intersection U = I_WU,
U intersection V intersection W = empty,
```

where the three pairwise interfaces are mutually disjoint and each contains
two isolated vertices.  Let the union be connected, and impose internal Gauss
neutrality on an `F3` edge flow while retaining boundary divergences.

Then the quotient of the global cycle space by the three embedded local cycle
spaces has dimension four:

```text
dim H1(U union V union W)
  - dim H1(U) - dim H1(V) - dim H1(W) = 4.
```

Three dimensions are the reduced-`H0` seam classes of the original pairwise
interfaces.  The fourth is the `H1` class of the triangular cover nerve.
Consequently, an archive retaining only one seam coordinate per original
pairwise overlap is incomplete by one `F3` coordinate.

The missing coordinate is not an independent primitive register.  It is a
linear read of the compatible local boundary-allocation ledger.  Retaining
that full ledger, retaining an equivalent derived Cech/chain ledger, or
recomputing the composite intersection at each gluing all reconstruct the
same four-dimensional affine allocation torsor.

For the project's `F3^2` decoration, the result tensors independently: the
full seam has dimension eight over `F3`, whereas original pairwise seams have
dimension six.  The archive deficit is therefore a factor of nine.

## Proof

For a connected graph `X`,

```text
beta_1(X) = |E(X)| - |V(X)| + 1.
```

The cells have disjoint edge sets.  Before identifications their total vertex
count is `|V(U)|+|V(V)|+|V(W)|`.  Gluing the two vertices of each of the three
disjoint interfaces makes six identifications, and there is no triple-overlap
correction.  Hence

```text
|V(U union V union W)|
  = |V(U)| + |V(V)| + |V(W)| - 6.
```

Subtracting the three local Euler formulas from the global one gives

```text
beta_global - beta_U - beta_V - beta_W
  = 6 - 3 + 1
  = 4.
```

Each two-point interface has one reduced-`H0` class, giving three independent
pairwise seam cycles.  Collapsing each connected cell to a vertex and each
pairwise interface to an edge produces the triangle nerve.  Its first Betti
number is one.  Lifting its unique cycle by paths inside the connected cells
gives a fourth global cycle.  Changing any lifted path adds a local cycle, so
the quotient class is well defined.  Thus the three pairwise classes plus the
nerve class form the required four-dimensional quotient.

The same count follows from iterated Mayer--Vietoris.  Gluing any first pair
contributes

```text
c(pair intersection) - c(first) - c(second) + c(pair union)
  = 2 - 1 - 1 + 1
  = 1.
```

The intersection of that connected composite with the third cell is the
disjoint union of two two-point interfaces and has four components.  The
second gluing contributes

```text
4 - 1 - 1 + 1 = 3.
```

Thus every parenthesization contributes `1+3=4` seam coordinates.

For fixed conserved global boundary divergence, compatible triples of local
boundary divergences form an affine torsor over the kernel of the merge map.
In the triangle cover there are twelve local boundary entries, three local
conservation equations, and six global merge equations of which one is
dependent.  Therefore

```text
dim allocation fiber = 12 - 3 - 5 = 4.
```

The three ordinary pairwise reads have rank three on this kernel.  Any fourth
linear read outside their span supplies a chart on the nerve quotient.  Since
all such complete charts encode and decode the same allocation, transitions
are affine `GL(4,3)` maps and satisfy the strict cocycle by composition of
encode/decode maps.  No associator phase or additional register is required
in this incidence sector.

## Finite certificate

The accompanying gate verifies the theorem on the C34 peer/linked cell family:

- all eight geometry branches;
- all 243 conserved global boundary labels;
- all 81 compatible local allocations per boundary, totaling 19,683 rows;
- explicit local, pairwise-seam, and nerve-cycle incidence vectors;
- the three iterated-gluing parenthesizations;
- all six directed affine chart transitions and all strict chart triples;
- exact endpoint-kernel normalization across 729 type sextuples and 5,832
  weighted geometry branches.

The certificate is
[support_triangle_nerve_geometry_junction_cech_gate_result.md](support_triangle_nerve_geometry_junction_cech_gate_result.md).

## Interpretation and scope

This theorem falsifies the simple rule “one retained seam per original
disconnected pairwise overlap is enough.”  That rule works for two cells and
for the common-interface star family, but fails on the first cover whose nerve
has a cycle.

The corrected rule is derived rather than fitted:

> Retain the full compatible boundary-allocation archive, or an equivalent
> derived Cech/chain ledger containing both overlap-component and nerve-cycle
> data.

This is an exact finite theorem for the stated triangle cover.  It does not
yet prove a general descent theorem for arbitrary cover nerves, classify
higher Cech degrees, or settle independent quantum comparison cocycles.
