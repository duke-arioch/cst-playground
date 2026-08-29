# Parallel-top projective-limit incidence-state gate

## Verdict

**PROJECTIVE CONSISTENCY CLASSIFIES BUT DOES NOT SELECT `x/q`.  MAXIMUM
RECORD ENTROPY CONDITIONALLY SELECTS `x/q=1`.**

## Exact tower

Let `C_N` have one minimum, three incomparable middles, and `N` incomparable
tops above all three middles.  Its Hasse graph is `K_(N+1,3)`.  Exact incidence
gives

```text
H1(C_N;F3)=F3^(2N).
```

The `2N` holonomies are naturally `N` rows in `X=F3^2`.  The actual
`S3(middles)` action is the already-certified theta action on every row,
`S_N(tops)` permutes rows, and charge conjugation negates all rows.

| tops `N` | vertices | edges | boundary rank | `dim H1` | displayed-cycle rank |
|---:|---:|---:|---:|---:|---:|
| 1 | 5 | 6 | 4 | 2 | 2 |
| 2 | 6 | 9 | 5 | 4 | 4 |
| 3 | 7 | 12 | 6 | 6 | 6 |
| 4 | 8 | 15 | 7 | 8 | 8 |
| 5 | 9 | 18 | 8 | 10 | 10 |

The finite controls exhaust the following record spaces:

| `N` | records | listed group actions | exact orbits |
|---:|---:|---:|---:|
| 1 | 9 | 12 | 3 |
| 2 | 81 | 24 | 10 |
| 3 | 729 | 72 | 26 |
| 4 | 6561 | 288 | 66 |

At `N=2` this reproduces the ten-orbit `K3,3` gate exactly.

## One-row state and constructive all-depth extensions

The one-row alphabet has three exact causal/conjugation orbits:

| orbit | size | `p0=Pr(g=0)` | representative |
|---:|---:|---:|---|
| 0 | 1 | `1` | `(0, 0)` |
| 1 | 6 | `1/3` | `(0, 1)` |
| 2 | 2 | `0` | `(1, 2)` |

Their `p0` values have convex hull `[0,1]`.  For every invariant one-row law
`mu`, the family

```text
P_N = mu^tensor N
```

is normalized, invariant, and exactly projective under deletion of any top.
This is an explicit section of every marginal map, so no projective-limit
condition on this tower can narrow the one-row simplex or select
`x/q=(1-p0)/(2p0)`.

This is not merely a sparse-boundary construction.  Every interior `p0`
admits a one-row law positive on all nine records; its product gives a
full-support projective tower.  The controls through four tops have exact zero
normalization, invariance, and marginal residuals.

Projectivity also does not impose independence.  Compare the iid tower with a
second tower that draws one latent row from the same `mu` and repeats it at
every top:

| `p0` | `x/q` | iid `Pr(row1=row2)` | common-latent value | gap |
|---:|---:|---:|---:|---:|
| `1/5` | `2` | `9/25` | `1` | `16/25` |
| `1/3` | `1` | `1/3` | `1` | `2/3` |
| `1/2` | `1/2` | `3/8` | `1` | `5/8` |
| `4/5` | `1/8` | `33/50` | `1` | `17/50` |

Both towers have the same one-row state at every depth, but their persistent
correlations differ by order one.

## Full projective classification

For diagonal record states this is a finite-alphabet exchangeability problem.
The classical de Finetti theorem gives the unique representation

```text
P_N = integral mu^tensor N dLambda(mu),    mu in Prob(F3^2).
```

Actual middle symmetry and conjugation require the mixing measure `Lambda` to
be invariant under their induced finite action on `Prob(F3^2)`.  The extreme
invariant towers are uniform finite-symmetry-orbit averages of iid laws;
invariant iid laws are the singleton-orbit cases.  Thus the finished tower
state is a simplex of mixing measures.  `x/q` is one coordinate, and the
mixing measure contains durable relational-correlation data.

This is the precise version of the law/state distinction suggested by the
other chat:

* map parameters meet nonlinear composition and coherence equations;
* these diagonal states meet affine restriction and marginalization maps;
* here the product section `mu -> mu^tensor N` proves that every one-row state
  survives all depths.

