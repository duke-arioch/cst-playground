# All-depth feedback theorem and publication tradeoff

## Verdict

**All 14 gates pass, but the selection result is negative.**  The repeated
core/full classical-channel model is not merely depth-four consistent: it
closes analytically at every depth.  The canonical unsharp publication family
then gives a genuine information/disturbance/feedback cone, but neither this
cone nor CST consistency chooses one value of `gamma`.

The sharper finding is that the whole unbroken `sigma_s` family is QND under
this publication.  Its order-`0.1` geometry response therefore does **not** pay
a nonselective decoherence cost.  The disturbance relation applies only to
generic phase states carrying coherence between the trivial and standard
`S3` sectors.

## All-depth theorem

For one durable record `y`, let `q_y` be the core fraction and let
`B=w_CORE+w_FULL` be the unchanged raw responsive-block total.  A word of
length `d` containing `k` core births has

```text
P_y(word) = B^d q_y^k (1-q_y)^(d-k)
            / product_{j=0}^{d-1} lambda(6+j,0).
```

Every factor depends only on `d`, `k`, and `y`, never on word order.  The final
causet also depends only on `k`, because same-type newborn caps are
interchangeable.  Hence record-resolved probabilities, their positive square-
root amplitudes, and record-marginal cylinders sew at every depth.

| CSG family | pair total B | actual/formula residual through depth 4 | signature drift through depth 8 |
|---|---:|---:|---:|
| percolation_0.2 | 0.071424 | 1.355e-20 | 0 |
| percolation_0.7 | 3.10126 | 1.735e-18 | 0 |
| percolation_1.4 | 49.2227 | 3.469e-18 | 0 |
| generic_positive | 0.652 | 1.084e-19 | 0 |

The structural audit covers `2040` words through depth
eight.  This theorem is specific to the repeated intrinsic core/full module;
it is not an all-causets theorem for arbitrary responsive blocks.

## Canonical unsharp publication family

We classified

```text
E_plus(mu) = (1-mu) I/2 + mu P_plus,       0 <= mu <= 1.
```

It has

```text
Pr(plus | sigma_s) = (1-mu)/2 + mu s,
sector information = 1-H2((1-mu)/2),
generic inter-sector coherence factor = sqrt(1-mu^2).
```

| mu | record slope | sector information (bits) | generic dephasing | disturbance of sigma_s |
|---:|---:|---:|---:|---:|
| 0.00 | 0.00 | 0.000000 | 0.000000 | 5.551e-17 |
| 0.10 | 0.10 | 0.007226 | 0.005013 | 5.551e-17 |
| 0.25 | 0.25 | 0.045566 | 0.031754 | 1.110e-16 |
| 0.50 | 0.50 | 0.188722 | 0.133975 | 1.110e-16 |
| 0.75 | 0.75 | 0.456436 | 0.338562 | 8.327e-17 |
| 0.90 | 0.90 | 0.713603 | 0.564110 | 1.665e-16 |
| 1.00 | 1.00 | 1.000000 | 1.000000 | 2.220e-16 |

Every `sigma_s` commutes with `P_plus`, so the nonselective channel fixes it
exactly.  A generic cross-sector operator is instead attenuated by
`sqrt(1-mu^2)`.  This is the distinction between reading a sector population
and reading genuinely quantum phase coherence.

## Feedback cone

Writing `r0=Pr(plus|s=1/3)`, exact reference recovery and a requested marginal
slope `gamma` require

```text
q_plus = p0 + (1-r0) gamma/mu,
q_perp = p0 - r0 gamma/mu.
```

Positivity of the two conditional growth kernels bounds `gamma`.  Universally,
because `|q_plus-q_perp|<=1`,

```text
|gamma| <= mu,
D_generic >= 1-sqrt(1-gamma^2).
```

The stronger family-specific bounds are recorded in the JSON artifact.

