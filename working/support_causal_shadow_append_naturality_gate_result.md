# Causal-shadow append naturality gate

## Verdict

**THE INTRINSIC CAUSAL-SHADOW COVER IS NOT A STRICT APPEND FUNCTOR, BUT ITS COMPLETE CECH--CELLULAR ARCHIVE IS A REFOLIATION-COVARIANT HOMOTOPY FUNCTOR. A SINGLE BIRTH CANONICALLY SENDS EACH OLD MAXIMAL SHADOW TO ITSELF OR TO THE NEWBORN SHADOW. FOR DISJOINT BIRTHS, RAW MAPS DIFFER EXACTLY WHEN AN OLD MAXIMUM IS RETIRED BY BOTH PRECURSORS; THE TWO MAPS ARE THEN CONTIGUOUS AND EXPLICITLY CHAIN-HOMOTOPIC. THE INDUCED H1 MAP IS ORDER-INDEPENDENT AND INJECTIVE, SO APPEND GROWTH NEVER ERASES THE DURABLE CONSERVED-FLOW ARCHIVE.**

## The point that matters

The static C43 theorem says that every complete shadow-cover total complex
computes the global Hasse-graph archive.  It did not say how those complexes
transform when the causet grows.  The missing map now exists.

For one append `P -> P+e`, every old maximal event `b` behaves in one of two
ways:

```text
b remains maximal:       U_b -> U_b,
b is in the precursor:   U_b -> U_e.
```

In the second case `J^-(b) subset J^-(e)`, so this is a subordinate map of
graph covers.  It induces a genuine chain map on the complete
Čech--cellular total complex, including every higher-overlap relation.

## Why strict refoliation fails—and why that is harmless

Let two unrelated newborns `e,f` have old precursors `A_e,A_f`.  If an old
maximum `b` lies in both, then

```text
e then f:  U_b -> U_e,
f then e:  U_b -> U_f.
```

The raw cover-coordinate maps are genuinely different.  This is not a
physical order effect: `U_b` lies inside both final cells, so the two maps are
contiguous.  The standard Čech prism gives

```text
F_(e then f) - F_(f then e) = d H + H d.
```

The machine gate solves this equation exactly through total degrees zero and
one for every census square.  Those are precisely the degrees controlling
`H0` and the conserved-flow archive `H1`.  The all-degree version is the same
standard contiguity-prism identity.

Thus the right categorical statement is

```text
causets with append/refoliation
        -> homotopy category of shadow Čech chain complexes
        -> conserved-flow H1 archives.
```

The first arrow is not strict on raw cover representatives.  The composite
physical archive map is strict and order independent.

## Exhaustive finite certificate

| old events | naturally labelled posets | disjoint append squares | noncommuting raw path maps |
|---:|---:|---:|---:|
| 0 | 1 | 1 | 0 |
| 1 | 1 | 4 | 1 |
| 2 | 2 | 25 | 8 |
| 3 | 7 | 238 | 82 |
| 4 | 40 | 3377 | 1184 |

Across all `3645` squares and
`4510` distinct shadow complexes:

- `1275` squares have different raw path maps;
- all and only those with a doubly retired old maximum differ;
- all `1275` differences admit an explicit nonzero chain homotopy;
- every path difference is a boundary on cycles;
- both orders inject the complete old `H1` archive into the final archive;
- every total `H1` equals the global Hasse-graph `H1`.

One smallest nontrivial witness is

```text
old events:             (0, 1, 2, 3)
old relation:           ((0, 2), (0, 3), (1, 2), (1, 3))
precursor of e:         (0, 1, 2)
precursor of f:         (0, 1, 2)
common retired maxima:  (2,)
raw differing entries:  14
old/final H1:           1 / 1
transported H1 rank:    1
```

## What this adds to the programme

This closes the first dynamical part of the cover/comparison gap left by C43.
The intrinsic causal-shadow cover is compatible with append-only growth, but
only after recognizing cover charts as presentation data and chain homotopy
as the correct refoliation equivalence.  Durable incidence memory survives
exactly; changing which maxima are active changes the chart, not the archived
cycle class.

It does **not** yet construct coherent amplitudes between different final
causets.  The next bridge is to lift this homotopy-natural chain transport to
the quotient Hilbert/instrument layer and ask whether the existing `Q` maps
respect the same prism without an added phase cocycle.

## Tests

| test | status |
|---|---:|
| every_intrinsic_shadow_family_covers_the_Hasse_graph | PASS |
| every_single_append_shadow_assignment_is_subordinate | PASS |
| every_single_append_induces_a_chain_map | PASS |
| all_disjoint_append_squares_reach_the_same_named_final_causet | PASS |
| the_two_composite_cover_maps_are_contiguous | PASS |
| normalized_Cech_maps_compose_exactly_along_each_path | PASS |
| raw_cover_maps_are_not_falsely_claimed_to_commute_strictly | PASS |
| raw_order_dependence_occurs_exactly_on_doubly_retired_old_maxima | PASS |
| every_pair_of_disjoint_path_maps_is_chain_homotopic_through_H1 | PASS |
| nontrivial_raw_differences_have_nontrivial_exact_homotopies | PASS |
| all_path_differences_vanish_on_total_H1 | PASS |
| old_durable_H1_is_injected_by_both_append_orders | PASS |
| every_cached_total_differential_squares_to_zero | PASS |
| every_cached_shadow_total_H1_equals_global_Hasse_graph_H1 | PASS |
| source_and_final_per_case_H1_augmentations_agree_with_global_graphs | PASS |

## Reproduction

```text
python working/support_causal_shadow_append_naturality_gate.py
```
