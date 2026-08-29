# Causal retirement-sink growth gate

## Verdict

**CAUSAL RETIREMENT GIVES A DGC-COMPATIBLE NON-GELLING ACTIVE FRONTIER, AT AN
EXPLICIT PRICE.**

The positive construction is simple.  Maintain `K` exclusive active block
handles.  A selected pair meets at a local common-future cap.  With probability
`1-rho`, its combined block returns to the active frontier and one fresh
singleton fills the other port.  With probability `rho`, the combined block is
moved to an immutable sink and two singleton handles fill the ports.  Both
branches preserve width `K`, and exactly

```text
active mass + sink mass = initial mass + singleton birth mass.
```

Nothing is erased.  Retirement means loss of eligibility for future mergers,
not deletion from the causet or its durable record.

## Branch-resolved DGC

The two disjoint transaction maps commute for every survive/retire outcome,
including their public sink records and replacement births.  The normalized
cylinder was checked before averaging over the retirement coin:

| selector | branch `(e,f)` | W after e | W after f | relative residual |
|---|---|---:|---:|---:|
| constant | survive_survive | 10 | 10 | 0.000000 |
| constant | survive_retire | 10 | 10 | 0.000000 |
| constant | retire_survive | 10 | 10 | 0.000000 |
| constant | retire_retire | 10 | 10 | 0.000000 |
| pair_sum | survive_survive | 116 | 116 | 0.000000 |
| pair_sum | survive_retire | 116 | 72 | 0.379310 |
| pair_sum | retire_survive | 100 | 116 | 0.137931 |
| pair_sum | retire_retire | 100 | 72 | 0.280000 |

The constant selector closes every branch exactly because the active width is
unchanged, so `W=binom(K,2)` everywhere.  The earlier `n+m` selector fails once
retirement has positive support: retirement changes active mass by an amount
depending on the chosen pair, and the next normalization sees it.  Therefore
full branch-resolved DGC narrows the affine class to its constant member.  This
is a real constraint, not an outcome-coarse-grained pass.

## Analytic non-gel result

Let `M=sum_i n_i` be active mass and `Q=sum_i n_i^2`.  Uniform pair selection
gives the exact conditional drift

```text
E[Delta M | S] = 1+rho-(2rho/K)M,
```

and hence stationary mean

```text
E[M] = K(1+rho)/(2rho).
```

More strongly,

```text
E[Delta M^2 | S]
 <= -(2rho/K)M^2
    + [2(1-rho)+4rho-8rho/K]M
    + (1-rho)+4rho.
```

For every `rho>0`, this is a strict Foster-Lyapunov negative quadratic drift.
The second mass moment obeys

```text
E[Delta Q | S]
 = (1-rho)+2rho
   + 2(1-rho)M^2/[K(K-1)]
   - [2(1-rho)/[K(K-1)] + 2rho/K]Q.
```

Once `M^2` is controlled, `Q` has a strict negative linear drift.  The active
frontier is therefore positive recurrent and cannot form the earlier
ever-growing coagulation gel.  The identities and bound were checked exactly
on 87,296 state/parameter cases with zero
residual and zero bound violations.

## Scaling confirmation

Simulation is only a control on the analytic result: width 16, 200,000
transactions, three fixed seeds per `rho`, with the first 20,000 discarded.

| rho | predicted mean M | empirical mean M | predicted mean Q | empirical mean Q | Q relative error | max active/universe | max retired block/universe |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 0.05 | 168.000 | 167.685 | 22252.333 | 22711.426 | 0.0206 | 0.000857 | 0.004180 |
| 0.10 | 88.000 | 87.755 | 3676.632 | 3751.303 | 0.0203 | 0.000704 | 0.001927 |
| 0.25 | 40.000 | 39.829 | 326.500 | 321.356 | 0.0158 | 0.000224 | 0.000336 |
| 0.50 | 24.000 | 23.942 | 59.733 | 59.050 | 0.0114 | 0.000117 | 0.000103 |

