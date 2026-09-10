# Three-observer accessible-record valuation composition gate

## Verdict

**PASS WITH A THREE-CONTEXT NONSELECTION THEOREM: THE LITERAL C66 LOG-DIMENSION/HARTLEY VALUATION EXTENDS AS AN EXACT, DUPLICATE-IDEMPOTENT ENDPOINT COBOUNDARY, BUT IT IS NOT AN INTEGER COUNT OF NEW GENERATORS. THE FOUR-OF-SIX SUPPORT ORBIT HAS SEVEN, NOT EIGHT, THREE-RECORD ATOMS, SO HARTLEY CAPACITY IS LOG2(7) WHILE MINIMUM BINARY-GENERATOR COUNT IS 3. BOTH AGREE ON EVERY ZERO-, ONE-, AND TWO-RECORD GATE, CLOSE ALL OBSERVER ORDERS, AND ARE S6 COVARIANT. EXISTING CONTRACTS THEREFORE DO NOT SELECT A UNIQUE HIGHER-CONTEXT DRIVE; THE C66 'NEW GENERATOR' INTERPRETATION MUST BE NARROWED TO A CHOSEN ACCESSIBLE-CAPACITY VALUATION.**

## The first non-Boolean overlap

Three spacelike observers read membership of distinct anchors `0,1,2` in one
four-element support `T subset {0,...,5}`. Every one-record algebra has two
atoms and every distinct pair has all four Boolean atoms. At three records,
however, `000` is impossible: four elements cannot be chosen entirely from
the three unqueried anchors. The exact census is therefore

| distinct records | nonempty atoms | log2 algebra dimension | minimum binary generators |
|---:|---:|---:|---:|
| 0 | 1 | 0.000000000 | 0 |
| 1 | 2 | 1.000000000 | 1 |
| 2 | 4 | 2.000000000 | 2 |
| 3 | 7 | 2.807354922 | 3 |

The two candidate readings of C66 agree on every previously tested context
and first separate here by

```text
kappa = 3-log2(7) = 0.192645077942.
```

This is not numerical noise or a failed covariance. It is the three-way
logical constraint carried by the fixed-cardinality support.

## Composition result

Both candidate endpoint valuations define increments by

```text
Delta_v(A -> A join B) = v(A join B)-v(A).
```

The increments telescope, so every join path and all six observer birth
orders reach the same endpoint. Duplicate joins have zero increment. All
`30240` tested `S6` algebra transports pass, and the common-future
linked/unlinked causets are independent of observer order.

Composition therefore passes—but does not select the valuation. On this
symmetric cube every value

```text
2 <= v(three records) <= 3
```

is monotone, subadditive, agrees with all lower faces, and gives a flat
endpoint coboundary. Hartley/log-dimension chooses `log2(7)`; minimum binary
generator count chooses `3`.

## Operational difference

For three distinct optional publications,

```text
E[R_H]   = p0+p1+p2-(3-log2(7)) p0 p1 p2,
E[R_gen] = p0+p1+p2.
```

At hazards `(0.2, 0.5, 1.0)` the two expectations are
`1.680735492206` and `1.700000000000`. At the D66 witness
`delta=1/12` and full publication, the corresponding link probabilities are
`0.733946243505` and `0.750000000000`.

## Correction to C66

The literal formula `log2(number of nonempty atoms)` remains a coherent
conditional law and should be called **accessible Hartley capacity**. It
cannot also be described as the integer number of new independent binary
generators once the record algebra is non-Boolean. The broader phrase is
withdrawn beyond the two-record cell.

D67 derives the atom census, the exact deficit, endpoint-coboundary
composition, and higher-context nonselection. C67 is the still-conditional
choice of a valuation and a geometry coupling. Neither is gravity, and no
value or sign of `delta` is selected.

## Tests

| test | status |
|---|---:|
| every_single_membership_read_has_two_atoms | PASS |
| every_distinct_pair_has_the_full_four_Boolean_atoms | PASS |
| every_distinct_triple_has_exactly_seven_atoms | PASS |
| the_only_missing_registered_triple_atom_is_000 | PASS |
| Hartley_and_binary_generator_values_agree_on_all_prior_contexts | PASS |
| the_two_admissible_values_separate_at_three_records | PASS |
| Hartley_has_the_exact_nonBoolean_cube_defect | PASS |
| binary_generator_count_has_zero_cube_defect_on_this_cell | PASS |
| both_endpoint_valuations_are_exact_join_coboundaries | PASS |
| duplicate_joins_have_zero_increment | PASS |
| raw_event_count_still_double_counts_duplicate_publication | PASS |
| optional_publication_has_the_exact_three_way_Hartley_correction | PASS |
| binary_generator_hazard_response_remains_additive | PASS |
| all_six_observer_orders_reach_the_same_common_future_geometry | PASS |
| all_S6_relabelings_preserve_the_record_algebra_atom_census | PASS |
| both_candidate_drifts_admit_pure_retained_support_completions | PASS |
| a_continuum_of_monotone_subadditive_three_record_values_composes | PASS |
| existing_two_record_contracts_do_not_select_the_three_record_value | PASS |

## Reproduction

```text
python working/support_three_observer_record_valuation_composition_gate.py
```
