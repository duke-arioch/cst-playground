# Canonical maximal-frontier CSG retirement gate

## Verdict

**A CANONICAL VARIABLE-WIDTH CAUSAL FRONTIER IS ALREADY PRESENT IN TRANSITIVE-PERCOLATION CST: THE ACTIVE HANDLES ARE THE MAXIMAL EVENTS, AND K_(n+1)=1+Binomial(K_n,1-p) EXACTLY. No filler birth, ownership gluing, or extra retirement coin is required. The stationary frontier has mean 1/p and variance (1-p)/[p(2-p)], with one causal retirement per append on average. Along the previously tuned p(N)~log(N)/N trajectory it grows as N/log(N), so it is divergent but subextensive. This is a derived causal working set, not yet quantum backreaction: p is the declared geometry coupling and is structurally inequivalent to the old pair-survival q0. The next missing bridge is a decorated, state-sensitive modification of ambient CSG weights that preserves DGC.**

## Exact causal frontier law

Let `K_n=|Max(C_n)|`.  In transitive percolation, each old event is directly
selected with probability `p`.  An old maximal event has no old descendant,
so it is in the new precursor exactly when directly selected.  The newborn is
always maximal.  Therefore

```text
K_(n+1)=1+Binomial(K_n,1-p).
```

Equivalently, an event born `j` steps ago remains maximal with probability
`(1-p)^j`.  Hence

```text
K_n = sum_(j=0)^(n-1) Bernoulli((1-p)^j),
E[K_n] = [1-(1-p)^n]/p,
Var(K_n) = [1-(1-p)^n]/p
           -[1-(1-p)^(2n)]/[p(2-p)].
```

At fixed positive `p`,

```text
E[K]=1/p,
Var(K)=(1-p)/[p(2-p)],
E[retired tips per append]=p E[K]=1.
```

The single-tip lifetime is geometric with mean `1/p`.  This is a canonical
variable-width working set: the causet itself supplies both activation and
retirement.

## Exact finite causet and DGC audit

Every direct-selection mask on naturally labelled parent causets through five
events was audited, generating all
`4824` six-event causets.  Across
`12131` audited transitions, the
maximal update and immutable-old-archive residuals are zero; the DGC exponent
identity is then checked on all generated six-event causets.
Aggregating direct selections by their transitive precursor reproduces exactly

```text
Pr(P)=p^m(1-p)^(n-varpi),
```

and normalizes with zero residual.  The complete path weight is
`p^(Hasse links)(1-p)^(incomparable pairs)`, so it depends only on the final
causet.  All `376292` disjoint append squares also close exactly.

## Numerical reproduction

Simulation is only a check on the exact stationary law:

| p | seed | exact mean K | empirical mean K | exact variance | empirical variance | retirements/append |
|---:|---:|---:|---:|---:|---:|---:|
| 0.01 | 1729 | 100.000 | 99.950 | 49.749 | 49.780 | 1.0000 |
| 0.01 | 2718 | 100.000 | 99.828 | 49.749 | 51.234 | 1.0000 |
| 0.01 | 31415 | 100.000 | 99.871 | 49.749 | 48.746 | 1.0000 |
| 0.03 | 1729 | 33.333 | 33.304 | 16.413 | 16.654 | 1.0000 |
| 0.03 | 2718 | 33.333 | 33.288 | 16.413 | 16.783 | 1.0000 |
| 0.03 | 31415 | 33.333 | 33.294 | 16.413 | 16.214 | 1.0000 |
| 0.10 | 1729 | 10.000 | 9.996 | 4.737 | 4.767 | 1.0000 |
| 0.10 | 2718 | 10.000 | 9.988 | 4.737 | 4.763 | 1.0000 |
| 0.10 | 31415 | 10.000 | 9.991 | 4.737 | 4.753 | 1.0000 |
| 0.30 | 1729 | 3.333 | 3.330 | 1.373 | 1.379 | 1.0000 |
| 0.30 | 2718 | 3.333 | 3.331 | 1.373 | 1.372 | 1.0000 |
| 0.30 | 31415 | 3.333 | 3.330 | 1.373 | 1.374 | 1.0000 |

Maximum relative mean and variance residuals are
`0.001721` and `0.029863`; the
maximum unit-retirement balance residual is `0.000024`.

## Connection to the existing continuum trajectory

The earlier continuum gate independently tuned `p(N)` to the four-dimensional
Myrheim--Meyer ordering fraction.  It found `Np=a log N+b`.  Without further
fitting, the maximal-frontier theorem predicts:

