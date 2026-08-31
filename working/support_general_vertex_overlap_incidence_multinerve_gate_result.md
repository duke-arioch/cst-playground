# General vertex-overlap incidence-multinerve descent gate

## Verdict

**GENERAL VERTEX-OVERLAP DESCENT IS CLASSIFIED: AFTER QUOTIENTING LOCAL CYCLES, THE COMPLETE CONSERVED-FLOW SEAM ARCHIVE IS EXACTLY H1 OF THE COMPONENT-SENSITIVE CELL--SHARED-VERTEX INCIDENCE MULTINERVE, INDEPENDENT OF CELL GEOMETRY AND GLUING ORDER.**

Let `G` be a connected union of connected cells `U_i`.  Assume the cells have
disjoint edge sets and can overlap only on vertices.  Construct the bipartite
incidence multinerve `K`:

- one node for every cell;
- one node for every global vertex belonging to at least two cells;
- one edge from cell `i` to shared vertex `v` whenever `v in U_i`.

Then the conserved-flow archive has the exact decomposition

```text
H1(G;F3) / direct_sum_i H1(U_i;F3)  ~=  H1(K;F3).
```

For a connected cover this gives

```text
seam dimension = sum_shared_v (multiplicity(v)-1) - number_of_cells + 1.
```

This is the general theorem behind the common-interface, empty-triangle and
filled-triangle results.  It is component sensitive: repeated shared vertices
with the same cell membership are distinct allocation channels, which an
ordinary simple nerve forgets.

## Why the theorem holds

Because cell edges are disjoint, the global edge space is the direct sum of
the cell edge spaces.  Quotienting each cell by its local cycle kernel leaves
its possible boundary-divergence image.  Connectivity says this image is the
zero-sum space on the cell's vertices.  Global cancellation forces private
vertex divergences to vanish; what remains is one allocation variable for
each cell/shared-vertex incidence, with zero sum both at every cell and at
every shared vertex.  Those are exactly the divergence-free edge flows on
`K`, namely `H1(K;F3)`.

Every cycle basis of `K` lifts directly to the corresponding actual
cell-to-shared-vertex edges and completes the embedded local cycle spaces.
No seam basis, gluing tree, or ordering is physically preferred.

## Regression cases

| case | cells | shared vertices | predicted seam dimension | status |
|---|---:|---:|---:|---:|
| two_cells_two_shared_vertices | 2 | 2 | 1 | PASS |
| three_common_interface_cells | 3 | 2 | 2 | PASS |
| empty_triangle_from_C39 | 3 | 6 | 4 | PASS |
| filled_triangle_from_C40 | 3 | 4 | 3 | PASS |

The C39 empty triangle has six pairwise shared vertices and multinerve rank
four.  C40 replaces one vertex from each pair by one common triple vertex;
the multinerve rank becomes three.  Thus the filled-face relation is automatic
in the general object.

## Finite corroboration

All connected incidence multisets with two through four cells and one through
four shared vertices were exhausted.  For every pattern, every cell was
independently toggled between a tree and a private one-cycle geometry.  The
actual global-minus-local cycle rank always equaled `beta_1(K)`, and the
lifted `K` basis always completed the archive.

The gate also checked every cell insertion order.  At each step the direct
rank increment equals the Mayer--Vietoris component formula

```text
c(new intersection) - c(previous) - 1 + c(new union),
```

and all orders sum to the same final multinerve rank.

Structured common-interface, doubled-cycle, filled-complete and mixed
families extend the corroboration through seven cells:

| cells | family | shared vertices | seam dimension | geometry branches | insertion orders |
|---:|---|---:|---:|---:|---:|
| 5 | two_common_vertices | 2 | 4 | 32 | 120 |
| 5 | doubled_cycle | 10 | 6 | 32 | 120 |
| 5 | filled_complete_plus_pair_vertices | 11 | 10 | 32 | 120 |
| 5 | mixed_full_and_cycle | 5 | 7 | 32 | 120 |
| 6 | two_common_vertices | 2 | 5 | 64 | 720 |
| 6 | doubled_cycle | 12 | 7 | 64 | 720 |
| 6 | filled_complete_plus_pair_vertices | 16 | 15 | 64 | 720 |
| 6 | mixed_full_and_cycle | 6 | 9 | 64 | 720 |
| 7 | two_common_vertices | 2 | 6 | 128 | 5040 |
| 7 | doubled_cycle | 14 | 8 | 128 | 5040 |
| 7 | filled_complete_plus_pair_vertices | 22 | 21 | 128 | 5040 |
| 7 | mixed_full_and_cycle | 7 | 16 | 128 | 5040 |

Summary:

```text
connected cover patterns: 1167
local tree/cycle branches: 18872
cell insertion orders:    50126
observed seam dimensions: [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 15, 16, 21]
ordinary-nerve mismatches: 869
```

## Scope

This closes the finite kinematic descent problem for connected edge-disjoint
cells with vertex-only overlaps.  The multinerve is derived from existing
cell membership and local boundary allocations; it is not a new primitive
register.  Geometry affects the local `H1(U_i)` factors but not the seam
quotient.

Shared-edge or higher-chain overlaps are not covered.  Those require the full
Čech--cellular total complex rather than this graph-level incidence
multinerve.  Quantum comparison phases, state selection, publication, the
all-causet growth functor and continuum dynamics also remain separate.

## Tests

| test | status |
|---|---:|
| prior_empty_triangle_certificate_passes | PASS |
| prior_filled_triangle_certificate_passes | PASS |
| all_named_regressions_match_their_seam_dimensions | PASS |
| exhaustive_connected_patterns_exist_at_every_rank_two_through_four | PASS |
| every_geometry_branch_matches_multinerve_H1 | PASS |
| lifted_multinerve_basis_completes_every_actual_cycle_archive | PASS |
| every_increment_matches_Mayer_Vietoris_component_count | PASS |
| no_cell_insertion_ever_reduces_seam_rank | PASS |
| every_insertion_order_has_the_same_final_seam_dimension | PASS |
| census_contains_tree_and_many_cycle_quotients | PASS |
| ordinary_simple_nerve_is_insufficient_on_component_multiplicity_controls | PASS |
| two_common_vertex_family_has_n_minus_one_seams | PASS |
| doubled_cycle_family_has_n_plus_one_seams | PASS |
| filled_complete_family_has_binomial_n_choose_two_seams | PASS |
| local_cycle_toggle_never_changes_the_seam_quotient | PASS |
| all_finite_theorem_is_restricted_to_connected_edge_disjoint_vertex_overlap_covers | PASS |
| shared_edges_and_quantum_comparison_cocycles_remain_out_of_scope | PASS |

Reproduction:

```text
python working/support_general_vertex_overlap_incidence_multinerve_gate.py
```
