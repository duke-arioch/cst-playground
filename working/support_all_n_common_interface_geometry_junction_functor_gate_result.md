# All-n common-interface geometry-junction functor gate

## Verdict

**ALL-N COMMON-INTERFACE COHERENCE IS PROVED: EVERY BINARY TREE IS AN AFFINE CHART ON ONE F3^(N-1) ALLOCATION-SEAM TORSOR, SO THE ENTIRE ASSOCIAHEDRON COMMUTES.**

Let `n` connected C34 cells share exactly their source and cap and no edge.
If their local cycle dimensions are `beta_i`, direct Euler counting gives

```text
beta(global)=sum_i beta_i+n-1.
```

For a fixed merged boundary, the local source allocations obey one sum and
therefore form an affine `F3^(n-1)` torsor.  Local conservation fixes every cap
allocation.  Hence there are exactly `3^(n-1)` allocations per boundary.

Every ordered full binary tree supplies `n-1` coordinates: the source-flow
total in the left subtree of each internal node.  Starting from the root total
`Q`, these coordinates recursively reconstruct all leaf allocations.  Thus
every tree is a bijective affine chart, every chart transition is in
`AGL(n-1,3)`, and

```text
T_TU T_ST = T_SU
```

by the literal encode/decode identity.  Every path in every associahedron
therefore commutes.  Directed source-to-cap paths realize each chart basis as
an actual `(n-1)`-dimensional complement of the local incidence cycles.

## Finite corroboration

| n | binary trees | rotation edges | seam dim | seam states | chart failures | path failures |
|---:|---:|---:|---:|---:|---:|---:|
| 2 | 1 | 0 | 1 | 3 | 0 | 0 |
| 3 | 2 | 1 | 2 | 9 | 0 | 0 |
| 4 | 5 | 5 | 3 | 27 | 0 | 0 |
| 5 | 14 | 21 | 4 | 81 | 0 | 0 |
| 6 | 42 | 84 | 5 | 243 | 0 | 0 |
| 7 | 132 | 330 | 6 | 729 | 0 | 0 |

| n | geometry branches | boundary dim | boundary labels | rank failures | all-tree representative failures |
|---:|---:|---:|---:|---:|---:|
| 2 | 4 | 5 | 243 | 0 | 0 |
| 3 | 8 | 7 | 2187 | 0 | 0 |
| 4 | 16 | 9 | 19683 | 0 | 0 |
| 5 | 32 | 11 | 177147 | 0 | 0 |
| 6 | 64 | 13 | 1594323 | 0 | 0 |
| 7 | 128 | 15 | 14348907 | 0 | 0 |

The census covers all 252 peer/linked branches through `n=7`, every one of the
196 binary trees appearing through those ranks, every associahedron rotation
edge, exhaustive chart triples through `n=5`, and deterministic boundary
controls at every rank.  All defects are zero.

At rank `n`, all `3^(n-1)-1` nontrivial scalar seam Fourier modes survive.
For the full `F3^2` decoration, all `3^(2(n-1))-1` nontrivial modes survive.
The normalized endpoint geometry product remains exact.

This closes the entire common-source/cap family and subsumes C35--C37.  It is
not an arbitrary-cover theorem: cells with different pairwise overlaps,
nontrivial triple intersections, or a non-tree nerve remain the decisive open
coherence test.  The incidence construction needs no phase, while a separate
quantum comparison cocycle remains unclassified.

## Tests

| test | status |
|---|---:|
| prior_four_cell_pentagon_certificate_passes | PASS |
| Catalan_parenthesization_counts_match_through_n7 | PASS |
| associahedron_rotation_edge_counts_match_through_n7 | PASS |
| every_binary_tree_chart_is_bijective | PASS |
| every_rotation_edge_is_affine_GL | PASS |
| all_spanning_path_coherence_checks_pass | PASS |
| all_chart_triple_cocycles_through_n5_pass | PASS |
| all_252_peer_linked_branches_through_n7_have_predicted_rank | PASS |
| canonical_tree_completes_every_checked_geometry_branch | PASS |
| every_tree_completes_representative_geometries_through_n7 | PASS |
| boundary_image_dimension_is_2n_plus_1 | PASS |
| sampled_boundaries_have_exact_3_to_n_minus_1_allocations | PASS |
| endpoint_geometry_weights_normalize_for_every_checked_n | PASS |
| scalar_seam_dimension_is_n_minus_1 | PASS |
| no_new_phase_or_register_is_required_by_tree_coherence | PASS |
| arbitrary_cover_nerves_are_not_in_scope | PASS |

Reproduction:

```text
python working/support_all_n_common_interface_geometry_junction_functor_gate.py
```
