# Stratified typed-growth normalization gate

## Verdict

**QUALIFIED PASS WITH A STRATIFIED-TYPED-GROWTH THEOREM AND A COMPLETE-LAW OBSTRUCTION: THE D69 TYPE LEDGER CAN PARAMETERIZE A NORMALIZED LOCAL APPEND KERNEL, BUT ITS ROLES CANNOT BE FLATTENED INTO ONE MENU. TRANSPORT AND CYCLE CLOSURE ARE CAUSAL-GEOMETRY ALTERNATIVES; THE NINE PUBLICATION VALUES ARE CONDITIONAL INSTRUMENT OUTCOMES INSIDE A CHOSEN CLOSURE CYLINDER; AND THE NINE SEAM VALUES ARE CONDITIONAL GLUING-FIBER COORDINATES. FLATTENING EITHER REGISTER OVERCOUNTS ITS CYLINDER BY NINE AND, FOR PUBLICATION, CHANGES THE WITNESS CLOSURE PROBABILITY BY AN ORDER-ONE AMOUNT. A POSITIVE RESPONSE RATIO PRODUCES A VALID LOCAL KERNEL, AND THE C69 HARTLEY EXPONENTIAL IS ONE SUCH WITNESS, BUT COVARIANCE DOES NOT SELECT THAT RESPONSE. DISJOINT LOCAL KERNELS COMMUTE, WHILE GLOBAL ONE-MOVE SOFTMAX NORMALIZATION FAILS THE REFOLIATION SQUARE WHEN LOCAL PARTITION FUNCTIONS DIFFER. A SEPARATE SYMMETRIC SCHEDULER RESTORES IT, BUT THE SCHEDULER IS ALSO UNSELECTED. THE TYPE POTENTIAL IS THEREFORE A CONSISTENT CONDITIONAL INGREDIENT, NOT YET A COMPLETE ALL-CAUSET GROWTH LAW.**

## One minimal causal competition cell

Take a V-shaped parent with two maximal events and require a newborn to meet
a nonempty subset of that maximal front.  The cell has two symmetry-related
one-parent transports and one two-parent cycle closure.  For arbitrary
positive transport and closure weights `t,c`, covariance and normalization
give

```text
P(T_left)=P(T_right)=t/(2t+c),   P(C)=c/(2t+c).
```

Writing `rho=c/t`, several inequivalent kernels survive:

| rho | P(T_left) | P(T_right) | P(closure) |
|---:|---:|---:|---:|
| 0.500000000000 | 0.400000000000 | 0.400000000000 | 0.200000000000 |
| 1.000000000000 | 0.333333333333 | 0.333333333333 | 0.333333333333 |
| 2.000000000000 | 0.250000000000 | 0.250000000000 | 0.500000000000 |
| 1.200936955176 | 0.312408527254 | 0.312408527254 | 0.375182945492 |

The C69 Hartley-exponential choice `rho=2^(delta log2 9)=9^delta` at
`delta=1/12` is a valid witness, not a derivation.  It gives
`P(closure)=0.375182945492`.

## Why the type space must be stratified

The nine publication values are not nine additional geometry moves.  They are
the outcomes of a normalized instrument inside the already selected closure
cylinder.  Each therefore has probability `P(closure)/9`, and summing them
returns `P(closure)` exactly.  Assigning the full closure weight to every
pointer value overcounts that cylinder by nine.  In the witness kernel it
would change the closure marginal from
`0.375182945492` to
`0.843852869200`, an order-one bias of
`0.468669923708`.

The nine F3-squared seam values obey the same coarse-graining identity at a
different categorical level: they refine a fixed glued cylinder, so each
gets one ninth of its mass.  Giving every value the full mass overcounts by
nine.  This is exactly why equal scalar `log2(9)` capacities do not imply
equal dynamical meanings.

## The scheduler is a second missing law component

Two disjoint locally normalized kernels commute exactly.  But if sequential
growth chooses one move from a single global softmax, two sites with local
partition functions `Z_A=3.000000000000` and `Z_B=3.200936955176` give

```text
P(A then B) = 0.060504234796
P(B then A) = 0.064556747034
ratio        = 0.937225581763 = Z_A/Z_B,
```

so the refoliation square fails.  Bell-local branch odds at A remain unchanged
by B, showing that Bell ratios alone do not select or repair the scheduler.
A separately normalized symmetric schedule gives equal recorded orders and
coarse-grains back to the commuting tensor-product endpoint, but that schedule
is additional law data.

## Classification

D70 derives a **stratified typed-growth normal form**: geometry proposals,
instrument outcomes, and gluing fibers are different levels, and flat type
competition violates existing cylinder contracts.  It also derives that
global one-move softmax normalization is not generally refoliation covariant.

C70 is a consistent finite conditional process: declare the active-front
proposal cell, choose a positive response such as `2^(delta K)`, normalize the
geometry alternatives locally, attach publication and seam coordinates as
conditional normalized fibers, and supply a covariant scheduler.  This is a
real construction, but it is not yet a complete all-causet growth law.

## Tests

| test | status |
|---|---:|
| all_upstream_typed_publication_and_seam_certificates_pass | PASS |
| bounded_maximal_front_cell_has_two_transports_and_one_closure | PASS |
| front_swap_exchanges_only_the_two_transport_children | PASS |
| D69_assigns_zero_cycle_capacity_to_transport_and_log9_to_closure | PASS |
| every_positive_local_response_ratio_gives_a_normalized_kernel | PASS |
| relabeling_covariance_forces_equal_transport_probabilities | PASS |
| local_closure_to_single_transport_odds_equal_the_free_ratio_rho | PASS |
| Hartley_exponential_is_one_valid_conditional_response_witness | PASS |
| publication_outcomes_conditionally_sum_to_the_selected_closure_cylinder | PASS |
| publication_flattening_overcounts_the_closure_cylinder_by_nine | PASS |
| flat_publication_competition_changes_the_geometry_marginal | PASS |
| certified_C51_publication_leaves_prior_geometry_marginal_unchanged | PASS |
| seam_values_conditionally_sum_to_the_glued_geometry_cylinder | PASS |
| seam_flattening_overcounts_the_glued_cylinder_by_nine | PASS |
| certified_C35_seam_is_geometry_branch_independent | PASS |
| factorized_disjoint_local_kernels_are_order_independent | PASS |
| global_one_move_softmax_fails_the_unequal_partition_refoliation_square | PASS |
| a_separate_symmetric_scheduler_restores_the_refoliation_square | PASS |
| Bell_local_branch_odds_are_spectator_independent_but_do_not_fix_scheduling | PASS |
| current_contracts_leave_both_response_ratio_and_scheduler_free | PASS |
| typed_roles_require_a_stratified_kernel_not_a_flat_species_softmax | PASS |

## Reproduction

```text
python working/support_stratified_typed_growth_normalization_gate.py
```
