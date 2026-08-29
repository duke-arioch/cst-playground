# Repeated-cycle append/reflection stationarity gate

## Verdict

**REPEATED LEGAL CYCLE APPEND DOES NOT SELECT `x/q`.**

## The legal infinite family

Start with one minimum, two incomparable middle events, and `N`
incomparable tops above both middles.  Each top adds one cycle.  Exact
incidence ranks give

```text
H1(P_N;F3)=F3^N.
```

| tops `N` | vertices | Hasse edges | `dim H1` | causal automorphisms |
|---:|---:|---:|---:|---:|
| 1 | 4 | 4 | 1 | 2 |
| 2 | 5 | 6 | 2 | 4 |
| 3 | 6 | 8 | 3 | 12 |
| 4 | 7 | 10 | 4 | 48 |
| 5 | 8 | 12 | 5 | 240 |
| 6 | 9 | 14 | 6 | 1440 |
| 7 | 10 | 16 | 7 | 10080 |

The automorphism group is `S2(middles) x S_N(tops)`: top permutations permute
cycle coordinates and the middle swap sends every `g_j` to `-g_j`.  There is
no shear.

For every reflection-symmetric first-cycle state `p`, the exact stationary
extension is

```text
P_N(g_1,...,g_N)=product_j p(g_j).
```

It is normalized, invariant under every causal automorphism, and marginalizing
the newest cycle returns `P_(N-1)` exactly:

| `p0` | `x/q=p1/p0` | tested through `N` | maximum marginal residual |
|---:|---:|---:|---:|
| `1/5` | `2` | 7 | `0` |
| `1/3` | `1` | 7 | `0` |
| `1/2` | `1/2` | 7 | `0` |
| `4/5` | `1/8` | 7 | `0` |

The machine audit exhausts all `3^N` holonomy records through `N=7`.

## Full archive construction

The extension exists before quotienting to holonomy.  Keep the shared old edge
labels `a,b`.  At each new top choose `g_j~p`, choose one new edge `c_j`
uniformly, and set

```text
d_j=a-b+c_j-g_j mod 3.
```

Through four tops the audit exhausts archives as large as
`59049` states.  Normalization, ancestral
marginalization, induced holonomy product, middle reflection, and every
adjacent top-order swap have residual zero.  This upgrades the preceding
first-availability witnesses to an exact all-depth theorem on this infinite
causet family.

Stationarity does not imply independence.  The correlated family in which all
`g_j` share one common value drawn from `p` is also normalized, exchangeable,
reflection covariant, and cylindrically consistent at every depth.  Its
two-cycle equality probability differs from the product state by as much as
`2/3` in the tested
family.

## The tempting shear selector and why it is conditional

The oppositely oriented theta causet has one bottom, three middle branches,
and one top.  Its six causal path automorphisms include four genuine shears of
the two-dimensional holonomy basis.  A product state `p tensor p` is invariant
under those shears only at

```text
p0=1/3  (uniform),
p0=1    (zero holonomy).
```

| `p0` | maximum product/shear residual |
|---:|---:|
| `0` | `1/4` |
| `1/5` | `2/25` |
| `1/3` | `0` |
| `1/2` | `1/16` |
| `4/5` | `7/100` |
| `1` | `0` |

Strict positivity would discard the zero-flux endpoint and leave uniformity.
But this does not select the repeated-top state.  At two cycles the two
orientations have the same undirected graph and the same `H1` rank, yet one has
two middle events and two maxima while the other has three middles and one
maximum.  They are nonisomorphic causal sets.  DGC transports decorations
within one causet; it does not impose the shear equation of one causal
orientation on the other.

More decisively, shear symmetry by itself does not select the marginal.  The
complete theta-invariant, conjugation-symmetric joint state has weights

```text
J(0,0)=a,
J(g,h)=b for g!=h,
J(1,1)=J(2,2)=c,
a+6b+2c=1.
```

Its marginal is `p0=a+2b`, `p1=p2=c+2b`.  Every reflection-symmetric `p`
occurs, with one remaining correlation coordinate at fixed interior `p`.
Uniformity arose only when **product/Markov factorization** was imposed as
well as shear covariance.  That factorization is the load-bearing additional
dynamical assumption.

## Consequence

The state ratio is no longer merely a small-region freedom.  It has an exact
stationary extension on an infinite legal append family:

```text
derived: conserved H1 growth, causal automorphism transport,
         cylindrical marginalization, fusion-compatible retirement;
free:    reflection-symmetric holonomy state p and its correlations.
```

This is not yet a global state on every causal set.  The next honest selector
is cross-context: use the smallest larger causet containing both a
repeated-top region and a shear-rich theta region, and classify global positive
states whose restrictions agree—without inserting product factorization.

## Gates

| test | status |
|---|---:|
| repeated_top_family_adds_exactly_one_H1_generator_per_top | PASS |
| displayed_cycle_vectors_are_a_complete_H1_basis | PASS |
| causal_automorphisms_are_signed_permutations_without_shear | PASS |
| every_tested_reflection_state_has_an_all_depth_stationary_product_extension | PASS |
| all_product_extensions_are_covariant_under_actual_causal_automorphisms | PASS |
| stationary_correlated_extensions_also_exist | PASS |
| full_archived_edge_append_rule_is_normalized | PASS |
| full_archive_marginal_recovers_the_ancestral_state | PASS |
| archive_rule_induces_the_claimed_product_holonomy_state | PASS |
| archive_rule_is_middle_reflection_and_top_order_covariant | PASS |
| opposite_theta_orientation_contains_real_shears | PASS |
| product_plus_theta_shear_has_only_uniform_and_zero_flux_fixed_points | PASS |
| strict_positive_product_plus_theta_shear_would_select_uniformity | PASS |
| repeated_top_and_theta_path_orientations_are_different_causets | PASS |
| DGC_does_not_transfer_the_theta_shear_equation_to_repeated_tops | PASS |
| theta_symmetry_without_product_factorization_still_leaves_every_marginal | PASS |
| product_factorization_is_the_load_bearing_uniformity_assumption | PASS |
| repeated_cycle_stationarity_does_not_select_x_over_q | PASS |
| all_causal_set_geometries_are_not_covered_by_the_constructive_family | PASS |
| continuum_quantum_gravity_is_not_established | PASS |

## Premortem ledger

| check | status | note |
|---|---|---|
| 1. Analytical test first | CLEAN | Incidence ranks and the product/correlated projective families give exact all-depth formulas before finite checks. |
| 2. Observable well-defined | CLEAN | Archived edge labels, oriented holonomies, causal orientation, and generator coordinates are kept distinct. |
| 3. Smuggled assumptions | CLEAN | Product factorization is a constructive witness and a separately labeled shear control, never treated as forced. |
| 4. Physical vs artifact | CLEAN | Only actual causal automorphisms act; nonisomorphic orientations are not equated. |
| 5. Effect size | CLEAN | Survival of the state coordinate is exact at every depth in the theorem family. |
| 6. Simplest alternative | CLEAN | The absence of shear in the repeated-top automorphism group explains nonselection. |
| 7. Falsifiability | CLEAN | A shear in the actual repeated-top action, failed archive marginal, or unique correlated theta marginal would overturn the conclusion. |

Reproduction:

```text
python working/support_repeated_cycle_stationarity_gate.py
```
