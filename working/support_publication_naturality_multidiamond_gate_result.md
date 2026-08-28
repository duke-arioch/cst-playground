# Publication naturality and multi-diamond gate

## Verdict

**PASS.**  The publication map is
a natural transformation for the tested completed-carrier operations:

```text
unrelated growth then publish  =  publish then unrelated growth
certified cap then publish     =  publish then certified cap
```

The equalities hold branch by branch for `P_plus` and `P_perp`, not merely
after forgetting the outcome.  Cap conditioning and all 24 permutations of
the four-sector history factor (hence its certified refoliations) preserve the
same square.

Once published, one common durable record can feed the constant-total CSG
response through every core/full history at depths two, three, and four.  All
record-resolved probability cylinders, amplitude cylinders, record-marginal
cylinders, and two-component record amplitude vectors sew.

## Exact naturality checks

| CSG family | unrelated geometry outcomes | growth isometry residual | publication/growth residual |
|---|---:|---:|---:|
| percolation_0.2 | 17 | 3.331e-16 | 0.000e+00 |
| percolation_0.7 | 17 | 2.220e-16 | 0.000e+00 |
| percolation_1.4 | 17 | 0.000e+00 | 0.000e+00 |
| generic_positive | 17 | 2.220e-16 | 0.000e+00 |

The worst cap/publication residual is `0.000e+00`;
the worst conditioned density residual is `5.551e-17`;
the refoliation residual is `0.000e+00`.

These identities are structurally explained by the existing factorization

```text
unrelated growth = V_shape tensor I3,
certified cap     = <Omega_history| tensor I3.
```

Publication acts only on the `I3` factor.  The numerical tests confirm that
the implemented finite maps realize the analytical identity.

## Causal-read controls

| family | correct unread TV | incorrect premature-read TV |
|---|---:|---:|
| percolation_0.2 | 0.000e+00 | 0.005556 |
| percolation_0.7 | 0.000e+00 | 0.083778 |
| percolation_1.4 | 0.000e+00 | 0.141782 |
| generic_positive | 0.000e+00 | 0.025075 |

A birth outside the future of the publication is exactly record blind.  If
the same feedback kernel is illegally applied there, it produces a finite
remote dependence in every family and is rejected.

Likewise, two descendants must transport the same record.  Independently
re-publishing two records creates a contradiction probability `2s(1-s)`:
`4/9` at `s=1/3` and `0.4118` at `s=0.71`, versus zero for one
durable common record.  Independent resampling is therefore not an equivalent
implementation of the feedback theory.

## Deeper cylinder census

| family | depth | binary words | record-resolved histories | max probability residual | max amplitude residual |
|---|---:|---:|---:|---:|---:|
| percolation_0.2 | 2 | 4 | 8 | 1.355e-20 | 0.000e+00 |
| percolation_0.2 | 3 | 8 | 16 | 2.118e-22 | 1.084e-19 |
| percolation_0.2 | 4 | 16 | 32 | 1.654e-24 | 1.355e-20 |
| percolation_0.7 | 2 | 4 | 8 | 1.084e-19 | 0.000e+00 |
| percolation_0.7 | 3 | 8 | 16 | 6.776e-21 | 0.000e+00 |
| percolation_0.7 | 4 | 16 | 32 | 2.118e-22 | 1.084e-19 |
| percolation_1.4 | 2 | 4 | 8 | 8.674e-19 | 0.000e+00 |
| percolation_1.4 | 3 | 8 | 16 | 2.711e-20 | 1.735e-18 |
| percolation_1.4 | 4 | 16 | 32 | 4.235e-22 | 1.084e-19 |
| generic_positive | 2 | 4 | 8 | 1.084e-19 | 3.469e-18 |
| generic_positive | 3 | 8 | 16 | 3.388e-21 | 8.674e-19 |
| generic_positive | 4 | 16 | 32 | 5.294e-23 | 1.084e-19 |

The census evaluates `224` record-resolved histories.  For a
fixed number of core births, every word reaches the same final relation after
permuting equal-type newborn caps.  The largest probability, amplitude, and
record-marginal cylinder residuals are respectively
`8.674e-19`, `3.469e-18`, and
`8.674e-19`.

## Gates

| test | status |
|---|---|
| publication_commutes_with_every_tested_unrelated_CSG_growth | PASS |
| publication_commutes_with_certified_cap | PASS |
| publication_cap_square_is_refoliation_covariant | PASS |
| conditioned_cap_states_and_probabilities_are_path_independent | PASS |
| births_outside_record_future_are_exactly_record_blind | PASS |
| premature_record_read_control_is_detected | PASS |
| independent_republication_control_is_detected | PASS |
| all_depth_2_to_4_refoliations_reach_one_final_relation_class | PASS |
| all_depth_2_to_4_record_resolved_probability_cylinders_sew | PASS |
| all_depth_2_to_4_record_resolved_amplitude_cylinders_sew | PASS |
| all_depth_2_to_4_record_marginal_cylinders_sew | PASS |
| all_depth_2_to_4_record_amplitude_vectors_sew | PASS |
| all_depth_2_to_4_kernels_are_positive_and_normalized | PASS |
| base_covariance_extends_over_appended_caps | PASS |
| same_type_newborn_permutations_are_exact_symmetries | PASS |

| diagnostic | value |
|---|---:|
| growth_publication_naturality | 0.000e+00 |
| cap_publication_naturality | 0.000e+00 |
| cap_refoliation | 0.000e+00 |
| conditioned_cap_state | 5.551e-17 |
| conditioned_cap_probability | 1.110e-16 |
| correct_unread_record_dependence | 0.000e+00 |
| minimum_detected_premature_read_dependence | 5.556e-03 |
| maximum_detected_premature_read_dependence | 1.418e-01 |
| minimum_detected_independent_republication_conflict | 4.118e-01 |
| deep_probability_cylinder | 8.674e-19 |
| deep_amplitude_cylinder | 3.469e-18 |
| deep_record_marginal_cylinder | 8.674e-19 |
| deep_record_amplitude_vector_cylinder | 3.469e-18 |
| deep_kernel_normalization | 6.661e-16 |
| minimum_deep_transition_probability | 5.358e-04 |
| maximum_unique_final_relation_keys_per_refoliation_class | 1.000e+00 |
| extended_base_covariance_failures | 0.000e+00 |
| same_type_newborn_permutation_failures | 0.000e+00 |

## Interpretation and boundary

This strengthens the earlier construction in exactly the required way.  The
record is not merely inserted between two formulas: it is compatible with
the certified append/cap interfaces, survives refoliation, remains shared by
spacelike descendants, and closes a nontrivial family of deeper cylinders.

It still does not derive the publication event or the feedback strength.
Nor is depth four an all-causets theorem.  What is now justified is the finite
functorial statement:

> Given one causally published invariant record, the current classical-channel
> response extends consistently over the tested append-only history category.

The next unresolved issue is selection rather than local consistency: whether
cross-context reuse, fluctuation/decoherence balance, or a continuum criterion
can restrict the response function and its strength.
