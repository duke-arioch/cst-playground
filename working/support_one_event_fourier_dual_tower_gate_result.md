# One-event Fourier-dual natural tower

## Verdict

**THE FOURIER BRIDGE EXTENDS EXACTLY THROUGH THE CERTIFIED ONE-EVENT TOWER.
DUAL-DIAGONAL OMEGA FORCES HAAR NEWBORN BORN PROBABILITIES ON THIS SUPPORT,
BUT NOT A UNIQUE NEWBORN QUANTUM STATE.**

For `E_m=A_m`, the dual register is not another copy of the same finite-field
module.  It is the character quotient

```text
E_m^* = F3^m / <(1,...,1)>.
```

The actual anchor append `J_a(x,t)` forces, by character pullback,

```text
J_a^*([y]) = ([y_old], y_new-y_anchor).
```

Every finite check through `m=6` satisfies the exact identity

```text
<y,J_a(x,t)> = <u,x> + s t  mod 3.
```

| transition | source labels | target labels | pairing failures | chart failures | skew-dual failures |
|---|---:|---:|---:|---:|---:|
| `m3_to_m4` | 9 | 27 | 0 | 0 | 0 |
| `m4_to_m5` | 27 | 81 | 0 | 0 | 0 |
| `m5_to_m6` | 81 | 243 | 0 | 0 | 0 |

The dual chart is therefore derived rather than chosen.  Its interchangers
preserve the pairing and satisfy the strict cocycle, while the pulled primal
and dual symmetry actions are contragredient and genuinely skew.

## Refoliation and state restriction

All six orders of the named births `x,y,z` give the same decomposition

```text
E6^* -> E3^* x F3^* x F3^* x F3^*,
```

and the endpoint pairing factorizes with zero failures on all `243 x 243`
primal/dual endpoint labels.  Hence the Fourier naturality square closes for
the complete finite segment, not only for `E3` and an abstract `A4`.

For an arbitrary nonuniform correlated diagonal distribution on the dual
`E4^*` labels, Fourier naturality turns dual marginalization into the exact
primal partial trace.  The newborn reduced density matrix remembers the dual
character marginal through its coherence/eigenvalues, but its provenance
label diagonal is always

```text
(1/3,1/3,1/3).
```

There are three mutually orthogonal pure Fourier newborn rays with this same
Haar diagonal, and the maximally mixed qutrit has it as well.  Thus the gate
selects probabilities only.  It does not select purity, phase, correlations,
or one amplitude ray.

The remaining price is explicit: `Omega` must be diagonal in the dual
character/holonomy reads and evaluation must use the counting-Hilbert Fourier
pairing.  Arbitrary precursors and the all-causet coherent state are still
open.

## Gates

| test | status |
|---|---|
| input_one_event_amplitude_and_Fourier_bridge_certificates_pass | PASS |
| E_m_character_duals_have_the_required_3_to_243_label_dimensions | PASS |
| every_primal_and_forced_dual_anchor_chart_is_bijective | PASS |
| character_pullback_forces_exact_pairing_factorization | PASS |
| dual_chart_interchangers_are_pairing_preserving_and_cocycle_coherent | PASS |
| skew_primal_and_dual_symmetry_actions_are_contragredient | PASS |
| Fourier_transforms_are_unitary_through_E6 | PASS |
| all_six_dual_birth_orders_give_one_E3dual_times_three_character_endpoint | PASS |
| the_three_birth_endpoint_pairing_factorizes_exactly | PASS |
| Fourier_naturality_turns_dual_marginalization_into_primal_partial_trace | PASS |
| every_dual_diagonal_newborn_state_has_Haar_provenance_Born_probabilities | PASS |
| Haar_probabilities_do_not_select_purity_or_one_amplitude_ray | PASS |
| selection_is_finite_support_and_conditional_on_dual_diagonal_Omega_and_counting_evaluation | PASS |
