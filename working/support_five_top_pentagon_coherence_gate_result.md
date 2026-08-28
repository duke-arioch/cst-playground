# Five-top pentagon/coherence gate

## Verdict

**PENTAGON PASS / POSITIVITY PASS / INSTRUMENT FAIL.**  All five recursive
Jordan bracketings define the same sixteen-outcome five-top effect law.  The
common law remains positive at nonzero strength and has both four-top end
contexts as exact marginals.  Local Lüders collapse still does not glue.

## The pentagon closes analytically

For four ordered effects `A,B,C,D`, the five vertices of the Stasheff pentagon
are

```text
(((A o B) o C) o D)       ((A o (B o C)) o D)
((A o B) o (C o D))       A o ((B o C) o D)
A o (B o (C o D))
```

Every pentagon edge is one reassociation `(X o Y) o Z = X o (Y o Z)`.
On the path, `X` and `Z` occupy separated intervals, so they commute and the
Jordan associator vanishes.  The numerical tensor check is:

| mu | maximum five-bracketing residual |
|---:|---:|
| 0.00 | 0.000e+00 |
| 0.10 | 2.776e-17 |
| 0.35 | 2.776e-17 |
| 0.60 | 2.776e-17 |
| 0.75 | 1.388e-17 |
| 1.00 | 2.776e-17 |

This argument extends to every binary bracketing of an arbitrary path: path
grouping coherence is now an all-depth theorem, not another numerical gate.

## Positivity remains nontrivial

Associativity does not imply that the common effects are positive.  The
five-top positivity threshold is `mu*=0.755781272`.  At the interior value
`mu=0.748223459`, the minimum effect eigenvalue is
`1.011e-04` and normalization residual is
`2.220e-16`.  Increasing `mu` by `1e-6` above the threshold
produces minimum eigenvalue `-1.294e-08`.

| tops | adjacent records | positivity threshold |
|---:|---:|---:|
| 2 | 1 | 1.000000000 |
| 3 | 2 | 0.846088969 |
| 4 | 3 | 0.783270524 |
| 5 | 4 | 0.755781272 |

The five-top window retains `96.49%` of the
four-top threshold.  The sequence is decreasing, but it is not collapsing
rapidly.  Its large-depth limit is now the load-bearing path question.

Both four-top context marginals are exact to
`5.551e-17`.  The test strength
retains `74.82%` of the sharp pair signal, maximum
whole-geometry TV `0.041674`, and equal-`s` TV
`0.003001`.

## Collapse remains contextual

For the coherent-uniform invariant phase, forgetting an end record after the
global five-top Lüders update differs from the corresponding four-top Lüders
branch by trace-distance witness `0.027862`.  The
probability net glues; the context collapse maps do not.

## Gates

| test | status |
|---|---|
| all_five_Stasheff_pentagon_bracketings_agree | PASS |
| five_top_recursive_POVM_has_nonzero_positivity_window | PASS |
| representative_POVM_is_positive_and_normalized | PASS |
| sampled_interval_to_threshold_is_positive | PASS |
| threshold_is_detected_by_a_negative_control_above_it | PASS |
| both_four_top_contexts_are_exact_effect_marginals | PASS |
| five_top_law_is_label_and_reflection_covariant | PASS |
| nonzero_geometry_signal_survives_the_pentagon | PASS |
| global_Lueder_update_does_not_reproduce_four_top_context_instruments | PASS |

| diagnostic | value |
|---|---:|
| maximum_pentagon_bracketing_residual | 2.775558e-17 |
| five_top_positivity_threshold | 7.557813e-01 |
| four_top_positivity_threshold | 7.832705e-01 |
| threshold_retention_from_four_to_five_tops | 9.649045e-01 |
| representative_mu | 7.482235e-01 |
| representative_minimum_effect_eigenvalue | 1.010618e-04 |
| normalization | 2.220446e-16 |
| left_four_top_effect_marginal | 2.775558e-17 |
| right_four_top_effect_marginal | 5.551115e-17 |
| label_invariance | 4.163336e-17 |
| reflection_covariance | 2.775558e-17 |
| above_threshold_negative_control | -1.293557e-08 |
| left_four_top_Lueder_marginal_witness | 2.786152e-02 |
| right_four_top_Lueder_marginal_witness | 2.786152e-02 |
| retained_maximum_whole_geometry_TV | 4.167409e-02 |
| retained_same_s_whole_geometry_TV | 3.000535e-03 |

## Consequence

The result removes one major uncertainty:

```text
recursive Jordan grouping on path supports    coherent at every depth
positive effect window                        certified through five tops
local/context Lüders instrument gluing         rejected again
```

We should not run a six-top associativity census; the analytical path theorem
already settles it.  The next useful work is to derive or efficiently compute
the large-depth positivity limit.  In parallel conceptually, the first
branching support graph is the real coherence stress test because its outer
subproducts need not be disjoint.  Those two gates distinguish a scalable
one-dimensional/context-chain source from a genuinely causet-wide effect net.
