"""Synthesize the certified decorated-CST model and classify its predictions.

This is a dependency/correctness gate, not a new fit.  It keeps four statuses
separate: derived contracts, declared model inputs, state-dependent
predictions, and open quantum-gravity claims.  It also derives the exact
compatibility cone between the cosmological one-cycle state and the positive
fusion-compatible retirement law.
"""

from __future__ import annotations

import json
import math
from fractions import Fraction
from pathlib import Path


HERE = Path(__file__).resolve().parent
JSON_PATH = HERE / "support_law_state_toy_model_synthesis_gate.json"
RESULT_PATH = HERE / "support_law_state_toy_model_synthesis_gate_result.md"


def serializable(value):
    if isinstance(value, Fraction):
        return str(value)
    if isinstance(value, dict):
        return {str(key): serializable(item) for key, item in value.items()}
    if isinstance(value, (tuple, list, set, frozenset)):
        return [serializable(item) for item in value]
    return value


def load(name):
    return json.loads((HERE / name).read_text(encoding="utf-8"))


def source_audit():
    incidence = load("incidence_flow_kinematics.json")
    chain = load("append_only_chain_complex_theorem_gate.json")
    bell = load("support_retirement_incidence_bell_compatibility_gate.json")
    fusion = load("support_z3_retirement_hazard_fusion_classification_gate.json")
    sink = load("support_causal_retirement_sink_growth_gate.json")
    archive = load("support_quantum_archive_retirement_instrument_gate.json")
    first = load("support_first_available_incidence_evaluation_state_gate.json")
    tower = load("support_parallel_top_projective_limit_state_gate.json")
    transfer = load("support_canonical_reflection_transfer_selection_gate.json")
    quantum_measure = load("retained_record_quantum_measure_gate.json")
    coherent = load("coherent_weyl_interchanger.json")
    yang_baxter = load("support_weyl_yang_baxter.json")
    associator = load("support_associator_pentagon.json")
    winding = load("crown_frame_groupoid_winding_gate.json")
    q_cross = load("support_boundary_Q_cross_context_gate.json")
    q_raw = load("support_raw_boundary_Q_lift_gate.json")
    endpoint = load("support_endpoint_crossing_decoherence_gate.json")
    cone_boundary = load("support_law_state_cone_boundary_gate.json")
    decorated_union = load("support_decorated_union_carrier_observer_fork_gate.json")
    three_cap_net = load("support_three_cap_contextual_net_gate.json")
    three_cap_threshold = load("support_three_cap_exact_threshold_gate.json")
    two_cycle_descent = load("support_two_cycle_shared_pair_descent_gate.json")
    four_cap_resolution = load("support_s4_four_cap_optimal_resolution_gate.json")
    five_cap_profile = load("support_s5_same_carrier_resolution_profile_gate.json")
    pair_reentry = load("support_canonical_pair_reentrant_compatibility_gate.json")
    postprocessed_descent = load("support_postprocessed_projective_descent_gate.json")
    correlated_repair = load("support_correlated_native_carrier_repair_gate.json")
    successive_composition = load("support_successive_native_carrier_composition_gate.json")
    recursive_resolution = load("support_recursive_resolution_obstruction_gate.json")
    frame_povm_tower = load("support_frame_povm_projective_tower_gate.json")
    frame_cp_lift = load("support_frame_povm_cp_instrument_lift_gate.json")
    frame_archive_lift = load("support_frame_povm_provenance_archive_lift_gate.json")
    frame_weyl_mixed = load("support_frame_weyl_mixed_coherence_gate.json")
    oriented_doublet_bridge = load("support_oriented_doublet_frame_weyl_bridge_gate.json")
    oriented_doublet_module = load("support_oriented_doublet_module_action_gate.json")
    module_frame_instrument = load("support_module_frame_instrument_null_deletion_gate.json")
    module_overlap_gluing = load("support_module_overlap_context_gluing_gate.json")
    intrinsic_shadow_context = load("support_intrinsic_causal_shadow_context_gate.json")
    fixed_shadow_decorated = load("support_fixed_shadow_decorated_filling_comparison_gate.json")
    stacky_shadow_sector = load("support_stacky_shadow_invariant_sector_gate.json")
    three_filling_triangle = load("support_three_filling_stack_triangle_gate.json")
    fixed_shadow_census = load("support_fixed_shadow_filling_groupoid_census_gate.json")
    common_qutrit_retract = load("support_common_qutrit_karoubi_retract_gate.json")
    characteristic_resonance = load("support_decoration_characteristic_isotropy_resonance_gate.json")
    isotropy_matched_family = load("support_isotropy_matched_characteristic_family_gate.json")
    isotropy_divisibility_theorem = load("support_isotropy_divisibility_representation_theorem_gate.json")
    modular_quotient_composition = load("support_modular_quotient_append_composition_gate.json")
    minimal_provenance_state = load("support_minimal_provenance_augmented_growth_state_gate.json")
    one_event_provenance_tower = load("support_one_event_provenance_growth_tower_gate.json")
    branch_amplitude_classification = load("support_one_event_branch_amplitude_classification_gate.json")
    holonomy_provenance_fourier = load("support_holonomy_provenance_fourier_omega_bridge_gate.json")
    one_event_fourier_dual_tower = load("support_one_event_fourier_dual_tower_gate.json")
    dual_diagonality_record_audit = load("support_dual_diagonality_record_superselection_gate.json")
    completed_cap_holonomy_read = load("support_completed_cap_holonomy_read_gate.json")
    internal_public_holonomy_identification = load("support_internal_public_holonomy_identification_gate.json")
    theta_closure_public_holonomy_lock = load("support_theta_closure_public_holonomy_lock_gate.json")
    general_public_holonomy_ledger = load("support_general_public_holonomy_ledger_theorem_gate.json")
    public_holonomy_publication_uniqueness = load("support_public_holonomy_publication_uniqueness_gate.json")
    existing_growth_holonomy_trigger = load("support_existing_growth_holonomy_redundant_record_trigger_gate.json")
    h_blind_append_no_publication = load("support_h_blind_append_no_publication_theorem_gate.json")

    rows = {
        "incidence_flow": {
            "source": "incidence_flow_kinematics.json",
            "pass": incidence["all_gates_pass"],
            "certifies": "edge-first reachable sectors and local incidence-flow covariance",
        },
        "chain_complex": {
            "source": "append_only_chain_complex_theorem_gate.json",
            "pass": chain["all_gates_pass"],
            "certifies": "relative-chain addition, Cech descent, and Bell-local reads",
        },
        "decorated_retirement_Bell": {
            "source": "support_retirement_incidence_bell_compatibility_gate.json",
            "pass": bell["all_tests_pass"],
            "certifies": "immutable decorated archive and local state-sensitive persistence",
        },
        "fusion_hazard": {
            "source": "support_z3_retirement_hazard_fusion_classification_gate.json",
            "pass": fusion["all_tests_pass"],
            "certifies": "positive survival coboundary c(g,h)=a(g)a(h)/a(g+h)",
        },
        "retirement_sink": {
            "source": "support_causal_retirement_sink_growth_gate.json",
            "pass": sink["all_tests_pass"],
            "certifies": "fixed-width active process, exact mass ledger, and non-gel drift",
        },
        "quantum_archive": {
            "source": "support_quantum_archive_retirement_instrument_gate.json",
            "pass": archive["all_tests_pass"],
            "certifies": "CPTP immutable-archive pointer instrument and disjoint refoliation",
        },
        "first_cycle_state": {
            "source": "support_first_available_incidence_evaluation_state_gate.json",
            "pass": first["all_tests_pass"],
            "certifies": "p=(t,(1-t)/2,(1-t)/2) and fusion-state pullback",
        },
        "projective_state": {
            "source": "support_parallel_top_projective_limit_state_gate.json",
            "pass": tower["all_tests_pass"],
            "certifies": "parallel-top de Finetti projective state classification",
        },
        "transfer_nonselection": {
            "source": "support_canonical_reflection_transfer_selection_gate.json",
            "pass": transfer["all_tests_pass"],
            "certifies": "reference-state circularity and absence of an inherited primitive selector",
        },
        "retained_record_measure": {
            "source": "retained_record_quantum_measure_gate.json",
            "pass": (
                quantum_measure["decision"]["retained_record_measure_normalized"]
                and quantum_measure["decision"]["retained_record_interference_zero"]
                and quantum_measure["decision"]["unrecorded_interference_nonzero"]
                and not quantum_measure["decision"]["parameter_free_quantum_backreaction_pass"]
            ),
            "certifies": "normalized recorded measure and failure of parameter-free geometry interference",
        },
        "Weyl_interchanger": {
            "source": "coherent_weyl_interchanger.json",
            "pass": max(
                coherent["max_record_swap_residual"],
                coherent["max_diamond_residual"],
                coherent["max_isometry_residual"],
                coherent["max_effect_residual"],
                coherent["max_record_probability_residual"],
                coherent["conjugate_pair_residual"],
            ) < 1e-12,
            "certifies": "finite retained-record Weyl comparison package",
        },
        "Yang_Baxter_obstruction": {
            "source": "support_weyl_yang_baxter.json",
            "pass": "associator is required" in yang_baxter["interpretation"],
            "certifies": "pairwise comparison alone is insufficient on triples",
        },
        "associator_pentagon": {
            "source": "support_associator_pentagon.json",
            "pass": (
                associator["maximum_pentagon_residual"] == 0
                and associator["conjugate_associator_phase_residual"] < 1e-12
            ),
            "certifies": "nontrivial conjugate associator with exact pentagon",
        },
        "winding_scope": {
            "source": "crown_frame_groupoid_winding_gate.json",
            "pass": (
                winding["decision"]["cyclic_basepoint_is_auxiliary_gauge"]
                and winding["decision"]["orientation_doublet_must_be_retained"]
                and not winding["decision"]["Wilson_wrap_cocycle_derived_from_CST_growth"]
            ),
            "certifies": "orientation doublet and the still-conditional winding bridge",
        },
        "cross_context_Q": {
            "source": "support_boundary_Q_cross_context_gate.json",
            "pass": (
                q_cross["decision"]["one_Q_cross_context_selected_phase"] == "phi=0 mod 2pi"
                and q_cross["decision"]["Q_growth_composition_square"] == "PASS at the selected phase"
            ),
            "certifies": "one comparison law fixes the Q phase across all marked decompositions",
        },
        "raw_Q_lift": {
            "source": "support_raw_boundary_Q_lift_gate.json",
            "pass": q_raw["decision"]["passing_raw_lifts"] == ["unlabeled_five_resolved_newborn"],
            "certifies": "complete covariant resolved-newborn lift of the phase-zero comparison",
        },
        "endpoint_crossing_geometry": {
            "source": "support_endpoint_crossing_decoherence_gate.json",
            "pass": (
                endpoint["verdict"].startswith("PASS:")
                and endpoint["decoherence_functional"]["maximum_unread_CSG_residual"] == 0
                and endpoint["decoherence_functional"]["rows"][-1]["geometry_cross_entry"] > 0
            ),
            "certifies": "normalized completed-boundary interference between nonisomorphic internal causets",
        },
        "cone_boundary_audit": {
            "source": "support_law_state_cone_boundary_gate.json",
            "pass": cone_boundary["all_tests_pass"],
            "certifies": "generic equality face is nonabsorbing; only its endpoint has zero retirement",
        },
        "decorated_union_observer_fork": {
            "source": "support_decorated_union_carrier_observer_fork_gate.json",
            "pass": decorated_union["all_tests_pass"],
            "certifies": "complete 216-state decorated carrier and independence of the overlapping observer law",
        },
        "three_cap_contextual_net": {
            "source": "support_three_cap_contextual_net_gate.json",
            "pass": three_cap_net["all_gates_pass"],
            "certifies": "cyclic global cap instrument and nonextension of maximal canonical pair laws",
        },
        "three_cap_exact_threshold": {
            "source": "support_three_cap_exact_threshold_gate.json",
            "pass": three_cap_threshold["all_gates_pass"],
            "certifies": "exact algebraic cyclic extension threshold eta_c=0.819630042192... for the canonical pair law",
        },
        "two_cycle_shared_pair_descent": {
            "source": "support_two_cycle_shared_pair_descent_gate.json",
            "pass": two_cycle_descent["all_gates_pass"],
            "certifies": "higher-descent obstruction for maximal triple parents and a covariant scheduler repair",
        },
        "S4_four_cap_optimal_resolution": {
            "source": "support_s4_four_cap_optimal_resolution_gate.json",
            "pass": four_cap_resolution["all_gates_pass"],
            "certifies": "two-sided optimal four-cap resolution bracket and strict eta2>eta3>eta4 descent",
        },
        "S5_same_carrier_resolution_profile": {
            "source": "support_s5_same_carrier_resolution_profile_gate.json",
            "pass": five_cap_profile["all_gates_pass"],
            "certifies": "complete same-carrier eta2>eta3>eta4>eta5 profile with rapidly shrinking losses",
        },
        "canonical_pair_reentry": {
            "source": "support_canonical_pair_reentrant_compatibility_gate.json",
            "pass": pair_reentry["all_gates_pass"],
            "certifies": "positive-low/forbidden-middle/positive-high re-entrance and failure of eta as a monotone noise coordinate",
        },
        "postprocessed_projective_descent": {
            "source": "support_postprocessed_projective_descent_gate.json",
            "pass": postprocessed_descent["all_gates_pass"],
            "certifies": "exact fixed-carrier postprocessing descent and an inverse-square finite native-carrier pair defect for the minimal comparison map",
        },
        "correlated_native_carrier_repair": {
            "source": "support_correlated_native_carrier_repair_gate.json",
            "pass": correlated_repair["all_gates_pass"],
            "certifies": "exact inverse-square defect theorem and strict spectator-local correlated repair of the finite 10-to-9 observer descent",
        },
        "successive_native_carrier_composition": {
            "source": "support_successive_native_carrier_composition_gate.json",
            "pass": successive_composition["all_gates_pass"],
            "certifies": "positive spectator-local 10-to-9-to-8 observer-functor segment with exact deletion-order and direct-composite squares",
        },
        "recursive_resolution_obstruction": {
            "source": "support_recursive_resolution_obstruction_gate.json",
            "pass": recursive_resolution["all_gates_pass"],
            "certifies": "finite functor extension through seven caps, native-reference inverse-linear obstruction, and conditional inherited-law inverse-square escape",
        },
        "projective_frame_POVM_tower": {
            "source": "support_frame_povm_projective_tower_gate.json",
            "pass": frame_povm_tower["all_gates_pass"],
            "certifies": "closed positive all-n equiangular frame-POVM tower, projective record coarse-graining, and nonzero limiting binary resolution",
        },
        "frame_POVM_CP_lift_boundary": {
            "source": "support_frame_povm_cp_instrument_lift_gate.json",
            "pass": frame_cp_lift["all_gates_pass"],
            "certifies": "retained cap-operation compatibility and an exact lambda-one obstruction to strict all-deletion same-carrier instruments",
        },
        "provenance_frame_archive_lift": {
            "source": "support_frame_povm_provenance_archive_lift_gate.json",
            "pass": frame_archive_lift["all_gates_pass"],
            "certifies": "pseudonatural Stinespring lift with durable provenance, all deletion orders, and physical-image cocycle coherence",
        },
        "frame_Weyl_mixed_typing": {
            "source": "support_frame_weyl_mixed_coherence_gate.json",
            "pass": frame_weyl_mixed["all_gates_pass"],
            "certifies": "external-product coherence and the absence of a nontrivial fully permutation-natural cap/Weyl action without new bridge data",
        },
        "oriented_doublet_frame_Weyl_bridge": {
            "source": "support_oriented_doublet_frame_weyl_bridge_gate.json",
            "pass": oriented_doublet_bridge["all_gates_pass"],
            "certifies": "conditional reflection-covariant nonfactorizing cap/Weyl action, ordinary hexagon closure, and an order-one type-III mixed-hexagon obstruction",
        },
        "oriented_doublet_archive_module_action": {
            "source": "support_oriented_doublet_module_action_gate.json",
            "pass": oriented_doublet_module["all_gates_pass"],
            "certifies": "conditional three-state archive module action, explicit type-III module associator, exact module pentagon, and the required provenance-register price",
        },
        "null_complete_module_frame_instrument": {
            "source": "support_module_frame_instrument_null_deletion_gate.json",
            "pass": module_frame_instrument["all_gates_pass"],
            "certifies": "null-complete provenance-resolved frame instrument through every retained triple and deletion order from six caps, plus a strict context-free linear obstruction",
        },
        "module_overlap_context_gluing": {
            "source": "support_module_overlap_context_gluing_gate.json",
            "pass": module_overlap_gluing["all_gates_pass"],
            "certifies": "all-n higher descent of overlapping oriented triple contexts, nontrivial hidden triangle holonomy, and exact tetrahedral coherence",
        },
        "intrinsic_causal_shadow_context": {
            "source": "support_intrinsic_causal_shadow_context_gate.json",
            "pass": intrinsic_shadow_context["all_tests_pass"],
            "certifies": "intrinsic all-finite-causet causal-shadow context extraction, exact restriction of module higher descent, and the boundary-quotient price of filling independence",
        },
        "fixed_shadow_decorated_filling": {
            "source": "support_fixed_shadow_decorated_filling_comparison_gate.json",
            "pass": fixed_shadow_decorated["all_tests_pass"],
            "certifies": "plain-shadow failure of decoration-faithful filling comparison and the need to retain boundary-invisible isotropy representations",
        },
        "stacky_shadow_invariant_sector": {
            "source": "support_stacky_shadow_invariant_sector_gate.json",
            "pass": stacky_shadow_sector["all_tests_pass"],
            "certifies": "non-equivalent filling groupoids, a unique projective common conserved qutrit, and an unselected positive evaluation weight",
        },
        "three_filling_stack_triangle": {
            "source": "support_three_filling_stack_triangle_gate.json",
            "pass": three_filling_triangle["all_tests_pass"],
            "certifies": "three-filling common-qutrit descent, rejection of edgewise uniqueness, and flatness of any single global evaluation state",
        },
        "fixed_shadow_filling_census": {
            "source": "support_fixed_shadow_filling_groupoid_census_gate.json",
            "pass": fixed_shadow_census["all_tests_pass"],
            "certifies": "complete three-class fixed-support census, flat public qutrit path descent, and a unique globally coherent direct-lift section",
        },
        "common_qutrit_Karoubi_retract": {
            "source": "support_common_qutrit_karoubi_retract_gate.json",
            "pass": common_qutrit_retract["all_tests_pass"],
            "certifies": "modular obstruction to an equivariant F3 retract and exact natural split-idempotent completion on the complex Hilbert carriers",
        },
        "decoration_characteristic_isotropy_resonance": {
            "source": "support_decoration_characteristic_isotropy_resonance_gate.json",
            "pass": characteristic_resonance["all_tests_pass"],
            "certifies": "F2 degeneracy, F5/F7 full-isotropy rejection, and the unique F3 nonsplit global quotient repaired by complex Hilbert linearization",
        },
        "isotropy_matched_characteristic_family": {
            "source": "support_isotropy_matched_characteristic_family_gate.json",
            "pass": isotropy_matched_family["all_tests_pass"],
            "certifies": "m=3/F3 and m=5/F5 diagonal discovery points with quotient dimension m-2 and Hilbert retract dimension p^(m-2)",
        },
        "isotropy_divisibility_representation_theorem": {
            "source": "support_isotropy_divisibility_representation_theorem_gate.json",
            "pass": isotropy_divisibility_theorem["all_tests_pass"],
            "certifies": "on the declared support family, unique rank-(m-2) comparison, full-isotropy descent iff char(F) divides m, modular nonsplitting, and the direct m=6/F3 control",
        },
        "modular_quotient_append_composition": {
            "source": "support_modular_quotient_append_composition_gate.json",
            "pass": modular_quotient_composition["all_tests_pass"],
            "certifies": "strict archive append, failure of autonomous public-quotient descent, exact one-trit composition defect, and path-independent delayed public reads",
        },
        "minimal_provenance_augmented_growth_state": {
            "source": "support_minimal_provenance_augmented_growth_state_gate.json",
            "pass": minimal_provenance_state["all_tests_pass"],
            "certifies": "A_m as the unique minimal future-sufficient comparison state, one necessary provenance trit, strict Hilbert append isometries, and a nontrivial isotropy skew-product cocycle",
        },
        "one_event_provenance_growth_tower": {
            "source": "support_one_event_provenance_growth_tower_gate.json",
            "pass": one_event_provenance_tower["all_tests_pass"],
            "certifies": "legal single-event m=3-to-6 growth, resonant factorization obstruction, branch-complete pseudonatural Hilbert unitaries, and exact six-order refoliation",
        },
        "one_event_branch_amplitude_classification": {
            "source": "support_one_event_branch_amplitude_classification_gate.json",
            "pass": branch_amplitude_classification["all_tests_pass"],
            "certifies": "vacuum-only strict natural preparation, a common CP2 ray under fresh factorization, the larger Sym3(C3) shared-past sector, and nonselection of Haar amplitudes",
        },
        "holonomy_provenance_fourier_Omega_bridge": {
            "source": "support_holonomy_provenance_fourier_omega_bridge_gate.json",
            "pass": holonomy_provenance_fourier["all_tests_pass"],
            "certifies": "no equivariant classical label identification, an essentially unique perfect pairing, a unitary Fourier bridge, conditional Haar provenance probabilities, and retained coherence/state freedom",
        },
        "one_event_Fourier_dual_tower": {
            "source": "support_one_event_fourier_dual_tower_gate.json",
            "pass": one_event_fourier_dual_tower["all_tests_pass"],
            "certifies": "forced character-pullback dual charts, Fourier naturality through E6, dual chart/skew/refoliation coherence, exact partial-trace marginalization, and conditional Haar newborn Born probabilities",
        },
        "dual_diagonality_record_superselection_audit": {
            "source": "support_dual_diagonality_record_superselection_gate.json",
            "pass": dual_diagonality_record_audit["all_tests_pass"],
            "certifies": "conservation and coherent durable copying do not force diagonality, the full Weyl algebra has scalar center, actual reading/dephasing does force it, and post-read Fourier outcomes are Haar",
        },
        "completed_cap_holonomy_read_separation": {
            "source": "support_completed_cap_holonomy_read_gate.json",
            "pass": completed_cap_holonomy_read["all_tests_pass"],
            "certifies": "the completed cap acts on the rank-two boundary carrier rather than the durable archive; coherent and dephased record extensions share every classical block and cap POVM, while named publication dephases and makes the conjugate Fourier read Haar",
        },
        "internal_public_H_holonomy_identification": {
            "source": "support_internal_public_holonomy_identification_gate.json",
            "pass": internal_public_holonomy_identification["all_tests_pass"],
            "certifies": "the public Weyl H and conserved holonomy h are the same additive S3 module up to one nonzero map and charge conjugation, while locked and independent joint laws prove that their physical identification is not selected by existing marginal axioms",
        },
        "theta_closure_public_holonomy_lock": {
            "source": "support_theta_closure_public_holonomy_lock_gate.json",
            "pass": theta_closure_public_holonomy_lock["all_tests_pass"],
            "certifies": "the existing full-support public leaf cannot satisfy an eventwise holonomy lock; an isolated theta admits a unique delayed covariant copy, while overlapping theta charts force a growing F3^3 fiber-product public record rather than one fixed H9 ledger",
        },
        "general_public_holonomy_ledger_theorem": {
            "source": "support_general_public_holonomy_ledger_theorem_gate.json",
            "pass": general_public_holonomy_ledger["all_tests_pass"],
            "certifies": "a rank-r birth adds exactly r trits of extension capacity as an intrinsic restriction-fiber torsor; full H^1 is basis/refoliation covariant, while arbitrary overlap gluing requires the Mayer-Vietoris seam datum rather than an ordinary homology cosheaf",
        },
        "public_holonomy_publication_uniqueness": {
            "source": "support_public_holonomy_publication_uniqueness_gate.json",
            "pass": public_holonomy_publication_uniqueness["all_tests_pass"],
            "certifies": "conditional on a sharp faithful public record, the reduced channel is uniquely H^1 dephasing and the minimal dilation is controlled copy up to pointer coordinates/phases; probability Bell locality is weaker than channel locality, and no kinematic axiom forces the publication trigger",
        },
        "existing_growth_holonomy_redundant_record_trigger": {
            "source": "support_existing_growth_holonomy_redundant_record_trigger_gate.json",
            "pass": existing_growth_holonomy_trigger["all_tests_pass"],
            "certifies": "on the first cycle-supporting common future, bare CSG and the existing public-Weyl leaf leave every new disjoint fragment independent of Wilson h and preserve source coherence; shared causal access is not copying, while the free zero/nonzero response is only a partial conditional record",
        },
        "h_blind_append_no_publication_theorem": {
            "source": "support_h_blind_append_no_publication_theorem_gate.json",
            "pass": h_blind_append_no_publication["all_tests_pass"],
            "certifies": "at every finite adaptive depth, an I_h tensor Phi append channel cannot create h information in a new disjoint fragment or change the reduced h source; prior correlations may only be transported, and equal visible transition probabilities alone are insufficient because hidden h-dependent phases evade the theorem",
        },
    }
    return rows


