# One-event newborn-branch amplitude classification

## Verdict

**THE KINEMATICS DOES NOT SELECT A NONTRIVIAL BRANCH AMPLITUDE.  STRICT
NATURAL PREPARATION IS VACUUM-ONLY; NONTRIVIAL AMPLITUDES ARE STATE DATA.**

For a state-independent preparation from `E3` alone, exact recovery confines
the output to the chart fiber `J(x,t)`.  Strict `S3` covariance requires that
fiber to transform over `g x`.  This holds only for `t=0`; every nonzero branch
participates in the skew provenance action.  Thus the only strict natural law
is the dead zero-branch law.

Nontrivial birth uses the already-certified joint skew-product input
`E_m x F3`.  Its branch-complete unitary is covariant, but covariance does not
prepare a state on the `F3` factor.

## Refoliation

If fresh local branch preparation is additionally assumed, write the three
stage vectors as `alpha_3,alpha_4,alpha_5`.  Swapping two spacelike births
requires

```text
alpha_m(i) alpha_n(j) = alpha_m(j) alpha_n(i)
```

for every `i,j`.  Hence all nonzero stage vectors are projectively collinear.
Refoliation selects one shared ray

```text
[alpha] in CP2,
```

not a point in `CP2`.  The collinear control has zero defect on every branch;
the noncollinear control has maximum amplitude defect
`3`.

Fresh independence is not a Bell-causality theorem.  The births share a past,
so any symmetric correlated amplitude on three trits also refoliates.  The
space is

```text
Sym^3(C^3), dimension 10 (projective dimension 9).
```

Both product and correlated controls leave a disjoint spectator untouched.

## Reflection and Haar

Charge conjugation exchanges branches `1,2`.  Pure reflection eigenstates
form a two-dimensional even space `[a:b:b]` plus the odd ray `[0:1:-1]`.
At the probability level this gives exactly

```text
(r,(1-r)/2,(1-r)/2),  0<=r<=1.
```

The Haar point `r=1/3` is not selected by covariance, refoliation, Bell
locality, or reflection.  It remains the conditional maximum-entropy/counting
state already identified in the cosmological-state arm.

The CSG weight for the common geometric precursor multiplies all conditional
decoration branches equally and therefore cannot select `[alpha]`.

## Gates

| test | status |
|---|---|
| input_one_event_tower_and_prior_state_classification_pass | PASS |
| strict_covariant_exact_recovery_preparation_from_E_alone_is_vacuum_only | PASS |
| nontrivial_branch_creation_requires_the_provenance_resolved_joint_input | PASS |
| fresh_product_refoliation_is_equivalent_to_one_shared_projective_ray | PASS |
| noncollinear_stage_rays_fail_refoliation_with_an_order_one_control | PASS |
| normalized_common_ray_gives_a_normalized_three_birth_isometry | PASS |
| fresh_refoliating_amplitudes_retain_a_CP2_of_state_freedom | PASS |
| shared_past_correlated_refoliating_states_span_Sym3_C3 | PASS |
| register_aware_Bell_locality_does_not_force_fresh_independence | PASS |
| isotropy_covariance_leaves_multiple_joint_state_orbits | PASS |
| reflection_reduces_but_does_not_select_the_Haar_branch_state | PASS |
| geometry_CSG_scalar_cannot_select_conditional_decoration_amplitudes | PASS |
| amplitude_freedom_is_classified_as_state_data_not_a_derived_growth_law | PASS |
