# Two-top noncommutative source gate

## Verdict

**QUALIFIED PASS.**  A genuinely noncentral two-top invariant read can source
nonzero live causal geometry through the durable-record channel.  It passes
positivity, label/top covariance, unrelated-growth naturality, completed-cap
naturality, register-aware Bell ratios, and the probability/amplitude
cylinder.

The qualification is structural: the source is intrinsically collective.  It
does not descend if either constituent top is forgotten.  It is therefore a
legal publication at a common-future joint boundary, not a single-top local
source.

## The intrinsic bridge

The two normalized equality-partition orbit vectors are

```text
|E> = (|00>+|11>+|22>)/sqrt(3),
|U> = sum_{a!=b} |ab>/sqrt(6).
```

The reflection-real off-diagonal generator and binary effects are

```text
C = |E><U| + |U><E|,
F_plus/minus = (I +/- C)/2.
```

Both vectors and effects are invariant under simultaneous label `S3` and top
swap.  Yet `||[F_plus,P_equal]||_max=0.117851`, proving that
the effect is not in the classical center.  `C` has zero computational-basis
diagonal, so every raw-label classical mixture gives `Pr(plus)=1/2` exactly.

## Quantum response and disturbance

| phase | one-top s | Pr(F_plus) | bridge expectation | diagonal-shadow probability | trace disturbance |
|---|---:|---:|---:|---:|---:|
| standard_sector | 0.000000 | 0.382149 | -0.235702 | 0.500000 | 0.041667 |
| maximally_mixed | 0.333333 | 0.500000 | -0.000000 | 0.500000 | 0.000000 |
| intermediate | 0.710000 | 0.727724 | 0.455447 | 0.500000 | 0.080513 |
| coherent_uniform | 1.000000 | 0.971405 | 0.942809 | 0.500000 | 0.166667 |
| generic_phase | 0.397941 | 0.534770 | 0.069541 | 0.500000 | 0.025562 |
| same_s_anisotropic | 0.333333 | 0.457574 | -0.084853 | 0.500000 | 0.015000 |

The unbroken-family response spans `0.589256` and the
largest trace disturbance is `0.166667`.  Unlike the
one-top `P_plus` source, this publication is not QND.

More decisively, the maximally mixed state and the anisotropic control have the
same one-top value `s=1/3`, but their bridge probabilities differ by
`0.042426`.  The source therefore sees information absent from
the complete one-top central read.

## Geometry response

At the maximally mixed reference `r0=1/2`, record-conditioned core fractions
are

```text
q_plus  = p0 + delta/2,
q_minus = p0 - delta/2.
```

The representative `delta` is 80% of its positive range and remains an input,
not a derived constant.

| CSG family | p0 | delta | endpoint whole-geometry TV | same-s whole-geometry TV |
|---|---:|---:|---:|---:|
| percolation_0.2 | 0.806452 | 0.309677 | 0.004365 | 0.000314 |
| percolation_0.7 | 0.456621 | 0.730594 | 0.055313 | 0.003983 |
| percolation_1.4 | 0.229358 | 0.366972 | 0.055697 | 0.004010 |
| generic_positive | 0.667178 | 0.532515 | 0.019700 | 0.001418 |

The largest complete-distribution shift is `0.055697`.
Even states with identical one-top `s` produce a nonzero shift up to
`0.004010`.  Thus this is not the old central source
in different notation.

## The locality fork

For completed operations whose support contains both tops,

```text
unrelated growth = V_shape tensor I9,
completed cap    = <Omega_history| tensor I9,
```

and publication commutes exactly: worst residual
`0.000e+00`.
Descendant births in the causal future of the joint publication may therefore
read the record and all tested cylinders sew.

But two invariant two-top states can have identical one-top marginals while
their bridge probabilities differ by `0.314270`.  The
best possible factorization of the nonselective channel through one-top
partial trace leaves max residual `0.065087`.  Therefore the
instrument cannot be moved across a cap that removes one of its own support
tops.

This is not a Bell-causality violation: removing a constituent changes the
read.  It does mean the source belongs to a completed collective region, not
to either top separately.

## Gates

| test | status |
|---|---|
| equal_unequal_partition_vectors_are_intrinsic | PASS |
| bridge_effect_is_covariant_real_and_computational_diagonal_blind | PASS |
| bridge_effect_is_genuinely_noncentral | PASS |
| binary_bridge_POVM_is_positive_and_normalized | PASS |
| Lueder_publication_instrument_is_trace_preserving | PASS |
| bridge_probability_is_pure_coherence_formula | PASS |
| two_top_read_separates_states_with_same_one_top_s | PASS |
| noncommutative_publication_disturbs_nontrivial_unbroken_phases | PASS |
| publication_is_unrelated_growth_and_completed_cap_natural | PASS |
| collective_effect_does_not_descend_to_one_top_marginal | PASS |
| collective_channel_does_not_descend_through_constituent_cap | PASS |
| feedback_kernels_are_positive_normalized_and_reference_preserving | PASS |
| record_resolved_probability_and_amplitude_cylinders_sew | PASS |
| nonreading_Bell_ratios_ignore_collective_record | PASS |
| noncentral_source_produces_nonzero_whole_geometry_response | PASS |

| diagnostic | value |
|---|---:|
| partition_vector_invariance | 0.000e+00 |
| effect_invariance | 0.000e+00 |
| bridge_reality | 0.000e+00 |
| bridge_computational_diagonal | 0.000e+00 |
| noncentral_commutator_witness | 1.179e-01 |
| effect_normalization | 0.000e+00 |
| effect_minimum_eigenvalue | -2.082e-16 |
| effect_maximum_eigenvalue | 1.000e+00 |
| instrument_trace_preservation | 1.110e-15 |
| probability_bridge_formula | 2.776e-16 |
| classical_diagonal_response | 0.000e+00 |
| unbroken_response_span | 5.893e-01 |
| unbroken_maximum_disturbance | 1.667e-01 |
| same_s_coordinate | 5.551e-17 |
| same_s_response_gap | 4.243e-02 |
| growth_naturality | 0.000e+00 |
| completed_cap_naturality | 0.000e+00 |
| same_one_top_marginal_control | 5.551e-17 |
| constituent_effect_response_gap | 3.143e-01 |
| constituent_channel_descent_max_residual | 6.509e-02 |
| constituent_channel_descent_frobenius_residual | 7.141e-01 |
| kernel_normalization | 4.441e-16 |
| minimum_kernel_probability | 7.716e-04 |
| reference_CSG_recovery | 2.776e-17 |
| probability_cylinder | 1.084e-19 |
| amplitude_cylinder | 0.000e+00 |
| nonreading_Bell_ratio | 0.000e+00 |
| maximum_endpoint_whole_geometry_TV | 5.570e-02 |
| maximum_same_s_whole_geometry_TV | 4.010e-03 |

## Consequence

The earlier “geometry may see only the classical center” possibility is now
too strong.  Geometry can consistently respond to a genuinely noncommutative
two-top coordinate **after that coordinate is published at the common future
of its support**.  What remains excluded is a single-top local or
constituent-cap-transparent realization of the same read.

The architecture now has a precise locality hierarchy:

```text
one-top central source       local, QND, all-depth
two-top bridge source        collective, disturbing, noncommutative
record-conditioned geometry local to descendants after publication
```

The next question is whether overlapping collective sources can publish
compatible records.  A three-top overlap/descent square—two bridge
instruments sharing one top—is the first gate that can decide whether this is
a scalable quantum source or only an isolated joint-boundary construction.
