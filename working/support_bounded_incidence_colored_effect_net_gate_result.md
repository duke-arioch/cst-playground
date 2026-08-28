# Bounded-incidence colored effect-net gate

## Verdict

**CONSTRUCTIVE ALL-DEPTH PASS.**  A different refinement law gives a rigorous
uniform compatibility window.  Properly color the bridge-support graph with
`k` colors, choose one color uniformly, measure every mutually disjoint bridge
of that color, and publish fair independent records on all other supports.
Every bridge marginal is exactly the unsharp effect with `mu=1/k`.

This is not a proof about the recursive Jordan family.  The two laws differ by
max residual `0.005467` on the four-record path at the
same strength.  It is a new colored scheduling law.

## All-depth theorem

For a fixed proper palette:

1. effects within a color have disjoint support and commute;
2. each color branch is therefore a product of positive binary effects and
   positive fair-record scalars;
3. averaging the branches is positive and normalized;
4. a given record is measured in one of `k` branches and fair in `k-1`, giving
   `mu=1/k`; and
5. summing a forgotten record removes its measured or fair factor exactly, so
   append/restriction cylinders close without recoloring.

The proof is independent of path length.  Dense controls are:

| records | tops | minimum eigenvalue | normalization | marginal residual |
|---:|---:|---:|---:|---:|
| 1 | 2 | 2.500e-01 | 0.000e+00 | 0.000e+00 |
| 2 | 3 | 4.735e-03 | 0.000e+00 | 0.000e+00 |
| 3 | 4 | 1.244e-03 | 0.000e+00 | 0.000e+00 |
| 4 | 5 | -2.069e-16 | 0.000e+00 | 0.000e+00 |

The four-to-three-record restriction residual is
`0.000e+00`.  Label and path-reflection covariance also pass.

## Bounded incidence

For a completed finite simple support graph of maximum incidence `Delta`, a
proper edge coloring needs at most `Delta+1` colors.  Hence

```text
mu >= 1/(Delta+1).
```

For append-only coloring without recoloring, a new edge conflicts with at most
`2(Delta-1)` existing edge colors.  A permanent palette of `2Delta-1` colors
therefore guarantees

```text
mu >= 1/(2Delta-1).
```

This is the precise connection to durable memory and bounded incidence: a
permanent color is a monotone support-register decoration, and bounded local
conflict keeps the quantum publication strength from vanishing with universe
size.

## First branching support

Three bridges sharing one central top require three colors.  Their symmetric
colored POVM is positive and normalized, has exact `mu=1/3` marginals, and is
covariant under leaf permutations.  It retains maximum geometry TV
`0.018566`.  The path law at `mu=1/2` retains TV
`0.027849`, including equal-`s` TV `0.002005`.

Thus branching does not destroy compatible noncommutative sourcing.  It
reduces the guaranteed strength according to local incidence.

## Gates

| test | status |
|---|---|
| path_color_classes_are_commuting | PASS |
| colored_path_effects_are_positive_and_normalized | PASS |
| every_path_record_has_exact_mu_one_half_marginal | PASS |
| fixed_palette_path_law_is_append_restriction_consistent | PASS |
| path_law_is_label_and_reflection_covariant | PASS |
| colored_law_is_distinct_from_recursive_Jordan_law | PASS |
| three_branch_star_has_positive_normalized_mu_one_third_law | PASS |
| star_law_is_label_and_leaf_permutation_covariant | PASS |
| nonzero_noncommutative_geometry_signal_survives_coloring | PASS |

| diagnostic | value |
|---|---:|
| maximum_same_color_path_commutator | 0.000000e+00 |
| minimum_tested_path_effect_eigenvalue | -2.068889e-16 |
| maximum_path_normalization | 0.000000e+00 |
| maximum_path_mu_one_half_marginal | 0.000000e+00 |
| path_append_restriction | 0.000000e+00 |
| path_label_invariance | 0.000000e+00 |
| path_reflection_covariance | 0.000000e+00 |
| colored_vs_recursive_Jordan | 5.467189e-03 |
| star_minimum_effect_eigenvalue | 3.548515e-03 |
| star_normalization | 0.000000e+00 |
| star_mu_one_third_marginal | 0.000000e+00 |
| star_label_invariance | 0.000000e+00 |
| star_leaf_permutation_covariance | 0.000000e+00 |
| path_retained_maximum_whole_geometry_TV | 2.784869e-02 |
| path_retained_same_s_whole_geometry_TV | 2.005106e-03 |
| star_retained_maximum_whole_geometry_TV | 1.856580e-02 |

## Consequence

We now have two distinct path laws:

```text
recursive Jordan net    stronger finite-depth signal; infinite positivity open
colored schedule net    mu=1/2 path theorem; bounded-incidence theorem
```

The colored construction solves existence, not selection.  Its remaining
foundational question is whether append-only CST growth can generate the
permanent coloring covariantly and whether the color scheduling coin satisfies
register-aware Bell causality.  Passing that gate would turn bounded incidence
plus durable decoration into a rigorous CST-to-quantum compatibility
mechanism rather than a post-selected graph coloring.
