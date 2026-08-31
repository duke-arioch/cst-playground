# Geometry-fibered incidence/provenance junction gate

## Verdict

**THE MINIMAL GEOMETRY-INDEXED PROVENANCE JUNCTION EXISTS. PEER AND LINKED BULKS WITH ONE COMMON COMPLETED BOUNDARY CARRY DIFFERENT INCIDENCE FIBERS—AN F3^3 CYCLE TORSOR VERSUS A SINGLE FILLING—BUT CANONICAL UNIFORM-FIBER COISOMETRIES MAP BOTH TO THE SAME A4 BOUNDARY. THE SYMMETRIC ENDPOINT KERNEL THEN GIVES AN EXACT NORMALIZED DIRECT-SUM BIRTH, RESTORING THE LINKED BRANCH OMITTED BY THE PEER RESTRICTION AT ONE DECISION. A COMPLETE TWO-OUTCOME CAP ROTATION COMPARES THE GEOMETRIES COHERENTLY WHILE RETAINING ALL 26 NONTRIVIAL PEER CYCLE MODES, WITH NO POSTSELECTION. THIS IS A FINITE CONDITIONAL JUNCTION, NOT YET AN ALL-CAUSET INCIDENCE-PROVENANCE FUNCTOR.**

## The smallest common-boundary pair

Both bulks have boundary sources `0,1,2` and common future cap `z`.  Their
internal events are `x,y`.

```text
peer:    0,1,2 -> x || y -> z
linked:  0,1,2 -> x -> y -> z
```

They induce the same boundary order but have different Hasse graphs.  Put an
oriented `F3` label on every Hasse edge and impose zero divergence at `x,y`.
The surviving boundary divergence lies in `A4` and has 27 values in both
geometries.

For each boundary value:

```text
peer fillings:  27 = |F3^3|,
linked fillings: 1.
```

The peer fiber is an exact cycle torsor; the linked fiber is trivial.  For the
full `F3^2` archive these become 729 boundary labels and 729 peer fillings per
boundary.

## Canonical boundary comparison

For geometry `G`, let `V_G|q>` be the normalized uniform sum over the flow
fiber above boundary `q`, and `Q_G=V_G^dagger`.  Both satisfy

```text
V_G^dagger V_G=I_boundary.
```

Cycle translations act transitively on every peer fiber, so their invariant
line is uniquely the uniform filling.  The other 26 scalar-character cycle
modes form an exact unitary Fourier basis and remain archived.  The comparison
`V_link Q_peer` therefore matches only the common invariant boundary sector;
it does not erase the peer's nontrivial cycle information.

## Restored endpoint-kernel normalization

For endpoint types `a,b`, define

```text
J_ab|q> = sqrt(1-p(a,b)) V_peer|q,a,b>
           direct-sum sqrt(p(a,b)) V_link|q,a,b>.
```

This is an isometry for every type pair:

| endpoint types | peer weight | linked weight |
|---|---:|---:|
| `(0, 0)` | `1/4` | `3/4` |
| `(0, 1)` | `3/4` | `1/4` |
| `(0, 2)` | `3/4` | `1/4` |
| `(1, 0)` | `3/4` | `1/4` |
| `(1, 1)` | `1/4` | `3/4` |
| `(1, 2)` | `3/4` | `1/4` |
| `(2, 0)` | `3/4` | `1/4` |
| `(2, 1)` | `3/4` | `1/4` |
| `(2, 2)` | `1/4` | `3/4` |

The linked summand restores exactly the omitted branch at this one endpoint
decision.  Geometry remains type-sensitive.  Composition has not yet shown
that three overlapping decisions reconstruct the earlier full `467/576`
missing-cylinder mass.

## Complete coherent cap

On the uniform peer/link code subspace, the two completed outcomes are

```text
B0=sqrt(q) P0 + exp(i phi)sqrt(p) L,
B1=sqrt(p) P0 - exp(i phi)sqrt(q) L.
```

Together with the 26 peer cycle modes this is a complete unitary basis, not a
selected-outcome contraction.  The maximum unitarity and total-probability
residuals are `2.220e-16`
and `4.441e-16`.  Coherent inputs
produce a nonzero geometry cross term.  The phase `phi` remains comparison
data; the diagonal endpoint law does not select it.

## Scope

This closes the smallest support problem and gives a concrete finite quantum
junction from conserved flow to alternative causal interiors.  It does not
yet give the all-causet functor.  The internal Gauss constraint, counting
metric, endpoint-type identification, kernel values and cap phase remain
declared inputs.

The next decisive test is composition: glue two such junctions along an
overlapping boundary and check whether their coisometries satisfy one
associativity/pseudonaturality square without adding another interface record.

## Tests

| test | status |
|---|---:|
| input_endpoint_and_support_closure_certificates_pass | PASS |
| peer_and_linked_bulk_orders_have_one_common_boundary_order | PASS |
| internal_Gauss_constraint_maps_both_geometries_onto_A4 | PASS |
| peer_geometry_has_an_F3_cubed_cycle_torsor_over_each_boundary | PASS |
| linked_geometry_has_one_filling_over_each_boundary | PASS |
| explicit_peer_and_linked_flow_parameterizations_are_exact | PASS |
| uniform_fiber_maps_are_boundary_isometries_and_coisometries | PASS |
| cycle_translation_invariance_uniquely_selects_the_peer_uniform_evaluation_line | PASS |
| cycle_Fourier_basis_is_unitary_and_retains_all_nontrivial_modes | PASS |
| linked_plus_peer_direct_sum_restores_exact_single_decision_normalization | PASS |
| geometry_probability_remains_nontrivially_type_sensitive | PASS |
| complete_two_outcome_cap_rotation_is_unitary_without_postselection | PASS |
| coherent_cap_can_display_a_nonzero_gauge_invariant_geometry_cross_term | PASS |
| disjoint_junctions_refoliate_and_Bell_spectators_cancel | PASS |
| full_F3_squared_incidence_archive_is_the_tensor_square_of_the_scalar_certificate | PASS |
| Gauss_constraint_counting_metric_endpoint_types_and_cap_phase_remain_declared_bridge_data | PASS |
| construction_is_a_smallest_completed_region_junction_not_an_all_causet_functor | PASS |
| continuum_quantum_gravity_is_not_claimed | PASS |

## Reproduction

```text
python working/support_geometry_fibered_incidence_provenance_junction_gate.py
```
