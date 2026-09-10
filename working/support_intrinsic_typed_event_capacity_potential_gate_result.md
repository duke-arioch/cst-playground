# Intrinsic typed-event capacity-potential gate

## Verdict

**QUALIFIED PASS WITH AN INTRINSIC TYPED-EVENT NORMAL FORM AND A COUPLING NONSELECTION THEOREM: TRANSPORT, CYCLE CREATION, PUBLICATION, SEAM COMPLETION, AND COMMON-FUTURE JOIN ARE DISTINGUISHED BY RELABELING-INVARIANT CAUSAL/READ/WRITE/HOMOLOGY SIGNATURES, AND A CLOSURE-COPY EVENT IS THEIR COMPOSITE RATHER THAN A NEW SPECIES. THE F3^2 ALGEBRA FIXES EXACT CAPACITY MAGNITUDES AND SIGNED MOBIUS INTERACTIONS: ZERO ON FULL PRODUCTS, -LOG2(3) FOR THE CORRELATED 3x5 SUPPORT, -(3-LOG2(7)) FOR THE FIXED-CARDINALITY TRIPLE, AND +LOG2(9) FOR THE MAYER-VIETORIS SEAM. BUT THE SAME LOG2(9) OCCURS AS HIDDEN CYCLE CAPACITY, PUBLIC ACCESS, AND SEAM CAPACITY, WHILE MULTIPLE INEQUIVALENT POSITIVE COUPLING COVECTORS SURVIVE. THE DECORATED CST THEREFORE DERIVES A VECTOR OF OPERATIONAL TYPE FEATURES, NOT THE SCALAR MAP FROM THOSE FEATURES TO GEOMETRY.**

## Events carry composable operational features

The intrinsic type signature uses only causal append status, cycle-rank
change, public-record writing, seam completion, and common-future read arity.
Transport, cycle closure, publication, seam join, and common-future join have
five distinct signatures. Their matrix has rank `5`. A
closure-copy operation is exactly the componentwise composite

```text
cycle closure + publication = (1, 1, 1, 0, 1).
```

This is a type system rather than a list of mutually exclusive particles: one
event may perform several operations.

## The capacity ledger is vector-valued

For `G=F3^2`, a unit graph-cycle jump creates nine hidden holonomy values,
worth `log2(9)=3.169925001442` bits. Publishing that holonomy writes a nine-state
public pointer but adds zero physical state-space capacity, because the only
joint pairs are `(h,R)=(h,h)`. The conserved two-region seam also has nine
states and contributes `log2(9)` relative-allocation bits. A one-parent tree
transport has zero gauge-invariant cycle increment.

Thus scalar magnitude alone collapses three different meanings:

```text
hidden cycle capacity = public access capacity = seam capacity = log2(9),
```

while their causal/read/write signatures remain different.

## Exact signed interaction ledger

Once Hartley capacity is conditionally chosen, Möbius inversion gives:

| context | interaction bits | delta times interaction |
|---|---:|---:|
| full_C3_tensor_C5_product | 0.000000000000 | 0.000000000000 |
| correlated_C3_C5_support | -1.584962500721 | -0.132080208393 |
| D67_three_way_fixed_cardinality_constraint | -0.192645077942 | -0.016053756495 |
| F3_squared_Mayer_Vietoris_seam_surplus | 3.169925001442 | 0.264160416787 |

Full products have no interaction. Constraints that remove joint
possibilities give negative terms; a Mayer--Vietoris seam that supplies global
possibilities absent from the local tensor description gives a positive term.
At `delta=1/12`, every displayed value lies within the D68 positive synergy
window `[-2/3,1/3]`.

## Why the geometry law is not yet derived

The algebra supplies a feature vector. Geometry requires a covector mapping
cycle, public-access, seam, and interaction coordinates to an append
propensity. The following inequivalent positive witnesses all survive:

| law | coupling covector | event responses |
|---|---|---|
| cycle_only | (0.083333, 0.0, 0.0) | transport=0.500000, closure_without_publication=0.583333, publication_of_existing_holonomy=0.500000, closure_and_publication=0.583333, seam_join=0.500000 |
| public_only | (0.0, 0.083333, 0.0) | transport=0.500000, closure_without_publication=0.500000, publication_of_existing_holonomy=0.583333, closure_and_publication=0.583333, seam_join=0.500000 |
| seam_only | (0.0, 0.0, 0.083333) | transport=0.500000, closure_without_publication=0.500000, publication_of_existing_holonomy=0.500000, closure_and_publication=0.500000, seam_join=0.583333 |
| balanced | (0.055556, 0.055556, 0.055556) | transport=0.500000, closure_without_publication=0.555556, publication_of_existing_holonomy=0.555556, closure_and_publication=0.611111, seam_join=0.555556 |
| opposite_public | (0.083333, -0.083333, 0.041667) | transport=0.500000, closure_without_publication=0.583333, publication_of_existing_holonomy=0.416667, closure_and_publication=0.500000, seam_join=0.541667 |

Moreover, the certified C51 publication process has a nonzero public type
feature while leaving prior geometry unchanged, and the C35 seam completion
has a nonzero seam feature while preserving endpoint probabilities. These are
explicit zero-coupling realizations, not evidence for a universal response.

## Classification

D69 derives the intrinsic vector-valued type normal form, its exact capacity
and signed interaction ledger, and the nonselection of a geometry covector.
C69 conditionally identifies geometry interaction with `delta` times the
Hartley/seam Möbius coefficient. The relative signs and ratios would then be
fixed by conserved structure, but adopting that coupling and its overall
scale remains new law data.

## Tests

| test | status |
|---|---:|
| all_upstream_role_and_interaction_certificates_pass | PASS |
| one_parent_transport_has_zero_cycle_rank_jump | PASS |
| two_parent_diamond_closure_has_unit_cycle_rank_jump | PASS |
| graph_role_signatures_are_relabeling_invariant | PASS |
| F3_squared_cycle_closure_creates_nine_hidden_holonomy_values | PASS |
| publication_has_nine_public_outcomes_but_no_new_physical_copy_capacity | PASS |
| every_geometry_pair_has_the_same_F3_squared_seam_factor_nine | PASS |
| primitive_causal_read_write_signatures_are_distinct | PASS |
| typed_signature_matrix_has_five_independent_operational_directions | PASS |
| closure_copy_is_a_composite_signature_not_a_new_primitive_species | PASS |
| one_scalar_capacity_collapses_three_intrinsically_different_roles | PASS |
| Hartley_Mobius_index_vanishes_on_the_full_product | PASS |
| correlated_support_has_exact_negative_log2_three_interaction | PASS |
| fixed_cardinality_triple_has_exact_negative_kappa_interaction | PASS |
| conserved_Mayer_Vietoris_seam_has_exact_positive_log2_nine_surplus | PASS |
| conditional_delta_times_Hartley_interactions_fit_the_D68_positive_window | PASS |
| several_inequivalent_typed_coupling_covectors_are_positive | PASS |
| existing_publication_and_seam_constructions_do_not_force_immediate_geometry_response | PASS |
| incidence_and_record_algebras_determine_features_not_the_geometry_covector | PASS |

## Reproduction

```text
python working/support_intrinsic_typed_event_capacity_potential_gate.py
```
