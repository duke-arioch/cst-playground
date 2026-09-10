# Two-observer common-future geometry induction gate

## Verdict

**PASS WITH A SHARP INDUCTION TRILEMMA: UNIVERSAL STATE-INDEPENDENT TWO-SIDED RECORD PROJECTIVITY FORCES GEOMETRY-BLIND RESPONSE; A NONTRIVIAL OMEGA-RELATIVE MARTINGALE INDUCTION EXISTS AND REQUIRES THE EXACT COUPLING RENORMALIZATION BETA_2=(5/4)BETA_1, BUT IT LEAVES THE UNREAD GROWTH MARGINAL FIXED FOR EVERY OBSERVER HAZARD; CHANGING THE UNCONDITIONAL GEOMETRY THEREFORE REQUIRES ACTIVE PUBLICATION BACKREACTION OR A COHERENT JOINT INSTRUMENT, NOT INFORMATIONAL INDUCTION ALONE.**

## Actual causal cell

The parent contains the intrinsic fifteen-state `K_(2,6)` support carrier, two
physical anchor ports, and a neutral event `y`. Spacelike events `o0,o1` read
the commuting questions `j in T` and `k in T`. Both observer orders reach the
same named endpoint. A common-future event `g` is above both records and makes
the actual geometry choice `y<g` versus `y` incomparable with `g`; the final
causets differ by one relation.

The observer instruments are CPTP and commute branch by branch with residual
`0.000e+00`. Their records are not independent coins:
for patterns `00,01,10,11` the shared-support counts are exactly `1,4,4,6`,
and replacing them by independent Bernoulli `2/3` bits changes the record law
by TV `0.088888889`.

## The exact overlap induction

For a fixed-size four-subset of six tops,

```text
E[m_k-2/3 | m_j] = -(1/5)(m_j-2/3).
```

Take a one-record propensity

```text
Q1(m) = 1/2 + beta_1(m-2/3),       beta_1=1/4.
```

A two-record additive propensity has both Q1 marginals only when

```text
beta_2 = beta_1/(1-1/5) = (5/4) beta_1 = 5/16.
```

The resulting exact values are

```text
Q1(0)=1/3,       Q1(1)=7/12,
Q2(00)=1/12,     Q2(01)=Q2(10)=19/48,     Q2(11)=17/24.
```

Reusing the same unrenormalized coupling fails marginal consistency by exactly
`1/30`. The `5/4` correction is forced
within the additive ansatz, but the complete positive symmetric lift is still
the interval

```text
Q2(01)=Q2(10) in [1/6, 5/12].
```

Thus overlap consistency renormalizes and constrains the induction without
selecting it.

## The trilemma

### 1. Universal induction scalarizes

If forgetting either observer must recover one fixed response for **every**
input state, delta-supported states force

```text
Q2(b,c)=Q1(b)=Q1(c).
```

Because mixed patterns `01` and `10` occur, `Q1(0)=Q1(1)`. The response is
geometry blind. This is an exact no-go for nontrivial, state-independent,
two-sided projective classical induction.

### 2. Omega-relative martingale induction survives

Relative to the uniform support state, the displayed nonconstant Q2 is a
martingale refinement of Q1. The geometry record contains
`0.107553884` bits about the two observer records, so individual
branches genuinely respond. Yet after the records are ignored,

```text
Pr(y<g)=1/2
```

for every one of the sixteen hazard pairs:

| p0 | p1 | Pr(y<g) | retained global norm |
|---:|---:|---:|---:|
| 0.0 | 0.0 | 0.500000000 | 1.000000000 |
| 0.0 | 0.2 | 0.500000000 | 1.000000000 |
| 0.0 | 0.5 | 0.500000000 | 1.000000000 |
| 0.0 | 1.0 | 0.500000000 | 1.000000000 |
| 0.2 | 0.0 | 0.500000000 | 1.000000000 |
| 0.2 | 0.2 | 0.500000000 | 1.000000000 |
| 0.2 | 0.5 | 0.500000000 | 1.000000000 |
| 0.2 | 1.0 | 0.500000000 | 1.000000000 |
| 0.5 | 0.0 | 0.500000000 | 1.000000000 |
| 0.5 | 0.2 | 0.500000000 | 1.000000000 |
| 0.5 | 0.5 | 0.500000000 | 1.000000000 |
| 0.5 | 1.0 | 0.500000000 | 1.000000000 |
| 1.0 | 0.0 | 0.500000000 | 1.000000000 |
| 1.0 | 0.2 | 0.500000000 | 1.000000000 |
| 1.0 | 0.5 | 0.500000000 | 1.000000000 |
| 1.0 | 1.0 | 0.500000000 | 1.000000000 |

The maximum drift is `5.551e-16`. A biased-state
control breaks the fixed-Haar marginal rule by
`0.020833333`, proving that this induction is
law/state coupled rather than universal.

### 3. Unconditional geometry drive is active dynamics

The D64 occurrence-sensitive witness has no-record mean `0.4` and published
mean `0.6`. Its unread defect is exactly `1/5`: publication changes the law,
not merely the available information. Coherent joint instruments provide the
other known route.

So an induction can indeed guide the realized growth branch, with geometry as
the accumulated outcome. But conditional expectation alone cannot alter the
ensemble growth law. A genuine geometric drive must enter through active
backreaction, coherent amplitudes, or another explicitly nonmartingale piece
of dynamics.

## Tests

| test | status |
|---|---:|
| two_observer_birth_orders_reach_the_same_named_endpoint | PASS |
| observers_are_spacelike_and_common_geometry_event_is_their_descendant | PASS |
| link_and_no_link_are_distinct_intrinsic_causal_geometries | PASS |
| overlapping_membership_instruments_are_CPTP_and_commute_branchwise | PASS |
| shared_support_joint_record_is_not_independent_resampling | PASS |
| centered_overlap_has_exact_negative_one_fifth_eigenvalue | PASS |
| naive_same_coupling_fails_one_to_two_record_consistency | PASS |
| five_fourths_coupling_renormalization_restores_both_marginals | PASS |
| compatible_symmetric_two_record_lifts_remain_nonunique | PASS |
| state_independent_two_sided_projectivity_forces_scalar_response | PASS |
| Haar_relative_induction_fails_on_a_biased_state_control | PASS |
| martingale_induction_preserves_unread_geometry_for_all_hazard_pairs | PASS |
| record_conditioned_growth_still_has_nonzero_branch_information | PASS |
| retained_record_observer_and_geometry_dilation_is_pure | PASS |
| all_S6_covariance_squares_close | PASS |
| active_publication_backreaction_is_detectably_nonmartingale | PASS |

## Reproduction

```text
python working/support_two_observer_geometry_induction_gate.py
```
