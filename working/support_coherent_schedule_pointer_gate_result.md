# Coherent schedule-pointer gate

## Verdict

**KINEMATIC POINTER PASS / CLASSICAL-RECORD PHASE RECOVERY FAIL.**

The equivariant copy

\[
V|a\rangle=|a\rangle_{\rm phase}|a\rangle_\lambda
\]

does everything required at the kinematic interface.  Its isometry and `S3`
covariance residuals are `0.000e+00` and
`0.000e+00`.  It commutes with the certified history cap
to residual `0.000e+00`.  Every invariant `sigma_s` gives a
uniform pointer diagonal, so one copied qutrit resolves the exact ternary
colored law without adding another state parameter.

| `s` | schedule uniformity | global decode | copied/classical trace distance |
|---:|---:|---:|---:|
| 0.000000 | 5.551e-17 | 0.000e+00 | 0.333333 |
| 0.333333 | 5.551e-17 | 0.000e+00 | 0.000000 |
| 0.500000 | 5.551e-17 | 0.000e+00 | 0.166667 |
| 0.710000 | 0.000e+00 | 0.000e+00 | 0.376667 |
| 1.000000 | 0.000e+00 | 0.000e+00 | 0.666667 |

The three-color branch normalization, uniform-mixture resolution, full palette
permutation covariance, component-merge cylinder, and unread-spectator Bell
marginal all pass to roundoff.

## Why global isometry is not enough

Before the schedule is used, `V^dagger` decodes the qutrit exactly.  But that
operation erases the pointer; it does not retain a durable `lambda` record.
If `lambda` is classical, its observable algebra is block diagonal.  The
copied coherent state and its pointer-dephased state have exactly the same
restriction to that algebra.  At `s=1`, classicalization has trace distance
`0.666667`, while the reduced phase
qutrit is `I3/3`, also trace distance
`0.666667` from the coherent state.

This is the operational obstruction: the phase survives in offdiagonal
correlations between different schedule values, precisely the matrix elements
that a classical durable schedule declares unreadable.

## Using the schedule makes the obstruction stronger

The pointer was then used as the control of the actual three-color Lüders
instrument.  Published geometry outcomes carry partial which-`lambda`
information.  After ignoring those outcomes and performing the best simple
coherent pointer erasure, the recovered qutrit is:

| geometry input | min branch visibility | max branch visibility | recovered `s` | trace distance from `s=1` |
|---|---:|---:|---:|---:|
| maximally_mixed | 0.818118 | 0.934913 | 0.917132 | 0.084908 |
| coherent_product | 0.353553 | 0.707107 | 0.680147 | 0.324573 |
| generic_product | 0.791047 | 0.924008 | 0.904188 | 0.098089 |

All offdiagonal visibilities are strictly below one.  Thus the existing cap
plus pointer erasure cannot restore the phase after real schedule use.  A
complete Stinespring dilation remains reversible, of course, but reversing it
also reverses or erases the durable schedule and published geometry records.
That tautological reversibility is not a causal cap.

## What has and has not unified

```text
same qutrit supplies uniform ternary lambda              YES
colored Bell/refoliation/merge kinematics                PASS
second independent state parameter needed kinematically NO
phase remains visible to classical schedule algebra     NO
existing cap recovers phase while retaining records     NO
```

So the coherent pointer does not rescue both desired roles inside the frozen
architecture.  It offers a real fork:

1. Keep `lambda` classical and independent, preserving the operational
   boundary phase.
2. Let the qutrit supply `lambda`, accepting the recorded `s=1/3` phase seen by
   the existing algebra.
3. Promote the schedule and geometry records to quantum memory and derive a
   larger recovery algebra.  That would be new physics, not a consequence of
   the current cap.

The third branch should not be installed merely because a Stinespring
dilation exists.

## Gates

| test | status |
|---|---|
| copy_pointer_is_isometric_and_S3_equivariant | PASS |
| copy_pointer_commutes_with_certified_history_cap | PASS |
| pointer_diagonal_is_uniform_for_every_sigma_s | PASS |
| uniform_pointer_resolves_exact_ternary_colored_law | PASS |
| pointer_palette_is_fully_permutation_covariant | PASS |
| shared_pointer_closes_branch_resolved_component_merge | PASS |
| unread_ternary_spectators_preserve_local_Bell_marginal | PASS |
| global_copy_dilation_retains_phase_before_schedule_use | PASS |
| classical_schedule_algebra_cannot_see_pointer_coherence | PASS |
| making_lambda_a_classical_record_has_order_one_phase_cost | PASS |
| actual_controlled_schedule_use_leaks_phase_information | PASS |
| existing_cap_plus_pointer_erasure_does_not_fully_recover_phase_after_use | PASS |
