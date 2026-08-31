# Symmetric endpoint-kernel decorated CSG backreaction gate

## Verdict

**A NONTRIVIAL DECORATION/STATE-SENSITIVE AMBIENT CSG LAW EXISTS: INDEPENDENT DIRECT SELECTION WITH A SYMMETRIC DURABLE-ENDPOINT KERNEL IS EXACTLY NORMALIZED, BELL-LOCAL, AND DGC. DGC REJECTS THE NAIVE SOURCE-ONLY HAZARD AND FORCES SYMMETRY ON FULL-SUPPORT TYPES. THE RESULTING MAXIMAL FRONTIER IS A TYPE-DEPENDENT POISSON-BINOMIAL PROCESS, SO THE COSMOLOGICAL TYPE STATE CHANGES CAUSAL GEOMETRY. THE OPEN BRIDGE IS TO CONSTRUCT/SELECT THE DURABLE ENDPOINT TYPE FUNCTORIALLY FROM THE CONSERVED INCIDENCE-PROVENANCE ARCHIVE.**

## Exact construction

Give every event a durable type `a`.  A newborn first receives type `b` from
the state `mu`, then independently selects each old event `x` with probability
`p(a_x,b)`.  Transitive closure turns the selection mask into a precursor
down-set `P`.  Summing the redundant internal selections gives exactly

```text
Pr(P,b|C,a)=mu(b)
             product_(x in Max(P)) p(a_x,b)
             product_(y outside P) [1-p(a_y,b)].
```

It normalizes for every marked parent.  A disjoint spectator outside both
compared precursors contributes the same factor to numerator and denominator,
so register-aware Bell ratios are unchanged.

## Why symmetry is load-bearing

For two incomparable births of types `a,b`, the two growth orders differ only
by the absent-link factors

```text
1-p(a,b)  versus  1-p(b,a).
```

Full-support DGC therefore forces `p(a,b)=p(b,a)`.  The source-only/asymmetric
control has exact defect `1/4`;
the symmetric kernel has zero defect on all `111573` exhausted
diamonds.  Its complete marked-history weight is

```text
product_events mu(type)
product_Hasse_links p(a,b)
product_incomparable_pairs [1-p(a,b)],
```

a function only of the final marked causet.

## Genuine state-to-geometry response

For the same bare two-point antichain and newborn type zero, changing only the
durable parent marks changes full-versus-empty precursor odds from
`9` to
`1`, an
exact odds ratio `9`.
On the equal-mark parent, changing the reflection-even newborn state from Haar
to `(1/2,1/4,1/4)` changes the full-precursor probability by
`1/12`.
This is not a redefinition of ordinary `p`: one bare geometry receives
different probabilities according to durable type data and its state.

## Typed causal frontier

The maximal frontier obeys the conditional Poisson-binomial recursion

```text
K_a(n+1)=1[newborn type=a]
         +Binomial(K_a(n),1-p(a,newborn type)).
```

For state `mu`, put `r_a=sum_b mu_b p(a,b)`.  Then

```text
E[K_a(n)]=mu_a [1-(1-r_a)^n]/r_a,
E[K_a(infinity)]=mu_a/r_a.
```

For the biased reflection-even state:

| type | birth probability | retirement probability | stationary mean frontier count |
|---:|---:|---:|---:|
| 0 | `1/2` | `1/2` | `1` |
| 1 | `1/4` | `3/8` | `2/3` |
| 2 | `1/4` | `3/8` | `2/3` |

The total stationary frontier mean is
`7/3`, versus
`12/5` for Haar.
Births and causal retirements balance to exactly one per append in both cases.

## Finite certificate

- direct selection masks audited: `160293`;
- marked parent cases: `3451`;
- marked five-event final causets: `86751`;
- DGC squares: `111573`;
- Bell spectator comparisons: `59976`;
- every exact residual: zero.

## Scope and next bridge

This is a real consistent **diagonal state-to-geometry backreaction model
family**, not a selected law and not yet coherent quantum backreaction.
The durable type is not the mutable unsigned vertex-charge sum.  The existing
one-event provenance tower and the essentially unique holonomy/provenance
Fourier pairing provide a certified candidate carrier on their finite
supports, but no all-causet endpoint-type functor or kernel/state selector has
been derived.

The next gate is therefore concrete: put this symmetric kernel on the smallest
certified provenance tower and test anchor-chart independence, incidence-edge
refinement, and refoliation.  A pass would join conserved incidence memory to
ambient causal geometry; a failure would show that the abstract marked-CST
law cannot be realized by the project's actual conserved archive.

## Tests

| test | status |
|---|---:|
| direct_selection_masks_aggregate_to_the_typed_precursor_formula | PASS |
| typed_precursor_probabilities_normalize_for_each_newborn_type | PASS |
| newborn_state_and_precursor_joint_law_normalizes | PASS |
| old_causal_and_type_archive_is_immutable | PASS |
| typed_maximal_frontier_update_is_exact | PASS |
| marked_history_weight_is_a_final_causet_function | PASS |
| symmetric_kernel_closes_every_exhausted_DGC_square | PASS |
| disjoint_spectators_cancel_from_every_exhausted_Bell_ratio | PASS |
| asymmetric_source_only_control_fails_the_two_birth_DGC_square | PASS |
| kernel_symmetry_removes_the_two_birth_DGC_defect | PASS |
| same_bare_geometry_has_decoration_dependent_precursor_odds | PASS |
| newborn_type_state_changes_the_geometry_marginal | PASS |
| Haar_and_biased_states_have_distinct_stationary_frontier_means | PASS |
| stationary_birth_and_retirement_rates_balance_exactly | PASS |
| ordinary_transitive_percolation_is_the_constant_kernel_subfamily | PASS |
| existing_incidence_and_provenance_bridge_certificates_are_inherited | PASS |
| all_causet_endpoint_type_and_state_selection_remain_explicit_bridges | PASS |
| continuum_and_Einstein_dynamics_are_not_claimed | PASS |

## Reproduction

```text
python working/support_symmetric_endpoint_kernel_csg_backreaction_gate.py
```
