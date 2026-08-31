# Three geometry-junction seam-associator gate

## Verdict

**THE THREE-CELL FULL ARCHIVE IS PSEUDONATURALLY ASSOCIATIVE WITH A STRICT CHART COCYCLE: THE TWO PARENTHESIZATIONS ARE AFFINE GL(2,3) CHARTS ON THE SAME RETAINED TWO-TRIT SCALAR SEAM, WITH NO NEW PHASE OR REGISTER.**

Three C34 cells were glued along a common source and cap with no shared edge.
All eight peer/linked geometry branches have the same 2,187-label scalar
boundary image.  Their ranks are:

| branch | local beta sum | global beta | seam beta | boundary labels |
|---|---:|---:|---:|---:|
| peer/peer/peer | 9 | 11 | 2 | 2187 |
| peer/peer/linked | 6 | 8 | 2 | 2187 |
| peer/linked/peer | 6 | 8 | 2 | 2187 |
| peer/linked/linked | 3 | 5 | 2 | 2187 |
| linked/peer/peer | 6 | 8 | 2 | 2187 |
| linked/peer/linked | 3 | 5 | 2 | 2187 |
| linked/linked/peer | 3 | 5 | 2 | 2187 |
| linked/linked/linked | 0 | 2 | 2 | 2187 |

The global cycle rank always exceeds the sum of local ranks by two.  Every
merged boundary label has exactly nine compatible local source/cap
allocations, so this is the two-dimensional Mayer--Vietoris allocation seam
predicted by iterating C35.

## Associator

The left bracketing `((UV)W)` uses the spanning-tree seam paths
`(V-U,W-U)`.  The right bracketing `(U(VW))` uses `(W-V,U-V)`.  Their flow
bases are related in every geometry branch by the same invertible matrix

```text
M = [[2,2],[1,0]] in GL(2,3).
```

On source-flow allocations, the corresponding boundary-controlled affine
chart change is

```text
(x,y) -> (y,Q-x-y),
```

where `Q` is the already-recorded merged source flow.  It is a permutation of
all nine seam states.  Exhaustive checks on 2,187 boundaries and their 19,683
allocations give zero roundtrip, associator, and three-chart cocycle failures.
Thus the two parenthesizations are not two dynamics; they are two coordinate
charts on the same retained archive.  Because the chart permutation is
nonidentity, the precise conclusion is pseudonatural associativity with a
strict chart cocycle, not literal strict associativity in fixed coordinates.

All eight nontrivial scalar seam Fourier modes are transported.  For the full
`F3^2` decoration the seam has 81 states and all 80 nontrivial modes are
retained.  The uniform seam vacuum is invariant.  Three endpoint-kernel
decisions remain exactly normalized in all 729 type-pair triples and 5,832
geometry branches.

No new associator phase or primitive register was inserted.  This proves the
three-cell associator on this carrier.  It does not prove the four-cell
pentagon or arbitrary-cover functoriality.

## Tests

| test | status |
|---|---:|
| prior_two_cell_seam_composition_certificate_passes | PASS |
| all_eight_peer_linked_geometry_branches_checked | PASS |
| every_three_cell_union_is_connected | PASS |
| all_branches_have_common_2187_label_scalar_boundary | PASS |
| global_cycle_rank_exceeds_local_sum_by_two_in_every_branch | PASS |
| both_parenthesization_seam_bases_have_rank_two | PASS |
| both_seam_charts_complete_the_global_cycle_space | PASS |
| right_and_left_flow_bases_obey_one_GL23_change | PASS |
| flow_basis_change_is_invertible | PASS |
| every_merged_boundary_has_nine_local_allocations | PASS |
| allocation_charts_roundtrip_exactly | PASS |
| left_and_right_parenthesizations_agree_on_every_allocation | PASS |
| all_three_root_charts_obey_strict_cocycle | PASS |
| associator_is_an_exact_nine_state_permutation_unitary | PASS |
| allocation_associator_linear_part_is_GL23 | PASS |
| all_eight_scalar_seam_Fourier_modes_are_retained | PASS |
| uniform_scalar_seam_vacuum_is_associator_invariant | PASS |
| full_F3_squared_archive_retains_all_eighty_nontrivial_modes | PASS |
| three_endpoint_geometry_decisions_remain_normalized | PASS |
| seam_chart_change_is_geometry_branch_independent | PASS |
| no_free_associator_phase_was_inserted | PASS |
| four_cell_pentagon_is_not_promoted_by_this_gate | PASS |

Reproduction:

```text
python working/support_three_geometry_junction_seam_associator_gate.py
```
