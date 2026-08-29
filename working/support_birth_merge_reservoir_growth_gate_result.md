# Integrated birth-merge reservoir-growth gate

## Verdict

**CPTP BIRTH-MERGE INSTRUMENT COMPOSITION PASS / SIZE-BLIND EFFECTIVE PROCESS GELS.**

The first integrated quantum-instrument skeleton is consistent:

```text
atomic birth     -> unsharp qubit record instrument -> singleton block;
consuming merge  -> count-weighted reservoir CPTP cap -> one union block;
geometry choice  -> pair rate 1 + gamma r_i r_j;
macro-update     -> one old pair merges while one disjoint singleton is born.
```

The macro-update keeps the number of active blocks fixed without ordering its
two disjoint events.  Total atomic mass grows by one and the append-only merge
forest retains the complete history.

## Quantum and causal composition

The singleton effect instrument is positive and complete; the coherent input
publishes balanced records while retaining nontrivial postmeasurement carriers.
On arbitrary correlated inputs:

| square | maximum residual |
|---|---:|
| disjoint birth / merge, unread | 7.758e-18 |
| disjoint birth / merge, record-resolved | 2.776e-17 |
| two disjoint merges | 5.551e-17 |
| overlapping merge carrier serializations | 2.889e-34 |
| overlapping public record-carrier CQ cap | 6.939e-18 |

Each cap is a convex mixture of partial traces, so the construction is CPTP
for arbitrary correlated carriers and requires no inverse broadcasting.
Internal selector coins are marginalized at the public cap, exactly as in the
single-region reservoir theorem.

## Local record-to-geometry feedback

For active block records `r_i=+-1`, the candidate merge pair has weight

```text
w_ij = 1 + gamma r_i r_j,       |gamma| < 1.
```

The normalized kernel is positive, permutation covariant, and preserves ratios
between two old candidate moves when a disjoint spectator is added.  Pair
selection followed by the reservoir selector is one normalized classical-CP
instrument.  The endpoints `|gamma|=1` develop zero-rate sectors and are not
strictly positive.  The form and magnitude of this feedback remain explicit
new dynamics.

Scope correction: Bell-ratio locality is weaker than the normalized two-step
growth cylinder.  The later scale-kernel classification exhibits a
record-resolved disjoint square with relative residual `1/2`.  Thus the quantum
channels remain valid, but this normalized pair-selection law is an effective
coagulation control rather than an accepted fundamental DGC law.

## Infrared mass gate

Let `K` be the fixed number of active blocks, `T=sum_i n_i` their total atomic
mass, and `Q=sum_i n_i^2`.  At zero feedback, uniform pair merging gives the
exact recurrence

```text
E[Q_(t+1)] = (1-alpha) E[Q_t] + alpha T_t^2 + 1,
alpha = 2/[K(K-1)],             T_t=K+t.
```

For every strictly positive record-only kernel above, all pair rates are
bounded independently of block size, giving the lower recurrence with

```text
alpha_gamma = (1-|gamma|)/[(1+|gamma|) binom(K,2)] > 0.
```

Therefore `E[Q/T^2] -> 1`.  Since `max_i n_i/T >= Q/T^2`, the expected largest
block absorbs asymptotically all atomic mass.  For `K=16`, the analytic lower
bounds are:

| abs(gamma) | updates | Simpson lower bound | largest-fraction lower bound |
|---:|---:|---:|---:|
| 0.00 | 1000 | 0.791674 | 0.791674 |
| 0.00 | 10000 | 0.976325 | 0.976325 |
| 0.00 | 100000 | 0.997603 | 0.997603 |
| 0.00 | 1000000 | 0.999760 | 0.999760 |
| 0.50 | 1000 | 0.527564 | 0.527564 |
| 0.50 | 10000 | 0.930699 | 0.930699 |
| 0.50 | 100000 | 0.992827 | 0.992827 |
| 0.50 | 1000000 | 0.999280 | 0.999280 |
| 0.90 | 1000 | 0.133992 | 0.133992 |
| 0.90 | 10000 | 0.647084 | 0.647084 |
| 0.90 | 100000 | 0.955447 | 0.955447 |
| 0.90 | 1000000 | 0.995450 | 0.995450 |
| 0.99 | 1000 | 0.014976 | 0.014976 |
| 0.99 | 10000 | 0.126364 | 0.126364 |
| 0.99 | 100000 | 0.634761 | 0.634761 |
| 0.99 | 1000000 | 0.953381 | 0.953381 |

