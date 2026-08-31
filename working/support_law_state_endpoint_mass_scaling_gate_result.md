# Law/state cone endpoint active-mass scaling gate

## Verdict

**THE CONE CLOSURE ENDPOINT HAS A GENUINE, BUT MEAN-FIELD, CONDENSATION CROSSOVER. With epsilon=1-sqrt(q0), charge mixing leaves an effective retirement activity (4/3)epsilon+O(epsilon^2). The active mean mass diverges as K/epsilon, while the joint variable K*epsilon controls whether one or a few causal blocks carry a macroscopic fraction of the frontier mass. The charge-resolved process follows the exact constant-hazard crossover after matching its measured activity. This is an intrinsically selected critical endpoint of the bounded-front model, not yet a spacetime continuum or a derivation of dimension and metric.**

## Exact mechanism

Put `s=sqrt(q0)=1-epsilon` on the equality face, so `t=s/(2+s)`.
The retirement probabilities are

```text
1-s^2  : a pair containing charge 0
1-s    : equal nonzero charges (1,1) or (2,2)
0      : opposite nonzero charges (1,2)
```

At the endpoint the charge marginal is uniform.  Its iid mean retirement is

```text
rho_bar = (4/3) epsilon + O(epsilon^2).
```

The charge chain mixes on `O(K)` updates, whereas retirement acts on
`O(K/epsilon)`.  This gives a fast-charge prediction, tested below rather
than assumed exact.

## Analytic condensation benchmark

For the already-certified constant-hazard process the closed moment equations
give

```text
E[M] = K(1+rho)/(2rho).
```

Taking `K->infinity`, `rho->0` with `z=K rho` fixed gives the new exact
crossover identity

```text
E[Q]/E[M^2] -> 1/(1+z).
```

Therefore the charge-resolved endpoint predicts `z=K epsilon` and
`E[Q]/E[M^2] -> 1/(1+4z/3)`.  The ratio is near one when a few blocks carry
macroscopic frontier mass and tends to zero in the extensive regime.

## Charge-resolved joint-limit scan

Each row averages three fixed seeds.  Mass-charge TV compares the fraction of
mass and the fraction of handles in each charge sector.

| K | K epsilon | epsilon | two-birth law | activity/epsilon | epsilon E[M]/K | E[Q]/E[M^2] | endpoint curve | largest/M | mass-charge TV |
|---:|---:|---:|---|---:|---:|---:|---:|---:|---:|
| 16 | 0.5 | 0.031250 | independent | 1.3395 | 0.3657 | 0.5790 | 0.6000 | 0.5650 | 0.3504 |
| 16 | 1.0 | 0.062500 | independent | 1.3123 | 0.4097 | 0.4338 | 0.4286 | 0.4687 | 0.2893 |
| 16 | 2.0 | 0.125000 | independent | 1.2623 | 0.4527 | 0.2723 | 0.2727 | 0.3629 | 0.2189 |
| 32 | 0.5 | 0.015625 | independent | 1.3297 | 0.3921 | 0.6092 | 0.6000 | 0.5809 | 0.3812 |
| 32 | 1.0 | 0.031250 | independent | 1.3460 | 0.3859 | 0.4116 | 0.4286 | 0.4660 | 0.3099 |
| 32 | 2.0 | 0.062500 | independent | 1.3036 | 0.4162 | 0.2564 | 0.2727 | 0.3591 | 0.2409 |
| 32 | 4.0 | 0.125000 | independent | 1.2634 | 0.4490 | 0.1502 | 0.1579 | 0.2561 | 0.1750 |
| 64 | 0.5 | 0.007812 | independent | 1.3233 | 0.3785 | 0.5791 | 0.6000 | 0.5747 | 0.3882 |
| 64 | 1.0 | 0.015625 | conjugate_pair | 1.3224 | 0.3549 | 0.3862 | 0.4286 | 0.4531 | 0.3120 |
| 64 | 1.0 | 0.015625 | equal_pair | 1.3175 | 0.3693 | 0.4176 | 0.4286 | 0.4663 | 0.3191 |
| 64 | 1.0 | 0.015625 | independent | 1.3081 | 0.3694 | 0.4045 | 0.4286 | 0.4658 | 0.3212 |
| 64 | 2.0 | 0.031250 | independent | 1.3150 | 0.3669 | 0.2383 | 0.2727 | 0.3467 | 0.2463 |
| 64 | 4.0 | 0.062500 | independent | 1.3080 | 0.4143 | 0.1492 | 0.1579 | 0.2662 | 0.1915 |
| 64 | 8.0 | 0.125000 | independent | 1.2581 | 0.4538 | 0.0790 | 0.0857 | 0.1808 | 0.1375 |
| 128 | 0.5 | 0.003906 | independent | 1.3287 | 0.3833 | 0.5930 | 0.6000 | 0.5809 | 0.3967 |
| 128 | 1.0 | 0.007812 | independent | 1.3246 | 0.3836 | 0.4161 | 0.4286 | 0.4754 | 0.3301 |
| 128 | 2.0 | 0.015625 | independent | 1.3244 | 0.3846 | 0.2591 | 0.2727 | 0.3659 | 0.2626 |
| 128 | 4.0 | 0.031250 | independent | 1.3127 | 0.3788 | 0.1389 | 0.1579 | 0.2552 | 0.1936 |
| 128 | 8.0 | 0.062500 | independent | 1.2996 | 0.4074 | 0.0790 | 0.0857 | 0.1822 | 0.1474 |

