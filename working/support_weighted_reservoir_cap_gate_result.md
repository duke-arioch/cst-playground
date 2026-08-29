# Weighted-reservoir common-future cap gate

## Verdict

**EXTERNAL CPTP CAP PASS / STRONG DURABLE-SELECTOR COHERENCE FAIL.**

The continuous-priority edge mode is unnecessary. Exchangeability uniquely
fixes a weighted reservoir cap: when blocks of `n` and `m` atomic records meet
at a common future, choose the first representative with probability
`n/(n+m)` and the second with probability `m/(n+m)`, then carry count `n+m`.

After internal selector coins are marginalized, this cap is exactly
associative, permutation covariant, CPTP for arbitrary correlated carriers,
and preserves the record-feedback coupling `gamma`. If every selector coin is
retained as a public durable record, the strong record-resolved pentagon does
not close.

## Why the weights are forced

Every atomic record in a completed region must be exchangeable. A left block
with `n` leaves therefore has total selection probability `n/(n+m)` among
`n+m` leaves. This determines the binary law uniquely. Its associativity
identity is

```text
[n/(n+m)] [(n+m)/(n+m+k)] = n/(n+m+k).
```

Exhausting every binary bracketing through seven leaves gives the exact uniform
law on leaves:

| leaves | Catalan bracketings |
|---:|---:|
| 1 | 1 |
| 2 | 1 |
| 3 | 2 |
| 4 | 5 |
| 5 | 14 |
| 6 | 42 |
| 7 | 132 |

A size-blind fair merge fails already for a two-leaf block plus one singleton:
it gives `(1/4,1/4,1/2)` instead of `(1/3,1/3,1/3)`, at TV
`0.166667`.

## Universal carrier coarse-graining

For block sizes `n_i`, the carrier cap is

```text
R(rho) = sum_i n_i Tr_(not i)(rho) / sum_i n_i.
```

This is a convex mixture of partial traces and hence CPTP. Unlike the iid
priority construction, it applies to an arbitrary correlated fine carrier and
does not require an inverse broadcasting map. On a random tripartite carrier,
the two bracketings agree with the direct cap to residual
`5.551e-17`.

The selected record has the corresponding weighted mean. Because the geometry
kernel is affine in the binary record, coarse feedback agrees exactly with the
weighted fine mixture and retains the same `gamma`, with residual
`5.551e-17`. Fine-disjoint Lüders births
remain refoliation covariant before the common future to
`1.735e-18`.

## External versus strong coherence

For three leaves, the two bracketings produce the same external final-record
law `(1/3,1/3,1/3)`. After marginalizing their internal selector coins, cap TV
is exactly zero.

If the provisional selector outcomes are themselves public durable records,
the natural traces `(first winner, final winner)` differ between bracketings.
Their record-resolved TV is

```text
0.666667 = 2/3.
```

Thus the reservoir cap is a valid effective regional coarse-graining, not a
strong equality of microscopic record algebras. The fine theory may retain the
coin history inside the completed region, but the coarse boundary algebra must
marginalize it.

## Memory price

No random priority key is needed. The sufficient state is `(count,
representative record, representative carrier)`. The count is additive and is
the number of atomic record-producing events in the causal read region, so it
can be recomputed from the immutable log. It nevertheless grows without bound
and requires `O(log n)` bits or regional-volume read access.

The priority problem has therefore been replaced, not erased:

```text
priority cap    exact pathwise associativity, unbounded unique key;
reservoir cap   exact external CPTP associativity, unbounded count and
                marginalized internal selector coins.
```

## Consequence

This is a better scalable semiclassical block law than the priority model. It
works for arbitrary fine quantum carriers in the coarse-graining direction and
derives its probabilities from exchangeability. But it makes the observable
algebra explicit: local microscopic records and coarse completed-region records
are not the same algebra.

That distinction is likely fundamental rather than a defect. Quantum field
theory and statistical mechanics also coarse-grain by discarding internal
records. What remains unproved is whether CST itself selects this regional
observable hierarchy and whether the resulting large-scale geometry has a
continuum metric/dynamics.

## Gates

| test | status |
|---|---|
| exchangeability_uniquely_forces_n_over_n_plus_m_selection_weights | PASS |
| weighted_reservoir_merge_is_exactly_associative_for_all_tested_block_sizes | PASS |
| all_Catalan_bracketings_through_seven_leaves_give_the_uniform_leaf_law | PASS |
| external_reservoir_cap_is_leaf_permutation_covariant | PASS |
| size_blind_fair_merge_is_correctly_rejected_for_unequal_blocks | PASS |
| reservoir_carrier_output_is_positive_and_normalized_on_arbitrary_correlated_input | PASS |
| reservoir_carrier_cap_is_associative_on_arbitrary_correlated_input | PASS |
| reservoir_cap_is_universal_CPTP_coarse_graining_without_quantum_broadcast | PASS |
| record_mean_and_after_cap_feedback_preserve_the_same_gamma | PASS |
| fine_disjoint_births_remain_refoliation_covariant_before_the_cap | PASS |
| external_final_record_pentagon_closes_after_marginalizing_selector_coins | PASS |
| strong_durable_selector_coin_pentagon_is_correctly_rejected | PASS |
| record_count_is_additive_and_intrinsic_to_the_completed_region | PASS |
| continuous_or_unique_priority_keys_are_no_longer_required | PASS |
| unbounded_regional_count_memory_is_not_hidden | PASS |

## Premortem ledger

| check | status | note |
|---|---|---|
| Analytical test first | CLEAN | Exchangeability, associativity, and the CPTP channel are exact identities. |
| Observable well-defined | CLEAN | External coarse record and internal selector-coin histories are reported as distinct algebras. |
| Smuggled assumption | FLAG PRICED | Internal selector coins must be marginalized at the coarse cap; the region count is retained/read. |
| Physical vs algorithmic | CLEAN | Weights depend on invariant block cardinalities, never birth order or labels. |
| Effect size | CLEAN | The selected-record mean and `gamma` are preserved exactly. |
| Simplest alternative | CLEAN | This is random decimation/coarse-graining, not claimed emergent gravity. |
| Falsifiability | CLEAN | Strong public-record coherence fails explicitly at TV `2/3`; failure of the external CPTP identities would reject the weaker cap. |

Reproduction:

```text
python working/support_weighted_reservoir_cap_gate.py
```
