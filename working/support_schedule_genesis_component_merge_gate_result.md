# Genesis schedule versus component-merge gate

## Verdict

**GENESIS PASS / INDEPENDENT-TO-GLOBAL FAIL / LOCAL REPAIR WITH COST.**  One
schedule register shared before the components disconnect gives exact merge
cylinders.  Independently seeded components cannot later become the homogeneous
global colored law without retroactively changing their old joint marginal.

## The minimal merge square

Begin with two disjoint color-0 bridge supports and later add a color-1
connector, producing the path `(0,1,0)`.

With one genesis schedule `lambda`, the disconnected old supports are already
correlated by a common cause.  Marginalizing the connector from the final law
returns exactly that old law: the unconditioned and branch-resolved cylinder
residuals are both zero.

With independent component schedules, the old POVM is instead the product of
two `mu=1/2` effects.  Its max effect mismatch with the required global
restriction is `0.003472`.  On the
coherent product phase the probability distributions differ by TV
`0.111111`.

This is an exact obstruction: no conditional law for a future connector can
alter an already fixed old marginal while still satisfying the cylinder.

## A no-rewrite local repair

Keep `lambda_left` and `lambda_right`.  Measure the connector sharply only in
the branch where both adjacent old supports are fair; publish it fairly in the
other three branches.  The resulting eight effects are positive, normalized,
reflection covariant, and preserve the independent old-region cylinder
exactly.

The price is

```text
old bridge strengths       mu = 1/2
connector strength         mu = 1/4
schedule registers kept    lambda_left and lambda_right
```

The connector geometry TV falls from `0.027849` in
the homogeneous global law to `0.013924`.  The
repair is therefore viable but inhomogeneous, and repeated component mergers
accumulate schedule ancestry unless a bounded sufficient statistic is found.

## Cosmological meaning

Within this colored scheduling architecture, the minimal homogeneous,
bounded-memory solution is one global palette-phase register in the
genesis/boundary state.  It does not signal: it is an ordinary shared-past
common cause.  But it correlates disconnected components before any support
path joins them; the old-record mutual information changes from
`0.000000e+00` bits for independent seeds to
`5.516341e-02` bits for the shared seed on the test phase.

Thus `lambda` is boundary-state freedom, not a derived local growth coupling.

## Gates

| test | status |
|---|---|
| shared_genesis_schedule_closes_unconditioned_merge_cylinder | PASS |
| shared_genesis_schedule_closes_branch_resolved_merge_cylinder | PASS |
| independent_component_schedules_fail_global_merge_effect_cylinder | PASS |
| independent_component_failure_has_operational_probability_witness | PASS |
| no_rewrite_component_merge_repair_is_positive_and_normalized | PASS |
| no_rewrite_repair_preserves_independent_old_component_cylinder | PASS |
| no_rewrite_repair_keeps_old_mu_one_half_but_connector_mu_one_quarter | PASS |
| no_rewrite_repair_is_path_reflection_covariant | PASS |
| no_rewrite_repair_is_not_the_homogeneous_global_schedule_law | PASS |
| connector_retains_nonzero_but_reduced_geometry_signal | PASS |

| diagnostic | value |
|---|---:|
| genesis_unconditioned_merge_cylinder | 0.000000e+00 |
| genesis_branch_resolved_merge_cylinder | 0.000000e+00 |
| independent_components_to_global_effect_obstruction | 3.472222e-03 |
| independent_components_to_global_probability_TV | 1.111111e-01 |
| independent_old_record_MI_bits | 0.000000e+00 |
| genesis_shared_old_record_MI_bits | 5.516341e-02 |
| repair_minimum_effect_eigenvalue | 2.242547e-03 |
| repair_normalization | 0.000000e+00 |
| repair_old_component_cylinder | 0.000000e+00 |
| repair_left_mu_one_half_marginal | 0.000000e+00 |
| repair_right_mu_one_half_marginal | 0.000000e+00 |
| repair_connector_mu_one_quarter_marginal | 0.000000e+00 |
| repair_reflection_covariance | 0.000000e+00 |
| repair_vs_global_law | 9.101807e-03 |
| global_connector_geometry_TV | 2.784869e-02 |
| repair_connector_geometry_TV | 1.392435e-02 |

## Consequence

```text
global genesis schedule       homogeneous strength, exact merges, one state bit
independent local schedules   cannot merge into that law
no-rewrite local repair       exact old cylinder, weaker connectors, growing ancestry
```

The next question is no longer where to put an arbitrary new bit.  It is
whether `lambda` can be identified with an already existing conserved or
boundary sector—the incidence/homology ledger, a palette-phase character, or
the cone-completion evaluation state.  If so, the colored quantum law would
reuse the universe's existing global state rather than postulate another one.
