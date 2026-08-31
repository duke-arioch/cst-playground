# Three-filling stack descent and triangle-phase gate

## Verdict

**THE COMMON QUTRIT GLUES, BUT A GLOBAL EVALUATION FLATTENS ITS TRIANGLE PHASE.**

The three pairwise stack comparisons descend to one global F3 coordinate and one common qutrit carrier. Pairwise CP positivity alone permits a gauge-invariant loop phase, but a single global evaluation state forces the triangle holonomy to be trivial. Therefore the present laws derive flat filling descent; a nonzero Bargmann phase would be additional Cech-2/boundary-state data.

## The three controls

All three fillings have seven events, ten Hasse edges, four future caps, the
complete shadow nerve, boundary-incidence rank four, and `H1(F3)=F3^4`. They
are pairwise nonisomorphic, including the two `4-3-3` cases: one has distinct
triple supports and the other has a duplicated triple support.

| filling | Aut | boundary-invisible Aut | invariant Hilbert dim | crossed-product center dim |
|---|---:|---:|---:|---:|
| 433-distinct filling | 4 | 1 | 81 | 81 |
| 442 filling | 8 | 2 | 42 | 45 |
| 433-duplicate filling | 12 | 2 | 45 | 54 |

## Descent before phase

| pair | intertwiner nullity | max rank | unique projective rank one | target projective covectors |
|---|---:|---:|---:|---:|
| 433-distinct filling <-> 442 filling | 1 | 1 | yes | 1 |
| 442 filling <-> 433-duplicate filling | 1 | 1 | yes | 1 |
| 433-distinct filling <-> 433-duplicate filling | 4 | 2 | no | - |

The deliberately stronger hypothesis—unique rank one on every edge—evaluates
to `False`.  It fails because the direct comparison between the
two `4-3-3` fillings has additional rank-two natural maps.  That does not by
itself defeat descent: the two unique legs through `4-4-2` select the same
projective covector on that middle filling, and the richer direct comparison
contains `9`
projective maps inducing the selected quotient.

Anchored projective agreement: `{'442 filling': True, '433-distinct filling <-> 433-duplicate filling direct support': True}`. Global
coordinate exists: `True`. Shared boundary character:
`True` across `4` repeated
boundary actions.

## Triangle phase

After descent, branch rephasings change individual edge phases but preserve

```text
Theta = theta_AB + theta_BC + theta_CA  (mod 2 pi).
```

Every individual two-filling comparison remains positive and complete for an
arbitrary edge phase. Yet a **single** global filling-state vector has edge
phases of the form `theta_ij=phi_j-phi_i`, so its loop is necessarily flat.

| case | loop phase | residual for one global branch state |
|---|---:|---:|
| flat | 0.000000 | 0.000000 |
| nontrivial_loop | 2.094395 | 1.732051 |

Thus pairwise CP consistency is weaker than coherent three-chart descent. The
current stack laws select the flat case. A nonzero Bargmann loop would not be
newly derived dynamics; it would be an independent Cech-2 interchanger (or a
discrete gerbe/boundary-state choice). Positive filling weights remain free
state data just as in C11.

## Consequence for the programme

The third filling strengthens rather than overturns the preceding result. The
common physical read is not an accident of one pair if the global descent gate
passes. At the same time, adding a third branch does **not** manufacture a
law-selected quantum phase. The derived structure is a flat comparison
functor plus a free positive evaluation state. Nontrivial filling holonomy
requires named higher-coherence input and must not be advertised as emergent
from incidence conservation alone.

## Gates

| test | status |
|---|---|
| input_two_filling_stack_gate_passes | PASS |
| three_fillings_are_pairwise_nonisomorphic_at_one_plain_shadow_skeleton | PASS |
| strong_every_edge_unique_rank_one_hypothesis_is_rejected | PASS |
| two_unique_legs_through_442_select_one_projective_coordinate | PASS |
| richer_direct_433_comparison_contains_the_selected_quotient_map | PASS |
| the_three_pairwise_comparisons_admit_one_global_coordinate | PASS |
| the_global_coordinate_has_one_shared_boundary_character | PASS |
| all_three_global_qutrit_maps_are_exact_coisometries | PASS |
| a_flat_triangle_is_realizable_by_one_global_branch_state | PASS |
| pairwise_positive_comparisons_allow_a_nonzero_loop_phase | PASS |
| a_nonzero_loop_phase_obstructs_one_global_evaluation_state | PASS |
| current_stack_laws_select_no_nontrivial_Bargmann_phase | PASS |
| nonzero_triangle_phase_is_priced_as_additional_Cech2_evaluation_data | PASS |

## Premortem ledger

| check | status | note |
|---|---|---|
| Analytical first | CLEAN | Exact finite-field and cocycle calculations. |
| Observable | CLEAN | Phase tested only after common-coordinate descent. |
| Smuggled assumption | CLEAN | Third filling is a control, not a selected law. |
| Artifact | CLEAN | Full symmetry and label exhaustion. |
| Effect size | CLEAN | Exact ranks and order-one loop obstruction. |
| Alternative | CLEAN | Pairwise incompatibility had priority. |
| Falsifier | CLEAN | Coordinate disagreement or nonflat global state. |

Reproduction:

```text
python working/support_three_filling_stack_triangle_gate.py
```
