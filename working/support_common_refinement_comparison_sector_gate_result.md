# Common-refinement comparison-sector gate

## Verdict

**COMMON-REFINEMENT INVARIANCE IS EXACT, BUT K IS NOT THE COMPLETE CAUSAL SECTOR LABEL. TWO FINITE COMMON-FUTURE COSPANS OVER FIXED ENDPOINTS ADMIT A COMMON STEM REFINEMENT EXACTLY WHEN THEIR INDUCED BOUNDARY SPANS AGREE (UP TO AN ENDPOINT-COMPATIBLE ISOMORPHISM); FREE AMALGAMATION THEN SUPPLIES THE REFINEMENT. THE POSITIVE-HAAR OPERATOR FACTORS THROUGH THE SPAN'S SUBDIRECT H^1 RELATION AND IS FAITHFUL ON THAT LINEAR RELATION, BUT IT FORGETS CYCLE-BLIND CLASSICAL OVERLAP DATA. THUS K CLASSIFIES COHOMOLOGICAL COMPARISON SECTORS, WHILE THE FULL CAUSAL SECTORS ARE BOUNDARY-SPAN SECTORS.**

## Exact factorization

For a cospan `P->R<-P'`, let

```text
D = im(P) union im(P') subset R
```

with its two endpoint maps.  Because both endpoint images are downsets, `D`
is a downset.  C47 future invariance immediately gives

```text
K_R(P,P') = K_D(P,P').
```

The operator factors as

```text
D -> L_D=im[H^1(D)->H^1(P)+H^1(P')] -> K_D,
```

and the positive-Haar matrix has support exactly `L_D`.  Thus `K` faithfully
recovers the full subdirect linear relation in fixed endpoint charts.  The
shared dimension controls rank but does not by itself control the operator.

## Common-refinement theorem

Two finite cospans over fixed endpoints admit a common injective stem
refinement exactly when their colored boundary spans are isomorphic over the
endpoints.  Necessity follows because a common order embedding preserves all
endpoint equalities and order relations.  For sufficiency, take disjoint
copies of the two apices outside their common span and freely amalgamate them
along that span.  Since the span is a downset, no cross-branch relation is
created and both original apices remain downsets.

Therefore every compatible refinement preserves the full `K`, not merely its
rank.  Conversely, equality of `K` is not sufficient for causal refinability.

## The decisive negative control

Take two fixed singleton endpoints.  One boundary span identifies their
images and has one event; another keeps the images distinct and has two
events.  Both have trivial `H^1` and the same `1 x 1` operator `K=(1)`.  But a
common injective refinement would have to preserve both equality and
inequality of the endpoint images, which is impossible.

Hence the full causal sectors are boundary-span sectors.  `K` classifies the
cohomological comparison sector inside them and deliberately forgets
cycle-blind causal overlap information.

## Exhaustive finite checks

| final events | naturally labelled causets | endpoint boundary spans | refinement legs |
|---:|---:|---:|---:|
| 2 | 2 | 0 | 0 |
| 3 | 7 | 9 | 9 |
| 4 | 40 | 274 | 395 |
| 5 | 357 | 8569 | 17002 |

The causet census checks `17406`
refinement legs over `8852` inequivalent
incomparable endpoint spans, including
`1111` genuinely incomparable
apex pairs.  Every full operator and shared-dimension comparison is exact.

The independent linear census exhausts
`107` subdirect `F3` relations through two
trits per endpoint.  Operator support recovers every relation with no
collisions, while equal-rank distinct-operator controls occur already for two
one-cycle endpoints.

## Interpretation

The remaining law/state problem is narrower than before.  It is not a free
normalization or phase for each pair of boundaries.  One must select or sum
over inequivalent **boundary spans**.  Once a span is fixed, its positive-Haar
comparison is rigid and survives all later common growth.

## Tests

| test | status |
|---|---:|
| C47_common_future_comparison_certificate_passes | PASS |
| every_compatible_causet_refinement_preserves_the_full_K_operator | PASS |
| every_compatible_causet_refinement_preserves_shared_cycle_dimension | PASS |
| the_census_contains_genuinely_branching_common_apices | PASS |
| the_free_amalgam_is_a_poset_and_both_apices_are_stems | PASS |
| free_amalgamation_over_one_boundary_span_preserves_K | PASS |
| the_positive_Haar_operator_support_recovers_the_full_linear_relation | PASS |
| distinct_subdirect_linear_relations_never_give_the_same_positive_Haar_K | PASS |
| all_subdirect_relations_obey_the_shared_dimension_rank_law | PASS |
| shared_dimension_alone_does_not_classify_fixed_chart_operators | PASS |
| equal_K_does_not_imply_a_common_causal_refinement | PASS |
| full_refinement_sectors_are_boundary_spans_not_bare_K_operators | PASS |
| no_cospan_selection_or_sum_is_claimed | PASS |

## Reproduction

```text
python working/support_common_refinement_comparison_sector_gate.py
```
