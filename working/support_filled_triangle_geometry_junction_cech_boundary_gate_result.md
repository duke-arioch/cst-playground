# Filled-triangle geometry-junction Cech-boundary gate

## Verdict

**THE NONEMPTY TRIPLE OVERLAP FILLS THE TRIANGLE NERVE AND KILLS THE EXTRA NERVE-CYCLE TRIT: THE THREE ORIGINAL PAIRWISE SEAMS NOW RECONSTRUCT THE FULL ARCHIVE, AND ALL GLUING ORDERS CLOSE EXACTLY.**

This is the direct control for the empty-triple triangle cover.  Each pairwise
intersection still has two components, but all three now share one common
triple-overlap vertex.  The cover nerve therefore contains its triangular
2-simplex and has zero first homology.

The exact seam count is

```text
three pairwise reduced-H0 seams + zero H1(filled nerve) = 3 trits.
```

Equivalently, the first two-cell gluing contributes one seam.  Its composite
intersection with the last cell has three—not four—components because the
two pairwise overlaps meet at the triple vertex.  The second gluing therefore
contributes `3-1-1+1=2`, giving `1+2=3` in every parenthesization.

## Direct incidence control

| peer/linked U/V/W | local beta | global beta | pair seams | filled-boundary extra rank | boundary rank | pair coefficients modulo locals |
|---|---:|---:|---:|---:|---:|---|
| peer/peer/peer | 6 | 9 | 3 | 0 | 3 | (2, 2, 2) |
| peer/peer/linked | 4 | 7 | 3 | 0 | 3 | (2, 2, 2) |
| peer/linked/peer | 4 | 7 | 3 | 0 | 3 | (2, 2, 2) |
| peer/linked/linked | 2 | 5 | 3 | 0 | 3 | (2, 2, 2) |
| linked/peer/peer | 4 | 7 | 3 | 0 | 3 | (2, 2, 2) |
| linked/peer/linked | 2 | 5 | 3 | 0 | 3 | (2, 2, 2) |
| linked/linked/peer | 2 | 5 | 3 | 0 | 3 | (2, 2, 2) |
| linked/linked/linked | 0 | 3 | 3 | 0 | 3 | (2, 2, 2) |

Across all eight geometry branches, the global cycle space exceeds the local
sum by exactly three and the three pairwise seam cycles already complete it.
The path lift that represented the extra triangle-nerve cycle in the
empty-triple control remains a closed edge flow, but it adds zero quotient
rank: it is a linear combination of the pairwise seams modulo local cycles.
This is the incidence realization of the simplicial identity that the
oriented edge loop is the boundary of the filled 2-simplex.

## Allocation and associativity control

There are 27 conserved global boundary labels.  Every one has exactly 27
compatible triples of local boundary labels, for 729 checked allocation rows.
The three original pairwise reads now take all 27 values with one preimage
each.  No fourth coordinate remains.

The three iterated-gluing charts are

```text
(UV)W : U1 ; W2 W3
U(VW) : V2 ; U1 U3
(WU)V : W3 ; V1 V2
```

Each is a bijection on every boundary fiber.  All six directed transitions
are affine `GL(3,3)` maps and every three-chart cocycle closes.

| source chart | target chart | linear rank | formula failures |
|---|---|---:|---:|
| (UV)W | U(VW) | 3 | 0 |
| (UV)W | (WU)V | 3 | 0 |
| U(VW) | (UV)W | 3 | 0 |
| U(VW) | (WU)V | 3 | 0 |
| (WU)V | (UV)W | 3 | 0 |
| (WU)V | U(VW) | 3 | 0 |

## Consequence

The empty and filled triangles behave differently for a structural reason:

```text
empty triple intersection:  3 pair seams + 1 nerve H1 seam = 4
filled triple intersection: 3 pair seams + 0 nerve H1 seam = 3
```

The triple overlap removes exactly one scalar trit, reducing the seam archive
from 81 states to 27.  For `F3^2`, it removes two independent trits, reducing
6561 states to 729.  This is not deletion by dynamics; it is the correct
descent quotient for a cover whose 2-simplex fills the apparent loop.

Together with the empty-triangle result, this supports the derived Cech/chain
ledger as the right bookkeeping object.  It is not yet a theorem for arbitrary
nerves, higher intersections, quantum comparison phases, or physical gauge
flatness.

## Tests

| test | status |
|---|---:|
| prior_empty_triple_triangle_nerve_certificate_passes | PASS |
| prior_all_rank_seam_functor_certificate_passes | PASS |
| three_pairwise_intersections_have_two_components_each | PASS |
| one_nonempty_triple_intersection_fills_the_nerve | PASS |
| filled_nerve_has_zero_H1 | PASS |
| iterated_Mayer_Vietoris_predicts_three_scalar_seams | PASS |
| all_eight_geometry_unions_are_connected | PASS |
| all_eight_geometry_unions_have_full_incidence_rank_nine | PASS |
| all_eight_boundary_images_have_dimension_three | PASS |
| global_minus_local_cycle_dimension_is_three_everywhere | PASS |
| three_pairwise_seams_complete_every_global_cycle_space | PASS |
| apparent_triangle_boundary_is_closed_everywhere | PASS |
| filled_triangle_boundary_adds_no_quotient_rank | PASS |
| filled_triangle_boundary_is_pairwise_dependent_mod_local_cycles | PASS |
| there_are_exactly_27_global_boundary_labels | PASS |
| every_global_boundary_has_exactly_27_local_allocations | PASS |
| allocation_census_contains_exactly_729_rows | PASS |
| three_original_pairwise_reads_are_now_bijective | PASS |
| all_three_iterated_gluing_charts_are_bijective | PASS |
| all_chart_transitions_are_GL3_on_zero_fiber | PASS |
| all_three_parenthesizations_obey_strict_chart_cocycle | PASS |
| triple_overlap_removes_exactly_one_scalar_trit_vs_empty_control | PASS |
| triple_overlap_removes_exactly_two_F3_trits_for_full_decoration | PASS |
| endpoint_geometry_weights_remain_exactly_normalized | PASS |
| no_new_phase_or_register_is_required | PASS |
| arbitrary_higher_Cech_descent_is_not_claimed | PASS |

Reproduction:

```text
python working/support_filled_triangle_geometry_junction_cech_boundary_gate.py
```
