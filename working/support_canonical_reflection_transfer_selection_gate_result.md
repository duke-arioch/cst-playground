# Canonical reflection-positive transfer selector gate

## Verdict

**NO EXISTING PARAMETER-FREE PRIMITIVE TRANSFER SELECTS `x/q`.  COUNTING-
METRIC REFLECTION POSITIVITY SELECTS HAAR, BUT CHOOSING THAT METRIC IS THE
STATE PRINCIPLE.**

## What the inherited maps actually do

The transfer inventory closes the obvious loopholes:

* normalized cone contraction transports every tested `x/q` exactly;
* the schedule channel contracts off-diagonal qutrit coherences but fixes all
  three diagonal probabilities;
* projective top append leaves ancestral rows unchanged while adding a new
  exchangeable row;
* fusion gives a positive coboundary hazard with free evaluation parameters
  `q,x`;
* free incidence heat becomes primitive only after rates and a time are chosen,
  and the already-run heat-kernel gate rejected it as the measured growth
  transfer; and
* the fork/join diamond selects uniformity only under its declared fresh-
  branch environment rule.

Thus the actually derived one-cycle probability transfer is identity or, after
charge-conjugation averaging, reflection projection.  Their fixed-space
dimensions are respectively three and two.  Neither is primitive.

## Exact counting-metric classification

Every row-stochastic kernel on `Z3` that commutes with charge conjugation and is
self-adjoint in the counting inner product has the form

```text
K(b,d) = ((1-2b, b, b),
          (b, (1-b+d)/2, (1-b-d)/2),
          (b, (1-b-d)/2, (1-b+d)/2)).
```

Its spectrum is `(1,1-3b,d)`.  Markov positivity and operator positivity give

```text
0 <= b <= 1/3,   0 <= d <= 1-b.
```

For `b>0`, `K^2` is strictly positive, so the kernel is primitive and its
unique stationary state is uniform.  Exact sample controls are:

| `b` | `d` | even eigenvalue | odd eigenvalue | fixed dimension |
|---:|---:|---:|---:|---:|
| `1/12` | `0` | `3/4` | `0` | 1 |
| `1/12` | `11/24` | `3/4` | `11/24` | 1 |
| `1/12` | `11/12` | `3/4` | `11/12` | 1 |
| `1/6` | `0` | `1/2` | `0` | 1 |
| `1/6` | `5/12` | `1/2` | `5/12` | 1 |
| `1/6` | `5/6` | `1/2` | `5/6` | 1 |
| `1/4` | `0` | `1/4` | `0` | 1 |
| `1/4` | `3/8` | `1/4` | `3/8` | 1 |
| `1/4` | `3/4` | `1/4` | `3/4` | 1 |
| `1/3` | `0` | `0` | `0` | 1 |
| `1/3` | `1/3` | `0` | `1/3` | 1 |
| `1/3` | `2/3` | `0` | `2/3` | 1 |

This is robust state selection but not a unique transfer: a two-dimensional
family of rates has the same Haar endpoint.  More importantly, the conclusion
used the counting inner product.

## Reference-state circularity theorem

Let any strictly positive reflection state be

```text
pi=(t,(1-t)/2,(1-t)/2).
```

For every `0<epsilon<=1`, define

```text
K_(pi,epsilon)=(1-epsilon)I+epsilon 1 pi.
```

This kernel is strictly positive, primitive, charge-conjugation covariant, and
reversible with respect to `pi`.  In the corresponding reflection metric,

```text
D_pi^(1/2) K D_pi^(-1/2)
  = (1-epsilon)I + epsilon |sqrt(pi)><sqrt(pi)| >= 0.
```

Its unique stationary state is exactly `pi`:

| `p0` | `x/q` | `epsilon` | weighted spectrum | fixed dimension |
|---:|---:|---:|---|---:|
| `1/5` | `2` | `1/3` | `(1,2/3,2/3)` | 1 |
| `1/5` | `2` | `1/2` | `(1,1/2,1/2)` | 1 |
| `1/5` | `2` | `1` | `(1,0,0)` | 1 |
| `1/3` | `1` | `1/3` | `(1,2/3,2/3)` | 1 |
| `1/3` | `1` | `1/2` | `(1,1/2,1/2)` | 1 |
| `1/3` | `1` | `1` | `(1,0,0)` | 1 |
| `1/2` | `1/2` | `1/3` | `(1,2/3,2/3)` | 1 |
| `1/2` | `1/2` | `1/2` | `(1,1/2,1/2)` | 1 |
| `1/2` | `1/2` | `1` | `(1,0,0)` | 1 |
| `4/5` | `1/8` | `1/3` | `(1,2/3,2/3)` | 1 |
| `4/5` | `1/8` | `1/2` | `(1,1/2,1/2)` | 1 |
| `4/5` | `1/8` | `1` | `(1,0,0)` | 1 |