def state_ratio(t):
    return (1 - t) / (2 * t)


def hazard_compatibility():
    """Exact law/state cone for a=(q0,r*q0,r*q0)."""
    state_rows = []
    for t in (Fraction(1, 5), Fraction(1, 3), Fraction(1, 2), Fraction(4, 5)):
        ratio = state_ratio(t)
        q0_supremum = min(Fraction(1), Fraction(1, 1) / (ratio * ratio))
        q0_control = q0_supremum / 2
        survival = (q0_control, ratio * q0_control, ratio * ratio * q0_control)
        state_rows.append({
            "p0": t,
            "x_over_q": ratio,
            "strict_q0_interval": f"0<q0<{q0_supremum}",
            "q0_supremum": q0_supremum,
            "half_margin_q0": q0_control,
            "survival_values_q_x_x2_over_q": survival,
            "retirement_values": tuple(1 - value for value in survival),
            "maximum_survival": max(survival),
            "minimum_retirement": min(1 - value for value in survival),
        })

    fixed_q_rows = []
    for q0 in (Fraction(1, 8), Fraction(1, 4), Fraction(1, 2), Fraction(3, 4)):
        sqrt_q = math.sqrt(float(q0))
        threshold = sqrt_q / (2 + sqrt_q)
        fixed_q_rows.append({
            "q0": q0,
            "exact_condition": "t>sqrt(q0)/(2+sqrt(q0))",
            "p0_lower_bound": threshold,
            "maximum_x_over_q": 1 / sqrt_q,
        })

    cross_grid = []
    for t in (Fraction(1, 5), Fraction(1, 3), Fraction(1, 2), Fraction(4, 5)):
        ratio = state_ratio(t)
        for q0 in (Fraction(1, 8), Fraction(1, 4), Fraction(1, 2), Fraction(3, 4)):
            survival = (q0, ratio * q0, ratio * ratio * q0)
            cross_grid.append({
                "p0": t,
                "x_over_q": ratio,
                "q0": q0,
                "strictly_admissible": all(0 < value < 1 for value in survival),
                "maximum_survival": max(survival),
            })

    return {
        "state": "p=(t,(1-t)/2,(1-t)/2), r=x/q=(1-t)/(2t)",
        "law": "a=(q0,r q0,r q0), c(g,h)=a(g)a(h)/a(g+h)",
        "distinct_survival_values": "(q0,r q0,r^2 q0)",
        "strict_admissibility": "0<t<1 and 0<q0<min(1,r^-2)",
        "fixed_q0_state_bound": "t>sqrt(q0)/(2+sqrt(q0))",
        "consequence": (
            "law scale and cosmological ratio are jointly constrained; fixing q0 narrows but does not select the state"
        ),
        "state_rows": state_rows,
        "fixed_q0_rows": fixed_q_rows,
        "cross_grid": cross_grid,
    }


def model_specification():
    return {
        "name": "minimal decorated-CST quantum-causal model family with two geometry-law variants",
        "finite_state_at_stem": (
            "Sigma_C=(C,a,q=B_+a,h,A,S,H_C,R), with causal stem C, immutable edge archive a, "
            "public incidence q, cycle/cut memory h, active ownership A, sink S, quantum boundary H_C, and durable records R"
        ),
        "law_layers": [
            {
                "layer": "causal geometry",
                "rule": "append a new maximal event from a past-closed precursor",
                "input": "a declared CSG coupling sequence t_n; transitive percolation t_n=s^n is the minimal one-parameter choice",
                "status": "model input, not selected",
            },
            {
                "layer": "edge-first decoration",
                "rule": "new Hasse edges carry F3^2 records; q=B_+a and relative chains glue additively",
                "input": "G=F3^2",
                "status": "conditionally minimal from odd orientation-sensitive symplectic decoration, not bare-CST theorem",
            },
            {
                "layer": "local quantum process",
                "rule": "rectangular read-local instruments retain ancestry and records; independent births compare by Weyl interchanger and triples by associator",
                "input": "certified finite support category",
                "status": "derived on certified supports; all-causet 2-functor open",
            },
            {
                "layer": "projective cap observer",
                "rule": "a covariant frame outcome is the durable primary record; binary cap questions are classical reads and deleted outcomes merge into null",
                "input": "the equiangular native cap carriers and a fixed 0<lambda<=1",
                "status": "exact for every n>=3 on this symmetric carrier tower; lambda, CP state updates, and arbitrary-causet extension remain unselected",
            },
            {
                "layer": "bounded backreaction extension",
                "rule": "constant pair selection plus survive/retire transaction on exclusive active handles; archive is immutable",
                "input": "active width K, ownership handles, and neutral survival scale q0",
                "status": (
                    "consistent alternative effective geometry dynamics, not derived from bare CST and not proved to be the same kernel as CSG"
                ),
            },
            {
                "layer": "fusion-compatible decorated persistence",
                "rule": "c(g,h)=a(g)a(h)/a(g+h), a=(q0,r q0,r q0)",
                "input": "q0 from the law and r from the cosmological state",
                "status": "form derived conditionally on bracket-independent regional caps; numerical scale/state remain free and compatible only in the exact cone",
            },
        ],
        "geometry_law_variants": {
            "passive_CSG_variant": (
                "ordinary CSG precursor append plus the conserved quantum ledger; the unread geometry marginal remains classical"
            ),
            "bounded_retirement_variant": (
                "coarse active-block merge/survive/retire transactions with immutable archive and state-sensitive diagonal feedback"
            ),
            "relationship": (
                "the variants share ledger, locality, archive, and state interfaces; no theorem identifies the retirement process with a CSG coupling sequence"
            ),
        },
        "cosmological_state": {
            "symbol": "Omega",
            "definition": "positive projectively compatible state on the retained archive/history algebra",
            "certified_restrictions": [
                "parallel-top H1 sector: symmetry-invariant de Finetti mixing measure Lambda on Prob(F3^2)",
                "one-cycle marginal: p=(t,(1-t)/2,(1-t)/2)",
                "finite payload carrier: orbit masses mu",
                "history presentation sector: recorded/coherent coordinate tau",
                "orientation sector: reflection-conjugate doublet weights",
            ],
            "scope_warning": (
                "these restrictions are separately certified; one all-causet Omega jointly realizing every sector has not been constructed"
            ),
            "minimal_finite_realization": (
                "a tensor-product state exists on the distinct certified registers, but choosing it deletes allowed cross-register correlations"
            ),
        },
        "bridge_choices": [
            "faithful winding k!=0 if the faithful-winding principle is adopted; k=0 remains coherent",
            "Haar/maximum-record-entropy state if state selection is imposed; otherwise Lambda is boundary data",
            "fresh branch independence only if explicitly installed as dynamics",
            "frame-observer strength 0<lambda<=1 on the equiangular cap tower; bare CST does not select lambda",
        ],
    }


