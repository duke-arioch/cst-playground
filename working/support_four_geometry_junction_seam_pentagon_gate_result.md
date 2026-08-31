# Four geometry-junction seam-pentagon gate

## Verdict

**THE FOUR-CELL INCIDENCE-SEAM PENTAGON COMMUTES EXACTLY: ALL FIVE PARENTHESIZATIONS ARE AFFINE GL(3,3) CHARTS ON ONE RETAINED THREE-TRIT SCALAR SEAM ARCHIVE.**

Four C34 cells were glued along a common source and cap with no shared edge.
All sixteen peer/linked geometry branches have the same 19,683-label scalar
boundary image:

| branch | local beta sum | global beta | seam beta | boundary labels |
|---|---:|---:|---:|---:|
| peer/peer/peer/peer | 12 | 15 | 3 | 19683 |
| peer/peer/peer/linked | 9 | 12 | 3 | 19683 |
| peer/peer/linked/peer | 9 | 12 | 3 | 19683 |
| peer/peer/linked/linked | 6 | 9 | 3 | 19683 |
| peer/linked/peer/peer | 9 | 12 | 3 | 19683 |
| peer/linked/peer/linked | 6 | 9 | 3 | 19683 |
| peer/linked/linked/peer | 6 | 9 | 3 | 19683 |
| peer/linked/linked/linked | 3 | 6 | 3 | 19683 |
| linked/peer/peer/peer | 9 | 12 | 3 | 19683 |
| linked/peer/peer/linked | 6 | 9 | 3 | 19683 |
| linked/peer/linked/peer | 6 | 9 | 3 | 19683 |
| linked/peer/linked/linked | 3 | 6 | 3 | 19683 |
| linked/linked/peer/peer | 6 | 9 | 3 | 19683 |
| linked/linked/peer/linked | 3 | 6 | 3 | 19683 |
| linked/linked/linked/peer | 3 | 6 | 3 | 19683 |
| linked/linked/linked/linked | 0 | 3 | 3 | 19683 |

Every global cycle rank is the local sum plus three.  Every merged boundary
has exactly 27 compatible local source/cap allocations; all 531,441 such
allocations satisfy cap conservation.

## Pentagon

The five binary trees are the five vertices of the four-object Stasheff
pentagon.  Each tree independently constructs a rank-three seam basis from
its own internal splits, and each basis completes the global incidence cycle
space in every geometry branch.

The five edge maps are affine `GL(3,3)` permutations:

| edge | linear matrix | translation per Q | determinant |
|---|---|---|---:|
| P0_(((UV)W)X) -> P1_((U(VW))X) | ((2, 1, 0), (1, 0, 0), (0, 0, 1)) | (0, 0, 0) | 2 |
| P1_((U(VW))X) -> P2_(U((VW)X)) | ((1, 0, 0), (0, 2, 1), (0, 1, 0)) | (0, 0, 0) | 2 |
| P2_(U((VW)X)) -> P3_(U(V(WX))) | ((2, 1, 0), (1, 0, 0), (0, 0, 1)) | (0, 0, 0) | 2 |
| P0_(((UV)W)X) -> P4_((UV)(WX)) | ((1, 0, 0), (0, 2, 1), (0, 1, 0)) | (0, 0, 0) | 2 |
| P4_((UV)(WX)) -> P3_(U(V(WX))) | ((0, 1, 0), (2, 0, 1), (1, 0, 0)) | (0, 0, 0) | 1 |

For all three merged source values and all 27 seam coordinates, the long route

```text
(((UV)W)X) -> ((U(VW))X) -> (U((VW)X)) -> (U(V(WX)))
```

equals the short route

```text
(((UV)W)X) -> ((UV)(WX)) -> (U(V(WX))).
```

The exact pentagon defect is zero.  All five chart triples also obey their
strict cocycle.  Every one of the 26 nontrivial scalar seam Fourier modes is
retained.  The full `F3^2` seam has 729 states and retains all 728 nontrivial
modes.  Four endpoint-kernel decisions remain normalized over 6,561 type
quadruples and 104,976 geometry branches.

The incidence seam sector therefore needs no pentagon phase or new register.
This does **not** prove that a separate quantum comparison 3-cocycle is absent
or selected; it establishes the canonical phase-free incidence solution.
Arbitrary cover nerves and the all-causet geometry functor remain open.

## Tests

| test | status |
|---|---:|
| prior_three_cell_associator_certificate_passes | PASS |
| all_five_binary_parenthesizations_are_present | PASS |
| all_sixteen_peer_linked_geometry_branches_checked | PASS |
| every_four_cell_union_is_connected | PASS |
| all_branches_have_common_19683_label_scalar_boundary | PASS |
| global_cycle_rank_exceeds_local_sum_by_three_everywhere | PASS |
| every_parenthesization_independently_has_rank_three_seam_basis | PASS |
| every_parenthesization_independently_completes_global_archive | PASS |
| all_five_edge_maps_match_actual_incidence_seam_flows | PASS |
| every_merged_boundary_has_twenty_seven_local_allocations | PASS |
| all_531441_boundary_allocations_are_conserved | PASS |
| every_pentagon_edge_is_affine_GL33 | PASS |
| every_pentagon_edge_is_a_27_state_permutation_unitary | PASS |
| long_and_short_pentagon_routes_agree_exactly | PASS |
| all_five_tree_charts_obey_strict_cocycle | PASS |
| all_twenty_six_nontrivial_scalar_Fourier_modes_are_retained | PASS |
| uniform_scalar_seam_vacuum_is_pentagon_invariant | PASS |
| full_F3_squared_archive_retains_all_728_nontrivial_modes | PASS |
| four_endpoint_geometry_decisions_remain_normalized | PASS |
| no_phase_is_required_in_the_incidence_seam_sector | PASS |
| separate_quantum_associator_phase_freedom_is_not_claimed_absent | PASS |
| arbitrary_cover_functoriality_is_not_promoted | PASS |

Reproduction:

```text
python working/support_four_geometry_junction_seam_pentagon_gate.py
```
