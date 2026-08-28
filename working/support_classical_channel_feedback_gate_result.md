# Classical-channel phase-to-geometry feedback gate

## Verdict

**PASS.**  The three-piece serial composition

```text
sigma --{P_plus, P_perp}--> durable y --{record-conditioned CSG}--> geometry
```

is mathematically admissible on the concrete Wilson core/full cylinder.  Every
record branch is positive and normalized; the same response is used on both
decompositions; record-aware Bell ratios, automorphism covariance, probability
sewing, and amplitude sewing pass.  After marginalizing the record, future
causal geometry genuinely depends on the input phase.

This is **not** a coherent quantum-to-geometry channel.  It factors exactly as
`phase -> classical record -> geometry`, with
`I(phase:geometry | record)=0` to numerical precision.  That surviving
hidden-ledger model is the defining feature of the construction, not a failed
test.

## The minimal extension

The invariant one-top projector is

```text
P_plus = |+><+|,       |+> = (1,1,1)/sqrt(3),
P_perp = I - P_plus.
```

On the unbroken family `sigma_s`, the durable record has
`P(y=plus)=s`.  For each CSG coupling family, let `p0` be the undeformed CSG
core fraction inside the intrinsic core/full responsive block.  We use

```text
q_plus = p0 + gamma (1-s0),
q_perp = p0 - gamma s0,          s0 = 1/3,
```

so the unread future core fraction is

```text
q_core(s) = p0 + gamma (s - 1/3).
```

The representative `gamma` is 80% of its positive positivity bound.  This is a
stress-test value, not a derived constant.  At `s=1/3` the ordinary undeformed
CSG distribution is recovered exactly.

| CSG family | p0 | gamma | q_plus | q_perp | block probability | endpoint whole-geometry TV |
|---|---:|---:|---:|---:|---:|---:|
| percolation_0.2 | 0.806452 | 0.232258 | 0.961290 | 0.729032 | 0.023920 | 0.005556 |
| percolation_0.7 | 0.456621 | 0.652055 | 0.891324 | 0.239269 | 0.128483 | 0.083778 |
| percolation_1.4 | 0.229358 | 0.550459 | 0.596330 | 0.045872 | 0.257571 | 0.141782 |
| generic_positive | 0.667178 | 0.399387 | 0.933436 | 0.534049 | 0.062783 | 0.025075 |

The largest complete-distribution shift is `0.141782` between
`s=0` and `s=1`; between the maximally mixed and coherent phases it is
`0.094522`.  Thus the effect can be order `0.1` without
leaving the positive cone.  Inside the responsive block the shifts are larger;
the complete-distribution number honestly includes dilution by all other CSG
births.

## Gates

| test | status |
|---|---|
| P_plus_complement_instrument_is_trace_preserving | PASS |
| publication_effects_are_exactly_P_plus_and_complement | PASS |
| P_plus_is_label_covariant | PASS |
| record_probability_equals_s_on_sigma_s | PASS |
| conditional_growth_kernels_are_positive_and_normalized | PASS |
| maximally_mixed_reference_recovers_undeformed_CSG | PASS |
| one_response_Q_is_used_across_all_decompositions | PASS |
| responsive_pair_total_is_stage_independent | PASS |
| record_aware_probability_cylinder_sews | PASS |
| record_aware_amplitude_cylinder_sews | PASS |
| record_marginalized_probability_cylinder_sews | PASS |
| nonreading_Bell_ratios_ignore_record | PASS |
| responsive_precursors_are_automorphism_invariant | PASS |
| phase_to_geometry_law_factors_through_record | PASS |
| geometry_and_phase_are_conditionally_independent_given_record | PASS |
| serial_measurement_feedback_channel_is_trace_preserving | PASS |

| residual | value |
|---|---:|
| instrument_trace_preservation | 2.220e-16 |
| instrument_effect | 1.110e-16 |
| P_plus_covariance | 0.000e+00 |
| phase_probability_formula | 2.220e-16 |
| kernel_normalization | 4.441e-16 |
| minimum_transition_probability | 7.716e-04 |
| reference_CSG_recovery | 2.776e-17 |
| same_Q_across_decompositions | 0.000e+00 |
| pair_total_stage_drift | 0.000e+00 |
| probability_cylinder | 8.674e-19 |
| amplitude_cylinder | 3.469e-18 |
| marginal_cylinder | 8.674e-19 |
| nonreading_Bell_ratio | 0.000e+00 |
| automorphism_failures | 0.000e+00 |
| hidden_ledger_factorization | 1.110e-16 |
| conditional_mutual_information_bits | 4.739e-16 |
| serial_trace_preservation | 4.441e-16 |

## What has and has not been established

Established here:

- an invariant qutrit read can be published as a classical decoration;
- a causally later intrinsic geometry block can read that decoration;
- the resulting phase-dependent growth law satisfies all tested CST gates;
- the peer cylinder uses one `Q` across both decompositions;
- no cap ledger is identified with a Wilson ledger, so no one-of-nine lift is
  silently selected;
- the maximally mixed reference recovers the original CSG diagonal exactly.

Not established here:

- the frozen architecture does not itself force the measurement to occur;
- it does not force the outcome to become a durable record;
- it does not select `gamma`, its sign, or the particular responsive block;
- the finite peer cylinder is not a proof for all causal sets or a continuum
  limit;
- this is not evidence for a coherent or quantized geometric carrier.

The defensible conclusion is therefore sharper than either “nothing works” or
“quantum gravity has been derived”: **within the present locality and screening
axioms, a state-dependent causal geometry is constructible precisely through a
published classical record.**  Direct coherent backreaction remains excluded
by the preceding gates; record-mediated backreaction survives constructively.