The active block count is sustainable, but its scale distribution is not: the
process gels into one macroscopic block plus transient small immigrants.  This
is a structural coagulation result, not a simulation artifact.

## Consequence

We now have a coherent end-to-end quantum instrument skeleton from record
creation to block caps, plus a precisely diagnosed candidate growth law.  That
candidate fails normalized DGC in the later classification and, even as an
effective stochastic control, cannot stabilize a hierarchy of scales because
it is blind to block mass.

Avoiding the gel requires genuinely scale-sensitive physics: size-, age-, or
curvature-dependent merge rates, or a causal retirement/sink channel.  Quantum
fragmentation is not an innocent alternative because inverse refinement would
reopen the no-cloning obstruction.  The next gate should therefore classify
local, Bell-compatible size-dependent merger kernels before choosing one.

## Gates

| test | status |
|---|---|
| singleton_birth_instrument_is_positive_and_complete | PASS |
| coherent_singleton_birth_publishes_a_balanced_binary_record | PASS |
| disjoint_singleton_birth_and_consuming_merge_commute_unread | PASS |
| disjoint_singleton_birth_and_consuming_merge_commute_record_resolved | PASS |
| two_disjoint_consuming_merges_commute_on_arbitrary_correlated_input | PASS |
| overlapping_consuming_merge_serializations_have_the_same_external_carrier | PASS |
| overlapping_serializations_have_the_same_public_record_carrier_CQ_state | PASS |
| public_record_carrier_cap_is_positive_and_normalized | PASS |
| birth_merge_process_is_CPTP_without_inverse_broadcasting | PASS |
| local_record_pair_feedback_is_exactly_normalized_and_positive_interior | PASS |
| local_record_pair_feedback_is_fully_permutation_covariant | PASS |
| local_record_pair_feedback_preserves_disjoint_spectator_Bell_ratios | PASS |
| pair_selection_and_reservoir_selector_form_a_normalized_combined_instrument | PASS |
| feedback_endpoints_are_correctly_flagged_as_non_strictly_positive | PASS |
| zero_feedback_second_moment_recurrence_is_exact | PASS |
| zero_feedback_expected_largest_block_fraction_exceeds_0_999_by_one_million_births | PASS |
| strictly_positive_record_feedback_still_forces_asymptotic_condensation | PASS |
| even_gamma_0_9_has_largest_block_fraction_lower_bound_above_0_99_at_one_million | PASS |
| near_endpoint_gamma_0_99_converges_more_slowly_but_has_the_same_limit | PASS |
| constant_active_width_does_not_imply_a_sustainable_multiscale_mass_distribution | PASS |

## Premortem ledger

| check | status | note |
|---|---|---|
| Analytical test first | CLEAN | The second-moment recurrence replaces a long coagulation simulation and proves the asymptotic claim. |
| Observable well-defined | CLEAN | Block count, atomic mass, Simpson concentration, and largest-mass fraction are intrinsic to the consuming forest. |
| Smuggled assumptions | FLAG PRICED | One birth per merge and the record-pair kernel are explicit model dynamics; neither is derived from CST. |
| Physical vs algorithmic | CLEAN | The disjoint birth/merge square closes, and pair weights use only carried records rather than step labels. |
| Effect size | CLEAN | Condensation is asymptotic to unit mass fraction, not a small finite-size effect. |
| Simplest alternative | CLEAN | Ordinary source-driven coagulation explains the gel; no gravitational interpretation is assigned. |
| Falsifiability | CLEAN | A bounded strictly positive size-blind kernel with nonunit limiting Simpson concentration would refute the moment theorem. |

Reproduction:

```text
python working/support_birth_merge_reservoir_growth_gate.py
```