| N | tuned p | exact E[K_N] | E[K_N]/N | p E[K_N] | log(N) E[K_N]/N |
|---:|---:|---:|---:|---:|---:|
| 128 | 0.02844238 | 34.284 | 0.267842 | 0.975113 | 1.299578 |
| 256 | 0.01818848 | 54.479 | 0.212810 | 0.990897 | 1.180069 |
| 512 | 0.01062012 | 93.763 | 0.183131 | 0.995774 | 1.142430 |
| 1024 | 0.00646973 | 154.365 | 0.150747 | 0.998701 | 1.044901 |

Thus the conditional continuum trajectory has

```text
E[K_N] ~ N/[a log N+b].
```

The causal working set diverges but occupies a vanishing fraction of the
archive.  This is a new cross-observable prediction of the already-tuned
trajectory; it is not a new dimension fit and does not repair that trajectory's
known interval-abundance mismatch with 4D Minkowski sprinklings.

## Separation from the fixed-width pair model

For `K=3` and `0<p<1`, causal retirement has support on `0,1,2,3` retired
tips in one append.  The former block model first selects exactly one pair and
adds filler handles to keep `K` fixed.  Their transition supports differ, so
`p=1-q0` is not an identification licensed by the current contracts.

The fixed-width compatibility-cone and mass-condensation results remain valid
inside that effective block model.  They are not the fundamental maximal-tip
geometry of ordinary CST.  The fusion scale `q0` may instead govern a cap
record/instrument or an additional backreaction channel.

## What remains

This construction is geometry-to-status coupling, not status-to-geometry
backreaction: `p` ignores decorations and the cosmological state.  The next
load-bearing gate is to classify decoration-dependent local modifications of
CSG precursor weights using maximal-frontier reads, while preserving Bell
causality and DGC.

## Gates

| test | status |
|---|---:|
| maximal_frontier_update_identity_holds_on_every_exhausted_transition | PASS |
| append_only_growth_never_mutates_the_old_causal_archive | PASS |
| transitive_percolation_precursor_probabilities_normalize_exactly | PASS |
| aggregated_direct_selections_equal_the_exact_CSG_transition_formula | PASS |
| CSG_path_weight_depends_only_on_final_link_and_incomparability_counts | PASS |
| all_exhausted_disjoint_appends_refoliate_exactly | PASS |
| finite_frontier_distribution_is_exactly_normalized | PASS |
| finite_frontier_mean_formula_is_exact | PASS |
| finite_frontier_variance_formula_is_exact | PASS |
| positive_p_gives_finite_stationary_frontier_mean_and_variance | PASS |
| stationary_births_and_causal_retirements_balance_one_for_one_in_mean | PASS |
| simulation_reproduces_exact_stationary_mean | PASS |
| simulation_reproduces_exact_stationary_variance | PASS |
| simulation_reproduces_unit_retirement_balance | PASS |
| tuned_continuum_trajectory_has_diverging_but_subextensive_frontier | PASS |
| continuum_frontier_scale_is_N_over_logN_conditionally_on_the_existing_p_tuning | PASS |
| canonical_causal_retirement_is_structurally_not_the_old_fixed_width_pair_coin | PASS |
| decoration_dependent_backreaction_on_ambient_CSG_weights_remains_open | PASS |

## Premortem ledger

| check | status | note |
|---|---|---|
| 1. Analytical test first | CLEAN | The frontier recursion, distribution, moments, and lifetimes are exact before simulation. |
| 2. Observable well-defined | CLEAN | Max(C) and its cardinality are intrinsic unlabeled-causet observables. |
| 3. Smuggled assumptions | CLEAN | Transitive-percolation p is an existing declared geometry-law input and is not called selected or identified with q0. |
| 4. Physical vs artifact | CLEAN | Active status is determined by the final partial order; small-state transitions and disjoint orders are exhausted. |
| 5. Effect size | CLEAN | The result is an exact distributional identity with finite and asymptotic scales. |
| 6. Simplest alternative | CLEAN | Stabilization is explicitly ordinary causal tip retirement, not claimed as emergent gravity. |
| 7. Falsifiability | CLEAN | Any failed maximal update, moment identity, DGC exponent, or archive invariant rejects the theorem. |

## Reproduction

```text
python working/support_canonical_maximal_frontier_csg_retirement_gate.py
```
