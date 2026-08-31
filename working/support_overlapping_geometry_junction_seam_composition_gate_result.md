# Overlapping geometry-junction seam-composition gate

## Verdict

**NO-SEAM FULL-ARCHIVE COMPOSITION FAILS BY AN EXACT FACTOR 3 PER F3 CHARACTER; RETAINING THE MAYER-VIETORIS BOUNDARY-ALLOCATION SEAM IS NECESSARY AND SUFFICIENT, WITH NO NEW PRIMITIVE REGISTER.**

Two C34 cells were glued along a disconnected two-event overlap: their shared
source and cap, with no shared edge.  The exact cover count is

```text
s = c(U intersection V) - c(U) - c(V) + c(U union V)
  = 2 - 1 - 1 + 1 = 1.
```

The direct incidence calculation agrees for all four peer/linked geometry
branches:

| geometry | local beta sum | global beta | seam beta | local fiber | global fiber |
|---|---:|---:|---:|---:|---:|
| peer/peer | 6 | 7 | 1 | 729 | 2187 |
| peer/linked | 3 | 4 | 1 | 27 | 81 |
| linked/peer | 3 | 4 | 1 | 27 | 81 |
| linked/linked | 0 | 1 | 1 | 1 | 3 |

Every glued geometry has the same 243-element scalar boundary image.  Yet the
tensor product at one fixed local source/cap allocation is smaller than the
global fiber by exactly three.  An explicit global zero-boundary flow outside
the embedded local cycle span was found in each branch.  Its three translates
are the missing seam cosets.

An independent boundary census identifies those cosets concretely.  Every
merged global boundary label has exactly three compatible pairs of local
boundary labels, distinguished by the relative source/cap flow allocation
`sigma in F3`.  Retaining that allocation is necessary and sufficient at the
scalar-character level.  It is not a new primitive physical register: it is
data already present before the two local boundary ledgers are merged.

For the project's full `F3^2` decoration, the statement tensors: the seam is
two trits, a nine-state register.  Omitting it loses eight nontrivial seam
Fourier modes and gives vacuum overlap squared `1/9` rather than one.

## What passes and what fails

The **full archive** does not compose without the seam: it cannot be an
isomorphism or a pseudonatural reconstruction because its fiber dimension is
wrong.  Boundary-only evaluation can conceal this failure—both sides may
still collapse to the same boundary ket.  This explains why a cap-only check
would have produced a false positive.

With the derived allocation seam retained, local cycle coordinates plus
`sigma` have exactly the global dimension in every geometry branch.  The seam
is branch independent, so its normalized uniform ket does not alter the two
endpoint-kernel probabilities or Bell-spectator cancellation.  This is not a
new adjustable physical label: it is the relative boundary-flow coordinate
that must not be discarded if the existing global conserved-flow ledger is to
be recoverable from the cover.

The result cross-validates the earlier D38 Mayer--Vietoris theorem from the
new geometry-fibered side.  It closes the two-cell composition square, but it
does not yet prove the three-cell associator, four-cell pentagon, or an
all-causet functor.

## Tests

| test | status |
|---|---:|
| prior_C34_one_junction_certificate_passes | PASS |
| prior_D38_Mayer_Vietoris_certificate_passes | PASS |
| overlap_has_two_components_while_cells_and_union_are_connected | PASS |
| Mayer_Vietoris_predicts_one_scalar_seam_trit | PASS |
| all_geometry_pairs_have_common_243_label_boundary_image | PASS |
| peer_peer_global_cycle_dimension_is_seven | PASS |
| mixed_global_cycle_dimensions_are_four | PASS |
| linked_linked_global_cycle_dimension_is_one | PASS |
| embedded_local_cycles_are_independent | PASS |
| global_minus_local_cycle_dimension_is_one_everywhere | PASS |
| no_seam_archive_is_short_by_exact_factor_three | PASS |
| one_scalar_seam_register_completes_every_fiber | PASS |
| no_seam_vacuum_overlap_squared_is_one_third | PASS |
| seam_Fourier_archive_has_two_nontrivial_scalar_modes | PASS |
| full_F3_squared_decoration_requires_nine_state_seam | PASS |
| full_F3_squared_no_seam_overlap_squared_is_one_ninth | PASS |
| endpoint_geometry_probabilities_remain_normalized | PASS |
| seam_is_geometry_branch_independent | PASS |
| named_seam_complement_exists_for_every_geometry_pair | PASS |
| every_merged_boundary_has_exactly_three_local_allocations | PASS |
| allocation_coordinate_takes_all_three_F3_values | PASS |
| retaining_local_boundary_allocation_supplies_the_seam_without_new_primitive_data | PASS |
| full_archive_pseudonaturality_fails_without_seam | PASS |
| full_archive_pseudonaturality_is_dimensionally_restored_with_seam | PASS |
| boundary_only_evaluation_can_hide_the_archive_deficit | PASS |

Reproduction:

```text
python working/support_overlapping_geometry_junction_seam_composition_gate.py
```
