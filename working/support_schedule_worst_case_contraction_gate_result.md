# Worst-case schedule-contraction gate

## Verdict

**UNIFORM ALL-STATE CONTRACTION FAIL / INVARIANT DARK SECTORS FOUND /
ACTIVITY-CONDITIONAL EINSELECTION PASS.**

For each pair of schedule values, the state-independent coefficient is the
numerical radius

\[
\sup_\rho |F_{ab}(\rho)|=w(A_{ab}),
\qquad A_{ab}=W_b^*W_a.
\]

It equals one for every pair on both minimal supports:

| support | pair | numerical radius | dark dimension | invariant dark dimension |
|---|---|---:|---:|---:|
| path_010 | (0, 1) | 1.000000000000 | 36 | 7 |
| path_010 | (0, 2) | 1.000000000000 | 49 | 10 |
| path_010 | (1, 2) | 1.000000000000 | 63 | 10 |
| star_012 | (0, 1) | 1.000000000000 | 48 | 7 |
| star_012 | (0, 2) | 1.000000000000 | 48 | 7 |
| star_012 | (1, 2) | 1.000000000000 | 48 | 7 |

Moreover, all three schedule values share one common dark space:

| support | carrier dimension | common dark dim | invariant common dark dim | joint bridge-kernel dim |
|---|---:|---:|---:|---:|
| path_010 | 81 | 36 | 7 | 36 |
| star_012 | 81 | 36 | 4 | 36 |

The common dark space is exactly the joint kernel of the bridge observables.
For its invariant witnesses, every bridge norm is below
`1.027e-15`, every schedule branch has the same
published distribution, and `V=1`.  These states preserve schedule coherence
because the colored instrument reads no bridge signal at all.

## Why nonzero activity is not enough

Mixing an invariant dark state with an active coherent geometry state gives:

| active fraction | `V` | `D_record` | complementarity gap |
|---:|---:|---:|---:|
| 0 | 1.000000000 | 0.000000000 | -0.000000000 |
| 1e-06 | 0.999999354 | 0.000000707 | 0.000001293 |
| 0.0001 | 0.999935355 | 0.000070711 | 0.000129280 |
| 0.01 | 0.993535534 | 0.007071068 | 0.012837143 |
| 0.1 | 0.935355339 | 0.070710678 | 0.120110389 |
| 0.5 | 0.676776697 | 0.353553391 | 0.416973303 |
| 1 | 0.353553393 | 0.707106781 | 0.374999998 |

Arbitrarily small positive activity has `D_record>0` while `V` approaches one.
Therefore no universal contraction gap follows from merely saying the
schedule is used.

## The surviving theorem

The record-algebra complementarity bound supplies the correct conditional
statement.  If every effective use has

\[
D_{\rm record}\ge\delta>0,
\]

then

\[
|V|\le\sqrt{1-\delta^2},
\qquad
|V_{\rm total}|\le(1-\delta^2)^{n/2}.
\]

| activity floor `delta` | one-use bound | ten-use bound | hundred-use bound |
|---:|---:|---:|---:|
| 0.05 | 0.998749 | 0.987562 | 8.824e-01 |
| 0.10 | 0.994987 | 0.950990 | 6.050e-01 |
| 0.25 | 0.968246 | 0.724196 | 3.968e-02 |
| 0.50 | 0.866025 | 0.237305 | 5.663e-07 |

Thus repeated scheduling derives the recorded endpoint along histories with a
positive long-run information-extraction rate.  Bridge-dark histories retain
coherence because geometry never learns the schedule.

The next question is no longer local compatibility.  It is whether the CST
growth dynamics almost surely escapes the common bridge kernel often enough
to produce a positive asymptotic activity rate.

## Gates

| test | status |
|---|---|
| state_independent_numerical_radius_is_one_for_every_schedule_pair | PASS |
| every_pair_has_a_nonzero_dark_subspace | PASS |
| every_pair_has_label_invariant_dark_states | PASS |
| all_three_schedule_values_share_a_common_dark_subspace | PASS |
| common_dark_subspace_contains_label_invariant_states | PASS |
| common_dark_space_matches_joint_kernel_of_bridge_reads | PASS |
| dark_states_have_unit_visibility_and_zero_published_distinguishability | PASS |
| arbitrarily_weak_nonzero_activity_has_no_uniform_contraction_gap | PASS |
| activity_conditioned_complementarity_bound_remains_positive | PASS |
