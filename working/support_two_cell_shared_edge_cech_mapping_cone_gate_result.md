# Two-cell shared-edge Čech mapping-cone gate

## Verdict

**SHARED-EDGE DESCENT REQUIRES THE FULL CECH MAPPING CONE: REDUCED H0 OF THE OVERLAP CREATES SEAMS, H1 OF THE OVERLAP IDENTIFIES DUPLICATED LOCAL CYCLES, AND THE EXACT TWO-CELL COMPLEX RECONSTRUCTS GLOBAL H1 FOR EVERY FINITE GRAPH INTERSECTION.**

For two connected graph cells `U,V`, let `I=U intersection V` be any finite
shared subgraph and let their union `G` be connected.  The graph
Mayer--Vietoris sequence is

```text
0 -> H1(I) -> H1(U) direct_sum H1(V) -> H1(G)
  -> reduced_H0(I) -> 0.
```

Consequently

```text
beta1(G) = beta1(U)+beta1(V)-beta1(I)+c(I)-1.
```

This separates two effects that vertex-only descent cannot distinguish:

- `reduced_H0(I)` creates `c(I)-1` new seam directions;
- `H1(I)` supplies `beta1(I)` relations identifying cycles duplicated in the
  two local archives.

## Exact Čech mapping cone

The complete two-cell chain model is

```text
T2 = C1(I),
T1 = C1(U) direct_sum C1(V) direct_sum C0(I),
T0 = C0(U) direct_sum C0(V).
```

The `C0(I)` term carries relative overlap allocation coordinates.  The
`C1(I)` differential identifies the two copies of each shared edge and
simultaneously quotients the boundary it induces on those coordinates.  The
gate constructs both differentials explicitly, verifies `d1 d2=0`, and finds
`H1(T)=H1(G)` in every case.

The earlier vertex-incidence multinerve would assign `|V(I)|-1` seam
directions.  Shared edges have incidence-boundary rank `|V(I)|-c(I)` and kill
exactly those false directions, leaving the correct `c(I)-1`.

## Named controls

| overlap | vertices | edges | components | beta1(I) | local relations | seams | beta1(G) |
|---|---:|---:|---:|---:|---:|---:|---:|
| one_shared_vertex | 1 | 0 | 1 | 0 | 0 | 0 | 2 |
| two_discrete_shared_vertices | 2 | 0 | 2 | 0 | 0 | 1 | 3 |
| one_shared_edge | 2 | 1 | 1 | 0 | 0 | 0 | 2 |
| connected_shared_path | 3 | 2 | 1 | 0 | 0 | 0 | 2 |
| shared_triangle_cycle | 3 | 3 | 1 | 1 | 1 | 0 | 3 |
| two_disjoint_shared_edges | 4 | 2 | 2 | 0 | 0 | 1 | 3 |
| shared_triangle_plus_isolated_vertex | 4 | 3 | 2 | 1 | 1 | 1 | 4 |
| two_disjoint_shared_triangles | 6 | 6 | 2 | 2 | 2 | 1 | 5 |

A connected shared tree creates no seam.  Two disconnected shared components
create exactly one seam whether they are vertices or edges.  A shared cycle
creates no seam when connected, but identifies one local cycle.  Two disjoint
shared cycles identify two local cycles while their disconnectedness still
creates one seam.

## Exhaustive certificate

Every labeled simple overlap graph through five vertices was tested:

```text
overlap graphs:             1099
private tree/cycle branches:4396
naive multinerve mismatches:1094
seam dimensions observed:  [0, 1, 2, 3, 4]
overlap beta1 observed:     [0, 1, 2, 3, 4, 5, 6]
total exact failures:       0
```

The independent private cycle in either cell changes local and global Betti
numbers but never changes the overlap seam or relation rules.

## Scope

This closes the full finite **two-cell** graph-cover problem, including shared
edges and shared cycles.  The mapping-cone terms are existing intersection
chains and canonical inclusion maps, not new primitive decorations.

Three or more cells with shared chains require the full multi-column
Čech--cellular total complex and its higher overlap coherences.  Quantum
comparison phases, state selection, publication, dynamics and continuum
physics remain separate.

## Tests

| test | status |
|---|---:|
| prior_vertex_overlap_multinerve_certificate_passes | PASS |
| all_1099_labeled_overlap_graphs_through_five_vertices_are_checked | PASS |
| all_4396_private_cycle_branches_are_checked | PASS |
| all_cells_and_unions_are_connected | PASS |
| Mayer_Vietoris_beta_formula_passes_every_branch | PASS |
| overlap_H1_is_exactly_the_local_archive_relation_space | PASS |
| reduced_H0_of_overlap_is_exactly_the_seam_quotient | PASS |
| shared_edge_boundary_reduces_vertex_multinerve_to_component_seam | PASS |
| mapping_cone_is_a_chain_complex | PASS |
| mapping_cone_H1_equals_union_H1_everywhere | PASS |
| every_shared_C1_basis_edge_is_quotiented_once | PASS |
| connected_shared_trees_create_no_seam | PASS |
| two_disconnected_shared_components_create_one_seam | PASS |
| one_shared_cycle_identifies_one_local_cycle | PASS |
| two_shared_cycles_identify_two_local_cycles | PASS |
| ordinary_vertex_multinerve_fails_on_shared_edge_controls | PASS |
| private_cell_cycles_do_not_change_overlap_seam_or_relation_rules | PASS |
| all_finite_two_cell_theorem_is_not_promoted_to_multi_cell_shared_chain_descent | PASS |
| quantum_comparison_phase_and_dynamics_remain_out_of_scope | PASS |

Reproduction:

```text
python working/support_two_cell_shared_edge_cech_mapping_cone_gate.py
```
