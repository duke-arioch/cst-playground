# All-n common-interface geometry-junction functor theorem

Let `G_1,...,G_n` be connected, edge-disjoint incidence cells over `F3` that
share exactly two vertices, a source `s` and cap `z`.  Impose zero divergence
at each cell's internal vertices and retain the relative source/cap boundary
allocations.  The C34 peer and linked cells are the intended instances.

## Theorem

For every finite `n>=2`:

1. the glued graph is connected and

   ```text
   beta(G)=sum_i beta(G_i)+n-1;
   ```

2. over every fixed merged boundary label, compatible local boundary labels
   form an affine `F3^(n-1)` torsor;
3. any ordered full binary tree on the cells defines a bijective chart on that
   torsor by recording the left-subtree source total at each internal node;
4. every tree chart gives an actual seam basis completing the embedded local
   incidence-cycle spaces;
5. all chart changes are affine `GL(n-1,3)` permutations and obey the strict
   groupoid law `T_TU T_ST=T_SU`;
6. consequently every associahedron coherence diagram, including every
   pentagon, commutes on the complete retained archive.

For the C34 cell family, the scalar merged-boundary image has dimension
`2n+1`.  The scalar seam has `3^(n-1)` states and retains
`3^(n-1)-1` nontrivial Fourier modes.  The full `F3^2` decoration has
`3^(2(n-1))` seam states and retains every one of its
`3^(2(n-1))-1` nontrivial modes.

## Proof

Because the cells are edge-disjoint and share only `s,z`,

```text
|E(G)|=sum_i |E(G_i)|,
|V(G)|=sum_i |V(G_i)|-2(n-1).
```

Using connectedness and `beta=|E|-|V|+1` gives the cycle formula.

Write `a_i` for the source divergence allocated to cell `i`.  The merged
source condition is `sum_i a_i=q_s`, leaving an affine space of dimension
`n-1`.  Local conservation fixes the cap allocation once the other local
boundary charges and `a_i` are known; global conservation makes the merged
cap equation automatic.

For a binary tree `T`, attach to every internal node the total `a_i` in its
left subtree.  At the root the parent total is the recorded `q_s`; hence its
right-subtree total is parent minus left.  Repeating recursively reconstructs
every leaf allocation.  Thus `encode_T` is bijective with inverse `decode_T`.
For any three trees,

```text
T_ST=encode_T o decode_S,
T_TU o T_ST=encode_U o decode_S=T_SU.
```

This proves every higher coherence diagram.

To connect the allocation proof to the incidence archive, choose a directed
source-to-cap path `P_i` in each connected cell.  A zero-sum allocation change
`delta a` maps to the global zero-boundary flow

```text
-sum_i delta a_i P_i.
```

Its restriction to cell `i` has source divergence `delta a_i`; it can lie in
the sum of local cycle spaces only when every `delta a_i=0`.  The map is
therefore injective modulo local cycles.  Its dimension `n-1` equals the Euler
rank deficit, so it is a complement.  Every tree coordinate basis consequently
completes the actual global incidence archive.

The chart maps are permutations, hence unitary in the counting metric,
preserve the uniform seam state, and transport the full Fourier basis.
Endpoint-geometry weights remain a normalized product because the seam is
geometry-branch independent.

## Scope

This theorem closes all finite ranks of the common-source/cap, edge-disjoint
cell family conditional on the C34--C37 Gauss/counting/type/kernel bridge.  It
does not cover general nerves, unequal pairwise overlaps, nontrivial triple
intersections, or arbitrary causets.  It supplies a canonical phase-free
incidence functor but neither excludes nor selects a separate quantum
comparison cocycle, cosmological state, kernel, or cap phase.

Machine corroboration:
`support_all_n_common_interface_geometry_junction_functor_gate.py` and its
JSON/result artifacts.
