# `K3,3` cross-context incidence evaluation-state gate

## Verdict

**THE MINIMAL COMMON CROSS-CONTEXT CARRIER STILL DOES NOT SELECT `x/q`.**

## The common physical carrier

Take one minimum, three incomparable middles, and two incomparable tops above
all middles.  Its nine Hasse edges have boundary rank
`5` and

```text
H1(K3,3;F3)=F3^4.
```

The displayed four edge-chain cycles are closed, independent, and complete.
Arrange their holonomies as a `2 x 2` matrix: rows label the two tops and
columns label two independent middle-branch differences.  Then:

* one row is a shear-rich theta region;
* one column is a repeated-top region; and
* one matrix entry is their common diamond.

The actual causal group acts by the certified six-element theta action on
each row, swaps the two rows, and permits charge conjugation.  The resulting
action has `24` elements.

## Global invariant-state census

All `81` holonomy records split into
`10` exact orbits:

| orbit | size | matrix rank | one-cycle `p0` | representative |
|---:|---:|---:|---:|---|
| 0 | 1 | `0` | `1` | `(0, 0, 0, 0)` |
| 1 | 12 | `1` | `2/3` | `(0, 0, 0, 1)` |
| 2 | 4 | `1` | `1/2` | `(0, 0, 1, 2)` |
| 3 | 6 | `1` | `1/3` | `(0, 1, 0, 1)` |
| 4 | 6 | `1` | `1/3` | `(0, 1, 0, 2)` |
| 5 | 12 | `2` | `1/3` | `(0, 1, 1, 0)` |
| 6 | 12 | `2` | `1/3` | `(0, 1, 1, 1)` |
| 7 | 24 | `2` | `1/6` | `(0, 1, 1, 2)` |
| 8 | 2 | `1` | `0` | `(1, 2, 1, 2)` |
| 9 | 2 | `1` | `0` | `(1, 2, 2, 1)` |

Positive invariant diagonal states therefore form a nine-dimensional simplex.
The orbit values of `p0=Pr(g=0)` have convex hull

```text
0 <= p0 <= 1.
```

Thus every reflection-symmetric one-cycle ratio
`x/q=(1-p0)/(2p0)` occurs in a globally invariant state on this common
carrier.

This remains true with strict positivity on every one of the 81 records.
For every tested interior `p0`, positive mass was assigned to all ten orbits
while preserving the exact marginal.  The smallest record probability over
the controls was `1/1520`.

## Regional restriction maps

The theta regional action has orbit sizes
`(1, 6, 2)` and affine state dimension
`2`.  The repeated-top
action has orbit sizes `(1, 4, 2, 2)` and affine
dimension `3`.

The exact restriction ranks are

```text
theta map       3
repeated map    4
combined map    5
combined affine 4
```

The combined affine dimension is exactly the maximum allowed by taking the
two regional state spaces and imposing their one shared linear condition:
they must agree on the common diamond marginal.  That residual is zero on
every global orbit.  The global-to-regional map still has a
`5`-dimensional kernel of
correlations invisible to both chosen restrictions.

## Constructive correlation witnesses

Two particularly small invariant families make the result transparent:

```text
aligned:      p0 at zero; remaining mass uniformly on global orbit 8: ((1, 2, 1, 2), (2, 1, 2, 1))
anti-aligned: p0 at zero; remaining mass uniformly on global orbit 9: ((1, 2, 2, 1), (2, 1, 1, 2))
```

| `p0` | `x/q` | theta TV | repeated-top TV | minimum full-support probability |
|---:|---:|---:|---:|---:|
| `1/5` | `2` | `0` | `4/5` | `1/880` |
| `1/3` | `1` | `0` | `2/3` | `1/528` |
| `1/2` | `1/2` | `0` | `1/2` | `1/608` |
| `4/5` | `1/8` | `0` | `1/5` | `1/1520` |

The aligned and anti-aligned states have identical theta restrictions and
identical one-cycle marginals, but their repeated-top correlations differ by
order one.  This is a direct witness that the common carrier relates contexts
without factorizing them.

## Consequence

The hoped-for cross-context selector fails for a good structural reason:
global positivity supplies correlations that reconcile the shear-rich and
repeated-top regions at every value of the common marginal.  The only forced
regional equation is agreement on what both actually share—the diamond read.

```text
derived: global K3,3 incidence carrier and automorphism action,
         compatible theta/repeated/diamond restrictions,
         fusion-compatible retirement form;
free:    one-cycle state ratio and at least five invisible global
         correlation directions.
```

This result strongly discourages further attempts to obtain `x/q` from finite
covariance and positivity alone.  The remaining non-postulatory route is an
all-tower state theorem on `K_(N+1,3)`.  Otherwise a new state principle must
be named honestly—maximum caliber, a primitive reflection-stationary transfer,
or cosmological boundary data.

## Gates

| test | status |
|---|---:|
| common_K33_carrier_has_H1_rank_four | PASS |
| displayed_four_cycles_are_a_complete_closed_basis | PASS |
| common_carrier_contains_both_regional_contexts_and_their_diamonds | PASS |
| actual_middle_action_matches_the_certified_theta_shear_action | PASS |
| full_top_middle_conjugation_action_has_twenty_four_elements | PASS |
| all_eighty_one_global_H1_records_are_exhausted | PASS |
| global_invariant_state_space_has_ten_orbits | PASS |
| global_orbit_states_span_the_full_one_cycle_p0_interval | PASS |
| theta_regional_state_space_is_fully_reached_linearly | PASS |
| repeated_regional_state_space_is_fully_reached_linearly | PASS |
| combined_regional_image_has_the_maximum_shared_marginal_dimension | PASS |
| both_contexts_have_identical_common_diamond_marginal | PASS |
| five_global_correlation_directions_are_invisible_to_both_restrictions | PASS |
| aligned_and_anti_aligned_global_families_are_exactly_invariant | PASS |
| constructive_families_realize_every_tested_x_over_q | PASS |
| two_global_states_can_share_theta_and_scalar_reads_but_differ_repeated_correlations | PASS |
| strict_full_support_global_states_exist_for_every_tested_interior_ratio | PASS |
| cross_context_consistency_does_not_select_x_over_q | PASS |
| fusion_hazard_family_remains_positive_and_unselected | PASS |
| product_factorization_was_not_assumed | PASS |
| all_causet_global_state_is_not_established | PASS |
| continuum_quantum_gravity_is_not_established | PASS |

## Premortem ledger

| check | status | note |
|---|---|---|
| 1. Analytical test first | CLEAN | All 81 records, 24 symmetry actions, orbit restrictions, and exact rational ranks are exhausted. |
| 2. Observable well-defined | CLEAN | Global edge-chain `H1`, theta row, repeated column, and common diamond entry are explicit gauge-invariant reads. |
| 3. Smuggled assumptions | CLEAN | Every positive invariant diagonal state is allowed; product and Markov factorization are absent. |
| 4. Physical vs artifact | CLEAN | Only actual `S3` middle and `S2` top causet automorphisms act; no named-basis shear is added. |
| 5. Effect size | CLEAN | The allowed marginal is the exact full interval and the invisible kernel has dimension five. |
| 6. Simplest alternative | CLEAN | Ordinary global correlations, exhibited constructively, explain why the regional shear does not select. |
| 7. Falsifiability | CLEAN | A restricted `p0` hull, rank-deficient regional image, or incompatible common diamond marginal would have selected or narrowed the state. |

Reproduction:

```text
python working/support_k33_cross_context_incidence_state_gate.py
```
