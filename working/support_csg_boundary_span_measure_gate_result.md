# CSG boundary-span measure gate

## Verdict

**BARE CSG DOES NOT SELECT A UNIQUE MEASURE ON C48 BOUNDARY-SPAN SECTORS. IT SELECTS A NORMALIZED, DGC AND PROJECTIVELY CONSISTENT MEASURE ON CAUSET HISTORIES. AFTER A RELABELING-COVARIANT ENDPOINT-PAIR SELECTOR IS DECLARED, ITS SPAN PUSHFORWARD IS AUTOMATICALLY A NORMALIZED CLASSICAL MEASURE AND A DURABLE SPAN RECORD IS EXACTLY CUT CONSISTENT. TWO EQUALLY COVARIANT SELECTORS GIVE DIFFERENT SPAN MEASURES, SO THE SELECTOR IS NEW OBSERVER/STATE DATA. RETAINING THE SPAN RECORD MAKES SECTORS BLOCK DIAGONAL; COHERENT SPAN INTERFERENCE REQUIRES BOTH RECORD ERASURE AND RELATIVE PHASES THAT CSG PROBABILITIES DO NOT SUPPLY.**

## Exact factorization of the question

Once a coupling sequence is chosen, CSG supplies `mu_n(C)` on causet
cylinders.  A comparison query additionally needs a conditional selector
`s(alpha|C)` for an unordered pair of embedded stems.  C48 then sends that
pair to its complete colored boundary span `D(alpha)`.  The induced measure is

```text
nu_n(D)=sum_C mu_n(C) sum_alpha s(alpha|C) 1[D(alpha)=D].
```

This is normalized by the ordinary law of total probability.  If the span is
stored as a durable record, every later CSG transition tensors with identity
on it, so the distribution is exactly independent of the later cut.

The crucial point is that CSG supplies `mu`, not `s`.

## Finite gate

The gate exhausts `1628` transition cases and
`352` isomorphism classes across four positive
CSG coupling families through five events.  Parent normalization, stage
normalization, cut marginalization and DGC all have exact zero residual.

It then compares two normalized relabeling-covariant selectors:

1. uniform weight on every admissible incomparable nonisomorphic stem pair;
2. weight `2^(|P|+|P'|)` on the same pair set.

| coupling family | five-event causets | span sectors | selector TV distance | largest fresh-reselection shift |
|---|---:|---:|---:|---:|
| percolation_1_5 | 357 | 233 | 0.360084 | 0.925926 |
| percolation_7_10 | 357 | 233 | 0.292524 | 0.630979 |
| percolation_7_5 | 357 | 233 | 0.176671 | 0.383703 |
| generic_positive | 357 | 233 | 0.331602 | 0.717455 |

Both selectors are fully covariant and their durable records are cut
consistent, but their positive total-variation separation proves that bare
CSG does not choose one.  Applying a selector afresh after growth also changes
the distribution; that is a new query, not transport of the old record.

## Classical versus coherent span sums

With a retained orthogonal span record, weighting the complete C47 instrument
for each sector gives a normalized block-diagonal classical mixture.  Relative
span phases are exactly invisible.

Conditioning on two positive sectors in the `percolation_7_10` measure gives
the same retained density matrix for all three phase controls, while a
complete complementary eraser reads:

| relative phase | eraser `+` | eraser `-` |
|---:|---:|---:|
| 0.000000 | 1.000000000 | 0.000000000 |
| 2.094395 | 0.250000000 | 0.750000000 |
| -2.094395 | 0.250000000 | 0.750000000 |

Thus square-rooting the CSG probabilities does not finish a coherent theory.
One must additionally choose relative phases and add a nonclassical operation
that erases every durable span record.

## Conclusion

The existing growth law derives history weights, not a unique distribution
over comparison questions.  After a query/selector is supplied, its span
measure is classical, normalized and cut consistent.  Coherent comparison of
different spans remains evaluation-state and observer-algebra data.

## Tests

| test | status |
|---|---:|
| C48_boundary_span_sector_certificate_passes | PASS |
| every_CSG_parent_transition_law_is_exactly_normalized | PASS |
| CSG_path_weights_obey_discrete_general_covariance | PASS |
| both_endpoint_pair_selectors_are_normalized_and_relabeling_covariant | PASS |
| every_declared_selector_pushforward_is_a_normalized_span_measure | PASS |
| a_retained_span_record_is_exactly_cut_consistent | PASS |
| two_covariant_selectors_induce_distinct_span_measures | PASS |
| fresh_reselection_at_a_later_cut_is_not_identity_transport_of_the_old_record | PASS |
| CSG_probabilities_do_not_select_the_endpoint_pair_selector | PASS |
| orthogonal_span_records_remove_all_relative_phase_dependence | PASS |
| a_coherent_span_eraser_can_read_an_extra_relative_phase | PASS |
| complete_eraser_outcomes_remain_normalized | PASS |
| coherent_span_amplitudes_are_not_promoted_to_CSG_law_data | PASS |
| no_unique_boundary_span_measure_is_claimed_without_a_selector | PASS |

## Reproduction

```text
python working/support_csg_boundary_span_measure_gate.py
```