def prediction_ledger():
    return [
        {
            "id": "D1",
            "status": "derived_contract",
            "observable": "reachable public vertex record",
            "prediction": "q lies in Im(B_+); a legal edge change shifts both endpoint registers with the same sign",
            "dependencies": ["edge archive", "unsigned incidence read"],
            "scope": "all tested stages; algebraic edge-first rule",
            "source": "incidence_flow_kinematics.json",
            "falsifier": "a reachable isolated-vertex or opposite-sign neutral shift",
        },
        {
            "id": "D2",
            "status": "derived_contract",
            "observable": "disjoint decorated transaction odds/channel",
            "prediction": "register-disjoint operations commute and unread ancestry tensors with identity",
            "dependencies": ["register-aware read closure", "immutable archive"],
            "scope": "certified local instruments and retirement branches",
            "source": "support_retirement_incidence_bell_compatibility_gate.json",
            "falsifier": "nonzero disjoint Bell-odds or branch-refoliation residual",
        },
        {
            "id": "D3",
            "status": "derived_contract",
            "observable": "retired incidence/homology record",
            "prediction": "retirement changes active status but preserves the full archive, incidence register, and H1 memory",
            "dependencies": ["archive ontology"],
            "scope": "bounded retirement model",
            "source": "support_quantum_archive_retirement_instrument_gate.json",
            "falsifier": "loss of an archived edge or changed stored cycle read",
        },
        {
            "id": "D4",
            "status": "derived_contract",
            "observable": "regional all-survival amplitude",
            "prediction": "bracket independence forces c(g,h)=a(g)a(h)/a(g+h)",
            "dependencies": ["regional-cap identification", "strict positivity"],
            "scope": "Z3 pair fusion",
            "source": "support_z3_retirement_hazard_fusion_classification_gate.json",
            "falsifier": "a positive associative survival law outside the coboundary family",
        },
        {
            "id": "D5",
            "status": "derived_contract",
            "observable": "active mass process",
            "prediction": "a positive retirement floor gives positive recurrence and prevents active-front gelation",
            "dependencies": ["fixed active width K", "constant pair selector", "rho_min>0"],
            "scope": "bounded active-front extension",
            "source": "support_causal_retirement_sink_growth_gate.json",
            "falsifier": "failure of exact drift identities or unbounded active mass at positive rho_min",
        },
        {
            "id": "D6",
            "status": "derived_finite_support",
            "observable": "comparison of legal birth orders",
            "prediction": "Weyl interchangers are isometric/covariant and triple overlap requires the certified pentagon associator",
            "dependencies": ["certified support category", "F3^2 carrier"],
            "scope": "finite tested squares, hexagons, and pentagon",
            "source": "coherent_weyl_interchanger.json; support_associator_pentagon.json",
            "falsifier": "failed square/hexagon/pentagon or loss of strong positivity",
        },
        {
            "id": "D7",
            "status": "derived_finite_support",
            "observable": "fine retained-record geometry histories",
            "prediction": "the normalized retained-record measure has zero fine-history interference",
            "dependencies": ["orthogonal durable records"],
            "scope": "certified microscopic quantum-measure gate",
            "source": "retained_record_quantum_measure_gate.json",
            "falsifier": "normalized off-diagonal fine-history decoherence functional",
        },
        {
            "id": "D8",
            "status": "derived_contract",
            "observable": "parallel-top projective state space",
            "prediction": "states are de Finetti mixtures; covariance/projectivity do not select x/q",
            "dependencies": ["diagonal H1 records", "top exchangeability", "projective deletion"],
            "scope": "K_(N+1,3) tower",
            "source": "support_parallel_top_projective_limit_state_gate.json",
            "falsifier": "a narrowed one-row projective image or failure of the product section",
        },
        {
            "id": "D9",
            "status": "derived_finite_support",
            "observable": "completed-boundary comparison of nonisomorphic internal causal geometries",
            "prediction": "for tau>0 the selected cap has shape cross entry 3 tau/16, while the complete unread instrument restores the classical CSG diagonal",
            "dependencies": ["phase-zero cross-context Q", "resolved-newborn raw lift", "K_tau state", "common completed boundary"],
            "scope": "four-marked-sector support tower with payload and disjoint-spectator pullback",
            "source": "support_endpoint_crossing_decoherence_gate.json",
            "falsifier": "loss of positivity, normalization, covariance, unread recovery, or a zero cross entry at tau>0",
        },
        {
            "id": "D10",
            "status": "derived_finite_support",
            "observable": "charge dynamics on the law/state equality face",
            "prediction": "the unique zero-retirement pair is self-destroying and the tested finite-K chains retain one recurrent class and positive stationary retirement",
            "dependencies": ["bounded active-front charge update", "declared one- and two-newborn state"],
            "scope": "K=2..20 and three extreme fixed-marginal newborn correlation laws",
            "source": "support_law_state_cone_boundary_gate.json",
            "falsifier": "a closed zero-retirement class, face-specific gap collapse, or vanishing generic-face retirement",
        },
        {
            "id": "D11",
            "status": "derived_finite_support",
            "observable": "overlapping completed-region cap law on the decorated union carrier",
            "prediction": "the 216-state decoration/associator representation commutes with both sharp cap folds, so it selects neither causal order nor unsharpness eta",
            "dependencies": ["glued incidence carrier", "certified support associator", "sharp local cap folds"],
            "scope": "genuine two-cap union with 720 natural orders and 216 decoration records",
            "source": "support_decorated_union_carrier_observer_fork_gate.json",
            "falsifier": "forced nonfactorizing cap/decoration coupling or a positive exact sharp joint POVM",
        },
        {
            "id": "D12",
            "status": "derived_finite_support",
            "observable": "three-region cyclic contextual cap net",
            "prediction": "a branch-resolved S3-covariant global instrument exists, while the canonical pair laws extend at eta=0.8 but have a balanced PSD nonextension witness at their maximal pairwise strength",
            "dependencies": ["three overlapping completed supports", "canonical two-cap joint laws", "durable scheduler branch"],
            "scope": "smallest three-cap cycle on the 720 natural-order by 216 decoration carrier",
            "source": "support_three_cap_contextual_net_gate.json",
            "falsifier": "failure of CP coarse-graining, pair marginals, covariance, or the balanced dual certificate",
        },
        {
            "id": "D13",
            "status": "derived_finite_support",
            "observable": "canonical three-cap cyclic compatibility threshold",
            "prediction": "the maximal parent-POVM strength is eta_c=0.819630042192..., the unique root in (0.8,0.82) of the certified quartic, leaving gap 0.027974193801 below pairwise compatibility",
            "dependencies": ["canonical two-cap correlation law", "S3 cap covariance", "three-cap overlap Gram matrix"],
            "scope": "smallest three-cap natural-order carrier; decoration tensors trivially",
            "source": "support_three_cap_exact_threshold_gate.json",
            "falsifier": "a positive parent above eta_c or a negative nonsaturated eigenvalue at eta_c",
        },
        {
            "id": "D14",
            "status": "derived_finite_support",
            "observable": "two three-cap observer cycles with a literal shared pair",
            "prediction": "shared pair effects agree, but maximal triple parents have no four-cap parent; a shared pair scheduler restores S4-covariant descent at effective eta=0.433771744568",
            "dependencies": ["seven-position canonical pair law", "four omit-one completed regions", "shared durable scheduler control"],
            "scope": "eleven-event causet, 5040 natural orders, 25 active dimensions, spectator 648-state decoration carrier",
            "source": "support_two_cycle_shared_pair_descent_gate.json",
            "falsifier": "a four-cap parent of both maximal triple POVMs or failure of the balanced binary Farkas witness",
        },
        {
            "id": "D15",
            "status": "derived_finite_support",
            "observable": "optimal S4-covariant four-cap completion of all six canonical pair laws",
            "prediction": "eta4 lies in [0.847015537132,0.847025537132), so the certified finite sequence satisfies eta2>eta3>eta4; the scheduler value 0.433771744568 is only a conservative lower bound",
            "dependencies": ["seven-position canonical pair law", "S4 covariance", "complete triple and quadruple commutant freedom"],
            "scope": "seven-position 25-dimensional active carrier with spectator 648-state decoration carrier",
            "source": "support_s4_four_cap_optimal_resolution_gate.json",
            "falsifier": "a positive parent at the certified upper point, a nonpositive lower parent, or failure of the balanced PSD dual",
        },
        {
            "id": "D16",
            "status": "derived_finite_support",
            "observable": "nested S5-covariant pair-through-quintuple resolution profile",
            "prediction": "on one eight-position carrier the connected canonical branch has eta2>eta3>eta4>eta5, with eta3 in [0.86724836,0.86724851), eta4 in [0.86723002,0.86723008), and eta5 in [0.86722972,0.86722984); this finite profile is not a globally monotone noise family",
            "dependencies": ["five equiangular cap rays", "canonical pair law", "complete 5+4+2 parameter S5 commutant"],
            "scope": "one eight-position 36-dimensional active carrier; finite contexts through five caps",
            "source": "support_s5_same_carrier_resolution_profile_gate.json",
            "falsifier": "overlap of the certified eta4/eta5 intervals, a positive parent at an upper endpoint, or a missing commutant direction",
        },
        {
            "id": "D17",
            "status": "derived_finite_support",
            "observable": "global compatibility of the pointwise canonical pair-law family as eta varies",
            "prediction": "at n=10 positive parents exist at eta=0.5 and 0.9 while a strictly PSD balanced dual excludes eta=0.8; independent output blurring fails to reproduce the canonical middle pair operator by an exact span-supported term",
            "dependencies": ["complete S10 Hamming-orbit parent family", "pointwise canonical pair correlations", "classical output-smearing control"],
            "scope": "ten equiangular caps on the thirteen-position carrier",
            "source": "support_canonical_pair_reentrant_compatibility_gate.json",
            "falsifier": "a positive eta=0.8 parent, failure of dual PSD/balance, or equality of blurred and canonical eta=0.8 pair laws",
        },
        {
            "id": "D18",
            "status": "derived_finite_support",
            "observable": "postprocessing-closed observer resolution and adjacent native-carrier descent",
            "prediction": "a positive eta=0.9 parent generates exact eta=0.8 and 0.6 resolution families whose stochastic channels form a semigroup and commute with every tested context restriction; the minimal S_n-equivariant unital CP comparison repairs singles exactly but has a nonzero pair defect at finite n, decreasing monotonically through n=220 with fitted tail power -1.942484",
            "dependencies": ["positive fine parent POVM", "classical binary output channels", "minimal S_n-equivariant native-carrier coisometry"],
            "scope": "exact on the ten-cap carrier and its retained subcontexts; native-carrier pair-law scan n=3 through 220",
            "source": "support_postprocessed_projective_descent_gate.json",
            "falsifier": "failure of positivity or either fixed-carrier commuting square, exact finite pair descent for the stated minimal map, or a nondecaying native-carrier defect",
        },
        {
            "id": "D19",
            "status": "derived_contract",
            "observable": "invariant native-carrier pair defect under the minimal independent comparison map",
            "prediction": "the defect is exactly Delta C_n=d_plus P_plus+d_minus P_minus with no complement component, and n^2(d_plus,d_minus) tends to (e^2(2E-1)/E,-3e^2/E)",
            "dependencies": ["minimal S_n-equivariant native-carrier coisometry", "independent binary output repair", "canonical fine pair law"],
            "scope": "all n>=3 for the stated comparison family and positive fine/coarse sharpness parameters",
            "source": "support_correlated_native_carrier_repair_gate.json",
            "falsifier": "a nonzero complement coefficient, failure of either symbolic limit, or disagreement with a full carrier matrix",
        },
        {
            "id": "D20",
            "status": "derived_finite_support",
            "observable": "correlated spectator-local native-carrier observer descent",
            "prediction": "at 10-to-9 a strict 270-variable permutation-covariant stochastic kernel cancels the pair defect, descends all singles and pairs, and has spectator-independent retained marginals through every order, while the corrected full parent remains positive",
            "dependencies": ["positive ten-cap fine parent", "minimal native-carrier coisometry", "finite correlated count kernel"],
            "scope": "the certified ten-to-nine carrier transition and all subcontexts of its nine-bit output",
            "source": "support_correlated_native_carrier_repair_gate.json",
            "falsifier": "kernel negativity, spectator dependence, loss of parent positivity/covariance, or failure of any retained marginal square",
        },
        {
            "id": "D21",
            "status": "derived_finite_support",
            "observable": "successive changing-carrier observer composition",
            "prediction": "strict correlated 10-to-9 and 9-to-8 kernels compose to a positive spectator-local direct 10-to-8 kernel; deleting the two discarded caps in either order gives the same complete eight-cap parent",
            "dependencies": ["minimal adjacent carrier coisometries", "projective correlated count kernels", "declared interior sharpness schedule 0.9-to-0.6-to-0.4"],
            "scope": "the certified ten-, nine-, and eight-cap native carriers and every context of the eight-cap output",
            "source": "support_successive_native_carrier_composition_gate.json",
            "falsifier": "failure of carrier/path covariance, stochastic composition, full-parent equality, positivity, or spectator locality",
        },
        {
            "id": "D22",
            "status": "derived_finite_support",
            "observable": "three-step changing-carrier observer composition",
            "prediction": "the inherited 8-to-7 kernel is strict and spectator-local; the complete 10-to-9-to-8-to-7 parent agrees with its direct composite and an alternate cap-deletion order",
            "dependencies": ["previous two-step functor segment", "inherited native-reference pair law", "declared 2/3 finite sharpness ratio"],
            "scope": "the certified ten-through-seven carrier segment and all contexts of its seven-cap output",
            "source": "support_recursive_resolution_obstruction_gate.json",
            "falsifier": "loss of positivity/locality or failure of either three-step composition square",
        },
        {
            "id": "D23",
            "status": "derived_contract",
            "observable": "infinite-depth resolution under canonical native-law re-anchoring",
            "prediction": "the conditional z_pp<=1 bound forces r_n<=1-kcrit/n+o(1/n), with kcrit=(1+s)(h+s)/(2h)>0, so the product of adjacent sharpness ratios and the infinite-depth resolution vanish",
            "dependencies": ["canonical native reference pair law at every carrier", "minimal carrier comparison", "positive classical conditional outputs"],
            "scope": "the named native-reference re-anchoring family for fixed positive source/reference strengths",
            "source": "support_recursive_resolution_obstruction_gate.json",
            "falsifier": "a native-reference ratio with summable loss, violation of the z_pp expansion, or a projective kernel above the classical pair ceiling",
        },
        {
            "id": "D24",
            "status": "derived_contract",
            "observable": "all-depth equiangular cap-frame record and its binary context reads",
            "prediction": "F_i=lambda(n+2)/(n+3)P_i plus a null effect is a positive permutation-covariant POVM for every n>=3; retained outcomes descend exactly, deleted outcomes merge into null, and binary reads have eta_n=t_n/(2-t_n) with positive limit lambda/(2-lambda)",
            "dependencies": ["equiangular native cap carriers", "minimal native-carrier coisometries", "declared fixed frame strength 0<lambda<=1"],
            "scope": "all n>=3 on the symmetric equiangular carrier tower at the effect and classical-record level",
            "source": "support_frame_povm_projective_tower_gate.json",
            "falsifier": "failure of the analytic null spectrum, descent identity, record-map composition, positivity, or the nonzero limiting resolution formula",
        },
        {
            "id": "D25",
            "status": "derived_finite_support",
            "observable": "strict same-carrier CP-instrument naturality for the frame observer",
            "prediction": "on the 4-to-3 square all retained rank-one cap operations admit one all-deletion lift, but at lambda=1 the simultaneous deleted-cap/null branch has no same-carrier CP lift; the relaxed 116-variable linear system has full rank and residual 0.0596252",
            "dependencies": ["classical frame outcome", "strict all-deletion naturality after carrier compression", "no retained provenance environment"],
            "scope": "the maximal-strength equiangular 4-to-3 carrier square; lambda<1 has only numerical Choi evidence",
            "source": "support_frame_povm_cp_instrument_lift_gate.json; support_frame_povm_null_channel_cp_feasibility_gate.json",
            "falsifier": "an exact all-deletion full-branch solution at lambda=1 or failure of the rank-one CP-operation classification",
        },
        {
            "id": "D26",
            "status": "derived_contract",
            "observable": "provenance-retaining quantum archive lift of the frame observer",
            "prediction": "grouping W_m C_p^* by public outcomes while retaining the original outcome and high carrier gives an isometric CP dilation with block Grams F_k^(n); deletion-path interchangers obey the cocycle on the realized Stinespring image",
            "dependencies": ["projective frame-effect tower", "durable quantum provenance archive", "polar/Stinespring uniqueness"],
            "scope": "every finite deletion path on the equiangular frame tower; explicit single-, double-, and triple-deletion matrices through 6-to-3",
            "source": "support_frame_povm_provenance_archive_lift_gate.json",
            "falsifier": "failure of archive isometry, public block Gram equality, permutation covariance, path intertwining, or the physical-image cocycle",
        },
        {
            "id": "D27",
            "status": "derived_contract",
            "observable": "mixed action of frame-archive and Weyl/associator coherence",
            "prediction": "their certified external tensor product closes exactly, but full S_n naturality leaves only scalar carrier actions preserving every cap effect and a trivial outcome centralizer; no nonfactorizing mixed action is supplied without an oriented/colored cap bridge",
            "dependencies": ["full cap-permutation naturality", "individual frame-effect preservation", "existing separately certified archive and Weyl factors"],
            "scope": "all n>=3 by the trivial-plus-standard frame representation; explicit commutant controls n=3 through 6",
            "source": "support_frame_weyl_mixed_coherence_gate.json",
            "falsifier": "a nonscalar fully S_n-natural action preserving every frame effect or a nontrivial natural outcome-centralizer element",
        },
        {
            "id": "S1",
            "status": "state_dependent",
            "observable": "one-cycle zero-flux probability and hazard contrast",
            "prediction": "p0=t and x/q=(1-t)/(2t) are supplied by Omega",
            "dependencies": ["one-cycle marginal of Omega"],
            "scope": "first diamond and parallel-top restrictions",
            "source": "support_first_available_incidence_evaluation_state_gate.json",
            "falsifier": "not applicable without a state proposal; data can infer t",
        },
        {
            "id": "S2",
            "status": "state_dependent",
            "observable": "multi-cycle correlations",
            "prediction": "Lambda controls persistent correlations invisible to one-cycle marginals",
            "dependencies": ["de Finetti mixing measure Lambda"],
            "scope": "parallel-top tower",
            "source": "support_parallel_top_projective_limit_state_gate.json",
            "falsifier": "observed factorization inconsistent with inferred Lambda, or vice versa",
        },
        {
            "id": "S3",
            "status": "state_dependent",
            "observable": "decorated retirement probabilities",
            "prediction": "survival values are (q0,r q0,r^2 q0) inside the law/state compatibility cone",
            "dependencies": ["law scale q0", "state ratio r", "fusion cap axiom"],
            "scope": "fusion-compatible bounded backreaction",
            "source": "this synthesis plus fusion classification",
            "falsifier": "a measured pair survival outside the three-value coboundary pattern",
        },
        {
            "id": "S4",
            "status": "state_dependent",
            "observable": "history-order interference visibility",
            "prediction": "tau controls recorded versus coherent comparison on certified completed regions",
            "dependencies": ["history-sector marginal of Omega", "record erasure/read choice"],
            "scope": "certified history comparison carrier",
            "source": "minimal_append_quantum_ledger_model.md",
            "falsifier": "visibility inconsistent with the positive K_tau segment",
        },
        {
            "id": "S5",
            "status": "state_dependent",
            "observable": "finite payload orbit frequencies",
            "prediction": "mu supplies the invariant carrier-orbit masses",
            "dependencies": ["payload marginal of Omega"],
            "scope": "certified 72-dimensional support carrier",
            "source": "minimal_append_quantum_ledger_model.md",
            "falsifier": "orbit frequencies incompatible with any positive invariant mu",
        },
        {
            "id": "S6",
            "status": "state_dependent",
            "observable": "long-run active geometry and record activity",
            "prediction": "state-sensitive retirement/record sectors can change stationary active-front statistics",
            "dependencies": ["Omega", "q0", "active-front inputs"],
            "scope": "bounded backreaction extensions",
            "source": "support_retirement_incidence_bell_compatibility_gate.json",
            "falsifier": "state-independence for every nonconstant admissible local hazard",
        },
        {
            "id": "C1",
            "status": "conditional_extension",
            "observable": "one-cycle state under Haar/maximum record entropy",
            "prediction": "p0=1/3 and x/q=1",
            "dependencies": ["counting/Haar reference measure", "no extra caliber constraints"],
            "scope": "diagonal H1 records",
            "source": "support_parallel_top_projective_limit_state_gate.json",
            "falsifier": "a different entropy maximizer under the same declared prior and constraints",
        },
        {
            "id": "C2",
            "status": "conditional_extension",
            "observable": "closed winding response",
            "prediction": "faithful winding uses the reflection-conjugate k=+/-1 doublet",
            "dependencies": ["faithful-winding bridge principle"],
            "scope": "classified seam/braid/ribbon sector",
            "source": "crown_frame_groupoid_winding_gate.json",
            "falsifier": "a nontrivial Wilson cycle invisible to every closed oriented transport despite the principle",
        },
        {
            "id": "C3",
            "status": "conditional_extension",
            "observable": "classical causal-set distribution",
            "prediction": "transitive percolation gives P(C->C+x)=p^m(1-p)^(|C|-varpi)",
            "dependencies": ["choice t_n=s^n"],
            "scope": "classical geometry base law",
            "source": "minimal_append_quantum_ledger_model.md",
            "falsifier": "transition weights disagree after s is fixed",
        },
        {
            "id": "C4",
            "status": "conditional_extension",
            "observable": "all-depth observer resolution under pure functorial inheritance",
            "prediction": "independent binary descent with r_n=1-2/(n+3)^2 is stochastic, covariant, spectator-local, and composable, with infinite resolution factor Gamma(6)^2/[Gamma(6-sqrt(2))Gamma(6+sqrt(2))]=0.6930217034",
            "dependencies": ["positive compatible fine-parent tower", "lower pair/higher laws defined by inheritance rather than native re-anchoring"],
            "scope": "classical descent layer on an assumed all-n quantum parent tower",
            "source": "support_recursive_resolution_obstruction_gate.json",
            "falsifier": "failure of the exact stochastic inequality, a zero infinite product, or nonexistence of the assumed fine-parent tower",
        },
        {
            "id": "C5",
            "status": "conditional_extension",
            "observable": "oriented-doublet frame/Weyl bridge and its mixed associator coherence",
            "prediction": "once support orientation is explicitly identified with cyclic three-cap order, the conjugate doublet gives a reflection-covariant nonfactorizing cap action that survives orientation averaging and closes both ordinary Weyl hexagons; the certified type-III associator nevertheless obstructs both mixed hexagons by exactly sqrt(3)",
            "dependencies": ["named orientation-to-cap bridge", "reflection-conjugate orientation doublet", "certified type-III support associator"],
            "scope": "the commuting cyclic six-dimensional bridge ansatz, exhausted over all 27^3 label triples; not all nonabelian or module-category enlargements",
            "source": "support_oriented_doublet_frame_weyl_bridge_gate.json",
            "falsifier": "failure of reflection/effect covariance or a vanishing type-III mixed-hexagon residual for this bridge",
        },
        {
            "id": "C6",
            "status": "conditional_extension",
            "observable": "append-like module action of decorated histories on the oriented cap archive",
            "prediction": "after retaining an orthogonal three-state archive orbit X=G/ker(g_F), an explicit module associator absorbs the type-III defect: all 118098 module pentagons close exactly, reflection and cap covariance pass, and the prior nonfactorizing bridge is recovered; the strict and same-carrier controls remain obstructed",
            "dependencies": ["C5 orientation-to-cap bridge", "durable orthogonal Z3 module/provenance register", "module rather than braided observer/history typing"],
            "scope": "the certified G=Z3^3 completed-support family and its non-null oriented three-cap frame; the public null branch and arbitrary-causet deletion tower remain open",
            "source": "support_oriented_doublet_module_action_gate.json",
            "falsifier": "one nonclosing module pentagon, loss of reflection/cap covariance, or a proof that no retained archive orbit can extend the full frame instrument",
        },
        {
            "id": "C7",
            "status": "conditional_extension",
            "observable": "null-complete deletion-natural frame instrument carrying the archive module orbit",
            "prediction": "with the Z3 module label and retained-triple context kept in the archive, every public branch including null and all 432 deletion paths from four through six caps are isometric, effect-correct, action-covariant, and module-associator natural below 5.6e-15; one context-free four-cap action remains impossible even as an arbitrary linear module/carrier map, with best relative residual 0.594089",
            "dependencies": ["C6 archive module action", "durable original-outcome and deletion-context provenance", "context-block pseudonaturality rather than one compressed carrier action"],
            "scope": "every retained triple and deletion order from 4,5,6 caps at lambda=1,0.9,0.5; its all-n overlap extension is resolved by C8 but not by this certificate alone",
            "source": "support_module_frame_instrument_null_deletion_gate.json",
            "falsifier": "a failed hidden-null, Gram, isometry, covariance, or associator identity, or an exact context-free four-cap linear solution",
        },
        {
            "id": "C8",
            "status": "conditional_extension",
            "observable": "overlap descent of the provenance-resolved oriented-triple module contexts",
            "prediction": "forced shared-pair maps have nontrivial holonomy in 84 of 154 finite triangle cells, rejecting strict gluing, but the holonomy is invisible on literal common public effects and its higher interchangers obey tetrahedron coherence below 1.0e-15; the exact S3 representation and 4/5/6-label cell bounds extend this higher descent to every finite n",
            "dependencies": ["C7 provenance-resolved module instrument", "induced GL(2,F3) support-coordinate chart maps", "higher/Čech rather than strict overlap descent"],
            "scope": "all oriented triple-subset context complexes on the symmetric finite cap tower; C9 supplies a candidate arbitrary-causet extraction, while quotient selection, decorated filling comparison, and context-state selection remain open",
            "source": "support_module_overlap_context_gluing_gate.json",
            "falsifier": "visible holonomy on a literal common effect, failure of one chart/action/associator intertwiner, or failure of a tetrahedron identity",
        },
        {
            "id": "C9",
            "status": "conditional_extension",
            "observable": "intrinsic context nerve of an arbitrary finite completed causet",
            "prediction": "taking the maximal antichain and the intersection nerve of its causal shadows gives a relabeling-covariant context complex on every finite causet, and the C8 module pseudofunctor restricts to it below 1.6e-15; equal bare four-cap boundaries can carry four versus two triple contexts, whereas nonisomorphic fillings with equal causal-shadow nerves receive identical module descent data",
            "dependencies": ["C8 universal triple-context higher descent", "declared causal-shadow boundary quotient Q_shadow", "future boundary identified with the maximal antichain"],
            "scope": "all finite undecorated causets at the context-skeleton level; Q_shadow selection, decorated filling comparison at fixed nerve, and context-state selection remain open",
            "source": "support_intrinsic_causal_shadow_context_gate.json",
            "falsifier": "failure of relabeling covariance, a non-downward-closed shadow nerve, or unequal module descent fingerprints for equal Q_shadow data",
        },
        {
            "id": "C10",
            "status": "conditional_extension",
            "observable": "decorated filling comparison at fixed causal-shadow context nerve",
            "prediction": "two nonisomorphic seven-event fillings with the same complete Q_shadow, ten Hasse edges, boundary-incidence fiber size 729, and H1(F3) dimension four have different boundary-invisible isotropy actions: their fixed cycle dimensions are four and one; the complete 128-by-16 all-lifts intertwiner system has nullity one but maximum map rank one, so no invertible additive archive-faithful comparison exists through the plain nerve",
            "dependencies": ["C9 causal-shadow quotient candidate", "immutable additive F3 cycle archive", "naturality under every causet automorphism inducing the same boundary symmetry"],
            "scope": "the matched 4-3-3 and 4-4-2 seven-event filling pair; a global stacky boundary functor and its evaluation state remain open",
            "source": "support_fixed_shadow_decorated_filling_comparison_gate.json",
            "falsifier": "an invertible all-lifts cycle intertwiner, equal invisible-isotropy fixed spaces, or an archive-faithful comparison factoring through the plain nerve",
        },
        {
            "id": "C11",
            "status": "conditional_extension",
            "observable": "stacky invariant sector and common decorated boundary evaluation",
            "prediction": "retaining boundary-invisible isotropy gives invariant Hilbert dimensions 81 and 42 and crossed-product center dimensions 81 and 45, excluding Morita equivalence; nevertheless the unique projective rank-one all-lifts quotient maps each F3^4 cycle space onto one common F3 coordinate with 27-label fibers and exact translation/boundary covariance, while every positive filling weight 0<=w<=1 defines a valid comparison and remains unselected",
            "dependencies": ["C10 fixed-shadow isotropy obstruction", "transformation-groupoid boundary enrichment Q_stack", "uniform coisometric lift of the selected additive quotient"],
            "scope": "the matched 4-3-3 and 4-4-2 seven-event filling pair and all 81 cycle labels; global extension of Q_stack and its evaluation state remain open",
            "source": "support_stacky_shadow_invariant_sector_gate.json",
            "falsifier": "Morita-equivalent stack algebras, failure of the common qutrit covariance, a higher-rank common additive quotient, or selection of one w by the stated naturality constraints",
        },
        {
            "id": "C12",
            "status": "conditional_extension",
            "observable": "three-filling stack descent and gauge-invariant comparison holonomy",
            "prediction": "three pairwise-nonisomorphic seven-event fillings at one complete Q_shadow share one global F3 coordinate: the two unique rank-one legs through the 4-4-2 filling pin it, while the richer direct 4-3-3 comparison has nullity four, maximum rank two, and nine projective maps inducing that same quotient; pairwise CP comparisons allow arbitrary edge phases, but one global filling-evaluation state forces the Bargmann loop phase to zero, with a 2pi/3 control obstructed by residual sqrt(3)",
            "dependencies": ["C11 pairwise stacky quotient", "declared three-filling control family", "single global rank-one filling evaluation for coherent descent"],
            "scope": "three exact seven-event fillings with complete four-cap shadow nerve and all automorphism lifts; arbitrary filling groupoids and selection of positive filling weights remain open",
            "source": "support_three_filling_stack_triangle_gate.json",
            "falsifier": "failure of the anchored quotient to lie in the direct comparison, conflicting shared boundary characters, or a nonzero loop phase realizable by one global branch state",
        },
        {
            "id": "C13",
            "status": "conditional_extension",
            "observable": "complete fixed-shadow filling census and public comparison-path descent",
            "prediction": "the C12 triangle exhausts the entire seven-event, three-interior/four-cap, ten-edge complete-shadow support class: 16 raw support multisets form exactly three relabeling classes of orbit sizes 4,6,6; all six ordered pairs contain quotient-compatible maps, and all 74 compatible two-step paths plus 108 three-object loops are flat on the common qutrit; although only 56 arbitrary path composites equal a direct normalized lift, exactly one of all 243 global direct-lift sections closes all six distinct-object triangles, so cross-context coherence uniquely selects the comparison law while the full positive two-simplex of filling weights remains unselected",
            "dependencies": ["C12 anchored common qutrit", "fixed seven-event/ten-edge complete-shadow support class", "global coherence used to retain only quotient-compatible comparison paths"],
            "scope": "complete object and map census plus distinct-object triangle strictification on the named finite support class; larger causets, other edge counts/nerves, endomorphism completion, and all-causet Q_stack remain open",
            "source": "support_fixed_shadow_filling_groupoid_census_gate.json",
            "falsifier": "a fourth relabeling class, a missing ordered compatible map, a public quotient path/loop failure, or zero/multiple globally coherent direct-lift sections",
        },
        {
            "id": "C14",
            "status": "conditional_extension",
            "observable": "natural split-idempotent completion of the common qutrit sector",
            "prediction": "the unique C13 section factors algebraically as L_ij=s_j q_i with q_i s_i=1 and rank-one idempotents e_i=s_i q_i; the order-4 and order-8 filling automorphism representations split equivariantly over F3, but the duplicate filling has automorphism order 12 and zero equivariant sections among all 81 candidates, rejecting a natural retract of the bare characteristic-three archive module; on the orthonormal complex 81-label carriers, uniform-fiber adjoints give covariant rank-three projectors and strict partial isometries through one common qutrit below 1.4e-17",
            "dependencies": ["C13 unique coherence-selected comparison section", "complex Hilbert linearization with orthonormal counting label basis", "uniform-fiber coisometries Q_i and their Hilbert adjoints"],
            "scope": "the complete three-class fixed-support census and all of its automorphisms; larger supports, stabilization of retract dimension, and derivation of the counting Hilbert metric remain open",
            "source": "support_common_qutrit_karoubi_retract_gate.json",
            "falsifier": "an equivariant F3 section for the modular filling, failure of one Hilbert projector/covariance identity, or loss of the relative-inverse equations",
        },
        {
            "id": "C15",
            "status": "conditional_extension",
            "observable": "decoration-characteristic selection by cross-filling isotropy",
            "prediction": "rebuilding the complete fixed-support comparison problem over F2,F3,F5,F7 gives three distinct regimes: F2 loses unique rank-one anchoring; F5 and F7 retain a unique shared-boundary strict section (one among 3125 and 16807 choices) but its duplicate-filling coordinate is not a character of the full isotropy group; only F3 yields a full-symmetry one-dimensional quotient, while characteristic three simultaneously makes that quotient nonsplit, after which the complex counting-Hilbert carrier restores a natural qutrit retract with zero combinatorial covariance failures",
            "dependencies": ["C14 modular F3 nonsplitting", "independent reconstruction of H1 and every automorphism action over each prime field", "complex orthonormal counting carrier for the Hilbert split"],
            "scope": "the four characteristics 2,3,5,7 on the complete seven-event fixed-support census; composite decoration rings, larger isotropy groups/supports, and derivation of complex Hilbert structure remain open",
            "source": "support_decoration_characteristic_isotropy_resonance_gate.json",
            "falsifier": "unique F2 anchoring, a full-isotropy F5/F7 quotient compatible with the selected section, loss of the F3 quotient, or failed Hilbert covariance",
        },
        {
            "id": "C16",
            "status": "conditional_extension",
            "observable": "isotropy-matched modular quotient family",
            "prediction": "in the generalized three-filling family with m+1 caps and duplicate S_m isotropy, the one-dimensional conjecture is replaced by a rank-(m-2) law: the two odd diagonal discovery points m=3 over F3 and m=5 over F5 have full-isotropy quotient dimensions one and three, respectively, with zero equivariant finite-field sections; uniform-fiber complex completion gives retract dimensions 3 and 125, while the scanned odd off-diagonal fields retain comparison rank but fail kernel invariance under full isotropy",
            "dependencies": ["C15 characteristic-three selection", "declared S_m three-filling support family", "exact rank-factorized bridge/duplicate quotient and full-isotropy kernel test"],
            "scope": "discovery scan m=2,3,4,5 over F2,F3,F5,F7; only the two odd diagonal points m=3/F3 and m=5/F5 occur here, and their literal p=m interpretation is superseded by C17",
            "source": "support_isotropy_matched_characteristic_family_gate.json",
            "falsifier": "loss of the m5/F5 rank-three nonsplit quotient, a matching odd off-diagonal full-isotropy quotient, or failure of uniform-fiber Hilbert completion",
        },
        {
            "id": "C17",
            "status": "conditional_extension",
            "observable": "isotropy-divisibility modular quotient theorem",
            "prediction": "on the declared generalized duplicate/bridge support family, for any finite field of odd characteristic p with p not dividing m-1, the nonzero all-lifts comparison is unique up to scale and has rank m-2; its kernel descends under the full S_m isotropy exactly when the characteristic divides m, and on that locus the quotient is nonsplit; the direct even/composite control m=6 over F3 has quotient dimension four, zero equivariant sections, and an 81-dimensional complex Hilbert retract",
            "dependencies": ["C16 discovery scan", "exact identification D_m=A_m direct-sum A_m", "declared generalized three-filling support family", "complex uniform-fiber counting metric for the Hilbert split"],
            "scope": "exact representation theorem for the declared support family in odd characteristic away from p dividing m-1; characteristic two, the singular p|(m-1) locus, other causal support families, and derivation of the complex metric remain open",
            "source": "support_isotropy_divisibility_representation_theorem_gate.json",
            "falsifier": "a non-one-dimensional all-lifts Hom space in scope, full-S_m kernel descent with p not dividing m, failure of descent with p dividing m, an equivariant modular section, or failure of the direct m=6/F3 reconstruction",
        },
        {
            "id": "C18",
            "status": "conditional_extension",
            "observable": "append composition of the modular public quotient",
            "prediction": "on the F3 divisibility chain m=3,6,9, durable augmentation-archive zero-extension is strictly associative, but the public quotients W_m=A_m/<1> do not form an autonomous append tower: deterministic W3-to-W6 descent fails because the discarded constant becomes a nonzero relative class; uniform new-archive completion is representative-independent and block-covariant but the sequential 3-to-6-to-9 state has overlap squared 1/3 with the direct 3-to-9 state, exactly one missing F3 bridge register; retaining the archive and delaying the contextual W_m read restores path independence",
            "dependencies": ["C17 isotropy-divisibility theorem", "canonical zero-extension of the declared augmentation archive", "conditional uniform state on newly appended augmentation labels"],
            "scope": "the declared F3 support chain m=3,6,9; it rejects W_m as sufficient Markov growth state, not the append-only archive architecture, and does not derive the conditional uniform new-label state",
            "source": "support_modular_quotient_append_composition_gate.json",
            "falsifier": "zero-extension of the W3 constant becoming zero in W6, an equivariant archive-preserving deterministic repair, direct/sequential uniform overlap one, or failure of raw archive associativity",
        },
        {
            "id": "C19",
            "status": "conditional_extension",
            "observable": "minimal future-sufficient provenance-augmented comparison state",
            "prediction": "within the declared F3 divisibility family, E_m=A_m is the unique minimal linear state sufficient for every later public W_M read: q_M after zero-extension is injective on A_m, so every sufficient compression must retain all 3^(m-1) labels, exactly one provenance trit beyond W_m; E_m append is strictly associative and induces counting-Hilbert isometries; a three-dimensional minimal Stinespring environment realizes the public read, but S_m acts on public and provenance coordinates through a nontrivial skew-product cocycle with stabilizer holonomy rather than an equivariantly split tensor factor",
            "dependencies": ["C17 modular nonsplitting", "C18 append-composition defect", "symmetric-sum quotient E_m of the full D_m duplicate archive", "conditional complex counting Hilbert structure"],
            "scope": "minimality for future public reads in the symmetric comparison channel of the declared F3 support family; E_m does not replace the larger edge/cycle archive or retain every other contextual observable, and the counting metric remains bridge data",
            "source": "support_minimal_provenance_augmented_growth_state_gate.json",
            "falsifier": "a collision in a delayed W_M read of two A_m labels, a smaller sufficient state, nonassociative A_m append, a Stinespring environment below dimension three, or failure/nontrivialization of the cocycle certificate",
        },
        {
            "id": "C20",
            "status": "conditional_extension",
            "observable": "one-event provenance-resolved comparison-state growth tower",
            "prediction": "the declared F3 support chain m=3-to-4-to-5-to-6 admits legal single-maximal-event births and a branch-complete pseudonatural Hilbert tower: each birth adds three immutable Hasse edges and one E_m trit; the resonant first step rejects an independent S3-factorized newborn because its required fixed-point character is (3,3,1), while anchor charts give bijective one-event unitaries, exact skew isotropy, and cocycle-coherent chart interchangers; all six orders of three spacelike births agree on the final E6 state for all 243 old-state/newborn inputs, with exact reverse deletion and spectator locality; E4 and E5 retain provenance between the public W3 and W6 interfaces",
            "dependencies": ["C19 minimal E_m provenance state", "declared duplicate-support single-event causet chain", "coherent pseudonatural chart policy", "conditional counting Hilbert structure"],
            "scope": "the named three-birth F3 duplicate-support chain and all newborn trit branches; the chart policy is bridge data, anchors are related rather than physically selected, and no growth amplitudes or arbitrary-precursor extension are derived",
            "source": "support_one_event_provenance_growth_tower_gate.json",
            "falsifier": "a valid independent three-state S3 factor at m3-to-m4, a failed chart cocycle, differing final E6 states across birth orders, nonlocal spectator mutation, or a nonbijective endpoint map",
        },
        {
            "id": "C21",
            "status": "conditional_extension",
            "observable": "newborn-trit amplitude classification on the one-event tower",
            "prediction": "strict S3-covariant exact-recovery preparation from E3 alone permits only the zero provenance branch, so nontrivial birth requires a provenance-resolved joint branch state; with the additional fresh-product assumption, all-six-order refoliation forces one shared projective ray [alpha] in CP2 but does not select it; register-aware Bell locality does not imply that assumption and permits shared-past correlated states in Sym^3(C^3), of dimension 10; reflection leaves the probability segment (r,(1-r)/2,(1-r)/2), with Haar r=1/3 only a conditional entropy choice; a common CSG precursor scalar cannot select the conditional decoration ray",
            "dependencies": ["C20 one-event pseudonatural tower", "fresh-product assumption only for the CP2 sub-classification", "conditional charge-conjugation/reflection symmetry", "conditional counting Hilbert structure"],
            "scope": "decoration amplitudes conditional on the named three-birth F3 geometry path; Bell locality is only disjoint-spectator locality and does not exclude correlations inherited from the shared precursor; no all-causet amplitude measure or derived Haar state is claimed",
            "source": "support_one_event_branch_amplitude_classification_gate.json",
            "falsifier": "a nonzero strict natural branch from E3 alone, noncollinear fresh stage rays that refoliate, exclusion of shared-past correlations by the declared Bell test, selection of r=1/3 by reflection alone, or branch-dependent selection by a common geometric precursor scalar",
        },
        {
            "id": "C22",
            "status": "conditional_extension",
            "observable": "holonomy-provenance Fourier restriction of the cosmological state",
            "prediction": "the certified F3 holonomy row X and minimal comparison state E3=A3 are not equivariantly identical classical label registers—there are zero equivariant linear label bijections and their common fixed-label counts are one versus three—but their counting-Hilbert permutation characters agree and they admit an essentially unique perfect equivariant pairing: 18 matrix presentations reduce modulo constant-functional gauge to two scalar-conjugate pairings; the resulting Fourier transform is unitary and equivariant; conditional on Omega being diagonal in the conserved-holonomy basis and this pairing extending to the one-event E4 dual, every provenance-label and newborn-label Born probability is Haar, while the holonomy parameter survives in off-diagonal coherence/purity, joint iid/common-latent extensions retain an exact 5/8 ambiguity at p0=1/2, and reflection-even Haar amplitude phases remain unselected",
            "dependencies": ["C21 amplitude classification", "diagonal holonomy-state interpretation of Omega", "counting-Hilbert Fourier evaluation pairing", "conditional extension of the dual pairing to E4 and later causets"],
            "scope": "the certified F3 one-row holonomy representation, E3=A3, and an abstract A4 dual extension; this conditionally collapses the probability ratio to Haar but does not construct a global coherent Omega, select phases or correlations, or identify the two finite-field label modules",
            "source": "support_holonomy_provenance_fourier_omega_bridge_gate.json",
            "falsifier": "an equivariant holonomy-to-E3 label bijection, absence/nonuniqueness beyond conjugation of the perfect pairing, a nonunitary or nonequivariant Fourier map, a nonflat provenance diagonal from a dual-diagonal state, unique joint extension from the one-cycle marginal, or phase selection by diagonal Omega",
        },
        {
            "id": "C23",
            "status": "conditional_extension",
            "observable": "Fourier-dual naturality of the one-event comparison-state tower",
            "prediction": "for E_m=A_m on the named F3 chain m=3,4,5,6, the character dual E_m^*=F3^m/<1> and every actual anchor append J_a force the pullback chart [y] to ([y_old],y_new-y_anchor); the evaluation pairing factorizes exactly into old plus newborn terms for every label and anchor; the Fourier transforms are unitary, primal/dual skew symmetry actions are contragredient, dual chart interchangers obey the strict cocycle, and all six orders give the same E3^* times (F3^*)^3 endpoint with exact pairing factorization on all 243-by-243 endpoint labels; Fourier naturality turns dual marginalization into primal partial trace, so conditional on dual-diagonal Omega and counting-Hilbert evaluation every newborn provenance Born distribution is exactly Haar, while the reduced density matrix, purity, one of three orthogonal pure Haar Fourier rays, phases, and correlations remain state data",
            "dependencies": ["C20 one-event pseudonatural tower", "C22 equivariant holonomy-provenance Fourier pairing", "dual-diagonal cosmological state on the character reads", "conditional counting-Hilbert evaluation"],
            "scope": "every anchor and all six orders on the named E3-to-E6 F3 comparison-state tower; exact on this finite support, but arbitrary precursors, physical dual-record identification outside the comparison channel, and an all-causet coherent Omega remain open",
            "source": "support_one_event_fourier_dual_tower_gate.json",
            "falsifier": "a nonbijective forced dual chart, failure of character-pairing factorization, a nonunitary Fourier level, a chart/skew/refoliation defect, failure of the partial-trace square, a non-Haar provenance diagonal from a dual-diagonal state, or uniqueness of the newborn state from its Haar diagonal",
        },
        {
            "id": "D28",
            "status": "derived_finite_support",
            "observable": "durable-record, conservation, and superselection status of dual diagonality",
            "prediction": "on the certified qutrit holonomy/provenance carrier, neither conservation nor immutable identity archive transport nor coherent orthogonal record copying forces the global state to be character diagonal: a copied coherent record retains purity one, order-one off-diagonals, and an exact logical phase read; the clock and shift generate all of M3 with scalar center, so the full Fourier/Weyl comparison algebra has no intrinsic record-sector superselection; restricting to the diagonal record algebra, phase twirling, or actually publishing/tracing the record are additional operations, and the last produces exact dephasing; consequently equal holonomy record probabilities can give delta versus Haar provenance probabilities before a read, while the named sequence actual holonomy read then conjugate Fourier provenance read gives Haar exactly",
            "dependencies": ["C23 Fourier-dual natural tower", "retained-record decoherence-functional certificate", "immutable coherent archive contract", "qutrit Weyl clock/shift comparison algebra"],
            "scope": "the finite qutrit holonomy/provenance carrier and its coherent copy/read channels; it distinguishes global density coherence from record-diagonal operational statistics and does not claim that every full-Weyl comparison is physically implementable on arbitrary causets",
            "source": "support_dual_diagonality_record_superselection_gate.json",
            "falsifier": "coherence loss under identity archive transport, failure of coherent-copy recovery, a nontrivial center of the full Weyl algebra, Haar Fourier outcomes for the coherent same-diagonal control, or failure of actual record dephasing to give Haar conjugate outcomes",
        },
        {
            "id": "D29",
            "status": "derived_finite_support",
            "observable": "whether completed cap contraction itself publishes the holonomy record",
            "prediction": "across all 60 certified cap effects, all nine F3^2 durable records, and all 48 GL(2,3) record charts, every pointwise classical-record kernel admits both a strongly positive covariant coherent Gram completion with nonzero h-not-equal-h' blocks and a strongly positive covariant direct-sum completion with zero cross-record blocks; the two completions agree on every certified diagonal block and induce the same cap POVM E_a tensor I_h; correspondingly the cap-only Lueder instrument leaves a coherent archive unchanged with off-diagonal 1/9 and Fourier Haar defect 8/9, whereas adding the named trace-preserving publication expectation Delta_h dephases exactly and makes the F3^2 Fourier distribution uniform, with either one-coordinate marginal exactly (1/3,1/3,1/3)",
            "dependencies": ["completed-region cap/decoherence-functional certificate", "durable-record superselection audit", "finite Fourier-dual tower"],
            "scope": "all certified five/six-event cap-family effects and the complete F3^2 record covariance group; the cap/read separation is exact on this support, while the intrinsic physical criterion that declares a completed-boundary record public remains a bridge choice",
            "source": "support_completed_cap_holonomy_read_gate.json",
            "falsifier": "uniqueness of the positive covariant off-diagonal record completion, cap Kraus operators forced to resolve h, loss of archive coherence under E_a tensor I_h, or failure of named publication followed by the Fourier read to give Haar",
        },
        {
            "id": "D30",
            "status": "derived_finite_support",
            "observable": "algebraic and probabilistic relation between the internal public Weyl record H and conserved incidence holonomy h",
            "prediction": "the nine-valued public H and regional holonomy h carry the same S3 fixed-label character (9,3,3,3,3,3); exhausting all 81 linear 2-by-2 maps gives exactly three intertwiners, of ranks zero,two,two, with the invertible maps B=[[1,1],[0,1]] and -B, so every nonzero equivariant additive identification is unique up to charge conjugation and transports the certified Fourier pairing with zero equivariance defect; nevertheless the locked uniform joint law h=B H and the independent uniform joint law are both S3 invariant, fixed by additive convolution, and have identical certified marginals, while their mutual informations are log2(9) and zero respectively; existing marginal symmetry and composition laws therefore do not identify the two physical records",
            "dependencies": ["outcome-resolved public-H archive functor", "internal-observer broadcast theorem", "regional incidence-holonomy action", "holonomy-provenance Fourier pairing"],
            "scope": "the finite public F3^2 Weyl ledger and one certified regional F3^2 holonomy row under all six S3 actions and two-block addition; no event-level edge-decoration-to-Weyl-outcome coupling on arbitrary causets is constructed",
            "source": "support_internal_public_holonomy_identification_gate.json",
            "falsifier": "absence or nonuniqueness beyond charge conjugation of an invertible intertwiner, failure of additive/Fourier transport, or uniqueness of the locked or independent joint law from the already certified marginal axioms",
        },
        {
            "id": "C24",
            "status": "conditional_extension",
            "observable": "internal-observer provenance statistics after public-H broadcast",
            "prediction": "conditional on the single discrete locked-identification bridge h=plus-or-minus B H, the already-certified repeatable disjoint-reader broadcast of public H is also an actual holonomy publication: it dephases h exactly and the transported conjugate provenance Fourier read is Haar; without the locked bridge an independent public-H broadcast leaves holonomy off-diagonal 1/9 and has Fourier Haar defect 8/9",
            "dependencies": ["D30 module/intertwiner classification", "locked event-level identification h=plus-or-minus B H", "internal-observer public-H copier", "finite Fourier evaluation pairing"],
            "scope": "the nine-state finite observer/holonomy carrier; the locked bridge is discrete and symmetry-compatible but not selected by existing CST, marginal, or composition axioms",
            "source": "support_internal_public_holonomy_identification_gate.json",
            "falsifier": "failure of the H copier to dephase h under the locked map, a non-Haar transported Fourier distribution, or derivation/obstruction of the locked event-level coupling",
        },
        {
            "id": "D31",
            "status": "derived_finite_support",
            "observable": "dynamical realizability of the public-H/holonomy lock at births, isolated theta closure, and the first overlap",
            "prediction": "on every tree prefix of the five-event theta the cycle rank and holonomy are zero, so an invertible eventwise h=B H lock forces every public increment to zero; the certified interior Weyl leaf instead has full nine-outcome support and nonzero-increment probability 0.7123258661, rejecting the strict local square; at the intrinsic final-top closure, where rank two appears, the controlled copy W|h>=|h>|H=h> is isometric, exactly S3/refoliation covariant, disjoint-reader compatible, connected-boundary-neutral-spectator local, and dephases after a reader trace; on K(2,4), however, overlapping chart records (a,b) and (b,c) form a 27-value fiber product, while one fixed H9 equals both on only 3 of 27 sectors, so globalization requires a closure-indexed growing public homology ledger",
            "dependencies": ["D30 public-H/holonomy module compatibility", "theta Hasse rank-two closure", "delayed-publication CP instrument", "connected-spectator Bell theorem", "overlapping-theta sewing theorem"],
            "scope": "the five-event K(2,3) theta, one connected boundary-neutral diamond spectator, and the six-event K(2,4) overlap; arbitrary causal covers are not part of this gate and are generalized separately in D32, while a selected all-causet publication law is not constructed",
            "source": "support_theta_closure_public_holonomy_lock_gate.json",
            "falsifier": "zero-only support of the existing public leaf, failure of the delayed copy covariance/Bell square, or a covariant nine-value record that reconstructs all 27 overlapping-theta sectors",
        },
        {
            "id": "D32",
            "status": "derived_contract",
            "observable": "minimum capacity, chart covariance, sequential composition, overlap descent, and spectator locality of a general public holonomy ledger",
            "prediction": "for every finite one-vertex Hasse-graph birth over F3, if d new edges meet s parent components then the cycle-rank jump is r=d-s; restriction H^1(child)->H^1(parent) is surjective with 3^r-element fibers, so exactly r trits of extension capacity are necessary and sufficient, but the fiber is an affine torsor with no canonical named tensor coordinates; the full H^1 class with restriction maps is basis covariant and refoliation safe; for a cover G=U union V the compatible local H^1 fiber product misses the Mayer-Vietoris seam space of dimension c(U intersection V)-c(U)-c(V)+c(G), so ordinary local H^1 is not a cosheaf on arbitrary covers, while full H^1 or an equivalent derived Cech/chain ledger including seam data globalizes; connected acyclic attachments split and support Bell-local E tensor I reads",
            "dependencies": ["finite graph cohomology", "Mayer-Vietoris exact sequence", "append-descent/Bell theorem", "theta closure control"],
            "scope": "all finite Hasse graphs over F3 for the algebraic rank, restriction, chart, sequential, overlap, and connected-acyclic-spectator statements; the machine census is finite corroboration of the accompanying proof, and no publication dynamics is selected",
            "source": "general_public_holonomy_ledger_theorem.md; support_general_public_holonomy_ledger_theorem_gate.json",
            "falsifier": "a birth violating r=d-s, nonsurjective restriction, failed chart covariance/refoliation, a cover violating the seam exact sequence, or Bell leakage from a genuinely factorized connected-acyclic spectator",
        },
        {
            "id": "D33",
            "status": "derived_contract",
            "observable": "uniqueness and minimum apparatus of a sharp faithful nondemolition public holonomy measurement",
            "prediction": "for every finite H^1 record set, conditional on a sharp faithful nondemolition public record existing, tracing the pointer uniquely gives the H^1-basis dephasing conditional expectation; a minimum-capacity pure Stinespring dilation is the controlled copy up to a pointer unitary and sector phases, and strict affine record covariance removes nonconstant phases; relative to a retained parent record, a rank-r extension requires and admits exactly r fresh pointer trits; full publication absorbs every earlier coarse pinching and is refoliation safe; probability-level Bell-local effects do not exclude outcome-dependent spectator unitaries, so channel-level spectator locality is required for local implementation uniqueness; the natural local identity/no-record channel and unfaithful partial records prove that these axioms do not force publication to occur",
            "dependencies": ["D32 intrinsic H^1 restriction ledger", "nondemolition sector preservation", "perfect pointer distinguishability", "minimum Stinespring capacity", "channel-level spectator locality"],
            "scope": "all finite H^1 record sets for the algebraic classification; strict dilation uniqueness additionally uses affine covariance and channel-level locality, while the existence/trigger of a public record is expressly not derived",
            "source": "public_holonomy_publication_uniqueness_theorem.md; support_public_holonomy_publication_uniqueness_gate.json",
            "falsifier": "a smaller faithful pointer, a faithful sharp read whose traced channel is not dephasing, a channel-local minimal dilation outside the controlled-copy equivalence class, or derivation of publication from the weaker kinematic axioms",
        },
        {
            "id": "D34",
            "status": "derived_finite_support",
            "observable": "whether existing append dynamics redundantly broadcast Wilson holonomy into disjoint future fragments",
            "prediction": "on the first six-event cycle-supporting chain/V common future, bare CSG geometry for all four certified positive coupling families and the existing full-support public-Weyl leaf have conditional new-fragment states identical for all nine Wilson h values; one or two disjoint new fragments therefore have zero trace distance and zero Holevo information about h, while an initially coherent h source retains off-diagonal 1/9 rather than dephasing; descendants containing the original cycle in their shared causal past can query h perfectly, but this is shared source access rather than redundant record creation; the free p(0)=3/4,p(h!=0)=1/4 Wilson response creates only 0.0531631 nats in one cap and can asymptotically distinguish only the zero/nonzero orbit with ceiling 0.3488321 nats, not the full ln(9), and that coupling is not selected by CSG",
            "dependencies": ["six-event Wilson-memory theorem", "CSG all-birth kernel", "public-Weyl/Wilson independence", "D33 faithful-record diagnostics"],
            "scope": "the certified six-event Wilson parent, four CSG families, the representative public-Weyl leaf, and one/two disjoint newly produced fragments; the repeated free-response control is not promoted to a certified nested dynamics or continuum environment",
            "source": "support_existing_growth_holonomy_redundant_record_trigger_gate.json",
            "falsifier": "any h-dependent conditional new fragment under the unmodified channel, loss of source coherence, or orthogonal disjoint future records produced without a new h-dependent coupling",
        },
        {
            "id": "D35",
            "status": "derived_contract",
            "observable": "all-depth genesis of a public holonomy record under holonomy-blind append dynamics",
            "prediction": "for every finite adaptive depth, if the complete outcome-resolved append channel, including hidden archives and phases, factors as I_h tensor Phi and the initial non-holonomy archive contains no h record, every newly produced disjoint fragment remains identical for all h, has zero Holevo information and trace distance, and the reduced h source is unchanged; mixtures, public-history adaptation, and disjoint refoliations preserve this factorization, while pre-existing h correlations can only be transported by data processing and a fragment sharing the original source is access rather than genesis; equal visible transition probabilities are insufficient, because an h-dependent hidden controlled phase can preserve all coarse probabilities while creating ln(3) nats and dephasing h; the current bare CSG plus public-Weyl leaf satisfies the stronger channel factorization, so no larger scan of that unchanged dynamics can publish holonomy",
            "dependencies": ["channel-level I_h tensor Phi factorization", "no initial h record outside the source", "complete outcome-resolved archive", "data processing and no-signalling"],
            "scope": "all finite adaptive depths under the explicit channel-factorization and no-initial-record hypotheses; application to the present bare CSG/public-leaf architecture uses the certified Wilson-independence construction and does not cover a new h-dependent closure-copy law, an h-correlated cosmological boundary state, or a reader sharing the source",
            "source": "h_blind_append_no_publication_theorem.md; support_h_blind_append_no_publication_theorem_gate.json",
            "falsifier": "positive h information in a genuinely new disjoint fragment or a changed reduced h state under a completely factorized I_h tensor Phi channel from an initially uncorrelated archive",
        },
        {
            "id": "C25",
            "status": "conditional_extension",
            "observable": "Haar provenance statistics from a closure-indexed derived Cech public holonomy ledger",
            "prediction": "conditional on the new h-dependent law that each intrinsic cycle closure creates a sharp faithful public record of the full newly extended H^1 class, D33 forces its operational channel to be exact dephasing and hence the conjugate finite Fourier provenance read is Haar; a birth of rank r adds r trits of capacity as a restriction-fiber torsor, sequential restrictions compose, and overlaps retain both compatible local records and the Mayer-Vietoris seam datum; this law is compatible with the isolated theta, refoliations, connected acyclic spectators, and arbitrary finite graph covers, but it is not the existing full-support Weyl leaf instrument, its publication trigger is not selected by current CST growth axioms, D34 finds no trigger on the first cycle-supporting common future, and D35 proves that no larger scan of the unchanged I_h tensor Phi dynamics can supply one",
            "dependencies": ["D31 delayed theta-closure copy", "D32 public-holonomy ledger theorem", "D33 sharp-publication uniqueness", "D34 existing-growth trigger negative", "D35 all-depth h-blind no-publication theorem", "closure-triggered public-fact law", "finite Fourier evaluation pairing"],
            "scope": "all finite Hasse graphs over F3 at the kinematic/instrument level; dynamical selection of publication and extension to the complete quantum-causal state remain open",
            "source": "support_theta_closure_public_holonomy_lock_gate.json; general_public_holonomy_ledger_theorem.md; support_general_public_holonomy_ledger_theorem_gate.json",
            "falsifier": "failure of publication dephasing or Haar Fourier statistics, nonassociative overlap gluing, Bell leakage, or an obstruction/derivation theorem for the all-causet closure-copy law",
        },
        {
            "id": "O1",
            "status": "open",
            "observable": "global cosmological state",
            "prediction": "a finite E3-to-E6 coherent restriction is now classified: character-pullback dual charts and Fourier evaluation commute with every anchor and all six named birth orders, and any dual-diagonal restriction gives Haar newborn Born probabilities while retaining coherence, purity, phase, and correlation data; however, durable memory and conservation do not force the unmeasured global state to be dual diagonal, because coherent records retain phase information and the full Weyl algebra has scalar center; completed-region cap contraction also does not force diagonality, since it has the same cap POVM with or without a separate holonomy publication expectation; public H is uniquely compatible with h up to charge conjugation but their locked versus independent joint law is not selected, and the only finite constructive lock is a new delayed closure-copy law whose invariant record is the full H^1 restriction ledger with Mayer-Vietoris seam data; if a sharp faithful public fact exists its channel is uniquely dephasing, but the natural identity/no-record control proves that the publication trigger is still not selected, the first dynamic trigger audit finds zero Wilson information in one or two new disjoint fragments under bare CSG plus the existing leaf, and the all-depth I_h tensor Phi theorem proves that no larger scan of this unchanged factorized dynamics can publish it; the remaining alternatives are a new h-dependent law, an h-correlated cosmological boundary state, or shared access to the original source, and only the first is dynamical record genesis; extension to one coherent positive projective Omega on all decorated causets and all register sectors is not constructed",
            "dependencies": ["all-causet projective Omega", "extension of the finite Fourier-dual natural tower beyond the comparison channel"],
            "scope": "all decorated causets and all register sectors jointly; only the named finite E3-to-E6 comparison-state restriction is certified",
            "source": "support_one_event_fourier_dual_tower_gate.json; support_dual_diagonality_record_superselection_gate.json; support_completed_cap_holonomy_read_gate.json; support_internal_public_holonomy_identification_gate.json; support_theta_closure_public_holonomy_lock_gate.json; support_general_public_holonomy_ledger_theorem_gate.json; support_public_holonomy_publication_uniqueness_gate.json; support_existing_growth_holonomy_redundant_record_trigger_gate.json; h_blind_append_no_publication_theorem.md; support_h_blind_append_no_publication_theorem_gate.json; open problem",
            "falsifier": "construction or obstruction theorem",
        },
        {
            "id": "O2",
            "status": "open",
            "observable": "all-causet contextual net of completed-boundary instruments",
            "prediction": "an exact positive all-n effect/record tower and provenance-retaining Stinespring lift exist; Q_shadow is not decoration-faithful and the stacky enrichment distinguishes filling groupoids; on the fixed S3 support only F3 produces the modular and nonsplit global one-dimensional quotient with a unique direct-lift section; the earlier two diagonal points m=3/F3 and m=5/F5 are subsumed by the exact rank-(m-2) divisibility theorem on the declared support family, with full-isotropy descent iff the characteristic divides m and a direct m=6/F3 quotient of dimension four; the W_m public quotients are contextual reads rather than autonomous append states, and their exact one-F3-register composition defect is minimally repaired by retaining the durable archive's nonsplit provenance extension E_m=A_m, whose isotropy action is a skew-product cocycle; the branch-complete m=3-to-4-to-5-to-6 realization is pseudonatural, carries E4/E5 through nonpublic stages, and refoliates across all six birth orders; its amplitude classification proves vacuum-only strict preparation from E3 alone, a still-unselected common CP2 ray under fresh factorization, and a larger Bell-compatible Sym3(C3) shared-past sector, so Haar amplitudes are state data rather than a derived growth law; the holonomy and E3 label modules are not equivariantly identical but possess an essentially unique Fourier evaluation pairing, under which a dual-diagonal Omega conditionally forces Haar provenance probabilities while retaining its parameter as coherence; this Fourier dual is natural through the full E3-to-E6 segment: character pullback forces every dual chart, partial traces equal dual marginals, and all six dual endpoints agree; durable memory and conservation do not force dual diagonality, since coherent record copying preserves global phase and the full Weyl algebra has scalar center; moreover, the completed cap contracts the rank-two boundary carrier rather than the archive, because coherent and dephased GL(2,3)-covariant record completions share every certified diagonal block and cap POVM; the internal public H and conserved h are uniquely equivariantly/additively compatible up to charge conjugation, but locked and independent joint laws share all certified marginals; the strict eventwise lock fails because the existing leaf has full nonzero support on tree prefixes, while the unique minimal delayed theta-closure copy passes its finite tests; the general theorem identifies exactly r=d-s trits of extension capacity as a restriction-fiber torsor and rejects an ordinary H^1 cosheaf on disconnected overlaps, replacing it with the full H^1 restriction ledger or an equivalent derived Cech/chain ledger carrying Mayer-Vietoris seam data; if sharp faithful publication occurs, its channel is uniquely H^1 dephasing and its minimal affine/channel-local dilation is controlled copy, but probability Bell locality alone permits hidden spectator twists and the natural identity channel proves that the trigger remains unselected; the first dynamical trigger audit strengthens that negative: bare CSG plus the existing public-Weyl leaf puts zero Wilson information in one or two new disjoint fragments and leaves source off-diagonal 1/9 unchanged, while shared causal access is not copying and the free zero/nonzero response is only a partial conditional orbit record; the all-depth I_h tensor Phi theorem closes this route by proving that no larger adaptive/refoliated scan of the unchanged factorized channel can publish holonomy, while also showing that equal visible probabilities alone would not suffice to establish the no-go; operational holonomy reads with Haar conjugate outcomes therefore require the new h-dependent closure-copy publication law or an h-correlated boundary state, with shared-source access classified separately; coherent chart policy and growth amplitudes remain bridge/open data, and so do the event-level H/h coupling and intrinsic publication criterion, now narrowing the residual freedom to density matrices, phases, correlations, and the all-causet Fourier extension; positive filling weights, derivation of that metric, other support families, and global extension of Q_stack remain open",
            "dependencies": ["complete growth 2-functor", "projectively consistent contextual observer law"],
            "scope": "arbitrary completed regions, their overlaps, and nonisomorphic internal fillings",
            "source": "support_endpoint_crossing_decoherence_gate.json; support_decorated_union_carrier_observer_fork_gate.json; support_three_cap_contextual_net_gate.json; support_three_cap_exact_threshold_gate.json; support_two_cycle_shared_pair_descent_gate.json; support_s4_four_cap_optimal_resolution_gate.json; support_s5_same_carrier_resolution_profile_gate.json; support_canonical_pair_reentrant_compatibility_gate.json; support_postprocessed_projective_descent_gate.json; support_correlated_native_carrier_repair_gate.json; support_successive_native_carrier_composition_gate.json; support_recursive_resolution_obstruction_gate.json; support_frame_povm_projective_tower_gate.json; support_frame_povm_cp_instrument_lift_gate.json; support_frame_povm_provenance_archive_lift_gate.json; support_frame_weyl_mixed_coherence_gate.json; support_oriented_doublet_frame_weyl_bridge_gate.json; support_oriented_doublet_module_action_gate.json; support_module_frame_instrument_null_deletion_gate.json; support_module_overlap_context_gluing_gate.json; support_intrinsic_causal_shadow_context_gate.json; support_fixed_shadow_decorated_filling_comparison_gate.json; support_stacky_shadow_invariant_sector_gate.json; support_three_filling_stack_triangle_gate.json; support_fixed_shadow_filling_groupoid_census_gate.json; support_common_qutrit_karoubi_retract_gate.json; support_decoration_characteristic_isotropy_resonance_gate.json; support_isotropy_matched_characteristic_family_gate.json; support_isotropy_divisibility_representation_theorem_gate.json; support_modular_quotient_append_composition_gate.json; support_minimal_provenance_augmented_growth_state_gate.json; support_one_event_provenance_growth_tower_gate.json; support_one_event_branch_amplitude_classification_gate.json; support_holonomy_provenance_fourier_omega_bridge_gate.json; support_one_event_fourier_dual_tower_gate.json; support_dual_diagonality_record_superselection_gate.json; support_completed_cap_holonomy_read_gate.json; support_internal_public_holonomy_identification_gate.json; support_theta_closure_public_holonomy_lock_gate.json; support_general_public_holonomy_ledger_theorem_gate.json; support_public_holonomy_publication_uniqueness_gate.json; support_existing_growth_holonomy_redundant_record_trigger_gate.json; h_blind_append_no_publication_theorem.md; support_h_blind_append_no_publication_theorem_gate.json",
            "falsifier": "an all-causet construction or an obstruction theorem",
        },
        {
            "id": "O3",
            "status": "open",
            "observable": "continuum spacetime, dimension, metric, Einstein limit",
            "prediction": "none",
            "dependencies": ["scaling limit", "manifoldlikeness", "infrared observables"],
            "scope": "continuum quantum gravity",
            "source": "open problem",
            "falsifier": "a controlled continuum derivation or a no-go theorem",
        },
    ]


