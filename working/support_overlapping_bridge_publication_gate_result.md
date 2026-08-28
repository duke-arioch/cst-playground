# Overlapping noncommutative publication gate

## Verdict

**LOCAL FAIL / GLOBAL REPAIR.**  The certified two-top bridge source does not
scale as two independently reusable Lüders instruments on overlapping pairs.
`C12` and `C23` have commutator max `0.111111`, and both the joint
record distribution and the final state depend on which pair is measured
first.

A weaker but nontrivial result survives: a covariant three-top joint POVM
exists at nonzero strength, has the two unsharp pair effects as exact
statistical marginals, and retains nonzero geometry response.  Its update
channel is not the standalone pair update.  It is therefore a new contextual
three-top publication law, not a proof that local pair instruments compose.

## Independent overlapping pair instruments

```text
C12 = C tensor I3,
C23 = I3 tensor C.
```

They are invariant under simultaneous label relabelling and are exchanged by
top reflection `1 <-> 3`, but `[C12,C23]` is nonzero.

| mu | branch-effect order defect | max record-distribution TV | max final-state trace distance |
|---:|---:|---:|---:|
| 0.00 | 0.000e+00 | 0.000000 | 0.000000 |
| 0.10 | 7.387e-06 | 0.000013 | 0.000001 |
| 0.25 | 1.172e-04 | 0.000208 | 0.000044 |
| 0.50 | 9.963e-04 | 0.001754 | 0.000795 |
| 0.75 | 3.837e-03 | 0.006650 | 0.005260 |
| 0.84 | 5.864e-03 | 0.010063 | 0.009816 |
| 0.90 | 7.823e-03 | 0.013296 | 0.015243 |
| 1.00 | 1.614e-02 | 0.026189 | 0.052832 |

The sharp instruments have record-order TV `0.026189` and
state-order defect `0.052832`.  Every tested
positive `mu` remains order dependent.  Weakening the read suppresses the
defect continuously but does not turn the two local Lüders maps into an exact
overlap square.

## Global three-top repair

Define

```text
G_ab = [I + a mu C12 + b mu C23
          + ab mu^2 {C12,C23}/2] / 4.
```

This has the exact marginals

```text
sum_b G_ab = (I+a mu C12)/2,
sum_a G_ab = (I+b mu C23)/2.
```

The positivity threshold is `mu*=0.846089`.  At the safely interior
representative `mu=0.837628`, the minimum joint-effect eigenvalue is
`1.871e-03` and the marginal residual is
`0.000e+00`.  The joint record therefore retains
`83.76%` of each pair bridge signal.

This is statistical compatibility, not instrument equality.  Taking the
Lüders update of the four joint effects and forgetting one record differs from
the corresponding standalone pair Lüders branch by max superoperator residual
`0.047442`.  Thus the global construction
changes how the shared top is disturbed.

## Geometry survives the repair

Each compatible record may feed its own causally later constant-total response.
Conditional on the two records the classical response products commute:

| family | q_plus | q_minus | feedback order residual |
|---|---:|---:|---:|
| percolation_0.2 | 0.961290 | 0.651613 | 0.000e+00 |
| percolation_0.7 | 0.821918 | 0.091324 | 0.000e+00 |
| percolation_1.4 | 0.412844 | 0.045872 | 0.000e+00 |
| generic_positive | 0.933436 | 0.400920 | 0.000e+00 |

The retained maximum whole-geometry TV is
`0.046654`; the equal-one-top-`s` control retains TV
`0.003359`.  The global repair therefore weakens but
does not erase the genuinely noncommutative geometry signal.

## Gates

| test | status |
|---|---|
| overlapping_bridge_observables_are_covariant_but_noncommuting | PASS |
| sharp_sequential_pair_publications_are_order_dependent | PASS |
| every_tested_positive_unsharp_local_Lueder_pair_remains_order_dependent | PASS |
| nonzero_Jordan_joint_measurability_threshold_exists | PASS |
| interior_joint_POVM_is_positive_and_normalized | PASS |
| joint_POVM_has_exact_unsharp_pair_effect_marginals | PASS |
| joint_POVM_is_label_and_overlap_reflection_covariant | PASS |
| joint_marginal_response_retains_nonzero_bridge_signal | PASS |
| joint_Lueder_publication_is_not_the_original_pair_instrument | PASS |
| compatible_joint_records_feed_order_independent_classical_responses | PASS |

| diagnostic | value |
|---|---:|
| overlap_observable_commutator_max | 1.111e-01 |
| overlap_observable_commutator_frobenius | 1.106e+00 |
| label_invariance | 0.000e+00 |
| overlap_reflection_covariance | 0.000e+00 |
| minimum_positive_mu_sequential_effect_order_defect | 7.387e-06 |
| maximum_sharp_record_distribution_TV | 2.619e-02 |
| maximum_sharp_output_state_order_defect | 5.283e-02 |
| Jordan_joint_threshold | 8.461e-01 |
| joint_representative_mu | 8.376e-01 |
| joint_minimum_eigenvalue | 1.871e-03 |
| joint_normalization | 0.000e+00 |
| joint_effect_marginals | 0.000e+00 |
| joint_label_invariance | 0.000e+00 |
| joint_overlap_reflection | 0.000e+00 |
| joint_probability_formula | 4.441e-16 |
| joint_vs_pair_Lueder_marginal_channel_max | 4.744e-02 |
| joint_vs_pair_Lueder_marginal_channel12_frobenius | 2.073e+00 |
| joint_vs_pair_Lueder_marginal_channel23_frobenius | 2.073e+00 |
| retained_maximum_whole_geometry_TV | 4.665e-02 |
| retained_same_s_whole_geometry_TV | 3.359e-03 |
| conditional_feedback_order_residual | 0.000e+00 |

## Consequence

The isolated two-top success does not produce a lattice of independently
repeatable local measurements.  Overlap forces a choice:

```text
independent pair Lüders publications     inconsistent on overlaps
unsharp three-top joint publication     compatible records, contextual update
```

This points away from repeated local collapse and toward a contextual net of
completed-region instruments, or equivalently toward class operators assigned
to whole compatible regions.  The geometry feedback remains local after the
records exist; the quantum publication layer is what must be defined globally
across overlaps.

The next gate is a four-top associativity test: do the three-top joint laws on
overlaps `(123)` and `(234)` admit a common four-top refinement whose marginals
are independent of grouping?  A pass would give the beginning of a scalable
contextual quantum source.  A failure would confine noncommutative sourcing to
isolated completed regions.
