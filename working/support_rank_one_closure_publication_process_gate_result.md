# Rank-one closure-publication process gate

## Verdict

The first stochastic layer passes conditionally. On the intrinsic rank-one diamond closure, sharp faithful publication is a normalized gauge-invariant affine-covariant controlled-copy instrument with nine equiprobable outcomes on the chosen edge-Haar state. Cylinder probabilities marginalize, prior geometry and disjoint durable spectators are unchanged, repeat readers agree, and two edge-disjoint closures commute branch by branch. Unread publication necessarily dephases the old relative edge mode by trace distance 8/9. The D45 joint uncompute recovers the counterfactual unmeasured parent but erases the fact; a pointer-local do-reset does not restore coherence and differs from conditioning by total variation 8/9. Thus a generative closure-copy law defines a consistent causal process without a distinguished final boundary, but the trigger is genuinely new conditional dynamics and is not selected by bare CST or by the cosmological state.

## Intrinsic closure

The parent is the connected three-event `V` with Hasse edges `(0,1)` and
`(0,2)`.  Appending a maximal event above `1` and `2` produces the diamond and
raises the graph cycle rank from zero to one.  In the oriented edge order

```text
(0,1), (0,2), (1,3), (2,3),
```

the cycle vector `(1,-1,1,-1)` has zero boundary.  Its `F3^2` holonomy is
gauge invariant.  The exhaustive edge-Haar census gives all nine values
exactly `729` times among `6561` assignments.

## Publication instrument

The sharp nondemolition isometry is

```text
V_pub |a>|0>_R = |a>|h(a)>_R.
```

It is affine-chart covariant when source and pointer transform together.  On
the chosen coherent edge-Haar state every outcome has probability `1/9`.
Tracing `R` gives the unique holonomy dephasing channel.  In the reduced
old/new relative-coordinate chart its purity is `1/9`; tracing the new
relative coordinate leaves the old coherent mode at trace distance `8/9`
from its unmeasured state.

This is the required physical backaction of a durable sharp record.  It is not
a projectivity failure.

## Three different operations

| operation | source consequence | meaning |
|---|---|---|
| unread physical publication | holonomy dephasing; old-mode distance `8/9` | a fact was created and remains in the global history |
| D45 joint uncompute | exact coherent-parent recovery | counterfactual removal of the measurement interaction; the fact is erased |
| pointer-local `do(R=0)` | source remains dephased and holonomy remains Haar | a causal intervention on the record only |
| condition on `R=0` | selects `h=0` | boundary/measurement conditioning, TV `8/9` from `do(R=0)` |

The zero Fourier-pointer eraser outcome recovers the coherent source with
probability `1/9`; averaging all eraser outcomes restores the unread dephased
channel.  Coherence recovery is therefore a named conditional branch, not
automatic deletion of a durable fact.

## Process consistency

Summing all closure outcomes returns every prior geometry-cylinder weight.
Every later normalized branching of a retained outcome sums back to that
outcome's weight.  A disjoint durable spectator is unchanged.  Two
edge-disjoint rank-one closures have 81 normalized joint branches, and their
branch projectors commute exactly; exchanging birth order only exchanges the
two newborn/pointer records.

Thus the conditional closure-copy rule defines a causal stochastic process
without selecting a terminal cap.  What is conditional is the rule itself:
bare decorated CSG still supplies no reason that publication must fire at a
cycle closure.  Whole-history boundary semantics remains a different allowed
theory unless an independent principle chooses the generative law.

## Scope

Exact on the minimal four-event rank-one diamond closure over F3^2 and arbitrary edge-disjoint tensor repetitions; analytic channel identities with exhaustive 6561 edge assignments, 6561 vertex-gauge potentials, all 432 affine transformations acting on all nine holonomies (3888 intertwining checks), and 81 two-closure branches. This integrates one genuine stochastic publication instrument with the D45 carrier. It does not derive when publication fires, treat overlapping closure reads without a declared causal order/joint instrument, assemble every existing payload/cap instrument, select the cosmological state or CSG couplings, or establish continuum quantum gravity.

## Premortem

| check | status | note |
|---|---|---|
| 1. Analytical test first | CLEAN | the diamond rank jump and all channel identities are exact; enumeration is a certificate |
| 2. Observable well-defined | CLEAN | the oriented cycle vector has zero boundary and its F3^2 holonomy is gauge invariant |
| 3. Smuggled assumptions | CLEAN | closure-copy is explicitly a conditional new law and the Haar ray remains supplied state data |
| 4. Physical vs artifact | CLEAN | disjoint closure order is removed by the intrinsic newborn/pointer swap |
| 5. Effect size | CLEAN | publication backaction and the intervention discriminator are exactly 8/9 |
| 6. Simplest alternative | CLEAN | ordinary orthogonal-record measurement backaction is the stated source of decoherence |
| 7. Falsifiability | CLEAN | normalization, gauge, covariance, cylinder, spectator, refoliation and intervention identities are explicit falsifiers |

## Machine tests

| test | status |
|---|---:|
| diamond_birth_has_intrinsic_rank_one_cycle_jump | PASS |
| cycle_vector_has_zero_oriented_boundary | PASS |
| holonomy_is_exactly_Haar_on_the_edge_Haar_state | PASS |
| holonomy_is_gauge_invariant | PASS |
| controlled_copy_is_affine_chart_covariant | PASS |
| publication_instrument_is_complete | PASS |
| publication_is_nondemolition | PASS |
| all_nine_publication_branches_have_probability_one_ninth | PASS |
| controlled_copy_dilates_the_unread_dephasing_channel | PASS |
| unread_publication_has_exact_rank_one_purity | PASS |
| forgotten_publication_disturbs_the_parent_by_eight_ninths | PASS |
| joint_uncompute_recovers_the_counterfactual_unmeasured_parent | PASS |
| uncompute_is_not_called_deletion_of_a_durable_fact | PASS |
| conditional_fourier_eraser_recovers_coherence_only_in_a_named_branch | PASS |
| pointer_do_reset_and_boundary_conditioning_differ_by_eight_ninths | PASS |
| repeat_readers_agree_exactly | PASS |
| history_cylinder_probabilities_marginalize_exactly | PASS |
| publication_leaves_prior_geometry_weights_unchanged | PASS |
| publication_is_identity_on_a_disjoint_durable_spectator | PASS |
| two_disjoint_closures_commute_branch_by_branch | PASS |
| two_disjoint_closure_probabilities_normalize | PASS |
| projectivity_is_assigned_to_the_process_not_to_the_postmeasurement_pure_state | PASS |
| publication_trigger_is_kept_conditional | PASS |
| distinguished_final_boundary_is_not_required_by_this_generative_process | PASS |
| whole_history_boundary_semantics_remains_a_distinct_allowed_option | PASS |

Reproduction:

```text
python working/support_rank_one_closure_publication_process_gate.py
```