| family | p0 | previous target gamma | minimum mu | minimum generic dephasing | between-record geometry variance | whole-geometry endpoint TV |
|---|---:|---:|---:|---:|---:|---:|
| percolation_0.2 | 0.806452 | 0.232258 | 0.750000 | 0.338562 | 0.022477 | 0.005556 |
| percolation_0.7 | 0.456621 | 0.652055 | 0.750000 | 0.338562 | 0.177156 | 0.083778 |
| percolation_1.4 | 0.229358 | 0.550459 | 0.857143 | 0.484921 | 0.094689 | 0.141782 |
| generic_positive | 0.667178 | 0.399387 | 0.750000 | 0.338562 | 0.066462 | 0.025075 |

For fixed `gamma`, weaker measurement requires a larger difference between the
two record-conditioned geometry laws and therefore more between-record
geometry variance.  Stronger measurement reduces that classical feedback
variance but dephases generic inter-sector coherence more strongly.  This is a
real Pareto tradeoff, not a unique optimum.

## Gates

| test | status |
|---|---|
| core_full_signatures_are_stage_invariant_through_depth_8 | PASS |
| actual_paths_match_closed_all_depth_formula_through_depth_4 | PASS |
| final_causet_depends_only_on_core_count_through_depth_8 | PASS |
| unsharp_publication_instruments_are_CP_and_trace_preserving | PASS |
| unsharp_effects_are_label_covariant | PASS |
| record_response_is_affine_with_slope_mu | PASS |
| intersector_coherence_factor_is_sqrt_one_minus_mu_squared | PASS |
| entire_sigma_s_family_is_QND_under_nonselective_publication | PASS |
| unsharp_publication_remains_growth_and_cap_natural | PASS |
| feedback_cone_is_positive_and_recovers_reference_CSG | PASS |
| feedback_slope_equals_mu_times_record_response_gap | PASS |
| universal_absolute_gamma_bound_holds | PASS |
| universal_dephasing_lower_bound_holds_for_generic_coherence | PASS |
| minimum_mu_for_previous_targets_saturates_capacity | PASS |

| diagnostic | value |
|---|---:|
| responsive_signature_drift_through_depth_8 | 0.000e+00 |
| actual_vs_all_depth_formula_through_depth_4 | 3.469e-18 |
| maximum_final_relation_keys_per_count_through_depth_8 | 1.000e+00 |
| instrument_trace_preservation | 2.220e-16 |
| effect_covariance | 0.000e+00 |
| record_probability_formula | 3.331e-16 |
| intersector_dephasing_formula | 1.388e-16 |
| sigma_s_QND_disturbance | 2.220e-16 |
| unsharp_growth_naturality | 0.000e+00 |
| unsharp_cap_naturality | 0.000e+00 |
| feedback_reference_recovery | 1.110e-16 |
| feedback_slope_formula | 1.110e-16 |
| minimum_feedback_probability | -1.110e-16 |
| maximum_feedback_probability | 1.000e+00 |
| universal_gamma_bound_violation | 0.000e+00 |
| universal_dephasing_bound_violation | 0.000e+00 |
| target_minimum_mu_capacity | 0.000e+00 |

## What this changes

The encouraging result is that the classical-channel construction is now an
all-depth theorem on its repeated module and possesses a controlled unsharp
extension.  The disappointing but clarifying result is that these principles
still do not select `gamma`.

More importantly, the present order-`0.1` sourcing reads only the invariant
sector population `s`.  It does not yet make causal geometry respond to the
genuinely noncommutative coordinates that require two- and three-top
tomography.  Calling it “quantum coherence sourcing geometry” would therefore
be too strong.  It is a QND classical channel sourced by an operational sector
coordinate of the quantum boundary state.

The next scientifically meaningful gate is consequently clear: replace the
one-top central read by the smallest two- or three-top noncommutative invariant
instrument and ask whether record-locality, cap naturality, and the disturbance
bound leave any nonzero geometry response.  That is where the model either
acquires genuinely quantum sourcing or proves that geometry can see only the
classical center.