Therefore primitivity plus reflection positivity does **not** determine the
state unless the reflection metric is fixed independently.  Choosing the
counting metric means choosing `pi=uniform`; in this problem that is the same
Haar prior introduced by maximum record entropy, written as an inner product.

## The diamond selector with correlated branches

The one-cycle shadow of the torsor join is `k=g+h mod 3`.  Three symmetric
joint branch states can have the same reflection marginal `p`:

```text
independent:    P(g,h)=p(g)p(h),
common latent:  P(g,h)=p(g) delta_(h,g),
anti latent:    P(g,h)=p(g) delta_(h,-g).
```

Their output zero probabilities are:

| input `p0` | independent output | common-latent output | anti-latent output |
|---:|---:|---:|---:|
| `1/5` | `9/25` | `1/5` | `1` |
| `1/3` | `1/3` | `1/3` | `1` |
| `1/2` | `3/8` | `1/2` | `1` |
| `4/5` | `33/50` | `4/5` | `1` |

The common-latent tower gives `k=2g=-g`, so every reflection state is preserved.
The anti-latent tower gives `k=0`.  Hence the join output is not determined by
the one-row marginal.  The old `s -> s^2` attraction is correct for independent
branches, but fresh independence is precisely the extra dynamics that removes
the de Finetti correlations.  It cannot be recycled as a state theorem.

## Program consequence

Option 2 from the state-principle ledger is closed **with the current certified
maps**.  There is no hidden parameter-free primitive transfer waiting to choose
`x/q`:

```text
derived maps       -> identity/reflection transport, nonprimitive;
Haar/counting map  -> primitive and x/q=1, but added state metric/prior;
fresh fork/join    -> uniform attraction, but added branch independence;
general RP metric -> any positive x/q can be the unique Perron state.
```

The remaining honest choice is now binary at the present architectural level:

1. adopt maximum record entropy/Haar mixing and set `x/q=1`; or
2. retain the symmetry-invariant de Finetti mixing measure as cosmological
   boundary data.

A third route would require genuinely new dynamics that fixes both a primitive
transfer **and its reflection metric** without using the desired state as
input.

## Gates

| test | status |
|---|---:|
| all_inherited_source_gates_are_read_successfully | PASS |
| history_cone_transports_multiple_ratios_without_change | PASS |
| schedule_channel_has_three_dimensional_diagonal_fixed_algebra | PASS |
| projective_top_append_is_not_primitive_on_the_ancestral_row | PASS |
| fusion_hazard_retains_free_evaluation_parameters | PASS |
| previous_incidence_heat_candidate_failed_the_growth_kernel_gate | PASS |
| euclidean_reflection_positive_family_is_two_dimensional | PASS |
| every_sampled_euclidean_kernel_is_exactly_stochastic_symmetric_and_covariant | PASS |
| every_sampled_euclidean_PSD_primitive_kernel_selects_uniformity | PASS |
| counting_metric_does_not_select_a_unique_transfer | PASS |
| every_tested_reflection_state_is_a_unique_weighted_Perron_state | PASS |
| weighted_reflection_positivity_does_not_select_x_over_q | PASS |
| identity_transport_has_three_fixed_probabilities | PASS |
| reflection_twirl_fixes_the_full_reflection_segment | PASS |
| Haar_reset_is_primitive_and_selects_uniformity | PASS |
| common_latent_diamond_join_preserves_every_tested_reflection_state | PASS |
| same_branch_marginals_can_produce_distinct_join_outputs | PASS |
| fresh_branch_independence_is_load_bearing_for_diamond_selection | PASS |
| no_existing_parameter_free_primitive_holonomy_transfer_is_derived | PASS |
| continuum_quantum_gravity_is_not_established | PASS |

## Premortem ledger

| check | status | note |
|---|---|---|
| 1. Analytical test first | CLEAN | The complete three-state transfer family and its spectrum are algebraic; no fit or simulation is used. |
| 2. Observable well-defined | CLEAN | `p(g)` is the gauge-invariant one-cycle read and stationarity is an exact channel property. |
| 3. Smuggled assumptions | CLEAN | Counting metric, weighted metric, and fresh branch independence are separated and priced explicitly. |
| 4. Physical vs artifact | CLEAN | Kernels are classified invariantly under charge conjugation; enumeration order plays no role. |
| 5. Effect size | CLEAN | The nonselection covers the full positive `x/q` family, while every primitive kernel has a unique exact Perron state. |
| 6. Simplest alternative | CLEAN | Haar appears because a doubly stochastic counting-metric kernel was chosen, not because CST secretly selected it. |
| 7. Falsifiability | CLEAN | An inherited primitive diagonal channel or an independently fixed non-Haar reflection metric would overturn the conclusion. |

Reproduction:

```text
python working/support_canonical_reflection_transfer_selection_gate.py
```