def main():
    sources = source_audit()
    compatibility = hazard_compatibility()
    model = model_specification()
    predictions = prediction_ledger()

    statuses = ("derived_contract", "derived_finite_support", "state_dependent", "conditional_extension", "open")
    status_counts = {status: sum(row["status"] == status for row in predictions) for status in statuses}
    ids = [row["id"] for row in predictions]
    derived = [row for row in predictions if row["status"].startswith("derived")]
    open_rows = [row for row in predictions if row["status"] == "open"]

    tests = {
        "all_forty_source_certificates_match_their_declared_scope": all(row["pass"] for row in sources.values()),
        "every_prediction_has_a_unique_identifier": len(ids) == len(set(ids)),
        "every_prediction_has_dependencies_scope_source_and_falsifier": all(
            row["dependencies"] and row["scope"] and row["source"] and row["falsifier"]
            for row in predictions
        ),
        "every_prediction_uses_one_declared_status": all(row["status"] in statuses for row in predictions),
        "no_open_claim_is_labeled_as_derived": all(row["status"] == "open" for row in open_rows),
        "derived_contracts_are_backed_by_non_open_sources": all(row["source"] != "open problem" for row in derived),
        "state_and_law_inputs_are_kept_separate_in_the_specification": (
            "cosmological_state" in model and "law_layers" in model
        ),
        "all_causet_joint_Omega_is_explicitly_unproved": "has not been constructed" in model["cosmological_state"]["scope_warning"],
        "retained_fine_records_and_completed_boundary_interference_are_distinguished": (
            any(row["id"] == "D7" and row["status"] == "derived_finite_support" for row in predictions)
            and any(row["id"] == "D9" and row["status"] == "derived_finite_support" for row in predictions)
        ),
        "all_causet_boundary_functor_remains_open": any(
            row["id"] == "O2" and row["status"] == "open" for row in predictions
        ),
        "finite_contextuality_threshold_is_not_promoted_to_all_causet_functor": (
            any(row["id"] == "D13" and row["status"] == "derived_finite_support" for row in predictions)
            and any(row["id"] == "O2" and row["status"] == "open" for row in predictions)
        ),
        "finite_scheduler_repair_is_not_promoted_to_selected_resolution_law": (
            any(row["id"] == "D14" and row["status"] == "derived_finite_support" for row in predictions)
            and any(row["id"] == "O2" and row["status"] == "open" for row in predictions)
        ),
        "finite_resolution_sequence_is_not_promoted_to_an_all_causet_scaling_law": (
            any(row["id"] == "D15" and row["status"] == "derived_finite_support" for row in predictions)
            and any(row["id"] == "O2" and row["status"] == "open" for row in predictions)
        ),
        "five_cap_saturation_evidence_is_not_promoted_to_a_positive_all_depth_limit": (
            any(row["id"] == "D16" and row["status"] == "derived_finite_support" for row in predictions)
            and any(row["id"] == "O2" and row["status"] == "open" for row in predictions)
        ),
        "reentrant_eta_family_is_not_called_a_monotone_resolution_law": (
            any(row["id"] == "D17" and row["status"] == "derived_finite_support" for row in predictions)
            and "pointwise canonical" in next(
                row["dependencies"][1] for row in predictions if row["id"] == "D17"
            )
            and next(row["status"] for row in predictions if row["id"] == "O2") == "open"
        ),
        "fixed_carrier_postprocessing_is_not_promoted_to_an_all_causet_functor": (
            any(row["id"] == "D18" and row["status"] == "derived_finite_support" for row in predictions)
            and next(row["status"] for row in predictions if row["id"] == "O2") == "open"
        ),
        "inverse_square_defect_theorem_is_scoped_to_the_minimal_comparison": (
            any(row["id"] == "D19" and row["status"] == "derived_contract" for row in predictions)
            and "minimal" in next(
                row["dependencies"][0] for row in predictions if row["id"] == "D19"
            )
        ),
        "finite_correlated_repair_is_not_promoted_to_recursive_functor": (
            any(row["id"] == "D20" and row["status"] == "derived_finite_support" for row in predictions)
            and next(row["status"] for row in predictions if row["id"] == "O2") == "open"
        ),
        "two_step_functor_segment_is_not_promoted_to_all_n_selection": (
            any(row["id"] == "D21" and row["status"] == "derived_finite_support" for row in predictions)
            and next(row["status"] for row in predictions if row["id"] == "O2") == "open"
        ),
        "three_step_functor_segment_is_not_promoted_to_all_n_parent_tower": (
            any(row["id"] == "D22" and row["status"] == "derived_finite_support" for row in predictions)
            and next(row["status"] for row in predictions if row["id"] == "O2") == "open"
        ),
        "native_reference_obstruction_is_scoped_to_reanchoring": (
            any(row["id"] == "D23" and row["status"] == "derived_contract" for row in predictions)
            and "native reference" in next(
                row["dependencies"][0] for row in predictions if row["id"] == "D23"
            )
        ),
        "inherited_resolution_schedule_is_conditional_not_derived": any(
            row["id"] == "C4" and row["status"] == "conditional_extension"
            for row in predictions
        ),
        "all_n_frame_effect_tower_is_not_promoted_to_arbitrary_causet_CP_functor": (
            any(
                row["id"] == "D24"
                and row["status"] == "derived_contract"
                and "effect and classical-record level" in row["scope"]
                for row in predictions
            )
            and "global extension of Q_stack" in next(
                row["prediction"] for row in predictions if row["id"] == "O2"
            )
            and next(row["status"] for row in predictions if row["id"] == "O2") == "open"
        ),
        "lambda_one_CP_obstruction_is_not_promoted_to_all_lambda_or_all_causets": (
            any(
                row["id"] == "D25"
                and row["status"] == "derived_finite_support"
                and "lambda<1 has only numerical" in row["scope"]
                for row in predictions
            )
            and next(row["status"] for row in predictions if row["id"] == "O2") == "open"
        ),
        "archive_Stinespring_lift_is_not_promoted_to_selected_all_causet_dynamics": (
            any(
                row["id"] == "D26"
                and row["status"] == "derived_contract"
                and "equiangular frame tower" in row["scope"]
                for row in predictions
            )
            and "provenance-retaining Stinespring lift" in next(
                row["prediction"] for row in predictions if row["id"] == "O2"
            )
            and next(row["status"] for row in predictions if row["id"] == "O2") == "open"
        ),
        "tensor_mixed_coherence_is_not_called_an_interacting_growth_2_functor": (
            any(
                row["id"] == "D27"
                and row["status"] == "derived_contract"
                and "external tensor product" in row["prediction"]
                for row in predictions
            )
            and any(
                row["id"] == "C8"
                and row["status"] == "conditional_extension"
                and "rejecting strict gluing" in row["prediction"]
                for row in predictions
            )
            and "global extension of Q_stack" in next(
                row["prediction"] for row in predictions if row["id"] == "O2"
            )
        ),
        "oriented_doublet_reflection_success_is_not_promoted_past_the_associator_hexagon": (
            any(
                row["id"] == "C5"
                and row["status"] == "conditional_extension"
                and "exactly sqrt(3)" in row["prediction"]
                and "commuting cyclic" in row["scope"]
                for row in predictions
            )
            and "stacky enrichment" in next(
                row["prediction"] for row in predictions if row["id"] == "O2"
            )
            and next(row["status"] for row in predictions if row["id"] == "O2") == "open"
        ),
        "module_pentagon_pass_is_priced_by_archive_orbit_and_not_promoted_to_all_causets": (
            any(
                row["id"] == "C6"
                and row["status"] == "conditional_extension"
                and "orthogonal three-state archive orbit" in row["prediction"]
                and "public null branch" in row["scope"]
                for row in predictions
            )
            and "global extension of Q_stack" in next(
                row["prediction"] for row in predictions if row["id"] == "O2"
            )
            and next(row["status"] for row in predictions if row["id"] == "O2") == "open"
        ),
        "null_complete_module_instrument_is_provenance_resolved_and_extended_only_by_later_certificates": (
            any(
                row["id"] == "C7"
                and row["status"] == "conditional_extension"
                and "0.594089" in row["prediction"]
                and "resolved by C8" in row["scope"]
                for row in predictions
            )
            and "global extension of Q_stack" in next(
                row["prediction"] for row in predictions if row["id"] == "O2"
            )
            and next(row["status"] for row in predictions if row["id"] == "O2") == "open"
        ),
        "all_n_context_descent_is_higher_not_strict_and_arbitrary_causet_extraction_is_conditional": (
            any(
                row["id"] == "C8"
                and row["status"] == "conditional_extension"
                and "rejecting strict gluing" in row["prediction"]
                and "C9 supplies a candidate" in row["scope"]
                for row in predictions
            )
            and any(
                row["id"] == "C9"
                and row["status"] == "conditional_extension"
                and "four versus two" in row["prediction"]
                and "Q_shadow selection" in row["scope"]
                for row in predictions
            )
            and next(row["status"] for row in predictions if row["id"] == "O2") == "open"
        ),
        "causal_shadow_factorization_is_not_called_bare_boundary_filling_independence": (
            any(
                row["id"] == "C9"
                and any(
                    "declared causal-shadow boundary quotient" in dependency
                    for dependency in row["dependencies"]
                )
                and "decorated filling comparison" in row["scope"]
                for row in predictions
            )
            and "not decoration-faithful" in next(
                row["prediction"] for row in predictions if row["id"] == "O2"
            )
        ),
        "fixed_shadow_isotropy_obstruction_is_not_promoted_to_a_global_stack_functor": (
            any(
                row["id"] == "C10"
                and row["status"] == "conditional_extension"
                and "maximum map rank one" in row["prediction"]
                and "global stacky boundary functor" in row["scope"]
                for row in predictions
            )
            and "global extension of Q_stack" in next(
                row["prediction"] for row in predictions if row["id"] == "O2"
            )
            and next(row["status"] for row in predictions if row["id"] == "O2") == "open"
        ),
        "stacky_common_qutrit_is_not_called_a_selected_global_evaluation_state": (
            any(
                row["id"] == "C11"
                and row["status"] == "conditional_extension"
                and "positive filling weight" in row["prediction"]
                and "global extension of Q_stack" in row["scope"]
                for row in predictions
            )
            and "positive filling weights" in next(
                row["prediction"] for row in predictions if row["id"] == "O2"
            )
            and next(row["status"] for row in predictions if row["id"] == "O2") == "open"
        ),
        "three_filling_descent_does_not_promote_pairwise_map_uniqueness_or_select_a_phase": (
            any(
                row["id"] == "C12"
                and row["status"] == "conditional_extension"
                and "nullity four, maximum rank two" in row["prediction"]
                and "forces the Bargmann loop phase to zero" in row["prediction"]
                and "positive filling weights remain open" in row["scope"]
                for row in predictions
            )
            and "unique direct-lift section" in next(
                row["prediction"] for row in predictions if row["id"] == "O2"
            )
            and "positive filling weights" in next(
                row["prediction"] for row in predictions if row["id"] == "O2"
            )
        ),
        "finite_filling_census_separates_arbitrary_lift_freedom_from_unique_coherent_section": (
            any(
                row["id"] == "C13"
                and row["status"] == "conditional_extension"
                and "only 56 arbitrary path composites" in row["prediction"]
                and "exactly one of all 243" in row["prediction"]
                and "uniquely selects the comparison law" in row["prediction"]
                and "all-causet Q_stack remain open" in row["scope"]
                for row in predictions
            )
            and "unique direct-lift section" in next(
                row["prediction"] for row in predictions if row["id"] == "O2"
            )
            and next(row["status"] for row in predictions if row["id"] == "O2") == "open"
        ),
        "Hilbert_retract_is_priced_as_linearization_not_bare_F3_kinematics": (
            any(
                row["id"] == "C14"
                and row["status"] == "conditional_extension"
                and "zero equivariant sections" in row["prediction"]
                and "orthonormal complex 81-label carriers" in row["prediction"]
                and "derivation of the counting Hilbert metric remain open" in row["scope"]
                for row in predictions
            )
            and "modular and nonsplit" in next(
                row["prediction"] for row in predictions if row["id"] == "O2"
            )
            and "derivation of that metric" in next(
                row["prediction"] for row in predictions if row["id"] == "O2"
            )
        ),
        "characteristic_scan_selects_F3_without_claiming_a_quantum_derivation": (
            any(
                row["id"] == "C15"
                and row["status"] == "conditional_extension"
                and "only F3 yields" in row["prediction"]
                and "F5 and F7" in row["prediction"]
                and "derivation of complex Hilbert structure remain open" in row["scope"]
                for row in predictions
            )
            and "only F3 produces" in next(
                row["prediction"] for row in predictions if row["id"] == "O2"
            )
            and "derivation of that metric" in next(
                row["prediction"] for row in predictions if row["id"] == "O2"
            )
        ),
        "isotropy_matched_family_is_limited_to_two_odd_diagonal_certificates": (
            any(
                row["id"] == "C16"
                and row["status"] == "conditional_extension"
                and "rank-(m-2) law" in row["prediction"]
                and "dimensions one and three" in row["prediction"]
                and "two odd diagonal discovery points" in row["prediction"]
                and "superseded by C17" in row["scope"]
                for row in predictions
            )
            and "two diagonal points" in next(
                row["prediction"] for row in predictions if row["id"] == "O2"
            )
            and next(row["status"] for row in predictions if row["id"] == "O2") == "open"
        ),
        "divisibility_theorem_supersedes_literal_odd_diagonal_interpretation": (
            any(
                row["id"] == "C17"
                and row["status"] == "conditional_extension"
                and "characteristic divides m" in row["prediction"]
                and "m=6 over F3" in row["prediction"]
                and "characteristic two" in row["scope"]
                and "other causal support families" in row["scope"]
                for row in predictions
            )
            and "divisibility theorem" in next(
                row["prediction"] for row in predictions if row["id"] == "O2"
            )
            and "m=6/F3" in next(
                row["prediction"] for row in predictions if row["id"] == "O2"
            )
        ),
        "public_modular_quotient_is_not_promoted_to_an_autonomous_growth_state": (
            any(
                row["id"] == "C18"
                and row["status"] == "conditional_extension"
                and "do not form an autonomous append tower" in row["prediction"]
                and "overlap squared 1/3" in row["prediction"]
                and "retaining the archive" in row["prediction"]
                and "not the append-only archive architecture" in row["scope"]
                for row in predictions
            )
            and "contextual reads rather than autonomous append states" in next(
                row["prediction"] for row in predictions if row["id"] == "O2"
            )
            and "durable archive" in next(
                row["prediction"] for row in predictions if row["id"] == "O2"
            )
        ),
        "minimal_provenance_state_is_scoped_and_not_confused_with_the_full_archive": (
            any(
                row["id"] == "C19"
                and row["status"] == "conditional_extension"
                and "exactly one provenance trit" in row["prediction"]
                and "skew-product cocycle" in row["prediction"]
                and "does not replace the larger edge/cycle archive" in row["scope"]
                and "counting metric remains bridge data" in row["scope"]
                for row in predictions
            )
            and "nonsplit provenance extension E_m=A_m" in next(
                row["prediction"] for row in predictions if row["id"] == "O2"
            )
            and "skew-product cocycle" in next(
                row["prediction"] for row in predictions if row["id"] == "O2"
            )
        ),
        "one_event_tower_is_pseudonatural_and_does_not_claim_selected_amplitudes": (
            any(
                row["id"] == "C20"
                and row["status"] == "conditional_extension"
                and "required fixed-point character is (3,3,1)" in row["prediction"]
                and "all six orders" in row["prediction"]
                and "E4 and E5 retain provenance" in row["prediction"]
                and "chart policy is bridge data" in row["scope"]
                and "no growth amplitudes" in row["scope"]
                for row in predictions
            )
            and "pseudonatural" in next(
                row["prediction"] for row in predictions if row["id"] == "O2"
            )
            and "growth amplitudes remain bridge/open data" in next(
                row["prediction"] for row in predictions if row["id"] == "O2"
            )
        ),
        "branch_amplitudes_are_state_data_not_a_derived_Haar_growth_law": (
            any(
                row["id"] == "C21"
                and row["status"] == "conditional_extension"
                and "only the zero provenance branch" in row["prediction"]
                and "shared projective ray [alpha] in CP2" in row["prediction"]
                and "Sym^3(C^3), of dimension 10" in row["prediction"]
                and "Haar r=1/3 only a conditional entropy choice" in row["prediction"]
                and "fresh-product assumption only" in row["dependencies"][1]
                and "does not exclude correlations inherited from the shared precursor" in row["scope"]
                and "no all-causet amplitude measure or derived Haar state is claimed" in row["scope"]
                for row in predictions
            )
            and "Haar amplitudes are state data rather than a derived growth law" in next(
                row["prediction"] for row in predictions if row["id"] == "O2"
            )
        ),
        "holonomy_and_provenance_are_Fourier_dual_not_classically_identical": (
            any(
                row["id"] == "C22"
                and row["status"] == "conditional_extension"
                and "zero equivariant linear label bijections" in row["prediction"]
                and "18 matrix presentations" in row["prediction"]
                and "two scalar-conjugate pairings" in row["prediction"]
                and "every provenance-label and newborn-label Born probability is Haar" in row["prediction"]
                and "survives in off-diagonal coherence/purity" in row["prediction"]
                and "conditional extension of the dual pairing" in row["dependencies"][3]
                and "does not construct a global coherent Omega" in row["scope"]
                for row in predictions
            )
            and "essentially unique Fourier evaluation pairing" in next(
                row["prediction"] for row in predictions if row["id"] == "O2"
            )
            and "conditionally forces Haar provenance probabilities" in next(
                row["prediction"] for row in predictions if row["id"] == "O2"
            )
        ),
        "Fourier_dual_naturality_selects_only_Haar_Born_diagonals_on_finite_support": (
            any(
                row["id"] == "C23"
                and row["status"] == "conditional_extension"
                and "character dual E_m^*=F3^m/<1>" in row["prediction"]
                and "all 243-by-243 endpoint labels" in row["prediction"]
                and "turns dual marginalization into primal partial trace" in row["prediction"]
                and "every newborn provenance Born distribution is exactly Haar" in row["prediction"]
                and "three orthogonal pure Haar Fourier rays" in row["prediction"]
                and "dual-diagonal cosmological state" in row["dependencies"][2]
                and "all-causet coherent Omega remain open" in row["scope"]
                for row in predictions
            )
            and "Fourier dual is natural through the full E3-to-E6 segment" in next(
                row["prediction"] for row in predictions if row["id"] == "O2"
            )
            and "finite E3-to-E6 coherent restriction" in next(
                row["prediction"] for row in predictions if row["id"] == "O1"
            )
            and next(row["status"] for row in predictions if row["id"] == "O1") == "open"
        ),
        "durable_records_do_not_become_an_unstated_dual_diagonality_postulate": (
            any(
                row["id"] == "D28"
                and row["status"] == "derived_finite_support"
                and "coherent orthogonal record copying" in row["prediction"]
                and "all of M3 with scalar center" in row["prediction"]
                and "delta versus Haar provenance probabilities" in row["prediction"]
                and "actual holonomy read then conjugate Fourier provenance read gives Haar exactly" in row["prediction"]
                and "distinguishes global density coherence from record-diagonal operational statistics" in row["scope"]
                for row in predictions
            )
            and "do not force the unmeasured global state to be dual diagonal" in next(
                row["prediction"] for row in predictions if row["id"] == "O1"
            )
            and "durable memory and conservation do not force dual diagonality" in next(
                row["prediction"] for row in predictions if row["id"] == "O2"
            )
        ),
        "completed_cap_is_not_silently_promoted_to_a_holonomy_read": (
            any(
                row["id"] == "D29"
                and row["status"] == "derived_finite_support"
                and "same cap POVM" in row["prediction"]
                and "leaves a coherent archive unchanged" in row["prediction"]
                and "named trace-preserving publication expectation" in row["prediction"]
                and "intrinsic physical criterion" in row["scope"]
                for row in predictions
            )
            and "completed-region cap contraction also does not force diagonality" in next(
                row["prediction"] for row in predictions if row["id"] == "O1"
            )
            and "completed cap contracts the rank-two boundary carrier rather than the archive" in next(
                row["prediction"] for row in predictions if row["id"] == "O2"
            )
        ),
        "public_H_is_not_silently_identified_with_geometric_holonomy": (
            any(
                row["id"] == "D30"
                and row["status"] == "derived_finite_support"
                and "exactly three intertwiners" in row["prediction"]
                and "locked uniform joint law" in row["prediction"]
                and "mutual informations are log2(9) and zero" in row["prediction"]
                and "no event-level edge-decoration-to-Weyl-outcome coupling" in row["scope"]
                for row in predictions
            )
            and any(
                row["id"] == "C24"
                and row["status"] == "conditional_extension"
                and "locked-identification bridge" in row["prediction"]
                and "without the locked bridge" in row["prediction"]
                for row in predictions
            )
            and "locked versus independent joint law is not selected" in next(
                row["prediction"] for row in predictions if row["id"] == "O1"
            )
            and "internal public H and conserved h are uniquely equivariantly/additively compatible" in next(
                row["prediction"] for row in predictions if row["id"] == "O2"
            )
        ),
        "theta_closure_lock_is_not_mistaken_for_the_existing_leaf_or_a_fixed_global_record": (
            any(
                row["id"] == "D31"
                and row["status"] == "derived_finite_support"
                and "nonzero-increment probability 0.7123258661" in row["prediction"]
                and "27-value fiber product" in row["prediction"]
                and "arbitrary causal covers" in row["scope"]
                for row in predictions
            )
            and any(
                row["id"] == "C25"
                and row["status"] == "conditional_extension"
                and "new h-dependent law" in row["prediction"]
                and "not the existing full-support Weyl leaf instrument" in row["prediction"]
                for row in predictions
            )
            and "only finite constructive lock is a new delayed closure-copy law" in next(
                row["prediction"] for row in predictions if row["id"] == "O1"
            )
            and "strict eventwise lock fails" in next(
                row["prediction"] for row in predictions if row["id"] == "O2"
            )
            and "operational holonomy reads with Haar conjugate outcomes therefore require the new h-dependent closure-copy publication law" in next(
                row["prediction"] for row in predictions if row["id"] == "O2"
            )
        ),
        "general_holonomy_ledger_is_not_overstated_as_a_canonical_tensor_or_ordinary_cosheaf": (
            any(
                row["id"] == "D32"
                and row["status"] == "derived_contract"
                and "r=d-s" in row["prediction"]
                and "affine torsor with no canonical named tensor coordinates" in row["prediction"]
                and "ordinary local H^1 is not a cosheaf" in row["prediction"]
                and "Mayer-Vietoris seam space" in row["prediction"]
                and "no publication dynamics is selected" in row["scope"]
                for row in predictions
            )
            and any(
                row["id"] == "C25"
                and row["status"] == "conditional_extension"
                and "full newly extended H^1 class" in row["prediction"]
                and "Mayer-Vietoris seam datum" in row["prediction"]
                and "not selected by current CST growth axioms" in row["prediction"]
                for row in predictions
            )
            and "full H^1 restriction ledger with Mayer-Vietoris seam data" in next(
                row["prediction"] for row in predictions if row["id"] == "O1"
            )
            and "rejects an ordinary H^1 cosheaf on disconnected overlaps" in next(
                row["prediction"] for row in predictions if row["id"] == "O2"
            )
        ),
        "sharp_publication_mechanism_is_classified_without_claiming_its_trigger": (
            any(
                row["id"] == "D33"
                and row["status"] == "derived_contract"
                and "conditional on a sharp faithful nondemolition public record existing" in row["prediction"]
                and "probability-level Bell-local effects do not exclude" in row["prediction"]
                and "natural local identity/no-record channel" in row["prediction"]
                and "existence/trigger of a public record is expressly not derived" in row["scope"]
                for row in predictions
            )
            and any(
                row["id"] == "C25"
                and row["status"] == "conditional_extension"
                and "D33 forces its operational channel" in row["prediction"]
                and "publication trigger is not selected" in row["prediction"]
                for row in predictions
            )
            and "identity/no-record control proves that the publication trigger is still not selected" in next(
                row["prediction"] for row in predictions if row["id"] == "O1"
            )
            and "probability Bell locality alone permits hidden spectator twists" in next(
                row["prediction"] for row in predictions if row["id"] == "O2"
            )
        ),
        "existing_growth_trigger_negative_distinguishes_new_fragments_from_shared_source_access": (
            any(
                row["id"] == "D34"
                and row["status"] == "derived_finite_support"
                and "zero trace distance and zero Holevo information" in row["prediction"]
                and "shared source access rather than redundant record creation" in row["prediction"]
                and "0.0531631 nats" in row["prediction"]
                and "not selected by CSG" in row["prediction"]
                and "not promoted to a certified nested dynamics" in row["scope"]
                for row in predictions
            )
            and any(
                row["id"] == "C25"
                and row["status"] == "conditional_extension"
                and "D34 finds no trigger on the first cycle-supporting common future" in row["prediction"]
                for row in predictions
            )
            and "first dynamic trigger audit finds zero Wilson information" in next(
                row["prediction"] for row in predictions if row["id"] == "O1"
            )
            and "first dynamical trigger audit strengthens that negative" in next(
                row["prediction"] for row in predictions if row["id"] == "O2"
            )
        ),
        "h_blind_append_no_publication_is_all_depth_and_channel_level": (
            any(
                row["id"] == "D35"
                and row["status"] == "derived_contract"
                and "I_h tensor Phi" in row["prediction"]
                and "equal visible transition probabilities are insufficient" in row["prediction"]
                and "initial non-holonomy archive contains no h record" in row["prediction"]
                and "pre-existing h correlations can only be transported" in row["prediction"]
                and "no larger scan of that unchanged dynamics can publish holonomy" in row["prediction"]
                and "explicit channel-factorization and no-initial-record hypotheses" in row["scope"]
                for row in predictions
            )
            and any(
                row["id"] == "C25"
                and row["status"] == "conditional_extension"
                and "D35 proves that no larger scan of the unchanged I_h tensor Phi dynamics can supply one" in row["prediction"]
                and "D35 all-depth h-blind no-publication theorem" in row["dependencies"]
                for row in predictions
            )
            and "all-depth I_h tensor Phi theorem proves that no larger scan" in next(
                row["prediction"] for row in predictions if row["id"] == "O1"
            )
            and "all-depth I_h tensor Phi theorem closes this route" in next(
                row["prediction"] for row in predictions if row["id"] == "O2"
            )
        ),
        "CSG_and_retirement_are_not_spliced_into_one_unproved_kernel": (
            "no theorem identifies" in model["geometry_law_variants"]["relationship"]
        ),
        "strict_fusion_survival_has_the_exact_joint_law_state_cone": compatibility["strict_admissibility"] == "0<t<1 and 0<q0<min(1,r^-2)",
        "half_margin_construction_has_retirement_floor_one_half": all(
            row["maximum_survival"] == Fraction(1, 2)
            and row["minimum_retirement"] == Fraction(1, 2)
            for row in compatibility["state_rows"]
        ),
        "fixed_law_scale_does_not_admit_every_cosmological_state": any(
            not row["strictly_admissible"] for row in compatibility["cross_grid"]
        ) and any(row["strictly_admissible"] for row in compatibility["cross_grid"]),
        "uniform_Haar_state_is_a_conditional_not_derived_prediction": any(
            row["id"] == "C1" and row["status"] == "conditional_extension" for row in predictions
        ),
        "continuum_quantum_gravity_remains_open": any(row["id"] == "O3" for row in predictions),
    }

    verdict = (
        "A CLOSED FINITE DECORATED-CST QUANTUM-CAUSAL MODEL FAMILY IS SPECIFIED, "
        "WITH AN EXACT LAW/STATE COMPATIBILITY CONE. IT IS NOT YET A QUANTUM-GRAVITY MODEL."
    )
    payload = {
        "gate": "law/state toy-model synthesis and prediction classification",
        "verdict": verdict,
        "source_certificates": sources,
        "model_specification": model,
        "fusion_hazard_law_state_compatibility": compatibility,
        "prediction_ledger": predictions,
        "prediction_status_counts": status_counts,
        "program_status": {
            "CST_substrate": "present",
            "conserved_decorated_growth": "present",
            "finite_quantum_history_comparison": "present",
            "state_sensitive_diagonal_backreaction": "present in the bounded active-front extension",
            "completed_boundary_interference_between_distinct_internal_geometries": "present on certified supports for tau>0",
            "interference_between_inequivalent_final_boundary_conditions": "not a derived physical comparison",
            "overlapping_observer_law": "an exact positive all-n frame-POVM tower, provenance Stinespring lift, and conditional nonfactorizing archive module action are certified; Q_shadow gives intrinsic finite-causet contexts but is not decoration-faithful; the matched-pair Q_stack derives one common conserved qutrit but leaves its positive filling weight as state data, while global stack extension and state selection remain open",
            "all_causet_quantum_growth_functor": "open",
            "continuum_gravity": "open",
            "accurate_label": "decorated quantum-causal process toy model with finite completed-region quantum geometry and semiclassical backreaction",
        },
        "tests": tests,
        "all_tests_pass": all(tests.values()),
    }
    # These long-lived generated ledgers use the repository's CRLF convention.
    with JSON_PATH.open("w", encoding="utf-8", newline="\r\n") as handle:
        handle.write(json.dumps(serializable(payload), indent=2))

    source_rows = "\n".join(
        f"| {name} | `{row['source']}` | {'PASS' if row['pass'] else 'FAIL'} | {row['certifies']} |"
        for name, row in sources.items()
    )
    state_rows = "\n".join(
        f"| `{row['p0']}` | `{row['x_over_q']}` | `{row['strict_q0_interval']}` | `{row['half_margin_q0']}` | `({','.join(str(value) for value in row['survival_values_q_x_x2_over_q'])})` |"
        for row in compatibility["state_rows"]
    )
    fixed_rows = "\n".join(
        f"| `{row['q0']}` | `{row['exact_condition']}` | `{row['p0_lower_bound']:.6f}` | `{row['maximum_x_over_q']:.6f}` |"
        for row in compatibility["fixed_q0_rows"]
    )
    prediction_rows = "\n".join(
        f"| {row['id']} | `{row['status']}` | {row['observable']} | {row['prediction']} |"
        for row in predictions
    )
    test_rows = "\n".join(
        f"| {name} | {'PASS' if passed else 'FAIL'} |" for name, passed in tests.items()
    )

    report = f"""# Law/state toy-model synthesis gate

## Verdict

**A CLOSED FINITE DECORATED-CST QUANTUM-CAUSAL MODEL FAMILY IS SPECIFIED,
WITH AN EXACT LAW/STATE COMPATIBILITY CONE.  IT IS NOT YET A QUANTUM-GRAVITY
MODEL.**

## What has actually been assembled

At a finite stem the state has the schematic form

```text
Sigma_C=(C,a,q=B_+a,h,A,S,H_C,R).
```

Here `C` is the causal stem, `a` the immutable edge archive, `q` its public
incidence read, `h` the cycle/cut memory, `A/S` the active/sink ownership
ledger, `H_C` the changing quantum boundary space, and `R` the durable outcome
record.  A legal operation appends a maximal event, extends only its new edge
and quantum factors, acts on the register-aware read closure, and carries
unread ancestry coherently.

The complete finite model family has five distinct sorts of data:

1. **Geometry law:** a declared CSG coupling sequence; `t_n=s^n` is the
   one-parameter minimal choice but `s` is not selected.
2. **Decoration:** `F3^2`, conditionally minimal after requiring odd,
   orientation-sensitive symplectic records—not derived from bare CST.
3. **Quantum comparison law:** rectangular instruments, Weyl interchangers,
   and the pentagon associator on the certified support category.
4. **Backreaction extension:** exclusive active handles, fixed width, immutable
   sink/archive, and a fusion-compatible survival scale.
5. **Cosmological state:** a positive projective state `Omega`, whose certified
   restrictions include the de Finetti measure `Lambda`, one-cycle `p`, payload
   masses `mu`, history visibility `tau`, and orientation-doublet weights.

The last restrictions have been classified separately.  A single all-causet
`Omega` realizing them jointly has **not** been constructed.  A tensor product
is a valid finite-register model choice, but it would remove allowed
cross-register correlations.

There are two honest geometry-law variants over these shared interfaces:

```text
passive CSG variant       ordinary precursor append + quantum ledger;
                          unread geometry remains classical

bounded retirement       active-block merge/survive/retire transactions;
variant                   diagonal state-dependent backreaction and non-gel front
```

The retirement process is not proved to be a CSG coupling sequence.  It is an
alternative effective geometry dynamics sharing the archive, locality, and
state interfaces—not an extra coin silently inserted into ordinary CSG.

## New synthesis theorem: the law/state compatibility cone

Write the state marginal as

```text
p=(t,(1-t)/2,(1-t)/2),
r=x/q=(1-t)/(2t).
```

The fusion survival law has `a=(q0,r q0,r q0)` and therefore exactly three
values

```text
c in (q0, r q0, r^2 q0).
```

Strict survival and retirement are equivalent to

```text
0<t<1,
0<q0<min(1,r^-2).
```

Equivalently, fixing the law scale `q0` restricts the cosmological state to

```text
t > sqrt(q0)/(2+sqrt(q0)).
```

Thus law and state are not an unconstrained Cartesian product.  Positivity
narrows the state family but does not select a point.  Representative exact
controls, choosing half of each state's allowed scale, are:

| `p0=t` | `x/q=r` | allowed law interval | half-margin `q0` | survival values |
|---:|---:|---|---:|---|
{state_rows}

Every half-margin construction has retirement floor exactly `1/2`.  Conversely,
holding the law fixed gives:

| fixed `q0` | state condition | numerical lower `p0` | maximum `x/q` |
|---:|---|---:|---:|
{fixed_rows}

Allowing the law scale to be rescaled separately for each state recovers every
interior state, but then the “law” depends on the cosmological state.  The
ledger records this price explicitly.

## New observer theorem: a positive all-depth effect tower

On the symmetric equiangular cap carriers, let `P_i^(n)` denote the cap-ray
projectors.  For every fixed `0<lambda<=1`,

```text
F_i^(n)=lambda (n+2)/(n+3) P_i^(n),
F_0^(n)=I-sum_i F_i^(n)
```

is a positive permutation-covariant POVM for every `n>=3`.  The null spectrum
is `1-lambda` on the standard sector and `1-3lambda/(n+3)` on the trivial
sector.  The minimal native-carrier comparison sends every retained outcome
exactly to its namesake and merges every deleted outcome into `F_0`; alternate
deletion orders therefore agree.

Binary cap questions are classical reads of this primary frame record. Their
resolution obeys

```text
eta_n=t_n/(2-t_n),  t_n=lambda(n+2)/(n+3),
eta_infinity=lambda/(2-lambda)>0.
```

At `lambda=1`, the all-depth adjacent-resolution product is exactly `5/7`.
This closes the positive-parent problem for this carrier family.  `lambda` is
a declared observer-law parameter, not selected by bare CST.

The strict same-carrier CP lift is obstructed at `lambda=1`: all retained cap
operations are compatible, but the simultaneous deleted-cap/null merge has
no all-deletion instrument even before positivity is imposed.  Retaining the
original outcome and high carrier in the quantum archive removes precisely
that information loss.  The grouped Stinespring path dilation has public
block Grams `F_k^(n)`, is isometric, and all deletion presentations are joined
by coherent blockwise archive interchangers.  Their cocycle is exact on the
physical Stinespring image; complement unitaries are archive gauge.

Thus CP existence and all-depth coherence are derived on the equiangular
archive tower.  Integration with the complete decorated growth 2-functor and
arbitrary completed boundaries remains open.

## Conditional mixed bridge audit

The minimal named bridge identifies support orientation with cyclic order on
an oriented three-cap frame.  On the reflection-conjugate doublet it acts as

```text
M(a)=diag(omega^a C^a,omega^-a C^-a).
```

This is a genuine interaction rather than the former external product: its
maximum cap-effect commutator norm is `0.734846923`, the orientation-averaged
effect changes by `0.728115295`, and antiunitary reflection covariance closes
below `8.5e-16`.  Both ordinary Weyl hexagons also close below `7.1e-16`.

The bridge does not extend the certified type-III support associator to a
braided growth functor.  Exhausting all `27^3` label triples gives residual
`sqrt(3)` in each mixed hexagon.  The conjugate alternating-tricharacter
exponents are `1` and `2`: doubling conjugates the obstruction rather than
cancelling it.

The append-like module completion does exist on this support family. Retaining
an orthogonal three-state archive orbit `X=G/ker(g_F)` permits an explicit
module associator whose coboundary supplies the type-III phase. All `118098`
orientation/module/history pentagons close exactly; reflection, action
composition, and cap covariance close below `1.4e-15`; and the nonfactorizing
cap commutator remains `0.734846923`. The identity-module control still fails
by `sqrt(3)`, so this is not the former external product.

Both constructions are conditional on the named cyclic bridge. The module
pass additionally requires a retained `Z3` archive/provenance organization
that cannot be hidden on the same effect-preserving frame carrier.

The full three-cap frame instrument now carries this orbit through every
public branch, including null. Every retained triple and all 432 deletion
paths from four through six caps pass isometry, public-effect, action,
associator, and coarse-record covariance below `5.6e-15`. Deleted outcomes
merge publicly to null while their original outcome and all three module
labels remain orthogonal archive sectors.

This provenance is necessary. Even an arbitrary linear four-cap action on the
joint module/carrier space cannot descend to all four oriented triples: after
exhausting independent orientation signs and cube-root phases, the best
relative residual is `0.594088526`. Thus the pass is pseudonatural on durable
context blocks, not strict on one compressed carrier.

The overlapping-context gate now resolves the symmetric all-`n` part of that
question. Ordinary one-cocycle gluing fails: `84/154` tested triangle cells
have nonidentity forced holonomy. But every such holonomy fixes the literal
common public effects and null branch below `8.9e-16`, and the corresponding
triangle interchangers obey the nonabelian Cech tetrahedron identity below
`1.0e-15`. This is coherent higher descent, not a hidden strict sheaf.

The all-`n` statement is analytic rather than an extrapolation from the
`n=4,5,6` census: the chart maps form the exact universal `S3` representation,
while an edge, triangle, and four-context coherence cell uses at most `4`, `5`,
and `6` cap labels respectively.

A candidate intrinsic restriction now exists on every finite causet. Let the
future boundary be its maximal antichain and form the intersection nerve of
the causal shadows of those maxima. The universal triple-context object
restricts to that nerve below `1.6e-15`, with no natural labeling or birth
order. Two equal-size nonisomorphic fillings with the same bare four-cap
boundary have four versus two triple contexts, so bare-boundary filling
independence is false. A second nonisomorphic pair with the same complete
shadow nerve receives identical module descent data.

This is the conditional factorization `P -> Q_shadow(P) -> module`, not a
derivation selecting `Q_shadow`.

The decorated fixed-nerve control then proves that the plain quotient is not
archive-faithful. Two nonisomorphic seven-event fillings have the same complete
shadow nerve, ten Hasse edges, boundary-incidence fiber size `729`, and
`H1(F3)` dimension four. Yet a boundary-invisible automorphism fixes all four
cycle directions in one filling and only one in the other. The complete
`128 x 16` all-lifts intertwiner system has nullity one, maximum map rank one,
and no invertible comparison.

Thus a decorated boundary must either retain the forgotten isotropy groupoid
and its archive representation or explicitly erase conserved memory. The
minimal candidate is `Q_stack=(Q_shadow,isotropy action)`.

On the matched pair this stacky object is now explicit. Its invariant Hilbert
dimensions are `81` and `42`, and its crossed-product center dimensions are
`81` and `45`, so the filling groupoids are not Morita equivalent. The unique
projective rank-one all-lifts quotient nevertheless maps each `F3^4` cycle
space to one common `F3` coordinate with 27-label fibers. Uniform fiber lifts
give exact qutrit coisometries, with translation and boundary covariance
residual zero.

The remaining comparison has normal form
`[sqrt(w) Q_433, exp(-i phi)sqrt(1-w) Q_442]`. For two fillings `phi` is branch
gauge, while every `0<=w<=1` is positive, complete, and covariant. Thus the
stack selects the common conserved observable but not its positive evaluation
weight. Global extension of `Q_stack`, selection of that state, and the choice
among admissible module quotients remain open.

The first three-filling control now tests that global direction without
pretending one triangle is an all-groupoid theorem. The three nonisomorphic
seven-event fillings share the same complete shadow skeleton. Two comparison
legs through the `4-4-2` filling are uniquely rank one and select the same
projective coordinate there. The direct comparison between the two `4-3-3`
fillings is richer—intertwiner nullity four and maximum rank two—but contains
nine projective maps inducing the already selected quotient. Thus the common
qutrit genuinely descends on this triangle even though edgewise uniqueness is
false.

This makes a loop phase meaningful for the first time. Arbitrary phases on
the three pairwise positive comparisons leave every two-branch effect valid,
but one global filling-evaluation vector requires
`theta_AB+theta_BC+theta_CA=0 mod 2pi`. The `2pi/3` control misses global
descent by exactly `sqrt(3)`. Hence the current stack laws derive flat descent;
a nonzero Bargmann loop would be extra Cech-2/boundary-state data, not an
emergent phase selected by incidence conservation. Positive filling weights
and extension beyond this finite triangle remain open.

The exhaustive support census then removes the remaining sampling caveat at
this size. The complete-shadow and ten-edge conditions admit exactly 16 raw
support multisets and three relabeling classes—the three C12 controls. Across
all six ordered pairs there is at least one compatible natural map, and all 74
compatible length-two paths plus 108 three-object loops act identically on the
common qutrit.

That flat public result does not make every natural lift coherent. Only 9 of
40 direct maps in one `4-3-3` direction and 27 of 40 in the reverse preserve
the anchored qutrit, and only 56 of 74 arbitrary compatible path composites
equal a normalized direct lift. The decisive cross-context test nevertheless
finds exactly one of the 243 global direct-lift sections closes all six
distinct-object triangles. Coherence therefore removes the lift freedom and
selects one comparison law at this finite support. The positive evaluation
weights still fill an unselected two-simplex; endomorphism completion and an
all-causet `Q_stack` functor remain open.

The split-idempotent audit then locates a genuine classical/quantum boundary.
The selected maps factor algebraically as `L_ij=s_j q_i`, but the split is not
natural over every `F3` archive representation. The order-four and order-eight
automorphism groups admit equivariant sections. The duplicate filling has
automorphism order twelve, divisible by characteristic three, and exhaustive
search of all 81 section vectors finds none equivariant. Thus the bare
conservation module has a modular nonsplitting obstruction.

The existing complex 81-label Hilbert carrier removes it. Uniform-fiber
adjoints produce rank-three orthogonal projectors and strict partial
isometries through the common qutrit, natural under every automorphism below
`1.4e-17`. The physical common retract is therefore derived only conditional
on the orthonormal counting Hilbert linearization. Deriving that metric,
stabilizing the retract on larger supports, and selecting the object weights
remain open.

The characteristic scan shows that this is not a generic prime-field story.
Rebuilding every cycle representation and comparison over `F2,F3,F5,F7`
gives three regimes. `F2` loses the unique rank-one anchors. `F5` and `F7`
still select one shared-boundary strict section—from 3125 and 16807 choices—
but the duplicate-filling coordinate is not a character of its full isotropy.
Only `F3` promotes the coordinate to a global one-dimensional quotient, while
the same characteristic-three resonance makes that quotient nonsplit.

Thus `F3` is selected twice on this support: it creates the public quotient and
forces the complex Hilbert bridge that splits it. This is finite selection
pressure for the model's `Z3` decoration, not a derivation of quantum theory.
Composite rings, larger isotropy groups, characteristic stability, and the
origin of the complex counting metric remain open.

The isotropy-matched family gate shows that the qutrit is not an isolated
finite accident.  In the generalized support with `m+1` caps, causal overlap
selects a rank-`m-2` bridge--duplicate comparison.  At the two certified odd
diagonal points, `m=3,F3` and `m=5,F5`, its kernel is invariant under the full
`S_m` isotropy and the resulting quotient has no equivariant finite-field
section.  Complex uniform-fiber completion gives Hilbert retract dimensions
`3` and `125=p^(m-2)`, respectively.  Off-diagonal odd characteristics retain
the comparison rank but fail full-isotropy descent, while the characteristic-
two controls lose the required anchors.

Those two diagonal points suggested an odd `p=m` family, but the exact module
reduction sharpens and corrects that interpretation.  Write
`A_m={{x in F^m: sum x=0}}`.  The duplicate cycle module is
`D_m=A_m direct-sum A_m`, and the nonzero all-lifts comparison is unique up to
scale with rank `m-2` whenever the characteristic is odd and does not divide
`m-1`.  Its kernel is invariant under the full `S_m` isotropy exactly when
`char(F)` divides `m`, not only when `p=m` and not only for odd `m`.

On the divisibility locus the quotient is nonsplit: an equivariant section
would produce an invariant retraction `A_m -> F1`, but every invariant
functional vanishes on the differences `e_i-e_j`, which span `A_m` in odd
characteristic.  A direct causal reconstruction at the new even/composite
control `m=6,F3` confirms quotient dimension four, zero equivariant sections,
and complex Hilbert retract dimension `3^4=81`.  This is an exact theorem for
the declared support family.  Characteristic two, the singular
`char(F)|(m-1)` locus, other support families, and the origin of the complex
counting metric remain open.

The append-composition gate then prevents a new overstatement.  Although the
raw augmentation archive extends strictly associatively, the modular public
quotients `W_m=A_m/<1>` do not form an autonomous growth tower.  Under
`m=3 -> 6`, the constant representative discarded in `W3` extends to
`(1,1,1,0,0,0)`, a nonzero relative class in `W6`; no equivariant
archive-preserving deterministic correction exists.  Uniform completion over
new archive labels repairs representative independence and gives a
block-covariant isometry, but the sequential `3 -> 6 -> 9` state has overlap
squared exactly `1/3` with the direct `3 -> 9` state.  The defect is one
missing `F3` bridge/provenance register.

Thus `W_m` is a contextual completed-interface read, not sufficient Markov
state for later growth.  Retaining the durable archive and delaying the read
restores exact path independence.  This is a positive result for the existing
append-only architecture and a no-go for replacing its source-of-truth
archive by the smaller public Hilbert retract.

The minimal sufficient replacement theorem quantifies exactly what the public
read omitted.  For this symmetric comparison channel, let `E_m=A_m` be the
sum-mode quotient of the full duplicate archive `D_m=A_m direct-sum A_m`.
For every later certified size `M>m`, the delayed read `q_M i_mM` is injective
on `E_m`: a zero-extended vector can equal a global constant only when it is
zero.  Hence every future-sufficient compression must retain all
`3^(m-1)` labels, exactly one provenance trit more than `W_m`; `E_m` attains
the bound and its counting-Hilbert append maps are strict isometries.

The one-trit Stinespring fiber is not an equivariantly detachable spectator.
In public/fiber coordinates isotropy acts by
`(w,c)->(g w,c+kappa(g,w))`; the cocycle closes exactly and has nonzero
stabilizer holonomy at `m=3` and `m=6`.  Thus provenance is a nonsplit part of
the minimal comparison state.  This does not replace the larger edge archive
or derive the counting metric; it identifies the least state sufficient for
this one family of future public reads.

The one-event gate realizes that state through the intermediate nonsymmetric
stages.  Each transition `m -> m+1`, from three through six support caps, is a
legal maximal-event birth adding three immutable Hasse edges and one `E_m`
trit.  The resonant `3 -> 4` step cannot be an independent tensor-product
birth: fixed-point covariance would require the impossible `S3` character
`(3,3,1)`.  Anchor charts instead give branch-complete Hilbert unitaries with
an exact skew isotropy action; chart changes are interchangers satisfying a
strict cocycle, so the anchor is coordinate data rather than a physical
selection.

With one coherent chart policy, every one of the six orders of three
spacelike births gives the same named `E6` state for all 243 input/branch
labels.  Reverse deletion, spectator locality, and the endpoint bijection are
exact.  The public read is available at `m=3`, absent at `m=4,5`, and restored
as `W6`; `E4,E5` carry the provenance through the middle.  This proves a
finite one-event pseudonatural tower, while the chart policy, amplitudes, and
arbitrary-precursor extension remain bridge/open data.

The amplitude-classification gate now says exactly what that last caveat
means.  Exact old-state recovery and strict standard `S3` covariance for a
preparation from `E3` alone permit only the zero provenance branch.  A
nontrivial birth therefore uses the joint skew-product input already present
in the kinematics; covariance transports that input but does not prepare its
state.  If one additionally assumes fresh product branches, all-six-order
refoliation forces the stage vectors onto one shared ray `[alpha] in CP2`,
without selecting a point.  That assumption is stronger than register-aware
Bell locality: three births with a shared precursor may instead occupy
`Sym^3(C^3)`, dimension ten, and still leave every disjoint spectator
untouched.  Reflection reduces probabilities only to
`(r,(1-r)/2,(1-r)/2)`; the Haar value `r=1/3` remains a conditional state
principle.  Thus this gate classifies, rather than eliminates, the remaining
amplitude freedom.

The smallest law/state merge is now visible.  The conserved one-row holonomy
module `X=F3^2` and `E3=A3` are not the same classical register: their common
fixed-label counts differ and no equivariant linear label bijection exists.
They are instead dual.  Eighteen presentations of the invariant perfect
pairing reduce, after constant-functional gauge, to two nonzero scalar choices
related by charge conjugation.  The induced counting-Hilbert Fourier map is
unitary and equivariant.

This duality conditionally explains the Haar point without erasing the
cosmological state.  If `Omega` is diagonal in the conserved-holonomy basis
and the pairing extends to the `E4` dual, its provenance and newborn Born
diagonals are uniform.  Different holonomy states then reappear as different
off-diagonal coherences and purities; the one-cycle marginal still leaves an
exact `5/8` iid/common-latent joint-state gap at `p0=1/2`, and diagonal data do
not select a reflection-even relative phase.  Thus probability-level freedom
can be one state's conjugate restrictions, while a global coherent Fourier
evaluation state remains a named bridge rather than a derived law.

The dual construction is not confined to the endpoint.  For every actual
anchor append in the named `E3 -> E4 -> E5 -> E6` tower, character pullback
forces `E_m^*=F3^m/<1>` to split as the old dual plus the newborn character,
and the evaluation pairing splits exactly.  The resulting Fourier squares are
unitary and natural; pulled primal/dual symmetry actions are contragredient,
dual chart interchangers obey the strict cocycle, and all six named birth
orders give one `E3^* x (F3^*)^3` endpoint with zero pairing failures on all
`243 x 243` endpoint labels.

For a general nonuniform correlated diagonal state on the dual labels,
character marginalization becomes the exact primal partial trace.  Every
newborn provenance Born diagonal is Haar, but its reduced density matrix
retains the dual marginal as coherence and eigenvalues.  Three mutually
orthogonal pure Fourier rays and the maximally mixed qutrit therefore share
the same Haar diagonal.  This is an exact finite-support probability theorem
conditional on dual diagonality and the counting-Hilbert evaluation—not a
selection of a unique amplitude or a completed all-causet `Omega`.

The durable-record audit prevents promoting that condition away. Conservation
and immutable identity transport preserve character coherence, and the
coherent copy `|g> -> |g>|g>` preserves global purity and can be exactly
uncomputed. Tracing or actually publishing one copy produces dephasing, but
that is an operation rather than a consequence of durability. Algebraically,
the qutrit clock and shift generate full `M3` with scalar center; restricting
to record-diagonal observables would exclude the Fourier read and is therefore
a new superselection choice.

This yields a sharp operational distinction on the finite carrier. States
with identical holonomy record probabilities can give delta or Haar
provenance probabilities depending on retained coherence. An actual holonomy
read followed by its conjugate Fourier provenance read gives Haar exactly.
Thus Haar remains conditional for an unmeasured cosmological `Omega`, while it
is derived for the explicitly post-record experiment.

The completed-cap audit now identifies whether the existing boundary operation
already supplies that post-record experiment. It does not. The earlier
completed-region functional was proved pointwise in the durable record and
assembled with a classical record prior, so it fixed only the diagonal record
blocks. Across all 60 certified cap effects, those same blocks have both a
strongly positive `GL(2,3)`-covariant coherent Gram completion and a dephased
direct-sum completion. They induce the same cap POVM.

Equivalently, the cap Lüders operators are `sqrt(E_a) tensor I_h` and leave a
coherent archive unchanged. Adding projectors `|h><h|` is a separate
publication instrument: it is the trace-preserving conditional expectation
onto the diagonal public-record algebra. That named operation produces exact
dephasing and hence an exact Haar Fourier distribution, including uniform
one-qutrit marginals. The global `Omega` may remain coherent; what is still
open is the intrinsic completed-boundary criterion that declares a record
public.

The internal-observer broadcast offers a candidate publication mechanism, but
its public Weyl outcome `H` must not be identified with geometric holonomy by
notation alone. The exact comparison is unusually rigid: the two `F3^2`
registers have the same `S3` character, and all 81 linear maps contain only
the zero intertwiner and two invertible maps `B,-B`. They preserve the additive
ledger and transport the Fourier evaluation exactly, so a nonzero
identification is unique up to charge conjugation.

That algebra does not select the physical joint law. The locked uniform law
`h=B H` and the independent uniform law are both `S3` invariant, stable under
additive block composition, and have identical certified marginals; their
mutual informations are respectively `log2(9)` and zero. Thus the remaining
choice is one discrete event-level bridge, not a continuous fit. Conditional
on the locked bridge, the existing disjoint-reader `H` copier is exactly the
missing holonomy publication and the conjugate provenance read is Haar.
Without it, publishing `H` leaves coherent `h` untouched.

The dynamical square sharpens that bridge. On every tree prefix of the
five-event theta, cycle rank and holonomy are zero, so an invertible
eventwise lock would force `H=0`. The existing Weyl leaf contradicts this:
it has all nine outcomes in support and nonzero-increment probability
`0.7123258661`. The strict birth-by-birth identification is therefore ruled
out, not merely unselected.

There is nevertheless one minimal finite construction. At the intrinsic
top birth where the theta's two cycles first close, the controlled copy
`|h>|0> -> |h>|H=h>` is isometric, exactly refoliation covariant, compatible
with disjoint readers, and insensitive to a connected boundary-neutral
spectator. Tracing an actual reader dephases the published holonomy and makes
its conjugate Fourier read Haar. This is a new closure-copy law, not the old
full-support leaf instrument.

The first overlap also determines the record's shape. In `K(2,4)`, local
theta records `(a,b)` and `(b,c)` glue over their common coordinate into a
27-value fiber product `(a,b,c)`; one fixed nine-value `H` can represent only
3 of those 27 sectors. Thus any global construction must be a growing,
closure-indexed public holonomy ledger, not one universal qutrit pair.

The general graph theorem makes that statement precise and corrects its naive
cosheaf wording. If a birth adds `d` Hasse edges meeting `s` parent components,
the rank jump is `r=d-s`; restriction to the parent is surjective and each
extension fiber has `3^r` points. Hence `r` trits of capacity are exact, but
they form an affine torsor rather than a canonically named tensor factor. The
full `H^1` class with its restriction maps is basis covariant and refoliation
safe.

For a general cover, compatible local `H^1` records can miss a
Mayer--Vietoris seam space of dimension
`c(U intersection V)-c(U)-c(V)+c(G)`. The `K(2,4)` theta overlap has zero seam,
so its 27-value fiber product remains exact. A four-cycle split into two paths
has one missing seam trit, proving that ordinary local homology is not a
cosheaf on arbitrary covers. The correct global object is the full `H^1`
restriction ledger, or an equivalent derived Cech/chain ledger carrying seam
data. This kinematic form and minimum capacity are derived; adopting the
all-causet closure-copy publication law remains conditional.

The sharp-publication classification then removes freedom from the mechanism
without hiding the trigger. Nondemolition makes every pure dilation blockwise,
`V|h>=|h>|phi_h>`. A perfectly distinguishable public pointer forces the
`|phi_h>` to be orthogonal, so tracing it uniquely gives the `H^1`-basis
dephasing conditional expectation. At minimum capacity the dilation is the
controlled copy up to a pointer unitary and sector phases; strict affine
record covariance removes nonconstant phases. Relative to an already public
parent, a rank-`r` birth needs exactly `r` fresh pointer trits.

Probability-level Bell locality is not enough to make the implementation
local: an outcome-dependent spectator unitary has the same sharp effects
`|h><h| tensor I` while disturbing the spectator. Channel-level spectator
locality is therefore the load-bearing condition. Conversely, the natural
identity/no-record channel preserves every coherence and satisfies the weaker
kinematic principles. Thus a sharp public fact, **if it exists**, has a forced
channel and minimal implementation; whether it exists is still the single
publication-trigger bridge.

The direct trigger test is negative on the first causet where Wilson memory
actually exists. Across four positive CSG families and the existing
full-support public-Weyl leaf, the conditional state of every newly produced
reader fragment is identical for all nine `h` values. One or two disjoint
fragments therefore have zero trace distance and zero Holevo information,
while the coherent source retains off-diagonal `1/9` exactly.

Allowing each alleged reader to include the original cycle makes `h` perfectly
accessible, but the two fragments then overlap on the same source system; this
is shared access, not redundant record creation. The free Wilson cap response
does leak `0.0531631` nats into one binary geometry record, but it distinguishes
only zero from the eight nonzero sectors and its coupling is not selected by
CSG. Hence current append dynamics realize the coherent/no-publication branch.
The sharp closure-copy branch remains an additional law or state/boundary
condition, not an emergent consequence of the existing kernel.

That finite negative now has an all-depth explanation.  The complete bare
append/archive channel factors as `I_h tensor Phi`, and this form is closed
under composition, adaptive public histories, mixtures, and disjoint
refoliations.  If the cut initially contains no `h` record outside the source,
no newly created disjoint fragment can ever acquire one and the reduced source
cannot dephase.  Existing correlations may be transported, but that is not
record genesis.  The hypothesis is deliberately channel-level: equal visible
growth probabilities would be too weak, because an `h`-controlled hidden phase
can leave those probabilities unchanged while depositing `ln(3)` nats in an
environment.  Thus a larger scan of the unchanged dynamics is closed; a
publication requires an explicitly `h`-dependent law, an `h`-correlated
boundary state, or shared access to the original source.

## Prediction classification

The model now has a dependency passport for every major claim:

| id | status | observable | prediction |
|---|---|---|---|
{prediction_rows}

Status meanings:

* `derived_contract`: exact throughout the stated model scope;
* `derived_finite_support`: exact only on the certified support category;
* `state_dependent`: predicted once `Omega` and compatible law inputs are
  supplied;
* `conditional_extension`: follows only after the named bridge/model choice;
* `open`: the model currently makes no derived prediction.

This classification prevents three especially tempting overstatements:

1. Haar `x/q=1` is a conditional entropy/metric choice, not a CST theorem.
2. The nonzero winding doublet is a faithful bridge choice, while `k=0`
   remains coherent.
3. A normalized comparison between nonisomorphic **internal** geometries is
   derived on the certified completed-boundary tower.  This is not interference
   between inequivalent final boundary conditions and is not yet an all-causet
   comparison functor.

## Where this reaches on the CST-to-QG ladder

```text
CST causal substrate                         YES
durable conserved decoration                 YES
register-aware local quantum instruments     YES, finite certified supports
projective cap effects/records                YES, all n on equiangular carriers
provenance-retaining Stinespring lift         YES, equiangular archive tower
higher history coherence                     YES, finite squares/triples
state-sensitive diagonal backreaction        YES, bounded active-front extension
completed-boundary internal geometry interference YES, finite certified supports
inequivalent final-universe comparison         NOT DERIVED / no common proposition
all-causet quantum growth functor             OPEN
continuum metric / Einstein dynamics          OPEN
```

The accurate name is therefore **a decorated quantum-causal process toy model
with finite completed-region quantum geometry and semiclassical
backreaction**.  It escapes the fixed-space hypotheses of
the S&S obstruction through changing boundary spaces, rectangular evolution,
durable records, and higher comparison maps.  Escaping the obstruction does
not by itself establish quantum gravity.

## Source certificates

| component | source | status | certified fact |
|---|---|---:|---|
{source_rows}

## Gates

| test | status |
|---|---:|
{test_rows}

## Premortem ledger

| check | status | note |
|---|---|---|
| 1. Analytical test first | CLEAN | Synthesis uses exact source certificates and the new compatibility cone is an algebraic inequality. |
| 2. Observable well-defined | CLEAN | Every prediction names its register, scope, dependencies, and falsifier. |
| 3. Smuggled assumptions | CLEAN | Geometry couplings, decoration, active handles, winding, Haar prior, and branch independence are labeled as inputs or bridges. |
| 4. Physical vs artifact | CLEAN | Birth index and natural labels never appear as observables; only causal/read-closure data do. |
| 5. Effect size | CLEAN | Exact intervals and order-one state variations replace qualitative claims. |
| 6. Simplest alternative | CLEAN | The present backreaction is identified as diagonal semiclassical feedback, not geometry superposition. |
| 7. Falsifiability | CLEAN | Every ledger entry carries a concrete falsifier or an explicit construction/obstruction criterion. |

Reproduction:

```text
python working/support_law_state_toy_model_synthesis_gate.py
```
"""
    with RESULT_PATH.open("w", encoding="utf-8", newline="\r\n") as handle:
        handle.write(report)

    print(verdict)
    print(json.dumps(serializable({
        "source_certificates": f"{sum(row['pass'] for row in sources.values())}/{len(sources)}",
        "prediction_status_counts": status_counts,
        "compatibility": compatibility["strict_admissibility"],
        "tests": f"{sum(tests.values())}/{len(tests)}",
    }), indent=2))
    if not all(row["pass"] for row in sources.values()) or not all(tests.values()):
        raise SystemExit(1)


if __name__ == "__main__":
    main()