Every run preserves the append-only mass ledger exactly.  Active mass remains
finite while total causet mass grows, and no retired block becomes a
macroscopic fraction of the accumulated universe.  The ensemble second moments
agree with the exact closed stationary solution within
`0.0206` relatively.  Individual half-run `Q` ratios
range from `0.622` to `1.429` near the small-`rho`
boundary, honestly exposing slow mixing rather than motivating a relaxed
window threshold.  At `rho=0` the negative drift disappears and the model
returns to the previously proved gelling boundary.

## What has—and has not—been achieved

This is the first clean positive resolution of the normalized-DGC/infrared
tension in this branch: keep the selector simple and covariant, and move the
scale control into whether a causal block remains on the active frontier.  It
also fits the append-only-log reading unusually well: old transactions remain
durable, while only a bounded working set is eligible for new transactions.

But three ingredients are new inputs, not consequences of bare CST:

1. the exclusive active-handle frontier inherited from the laminar cap forest;
2. fixed frontier width and outcome-dependent singleton replacement; and
3. the unfixed retirement probability `rho`.

For positive `rho` the stationary scale is `O(K/rho)`, so the model stabilizes
the infrared but does not derive a scale hierarchy or select its coupling.
Nor has this gate yet built the quantum instrument that transfers an arbitrary
carrier into the sink without violating cap covariance.  That is now the
load-bearing next test.

## Gates

| test | status |
|---|---|
| retirement_transaction_preserves_fixed_active_width_in_every_branch | PASS |
| disjoint_retirement_transaction_maps_commute_branch_by_branch | PASS |
| constant_selector_closes_every_supported_branch_resolved_cylinder | PASS |
| nonconstant_pair_sum_selector_fails_with_supported_retirement_branches | PASS |
| positive_retirement_reduces_the_affine_DGC_selector_to_constant_rate | PASS |
| active_plus_sink_mass_equals_initial_plus_birth_mass_in_every_simulation | PASS |
| mass_drift_identity_is_exact_on_the_exhaustive_grid | PASS |
| stationary_mean_active_mass_formula_is_finite_for_every_positive_rho | PASS |
| mass_square_has_a_strict_negative_quadratic_drift_for_positive_rho | PASS |
| mass_square_drift_bound_holds_on_the_exhaustive_grid | PASS |
| second_mass_moment_drift_identity_is_exact_on_the_exhaustive_grid | PASS |
| second_mass_moment_has_a_strict_negative_coefficient_for_positive_rho | PASS |
| simulation_mean_active_mass_matches_the_exact_stationary_formula | PASS |
| simulation_active_mass_is_negligible_relative_to_append_only_universe_mass | PASS |
| simulation_largest_retired_block_is_nonmacroscopic | PASS |
| simulation_ensemble_second_moment_matches_the_exact_stationary_formula | PASS |
| near_boundary_time_window_second_moment_is_reported_without_threshold_relaxation | PASS |
| rho_zero_recovers_the_unretired_gelling_boundary | PASS |
| rho_is_a_new_unfixed_coupling_not_a_CST_prediction | PASS |
| exclusive_active_handles_and_replacement_births_are_new_structure | PASS |
| classical_growth_stability_does_not_yet_supply_a_quantum_sink_lift | PASS |


## Premortem ledger

| check | status | note |
|---|---|---|
| 1. Analytical test first | CLEAN | Exact cylinder and drift identities are established before simulation. |
| 2. Observable well-defined | CLEAN | Active mass, immutable sink mass, total append-only mass, and active second moment are reported separately. |
| 3. Smuggled assumptions | FLAG PRICED | `rho`, fixed active width, and replacement births are explicitly new model inputs; the result is only an existence proof. |
| 4. Physical vs artifact | CLEAN | Retirement is a local cap outcome rather than an age or global-step cutoff; branch cylinders are checked before averaging. |
| 5. Effect size | CLEAN | Stability follows from strict drift signs for every positive `rho`, not a finite-run decrease. |
| 6. Simplest alternative | CLEAN | The mechanism is openly an open-frontier reset process; no deeper gravitational interpretation is assigned yet. |
| 7. Falsifiability | CLEAN | A nonzero branch cylinder, mass-ledger residual, or loss of negative drift at positive `rho` would reject the construction. |

Reproduction:

```text
python working/support_causal_retirement_sink_growth_gate.py
```