It is **not** a universal claim that arbitrary regional state assignments
always possess global extensions.  It is a theorem for this certified
incidence tower, backed by an explicit extension.

## Entropy arithmetic and its price

The proposed arithmetic is exact.  Under the uniform state on the 81 `K3,3`
records, 27 have the chosen cycle coordinate zero, so

```text
p0 = 27/81 = 1/3,
x/q = (1-p0)/(2p0) = 1.
```

More generally, `H(P_N)<=N log 9`, with equality only for the uniform state on
all `9^N` row records.  These uniform states are projectively consistent, and
the entropy-rate bound is saturated only by the iid uniform tower.  Maximum
record entropy therefore selects the symmetric point at every depth.

But this selection is a **new state principle**: Shannon entropy relative to
counting/Haar measure on the diagonal `H1` records, with no additional
dynamical constraints.  Calling it maximum caliber is appropriate only as the
zero-extra-constraint record-history specialization.  A genuine path-caliber
principle with conserved currents or growth costs could select a different
state.  CST covariance, positivity, fusion, and projectivity did not derive
this prior.

## Program consequence

The kinematic state-selection funnel is now closed for this line.  The
certified architecture has two distinct layers:

```text
law layer:   composition/coherence fixes forms and has repeatedly pinned map parameters;
state layer: restriction/projectivity classifies a nontrivial cosmological-state simplex.
```

The next choice is no longer another covariance carrier.  It is a transparent
physical fork:

1. adopt maximum record entropy and predict `x/q=1`;
2. derive a primitive reflection-positive transfer and use its stationary
   state; or
3. retain the de Finetti mixing measure as cosmological boundary data.

## Gates

| test | status |
|---|---:|
| parallel_top_tower_has_H1_dimension_two_N | PASS |
| displayed_cycles_are_closed_independent_and_complete | PASS |
| actual_one_row_causal_conjugation_orbits_have_sizes_one_six_two | PASS |
| one_row_invariant_states_span_full_p0_interval | PASS |
| N2_census_reproduces_K33_ten_orbits | PASS |
| finite_censuses_exhaust_every_record | PASS |
| iid_and_common_latent_towers_normalize_exactly | PASS |
| iid_and_common_latent_towers_are_projectively_consistent | PASS |
| constructive_towers_are_exactly_causal_and_conjugation_invariant | PASS |
| strict_full_support_projective_towers_exist_for_tested_interior_ratios | PASS |
| same_marginal_projective_towers_retain_nonzero_correlation_freedom | PASS |
| uniform_K33_arithmetic_gives_p0_one_third | PASS |
| uniform_K33_arithmetic_gives_x_over_q_one | PASS |
| projective_limit_does_not_select_x_over_q | PASS |
| maximum_record_entropy_selects_x_over_q_one_conditionally | PASS |
| projectivity_is_not_claimed_as_a_CST_axiom | PASS |
| maximum_entropy_is_not_claimed_as_derived_dynamics | PASS |
| off_diagonal_quantum_state_classification_is_not_established | PASS |
| all_causet_global_state_is_not_established | PASS |
| continuum_quantum_gravity_is_not_established | PASS |

## Premortem ledger

| check | status | note |
|---|---|---|
| 1. Analytical test first | CLEAN | The product section and de Finetti theorem decide the all-depth question; finite censuses are controls only. |
| 2. Observable well-defined | CLEAN | The row variables are explicit gauge-invariant `H1` reads and `p0` is their causal-symmetric scalar marginal. |
| 3. Smuggled assumptions | CLEAN | Projective top deletion and maximum record entropy are named explicitly and are not attributed to CST. |
| 4. Physical vs artifact | CLEAN | Only actual middle/top automorphisms and exact marginalization act; enumeration order is irrelevant. |
| 5. Effect size | CLEAN | The surviving marginal is the exact full interval and the correlation witnesses have order-one gaps. |
| 6. Simplest alternative | CLEAN | Ordinary exchangeability and latent-variable correlations completely explain the freedom. |
| 7. Falsifiability | CLEAN | Failure of the product section, a narrowed projective marginal image, or nonuniform entropy maximizer would overturn the claim. |

Reproduction:

```text
python working/support_parallel_top_projective_limit_state_gate.py
```