The fitted fixed-`K` exponent for `E[M]` versus `epsilon` is
`-0.9311` (prediction `-1`).  In the asymptotic rows the mean
activity coefficient is `1.3252` (prediction `4/3`).
The maximum condensation residual is
`0.0327` after matching the measured
activity and `0.0344` against the fully
parameter-free endpoint curve.  The maximum mean-mass residual against the
activity-matched exact model is `0.0734`.
Ensemble averages from the two measurement halves differ by at most
`0.1405` in relative mean mass and
`0.0607` in the condensation ratio.

## What is—and is not—critical

At `epsilon=0`, retirement disappears and `M_n=K+n`; no stationary mass law
exists.  For every positive `epsilon`, retirement restores positive
recurrence, while `E[M]` diverges as `K/epsilon`.  The joint variable
`K epsilon` controls a finite-size condensation crossover.  This is a real
critical endpoint of the **bounded active-front effective model**.

It is not yet a spacetime continuum limit.  The order parameter concerns the
mass partition among active causal blocks; this gate derives neither a metric,
dimension, locality at large scale, nor Lorentzian propagation.  In fact the
mean-field condensation warns that the raw endpoint may create a dominant
causal block rather than an extended continuum.  A continuum claim now needs
a geometric observable that scales on these mass partitions.

## Gates

| test | status |
|---|---:|
| endpoint_iid_retirement_coefficient_converges_to_four_thirds | PASS |
| constant_hazard_exact_crossover_converges_to_one_over_one_plus_z | PASS |
| every_simulation_preserves_the_append_only_mass_ledger | PASS |
| ensemble_stationary_moments_are_stable_between_measurement_halves | PASS |
| stationary_retirement_activity_is_linear_in_epsilon_near_the_endpoint | PASS |
| mean_active_mass_has_the_inverse_epsilon_exponent_at_fixed_width | PASS |
| charge_resolved_condensation_tracks_the_activity_matched_exact_surrogate | PASS |
| charge_resolved_condensation_tracks_the_parameter_free_endpoint_curve | PASS |
| activity_matched_surrogate_predicts_mean_mass_to_scaling_accuracy | PASS |
| two_newborn_correlation_controls_do_not_destroy_endpoint_condensation | PASS |
| two_newborn_controls_keep_nonzero_linear_retirement_activity | PASS |
| endpoint_has_no_stationary_mass_law_at_epsilon_zero | PASS |

## Premortem ledger

| check | status | note |
|---|---|---|
| 1. Analytical test first | CLEAN | The exact constant-hazard moment crossover and endpoint activity coefficient are derived before simulation. |
| 2. Observable well-defined | CLEAN | M, Q, E[Q]/E[M^2], sink activity, and mass-charge association are invariant under handle relabeling. |
| 3. Smuggled assumptions | FLAG PRICED | The two-newborn joint state is not derived; three fixed-marginal policies are reported separately. |
| 4. Physical vs artifact | CLEAN | Uniform pair selection is the certified DGC-compatible selector; exact identities and three seeds control numerical artifacts. |
| 5. Effect size | CLEAN | Exponents, scaled amplitudes, and a bounded order parameter are reported rather than visual impressions. |
| 6. Simplest alternative | CLEAN | The result is explicitly compared to the charge-blind mean-field retirement model. |
| 7. Falsifiability | CLEAN | Failure of 1/epsilon mass scaling, K*epsilon collapse, or the activity-matched surrogate would reject the endpoint law. |

## Reproduction

```text
python working/support_law_state_endpoint_mass_scaling_gate.py
```
