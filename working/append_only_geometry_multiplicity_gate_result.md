# Geometry multiplicity under the append-only Hesse boundary read

## Decision

The decisive geometry-interference gate is negative for the present architecture, for a structural reason rather than a failed fit:

\[
\boxed{
\text{derived quantum boundary interference: yes}
\qquad
\text{derived cross-geometry interference: no.}
}
\]

The three-chain and two-parent V are nonisomorphic fillings with the same closed 81-state boundary ledger and the same terminal Hesse quotient.  The retained append construction gives a normalized, strongly positive two-outcome history process.  It reproduces the exact Hesse boundary interference `-1/27`, while every cross-filling entry is exactly zero.

A common neutral append preserves this result with exact cylindrical pullback.  The new append-only ledger has therefore not supplied the missing filling comparison.

## Exact results

| terminal outcome | probability | within-geometry boundary interference | geometry off-diagonal | minimum eigenvalue |
|---|---:|---:|---:|---:|
| Hesse | -7.81980816905e-18 | -0.037037037037 | 0 | -4.33e-18 |
| complement | 1 | 0.037037037037 | 0 | -8.7e-18 |

The two outcomes sum to `1`.  The full geometry-multiplicity commutator is `0`.

## Multiplicity theorem

When two fillings induce the same physical boundary representation,

\[
\mathcal H_{\rm retained}
\cong\mathbb C^2_{\rm geometry}\otimes\mathcal H_{\rm boundary}.
\]

Every already-derived closure, Čech, top-covariance, and Hesse operator has the form

\[
I_{\rm geometry}\otimes A_{\rm boundary}.
\]

Its commutant therefore contains the full `M2` algebra on the geometry multiplicity.  No equation written only in the derived boundary algebra can choose a filling superposition or its relative phase.  Equal boundary data provide equivalent representations, not an identification of the interiors.

This statement extends immediately to `r` fillings: the invisible multiplicity algebra is `M_r`.

## One-append cylinder

A three-valued boundary-neutral append was retained as an orthogonal record.  Coarse-graining that record gives

- history-kernel pullback residual: `6.02e-36`;
- probability residual: `2.22e-16`; and
- minimum extended eigenvalue: `-1.71e-18`.

Appending a common future top also leaves the two causal fillings nonisomorphic.  Cylinder consistency transports the zero rather than creating a cross term.

## The first genuine comparison opportunity

The complete naturally labelled poset census separates an arbitrary boundary eraser from an actual causal convergence:

| final events | appends from each three-event parent | naturally labelled posets exhausted | unlabelled common futures |
|---:|---:|---:|---:|
| 4 | 1 | 40 | 0 |
| 5 | 2 | 357 | 1 |

There is no shared one-birth child, but there is a shared five-event future after two births.  One explicit witness has relations

`((0, 1), (0, 3), (0, 4), (1, 4), (2, 3))`.

The chain deletion path is `(3, 2)`; the V deletion path is `(4, 1)`. Reversing those deletions gives two real growth paths into one final causet.  A transfer overlap through that common child can act on geometry multiplicity without postulating a boundary eraser.  It is dynamics, not boundary algebra.

## Coherent filling-map control

For comparison, project the two geometry flags onto

\[
|r_j\rangle=(|C\rangle+\omega^j|V\rangle)/\sqrt2.
\]

Each choice is a positive effect, has a positive complementary outcome, and is equally compatible with every boundary symmetry.  Nevertheless:

| phase index | selected probability | Re geometry cross term | Im geometry cross term | minimum eigenvalue |
|---:|---:|---:|---:|---:|
| 0 | 1 | 0.25 | -4.60517e-19 | -1.13e-17 |
| 1 | 0.25 | -0.125 | -0.216506 | -1.59e-17 |
| 2 | 0.25 | -0.125 | 0.216506 | -1.91e-17 |

The selected probability range is `0.75`. Thus a filling eraser can create an order-one geometry signal, but its phase is precisely the unselected `U(2)` datum.  This is additional boundary dynamics, not a consequence of CST, incidence conservation, closure, or the Hesse quotient.

## Premortem and checks

The potentially smuggled assumption was found and isolated before the calculation: identifying the two fillings is not implied by their equal boundary representation.  The eraser appears only as a negative control.

| check | result |
|---|---|
| `fillings_are_nonisomorphic` | PASS |
| `one_common_append_does_not_identify_fillings` | PASS |
| `no_one_append_common_child_exists` | PASS |
| `two_append_common_future_exists` | PASS |
| `terminal_effects_form_complete_binary_instrument` | PASS |
| `retained_history_kernels_are_strongly_positive` | PASS |
| `retained_process_is_normalized` | PASS |
| `derived_boundary_read_has_zero_geometry_off_diagonal` | PASS |
| `quantum_boundary_interference_remains_nonzero` | PASS |
| `full_geometry_multiplicity_algebra_commutes_with_boundary_reads` | PASS |
| `top_covariance_does_not_break_multiplicity` | PASS |
| `one_append_cylinder_pullback_is_exact` | PASS |
| `one_append_preserves_strong_positivity` | PASS |
| `one_append_preserves_probabilities` | PASS |
| `coherent_geometry_comparisons_are_positive_and_complete` | PASS |
| `coherent_geometry_comparison_phase_is_unselected` | PASS |

## Consequence

The current model should still be classified as classical stochastic causal geometry with a genuine quantum relational boundary/process sector.  The new closed-sector theorem explains the nonlocality of that sector, but it does not turn boundary equivalence into filling interference.

The next missing principle is now exact:

> A physical filling-comparison functor must act nontrivially on the geometry multiplicity space, fix its phase, and remain natural under append cylinders and register-aware spectators.

Searching another boundary-only operator cannot solve this, because the multiplicity commutant theorem rules out selection by that entire algebra. The minimal next test is instead the two-step transfer through the five-event common future found above.

Overall gate: **PASS**.
