# Causal-shadow quantum prism-lift gate

## Verdict

**THE C44 HOMOTOPY FUNCTOR HAS AN EXACT QUANTUM LIFT IN THE DECLARED COUNTING/HAAR BRANCH. DUAL H1 RESTRICTION AND NORMALIZED PUSHFORWARD GIVE COISOMETRIES Q THAT COMPOSE STRICTLY, AGREE FOR BOTH DISJOINT BIRTH ORDERS, COMPLETE TO POSITIVE INSTRUMENTS, AND GIVE IDENTICAL NONDIAGONAL EFFECTS. NO NEW PHASE IS NEEDED IN THIS BRANCH. HOWEVER, CHAIN HOMOTOPY AND TRIPLE COHERENCE ALONE DO NOT FORBID A SCALAR PROJECTIVE APPEND COCYCLE; ITS REMOVAL USES THE EXISTING POSITIVE COUNTING-CONE/CROSS-CONTEXT Q CONVENTION.**

## Quantum lift

C44 gives an injective append map

```text
i:H1(old)->H1(new).
```

Dualization gives a canonical surjective restriction of holonomy characters

```text
r=i^*:H^1(new)->H^1(old).
```

With the already declared counting/Haar metric, define

```text
Q_r|x> = |r(x)>/sqrt(|ker r|).
```

Then `Q_r Q_r^*=I`.  Its adjoint is the coherent uniform extension over every
new holonomy compatible with the old record.  For surjections, kernel sizes
multiply under composition, so

```text
Q_r Q_s = Q_(r s).
```

Because C44's two birth orders induce the same `H1` inclusion, their dual
restrictions and their complete `Q` operators are literally identical—not
merely equal as channels.

The yes branch completes without postselection by retaining
`I-Q^*Q` as a complementary outcome.  Every instrument normalizes, and a
non-diagonal Fourier rank-one effect pulls back identically along both paths.

## Exhaustive certificate

The gate reuses all `3645` C44 append squares and
`4510` intrinsic shadow complexes.  The largest
final cycle rank is `4`, so the
largest tested holonomy Hilbert space has dimension
`81`.  All coordinate inclusions,
dual restrictions, coisometries, sequential/direct compositions, completed
instruments and non-diagonal effect squares pass exactly (floating residuals
below `1e-10`).

One nontrivial representative has

```text
old/final H1 dimensions:       1 / 3
new holonomy kernel dimension: 2
Q matrix shape:                (3, 27)
path residual:                 0.000e+00
instrument residual:           4.441e-16
```

## Phase classification

There are two different statements.

First, covariance with all `H^1` translations removes label-dependent phases.
The explicit `F3^2 -> F3` control exhausts
`19683` cube-root phase functions;
exactly `3` survive, the
three constant phases.

Second, scalar phases per append comparison are not killed by chain homotopy
or triple coherence alone.  Assigning a cube-root phase to each adjacent
birth swap gives a nontrivial two-birth square holonomy, while both sides of
the three-birth braid acquire the same phase.  Endpoint rephasings cannot
remove a closed-square holonomy.  Thus a projective append cocycle is possible
as extra comparison data.

The current positive counting-cone branch already makes every `Q` entry real
and nonnegative, and the independent cross-context theorem pins its phase to
zero.  Therefore no new phase is needed **inside the adopted branch**.  The
stronger statement “CST chain homotopy uniquely forbids every projective
phase” is false.

## Programme consequence

The classical comparison gap and its minimal quantum lift are now closed on
the intrinsic shadow/Haar branch.  What remains is not another local map.  It
is selection: derive the counting-positive branch from deeper dynamics, or
construct a physical coherent superposition of refoliations capable of
measuring the otherwise optional projective cocycle.  Comparison between
inequivalent final causets and the continuum limit remain open.

## Tests

| test | status |
|---|---:|
| C44_classical_homotopy_naturality_certificate_passes | PASS |
| all_disjoint_squares_reach_the_same_named_final_causet | PASS |
| both_H1_coordinate_paths_equal_literal_direct_inclusion | PASS |
| every_old_H1_archive_injects_into_the_final_archive | PASS |
| every_dual_holonomy_restriction_is_surjective | PASS |
| dual_restrictions_compose_along_both_orders | PASS |
| normalized_Haar_Q_composes_exactly_along_both_orders | PASS |
| the_two_quantum_Q_path_maps_are_identical | PASS |
| every_direct_Q_is_a_coisometry | PASS |
| every_Q_has_an_outcome_complete_positive_instrument | PASS |
| a_non_diagonal_Fourier_effect_is_refoliation_independent | PASS |
| translation_covariance_removes_label_dependent_Q_phases | PASS |
| triple_braid_coherence_alone_does_not_remove_scalar_projective_holonomy | PASS |
| the_existing_positive_cross_context_Q_branch_selects_zero_phase | PASS |
| phase_uniqueness_is_not_attributed_to_chain_homotopy_alone | PASS |

## Reproduction

```text
python working/support_causal_shadow_quantum_prism_lift_gate.py
```
