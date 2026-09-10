# Overlapping capacity, locality and clock audit

## Result

NO PURE AMBIENT-CYCLE-RANK ROW KERNEL SATISFIES BOTH PRECURSOR BELL LOCALITY AND REFOLIATION ON THE FULL IDEAL DOMAIN: BELL FORCES CONSTANT WEIGHTS, AND THEIR NORMALIZED KERNEL FAILS. PRECURSOR-LOCAL RAW RESPONSES SURVIVE BUT NORMALIZED GROWTH REMAINS UNRESOLVED.

This is a diagnostic, not an adopted law. The census exhausts all naturally
labelled parents with zero through four events and all unordered pairs of
their precursor ideals (including equal ideals for distinct twin births).

| census | count |
|---|---:|
| parents | 51 |
| squares | 2026 |
| endpoint_failures | 0 |
| global_geometric_raw_failures | 0 |
| global_nonlinear_raw_failures | 24 |
| connected_global_nonlinear_raw_failures | 0 |
| local_nonlinear_raw_failures | 0 |
| global_geometric_normalized_failures | 1326 |
| local_nonlinear_normalized_failures | 1435 |
| Bell_pairs | 1619 |
| global_geometric_Bell_failures | 140 |
| local_nonlinear_Bell_failures | 0 |
| capacity_split_failures | 0 |

## Exact witnesses

* A rooted two-leaf component plus an isolated event gives global cycle
  increments `(1,1)` versus `(0,2)` around the same append square. Hence raw
  weights must satisfy `f(1)^2=f(0)f(2)`. The r-leaf version proves
  `f(r)f(0)=f(r-1)f(1)`, selecting `f(k)=f(0)rho^k` within this ansatz.
* That selection fails the next check: two minimal events with an existing
  common top have a new parallel-top increment of one. Delete the old top,
  which is outside both compared precursors, and the increment becomes zero.
  Relative to a singleton-parent append, `rho=2` gives odds `2` versus `1`.
  The m-parent version forces `f(m-1)=f(0)` for every m: Bell permits only a
  constant *ambient-rank-only* positive response on this domain.
* Computing capacity inside the precursor avoids that outside-connectivity
  read. Even the nonlinear response `f(k)=1+k^2` passes every raw square and
  Bell-ratio check in the census. It does **not** pass normalized growth.
* Literal nonempty current-maxima-only eligibility removes both paths through
  overlapping parents; from one seed it generates only chains. This is an
  eligibility restriction, not a one-sided refoliation defect.
* With unit raw rates on all ideals of a two-event antichain, appending an
  empty-past event and a full-past event in opposite orders gives normalized
  path probabilities `1/32` and `1/20`. A state-dependent rescaling of the
  continuous-time clock cancels in every embedded jump probability and cannot
  repair this defect.

Together the Bell and flat-rate witnesses exclude every normalized kernel
`p(C,I)=f(k_global(C,I))/Z(C)` on the stated full domain. This does not exclude
a separately supplied covariant baseline kernel with a constant multiplier,
or general state-dependent operator effects.

## Premortem

| check | status | note |
|---|---|---|
| 1. Analytical test first | CLEAN | Small actual causets suffice; no simulation. |
| 2. Observable well-defined | FLAG | Ambient cycle increment is invariant but need not be available in the newborn's past. |
| 3. Smuggled assumptions | FLAG | Iterating current-maxima eligibility and treating raw rates as probabilities were not established. |
| 4. Physical vs algorithm | FLAG | A continuous-time clock does not remove embedded scheduler bias. |
| 5. Scale | CLEAN | The smallest Bell odds defect is 2 versus 1. |
| 6. Simplest alternative | CLEAN | Outside connectivity and row normalization explain the apparent effects. |
| 7. Falsifiability | CLEAN | Actual endpoints, raw squares, precursor deletion and normalized probabilities are compared exactly. |

The flags pause adoption of the proposed mechanism. This audit certifies the
failure and a narrower raw candidate; it does not select a replacement law.

## Prior-result audit

The surviving precursor-local capacity is **already C53**, not a new candidate.
D52 already proves that a budget of this resource leaves both chains and
antichains at every size. The normalized-kernel issue is already D48's
Doob/harmonic problem. The new contribution is the explicit ambient-rank Bell
obstruction and the overlap/eligibility audit, not a reopened scalar-capacity
programme or a newly derived clock.

## Checks

| check | result |
|---|---|
| D70_certificate_passes | PASS |
| earlier_Doob_local_capacity_and_geometry_insufficiency_certificates_pass | PASS |
| natural_poset_parent_census_is_1_1_2_7_40 | PASS |
| all_fixed_precursor_squares_reach_identical_named_endpoints | PASS |
| ambient_capacity_splits_into_precursor_capacity_and_outside_connectivity | PASS |
| geometric_global_rank_weights_are_raw_coboundaries | PASS |
| nonlinear_global_rank_weights_fail_some_overlap_squares | PASS |
| connected_parent_only_scan_misses_that_raw_obstruction | PASS |
| actual_disconnected_overlap_family_gives_f_r_f_0_equals_f_r_minus_1_f_1 | PASS |
| precursor_local_nonlinear_response_passes_raw_overlap_squares | PASS |
| global_rank_response_has_exact_Bell_spectator_defects | PASS |
| spectator_family_forces_every_positive_global_rank_weight_to_equal_f_0 | PASS |
| precursor_local_nonlinear_response_has_zero_Bell_ratio_defects | PASS |
| locality_does_not_make_local_raw_weights_a_normalized_growth_law | PASS |
| global_geometric_raw_flatness_does_not_survive_generic_row_normalization | PASS |
| maxima_only_overlap_loses_both_paths_not_one | PASS |
| nonempty_current_maxima_rule_grown_from_one_seed_remains_a_chain | PASS |
| flat_all_ideal_normalized_paths_are_exactly_one_32_and_one_20 | PASS |
| state_dependent_clock_rescaling_leaves_embedded_jump_probabilities_unchanged | PASS |

Reproduce with `python working/support_overlap_capacity_locality_gate.py`.
