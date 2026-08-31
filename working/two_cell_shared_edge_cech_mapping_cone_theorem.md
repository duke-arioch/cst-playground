# Two-cell shared-edge Čech mapping-cone theorem

## Theorem

Let `U` and `V` be finite connected graphs, let

```text
I = U intersection V
```

be their shared subgraph, and assume the union `G=U union V` is connected.
Over any field `k`, the graph Mayer–Vietoris sequence reduces to the short
exact sequence

```text
0 -> H1(I;k)
  -> H1(U;k) direct_sum H1(V;k)
  -> H1(G;k)
  -> reduced_H0(I;k)
  -> 0.
```

Therefore

```text
beta1(G)
 = beta1(U)+beta1(V)-beta1(I)+c(I)-1.
```

The image of the two local cycle archives has dimension

```text
beta1(U)+beta1(V)-beta1(I),
```

and the genuinely new seam quotient has dimension

```text
dim[H1(G)/image(H1(U)+H1(V))] = c(I)-1.
```

Thus shared-chain descent has two independent effects:

1. disconnected overlap components create relative-allocation seams through
   `reduced_H0(I)`;
2. cycles already contained in the overlap identify duplicated local cycle
   records through `H1(I)`.

## Čech mapping-cone chain model

Let the inclusion chain map be

```text
f: C_*(I) -> C_*(U) direct_sum C_*(V),
f(x)=(i_U x,-i_V x).
```

The mapping cone has

```text
T2 = C1(I),
T1 = C1(U) direct_sum C1(V) direct_sum C0(I),
T0 = C0(U) direct_sum C0(V).
```

For `(x_U,x_V,s) in T1`,

```text
d1(x_U,x_V,s)
 = (partial_U x_U+i_U s, partial_V x_V-i_V s).
```

For `e in C1(I)=T2`,

```text
d2(e)=(i_U e,-i_V e,-partial_I e).
```

Direct substitution gives `d1 d2=0`.  The mapping cone of the intersection
inclusion is chain-equivalent to the union, so

```text
H1(T) ~= H1(G).
```

This complex explains the archive bookkeeping.  `C0(I)` supplies relative
allocation coordinates between local boundary ledgers.  `C1(I)` identifies
the two copies of every shared edge and simultaneously removes the boundary
direction that edge induces on the allocation coordinates.

## Relation to the vertex-incidence multinerve

If the overlap has `v` vertices and no shared edges, the two-cell incidence
multinerve has cycle rank `v-1`.  This equals `c(I)-1` because every overlap
vertex is then its own component.

With shared edges present, treating all overlap vertices independently would
still predict `v-1` seams.  But the shared-edge incidence map has rank

```text
rank(partial_I)=v-c(I).
```

Quotienting those boundary directions leaves

```text
(v-1)-(v-c(I))=c(I)-1,
```

the correct seam count.  Hence C41 is exactly the degree-zero truncation of
the mapping cone, valid when `C1(I)=0`.  The shared-edge theorem adds the next
required chain degree.

## Local-cycle relations

The map

```text
H1(I) -> H1(U) direct_sum H1(V)
```

sends an overlap cycle to its two local representatives with opposite sign.
For graph inclusions it is injective.  Its image is precisely the kernel of
the local-to-global map.  A shared cycle is therefore not two independent
physical records: it is one cycle represented in both charts.

This is why the correct local contribution is the image of
`H1(U) direct_sum H1(V)`, not a literal direct sum of dimensions.

## Named consequences

- A connected shared tree has `c(I)=1,beta1(I)=0`: it creates no seam and no
  local-cycle relation.
- Two disconnected shared trees have `c(I)=2,beta1(I)=0`: they create one
  seam.
- A connected shared cycle has `c(I)=1,beta1(I)=1`: it creates no seam and
  identifies one duplicated local cycle.
- A shared cycle plus a disconnected tree has `c(I)=2,beta1(I)=1`: it creates
  one seam and one local-cycle relation.
- Two disconnected shared cycles have `c(I)=2,beta1(I)=2`: they create one
  seam and identify two local cycles.

## Finite certificate

The machine gate exhausts every labeled simple overlap graph through five
vertices:

```text
1 + 2 + 8 + 64 + 1024 = 1099 overlap graphs.
```

Each cell is independently given zero or one private cycle, producing 4,396
branches.  For every branch it verifies:

- cell and union connectivity;
- the Mayer–Vietoris Betti formula;
- `beta1(I)` local-cycle relations;
- `c(I)-1` seam dimensions;
- the shared-edge correction to the vertex-only multinerve;
- `d1 d2=0` in the explicit mapping cone;
- `H1(mapping cone)=H1(G)`;
- one quotient relation for every `C1(I)` basis edge.

All tests pass with zero exact failures.  The vertex-only multinerve gives the
wrong seam count on 1,094 of the 1,099 overlap graphs—the five exceptions are
the edgeless overlaps, precisely C41's domain.

See
[support_two_cell_shared_edge_cech_mapping_cone_gate_result.md](support_two_cell_shared_edge_cech_mapping_cone_gate_result.md).

## Scope

This theorem closes the finite two-cell graph-cover problem for arbitrary
shared subgraphs.  It applies over `F3`, characterwise to `F3^2`, and over any
field.

It does not yet prove descent for three or more cells with shared edges, where
pairwise intersection chains and triple-overlap coherence enter the full
multi-column Čech–cellular total complex.  It also does not select quantum
comparison phases, cosmological state, publication law, endpoint dynamics,
an all-causet growth functor, or a continuum limit.
