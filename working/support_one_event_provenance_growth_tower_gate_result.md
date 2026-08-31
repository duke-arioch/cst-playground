# One-event provenance-resolved growth tower

## Verdict

**THE `3 -> 4 -> 5 -> 6` CHAIN EXISTS AS A BRANCH-COMPLETE PSEUDONATURAL
HILBERT TOWER, NOT AS A STRICTLY FACTORIZED NEWBORN LAW.**

Each step adds one maximal cap above the same three-interior precursor, adds
exactly three immutable Hasse edges, and increases the full cycle rank by two.
The comparison state `E_m=A_m` gains one `F3` degree per birth:

| transition | source labels | target labels | symmetric tensor split | skew-action cases |
|---|---:|---:|---:|---:|
| m3_to_m4 | 9 | 27 | False | 72 |
| m4_to_m5 | 27 | 81 | True | 972 |
| m5_to_m6 | 81 | 243 | True | 15552 |

At the resonant first step, the fixed-point character required of an
independent three-state newborn factor is

```text
identity/transposition/three-cycle = (3,3,1).
```

This is not a character of any three-dimensional `S3` representation.  Thus
`H(E4)` is not `S3`-equivariantly `H(E3) tensor C^3` with an independent
newborn action.  The later nonresonant steps do admit symmetric splits.

## Pseudonatural repair

For any temporary anchor chart,

```text
J_a(x,t)=(x with x_a -> x_a-t, new coordinate t)
```

is a bijection `E_m x F3 -> E_(m+1)` and hence a branch-complete Hilbert
unitary.  Pulling isotropy through `J_a` gives an exact nonfactorizing skew
action.  Every change of anchor has an exact interchanger, and the
interchangers satisfy the strict cocycle, so no anchor is selected as a
physical event.

Using one coherent chart policy, all six orders of the three spacelike births
give exactly the same named final `E6` state for all `243`
old-state/newborn-branch inputs. Reverse deletion recovers the old state and
all named branch trits exactly; disjoint spectators are untouched. The
endpoint map is a bijection and therefore a Hilbert unitary.

## Interpretation

The public quotient is available at `m=3`, disappears as a full-isotropy read
at `m=4,5`, and reappears as `W6` after reconvergence.  `E4` and `E5` carry the
necessary provenance through the middle.  This realizes one-event sequential
growth and refoliation covariance, but only pseudonaturally: a coherent chart/
provenance policy is bridge data, and no growth amplitudes have been derived.

## Gates

| test | status |
|---|---|
| input_minimality_and_coarse_composition_gates_pass | PASS |
| each_step_is_a_legal_single_maximal_event_causet_append | PASS |
| E_m_exists_branch_completely_through_every_intermediate_stage | PASS |
| resonant_m3_to_m4_rejects_an_independent_factorized_newborn_trit | PASS |
| nonresonant_m4_and_m5_steps_admit_symmetric_factorized_splits | PASS |
| anchor_charts_are_pseudonatural_not_physical_anchor_choices | PASS |
| skew_isotropy_action_is_exact_at_every_one_event_step | PASS |
| all_six_spacelike_birth_orders_give_one_final_E6_state | PASS |
| branch_complete_endpoint_map_is_a_Hilbert_unitary | PASS |
| reverse_deletion_and_register_locality_are_exact | PASS |
| public_read_is_delayed_across_the_two_nonsymmetric_stages | PASS |
| construction_is_conditional_on_a_coherent_chart_policy_not_a_selected_growth_amplitude | PASS |
