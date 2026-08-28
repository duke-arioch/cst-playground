# Four-top associative refinement gate

## Verdict

**EFFECT-LEVEL PASS / INSTRUMENT-LEVEL FAIL.**  The contextual bridge law does
extend from three to four tops as a grouping-independent POVM.  This is the
first genuine gluing result for the noncommutative source, but it does not make
the Lüders collapse maps local or reusable.

## Why associativity works

Let `F12_a`, `F23_b`, and `F34_c` be the three adjacent unsharp bridge effects
and let `X o Y=(XY+YX)/2`.  The two candidates are

```text
H_left(a,b,c)  = (F12_a o F23_b) o F34_c
H_right(a,b,c) = F12_a o (F23_b o F34_c).
```

Their Jordan associator is controlled by the commutator of the two outer
effects.  Because `F12_a` and `F34_c` have disjoint support, that commutator is
zero.  The equality is therefore structural, not a fit:

| mu | max left/right residual |
|---:|---:|
| 0.00 | 0.000e+00 |
| 0.10 | 2.776e-17 |
| 0.35 | 2.776e-17 |
| 0.60 | 2.776e-17 |
| 0.75 | 1.388e-17 |
| 1.00 | 2.776e-17 |

Summing over `c` gives the `(123)` three-top Jordan law; summing over `a` gives
the `(234)` law.  Both marginal residuals are below numerical tolerance.

## Positivity and retained signal

The recursive common refinement is positive up to
`mu*=0.783270524`.  The three-top threshold was
`0.846088969`, so the four-top gate retains
`92.58%` of that allowed
unsharpness.  At `mu=0.775437819`, the minimum effect eigenvalue is
`3.803e-04`.

The pair response retains `77.54%` of the sharp signal.
The inherited maximum whole-geometry TV is `0.043190`;
the equal-one-top-`s` control remains nonzero at
`0.003110`.

## What does not glue

If the eight global effects are implemented by their Lüders square roots and
one record is forgotten, the resulting branch map is not the corresponding
three-top Lüders branch.  The invariant-state witnesses are
`0.036821` for context `(123)` and
`0.036821` for `(234)`.

Thus the statistics form a coherent overlap net at this depth, while collapse
remains a whole-context operation.  Compatible effect marginals are not
compatible instruments.

There is also genuine residual law freedom.  The fully symmetrized six-order
triple product is another common refinement in its own positivity window
(`mu*=0.761262700`), and it differs from the recursive law by
`2.544022e-04` at the representative strength.
Associativity gives a distinguished recursive candidate; the marginals alone
do not prove uniqueness.

## Gates

| test | status |
|---|---|
| recursive_Jordan_groupings_agree_on_the_four_top_chain | PASS |
| recursive_refinement_has_nonzero_positivity_window | PASS |
| representative_refinement_is_positive_and_normalized | PASS |
| four_top_refinement_has_both_three_top_effect_marginals | PASS |
| four_top_refinement_is_label_and_reflection_covariant | PASS |
| nonzero_geometry_signal_survives_four_top_refinement | PASS |
| global_Lueder_update_does_not_reproduce_context_Lueder_instruments | PASS |
| common_refinement_is_not_fixed_by_marginals_alone | PASS |

| diagnostic | value |
|---|---:|
| maximum_left_vs_right_grouping_residual | 2.775558e-17 |
| recursive_positivity_threshold | 7.832705e-01 |
| three_top_positivity_threshold | 8.460890e-01 |
| threshold_retention_from_three_to_four_tops | 9.257543e-01 |
| representative_mu | 7.754378e-01 |
| representative_minimum_effect_eigenvalue | 3.802710e-04 |
| normalization | 2.220446e-16 |
| context123_effect_marginal | 5.551115e-17 |
| context234_effect_marginal | 5.551115e-17 |
| label_invariance | 5.551115e-17 |
| reflection_covariance | 2.775558e-17 |
| context123_Lueder_marginal_witness | 3.682142e-02 |
| context234_Lueder_marginal_witness | 3.682142e-02 |
| fully_symmetric_alternative_threshold | 7.612627e-01 |
| recursive_vs_fully_symmetric_refinement | 2.544022e-04 |
| fully_symmetric_minimum_eigenvalue_at_representative | -7.966877e-04 |
| retained_maximum_whole_geometry_TV | 4.318986e-02 |
| retained_same_s_whole_geometry_TV | 3.109670e-03 |

## Consequence

This line is still alive and is now sharper:

```text
pair source
  -> three-top contextual joint statistics
  -> four-top associative effect refinement       PASS
  -> context-independent local Lüders updates      FAIL
```

The natural next test is the five-top pentagon/coherence gate.  Four tops pass
because the outer supports are disjoint; five tops are the first place where
different multi-step bracketings can probe whether that cancellation extends
to a genuine effect net or was only a one-square success.  State update should
be tested as a global class-operator/evaluation rule, not assumed to inherit
from local Lüders maps.
