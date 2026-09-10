# All-causet coherent edge-Haar state gate

## Verdict

Once the trivial coherent-character/Haar ray is chosen, it defines a canonical projective state on the immutable Hasse-edge archive of every finite causet. Maximal append factorizes the edge space and every independent-birth square refoliates exactly. This closes existence for the core decoration carrier, not for the full register package. A copied recomputed incidence view is the obstruction: if that future record is forgotten by ordinary partial trace, the old coherent archive is dephased with trace distance 1-9^(-rank B_+), at least 8/9 whenever the old incidence rank is nonzero. Increment-only records avoid the defect, and the view-aware channel that uncomputes the child view, traces new archive factors, then recomputes the parent view restores exact projectivity and composes on nested appends. Therefore the all-causet object must be a quantum process with named restriction channels, not a family of pure boundary vectors connected by bare partial trace on every materialized register view. This proves existence after a state ray is chosen; it does not derive that choice from CST.

## Exact construction

For every finite causet `C`, put one `l2(F3^2)` factor on every immutable
Hasse edge and define

```text
Omega_C = tensor_(e in E(C)) |+><+|_e.
```

A maximal append never removes an old Hasse edge, hence

```text
H_child = H_parent tensor H_new,
Tr_new(Omega_child) = Omega_parent.
```

Every causet is obtainable by successive maximal appends along a natural
labelling.  Independent appends add disjoint edge-factor sets; exchanging the
newborns gives the canonical refoliation unitary.  The construction is also
invariant under every causet automorphism because those merely permute equal
edge factors.

The state has uniform decoration probabilities.  Every nonzero linear cycle
read is Haar, so the one-cycle value is `t=1/3`, `r=1`; the law/state cone then
requires exactly `0<q0<1`.

## Materialized-read obstruction

Let the child store the recomputed full unsigned incidence read in an
orthogonal register.  If the new edge and that future read are forgotten by
ordinary partial trace, two old edge assignments retain coherence exactly
when their difference lies in `ker(B_+)`.  Therefore

```text
purity = 9^(-rank_F3(B_+)),
distance from the pure coherent parent = 1-9^(-rank_F3(B_+)).
```

The smallest nontrivial case is already `8/9`, verified explicitly over all
old/new `F3^2` labels.  This is ordinary measurement backaction, not a failure
of conservation.  An increment-only record has zero disturbance.  So does
the view-aware restriction

```text
R_(D->C)(rho)
  = U_C [Tr_(new edges,view_D)(U_D^dagger rho U_D)
         tensor |0><0|_(view_C)] U_C^dagger,
```

where `U_X` reversibly copies the deterministic view `f_X(a)` from the edge
archive.  It uncomputes the child view, forgets only new archive factors, and
recomputes the parent view.  These channels compose exactly along nested
appends even when the materialized views themselves do not restrict by a
tensor-factor trace.

Consequently, a coherent all-causet state cannot simultaneously mean:

1. a pure state on every materialized register snapshot;
2. orthogonal publication of recomputed reads; and
3. ordinary partial trace as the restriction map.

At least one phrase must change.  The constructive repair is to treat `Omega`
as a state/process on the immutable edge archive with explicit view-
maintenance, publication and restriction channels.  Durable published
records remain in the history; materialized current views are not additional
timeless tensor factors.  The present theorem supplies the restriction for
all deterministic archive views.  Stochastic measurement outcomes and
independent payload sectors still require their process instruments.

## Conditional uniqueness

There are `9` monoidal coherent
character rays on one `F3^2` edge, all with Haar label probabilities and all
translation-invariant as density matrices.  Strict vector invariance under
every independent translation together with reflection selects the trivial
character and hence `|+>`, but that is an explicit cosmological-state symmetry
principle.  Covariance of the law alone does not impose it.

## Census

| quantity | result |
|---|---:|
| naturally labelled causets at 0..5 events | `[1, 1, 2, 7, 40, 357]` |
| maximal-append transitions | `407` |
| edge-factorization failures | `0` |
| independent-birth diamonds | `3645` |
| refoliation/CSG-weight failures | `0` / `0` |
| two-step view-recovery chains | `406` |
| recovery-composition failures | `0` |
| incidence kernel counts checked | `408` |
| incidence kernel-count failures | `0` |
| nontrivial full-read instances | `376` |
| minimum nontrivial trace distance | `8/9` |
| maximum nontrivial trace distance | `728/729` |

## Scope

Analytic for every finite causet under maximal append on the immutable F3^2 Hasse-edge archive; exhaustive naturally-labelled causet corroboration through 5 events and independent-birth diamonds through four parent events. The full-read formula holds for every finite parent incidence matrix. The gate does not construct the complete payload/comparison/record Omega, derive the publication trigger, select CSG couplings, or establish continuum quantum gravity.

## Premortem

| check | status | note |
|---|---|---|
| 1. Analytical test first | CLEAN | edge factorization and the Schur-dephasing formula are proved before the finite census |
| 2. Observable well-defined | CLEAN | the gate compares channels and trace distance on the old edge algebra |
| 3. Smuggled assumptions | CLEAN | monoidality, orthogonal reads and ordinary partial trace are explicit; state invariance is not inferred from law covariance |
| 4. Physical vs artifact | CLEAN | the identities are independent of enumeration and natural labels |
| 5. Effect size | CLEAN | the full-read disturbance is exact and at least 8/9 at nonzero rank |
| 6. Simplest alternative | CLEAN | ordinary record-induced measurement backaction is the stated explanation, not emergent gravity |
| 7. Falsifiability | CLEAN | edge loss, a failed birth diamond, or a nontrivial full read preserving the pure marginal would falsify the claims |

## Machine tests

| test | status |
|---|---:|
| every_maximal_append_preserves_every_old_Hasse_edge | PASS |
| every_child_edge_space_factors_as_parent_times_new_edges | PASS |
| coherent_edge_Haar_partial_trace_is_projective | PASS |
| coherent_edge_Haar_is_automorphism_invariant | PASS |
| all_independent_birth_diamonds_refoliate_by_newborn_swap | PASS |
| transitive_percolation_path_weights_match_on_every_checked_diamond | PASS |
| full_incidence_read_disturbs_every_nontrivial_coherent_parent | PASS |
| rank_zero_parents_have_no_full_read_disturbance | PASS |
| rank_one_read_control_has_exact_eight_ninths_trace_distance | PASS |
| every_censused_incidence_kernel_has_the_rank_nullity_size | PASS |
| increment_only_records_preserve_the_old_coherent_marginal | PASS |
| explicit_uncompute_restores_the_old_coherent_marginal | PASS |
| view_aware_restrictions_compose_on_every_checked_append_chain | PASS |
| coherent_Haar_one_cycle_ratio_is_t_one_third | PASS |
| t_one_third_lies_in_the_compatibility_cone_exactly_when_q0_is_below_one | PASS |
| strict_translation_plus_reflection_state_axiom_selects_the_trivial_character_ray | PASS |
| law_covariance_alone_is_not_promoted_to_state_selection | PASS |
| full_all_register_Omega_is_not_claimed_constructed | PASS |

Reproduction:

```text
python working/support_all_causet_edge_haar_state_gate.py
```
