# Refoliation phase-observability gate

## Verdict

**THE OPTIONAL C45 PROJECTIVE SQUARE PHASE IS MATHEMATICALLY AND OPERATIONALLY OBSERVABLE ONLY WITH COHERENT ACCESS TO THE COMPLETE WHICH-ORDER DILATION. A BARE PATH POINTER HAS EXACT X/Y FRINGES, AND A GLOBAL COMPLEMENTARY MEASUREMENT ON EVERY REDUNDANT SCHEDULE COPY RECOVERS THEM. BUT EVERY PROPER SUBSYSTEM AND EVERY OBSERVABLE IN THE EXISTING CLASSICAL DURABLE-SCHEDULE ALGEBRA IS EXACTLY PHASE BLIND. THE CURRENT ARCHITECTURE THEREFORE SUPERSELECTS THE PROJECTIVE PHASE; MAKING IT PHYSICAL REQUIRES A NEW COMPLETED-REGION QUANTUM-ERASER INSTRUMENT WITH ACCESS TO ALL ORDER RECORDS.**

## Minimal interferometer

Let both C45 paths have the same archive isometry `W=Q^*`, but allow a
closed-square phase `exp(i phi)` on the second route.  A coherent route pointer
prepares

```text
(|0> + exp(i phi)|1>)/sqrt(2) tensor W|psi>.
```

The archive system factors completely from the scalar phase.  Measuring the
pointer in complementary bases gives

```text
<X>=cos(phi),
<Y>=sin(phi).
```

| phase | phi/pi | X | Y | P(X+) | P(Y+) |
|---|---:|---:|---:|---:|---:|
| trivial | 0.000000 | 1.000000 | 0.000000 | 1.000000 | 0.500000 |
| positive_orientation | 0.666667 | -0.500000 | 0.866025 | 0.250000 | 0.933013 |
| negative_orientation | 1.333333 | -0.500000 | -0.866025 | 0.250000 | 0.066987 |

Thus the two oriented cube-root phases are not merely formal: `X` detects
their nontrivial magnitude and `Y` distinguishes their orientation.  Both
binary measurements are positive and outcome complete.

## Durable schedule records

Copying the order into `N` durable records gives the GHZ-like state

```text
(|0...0> + exp(i phi)|1...1>)/sqrt(2).
```

Every proper subsystem is exactly

```text
(|0...0><0...0| + |1...1><1...1|)/2,
```

independent of `phi`.  The entire computational/which-order algebra is also
phase blind.  Only a joint complementary measurement on **every** copy sees
the global parities `cos(phi)` and `sin(phi)`.

| durable copies | phi/pi | full X parity | full YX parity |
|---:|---:|---:|---:|
| 0 | 0.000000 | 1.000000 | 0.000000 |
| 0 | 0.666667 | -0.500000 | 0.866025 |
| 0 | 1.333333 | -0.500000 | -0.866025 |
| 1 | 0.000000 | 1.000000 | 0.000000 |
| 1 | 0.666667 | -0.500000 | 0.866025 |
| 1 | 1.333333 | -0.500000 | -0.866025 |
| 2 | 0.000000 | 1.000000 | 0.000000 |
| 2 | 0.666667 | -0.500000 | 0.866025 |
| 2 | 1.333333 | -0.500000 | -0.866025 |
| 3 | 0.000000 | 1.000000 | 0.000000 |
| 3 | 0.666667 | -0.500000 | 0.866025 |
| 3 | 1.333333 | -0.500000 | -0.866025 |
| 4 | 0.000000 | 1.000000 | 0.000000 |
| 4 | 0.666667 | -0.500000 | 0.866025 |
| 4 | 1.333333 | -0.500000 | -0.866025 |
| 5 | 0.000000 | 1.000000 | 0.000000 |
| 5 | 0.666667 | -0.500000 | 0.866025 |
| 5 | 1.333333 | -0.500000 | -0.866025 |

The audit runs from zero through five redundant copies.  Proper-subsystem,
classical-record and full-fringe residuals are respectively
`2.223e-16`,
`1.116e-16` and
`2.220e-16`.

## Compatibility with the C45 archive

The nontrivial control uses the `F3^3 -> F3` restriction, so `Q` has shape
`(3, 27)` and its adjoint embeds a three-state old archive into
a 27-state uniform extension fiber.  Basis, uniform and complex generic old
states all factor from the route phase.  The unread final archive is identical
for all phases, and a disjoint spectator changes no eraser probability.

This is why the phase cannot signal locally.  It exists only as a correlation
of the complete order record.

## Programme consequence

The existing classical schedule algebra and cap cannot observe or recover the
phase while preserving the durable record; that was already established by
the schedule-pointer and complementarity gates.  Therefore the optional C45
cocycle changes no prediction of the frozen architecture.  It is operationally
superselected.

It could become physical, but only after adding two things:

1. coherent preparation of alternative birth orders, and
2. a completed common-future observer with complementary access to every
   schedule copy, retaining both eraser outcomes.

That is a legitimate conditional quantum-eraser experiment, not a local
growth law and not automatic deletion of history.  The next foundational
choice is now explicit: retain the current phase-zero classical-schedule
branch, or attempt to derive this larger global recovery algebra from the
completed-region observer theory.

## Tests

| test | status |
|---|---:|
| C45_positive_Haar_quantum_prism_certificate_passes | PASS |
| bare_coherent_path_pointer_has_exact_X_and_Y_phase_fringes | PASS |
| cube_root_square_holonomy_changes_the_fringe_by_order_one | PASS |
| X_and_Y_readouts_are_positive_outcome_complete_instruments | PASS |
| computational_schedule_records_are_phase_blind | PASS |
| every_proper_subset_of_a_redundant_order_record_is_phase_blind | PASS |
| one_through_five_durable_copies_leave_the_classical_record_algebra_phase_blind | PASS |
| full_access_to_every_copy_recovers_exact_cosine_and_sine_fringes | PASS |
| the_C45_Q_growth_system_factors_from_the_scalar_path_holonomy | PASS |
| the_unread_geometry_archive_is_independent_of_the_scalar_path_phase | PASS |
| a_disjoint_spectator_does_not_change_the_global_eraser_probability | PASS |
| the_existing_schedule_algebra_obeys_the_prior_complementarity_bound | PASS |
| the_existing_cap_does_not_supply_record_preserving_quantum_erasure | PASS |
| full_quantum_eraser_access_is_priced_as_a_new_completed_region_instrument | PASS |

## Reproduction

```text
python working/support_refoliation_phase_observability_gate.py
```
