# Overlapping weighted-reservoir regional-net gate

## Verdict

**WEAK CONTEXTUAL OVERLAP PASS / STRONG REGIONAL NET RESTORES A LATENT TOTAL ORDER.**

The single-region reservoir theorem survives.  What does not follow from it is
how two overlapping regions correlate their representative choices.  For
`A={a,b}` and `B={b,c}`, every covariant coupling with the correct uniform
marginals is

```text
P(a,b)=t,       P(a,c)=1/2-t,
P(b,b)=1/2-t,   P(b,c)=t,       0 <= t <= 1/2.
```

Thus one-region exchangeability and overlap reflection symmetry leave an
entire interval of joint laws.  This is not a numerical ambiguity.

## A weak contextual quantum cap exists

At `t=1/2`, the shared event is never selected twice.  On an arbitrary
correlated tripartite carrier the joint channel is

```text
J(rho_abc) = [rho_ab + rho_bc]/2.
```

Its first marginal is `(rho_a+rho_b)/2` and its second is
`(rho_b+rho_c)/2`.  The numerical audit gives marginal residual
`5.551e-17`, trace residual `1.110e-16`,
and minimum output eigenvalue `0.077847`.  The formula is
CPTP analytically because it is a convex mixture of partial traces.

This proves existence for the specified overlap, not naturality of a net.  The
choice `t=1/2` is a new contextual joint-cap rule.

## Strong regional coherence restores priority

There are 24 deterministic choice functions on all nonempty subsets of three
events.  Exact path independence leaves six.  Those six are precisely
"choose the least event in one total order."  Requiring every subset choice to
be uniform uniquely weights the six orders by `1/6`.

Fresh independent reservoir coins assign the 24 functions uniformly, so the
probability of path independence is only `1/4`; failure probability is `3/4`.
The unique strong exchangeable net induces `t=1/6` on the overlap and selects
the shared event for both regions with probability `1/3`.

Consequently, a strong all-region selector is exactly the structure the
reservoir cap had appeared to remove: a latent exchangeable random total order,
realizable by a random permutation or iid continuous priorities.  A finite
`N`-event realization carries `log2(N!)` order bits; an append-consistent
unbounded realization needs an equivalent growing order/rank structure.

## Quantum consequence

On the shared-winner branch, treating both caps as simultaneous independent
carrier outputs would require an exact fanout `|psi> -> |psi>|psi>`.  For
`|0>` and `|+>`, squared fidelity would change from `1/2` to `1/4`, contradicting
fidelity preservation by an isometry.  Classical records can be copied;
unknown quantum carriers cannot.

The safe architecture is therefore:

```text
active quantum caps form a laminar, consuming hierarchy;
non-nested overlapping regions are alternative observable views,
unless an explicit contextual collision-free joint cap is added;
classical coarse records may fan out after publication.
```

This does not retract the weighted-reservoir result.  It identifies its exact
domain: a causal renormalization tree/forest or one completed-region boundary
at a time, rather than a simultaneous projective family of independent quantum
outputs for every overlapping region.

## Gates

| test | status |
|---|---|
| all_overlap_couplings_have_the_required_uniform_region_marginals | PASS |
| region_exchange_and_a_c_reflection_leave_every_t_coupling_covariant | PASS |
| one_region_marginals_and_covariance_do_not_select_the_overlap_parameter | PASS |
| collision_free_contextual_selector_coupling_exists | PASS |
| independent_region_coins_have_a_nonzero_shared_carrier_collision | PASS |
| collision_free_joint_cap_has_both_reservoir_channels_as_exact_marginals | PASS |
| collision_free_joint_cap_is_positive_and_trace_preserving_on_the_test_state | PASS |
| joint_cap_formula_is_CPTP_by_convex_partial_trace_construction | PASS |
| exactly_six_of_twenty_four_three_event_choice_functions_are_path_independent | PASS |
| every_path_independent_choice_function_is_choice_by_a_total_order | PASS |
| exchangeability_uniquely_fixes_the_six_total_orders_to_weight_one_sixth | PASS |
| fresh_independent_subset_coins_fail_path_independence_with_probability_three_quarters | PASS |
| the_unique_exchangeable_strong_net_is_the_t_one_sixth_overlap_coupling | PASS |
| the_strong_path_independent_net_reuses_the_shared_representative_with_probability_one_third | PASS |
| public_shared_winner_fanout_is_rejected_by_the_no_cloning_fidelity_witness | PASS |
| a_strong_all_region_selector_requires_growing_total_order_information | PASS |

## Premortem ledger

| check | status | note |
|---|---|---|
| Analytical test first | CLEAN | The two-region transportation family and all 24 three-event choice functions are solved exactly. |
| Observable well-defined | CLEAN | One-region marginals, contextual joint outputs, and a global path-independent net are kept distinct. |
| Smuggled assumptions | FLAG PRICED | Choosing t or demanding path independence is additional overlap dynamics, not a consequence of the one-region cap. |
| Physical vs algorithmic | CLEAN | The classifications use unlabeled region incidence and covariance; fresh implementation coins are tested as a rejected control. |
| Effect size | CLEAN | The underdetermination is a full interval, path failure is 3/4, and shared-winner reuse is 1/3. |
| Simplest alternative | CLEAN | The apparent freedom is identified as unspecified coin correlation, not emergent physics. |
| Falsifiability | CLEAN | A non-order path-independent choice function or a unique covariant t would overturn the classification. |

Reproduction:

```text
python working/support_overlapping_reservoir_net_gate.py
```
