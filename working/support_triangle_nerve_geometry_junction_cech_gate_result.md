# Triangle-nerve geometry-junction Cech gate

## Verdict

**ORIGINAL PAIRWISE SEAMS ARE INSUFFICIENT BY ONE TRIT ON A TRIANGLE NERVE; THE MISSING NERVE-CYCLE COORDINATE IS DERIVED FROM THE LOCAL BOUNDARY ALLOCATION LEDGER, AND RECOMPUTED COMPOSITE INTERSECTIONS RESTORE EXACT ASSOCIATIVE COMPOSITION.**

This is the first geometry cover outside the all-`n` common-interface theorem.
The three connected cells have disjoint two-vertex pairwise interfaces and no
triple intersection.  Their nerve is a triangle.

The exact scalar seam count is

```text
three pairwise reduced-H0 seams + one H1(nerve) cycle = 3 + 1 = 4 trits.
```

Equivalently, glue any pair first.  That step contributes one seam.  The
intersection of the resulting composite with the third cell has four
components, so the second step contributes `4 - 1 - 1 + 1 = 3` seams.  Every
parenthesization therefore gives `1 + 3 = 4`.

## Direct incidence certificate

| peer/linked branch U/V/W | local beta | global beta | pair seams | pair + nerve | boundary rank |
|---|---:|---:|---:|---:|---:|
| peer/peer/peer | 9 | 13 | 3 | 4 | 5 |
| peer/peer/linked | 6 | 10 | 3 | 4 | 5 |
| peer/linked/peer | 6 | 10 | 3 | 4 | 5 |
| peer/linked/linked | 3 | 7 | 3 | 4 | 5 |
| linked/peer/peer | 6 | 10 | 3 | 4 | 5 |
| linked/peer/linked | 3 | 7 | 3 | 4 | 5 |
| linked/linked/peer | 3 | 7 | 3 | 4 | 5 |
| linked/linked/linked | 0 | 4 | 3 | 4 | 5 |

For all eight branches, the global cycle space exceeds the embedded local
cycle spaces by four dimensions.  Three explicit cycles cross the three
pairwise interfaces.  A fourth explicit closed flow traverses the cell cover
as `U -> W -> V -> U`; it lies outside the local-plus-pairwise span and
completes the global cycle space exactly.

## Boundary-allocation census

There are `3^5 = 243` conserved global boundary labels.  Every one has exactly
`3^4 = 81` compatible triples of local boundary ledgers, for `3^9 = 19683`
checked rows.  Reading only the three original pairwise seam coordinates
produces 27 values, each with exactly three preimages.  Adding one coordinate
for nerve circulation makes the read bijective.

The displayed fourth coordinate (`U2`) is not physically privileged.  It is
one chart on the one-dimensional quotient missed by the pairwise reads.  The
coordinate-free statement is the nonzero `H1` of the cover nerve.

Each iterated gluing supplies a natural complete chart:

```text
(UV)W : U0 ; W1 W2 W3
U(VW) : V3 ; U0 U1 U2
(WU)V : W1 ; V0 V3 V4
```

All three are bijections on every boundary fiber.  Their six directed
transitions are affine `GL(4,3)` maps, and all chart triples obey the strict
cocycle.

| source chart | target chart | linear rank | formula failures |
|---|---|---:|---:|
| (UV)W | U(VW) | 4 | 0 |
| (UV)W | (WU)V | 4 | 0 |
| U(VW) | (UV)W | 4 | 0 |
| U(VW) | (WU)V | 4 | 0 |
| (WU)V | (UV)W | 4 | 0 |
| (WU)V | U(VW) | 4 | 0 |

## Consequence

The rule “retain one seam for each original disconnected pairwise overlap” is
false on this cover.  At scalar `F3` level it is short by a factor of three:
27 states versus 81.  For the project's `F3^2` decoration it is short by a
factor of nine: 729 states versus 6561.

No new primitive datum is required.  The missing coordinate is already a
linear function of the local boundary-allocation archive.  What must change is
the bookkeeping rule: either recompute the full composite intersection after
each gluing, or retain an equivalent derived Cech/chain ledger including nerve
cycles.  Keeping only the original pairwise seams discards physical archive
sectors.

This establishes exact associative composition for this minimal non-star
cover.  It does not yet classify arbitrary nerves or possible higher Cech
obstructions.

## Tests

| test | status |
|---|---:|
| prior_all_n_common_interface_certificate_passes | PASS |
| prior_all_rank_seam_functor_certificate_passes | PASS |
| cover_nerve_is_one_triangle | PASS |
| three_pairwise_overlaps_each_have_reduced_H0_rank_one | PASS |
| iterated_Mayer_Vietoris_predicts_four_scalar_seams | PASS |
| all_eight_geometry_unions_are_connected | PASS |
| all_eight_geometry_unions_have_full_incidence_rank_eleven | PASS |
| all_eight_boundary_images_have_dimension_five | PASS |
| global_minus_local_cycle_dimension_is_four_everywhere | PASS |
| three_pairwise_seam_cycles_are_independent_mod_local_cycles | PASS |
| pairwise_seams_leave_exactly_one_missing_cycle | PASS |
| explicit_nerve_cycle_is_closed_in_every_geometry_branch | PASS |
| explicit_nerve_cycle_completes_every_global_cycle_space | PASS |
| there_are_exactly_243_global_boundary_labels | PASS |
| every_global_boundary_has_exactly_81_local_allocations | PASS |
| allocation_census_contains_exactly_19683_rows | PASS |
| original_pairwise_reads_have_only_27_values | PASS |
| every_pairwise_read_value_has_exactly_three_preimages | PASS |
| one_extra_nerve_coordinate_reconstructs_all_81_allocations | PASS |
| all_three_iterated_gluing_charts_are_bijective | PASS |
| all_chart_transitions_are_GL4_on_zero_fiber | PASS |
| all_three_parenthesizations_obey_strict_chart_cocycle | PASS |
| scalar_pairwise_archive_is_short_by_exact_factor_three | PASS |
| full_F3_squared_pairwise_archive_is_short_by_exact_factor_nine | PASS |
| endpoint_geometry_weights_remain_exactly_normalized | PASS |
| nerve_coordinate_is_derived_from_existing_local_boundary_allocations | PASS |
| common_interface_theorem_is_not_overextended_to_this_cover | PASS |

Reproduction:

```text
python working/support_triangle_nerve_geometry_junction_cech_gate.py
```
