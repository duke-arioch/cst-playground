# Endpoint-kernel realization on the provenance tower

## Verdict

**THE SYMMETRIC ENDPOINT TYPE IS CHART-SAFE AND ADMITS AN EXACT INCIDENCE-EDGE REFINEMENT ON THE PEER CYLINDER, BUT THE EXISTING A3->A6 PROVENANCE TOWER DOES NOT REALIZE THE NORMALIZED BACKREACTION LAW. THE TOWER OMITS POSITIVE LINKED-CAP OUTCOMES THAT CHANGE HASSE SUPPORT AND CYCLE RANK. LEAVING THE CYLINDER SUBNORMALIZED PRESERVES REFOLIATION; RENORMALIZING IT BREAKS DGC AT THE THIRD PEER FOR EVERY NONCONSTANT EQUALITY/DIFFERENCE KERNEL. THE NEXT OBJECT MUST BE A GEOMETRY-INDEXED PROVENANCE FUNCTOR CLOSED UNDER BOTH LINKED AND UNLINKED BIRTHS.**

## What passes

The named newborn trit is a legitimate local provenance read on every
certified `A_m -> A_(m+1)` chart.  Across `7614` anchor comparisons,
the target reconstruction, newborn-type transport and interchanger cocycle
have zero failures.  The tensor splitting is nonsplit, but the named target
coordinate itself is chart invariant.

On a peer-cap birth, the candidate incidence refinement

```text
t=g0+g1+g2 mod 3
```

has exactly nine edge triples for every `t`, is covariant under all interior
permutations, and commutes across all `19683`
three-birth edge refinements.  Marginalizing the triples recovers the endpoint
cylinder exactly.

The raw no-link cylinder has weight

```text
product_i mu(t_i) product_(i<j) [1-p(t_i,t_j)],
```

and therefore refoliates in all six orders.  The final `E6` provenance state
also agrees exactly.

## What fails

The raw cylinder has total probability only
`109/576`;
the omitted linked geometries carry probability
`467/576`.  They
cannot be represented by the same fixed duplicate-cap Hasse graph.  Two peer
caps have six Hasse edges and cycle rank two; if the later cap selects the
earlier cap, the new covers collapse to one cap-to-cap edge and the cycle rank
is zero.

Conditioning on remaining inside the peer tower normalizes each birth but
breaks refoliation.  For two previous types the allowed next-birth masses are

```text
equal pair:     19/48
different pair: 5/16.
```

The first witness has named types `(0, 0, 1)` and normalized
path weights from `3/133` to
`1/35`, with exact residual
`4/665`.  In the equality/difference family the
mass difference is `(q_same-q_different)^2/3`; it vanishes only for the
constant-kernel transitive-percolation control, which has zero defect.

## Fourier interpretation

The conditional Fourier bridge supplies the unconditioned Haar provenance
prior.  After observing that a type-zero predecessor remains unlinked, Bayes'
rule gives posterior

```text
('1/7', '3/7', '3/7'),
```

which is non-Haar.  This is legitimate state/geometry correlation, not a
failure of the Fourier theorem.  Summing linked and peer outcomes restores the
Haar prior; discarding the linked branch is what creates the normalization
problem.

## Consequence

The abstract symmetric endpoint-kernel theorem survives.  What fails is the
attempt to install it on a carrier family that contains only one of its
positive geometry outcomes.  The necessary successor is a provenance functor
fibered over causal geometry: linked and peer births need their own archive
fibers, plus comparison/interchanger maps on common completed boundaries.
Scalar renormalization of the peer tower is ruled out.

## Tests

| test | status |
|---|---:|
| input_endpoint_kernel_and_provenance_tower_certificates_pass | PASS |
| newborn_provenance_type_is_invariant_under_every_anchor_interchanger | PASS |
| anchor_interchangers_reconstruct_one_target_and_satisfy_the_cocycle | PASS |
| three_edge_flux_fibers_have_nine_outcomes_per_provenance_type | PASS |
| edge_refinement_is_interior_permutation_covariant | PASS |
| disjoint_incidence_edge_updates_commute_in_all_orders | PASS |
| marginalizing_edge_refinements_recovers_the_endpoint_cylinder | PASS |
| unnormalized_peer_cylinder_and_provenance_archive_refoliate | PASS |
| nonconstant_kernel_assigns_positive_weight_outside_the_fixed_peer_tower | PASS |
| linked_outcomes_change_Hasse_support_and_cycle_rank | PASS |
| conditioning_the_fixed_tower_breaks_third_peer_DGC | PASS |
| constant_kernel_control_removes_the_conditioned_DGC_defect | PASS |
| Haar_Fourier_prior_becomes_non_Haar_only_after_geometry_conditioning | PASS |
| fixed_tower_does_not_realize_a_normalized_nontrivial_endpoint_kernel | PASS |
| required_successor_is_a_geometry_indexed_provenance_functor_not_a_scalar_renormalization | PASS |
| coherent_quantum_backreaction_and_continuum_behavior_remain_open | PASS |

## Reproduction

```text
python working/support_endpoint_kernel_provenance_tower_realization_gate.py
```
