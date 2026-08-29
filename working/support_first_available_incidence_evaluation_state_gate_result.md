# First-availability `Z3` incidence evaluation-state gate

## Verdict

**THE FIRST PHYSICAL INCIDENCE REGISTER DOES NOT SELECT `x/q`.**

This gate avoids identifying the history cone's free internal qutrit with a
later homology register.  It works directly on the first actual `H1` carrier:
the stage-four causal diamond.

## Exact state classification

For edge order `(01,02,13,23)`, the oriented cycle is

```text
gamma=(1,-1,1,-1) mod 3,
g=gamma dot z.
```

The boundary matrix has rank `3`, hence
one `H1` coordinate.  All `81` edge
decorations occur.  Vertex gauge transformations give exactly
`27` distinct shifts and partition the archive
into `3` orbits of size
`27`.  Those orbits are exactly `g=0,1,2`.

The intrinsic swap of the two middle events sends `g` to `-g`.  A normalized
gauge- and reflection-invariant diagonal evaluation state is therefore

```text
p=(t,(1-t)/2,(1-t)/2),       0<=t<=1,
x/q=p1/p0=(1-t)/(2t).
```

The strict interval realizes every positive ratio:

| `p0=t` | `p1=p2` | `x/q` | normalized causal extension |
|---:|---:|---:|---:|
| `0` | `1/2` | `infinity` | yes |
| `1/5` | `2/5` | `2` | yes |
| `1/3` | `1/3` | `1` | yes |
| `1/2` | `1/4` | `1/2` | yes |
| `4/5` | `1/10` | `1/8` | yes |
| `1` | `0` | `0` | yes |

This is not merely a regional positivity construction.  At the cycle-closing
birth, choose the old edge labels `a,b` uniformly, choose `g` with probability
`p(g)`, choose one new top-edge label `c` uniformly, and set

```text
d=a-b+c-g mod 3.
```

Every parent conditional sums to one, the stage-three marginal is unchanged,
and swapping the two middle births leaves the law invariant whenever
`p(1)=p(2)`.  Thus every point of the segment has an explicit causal first-cycle
extension.

The scope is first availability.  These witnesses prove that the current local
axioms cannot select a unique state when the register is born; they do not yet
prove an all-depth stationary extension for every point.  Later repeated-cycle
composition could still narrow the segment, which is the next gate below.

## Cone and retirement pullback

The existing cone still acts as

```text
Q(K_t tensor sigma)Q*=((1-t)/4+t)sigma.
```

Across `12` controls its conditioned incidence-state
residual is `0`.  It transports
multiple distinct values of `x/q`; it selects none.  The familiar recorded and
coherent internal-qutrit candidates both have computational-basis ratio one,
but that is their fixed-diagonal record policy, not a cone consequence.

For any positive state ratio, write `a(g)=alpha p(g)` and choose `alpha` so the
largest survival factor is one half.  Then

```text
c(g,h)=a(g)a(h)/a(g+h)
```

is a strict fusion cocycle with the requested `x/q` and retirement floor at
least one half:

| requested `x/q` | `alpha` | minimum survival | minimum retirement |
|---:|---:|---:|---:|
| `1/4` | `3/4` | `1/32` | `1/2` |
| `1/2` | `1` | `1/8` | `1/2` |
| `1` | `3/2` | `1/2` | `1/2` |
| `2` | `5/8` | `1/8` | `1/2` |
| `4` | `9/32` | `1/32` | `1/2` |
| `10` | `21/200` | `1/200` | `1/2` |

All tested cocycle and ratio residuals are exactly zero.  Hence neither
positivity, fusion, nor the infrared bound narrows the state segment.

## Why uniformity is not yet derived

Full invariance under `g -> g+s` would uniquely give
`p=(1/3,1/3,1/3)` and `x/q=1`.  But a single-edge incidence shift changes the
holonomy and is not a vertex gauge transformation.  The earlier flow gate
proved closure of such motions, not invariance of the measure; indeed
overlapping flows change the current local growth weight.  Adding full
translation stationarity would therefore be a new dynamical axiom.

The honest status is:

```text
derived: first H1 carrier, gauge sectors, reflection relation, fusion form;
free:    one positive holonomy-state ratio x/q and an overall survival scale.
```

The next non-postulatory selector is repeated-cycle stationarity: ask whether
append/reflection composition itself drives or forces the holonomy marginal to
the uniform fixed point.

## Gates

| test | status |
|---|---:|
| actual_incidence_cycle_first_exists_at_stage_four | PASS |
| minimal_diamond_has_one_oriented_H1_register | PASS |
| all_eighty_one_archived_edge_decorations_are_reachable | PASS |
| vertex_gauge_group_has_twenty_seven_distinct_shifts | PASS |
| three_gauge_orbits_have_twenty_seven_states_each | PASS |
| gauge_orbits_are_exactly_the_three_holonomy_sectors | PASS |
| holonomy_is_vertex_gauge_invariant | PASS |
| causal_middle_swap_reverses_holonomy | PASS |
| gauge_and_conjugation_leave_a_one_parameter_state_simplex | PASS |
| every_sample_state_has_a_normalized_causal_cycle_closing_extension | PASS |
| causal_extensions_restrict_to_the_requested_holonomy_state | PASS |
| causal_extensions_preserve_the_stage_three_parent_marginal | PASS |
| causal_extensions_are_gauge_and_reflection_covariant | PASS |
| history_cone_transports_every_incidence_state_without_selection | PASS |
| fixed_diagonal_internal_qutrit_ratio_one_is_not_cone_selected | PASS |
| single_edge_incidence_translation_is_not_vertex_gauge | PASS |
| full_incidence_translation_stationarity_would_select_uniform_state | PASS |
| current_incidence_flow_result_does_not_license_that_stationarity | PASS |
| every_tested_positive_x_over_q_has_a_strict_fusion_extension | PASS |
| hazard_pullback_preserves_the_requested_state_ratio | PASS |
| all_pulled_back_survival_laws_satisfy_fusion_exactly | PASS |
| pulled_back_family_has_a_uniform_positive_retirement_floor | PASS |
| existing_axioms_do_not_select_x_over_q | PASS |
| continuum_quantum_gravity_is_not_established | PASS |

## Premortem ledger

| check | status | note |
|---|---|---|
| 1. Analytical test first | CLEAN | The 81 decorations, gauge orbits, and causal extension are exhausted exactly. |
| 2. Observable well-defined | CLEAN | `g` is the actual oriented `H1` holonomy; vertex gauge, causal reflection, and incidence flow are separated. |
| 3. Smuggled assumptions | CLEAN | Incidence-flow stationarity is tested only as an explicitly extra control, not called derived. |
| 4. Physical vs artifact | CLEAN | The middle-birth swap is imposed exactly and no natural birth order labels the state. |
| 5. Effect size | CLEAN | Nonselection is a one-dimensional exact simplex, not a numerical residual. |
| 6. Simplest alternative | CLEAN | The uniform answer is shown to follow from an extra translation symmetry and not from the cone. |
| 7. Falsifiability | CLEAN | A zero-dimensional restriction, non-normalizable causal extension, or unique cone image would have selected the ratio. |

Reproduction:

```text
python working/support_first_available_incidence_evaluation_state_gate.py
```
