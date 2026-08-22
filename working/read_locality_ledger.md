# Read-locality ledger

## Locality classes

The word "local" has been used for several different structures in the
funnel.  This ledger fixes the distinction.

| class | meaning |
|---|---|
| `L0` | Link-local: acts on one Hasse edge and its two endpoint registers. |
| `L1` | Strict event-read-local: depends only on the new event's precursor/read closure and the decorated registers in that closure. |
| `L2` | Closure/Markov-local: may share a fixed conditioned boundary with another event, but is invariant after labels outside its read are marginalized. |
| `G` | Global compatibility object: defined on a union of overlapping cycle charts; not automatically a birth-local operation. |
| `X` | Rejected as a fundamental local event law, or used only as a falsifying control. |

Register-aware Bell comparisons require the same `L1` or `L2` read class.  An
order spectator which shifts a vertex charge, edge label, cycle flux, or
retained support record is not a spectator for that comparison.

## Current dynamical objects

| object | primary file | class | status and allowed use |
|---|---|---:|---|
| Unsigned incidence translation | `incidence_flow_kinematics.py` | `L0` | Exact reachable-sector motion.  Kinematic generator; the naive neutral vertex shift is rejected. |
| Incidence heat kernel | `incidence_flow_heat_kernel.py` | `L0` | Valid diffusion on the incidence image, but its fitted timescale is not selected by conservation alone. |
| Event-conditioned incidence generator | `incidence_overlap_generator.py` | `L1` | Hasse-overlap conditioned classical channel; establishes a light-cone mechanism, not the final quantum law. |
| Fibonacci tube expectation | `cst_fibonacci_diamond.py` | `L1/L2` | Universal conditional expectation onto the retained right algebra; complete-basis path closure passes. |
| Retained-right charge action | `cst_fibonacci_right_coupling.py` | `L1` | Read-local unitary action on the protected right `M2`; exact interacting diamonds pass. |
| Single-diamond trine instrument | `cst_fibonacci_backreaction_instrument.py` | cycle `L1` | Correct one-cycle precursor.  Its two-qubit/product extension is not basis-change stable. |
| Product-trine eta family | `eta_gluing_descent.py` | `X` | Fails strong descent for every interior `eta`; retained only as the control which motivates the collective qutrit. |
| Collective qutrit three-MUB effects | `collective_qutrit_backreaction.py` | cycle `L1` | Current local theta read.  Effects are valid for all `lambda`; `lambda` is not selected. |
| Collective qutrit Lueder update | same | cycle `L1` on one isolated theta | Valid CP realization locally, but not licensed for repeated/global remeasurement. |
| Overlapping-theta `M4` phase frame | `overlapping_theta_global_sewing.py` | `G` | Static/global observable with exact local marginals.  Use its marginalized effects; do not treat its global Lueder channel as two local births. |
| Independent sequential qutrit Lueder maps | same | `X` | Nonzero order defect for every positive `lambda`. |
| Legal second-top pure-newborn `M3 -> M9` effect map | `second_top_growth.py`; `combined_charge_cycle_bell_census.py` | `X` | Its fixed-coordinate marginal passes, but the full charge-matched affine event fibre has rank-seven spectator dependence. The earlier Bell verdict is superseded. |
| Global second-top Lueder refinement | `cycle_memory_bell_causality.py` | `G/X` | Effects pass, but the update remeasures/disturbs the spectator.  Cannot be transparent while retaining non-scalar joint spectator labels. |
| Purified neutral newborn map | `combined_charge_cycle_bell_census.py` | `L2` | Maximally entangle newborn and retained shield; the affine-fibre effect is `I3/9` with residual `4.16e-17`. |
| Read-local retained-record cycle instrument | `read_local_retained_record_instrument.py` | `L1/L2` | Acts on the legitimate read qutrit only, carries archive memory as an exact bimodule factor, and retains an orthogonal outcome record. |
| Higher parallel-top rectangular maps | `third_top_functorial_memory.py`; `functorial_memory_induction.py` | `L2` | Functorial ancestry maps.  Marginalize newborn/unread holonomies before forming an event operation. |
| Reset-instrument feasibility control | `mixed_diamond_general_cp_control.py` | `X` | Shows unrestricted CP existence is too weak because a covariant reset can erase memory. |
| Spectator mixed-diamond Lueder channel | `spectator_mixed_diamond.py` | `X` | Complete-channel square fails for every positive `lambda`; this is now explained as ancestral remeasurement. |
| Newborn retained-record Stinespring factor | `coherent_weyl_interchanger.py` | `L1` | Passing non-erasing birth architecture: add only the newborn factor and coherently carry old factors. |
| Controlled-clock/bicharacter interchanger | same | support `L2` | Passing interacting connection on fixed support reads; three discrete cohomology classes remain. |

## Static coherence data, not growth instruments

These objects constrain how read-local maps sew but should not be confused with
probability effects or state updates.

| object | primary file | support |
|---|---|---|
| Support Weyl crossing | `support_weyl_yang_baxter.py` | Intersection of two partial causal supports. |
| Associator / 3-cocycle | `support_associator_pentagon.py` | Triple support overlap; a growth-order coherence datum. |
| Twisted qutrit sector and center | `support_twisted_qutrit_sector.py`; `support_twisted_center.py` | Global categorical completion of the support algebra. |
| Full-top center label | `full_top_central_label_gate.py` | Superselection/extension data invisible to present CST effects. |

There are three different holonomies in play and they must remain separate:

1. Hasse-cycle holonomy of the `Z3` edge decoration, which is an event read;
2. growth-order connection holonomy/interchangers, which compare legal birth
   histories;
3. the categorical associator class on triple support overlaps.

Coherence among (2) and (3) does not automatically impose flatness on (1).

## Consequence of the Bell gate

The adopted rule is now:

> A birth may use the effect obtained by restricting the global cycle algebra
> to its register-aware read closure.  Labels outside that read are marginalized
> before the birth instrument is chosen, and unread ancestral factors are
> transported coherently rather than remeasured.

Under strict locality this statement applies to edge-disjoint read closures.
Under the stronger Markov version it also applies to closures sharing a fixed,
conditioned boundary.  The two axioms remain explicitly distinct.
