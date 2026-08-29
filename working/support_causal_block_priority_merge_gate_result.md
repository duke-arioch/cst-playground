# Causal block and priority-merge gate

## Verdict

**REGIONAL RECORD-BLOCK PASS / UNIVERSAL QUANTUM REFINEMENT NOT OBTAINED.**

Two fine-disjoint bridge births followed by a common-future cap form a causal,
refoliation-covariant block. A scale-stable binary coarse record exists if each
fine record carries a physical random priority and the cap retains the minimum
priority record and its carrier. The min-register is exactly commutative,
associative, idempotent, sign covariant, and permutation covariant.

This gives a concrete nonzero blocked backreaction law, but the selector key is
new structure and the construction closes on the commutative published-record
algebra or a supplied iid refinement family—not on arbitrary unknown quantum
carrier states.

## Why a selector is necessary

There is no deterministic binary merge `{+,-}^2 -> {+,-}` that is both
commutative and covariant under flipping every record sign. The conflicting
input `(+,-)` is fixed by swap followed by sign flip, forcing its output to
equal its own negative.

Two deterministic escapes lose the original signal:

- parity is associative but sign-even and its mean becomes `m^N`;
- the ternary consensus merge is associative/sign-covariant but emits zero on
  conflict, and its nonzero signal vanishes for large nondeterministic blocks.

A fair random selector preserves the binary law for two leaves, but naive
pairwise fair merging is not associative: its three-leaf bracketing TV is
`0.250000`.

## Priority/min CRDT

Give each local record a unique iid priority `u` and merge by

```text
(u,y) merge (v,z) = whichever pair has the smaller priority.
```

All five four-leaf bracketings and every tested leaf permutation return the
same winner. For iid continuous priorities, each of `N` leaves wins with
probability `1/N`, so an iid leaf record of mean `m` produces a coarse record
with the same mean at every blocking depth.

| fine records `N` | parity mean | consensus mean | priority-selected mean | mean minimum priority |
|---:|---:|---:|---:|---:|
| 1 | 0.942809042 | 0.942809042 | 0.942809042 | 0.500000000 |
| 2 | 0.888888889 | 0.942809042 | 0.942809042 | 0.333333333 |
| 4 | 0.790123457 | 0.890430761 | 0.942809042 | 0.200000000 |
| 8 | 0.624295077 | 0.792868132 | 0.942809042 | 0.111111111 |
| 16 | 0.389744343 | 0.628639874 | 0.942809042 | 0.058823529 |
| 32 | 0.151900653 | 0.395188092 | 0.942809042 | 0.030303030 |
| 64 | 0.023073808 | 0.156173628 | 0.942809042 | 0.015384615 |
| 128 | 0.000532401 | 0.024390202 | 0.942809042 | 0.007751938 |
| 256 | 0.000000283 | 0.000594882 | 0.942809042 | 0.003891051 |
| 512 | 0.000000000 | 0.000000354 | 0.942809042 | 0.001949318 |
| 1024 | 0.000000000 | 0.000000000 | 0.942809042 | 0.000975610 |

The priority record therefore prevents the coupling dilution found in the
anonymous-refinement gate. After the common-future cap, the original
record-conditioned pair kernel is recovered with residual
`0.000e+00` and unchanged `gamma`.

## Quantum block and cap covariance

Let `E_y=(I+yC)/2` be the fine bridge effects. Averaging over which of two iid
priorities wins gives the coarse block effect

```text
F_y = [E_y tensor I + I tensor E_y]/2.
```

These effects are positive and normalized. The two fine Lüders families
commute outcome by outcome, and their record-resolved refoliation residual is
`1.735e-18`. If the fine state is the declared iid
refinement `rho tensor rho` and the cap retains the winning measured carrier,
the output instrument is exactly the original single-carrier Lüders branch,
with residual `1.552e-17`.

The cap is not terminal: the same min operation may be applied at any causal
common future, and nested caps satisfy the four-leaf pentagon exactly. This
supports a local completed-region reading rather than a distinguished final
boundary condition.

## The unavoidable price

The priority is a physical reference/lineage edge mode. A fixed finite key
space does not scale: with 16-bit keys the collision probability tends to one
as the block grows. Exact covariance then requires an unbounded unique key,
a multivalue tie register, or a regionally supplied random permutation. Raw
uniform minimum priorities also run toward zero with scale, even though the
selected record law is fixed.

Nor is `rho -> rho tensor rho` a universal quantum refinement channel. Cloning
two nonorthogonal pure states would lower squared fidelity from `1/2` to `1/4`,
contradicting CPTP monotonicity. The exact block law therefore applies to the
commuting record algebra or an explicitly supplied iid/exchangeable carrier
family. It does not solve coherent quantum geometry refinement.

## Consequence

The smallest causal block exists and can carry scale-stable nonzero
backreaction. The new likely architecture is

```text
local quantum births
    -> durable local records
    -> causal common-future cap
    -> associative selector/edge mode
    -> coarse geometry feedback.
```

This is stronger than the previous conditional suggestion because the entire
cap/refoliation/pentagon square now closes. It is weaker than a fundamental QG
derivation because the priority field and iid carrier refinement are supplied,
not derived.

## Gates

| test | status |
|---|---|
| no_deterministic_binary_merge_is_both_commutative_and_sign_covariant | PASS |
| ternary_consensus_is_commutative_associative_and_sign_covariant | PASS |
| naive_fair_binary_selection_is_correctly_rejected_by_associativity | PASS |
| priority_min_merge_is_commutative_associative_and_sign_covariant | PASS |
| priority_selected_block_effects_are_positive_and_normalized | PASS |
| fine_disjoint_Lueders_births_are_record_resolved_refoliation_covariant | PASS |
| priority_cap_recovers_the_single_carrier_instrument_on_iid_product_refinements | PASS |
| priority_record_signal_is_exactly_stable_under_repeated_blocking | PASS |
| parity_and_consensus_controls_lose_signal_at_large_block_size | PASS |
| priority_merge_is_covariant_under_all_six_leaf_permutations | PASS |
| priority_merge_satisfies_the_four_leaf_pentagon | PASS |
| after_cap_feedback_recovers_the_same_gamma_kernel | PASS |
| cap_is_local_to_any_common_future_not_only_a_terminal_boundary | PASS |
| fixed_finite_priority_keys_are_correctly_rejected_at_arbitrary_scale | PASS |
| universal_noncommutative_carrier_broadcast_is_correctly_rejected | PASS |

## Premortem ledger

| check | status | note |
|---|---|---|
| Analytical test first | CLEAN | Merge classification, quantum effects, and blocking laws are finite identities. |
| Observable well-defined | CLEAN | The coarse observable is the selected physical record available after the common future. |
| Smuggled assumption | FLAG PRICED | Unique random priorities and the iid/refinement carrier family are new structure. |
| Physical vs algorithmic | CLEAN | Natural birth order is never used; priorities permute with physical records. |
| Effect size | CLEAN | Priority selection preserves the record mean exactly; parity and consensus decay are reported. |
| Simplest alternative | CLEAN | Random decimation, not emergent continuum gravity, explains the fixed record law. |
| Falsifiability | CLEAN | Priority collisions, nonassociativity, cap-order dependence, or failure on the declared iid family would reject the block. |

Reproduction:

```text
python working/support_causal_block_priority_merge_gate.py
```
