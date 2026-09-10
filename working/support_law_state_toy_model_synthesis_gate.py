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
    endpoint_mass_scaling = load("support_law_state_endpoint_mass_scaling_gate.json")
    retirement_geometry = load("support_retirement_geometry_precursor_nonselection_gate.json")
    canonical_frontier = load("support_canonical_maximal_frontier_csg_retirement_gate.json")
    symmetric_endpoint = load("support_symmetric_endpoint_kernel_csg_backreaction_gate.json")
    endpoint_provenance = load("support_endpoint_kernel_provenance_tower_realization_gate.json")
    geometry_fibered_junction = load("support_geometry_fibered_incidence_provenance_junction_gate.json")
    overlapping_junction_seam = load("support_overlapping_geometry_junction_seam_composition_gate.json")
    three_junction_associator = load("support_three_geometry_junction_seam_associator_gate.json")
    four_junction_pentagon = load("support_four_geometry_junction_seam_pentagon_gate.json")
    all_n_common_interface = load("support_all_n_common_interface_geometry_junction_functor_gate.json")
    triangle_nerve_junction = load("support_triangle_nerve_geometry_junction_cech_gate.json")
    filled_triangle_junction = load("support_filled_triangle_geometry_junction_cech_boundary_gate.json")
    general_vertex_multinerve = load("support_general_vertex_overlap_incidence_multinerve_gate.json")
    two_cell_shared_edge = load("support_two_cell_shared_edge_cech_mapping_cone_gate.json")
    three_cell_shared_chain = load("support_three_cell_shared_chain_cech_total_complex_gate.json")
    causal_shadow_append_naturality = load("support_causal_shadow_append_naturality_gate.json")
    causal_shadow_quantum_prism = load("support_causal_shadow_quantum_prism_lift_gate.json")
    refoliation_phase_observability = load("support_refoliation_phase_observability_gate.json")
    common_future_cross_comparison = load("support_common_future_cross_comparison_gate.json")
    common_refinement_sectors = load("support_common_refinement_comparison_sector_gate.json")
    csg_boundary_span_measure = load("support_csg_boundary_span_measure_gate.json")
    typed_geometry_calibration = load("support_typed_endpoint_geometry_observables_gate.json")
    typed_geometry_scaling = load("support_typed_endpoint_geometry_scaling_gate.json")
    typed_geometry_heldout = load("support_typed_endpoint_geometry_heldout_gate.json")
    typed_midpoint_crosscheck = load("support_typed_endpoint_midpoint_crosscheck_gate.json")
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
    fresh_cycle_law_state = load("support_fresh_cycle_law_state_intervention_gate.json")
    fresh_publication_comb_memory = load("support_fresh_publication_causal_comb_memory_gate.json")
    all_rank_joint_birth_seam = load("support_all_rank_joint_birth_seam_functor_gate.json")
    seam_tqft_entropy_junction = load("support_mayer_vietoris_tqft_entropy_junction_gate.json")
    pointed_tv_thickened_seam = load("support_pointed_tv_thickened_seam_entropy_gate.json")
    pointed_double_boundary_functor = load("support_cst_pointed_double_boundary_functor_gate.json")
    causal_modular_s_rotation = load("support_causal_modular_s_boundary_rotation_gate.json")
    polarization_modular_descent = load("support_polarization_forgetting_modular_descent_gate.json")
    polarization_retirement_sink = load("support_polarization_retirement_sink_channel_gate.json")
    completed_polarization_instrument = load("support_completed_region_polarization_instrument_gate.json")
    exact_sum_purity = load("support_covariant_exact_sum_purity_theorem_gate.json")
    full_covariant_purity = load("support_full_covariant_pure_output_feasibility_gate.json")
    all_causet_edge_haar = load("support_all_causet_edge_haar_state_gate.json")
    rank_one_publication_process = load("support_rank_one_closure_publication_process_gate.json")
    growth_drive_nonselection = load("support_growth_drive_maxcal_nonselection_gate.json")
    amplitude_fiber_blind_lift = load("support_amplitude_fiber_blind_lift_gate.json")
    minimal_holonomy_geometry_amplitude = load("support_minimal_holonomy_controlled_geometry_amplitude_gate.json")
    global_holonomy_amplitude_extension = load("support_global_holonomy_amplitude_extension_gate.json")
    newborn_increment_martingale = load("support_newborn_increment_martingale_gate.json")
    decoration_extension_fiber = load("support_decoration_extension_fiber_gate.json")
    backreaction_origin_cycle_capacity = load("support_backreaction_origin_cycle_capacity_gate.json")
    cycle_capacity_geometry = load("support_cycle_capacity_geometry_gate.json")
    observer_geometry_effect_cone = load("support_observer_geometry_effect_cone_gate.json")
    overlapping_observer_effect_compatibility = load("support_overlapping_observer_effect_compatibility_gate.json")
    overlapping_observer_multioutcome_effect = load("support_overlapping_observer_multioutcome_effect_gate.json")
    actual_carrier_observer_cp_refoliation = load("support_actual_carrier_observer_cp_refoliation_gate.json")
    prepublication_coherent_actual_core = load("support_prepublication_coherent_actual_core_gate.json")
    full_core_coherent_gl2_covariance = load("support_full_core_coherent_gl2_covariance_gate.json")
    minimal_joint_covariant_coherent_carrier = load("support_minimal_joint_covariant_coherent_carrier_gate.json")
    intrinsic_carrier_theta_descent = load("support_intrinsic_carrier_theta_descent_gate.json")
    k25_intrinsic_carrier_tower = load("support_k25_intrinsic_carrier_tower_gate.json")
    k26_four_support_carrier = load("support_k26_four_support_carrier_gate.json")
    k26_overlap_context_refoliation = load("support_k26_overlap_context_refoliation_gate.json")
    context_first_phase_tower = load("support_context_first_phase_tower_gate.json")
    occasional_observer_event = load("support_occasional_observer_event_gate.json")
    occasional_observer_future_append = load("support_occasional_observer_future_append_square_gate.json")
    two_observer_geometry_induction = load("support_two_observer_geometry_induction_gate.json")
    two_observer_geometry_drift = load("support_two_observer_geometry_drift_gate.json")
    three_observer_record_valuation = load("support_three_observer_record_valuation_composition_gate.json")
    disjoint_record_capacity_additivity = load("support_disjoint_record_capacity_additivity_gate.json")
    intrinsic_typed_event_capacity = load("support_intrinsic_typed_event_capacity_potential_gate.json")
    stratified_typed_growth = load("support_stratified_typed_growth_normalization_gate.json")
    overlap_capacity_locality = load("support_overlap_capacity_locality_gate.json")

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
        "cone_endpoint_mass_scaling": {
            "source": "support_law_state_endpoint_mass_scaling_gate.json",
            "pass": endpoint_mass_scaling["all_tests_pass"],
            "certifies": "inverse-epsilon active-mass divergence and K-epsilon condensation crossover at the closure endpoint",
        },
        "retirement_geometry_precursor_nonselection": {
            "source": "support_retirement_geometry_precursor_nonselection_gate.json",
            "pass": retirement_geometry["all_tests_pass"],
            "certifies": "replacement-birth precursor freedom and the absence of geometry selection by mass/status retirement",
        },
        "canonical_maximal_frontier_CSG_retirement": {
            "source": "support_canonical_maximal_frontier_csg_retirement_gate.json",
            "pass": canonical_frontier["all_tests_pass"],
            "certifies": "the intrinsic variable-width maximal-event frontier, exact retirement recursion and moments, DGC, and conditional N/log(N) continuum scaling",
        },
        "symmetric_endpoint_kernel_CSG_backreaction": {
            "source": "support_symmetric_endpoint_kernel_csg_backreaction_gate.json",
            "pass": symmetric_endpoint["all_tests_pass"],
            "certifies": "an all-depth marked-CSG endpoint-kernel theorem with exact normalization, Bell locality, DGC, and diagonal state-sensitive frontier backreaction",
        },
        "endpoint_kernel_provenance_tower_realization": {
            "source": "support_endpoint_kernel_provenance_tower_realization_gate.json",
            "pass": endpoint_provenance["all_tests_pass"],
            "certifies": "chart-safe provenance and incidence refinement on the peer cylinder, plus the exact support-closure/DGC no-go for installing a nonconstant kernel on the fixed tower",
        },
        "geometry_fibered_incidence_provenance_junction": {
            "source": "support_geometry_fibered_incidence_provenance_junction_gate.json",
            "pass": geometry_fibered_junction["all_tests_pass"],
            "certifies": "the conditional finite linked/peer incidence-fiber junction, common-boundary coisometries, normalized endpoint birth, and complete coherent cap rotation",
        },
        "overlapping_geometry_junction_seam_composition": {
            "source": "support_overlapping_geometry_junction_seam_composition_gate.json",
            "pass": overlapping_junction_seam["all_tests_pass"],
            "certifies": "the exact factor-three merged-boundary archive obstruction and the necessary-and-sufficient retention of the already-present Mayer-Vietoris boundary-allocation seam",
        },
        "three_geometry_junction_seam_associator": {
            "source": "support_three_geometry_junction_seam_associator_gate.json",
            "pass": three_junction_associator["all_tests_pass"],
            "certifies": "the exact affine GL(2,3) equivalence of the two three-cell parenthesizations, strict seam-chart cocycle, and preservation of the complete Fourier archive",
        },
        "four_geometry_junction_seam_pentagon": {
            "source": "support_four_geometry_junction_seam_pentagon_gate.json",
            "pass": four_junction_pentagon["all_tests_pass"],
            "certifies": "the exact Stasheff pentagon for five independently completed incidence-seam tree charts across all sixteen geometry branches",
        },
        "all_n_common_interface_geometry_junction_functor": {
            "source": "support_all_n_common_interface_geometry_junction_functor_gate.json",
            "pass": all_n_common_interface["all_tests_pass"],
            "certifies": "the all-finite-n allocation-seam torsor, binary-tree chart functor, and complete associahedron coherence for the common-source/cap cell family",
        },
        "triangle_nerve_geometry_junction_Cech_composition": {
            "source": "support_triangle_nerve_geometry_junction_cech_gate.json",
            "pass": triangle_nerve_junction["all_tests_pass"],
            "certifies": "the exact one-trit failure of original pairwise seams on the minimal cyclic cover and restoration by the derived nerve-cycle allocation coordinate",
        },
        "filled_triangle_geometry_junction_Cech_boundary": {
            "source": "support_filled_triangle_geometry_junction_cech_boundary_gate.json",
            "pass": filled_triangle_junction["all_tests_pass"],
            "certifies": "the exact removal of the nerve-cycle seam by a nonempty triple overlap and closure of all filled-triangle gluing charts",
        },
        "general_vertex_overlap_incidence_multinerve_descent": {
            "source": "support_general_vertex_overlap_incidence_multinerve_gate.json",
            "pass": general_vertex_multinerve["all_tests_pass"],
            "certifies": "the all-finite exact identification of global-mod-local conserved cycles with H1 of the component-sensitive cell--shared-vertex incidence multinerve",
        },
        "two_cell_shared_edge_Cech_mapping_cone": {
            "source": "support_two_cell_shared_edge_cech_mapping_cone_gate.json",
            "pass": two_cell_shared_edge["all_tests_pass"],
            "certifies": "the all-finite two-cell Mayer-Vietoris classification of shared-subgraph seam creation, duplicated local-cycle relations, and exact mapping-cone reconstruction",
        },
        "three_cell_shared_chain_Cech_total_complex": {
            "source": "support_three_cell_shared_chain_cech_total_complex_gate.json",
            "pass": three_cell_shared_chain["all_tests_pass"],
            "certifies": "the necessity of triple C0/C1 coherence and the all-finite graph-cover Cech--cellular total-complex quasi-isomorphism",
        },
        "causal_shadow_append_homotopy_naturality": {
            "source": "support_causal_shadow_append_naturality_gate.json",
            "pass": causal_shadow_append_naturality["all_tests_pass"],
            "certifies": "single-append naturality and disjoint-refoliation chain homotopy for the intrinsic maximal-shadow Cech archive, with injective order-independent H1 transport",
        },
        "causal_shadow_quantum_prism_lift": {
            "source": "support_causal_shadow_quantum_prism_lift_gate.json",
            "pass": causal_shadow_quantum_prism["all_tests_pass"],
            "certifies": "strict normalized-Haar Q transport, completed-instrument and nondiagonal-effect refoliation invariance, plus the separation between positive-branch phase selection and optional projective append cocycles",
        },
        "refoliation_phase_observability": {
            "source": "support_refoliation_phase_observability_gate.json",
            "pass": refoliation_phase_observability["all_tests_pass"],
            "certifies": "global X/Y observability of a projective square phase, its exact superselection by every proper/classical durable schedule algebra, and the need for a new complete-record quantum-eraser instrument",
        },
        "common_future_cross_comparison": {
            "source": "support_common_future_cross_comparison_gate.json",
            "pass": common_future_cross_comparison["all_tests_pass"],
            "certifies": "the cospan-relative partial-isometry comparison of inequivalent causal boundaries, its exact shared-cycle rank, positive instrument completion and invariance under every further common append",
        },
        "common_refinement_comparison_sectors": {
            "source": "support_common_refinement_comparison_sector_gate.json",
            "pass": common_refinement_sectors["all_tests_pass"],
            "certifies": "boundary-span classification of finite common-refinement sectors, exact refinement invariance of K, faithfulness on subdirect H1 relations and loss of cycle-blind classical overlap data",
        },
        "CSG_boundary_span_measure": {
            "source": "support_csg_boundary_span_measure_gate.json",
            "pass": csg_boundary_span_measure["all_tests_pass"],
            "certifies": "the exact separation between law-derived CSG history weights, selector-dependent classical boundary-span pushforwards and phase/eraser-dependent coherent span comparison",
        },
        "typed_endpoint_geometry_scaling_classification": {
            "source": "support_typed_endpoint_geometry_observables_gate.json; support_typed_endpoint_geometry_scaling_gate.json; support_typed_endpoint_geometry_heldout_gate.json; support_typed_endpoint_midpoint_crosscheck_gate.json",
            "pass": (
                typed_geometry_calibration["classification"]["repair_candidates_improving_both_scales_above_noise"] == []
                and typed_geometry_scaling["classification"]["large_N_two_scale_repair_candidates"] == ["biased_strong_assortative"]
                and typed_geometry_heldout["pass"]
                and not typed_midpoint_crosscheck["pass"]
            ),
            "certifies": "genuine D41 type/state response in unmarked causal geometry, a held-out large-N interval-abundance repair, and its independent failure to repair exact-size-calibrated midpoint scaling",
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
        "fresh_cycle_law_state_intervention_discriminator": {
            "source": "support_fresh_cycle_law_state_intervention_gate.json",
            "pass": fresh_cycle_law_state["all_tests_pass"],
            "certifies": "a fresh rank-two closure separates h-dependent publication from transport through a causally prepared cut, while explicit projective global-Omega towers reproduce the same passive records without supplying a causal intervention rule; do-intervention and boundary conditioning differ by an exact 8/9 holonomy-marginal TV",
        },
        "fresh_publication_causal_comb_memory_allocation": {
            "source": "support_fresh_publication_causal_comb_memory_gate.json",
            "pass": fresh_publication_comb_memory["all_tests_pass"],
            "certifies": "the diagonal global-Omega publication tower admits a causally normalized hidden-memory comb indistinguishable from fresh joint birth under visible pointer interventions; N independent sharp F3^2 publications cost at least 9^N deterministic primordial states, while fixed nine-state memory forces maximal cross-cycle dependence",
        },
        "all_rank_joint_birth_seam_functor": {
            "source": "support_all_rank_joint_birth_seam_functor_gate.json",
            "pass": all_rank_joint_birth_seam["all_tests_pass"],
            "certifies": "intrinsic-fiber joint birth composes on every H1 rank and refoliation square conditional on a positive projective Omega; arbitrary overlap covers globalize after Mayer-Vietoris seam retention, whose uniform conditional entropy is exactly s ln(3), while functoriality does not select Haar amplitudes",
        },
        "mayer_vietoris_TQFT_entropy_junction": {
            "source": "support_mayer_vietoris_tqft_entropy_junction_gate.json",
            "pass": seam_tqft_entropy_junction["all_tests_pass"],
            "certifies": "one F3 Mayer-Vietoris seam trit equals one candidate D(Z3) topological entropy unit ln(3), while the K(2,4) control and 12769-cover census prove that raw flat-gauge edge entanglement also contains nonseam cut data; no physical TEE or center functor is promoted",
        },
        "pointed_TV_thickened_seam_entropy": {
            "source": "support_pointed_tv_thickened_seam_entropy_gate.json",
            "pass": pointed_tv_thickened_seam["all_tests_pass"],
            "certifies": "inside the conditional D(Zp) vacuum bridge, exact 2D boundary-matched subtraction gives Q_annulus=2s ln(p), while an independent disk Kitaev-Preskill calculation gives gamma=ln(p); hence the CST seam is s gamma=Q_annulus/2, robust across 120 regulator/factorization controls",
        },
        "CST_pointed_double_boundary_functor": {
            "source": "support_cst_pointed_double_boundary_functor_gate.json",
            "pass": pointed_double_boundary_functor["all_tests_pass"],
            "certifies": "the conditional D(H1) bridge has a unique positive composable boundary coisometry that pushes flux forward and descends kernel-trivial charge, compresses candidate S and transport T, and requires both seam flux and dual seam provenance for lossless overlap gluing; physical modular/ribbon selection remains absent",
        },
        "causal_modular_S_boundary_rotation": {
            "source": "support_causal_modular_s_boundary_rotation_gate.json",
            "pass": causal_modular_s_rotation["all_tests_pass"],
            "certifies": "the unpolarized torus quarter-turn becomes exactly the pointed-double D(Z3) modular S after partial Fourier transform, but the canonical timelike-core temporal class forces an invariant meridian line while every S-like exchange has none; the actual three crown frames exhaust the allowed oriented tau-preserving shears, so physical modular S is excluded as an invertible endomorphism of this causal boundary category",
        },
        "polarization_forgetting_modular_descent": {
            "source": "support_polarization_forgetting_modular_descent_gate.json",
            "pass": polarization_modular_descent["all_tests_pass"],
            "certifies": "after charge Fourier transform every Q_f is normalized pushforward of both torus holonomies and intertwines all 24 SL(2,3) maps; the unique positive uniform contraction of the four temporal-line contexts commutes with every Q_f while leaving modular S nontrivial, conditionally realizing emergent modular descent as a noninvertible boundary evaluation rather than fixed-polarization causal evolution",
        },
        "polarization_retirement_sink_channel": {
            "source": "support_polarization_retirement_sink_channel_gate.json",
            "pass": polarization_retirement_sink["all_tests_pass"],
            "certifies": "the existing no-deletion retirement ontology can move the temporal-line context into an immutable four-state sink, yielding a deterministic CPTP accessible traceout that is SL(2,3)-covariant, spectator-local, and natural for all Q_f; the coherent uniform-line cap is instead a trace-decreasing invariant-sector boundary outcome and is not selected by the phase-blind Bell-compatible retirement law",
        },
        "completed_region_polarization_instrument": {
            "source": "support_completed_region_polarization_instrument_gate.json",
            "pass": completed_polarization_instrument["all_tests_pass"],
            "certifies": "the invariant/complement polarization measurement and existing yes/no geometry cap form a normalized strongly positive four-outcome completed-boundary instrument; unread line outcomes recover sink traceout and the old geometry functional, all unread outcomes recover classical decorated CSG, and the retained invariant outcome on the uniform line state gives the coherent cap without changing bulk or retirement laws",
        },
        "covariant_exact_sum_channel_purity": {
            "source": "support_covariant_exact_sum_purity_theorem_gate.json",
            "pass": exact_sum_purity["all_tests_pass"],
            "certifies": "the all-finite exact-sum Stinespring/Gram normal form, minimum provenance capacity, universal classical-convolution output diagonal, exact environment-collinearity purity criterion, and nonuniqueness under translation covariance",
        },
        "full_covariant_pure_output_feasibility": {
            "source": "support_full_covariant_pure_output_feasibility_gate.json",
            "pass": full_covariant_purity["all_tests_pass"],
            "certifies": "the complete F3^2 translation-covariant exact-sum channel cone as a Bochner product of simplices, a strict finite-heat purity obstruction across all 9^9 extreme kernels, and the exceptional coherent-Haar zero-sector escape",
        },
        "all_causet_edge_haar_state_process": {
            "source": "support_all_causet_edge_haar_state_gate.json",
            "pass": all_causet_edge_haar["all_tests_pass"],
            "certifies": "the all-finite-causet projective coherent edge-Haar section after its ray is chosen, exact append/refoliation factorization, the materialized-incidence-read partial-trace obstruction, and the composable view-aware recovery restriction for deterministic archive views",
        },
        "rank_one_closure_publication_process": {
            "source": "support_rank_one_closure_publication_process_gate.json",
            "pass": rank_one_publication_process["all_tests_pass"],
            "certifies": "conditional integration of one intrinsic rank-one sharp holonomy-publication instrument with the D45 carrier, including gauge/affine covariance, cylinder marginalization, spectator locality, disjoint refoliation and the exact do-versus-conditioning distinction",
        },
        "growth_drive_maxcal_nonselection": {
            "source": "support_growth_drive_maxcal_nonselection_gate.json",
            "pass": growth_drive_nonselection["all_tests_pass"],
            "certifies": "the all-finite hard-constraint MaxCal reference-dependence theorem, exact covariance/projectivity uniformity obstruction, two-law nonuniqueness witness, identity-channel no-growth counterexample, and separation of update, rate, branch and publication dynamics without adopting CSG",
        },
        "amplitude_fiber_blind_lift": {
            "source": "support_amplitude_fiber_blind_lift_gate.json",
            "pass": amplitude_fiber_blind_lift["all_tests_pass"],
            "certifies": "the faithful amplitude/operator lift through the strict D45 edge-Haar functor, preservation of every base refoliation equation and defect, positive record-Gram modification of off-diagonal history coherence, and separation of forward amplitudes from future-effect conditioning",
        },
        "minimal_holonomy_controlled_geometry_amplitude": {
            "source": "support_minimal_holonomy_controlled_geometry_amplitude_gate.json",
            "pass": minimal_holonomy_geometry_amplitude["all_tests_pass"],
            "certifies": "the exact zero/nonzero GL(2,3)-orbit classification of positive nondemolition holonomy-controlled binary geometry amplitudes and one non-fibre-blind gauge-covariant, spectator-local, refoliation-compatible witness without using CSG",
        },
        "global_holonomy_amplitude_extension": {
            "source": "support_global_holonomy_amplitude_extension_gate.json",
            "pass": global_holonomy_amplitude_extension["all_tests_pass"],
            "certifies": "the Doob/harmonic classification of positive path-consistent growth deformations, failure of direct all-child C52 normalization on refoliation despite spectator-odds locality, exact finite-cap repair with horizon dependence, and fibre-blindness of the minimal autonomous exponential potential",
        },
        "newborn_increment_martingale": {
            "source": "support_newborn_increment_martingale_gate.json",
            "pass": newborn_increment_martingale["all_tests_pass"],
            "certifies": "constant-only harmonic functions on compressed finite Haar holonomy, the one-parameter GL-invariant positive archive-martingale family as Radon--Nikodym data, and exact preservation of geometry marginals by normalized increment-only weights",
        },
        "decoration_extension_fiber": {
            "source": "support_decoration_extension_fiber_gate.json",
            "pass": decoration_extension_fiber["all_tests_pass"],
            "certifies": "surjectivity and exact 9^k fiber cardinality for every edge-first decorated maximal append, injectivity of the new-star incidence increment, unit normalized-Haar branch mass, and the separation of raw multiplicity or supplied charge constraints from core conservation",
        },
        "backreaction_origin_cycle_capacity": {
            "source": "support_backreaction_origin_cycle_capacity_gate.json",
            "pass": backreaction_origin_cycle_capacity["all_tests_pass"],
            "certifies": "the finite-instrument effect-operator normal form for diagonal geometry backreaction and the conditional causal-cycle-capacity model's exact additive, projective, refoliation-covariant, spectator-local support restriction",
        },
        "cycle_capacity_geometry": {
            "source": "support_cycle_capacity_geometry_gate.json",
            "pass": cycle_capacity_geometry["all_tests_pass"],
            "certifies": "the all-size chain/antichain zero-cost obstruction to geometry selection by finite causal-cycle capacity and exact seven-event support and intrinsic-geometry diagnostics",
        },
        "observer_geometry_effect_cone": {
            "source": "support_observer_geometry_effect_cone_gate.json",
            "pass": observer_geometry_effect_cone["all_tests_pass"],
            "certifies": "the exact observer-readable GL-invariant all-child diamond effect cone, 20 non-scalar extreme points, and a formally central-sector-controlled witness passing normalization, refoliation and sector-conditioned spectator tests; neither causal access to that control by every newborn nor the sector-forgotten Bell identity is certified, and the comparison laws are unselected",
        },
        "overlapping_observer_effect_compatibility": {
            "source": "support_overlapping_observer_effect_compatibility_gate.json",
            "pass": overlapping_observer_effect_compatibility["all_tests_pass"],
            "certifies": "conditional on the canonical Haar restriction, the exact hexagonal binary effect body for two theta observers sharing one holonomy trit, exclusion of the contradictory sharp corners, and survival of non-scalar effects with maximum contrast 2/3",
        },
        "overlapping_observer_multioutcome_effect": {
            "source": "support_overlapping_observer_multioutcome_effect_gate.json",
            "pass": overlapping_observer_multioutcome_effect["all_tests_pass"],
            "certifies": "conditional on canonical Haar restriction, the exact eight-dimensional five-outcome overlap body, its 105 vertices, exclusion of all 20 sharp non-scalar D53 extremes, and survival of 100 intrinsically unsharp non-scalar extremes with maximum geometry TV 2/3",
        },
        "actual_carrier_observer_CP_refoliation": {
            "source": "support_actual_carrier_observer_cp_refoliation_gate.json",
            "pass": actual_carrier_observer_cp_refoliation["all_tests_pass"],
            "certifies": "the corrected seven-orbit K(2,4) append carrier and 729-state G=F3^2 public record, the exact 301-vertex overlap-compatible body with full-core maximum TV 8/9, automatic CP refoliation for canonical strongly nondemolition diagonal instruments on all 324 local two-birth squares, and failure of a same-effect record-disturbing completion",
        },
        "prepublication_coherent_actual_core": {
            "source": "support_prepublication_coherent_actual_core_gate.json",
            "pass": prepublication_coherent_actual_core["all_tests_pass"],
            "certifies": "conditional on the direct tensor-square coherent lift, the scalar/full-core distinction, the 15-dimensional non-Abelian diagonal-S4 commutant on M4 tensor M4, failure of the raw invariant phase-orbit square-root instrument under strict branch refoliation for every positive sharpness, and a positive complete informative four-isotypic-sector center quotient",
        },
        "full_core_coherent_GL2_covariance": {
            "source": "support_full_core_coherent_gl2_covariance_gate.json",
            "pass": full_core_coherent_gl2_covariance["all_tests_pass"],
            "certifies": "the exact projective character-set obstruction showing that the C57 M4 tensor M4 candidate has only the identity/component-exchange stabilizer inside internal GL(2,3), despite faithful rank-six holonomy support, so it and its S4 center are intrinsic only after a decoration frame is supplied",
        },
        "minimal_joint_covariant_coherent_carrier": {
            "source": "support_minimal_joint_covariant_coherent_carrier_gate.json",
            "pass": minimal_joint_covariant_coherent_carrier["all_tests_pass"],
            "certifies": "the exact 24-character minimum for faithful projective GL(2,3)xS4 covariance, its rank-one transitive structure and five-sector Abelian commutant, the normalized informative refoliating phase-frame construction, and the distinct 241-character minimum required to preserve the old C57 tensor frame",
        },
        "intrinsic_carrier_theta_descent": {
            "source": "support_intrinsic_carrier_theta_descent_gate.json",
            "pass": intrinsic_carrier_theta_descent["all_tests_pass"],
            "certifies": "the nonsplit full-to-theta restriction sequence, exact absence of the old M4 simplex from every scalar read, and—conditional on C58—the section-free Haar recovery of eight GL(2,3)-covariant old-M3 qutrit sectors per theta chart, with two charts sewing into four projective-axis M6 sectors and exact shared-cycle Fubini descent",
        },
        "k25_intrinsic_carrier_tower": {
            "source": "support_k25_intrinsic_carrier_tower_gate.json",
            "pass": k25_intrinsic_carrier_tower["all_tests_pass"],
            "certifies": "the exact failure of the 40-state five-branch rankwise minimum under four-face support locality, the unique 120-state minimum support-natural carrier as five disjoint S5-covariant D55 face sectors, its eleven-sector Abelian commutant, and—conditional on the uniform phase fiducial—exact C58/C59 Haar compatibility on all twenty K(2,5)-to-K(2,4)-to-K(2,3) chains",
        },
        "k26_four_support_carrier": {
            "source": "support_k26_four_support_carrier_gate.json",
            "pass": k26_four_support_carrier["all_tests_pass"],
            "certifies": "the all-n literal four-support carrier formula dim C_n=24 binom(n,4), its exact support-intersection law and exhaustive 360-state K(2,6) realization, together with the negative theorem that its commutant is C^13 direct-sum M2 direct-sum M2 and the uniform phase effects generate this non-Abelian algebra, falsifying direct extension of C58/C60 strict refoliation",
        },
        "k26_overlap_context_refoliation": {
            "source": "support_k26_overlap_context_refoliation_gate.json",
            "pass": k26_overlap_context_refoliation["all_tests_pass"],
            "certifies": "the absence of an S6-equivariant distinguished-parent pointer, the identification of D59 noncommutativity with coherent inter-support recoupling, the five-dimensional D55 collapse under support expectation, the 0.791643 subnormalization of compressed old roots, and—conditional on support publication—the normalized covariant commuting 105-outcome direct sum of fifteen literal C58 instruments",
        },
        "context_first_phase_tower": {
            "source": "support_context_first_phase_tower_gate.json",
            "pass": context_first_phase_tower["all_tests_pass"],
            "certifies": "exact context-first descent on all thirty K(2,6)-to-K(2,5)-to-K(2,4) support chains and its inequivalence to C60 already at rank five: effect spans 20 versus 8, generated algebras 25 versus 11, full-span intersection two, with a common D55 quotient only after support dephasing",
        },
        "occasional_observer_event": {
            "source": "support_occasional_observer_event_gate.json",
            "pass": occasional_observer_event["all_tests_pass"],
            "certifies": "the CPTP Bernoulli support-publication channel, pure global Stinespring and pure conditional branches, exact multiplicative coherence survival, record-blind diagonal geometry nonresponse, and the necessity of coherent future comparison or explicit record feedback for observer frequency to affect geometry",
        },
        "occasional_observer_future_append": {
            "source": "support_occasional_observer_future_append_square_gate.json",
            "pass": occasional_observer_future_append["all_tests_pass"],
            "certifies": "serial publication-to-feedback causality and its distinction from a same-update joint instrument, plus the first actual K(2,6) observer/anchor append square on which both a coherent support effect and a relational published-record kernel change the later intrinsic relation x<g while remaining positive, pure under dilation, branchwise refoliating and S6 covariant; the opposite response signs prove that observer frequency alone is not a geometry law",
        },
        "two_observer_geometry_induction": {
            "source": "support_two_observer_geometry_induction_gate.json",
            "pass": two_observer_geometry_induction["all_tests_pass"],
            "certifies": "the exact two-observer common-future induction trilemma: universal state-independent two-sided projectivity scalarizes classical geometry response; uniform-Omega martingale induction survives with beta_2=(5/4)beta_1 and a nonunique positive lift interval but fixes every unread hazard-averaged geometry marginal; active publication or coherent joint dynamics is required for unconditional geometry drive",
        },
        "two_observer_geometry_drift": {
            "source": "support_two_observer_geometry_drift_gate.json",
            "pass": two_observer_geometry_drift["all_tests_pass"],
            "certifies": "the exact affine Doob-drift positivity interval [-1/24,7/48], a nonzero ensemble geometry response on the actual two-observer cell, and the duplicate-publication obstruction to raw event-count drive; the literal log-atom valuation survives the finite order, S6, locality, purity and duplication gates, while D67 later separates it from integer generator count and its use, scale and sign remain unselected",
        },
        "three_observer_record_valuation": {
            "source": "support_three_observer_record_valuation_composition_gate.json",
            "pass": three_observer_record_valuation["all_tests_pass"],
            "certifies": "the exact 1,2,4,7 accessible-algebra atom census on the three-observer four-of-six carrier, the missing-000 non-Boolean defect 3-log2(7), flat duplicate-idempotent endpoint-coboundary composition, and nonselection between Hartley capacity, minimum binary-generator count, and a continuum of lower-context-compatible valuations",
        },
        "disjoint_record_capacity_additivity": {
            "source": "support_disjoint_record_capacity_additivity_gate.json",
            "pass": disjoint_record_capacity_additivity["all_tests_pass"],
            "certifies": "the exact nonimplication of Cartesian support and additive common-future drift from Bell/refoliation locality, including a positive nonzero-synergy counterexample; conditional on full tensor support, isomorphism invariance, normalization, monotonicity and tensor additivity, Hartley log dimension is the unique state-independent finite-algebra capacity",
        },
        "intrinsic_typed_event_capacity": {
            "source": "support_intrinsic_typed_event_capacity_potential_gate.json",
            "pass": intrinsic_typed_event_capacity["all_tests_pass"],
            "certifies": "the five-dimensional intrinsic operational type signature, composite closure-publication structure, vector-valued hidden/public/seam capacity ledger, exact signed Hartley-Mobius interaction coordinates, scalar-capacity role degeneracy, and nonselection of the covector mapping these features to geometry response",
        },
        "stratified_typed_growth": {
            "source": "support_stratified_typed_growth_normalization_gate.json",
            "pass": stratified_typed_growth["all_tests_pass"],
            "certifies": "the stratification of causal geometry proposals, conditional publication outcomes and conditional seam fibers; exact factor-nine cylinder overcounting under flat type competition; existence but nonselection of a locally normalized typed response; and failure of global one-move softmax refoliation for unequal local partition functions unless a separate covariant scheduler is supplied",
        },
        "overlap_capacity_locality": {
            "source": "support_overlap_capacity_locality_gate.json",
            "pass": overlap_capacity_locality["all_tests_pass"],
            "certifies": "ambient cycle-increment-only positive weights are Bell local on the full precursor domain only if constant; raw overlap selects a geometric family before that locality test, while precursor-local nonlinear responses remain raw-flat but fail generic normalization; strict current-maxima eligibility loses shared-parent support and gives only chains from a singleton seed; clock rescaling cannot repair embedded jump probabilities; the local-capacity and Doob alternatives are already C53/D52 and D48, not new selected laws",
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
            "id": "D36",
            "status": "derived_contract",
            "observable": "fresh-cycle discrimination of publication law, transported cut-state record, and whole-history boundary correlation",
            "prediction": "the final theta birth raises cycle rank from zero to two and creates a nine-valued F3^2 holonomy h'; after a complete h'-blind reset of the current archive, every causal h'-blind read has zero information about h', whereas controlled closure-copy has I(h':R)=ln(9) and dephases a coherent source; an accessible common-latent cut record also carries ln(9) but reset removes it, proving that fresh closure distinguishes a new law from transport through the current cut; it does not distinguish the law by passive statistics from every global state, because explicit independent-pair and common-latent whole-history Omega towers are projectively consistent, exchangeable, affine-F3^2 covariant, and give every future pair ln(9) without defining a causal channel; surgical do(R=0) preserves the uniform h' marginal while boundary conditioning on R=0 selects h'=0, an exact TV difference 8/9, so projectivity alone supplies no intervention rule",
            "dependencies": ["D35 h-blind data-processing theorem", "fresh rank-two theta closure", "causal-cut factorization", "projective whole-history state", "surgical intervention semantics"],
            "scope": "the causal theorem holds at every finite depth under causal freshness and h'-blind channels; the two displayed global-Omega towers exist algebraically at every finite N and are checked explicitly through five closures, but their passive correlations are not promoted to a causal process or a selected final-boundary interpretation",
            "source": "fresh_cycle_law_state_intervention_theorem.md; support_fresh_cycle_law_state_intervention_gate.json",
            "falsifier": "a causal h'-blind post-reset channel producing positive fresh-record information, failure of projective restriction for either displayed Omega tower, or equivalence of surgical intervention and boundary conditioning on the certified pair",
        },
        {
            "id": "D37",
            "status": "derived_contract",
            "observable": "causal-comb realizability and primordial-memory cost of repeated fresh holonomy publication",
            "prediction": "the visible sharp-publication comb P(h,R|x)=delta_(R,h)/9 is causally normalized and independent of every visible pointer intervention x; it has two exactly identical visible realizations, a generative joint birth of h and R and a causal hidden-tape model h=R=lambda with I(h:R|lambda)=0, so visible resets do not distinguish law from inaccessible cosmological common cause and the diagonal global-Omega tower does admit a causal realization; the equivalence has an exact resource price: if N independent uniform F3^2 holonomies are deterministic functions of D primordial states with no fresh generative transition, entropy forces D>=9^N, while a fixed nine-state full-support latent makes every pair maximally dependent with mutual information ln(9), the displayed identity tower having equality probability one versus 1/9 for independent closures; a coherent nine-dimensional tape can match one affine-covariant joint-birth isometry, but N independent coherent factors inherit dimension 9^N; therefore positive fresh-fact entropy rate requires an unbounded boundary tape or a closure transition that generates fresh correlated h/record pairs",
            "dependencies": ["D35 durable-source no-publication theorem", "D36 fresh-cycle intervention classification", "causal-comb normalization", "deterministic memory entropy bound", "affine-F3^2 joint-birth isometry"],
            "scope": "all finite N for the analytic log-dimension bound and the displayed product/common-latent combs, checked numerically through N=8 for memory scaling and at two disjoint closures for refoliation; the theorem prices rather than forbids an infinite Hartle-Hawking tape, and it does not derive the joint-birth amplitudes or select the publication law",
            "source": "fresh_publication_causal_comb_memory_theorem.md; support_fresh_publication_causal_comb_memory_gate.json",
            "falsifier": "a fixed finite deterministic primordial memory producing independent full-support nine-valued records at arbitrary N without a generative transition, failure of causal normalization for either displayed comb, or a visible-pointer intervention separating their certified process tensors",
        },
        {
            "id": "D38",
            "status": "derived_contract",
            "observable": "all-rank composition, refoliation, and overlap descent of the conditional joint-birth publication instrument",
            "prediction": "for every finite surjective F3 holonomy restriction f:H_child->H_parent with rank jump r, the affine fiber f^{-1}(x) is an intrinsic 3^r-element pointer and every positive projectively compatible Omega disintegration defines an isometric joint birth; consecutive births compose by telescoping conditional weights and alternative spacelike orders are related by the canonical final-class archive interchanger, while flat endpoint-potential phases compose and a nonflat path phase obstructs refoliation; uniform counting amplitudes are one admissible case with fresh entropy r ln(3), not a consequence of coherence; for every cover G=U union V, retaining the Mayer-Vietoris seam of dimension s=c(U intersection V)-c(U)-c(V)+c(G) completes compatible local H1 data to an injective global ledger, with exact uniform conditional seam entropy s ln(3); the seam quantity is not yet certified as topological entanglement entropy, and neither the publication trigger nor Omega is selected",
            "dependencies": ["D32 intrinsic H1 restriction ledger", "D37 causal joint-birth presentation", "positive projective Omega disintegration", "flat phase/interchanger data", "Mayer-Vietoris seam retention"],
            "scope": "all finite surjective H1 restrictions over F3 for the analytic fiber/disintegration and seam statements; corroborated on 33866 births, 16932 two-birth squares, and 12769 four-vertex covers; the theorem is conditional on supplied Omega and does not derive the publication trigger, Haar amplitudes, or a TQFT/continuum interpretation",
            "source": "all_rank_joint_birth_seam_functor_theorem.md; support_all_rank_joint_birth_seam_functor_gate.json",
            "falsifier": "a nonisometric positive disintegration, a failed restriction/refoliation square, a cover not made injective by the predicted seam complement, or a proof that current CST axioms uniquely select a different amplitude family",
        },
        {
            "id": "D39",
            "status": "derived_contract",
            "observable": "causal precursor geometry of replacement births in the bounded retirement process",
            "prediction": "the existing retirement contracts do not determine it: one newborn over two opaque singleton parents has three parent-exchange precursor orbits, two exchangeable newborns have seven, and a common-future requirement still leaves three retirement orbits; all 336 local survive/retire policy pairs commute on disjoint transactions, while the same survival mass update realizes ordering fractions 0,1/3,2/3 and heights one or two on the minimal witness; an induced block-union order is canonical only when the ambient causet is retained, because append-only growth cannot add relations between old events later, so the missing datum is the precursor down-set of each replacement event",
            "dependencies": ["fixed-width retirement transaction", "append-only causal order", "parent/birth exchange covariance", "branch-resolved disjoint refoliation"],
            "scope": "exact opaque-parent finite classification and disjoint-policy exhaustion; policies using extra internal boundary structure are not classified, and no replacement-birth precursor law or coupled ambient-CSG/retirement kernel is selected",
            "source": "retirement_geometry_precursor_nonselection_theorem.md; support_retirement_geometry_precursor_nonselection_gate.json",
            "falsifier": "a unique local covariant precursor orbit, failure of disjoint DGC for all but one orbit, or a derivation of replacement precursors from the existing mass/charge/status records",
        },
        {
            "id": "D40",
            "status": "derived_contract",
            "observable": "intrinsic maximal-event working frontier under transitive-percolation CSG",
            "prediction": "if K_n is the number of maximal events after n births, then K_(n+1)=1+Binomial(K_n,1-p) exactly and K_n is a sum of independent Bernoulli((1-p)^j) variables; at fixed p its limiting mean is 1/p, its variance is (1-p)/[p(2-p)], and one old maximum retires per append on average without deleting any archived event; 12131 direct-selection transitions generate all 4824 naturally labelled six-event causets and 376292 disjoint append squares close exactly, while complete path weight p^(Hasse links)(1-p)^(incomparable pairs) proves DGC; on the independently tuned d=4 trajectory p(N)~(a log N+b)/N the frontier therefore grows as N/(a log N+b), divergent but subextensive; this ambient geometry coupling p is structurally inequivalent to the fixed-width pair-survival q0",
            "dependencies": ["transitive-percolation CSG coupling p", "intrinsic maximal-event read Max(C)", "append-only immutable archive", "conditional d=4 p(N) tuning for the scaling corollary"],
            "scope": "exact at every finite rank for transitive percolation, with exhaustive natural-causet and DGC checks through six events; the N/log(N) statement is conditional on the previously fitted p(N) trajectory, and neither decoration-sensitive backreaction, selection of p, continuum manifoldlikeness, nor an identification p=1-q0 is derived",
            "source": "canonical_maximal_frontier_csg_retirement_theorem.md; support_canonical_maximal_frontier_csg_retirement_gate.json",
            "falsifier": "a transitive-percolation append violating the binomial maximal-tip recursion, a final-causet path-weight mismatch, failure of a disjoint append square, or a derivation from existing contracts that identifies its transition support with the fixed-width q0 process",
        },
        {
            "id": "D41",
            "status": "derived_contract",
            "observable": "Bell-local and DGC-compatible diagonal state backreaction through durable endpoint types",
            "prediction": "for a finite durable type set with full-support newborn state mu, independently selecting old event x with probability p(a_x,b) and taking transitive closure gives normalized precursor weight mu(b) product_(x in Max(P))p(a_x,b) product_(y outside P)[1-p(a_y,b)]; matched-read Bell spectators cancel exactly, while the two-birth antichain proves DGC iff p(a,b)=p(b,a) on supported type pairs; the complete history weight is a final marked-causet function, product mu times endpoint factors on Hasse links and incomparable pairs; the maximal frontier becomes type-sensitive with E[K_a(n)]=mu_a[1-(1-r_a)^n]/r_a, r_a=sum_b mu_b p(a,b), so changing the diagonal cosmological type state changes geometry while stationary retirements still balance one per append; 160293 masks, 86751 marked five-event causets, 111573 DGC squares, and 59976 Bell comparisons pass exactly, and an asymmetric source-only control fails",
            "dependencies": ["primitive durable endpoint type on every marked event", "full-support diagonal newborn type state mu", "positive symmetric endpoint kernel p(a,b)", "append-only transitive closure"],
            "scope": "all finite causets in the abstract marked transitive-percolation model; this is diagonal state-to-geometry backreaction with a classical retained type record, not coherent quantum geometry; the actual all-causet type functor, its chart-independent realization from the incidence/provenance archive, and selection of p and mu remain conditional/open",
            "source": "symmetric_endpoint_kernel_decorated_csg_theorem.md; support_symmetric_endpoint_kernel_csg_backreaction_gate.json",
            "falsifier": "a marked parent violating normalization, a disjoint spectator changing a matched-read transition ratio, a symmetric-kernel growth diamond failing, or failure to realize the primitive endpoint type on the project's conserved provenance archive",
        },
        {
            "id": "D42",
            "status": "derived_finite_support",
            "observable": "realization of the symmetric endpoint kernel on the certified A3-to-A6 provenance tower",
            "prediction": "the named newborn provenance trit is invariant across 7614 anchor-chart comparisons and admits a nine-outcome permutation-covariant three-edge incidence refinement, with 19683 three-birth refinements commuting and marginalizing exactly; the raw no-peer-link cylinder and final E6 archive refoliate in all six orders, but the cylinder has probability only 109/576 because positive linked-cap outcomes carry 467/576 and change the minimal Hasse support from six edges/cycle rank two to four edges/cycle rank zero; locally renormalizing the fixed peer tower produces 162 order failures with maximum exact DGC defect 4/665, while the constant-kernel control has zero defect; analytically the equal/different two-peer normalization masses differ by (q_same-q_different)^2/3, so every nonconstant equality/difference kernel requires geometry-indexed provenance fibers rather than scalar restriction to this tower",
            "dependencies": ["D41 symmetric endpoint-kernel law", "certified A3-to-A6 pseudonatural provenance tower", "conditional Haar provenance prior", "candidate t=g0+g1+g2 incidence refinement"],
            "scope": "exact on the fixed three-peer duplicate-cap support and analytic for the Haar equality/difference restricted-normalization family; the edge-flux identification is certified only on this peer cylinder, and the result is a support-closure no-go rather than a rejection of the abstract marked-CSG law or conserved incidence growth",
            "source": "endpoint_kernel_provenance_support_closure_no_go.md; support_endpoint_kernel_provenance_tower_realization_gate.json",
            "falsifier": "a normalized nonconstant endpoint kernel closed on the same fixed peer carrier with zero third-peer DGC defect, or a geometry-indexed linked/peer provenance completion whose comparison maps fail the predicted need for distinct fibers",
        },
        {
            "id": "D43",
            "status": "derived_contract",
            "observable": "environment record and output purity of a deterministic exact-sum coarse-graining channel",
            "prediction": "for every finite abelian decoration group G, any CPTP channel sending each basis pair ket(x,y) deterministically to ket(x+y) has a Stinespring form ket(x,y) -> ket(x+y) tensor e_(x,y) in which the card(G) decomposition records at every fixed sum are orthonormal; equivalently the channel is classified by a positive Gram matrix whose fixed-sum blocks are identities, so its minimum environment dimension is at least card(G), its output diagonal on every coherent input is the classical sum-fiber probability, and its output is pure exactly when the conditional environment vectors E_s=sum_q c_(s,q)e_(s,q) are all collinear; deterministic pure coarse states are therefore possible only through a joint input/environment alignment not selected by exact addition itself",
            "dependencies": ["finite abelian edge-decoration ledger", "exact deterministic sum read", "complete positivity and trace preservation", "Stinespring dilation"],
            "scope": "analytic for every finite abelian G; the sum/relative coordinate and translation-kernel refinement additionally assumes odd order, while this contract alone neither selects an environment Gram kernel nor forbids a specially aligned pure input",
            "source": "covariant_exact_sum_channel_purity_theorem.md; support_covariant_exact_sum_purity_theorem_gate.json",
            "falsifier": "a deterministic exact-sum CPTP channel with a nonclassical output diagonal, environment dimension below card(G), a fixed-sum record Gram block other than identity, or a pure output with noncollinear conditional environment vectors",
        },
        {
            "id": "D44",
            "status": "derived_finite_support",
            "observable": "whether any translation-covariant exact-sum environment can purify the finite F3^2 heat append state",
            "prediction": "on the certified F3^2 two-append block, every translation-covariant exact-sum Gram kernel has the Bochner form g(u,v)=sum_(k,l)w_(k,l)chi_k(u)chi_l(v), with w>=0 and sum_k w_(k,l)=1/9; hence the complete channel cone is a product of nine 8-simplices with 9^9 extreme points, and a pure output exists iff one sum-character shift per nonzero relative Fourier sector makes all sector vectors collinear; finite heat has all nine sectors nonzero, normalized magnitude-profile rank four, minimum alignment defect 0.732636161568 and cone-wide purity bound at most 0.922460661278, so no channel in the full covariant cone yields any pure coarse output; coherent Haar escapes because its eight nontrivial relative sectors vanish, but neither the state nor a unique mixed channel is selected",
            "dependencies": ["D43 exact-sum Gram classification", "G=F3^2", "independent input-translation covariance", "the certified finite edge-heat amplitude"],
            "scope": "exact analytic cone and pure-feasibility classification for one F3^2 two-label blocking cell, with machine checks of generic interior kernels; it is not an all-causet RG theorem, does not forbid non-trace-preserving completed-boundary outcomes, and does not select coherent Haar",
            "source": "covariant_exact_sum_channel_purity_theorem.md; support_full_covariant_pure_output_feasibility_gate.json",
            "falsifier": "a nonnegative Bochner kernel outside the uniform-relative-marginal classification, character alignment of all nonzero finite-heat sectors, a covariant finite-heat output of purity one, or a nontrivial relative Fourier sector in the coherent-Haar control",
        },
        {
            "id": "D45",
            "status": "derived_contract",
            "observable": "all-causet projectivity of the chosen coherent edge-Haar state and its deterministic materialized views",
            "prediction": "once the trivial coherent-character ray is supplied as cosmological state data, every finite causet C carries Omega_C=tensor_(e in E(C))|+><+|_e; maximal append preserves all old Hasse edges and factors the child carrier into parent and new-edge factors, every independent-birth square differs only by the newborn swap, and automorphisms permute equal factors, so the edge state is projective and DGC/refoliation covariant on all finite causets; its incidence pushforward is uniform on Im(B_+) and every nonzero linear cycle read is Haar, giving t=1/3, r=1 and compatibility 0<q0<1; however, orthogonally copying a recomputed full incidence view and then using bare partial trace dephases the old archive to purity 9^(-rank_F3 B_+) at trace distance 1-9^(-rank_F3 B_+), while increment-only reads have zero disturbance; for any deterministic archive view f_C, the channel that reversibly uncomputes the child view, traces the new edges and zeroed child view, prepares a parent view, and recomputes f_C is CPTP, projective and exactly composable on nested appends",
            "dependencies": ["G=F3^2 immutable Hasse-edge archive", "chosen trivial coherent-character/Haar ray", "maximal causal-set append", "ordinary partial trace for archive-only restriction", "explicit reversible view-aware restriction for materialized deterministic registers"],
            "scope": "analytic for every finite causet and every deterministic basis-valued function of its retained edge archive, with naturally-labelled corroboration through five events, 3645 independent-birth diamonds and 406 two-step restriction chains; it proves core state existence after the Haar ray is chosen but does not derive that ray, does not make bare partial trace valid for published recomputed reads, and does not construct stochastic payload instruments, durable measurement outcomes, the full contextual net, or continuum quantum gravity",
            "source": "all_causet_edge_haar_state_process_theorem.md; support_all_causet_edge_haar_state_gate.json",
            "falsifier": "a maximal append that removes an old Hasse edge, a failed independent-birth state square, a nonzero-rank full incidence read whose forgotten orthogonal copy preserves the pure parent marginal, failure of the view-aware restrictions to compose, or a proof that law covariance alone selects the trivial character ray",
        },
        {
            "id": "D46",
            "status": "derived_contract",
            "observable": "selection of growth drive or branch measure by covariance, projectivity, stationarity, or maximum caliber",
            "prediction": "for every finite legal path set and positive reference R, hard-constraint maximum caliber uniquely returns R conditioned on that set, while moment constraints retain R, their observables and target moments as inputs; on the bare append DAG, fixed-horizon uniformity is DGC but fails projectivity first by TV 1/14, whereas uniform local choice among downsets is projective but fails DGC first through isomorphic probabilities 1/8 versus 1/6; two positive covariant horizon-five references give MaxCal outputs at TV 158707/617967, and the comparison-only transitive-percolation laws p=1/3 and p=2/3 are each normalized, projective and DGC yet differ by TV 13133/19683; moreover the fixed-carrier identity CPTP channel is a stationary no-growth counterexample and any conditional branch kernel leaves an arbitrary holding rate gamma(C), so update existence, event rate, branch selection and publication trigger are distinct dynamical inputs",
            "dependencies": ["finite append DAG of naturally labelled causets", "positive reference measure for MaxCal", "D45 fixed-causet carrier/state for the identity-channel counterexample", "transitive percolation only as a comparison witness"],
            "scope": "analytic on every finite legal path space for the MaxCal and holding-rate statements, with exact append-DAG certificates through five events; it proves nonselection by the current contracts and explicitly does not adopt CSG, select a replacement measure, or address continuum typicality",
            "source": "growth_drive_maxcal_nonselection_theorem.md; support_growth_drive_maxcal_nonselection_gate.json",
            "falsifier": "a reference-independent MaxCal maximizer under only the stated hard constraints, projective fixed-horizon uniform measures on the same append DAG, DGC local-uniform path weights, uniqueness of a covariant/projective law under the current contracts, or impossibility of the stationary identity channel",
        },
        {
            "id": "D47",
            "status": "derived_contract",
            "observable": "whether the D45 decorated fibre selects append amplitudes, history interference, or future-conditioned route weights",
            "prediction": "for every normalized scalar append family a_f, the D45 lift W_f=a_f V_f preserves normalization, and on every independent-birth square its operator residual is exactly the base scalar residual because the Haar preparation maps commute up to the newborn swap; more generally A_f maps faithfully to A_f tensor V_f, preserving adjoints, sums, compositions and projective cocycles, so the decorated fibre neither selects nor repairs a base amplitude functor; all 3645 finite squares have zero extra residual while 3238 deliberate base defects remain unchanged, and two inequivalent positive amplitude laws both lift; a retained publication record instead changes the full decoherence functional by the positive Schur multiplier K(gamma,gamma')=<r_gamma'|r_gamma>, preserving every diagonal history weight while suppressing only distinguishable-record off-diagonals; a common fibre-blind future cap preserves normalized route weights, while path-sensitive will-have-been selection requires an added retained record and chosen boundary effect",
            "dependencies": ["D45 strict immutable-edge Haar append isometries", "orthogonal child-geometry sectors", "base amplitude or operator family supplied as input", "C51 sharp record on its rank-one/edge-disjoint certified subcategory", "chosen future effect for boundary conditioning"],
            "scope": "analytic for every finite refoliation generated by independent adjacent births on the D45 carrier, with finite corroboration through parent size four; the record-Gram statement is general but its physical C51 realization is certified only for rank-one and edge-disjoint closures; it does not select an amplitude law, require a retrocausal interpretation, or establish overlapping publication or quantum gravity",
            "source": "amplitude_fiber_blind_lift_theorem.md; support_amplitude_fiber_blind_lift_gate.json",
            "falsifier": "an additional normalization or refoliation obstruction introduced by tensoring a valid base amplitude family with D45, repair of a base defect by that tensor lift, a retained normalized record that changes diagonal history weights or violates strong positivity, or a common fibre-blind cap that changes relative route probabilities",
        },
        {
            "id": "D48",
            "status": "derived_contract",
            "observable": "global all-child extension of the C52 holonomy-controlled local geometry amplitude",
            "prediction": "relative to any strictly positive path-consistent reference kernel K, every positive deformation whose path Radon--Nikodym ratio depends only on endpoints has the Doob form K^F(C,D)=K(C,D)F(D)/F(C), and normalization is exactly harmonicity F(C)=sum_D K(C,D)F(D); directly forcing the C52 open-class totals p_zero=4/5 and p_nonzero=1/5 while renormalizing within all legal children passes normalization on 857 states and isolated-spectator odds but fails 186 of 576 refoliation squares in each holonomy sector, with maximum exact probability defect 48/3125; positive finite-terminal payoffs propagated backward repair normalization and every square exactly and reproduce C52 at a one-step cap, but their first-step laws vary with cap horizon by exact nonzero TVs 1/30 and 65/2082 in the zero sector and 8/165 and 5240/214269 in the nonzero sector; for the minimal horizon-independent potential F(C,h)=r_h^n_full(C), harmonicity forces r_h=1 because the full-precursor class has positive mass, so the only autonomous member of that ansatz is fibre blind",
            "dependencies": ["C52 local zero/nonzero holonomy-controlled binary amplitude", "a strictly positive normalized refoliation-covariant reference kernel", "absolute continuity and endpoint-dependent positive path ratios", "the inherited marked diamond and fixed holonomy sector"],
            "scope": "the Doob/harmonic classification is reference independent; exact rational finite certificates use transitive percolation p=2/5 only as a positive DGC witness and do not adopt CSG; the exponential obstruction covers the minimal inherited-holonomy count potential, not evolving holonomy, non-diagonal controls, additional local state, or every possible positive infinite-tail harmonic function",
            "source": "global_holonomy_amplitude_doob_boundary_theorem.md; support_global_holonomy_amplitude_extension_gate.json",
            "falsifier": "a positive endpoint-consistent deformation not expressible as a Doob coboundary, a nonharmonic normalized Doob transform, zero direct-rule refoliation defects in the displayed census, horizon-independent finite-cap first kernels, or a nontrivial r_h satisfying the stated exponential harmonic equation with positive full-class mass",
        },
        {
            "id": "D49",
            "status": "derived_contract",
            "observable": "positive intrinsic martingales generated by newborn conserved F3^2 increments and their effect on geometry marginals",
            "prediction": "for independent Haar newborn cycle increments X_i, the compressed accumulated-holonomy chain has identical uniform rows and rank(I-P)=8, hence only constant harmonic functions; on the full retained archive GL(2,3) invariance gives the one-parameter strictly positive normalized likelihood family w_epsilon(x)=1+epsilon S(x), S(0)=8, S(x!=0)=-1, -1/8<epsilon<1, and M_n=product_i w_epsilon(X_i) is an exact martingale, but it is precisely the Radon--Nikodym derivative dQ_epsilon^n/dHaar^n for the alternative increment law Q_epsilon=Haar*w_epsilon and epsilon is not selected; histories with the same accumulated holonomy can have different M_n, so the archive is essential; if each geometry child has conditional increment-factor mean one, integrating any number of newborn increments leaves its probability exactly unchanged, as certified at TV zero for ranks 0,1,2, while branch-dependent means can shift geometry (example TV 1/10) only by inserting new coupling data",
            "dependencies": ["D45 independent Haar newborn cycle coordinates", "retained increment archive", "GL(2,3) invariance", "conditional normalization within every geometry branch"],
            "scope": "analytic for finite F3^2 Haar increments and, via the maximum principle, every finite irreducible compressed Markov state; the archive product family is classified in the GL-invariant iid likelihood subclass and does not exclude more general history-dependent martingales, evolving or nonergodic controls, or explicitly branch-dependent couplings; it selects neither epsilon nor geometry dynamics and uses no CSG assumption",
            "source": "newborn_increment_martingale_nonselection_theorem.md; support_newborn_increment_martingale_gate.json",
            "falsifier": "a nonconstant harmonic function of the compressed Haar holonomy, failure of the exact martingale or Radon--Nikodym identity, different M values being impossible at fixed accumulated holonomy, or a conditionally mean-one increment-only factor that changes a geometry child probability",
        },
        {
            "id": "D50",
            "status": "derived_contract",
            "observable": "whether incidence conservation makes any legal undecorated maximal append lack a compatible edge-decoration extension",
            "prediction": "for every maximal append C->D with k new Hasse edges, old Hasse edges persist and E(D)=E(C) disjoint-union E_new, so restriction of the D45 F3^2 edge archive has the canonical fiber G^k of cardinality 9^k over every parent assignment and is surjective; the old-source rows of the new-star unsigned incidence matrix contain I_k, making the new-label to incidence-increment map injective; normalized Haar assigns the whole fiber conditional mass one independently of k, so neither support nor geometry probabilities change; even the optional stronger requirements of fixed old incidence or fixed naive total unsigned charge leave respectively one and 9^(k-1) extensions for k>0 (one for k=0), while a supplied nonzero newborn charge excludes the 408 isolated births in the 5231-transition census and raw cardinality shifts the diamond control by TV 92/177 only because those are additional state or measure choices",
            "dependencies": ["D45 immutable Hasse-edge archive", "edge-first incidence view q=B_+a", "normalized independent Haar preparation on new edges", "maximal append kinematics"],
            "scope": "an all-finite support-factorization proof for G=F3^2, corroborated on every naturally labelled maximal append through five parent events; it does not exclude justified target-charge, nonzero-flux, bounded-resource, evolving-state, amplitude, or boundary constraints, but classifies each as extra physical input rather than bare incidence conservation; no CSG law is used",
            "source": "decoration_extension_support_nonselection_theorem.md; support_decoration_extension_fiber_gate.json",
            "falsifier": "a legal maximal append that removes an old Hasse edge, has a new edge outside the precursor-maximal star, has an empty core archive fiber, gives a noninjective new-star incidence increment, or receives normalized-Haar conditional mass other than one",
        },
        {
            "id": "D51",
            "status": "derived_contract",
            "observable": "exhaustive origin of diagonal state-to-geometry backreaction in a finite-dimensional quantum growth instrument",
            "prediction": "every instrument branch with classical geometry outcome D has an effect E_D=Phi_D^dagger(I), with p(D|rho)=Tr(rho E_D), E_D positive and sum_D E_D=I; geometry probabilities are independent of the carrier state for every rho if and only if every E_D=k_D I, so summing conditionally normalized decoration refinements preserves the supplied geometry marginal; a branch is absent for every state exactly when E_D=0 and absent for a particular state exactly when supp(rho) lies in ker(E_D); within finite instrument dynamics, nontrivial diagonal backreaction must therefore enter through a primitive non-scalar law effect, state or resource support meeting effect kernels, or future/boundary conditioning, while coherent cross-geometry response lies before the classical-outcome reduction and a global-extension obstruction lies outside a single instrument context",
            "dependencies": ["finite-dimensional completely positive instrument", "classical geometry outcome", "Born trace rule"],
            "scope": "an analytic normal-form theorem for finite-dimensional instruments; it classifies where diagonal geometry dependence can occur but does not select an effect family, cosmological state, resource, boundary effect, coherent comparison functor, update, clock, or continuum dynamics",
            "source": "backreaction_origin_normal_form_and_cycle_capacity_theorem.md; support_backreaction_origin_cycle_capacity_gate.json",
            "falsifier": "a normalized finite instrument whose classical branch probabilities cannot be written using positive effects summing to identity, state-independent expectations for a nonscalar effect, or a conditionally normalized fiber refinement that changes its parent geometry marginal",
        },
        {
            "id": "C53",
            "status": "conditional_extension",
            "observable": "minimal state-resource access model coupling causal-cycle creation to geometry support",
            "prediction": "conditional on a finite initial capacity B, assign an append with precursor I the intrinsic cost ell=k-c, where k is the number of precursor maxima and c the number of connected components of the induced precursor Hasse graph; the durable total L(C)=sum_v ell(past(v)) is nonnegative, intrinsic and append additive, and the conserved resource R+L=B permits exactly L(C)<=B; this support is parent closed, isomorphism covariant, unchanged by an isolated spectator and identical on both arms of all 3645 independent-birth squares tested; at six events budgets B=0,1,2,3 retain respectively 3941,4682,4813,4823 of 4824 naturally labelled causets, so the resource gives a genuine hard support effect without a fibre weight",
            "dependencies": ["new causal-cycle-capacity resource", "finite initial capacity B supplied as cosmological-state data", "local cost ell=k-c", "maximal append kinematics"],
            "scope": "an all-depth well-defined conditional support construction with exact finite census through six events; neither the existence nor finiteness of the resource nor B is derived from CST or the incidence archive, and the model selects no update existence, holding time, probability or amplitude among accessible children, publication law, continuum limit, or gravitational interpretation",
            "source": "backreaction_origin_normal_form_and_cycle_capacity_theorem.md; support_backreaction_origin_cycle_capacity_gate.json",
            "falsifier": "a negative cost, dependence of ell on a spacelike spectator, a refoliation or parent-closure failure, trivial support restriction for every finite B, or an independent theorem showing that finite causal-cycle capacity is incompatible with the established process contracts",
        },
        {
            "id": "D52",
            "status": "derived_contract",
            "observable": "whether finite causal-cycle capacity alone narrows causal support toward a definite extended geometry class",
            "prediction": "for every event number n, both the n-antichain and n-chain have accumulated causal-cycle cost L=0, while their ordering fractions are respectively 0 and 1, heights 1 and n, and widths n and 1; hence even the strongest B=0 support retains the full extrema of these observables at every size and cannot alone force finite dimension, extended geometry, or manifoldlikeness; the filter is nevertheless nontrivial, excluding 29151 of 96428 naturally labelled seven-event causets at B=0, but uniform natural-label counting averages are diagnostic measure choices rather than predictions because C53 supplies no branch law",
            "dependencies": ["C53 causal-cycle-capacity support", "intrinsic chain and antichain families", "no independently selected branch measure"],
            "scope": "an all-size analytic insufficiency theorem for the specific C53 resource, with exact finite corroboration through seven events; it does not rule out resources sensitive to the chain-antichain distinction, non-scalar geometry effects, justified boundary states, or coherent quantum geometry dynamics",
            "source": "cycle_capacity_geometry_insufficiency_theorem.md; support_cycle_capacity_geometry_gate.json",
            "falsifier": "positive accumulated cycle cost for the chain or antichain, loss of the full ordering/height/width extrema at B=0, or a geometry-selection conclusion derived from support alone without a measure",
        },
        {
            "id": "D53",
            "status": "derived_contract",
            "observable": "location of internal observers and the complete GL(2,3)-invariant diagonal geometry-effect cone readable from the completed-diamond public holonomy record",
            "prediction": "an internal observer is a causally supported carrier with a durable orthogonal record and the algebra of reads implementable in its causal future, not an external agent or distinguished event; for the public F3^2 diamond record, the GL-invariant diagonal algebra is span{P_zero,P_nonzero}, and all six children form five parent-automorphism orbits of sizes 1,1,1,1,2; every positive complete readable effect is E_i=a_i P_zero+b_i P_nonzero with sum_i |O_i|a_i=sum_i |O_i|b_i=1, giving an eight-dimensional product of weighted simplices with 25 extreme points, 20 non-scalar; moreover any pair of valid covariant/projective spectator-local growth laws K_zero,K_nonzero yields the all-depth effect E_(C,D)=K_zero(D|C)P_zero+K_nonzero(D|C)P_nonzero sectorwise, and the explicit 1/3 versus 2/3 comparison witness has zero audited normalization, refoliation and spectator failures and five-event unlabelled geometry TV 13133/19683; observers and current symmetries therefore permit but do not select non-scalar backreaction",
            "dependencies": ["completed-diamond durable public F3^2 holonomy record", "GL(2,3) covariance", "parent automorphism covariance", "finite quantum instrument effects", "a pair of independently valid comparison laws for the global existence witness"],
            "scope": "the one-step diagonal cone is exact and the controlled-pair construction proves formal all-depth central-sector existence when two valid base laws are supplied; spectator identities are sector-conditioned, not sector-forgotten, and causal access to the controller by every newborn is not established. The displayed transitive-percolation pair is a nonuniqueness witness and is not adopted, publication triggering remains conditional, full physical holonomy translation would force scalar effects, and the complete all-causet coherent/off-diagonal effect cone and assembled internal-observer process are not classified; see geometry_effect_assembly_audit.md",
            "source": "observer_location_and_geometry_effect_cone_theorem.md; support_observer_geometry_effect_cone_gate.json",
            "falsifier": "a missing child orbit, a positive complete GL-invariant diagonal effect outside the two-simplex product, scalar-only extreme points, failure of the sector-controlled construction to inherit a base law's normalization/refoliation/spectator identities, or derivation of a unique effect from the stated contracts",
        },
        {
            "id": "C54",
            "status": "conditional_extension",
            "observable": "compatibility of one binary geometry effect read by two overlapping theta observers with a shared public holonomy trit",
            "prediction": "conditional on the canonical normalized-Haar restriction from the glued record J=(a,b,c) to the theta records A=(a,b) and B=(b,c), literal equality of the two GL-invariant local operators is scalar-only, but physical marginal compatibility first identifies their coefficient pairs and then admits a positive complete joint lift exactly on the hexagon with vertices (0,0),(1/3,0),(1,1/3),(1,1),(2/3,1),(0,2/3); the contradictory sharp effects (1,0) and (0,1) do not globalize, while non-scalar effects survive with the exact order-one bound |alpha_zero-alpha_nonzero|<=2/3; every vertex has a joint witness covariant under the full 72-element linear stabilizer of the ordered overlap pattern",
            "dependencies": ["D53 public zero/nonzero observer effect algebra", "K(2,4) theta-record fiber product (a,b,c)", "canonical normalized-Haar conditional expectation on a forgotten private trit", "one binary coarse geometry question"],
            "scope": "an exact effect-level theorem for one binary coarse graining on the minimal overlapping-theta record; Haar restriction is explicit conditional state/evaluation data, no effect or growth law is selected, and the full five-orbit multioutcome cone, arbitrary covers, channel-level instruments, sequential Lueder composition, and publication triggering remain open",
            "source": "overlapping_observer_effect_compatibility_theorem.md; support_overlapping_observer_effect_compatibility_gate.json",
            "falsifier": "a nonscalar literal intersection, unequal local coefficient pairs with equal shared marginals, a positive lift outside the hexagon, failure of a stated vertex lift, feasibility of either sharp contradictory corner, or maximum surviving sector contrast different from 2/3",
        },
        {
            "id": "C55",
            "status": "conditional_extension",
            "observable": "complete five-geometry-orbit effect compatibility for two overlapping public-holonomy observers",
            "prediction": "write A_i=|O_i|a_i and B_i=|O_i|b_i for the zero/nonzero-sector probability distributions on the five diamond child orbits; conditional on the canonical Haar restriction, a positive pointwise-complete joint effect family on the glued theta record exists if and only if sum_i max(A_i-2B_i,0)<=1/3, equivalently if and only if every binary outcome subset passes C54, and equivalently if A=(X+2Y)/3 and B=(Y+2U)/3 for probability distributions X,Y,U; the compatible body remains affine dimension eight but has exactly 105 vertices, of which 100 are non-scalar; only the five fibre-blind vertices survive from the 25 sharp D53 extremes, so all 20 deterministic non-scalar sector-to-geometry laws are forbidden while intrinsically unsharp non-scalar response remains with exact maximum TV(A,B)=2/3",
            "dependencies": ["C54 overlapping-theta binary compatibility", "D53 five-orbit completed-diamond effect cone", "canonical normalized-Haar conditional expectation", "one common five-outcome geometry question in both observer charts"],
            "scope": "an exact one-shot effect/instrument theorem on the minimal K(2,4) overlapping record; the square-root effects give a global nondemolition CP instrument, but Haar remains conditional input and no unique cone point, sequential-local channel composition, arbitrary-cover instrument sheaf, all-causet growth functor, state, or publication trigger is selected",
            "source": "overlapping_observer_multioutcome_effect_theorem.md; support_overlapping_observer_multioutcome_effect_gate.json",
            "falsifier": "a compatible pair with excess above 1/3, inequivalence with a binary subset gate, failure of the X/Y/U reconstruction, an exact vertex count other than 105, survival of a sharp non-scalar D53 vertex, absence of unsharp non-scalar vertices, or maximum geometry TV different from 2/3",
        },
        {
            "id": "C56",
            "status": "conditional_extension",
            "observable": "outcome-resolved CP refoliation of overlapping-observer geometry instruments on the actual K(2,4) append carrier",
            "prediction": "the actual overlapping-theta parent K(2,4) has 18 legal maximal appends in seven S4 orbits of sizes 1,1,4,6,4,1,1, rather than the five transported D53 outcomes; its core G=F3^2 overlap coordinate has nine values and the glued public record has 729 states, while the 27-state F3 calculation is only a scalar-component control; conditional on Haar restriction and one remembered two-slot square base, both seven-outcome bodies have affine dimension twelve and 301 vertices, exclude all 42 sharp non-scalar effects, and retain 294 unsharp non-scalar effects, with maximum geometry TV 2/3 in the scalar control and 8/9 in the full core; the canonical strongly nondemolition positive-square-root instruments are diagonal, so their outcome-resolved Kraus maps and nonselective Schur channels commute, preserve every public diagonal observable, and tensor with all 324 exact two-incomparable-birth endpoint squares; hence CP refoliation adds no further effect selection, while an explicitly record-translating CPTP completion with identical effects has branch defect 1.7320508075688772 and channel defect 5.1105527104307855 already in the scalar component",
            "dependencies": ["C55 multioutcome overlap theorem generalized to seven outcomes and private-coordinate alphabet q", "actual K(2,4) downset and S4-orbit census", "core G=F3^2 decoration with q=9", "durable public-record strong nondemolition contract", "canonical positive-square-root CP completion", "remembered two-slot base for two incomparable appends"],
            "scope": "an exact local append/refoliation 2-cell theorem with analytic coverage of all compatible vertex pairs for both scalar q=3 and full-core q=9; the D53 zero/nonzero transport, Haar restriction, and remembered square base are conditional context data, so this is not an autonomous normalized Markov law on every intermediate causet, and it does not classify general same-effect CP completions, coherent prepublication instruments, arbitrary covers, all-causet growth, effect selection, state selection, or publication triggering",
            "source": "actual_carrier_observer_cp_refoliation_theorem.md; support_actual_carrier_observer_cp_refoliation_gate.json",
            "falsifier": "a K(2,4) append-orbit count other than seven, a failed endpoint square, a noncommuting durable diagonal Kraus pair, disturbance of a public diagonal observable by the unread canonical instrument, further loss of compatible vertices under CP refoliation, or commutation of the record-disturbing same-effect control",
        },
        {
            "id": "C57",
            "status": "conditional_extension",
            "observable": "strict outcome-resolved CP refoliation of coherent prepublication phase-orbit instruments on a frame-relative tensor-square F3^2 K(2,4) candidate",
            "prediction": "the established M4 phase frame is only a scalar-F3 control: its 27 outcomes form S4 orbits of sizes 1,4,4,6,12, its invariant effects are exactly the uniform/standard polarization algebra, and every invariant seven-geometry-outcome postprocessing has TV at most 4 lambda/9; conditional on a supplied decoration-component frame and the direct tensor candidate M4 tensor M4, the 729 phase outcomes form 55 diagonal-S4 orbits whose effects span a ten-dimensional noncommutative operator system and generate the commutant M2+M3+C+C of dimension fifteen; an explicit orbit-effect commutator scales as lambda squared, so the raw positive-square-root branch instrument fails strict refoliation for every lambda>0; trace conditional expectation onto the four isotypic projectors is positive and complete, makes every branch commute, and retains maximum sector TV (197/486)lambda; D54 subsequently proves that this carrier and center are not intrinsic under full internal GL(2,3)",
            "dependencies": ["established K(2,4) scalar global phase frame", "direct tensor-square lift for the two F3 decoration components", "diagonal S4 action on both carrier factors", "canonical positive-square-root branch completion", "two incomparable geometry decisions interrogating one shared coherent archive", "optional trace conditional expectation onto the S4 isotypic center"],
            "scope": "an exact representation-theoretic and finite-matrix classification relative to one supplied decoration frame; it excludes the raw orbit instrument only for strict independent outcome-resolved branch refoliation, while a collective multi-birth instrument or nontrivial quantum interchanger remains open; D54 rejects the direct product lift as intrinsic under full GL(2,3), multiplicity-basis blindness is not a derived CST axiom, and neither the seven-outcome geometry postprocessing, sharpness lambda, autonomous all-causet amplitude functor, state, nor publication trigger is selected",
            "source": "prepublication_coherent_actual_core_refoliation_theorem.md; support_prepublication_coherent_actual_core_gate.json",
            "falsifier": "an Abelian full-core diagonal-S4 commutant, an orbit-effect span or generated algebra inconsistent with dimensions ten and fifteen, commutation of the raw positive-sharpness orbit branches, failure of positivity/completeness or refoliation after centralization, zero isotypic-sector response, or derivation of multiplicity-basis blindness from the currently listed CST contracts",
        },
        {
            "id": "D54",
            "status": "derived_contract",
            "observable": "projective internal-GL(2,3) covariance of the C57 tensor-square coherent character carrier",
            "prediction": "the 16 characters C x C are distinct and span the full six-dimensional holonomy dual, but projective covariance requires A^(-T)(C x C) to equal one common translate of C x C; exact exhaustion of all 48 internal GL(2,3) matrices and the 16 exhaustive shifts leaves only identity and component exchange, while the other 46 fail, the elementary shear has best overlap 7/16, and one-component negation has best overlap 8/16; therefore M4 tensor M4 and its four-sector S4 center are not intrinsic full-F3^2 objects and C57 is valid only relative to a supplied decoration frame",
            "dependencies": ["core decoration G=F3^2 with no preferred component basis", "established internal GL(2,3) chart covariance", "C57 scalar character simplex C and direct tensor character set C x C", "standard projective intertwining of distinct one-dimensional Abelian weight spaces"],
            "scope": "an exact no-go for this 16-character candidate under the existing internal chart principle, not a no-go for coherent full-core carriers; the regular 729-character representation is an immediate covariant upper bound, while the minimum jointly GL(2,3)/S4-closed carrier, its invariant algebra, geometry postprocessing, refoliation instrument, and any physical frame-selection mechanism remain open",
            "source": "full_core_coherent_gl2_covariance_obstruction_theorem.md; support_full_core_coherent_gl2_covariance_gate.json",
            "falsifier": "a projective closing shift for the elementary shear or any internal matrix beyond identity/component exchange, a character rank other than six, a degeneracy permitting non-permutation intertwiners, or absence of full GL(2,3) from the adopted decoration-chart principle",
        },
        {
            "id": "D55",
            "status": "derived_contract",
            "observable": "minimum faithful coherent-character capacity under joint projective internal GL(2,3) and causal S4 covariance",
            "prediction": "on the six-dimensional full-core holonomy dual the joint group has order 1152 and character-orbit sizes 1,24,32,48,144,192,288; every nonzero orbit spans all six dimensions, while exact group cohomology gives dim Z1=dim B1=6 and H1=0, so every proper projectively covariant carrier translates to a literal orbit union and the unique 24-character rank-one orbit is the exact minimum; its transitive permutation commutant equals its five-dimensional center with sector ranks 1,2,3,6,12, hence every jointly invariant positive effect and positive-square-root branch commutes; the intrinsic minimum is not an extension of C57, because it overlaps any tensor-frame translate in at most three weights, while the minimum covariant saturation preserving all C x C weights has exact dimension 241 with orbit sizes 1,48,192",
            "dependencies": ["core H1(K(2,4);F3^2) dual module F3^2 tensor F3^3", "full internal GL(2,3) decoration charts", "causal S4 branch action", "faithful distinct-character carrier", "one common projective character translation allowed for each coherent symmetry"],
            "scope": "an exact finite representation-capacity and commutant theorem; it distinguishes the intrinsic 24-character minimum from the 241-character frame-preserving minimum and adopts neither as a growth law, observer state, geometry postprocessing, publication trigger, or all-causet extension",
            "source": "minimal_joint_covariant_coherent_carrier_theorem.md; support_minimal_joint_covariant_coherent_carrier_gate.json",
            "falsifier": "a nonzero joint H1 cocycle class, a proper carrier with nontrivial translation stabilizer despite joint irreducibility, a faithful projective carrier below dimension 24, a noncommuting carrier orbital, sector ranks other than 1,2,3,6,12, or a projective C x C saturation below 241",
        },
        {
            "id": "C58",
            "status": "conditional_extension",
            "observable": "canonical coherent holonomy phase-frame instrument on the derived 24-character joint-covariant carrier",
            "prediction": "acting with all 729 full-core holonomies on the uniform 24-carrier ray gives effects E_h=(24/729)|psi_h><psi_h| summing to identity; joint GL(2,3)xS4 covariance groups them into seven outcome orbits of sizes 1,24,32,48,144,192,288 whose sums linearly span four dimensions and generate the full five-sector Abelian commutant; their effects and positive-square-root branches commute, so strict independent-branch refoliation is automatic, while their five exact sector-conditioned outcome distributions reach maximum TV 64/81",
            "dependencies": ["D55 minimum 24-character carrier", "uniform carrier ray", "complete 729-holonomy orbit phase frame", "coarse graining by joint symmetry orbits", "canonical strongly nondemolition positive-square-root branch completion"],
            "scope": "a positive normalized covariant and informative finite coherent instrument on the derived carrier; neither the uniform ray, use of this read to drive geometry, classical postprocessing from seven holonomy orbits to seven append orbits, holding rate, autonomous all-causet functor, publication trigger, nor the choice between the 24- and 241-state continuity branches is selected",
            "source": "minimal_joint_covariant_coherent_carrier_theorem.md; support_minimal_joint_covariant_coherent_carrier_gate.json",
            "falsifier": "failure of phase-frame normalization or joint covariance, a phase-orbit count other than seven, noncommuting invariant branches, a generated effect algebra dimension other than five, invalid rational sector distributions, or maximum sector TV different from 64/81",
        },
        {
            "id": "D56",
            "status": "derived_contract",
            "observable": "naturality of the intrinsic 24-character full-core carrier under restriction to a three-branch theta subgraph and literal retention of the old M4 character simplex",
            "prediction": "the intrinsic full-F3^2 theta problem has joint GL(2,3)xS3 group order 288, character-orbit sizes 1,8,24,48 with linear spans 0,2,4,4 and exact cocycle dimensions dim Z1=dim B1=4, H1=0; its unique proper invariant subspace is the dimension-two span of the size-eight orbit, whose nine-point cosets require at least three quotient points and hence at least 27 characters for faithfulness, while the zero-translation-stabilizer branch has minimum 24, so the exact projective minimum is 24; for each of the four K(2,3) subgraphs, the nine linear sections of H1 restriction yield respectively 16,17,24 distinct projected global characters three times each, but none is causal-S3 equivariant, so favorable section descent exists but is not natural; moreover every nonzero scalar internal read of the global 24-carrier has seven characters with multiplicities 6,3,3,3,3,3,3 and contains no translate of the old four-path M4 simplex, with maximum overlap only 3/4",
            "dependencies": ["D55 intrinsic 24-character K(2,4) carrier", "the four causal K(2,3) subgraphs", "full internal GL(2,3) chart covariance", "causal S3 covariance on each theta", "standard cohomology restriction maps"],
            "scope": "an exact finite representation and naturality theorem; it rejects a chosen section as intrinsic physical descent and rejects literal old-M4 character-subcarrier continuity, but does not rule out arbitrary quantum compressions, does not itself use C58's phase fiducial, and does not prove an arbitrary-cover restriction tower",
            "source": "intrinsic_carrier_theta_descent_theorem.md; support_intrinsic_carrier_theta_descent_gate.json",
            "falsifier": "a nonzero local cocycle class, a faithful projective local carrier below 24, a causal-S3-equivariant restriction section, a section census different from three each at 16/17/24, or an internal scalar read containing a translated old-M4 simplex",
        },
        {
            "id": "C59",
            "status": "conditional_extension",
            "observable": "section-free local observer content and overlap sewing of C58's intrinsic 24-state phase frame",
            "prediction": "conditional on C58's uniform phase fiducial, Haar marginalization over the missing F3^2 holonomy gives on every theta chart a normalized 81-outcome POVM whose carrier decomposes into eight rank-three sectors indexed by nonzero decoration covectors; each sector has exactly nine distinct effects repeated nine times and identical-effect coarse graining is affine/coordinate equivalent to the old M3 theta-qutrit frame, while the effects span dimension 25 and generate direct-sum_(u nonzero) M3 of dimension 72; every one of the six theta-chart pairs has block-intersection census 48 zeros, 8 ones and 8 twos and generates four M6 sectors indexed by P1(F3), dimension 144, while the complete four-chart cover remains the same M6^4 algebra; further descent through either established overlapping chart to the shared cycle equals direct global Haar descent with residual 5.888e-17",
            "dependencies": ["C58 normalized 729-outcome phase frame on D55", "D56 full-to-theta restriction maps", "canonical Haar conditional expectation over forgotten holonomy", "coarse graining only of exactly identical effects"],
            "scope": "an exact finite operational continuity and overlap theorem conditional on C58; it recovers the old local M3 readable algebra without recovering the old global M4 carrier, is not unitary equality with the irreducible local 24-character orbit, and does not select the phase fiducial, a publication trigger, geometry postprocessing, growth amplitudes, state, or arbitrary-cover extension",
            "source": "intrinsic_carrier_theta_descent_theorem.md; support_intrinsic_carrier_theta_descent_gate.json",
            "falsifier": "a nonnormalized Haar marginal, a block census other than eight rank-three sectors, failure of any block to reduce to the old M3 frame, a generated local algebra dimension other than 72, any pair or the complete cover generating an overlap algebra other than four M6 sectors, or failure of shared-cycle Fubini descent",
        },
        {
            "id": "D57",
            "status": "derived_contract",
            "observable": "minimum projectively covariant K(2,5) coherent-character capacity compatible with support-local restriction to every K(2,4) face",
            "prediction": "the GL(2,3)xS5 action on F3^2 tensor F3^4 has order 5760, twelve character orbits of sizes 1,40,80,80,120,480,480,720,720,960,1440,1440, every nonzero orbit spans all eight dimensions, and exact cohomology gives dim Z1=dim B1=8, H1=0; hence the absolute projective minimum is 40, but on every four-branch face it has eight five-state nonzero-complement blocks and no support-local sector; exhaustive orbit-union and translation testing through dimension 120 instead gives a unique minimum support-natural carrier of dimension 120, whose five zero-complement face sectors are pairwise-disjoint literal copies of D55's 24-carrier, partition all 120 states, and are permuted covariantly by S5; its permutation commutant equals its eleven-dimensional Abelian center with sector ranks 1,3,4,5,5,12,15,15,16,20,24",
            "dependencies": ["D55 intrinsic 24-character K(2,4) carrier", "full internal GL(2,3) covariance", "causal S5 branch covariance", "support locality defined by annihilation of the omitted-face holonomy", "projective character covariance"],
            "scope": "an exact finite K(2,5)-to-K(2,4) capacity and representation theorem; it replaces independent rankwise minimality by minimum support-natural capacity at this one step, retains the mathematically valid 40-state carrier as the cheaper nonlocal alternative, and does not prove the induced formula, minimum, or multiplicity-free commutant for arbitrary rank",
            "source": "k25_intrinsic_carrier_tower_theorem.md; support_k25_intrinsic_carrier_tower_gate.json",
            "falsifier": "a sub-120 projectively covariant carrier containing a D55 face sector, a support-local block in the 40-carrier, overlap among the five 24-state sectors, failed S5 face covariance, or a non-Abelian/dimension-other-than-eleven 120-carrier commutant",
        },
        {
            "id": "C60",
            "status": "conditional_extension",
            "observable": "coherent phase read and three-level Haar descent on the D57 120-state support-natural carrier",
            "prediction": "conditional on the uniform carrier fiducial, the 6561 full-holonomy phase outcomes form twelve joint-symmetry orbits whose effects normalize, commute, span dimension eight, generate the full eleven-sector invariant algebra and have maximum exact sector TV 502/729; Haar marginalization to any four-branch face followed by its canonical zero-complement compression reproduces C58's complete 729-outcome phase frame, while all twenty K(2,5)-to-K(2,4)-to-K(2,3) restriction maps and phase-effect conditional expectations compose exactly and recover C59; for a common theta the two parent-face sectors are orthogonal but the complementary-branch transposition maps them covariantly, so path independence is obtained with intrinsic durable parent provenance rather than by identifying the two carrier copies",
            "dependencies": ["D57 120-state support-natural carrier", "C58 uniform character phase-frame construction", "C59 section-free Haar theta descent", "canonical zero-complement support projector", "retained parent-face provenance"],
            "scope": "an exact finite conditional instrument and tower theorem; the uniform fiducial remains unselected, parent provenance is retained rather than erased, and no arbitrary-rank tower, phase fiducial, publication trigger, geometry postprocessing, append amplitude, holding rate, or cosmological state is selected",
            "source": "k25_intrinsic_carrier_tower_theorem.md; support_k25_intrinsic_carrier_tower_gate.json",
            "falsifier": "phase-frame nonnormalization, a noncommuting invariant effect, generated invariant algebra dimension other than eleven, maximum sector TV other than 502/729, failed C58 face compression, any noncommuting three-level Haar square, or failure of the two parent sectors to be orthogonal and symmetry-related",
        },
        {
            "id": "D58",
            "status": "derived_contract",
            "observable": "minimum literal support-natural coherent-character capacity on K(2,n), defined by containing D55 on every four-branch support",
            "prediction": "for every n>=4, branch-charge coordinates classify the required orbit as type (n-4,2,2), giving exactly 3 binom(n,4) causal projective lines and the carrier C_n=direct-sum_(|T|=4) C_T of dimension 24 binom(n,4); for all branch subsets R,S, dim C(R)=24 binom(|R|,4) and C(R) intersect C(S)=C(R intersect S); exhaustive K(2,6) enumeration confirms one 360-state joint orbit partitioned into fifteen literal D55 cells, six literal 120-state D57 face sectors, pairwise face intersections of size 24, zero triple intersections, state face-membership two, and zero cell/face covariance failures under all 720 elements of S6",
            "dependencies": ["D55 literal 24-state K(2,4) carrier", "D57 literal 120-state K(2,5) support carrier", "zero-sum branch-charge representation of causal characters", "literal support naturality on every four-branch subset", "full internal GL(2,3) and causal S_n covariance"],
            "scope": "an exact arbitrary-n capacity and support-gluing theorem under the named literal four-support requirement, with an exhaustive n=6 certificate; it corrects unique parent-face provenance to minimal four-branch support, retains all cheaper nonlocal or lower-support carriers, and does not claim absolute projective minimality, arbitrary-n multiplicity freedom, a phase instrument, growth law, publication trigger, geometry response, state, or continuum limit",
            "source": "four_support_carrier_gluing_theorem.md; support_k26_four_support_carrier_gate.json",
            "falsifier": "a required four-support character outside type (n-4,2,2), a count other than 24 binom(n,4), failure of the subset-intersection identity, a K(2,6) carrier size other than 360, a nonliteral D57 face or D55 pair intersection, nonzero triple overlap, or failed S6 covariance",
        },
        {
            "id": "D59",
            "status": "derived_contract",
            "observable": "invariant observable algebra and uniform phase-orbit instrument on the D58 K(2,6) 360-state carrier",
            "prediction": "the K(2,6) carrier permutation commutant has dimension 21 and center dimension 15, hence exact Wedderburn multiplicity algebra C^13 direct-sum M2 direct-sum M2; the 23 uniform holonomy-orbit effects normalize with residual 2.220e-16, span dimension 13, generate the full 21-dimensional commutant and have maximum commutator 4.452e-02, so the direct C58/C60 uniform positive-square-root phase read does not satisfy strict independent-branch refoliation at n=6",
            "dependencies": ["D58 360-state four-support carrier", "C58/C60 uniform character phase-orbit construction", "joint GL(2,3)xS6 invariant coarse graining", "strict independent-branch refoliation criterion"],
            "scope": "an exact finite negative theorem that rejects the direct uniform-phase extension without rejecting D58 kinematics; no center quotient, retained multiplicity context, alternative instrument, altered composition law, growth kernel, publication trigger, or state is adopted as a repair",
            "source": "four_support_carrier_gluing_theorem.md; support_k26_four_support_carrier_gate.json",
            "falsifier": "a commutant/center dimension other than 21/15, an Abelian orbital algebra, commuting uniform phase effects, phase-effect span other than 13, generated algebra dimension other than 21, or phase-frame nonnormalization",
        },
        {
            "id": "D60",
            "status": "derived_contract",
            "observable": "intrinsic context carried by a rank-six D58 four-support state and the possibility of choosing one of its two K(2,5) parent faces covariantly",
            "prediction": "each of the fifteen minimal four-branch supports is in bijection with its unordered complementary pair of five-branch parents and with its complete parent-incidence signature; exhaustive testing of all 2^15 deterministic parent choices against all 720 branch permutations finds zero S6-equivariant single-parent selectors, as forced analytically by the parent-pair stabilizer transposition",
            "dependencies": ["D58 fifteen-cell K(2,6) support decomposition", "causal S6 covariance", "literal face-incidence relation"],
            "scope": "an exact finite context-identification theorem; it derives the unordered parent pair/minimal support as context and forbids a covariant distinguished-parent pointer, but does not publish, measure, superselect, or dynamically privilege that context",
            "source": "overlap_context_conditional_refoliation_theorem.md; support_k26_overlap_context_refoliation_gate.json",
            "falsifier": "two supports with the same parent-incidence signature, an S6-equivariant deterministic single-parent selection, or failure of the stabilizer swap argument",
        },
        {
            "id": "D61",
            "status": "derived_contract",
            "observable": "location of D59 phase noncommutativity relative to D60 minimal-support context and completeness of the old phase roots after no-context-change compression",
            "prediction": "D59's global phase effects have off-support Frobenius fractions from 0.407688 to 0.966092 and its worst-pair positive roots leak across support by 0.357498 and 0.244988; canonical support expectation makes all fifteen blocks equal to residual 1.561e-17 and collapses the effects to one symmetry-diagonal copy of D55 with span four, generated algebra dimension five and maximum commutator 1.735e-18; simply compressing the old roots gives commuting no-support-change branches but retains mean completeness weight only 0.791643, so the missing 0.208357 is a real support-changing channel branch rather than a removable refoliation artifact",
            "dependencies": ["D59 non-Abelian global phase instrument", "D60 intrinsic support PVM", "canonical block conditional expectation", "positive-square-root completion"],
            "scope": "an exact finite obstruction-location and channel-completeness theorem; it identifies the M2 factors operationally as coherent inter-support recoupling rather than two classical parent bits, and it does not promote support dephasing or discard the missing channel weight",
            "source": "overlap_context_conditional_refoliation_theorem.md; support_k26_overlap_context_refoliation_gate.json",
            "falsifier": "a nonzero conditioned commutator, conditioned algebra dimension other than five, unequal D55-identified cell blocks, support-preserving old roots, or unit completeness weight after old-root compression",
        },
        {
            "id": "C61",
            "status": "conditional_extension",
            "observable": "context-first rank-six phase instrument with outcome equal to minimal four-support and the local C58 phase orbit",
            "prediction": "conditional on publishing or superselecting D60 minimal support before the phase read, the fifteen literal D55 cells each carry C58's seven phase-orbit effects, producing a normalized 105-outcome instrument whose algebra is direct-sum_(15 supports) C^5 of dimension 75; all effects and positive roots commute, every cell projects literally to D55, and the instrument has zero covariance failures under all 720 causal permutations and the internal GL(2,3) generators",
            "dependencies": ["D58 literal D55 support cells", "D60 intrinsic support context", "C58 local uniform phase instrument", "support publication or superselection before phase read"],
            "scope": "a positive finite conditional instrument, not a reinterpretation of D59 and not an adopted measurement law; the trigger for support publication, arbitrary-causet extension, geometry response, append amplitudes, state and continuum limit remain open",
            "source": "overlap_context_conditional_refoliation_theorem.md; support_k26_overlap_context_refoliation_gate.json",
            "falsifier": "failure of normalization, a nonliteral local C58 block, a noncommuting effect or root, algebra dimension other than 75, outcome count other than 105, or failed S6/GL2 covariance",
        },
        {
            "id": "D62",
            "status": "derived_contract",
            "observable": "tower naturality of the C61 support-first phase family and its operational relation to C60 at rank five",
            "prediction": "the support-first family descends literally on all thirty K(2,6)-to-K(2,5)-to-K(2,4) support chains and agrees with C58 at rank four; at rank five its 35 effects have span 20 and generate direct-sum_5 C^5 of dimension 25, while C60's twelve effects have span eight and algebra dimension eleven; their full effect spaces intersect in only two dimensions, C60 has nonzero off-support blocks, and the support-first span contains the five individual support projectors, so neither instrument is a classical postprocessing of the other; only after support dephasing does C60 yield the same four-dimensional effect span and five-dimensional D55 algebra as support-label-forgotten C61",
            "dependencies": ["C58 rank-four phase instrument", "C60 global coherent rank-five phase instrument", "C61 context-first rank-six construction", "D58 support tower", "canonical support conditional expectation"],
            "scope": "an exact three-rank instrument-naturality and inequivalence theorem; it proves C61 belongs to a consistent family but does not select that family over C60, invalidate C60, or derive support publication",
            "source": "context_first_phase_tower_theorem.md; support_context_first_phase_tower_gate.json",
            "falsifier": "a failed support chain, rank-five span/algebra dimensions other than 20/25 and 8/11, a common full effect span other than two, postprocessing equivalence, or failure of the dephased D55 quotient",
        },
        {
            "id": "C62",
            "status": "conditional_extension",
            "observable": "arbitrary-rank context-first phase family obtained by publishing four-support and applying C58 in that cell",
            "prediction": "conditional on support publication at every eligible rank, the instrument family direct-sum_(four-supports T) C58(T) is support-natural under restriction, with rank-four member C58, rank-five member of 35 outcomes and algebra dimension 25, and rank-six member C61 of 105 outcomes and algebra dimension 75",
            "dependencies": ["D58 all-rank four-support carrier", "D62 exact three-rank naturality", "C58 local phase instrument", "support publication or superselection at every eligible rank"],
            "scope": "a natural conditional instrument family, not a selected measurement or growth law; arbitrary-causet overlap compatibility, event eligibility, publication rate, geometry response and state remain open",
            "source": "context_first_phase_tower_theorem.md; support_context_first_phase_tower_gate.json",
            "falsifier": "a support restriction that fails to preserve a literal C58 cell, noncommuting local effects, failed covariance, or a rank-four/five/six member different from the certified family",
        },
        {
            "id": "D63",
            "status": "derived_contract",
            "observable": "state and geometry consequences of an eligible event that either does nothing or publishes D60 support into a durable record",
            "prediction": "the Kraus family K_no=sqrt(1-p)I and K_T=sqrt(p)P_T is CPTP and has a pure Stinespring completion; ignoring the record gives Phi_p(rho)=(1-p)rho+p Delta_support(rho), while every conditioned branch and the record-included global state remain pure; after hazards p_k every inter-support coherence is multiplied by product_k(1-p_k), and an equal fifteen-support superposition has purity [1+14 product_k(1-p_k)^2]/15; every support-diagonal record-blind geometry effect has exactly unchanged expectation, whereas coherence-sensitive comparisons inherit the coherence multiplier and classical geometry marginals change only when an explicit record-conditioned response kernel is supplied",
            "dependencies": ["D60 intrinsic support PVM", "standard linear CPTP instrument composition", "durable orthogonal event record", "record-blind versus record-conditioned geometry effects kept distinct"],
            "scope": "an exact observer-event channel, purity and nonresponse classification; it does not select p, event eligibility, record durability, a feedback kernel, topology observable, growth law, or continuum behavior",
            "source": "occasional_observer_event_theorem.md; support_occasional_observer_event_gate.json",
            "falsifier": "failure of trace preservation or the global isometry, mixed conditional branches, coherence survival other than the hazard product, a changed support-diagonal geometry expectation, or feedback-independent classical geometry change",
        },
        {
            "id": "C63",
            "status": "conditional_extension",
            "observable": "partial classicalization produced by occasional observer-like events",
            "prediction": "conditional on a declared set of causally eligible events and a Bell-local covariant Bernoulli hazard p, nonobserver events retain support coherence while observer events publish support; constant p gives remaining coherence (1-p)^N after N opportunities, ranging continuously from global coherence at p=0 to effective support superselection at p=1, while record-conditioned append feedback can make the resulting topology distribution depend on the observation history",
            "dependencies": ["D63 observer-event channel", "chosen eligible-event predicate", "chosen covariant hazard p or local invariant function", "durable publication record", "optional chosen record-to-geometry feedback kernel"],
            "scope": "a conditional process family illustrating mixed populations of nonobserver, private and public events; no hazard, eligibility predicate, feedback kernel, topology preference, state or phenomenological scale is selected",
            "source": "occasional_observer_event_theorem.md; support_occasional_observer_event_gate.json",
            "falsifier": "non-CPTP event mixing, order dependence on disjoint spectators, a coherence law different from (1-p)^N, geometry response without a coherent comparison or feedback kernel, or failed covariance of the eligibility/hazard rule",
        },
        {
            "id": "D64",
            "status": "derived_contract",
            "observable": "causal placement and geometry consequences of a full-support observer read on the first actual future append square",
            "prediction": "in a serial publication-then-feedback mechanism, a record produced at o cannot control the spacelike anchor x merely because one linear extension generates o first, but is available to a descendant g; this leaves a same-update joint completed-region birth/read instrument as a distinct allowed mechanism; the two observer/anchor birth orders reach the same endpoint branchwise, x<g versus x incomparable g are distinct unlabeled causets, diagonal geometry effects are exactly observation blind, and any coherent geometry contribution is multiplied by 1-p; all 720 S6 covariance maps and both append orders close exactly, while an illegal spacelike record read has conditional square defect 0.4",
            "dependencies": ["D58 K(2,6) fifteen-support carrier", "D60 intrinsic support PVM", "D63 occasional support-publication channel", "serial durable-record causality", "independent-birth refoliation", "C52 distinction between joint and serial instruments"],
            "scope": "an exact finite serial-causality, mechanism-separation and nonresponse theorem; it does not impose the stronger unearned rule that every joint read support lie in every outcome precursor, and derives neither an eligibility predicate nor a hazard, coherent geometry effect, record-feedback kernel, response sign, global growth law, state or continuum behavior",
            "source": "occasional_observer_future_append_square_theorem.md; support_occasional_observer_future_append_square_gate.json",
            "falsifier": "a serial record controlling a spacelike operation without square failure, unequal final relations for the two legal observer/anchor orders, isomorphic link/no-link endpoints, a changed diagonal geometry expectation, coherent scaling other than 1-p, or failed S6 covariance",
        },
        {
            "id": "C64",
            "status": "conditional_extension",
            "observable": "coherent and published-record mechanisms by which an occasional full-support observer changes a later intrinsic causal relation",
            "prediction": "conditional on the displayed future response laws, the covariant effect E_j=I/2+epsilon(|u_in><u_out|+h.c.) with |epsilon|<=1/2 changes Pr(x<g) only through surviving inter-support coherence, while a positive descendant kernel q_no,q_in,q_out depending on the invariant membership j in T changes it through a durable record; the witness epsilon=0.4 and (q_no,q_in,q_out)=(0.4,0.8,0.2) gives p=0-to-1 shifts -0.377123617 and +0.2 respectively, both with pure retained-record dilations, exact branchwise refoliation and S6 covariance",
            "dependencies": ["D64 causal future-append cell", "chosen coherent effect or record-feedback kernel", "chosen hazard p", "uniform coherent support witness state", "durable observer and geometry records"],
            "scope": "two admissible finite response families on a declared anchor context, proving possibility and nonselection; transport of that anchor into the unlinked g precursor is not specified, so strict newborn-local realization needs an inherited pointer or a separately declared regional interpretation. No next-parent context update is supplied; blind descendant reuse fails once the link is forced by transitivity. Their opposite signs forbid interpreting observation frequency itself as a topology preference, and no parameter, mechanism, all-causet extension, metric, dimension or continuum law is selected",
            "source": "occasional_observer_future_append_square_theorem.md; support_occasional_observer_future_append_square_gate.json",
            "falsifier": "loss of positivity or normalization, mixed retained-record global output, nonzero refoliation/covariance residual, zero relational record/geometry information for q_in unequal q_out, or a model-independent response sign across the two admitted mechanisms",
        },
        {
            "id": "D65",
            "status": "derived_contract",
            "observable": "projective consistency of a classical geometry propensity under two overlapping spacelike observer records",
            "prediction": "for the K(2,6) four-support orbit, two distinct membership records have joint fiber counts 1,4,4,6 and centered conditional-expectation eigenvalue -1/5; requiring one state-independent Q1 and exchange-symmetric Q2 to recover either one-record response for every input state forces Q2(b,c)=Q1(b)=Q1(c) on all four patterns and hence Q1(0)=Q1(1), so universal two-sided projective classical induction is geometry blind; the actual two-observer/common-descendant append square, commuting optional-publication instruments, shared-record rather than independent-resampling control, retained-record purity and all S6 covariance checks pass exactly",
            "dependencies": ["D58 K(2,6) four-support carrier", "D63 optional support publication", "D64 serial record causality", "two distinct anchored membership PVMs", "two-sided projectivity under forgetting either record for every input state"],
            "scope": "an exact finite state-independent scalarization and causal-composition theorem for classical record induction; it does not apply when projectivity is defined relative to a chosen Omega, when publication actively changes the law, or when geometry is controlled by a coherent joint instrument",
            "source": "two_observer_geometry_induction_trilemma_theorem.md; support_two_observer_geometry_induction_gate.json",
            "falsifier": "a nonconstant state-independent Q1/Q2 satisfying both marginal identities for every support state, joint membership counts other than 1,4,4,6, noncommuting observer branches, failed refoliation/covariance, or equality of the shared-support record law with independent resampling",
        },
        {
            "id": "C65",
            "status": "conditional_extension",
            "observable": "Omega-relative martingale induction of common-future geometry propensities from one to two observer records",
            "prediction": "relative to uniform Omega and the additive centered ansatz Q1=1/2+beta_1(m-2/3), overlap consistency forces beta_2=(5/4)beta_1; at beta_1=1/4 the exact two-record values are 1/12,19/48,19/48,17/24, while unrenormalized reuse fails by 1/30 and the complete positive symmetric lift remains the interval Q2(01)=Q2(10) in [1/6,5/12]; every observer-hazard pair leaves the unread geometry probability exactly 1/2 although the record/geometry mutual information is 0.107553884 bits, and a biased-state control breaks the fixed-Haar marginal by 1/48",
            "dependencies": ["D65 overlap conditional expectation", "chosen uniform Omega", "chosen one-record coefficient beta_1", "additive centered response ansatz or a chosen point in the positive lift interval", "common-future record-conditioned geometry instrument"],
            "scope": "a nontrivial finite law/state-coupled information-refinement family, not an unconditional geometry drive or selected induction; Omega, beta_1, lift point, observer hazards, active/coherent alternative, all-causet extension, metric and continuum limit remain unselected",
            "source": "two_observer_geometry_induction_trilemma_theorem.md; support_two_observer_geometry_induction_gate.json",
            "falsifier": "a coupling renormalization other than 5/4 in the additive ansatz, failure of either Haar marginal, hazard-dependent unread geometry, zero record/geometry correlation, positivity failure, or persistence of the same marginal rule under the registered biased-state control",
        },
        {
            "id": "D66",
            "status": "derived_contract",
            "observable": "positivity and duplicate invariance of an affine predictable geometry drift added to the D65 two-observer martingale",
            "prediction": "writing Q=M_Omega+delta R on the actual K(2,6) common-future cell, simultaneous positivity of all zero-, one- and two-record branches is exactly -1/24<=delta<=7/48; for two distinct records the unread link law is 1/2+delta(p0+p1), so nonzero ensemble drift is admissible, but taking R to be the number of publication events double charges two copies of the same durable fact by the exact amount delta p0 p1 and is therefore not invariant under duplicate publication",
            "dependencies": ["D65 uniform-Omega additive martingale witness", "homogeneous affine predictable-drift ansatz", "D63 optional publication hazards", "append-only durable-record idempotence"],
            "scope": "an exact finite positivity classification and obstruction within the affine two-observer ansatz; it proves neither that records source geometry nor a value or sign of delta, and does not classify nonlinear drift, arbitrary record algebras, all causets, metric response or continuum dynamics",
            "source": "two_observer_geometry_drift_theorem.md; support_two_observer_geometry_drift_gate.json",
            "falsifier": "a tighter or wider positivity interval in the stated affine cell, failure of the exact hazard formula, or invariance of raw event-count drive under duplicate publication",
        },
        {
            "id": "C66",
            "status": "conditional_extension",
            "observable": "ensemble geometry drift sourced by growth of the durable record algebra accessible to a common-future event",
            "prediction": "conditional on A=delta R_g with R_g=log2 of the number of nonempty atoms in g's accessible commutative binary-record algebra, the local valuation is 0 for no record, 1 for one record or a duplicate join, and 2 for two distinct records; at delta=1/12 full distinct publication raises Pr(y<g) from 1/2 to 2/3 while full duplicate publication raises it only to 7/12, and the response is observer-order independent, S6 covariant in all 324000 transports, spectator local and admits a pure retained-record dilation",
            "dependencies": ["D66 affine drift classification", "chosen coupling of geometry to accessible record-algebra rank", "chosen delta in [-1/24,7/48]", "D65 reference state and martingale", "causal/read-closure definition of accessibility"],
            "scope": "the minimum normalized idempotent additive valuation on this two-bit record lattice, not an adopted gravitational law; the coupling premise, delta and its sign, normalization beyond binary generators, observer hazards, Omega, higher-overlap composition, all-causet extension, dimension, metric and continuum behavior remain unselected",
            "source": "two_observer_geometry_drift_theorem.md; support_two_observer_geometry_drift_gate.json",
            "falsifier": "join-order dependence, duplicate sensitivity, inaccessible-spectator dependence, S6 or purity failure, positivity loss, or failure of the proposed valuation on the next three-context composition gate",
        },
        {
            "id": "D67",
            "status": "derived_contract",
            "observable": "composition and selection of accessible-record valuations on the first non-Boolean three-observer context",
            "prediction": "three distinct membership reads on the K(2,6) four-of-six support orbit have exactly seven joint atoms, with 000 uniquely absent, while all one- and two-record restrictions have two and four atoms; Hartley log-dimension and minimum binary-generator count therefore agree as 0,1,2 on every prior context but separate as log2(7) and 3, with exact deficit 3-log2(7); both define duplicate-idempotent endpoint coboundaries, close all six observer orders and all 30240 S6 transports, so the lower-context contracts do not select the three-record valuation",
            "dependencies": ["D58 K(2,6) four-support carrier", "D65 three commuting anchored membership restrictions", "D66/C66 accessible record-algebra proposal", "causal/read-closure endpoint algebra"],
            "scope": "an exact finite nonselection and terminology-correction theorem; it preserves literal C66 log atom count as Hartley capacity but withdraws its identification with integer generator count beyond Boolean cells, and does not choose a geometry coupling, delta, state, hazard, general valuation, metric or continuum law",
            "source": "three_observer_record_valuation_nonselection_theorem.md; support_three_observer_record_valuation_composition_gate.json",
            "falsifier": "an atom other than 000 missing, fewer or more than seven triple atoms, disagreement of the candidates on a lower face, nonzero endpoint path/duplicate/order/covariance defect, or uniqueness of the triple value under the registered lower-context contracts",
        },
        {
            "id": "C67",
            "status": "conditional_extension",
            "observable": "higher-context geometry drift under competing intrinsic valuations of one accessible commutative record algebra",
            "prediction": "if the active term uses accessible Hartley capacity, optional hazards give E[R]=p0+p1+p2-(3-log2(7))p0p1p2 and at delta=1/12 full publication gives Pr(y<g)=1/2+log2(7)/12=0.733946243505; if it uses minimum binary-generator count, E[R]=p0+p1+p2 and the corresponding probability is 3/4; every symmetric triple value in [2,3] is monotone, subadditive, agrees with all lower faces and composes as an endpoint coboundary",
            "dependencies": ["D67 atom census and nonselection theorem", "chosen intrinsic accessible-algebra valuation", "chosen geometry coupling delta", "neutral 1/2 witness response", "chosen observer hazards"],
            "scope": "a conditional family exhibiting operationally distinct higher-context drives, not a selected induction or gravitational law; product composition, operational capacity, state-weighted alternatives, arbitrary algebras, all causets, delta, Omega, metric response and continuum dynamics remain open",
            "source": "three_observer_record_valuation_nonselection_theorem.md; support_three_observer_record_valuation_composition_gate.json",
            "falsifier": "failure of either exact hazard formula, loss of monotonicity/subadditivity or flat composition at the chosen endpoint value, or a derived principle from the existing contracts that uniquely selects one valuation",
        },
        {
            "id": "D68",
            "status": "derived_contract",
            "observable": "whether Bell/spectator locality and refoliation force product record support or additive common-future geometry response",
            "prediction": "complete commuting spectator-fixing three- and five-outcome record PVMs exist both on a full fifteen-atom product and on a five-atom correlated carrier retaining every local outcome, so local instrument compatibility does not force Cartesian support; moreover q_xy=1/2+(x+y)/12+gamma*x*y is positive exactly for gamma in [-2/3,1/3], preserves every zero- and one-region restriction, closes both causal orders, is swap covariant and has a pure retained-record completion, while its mixed second difference is gamma, proving that additive common-future drift is not implied and gamma=0 is only one allowed law",
            "dependencies": ["D67 finite record algebras and coarse-grainings", "Bell/spectator-local sharp publication instruments", "two spacelike regions with a common-future event", "finite positive geometry propensity"],
            "scope": "an exact finite nonimplication theorem; it does not claim that the established immutable archive fails to factor on every disjoint union, and it selects neither correlated support, gamma, a capacity, geometry coupling, state, metric nor continuum dynamics",
            "source": "disjoint_record_capacity_additivity_and_synergy_theorem.md; support_disjoint_record_capacity_additivity_gate.json",
            "falsifier": "failure of completeness, spectator fixing, causal-order closure, swap covariance, positivity or pure completion for every nonzero gamma witness, or a theorem deriving Cartesian support and gamma=0 from the stated Bell/refoliation premises alone",
        },
        {
            "id": "C68",
            "status": "conditional_extension",
            "observable": "selection of an extensive state-independent accessible-record capacity and a strictly additive geometry drift",
            "prediction": "if v(C^n) is isomorphism invariant, normalized by v(1)=0 and v(2)=1, monotone, and additive on full tensor products, then v(C^n)=log2(n) uniquely; minimum binary-generator count fails because R(3)+R(5)=5 while R(15)=4; adopting full Cartesian carrier support and the separate no-synergy condition gamma=0 therefore selects additive Hartley-capacity drift",
            "dependencies": ["D68 nonimplication theorem", "full Cartesian support for the disjoint record carriers", "state-independent algebra-isomorphism invariance", "normalization and monotonicity", "tensor-product additivity", "separate no-common-future-synergy axiom gamma=0"],
            "scope": "a conditional mathematical selection theorem, not a consequence of Bell locality, refoliation, CST or conservation; factorization, extensivity, gamma=0, the geometry coupling delta, state, observer hazards, general interacting joins, metric and continuum behavior remain unselected",
            "source": "disjoint_record_capacity_additivity_and_synergy_theorem.md; support_disjoint_record_capacity_additivity_gate.json",
            "falsifier": "a normalized monotone completely tensor-additive isomorphism invariant capacity other than log2 dimension, failure of Hartley tensor additivity, or derivation/observation of an unavoidable nonzero common-future synergy under the proposed additive law",
        },
        {
            "id": "D69",
            "status": "derived_contract",
            "observable": "intrinsic operational event-type signatures and the information determined by conserved decoration, publication and seam structure before choosing geometry response",
            "prediction": "transport, cycle closure, publication, seam join and common-future join have five distinct linearly independent relabeling-invariant causal/read/write/homology signatures, while closure-copy is the composite signature (1,1,1,0,1); for F3^2, cycle creation, public accessibility and seam allocation each carry scalar magnitude log2(9), although deterministic publication adds zero physical copy capacity, so scalar capacity collapses different operational meanings; conditional Hartley-Mobius coordinates are exactly 0 on the full product, -log2(3) on the correlated 3x5 support, -(3-log2(7)) on the fixed-cardinality triple and +log2(9) on the Mayer-Vietoris seam; five inequivalent positive coupling covectors and existing zero-response publication/seam controls prove that the map from the derived type vector to geometry is not selected",
            "dependencies": ["D45/C51 rank-one closure-publication process", "C35 F3^2 Mayer-Vietoris seam completion", "D67 non-Boolean supported-algebra census", "D68 locality/extensivity nonimplication", "C68 Hartley valuation only for the displayed Mobius coordinates"],
            "scope": "an exact finite typed-process normal form and coupling-nonselection theorem; the operational signatures and capacity ratios are derived, while Hartley interpretation depends on C68 and no geometry coupling, coefficient equality, update law, state, metric or continuum dynamics is selected",
            "source": "intrinsic_typed_event_capacity_potential_theorem.md; support_intrinsic_typed_event_capacity_potential_gate.json",
            "falsifier": "collision or relabeling dependence of the registered signatures, incorrect cycle/pointer/seam atom ratios, failure of a signed Mobius identity, loss of positivity for all displayed covectors, or a unique geometry covector derived from the current source contracts",
        },
        {
            "id": "C69",
            "status": "conditional_extension",
            "observable": "typed geometry interaction obtained by coupling append response to signed accessible Hartley/seam capacity increments",
            "prediction": "if C68 Hartley capacity is adopted and one universal coefficient delta maps its signed Mobius increments to geometry, then full products have zero interaction, constrained 3x5 and fixed-cardinality triple joins contribute -delta log2(3) and -delta(3-log2(7)), and the F3^2 Mayer-Vietoris seam contributes +delta log2(9); at delta=1/12 all terms lie inside the D68 positivity window, fixing relative signs and ratios but not the overall scale",
            "dependencies": ["D69 intrinsic type and interaction ledger", "C68 Hartley capacity choice", "chosen universal scalar coupling delta", "identification of geometry interaction with capacity-potential difference", "appropriate global normalization of the append law"],
            "scope": "a conditional constitutive law, not a consequence of CST, conservation, Bell locality or the existence of event types; delta, universality across type coordinates, nonlinear terms, publication timing, full growth normalization, metric and continuum behavior remain unselected",
            "source": "intrinsic_typed_event_capacity_potential_theorem.md; support_intrinsic_typed_event_capacity_potential_gate.json",
            "falsifier": "a response ratio or sign inconsistent with the registered capacity increments once the law is adopted, positivity or composition failure in a larger cell, or proof that one universal capacity covector cannot normalize an all-causet growth process",
        },
        {
            "id": "D70",
            "status": "derived_contract",
            "observable": "normalization level of intrinsic event roles and refoliation covariance of a typed local-growth kernel",
            "prediction": "on the minimal two-maximal-event active-front comparison cell, covariance gives two equal transport weights and one closure weight, so every positive ratio rho=c/t defines P(T_left)=P(T_right)=1/(2+rho) and P(C)=rho/(2+rho), but rho remains free; publication and F3^2 seam values are conditional nine-state fibers of already selected cylinders rather than geometry alternatives, and flattening either register overcounts its cylinder by nine; at the C69 witness rho=9^(1/12), flat publication changes the closure marginal from 0.375182945492 to 0.843852869200; disjoint local kernels tensor and commute, whereas global one-move softmax histories differ by Z_A/Z_B for unequal local partition functions, so Bell-local odds do not by themselves select a refoliation-covariant scheduler",
            "dependencies": ["D69 intrinsic operational type ledger", "C51 normalized closure-publication cylinder", "C35 normalized Mayer-Vietoris seam completion", "existing Bell and disjoint-refoliation contracts", "declared minimal bounded-active-front comparison cell"],
            "scope": "an exact finite stratification and normalization obstruction; it derives which roles may be normalized at the same level and rejects global one-move softmax in the unequal-partition witness, but does not derive the active-front proposal domain, response map, rho, publication trigger, scheduler, holding rates or an all-causet process",
            "source": "stratified_typed_growth_normalization_theorem.md; support_stratified_typed_growth_normalization_gate.json",
            "falsifier": "flat register refinement preserving every cylinder marginal, equality of the two unequal-Z global-softmax paths, failure of the factorized local kernels to commute, or derivation of rho and a scheduler from the current contracts",
        },
        {
            "id": "C70",
            "status": "conditional_extension",
            "observable": "finite stratified typed-growth process with local capacity response and covariant scheduling",
            "prediction": "after declaring the bounded active-front proposal cell, a positive response map such as rho=2^(delta Delta K_cycle) gives a normalized transport/closure kernel; attaching the C51 publication pointer and C35 seam as separately normalized conditional fibers preserves the selected geometry cylinders, and a symmetric external schedule assigns equal probabilities to disjoint update orders and coarse-grains to the tensor-product endpoint",
            "dependencies": ["D70 stratified normal form", "chosen active-front proposal domain", "chosen positive capacity response and delta", "chosen publication trigger", "C51/C35 conditional fiber normalizations", "chosen covariant scheduler or holding-rate law"],
            "scope": "a consistent fixed-cell construction and proof of existence, not a selection theorem; its response function, scale, proposal family, measurement trigger and scheduler are added law data. D71 rejects extending it by a nonconstant ambient-cycle-increment-only response under precursor Bell locality and identifies a reachability restriction in literal nonempty current-maxima eligibility; no overlapping-front or arbitrary-causet extension is certified, and state selection, metric and continuum dynamics remain open",
            "source": "stratified_typed_growth_normalization_theorem.md; support_stratified_typed_growth_normalization_gate.json",
            "falsifier": "failure of positivity or normalization, a publication/seam cylinder defect, order dependence under the supplied scheduler, Bell-spectator dependence of local odds, or failure to extend the construction to the next overlapping active-front cell",
        },
        {
            "id": "D71",
            "status": "derived_contract",
            "observable": "causal availability of cycle-capacity controls and the distinction between raw, normalized and clocked overlapping growth",
            "prediction": "ambient Hasse-cycle increment splits as ell(I)+c(I)-c_C(I), with ell(I)=maxima(I)-components(I) the existing C53 precursor-local cost; disconnected overlapping append squares force a positive ambient-rank-only raw response into f(k)=f(0)rho^k, but deleting a spacelike common top changes closure-to-singleton odds from f(m-1)/f(0) to one, so Bell locality on the full ideal domain forces every f(k)=f(0); precursor-local nonlinear weights instead pass all raw and Bell checks but not normalized growth. Across 51 parents, 2026 squares and 1619 Bell pairs the geometric global response has 140 Bell and 1326 normalized-square failures, while local 1+k^2 has zero raw/Bell defects but 1435 normalized-square failures. Strict nonempty current-maxima eligibility removes both shared-parent paths and generates only chains from one seed; state-dependent clock rescaling leaves the embedded jump kernel unchanged",
            "dependencies": ["D70/C70 fixed-cell distinction", "positive scalar ambient-rank-only ansatz on all precursor ideals", "precursor-deletion Bell ratio contract", "actual incomparable-append refoliation squares", "C53/D52 prior local-capacity result", "D48 prior harmonic normalization classification"],
            "scope": "all-size analytic obstructions with exact small-causet corroboration; the pure row kernel f(ambient rank)/Z cannot satisfy both Bell and refoliation, since the Bell-forced constant choice fails the 1/32 versus 1/20 square. This is not a no-go for general local quantum effects, separately supplied covariant baseline kernels, restricted-support theories or changed locality semantics. The surviving local capacity is already C53 and is not a new geometry selector; no replacement dynamics or C71 law is adopted",
            "source": "overlap_capacity_locality_and_clock_obstruction.md; support_overlap_capacity_locality_gate.json",
            "falsifier": "failure of the explicit increment or spectator-odds identities, a nonconstant positive ambient-rank-only response satisfying all stated Bell comparisons, a clock rescaling changing jump odds, or a nonchain singleton-seeded strict-maxima nonempty growth history",
        },
        {
            "id": "C34",
            "status": "conditional_extension",
            "observable": "smallest geometry-indexed incidence/provenance junction for one endpoint-kernel decision",
            "prediction": "conditional on internal F3 Gauss neutrality and the counting metric, the peer and linked causal fillings with one common four-event boundary map onto the same 27-label A4 boundary but have respectively an F3^3 torsor of 27 fillings and one filling per boundary; cycle-translation invariance uniquely selects the peer uniform evaluation line while an exact Fourier basis retains all 26 nontrivial cycle modes; for every endpoint type pair the direct-sum birth sqrt(1-p_ab)V_peer plus sqrt(p_ab)V_link is isometric and restores exact one-decision normalization, and a complete two-outcome cap rotation compares the invariant geometry modes coherently with maximum unitarity residual 2.220e-16, no postselection, nonzero gauge-invariant geometry interference, exact disjoint refoliation and Bell spectator cancellation; the F3^2 tensor lift has 729 boundary labels and 729 peer fillings per boundary",
            "dependencies": ["D41 symmetric endpoint kernel", "D42 support-closure diagnosis", "declared internal Gauss constraint", "counting metric and uniform cycle vacuum", "primitive retained endpoint types", "coherent cap phase"],
            "scope": "exact finite construction on the smallest completed linked/peer cell and its F3^2 tensor lift; it repairs one binary geometry decision, not the full 467/576 three-peer missing mass, and overlapping-junction associativity, all-causet functoriality, state/kernel/phase selection, and continuum behavior remain open",
            "source": "geometry_fibered_incidence_provenance_junction_theorem.md; support_geometry_fibered_incidence_provenance_junction_gate.json",
            "falsifier": "failure of either bulk to cover A4, a nonuniform or non-torsor fiber, nonisometric boundary evaluation, loss of a cycle mode, a nonunitary completed cap, Bell/refoliation failure, or an overlap-composition obstruction requiring incompatible boundary data",
        },
        {
            "id": "C35",
            "status": "conditional_extension",
            "observable": "full-archive composition of two overlapping geometry-fibered incidence junctions",
            "prediction": "conditional on the C34 Gauss/counting bridge, two linked/peer cells sharing a source and cap but no edge have a disconnected overlap with Mayer-Vietoris dimension s=1; in all four geometry branches their common scalar boundary image has 243 labels, while global cycle dimensions 7,4,4,1 exceed the embedded local sums 6,3,3,0 by exactly one, so composition after merging away the seam is short by a factor three and its local-coset vacuum has overlap squared 1/3 with the direct global vacuum; every merged boundary label has exactly three compatible local source/cap flow allocations, and retaining this already-present F3 allocation seam is necessary and sufficient to reconstruct every scalar fiber without changing endpoint probabilities or adding a primitive datum, while the full F3^2 decoration retains a nine-state two-trit allocation seam and has no-seam overlap squared 1/9",
            "dependencies": ["C34 finite geometry-fibered junction", "D38 Mayer-Vietoris seam theorem", "declared internal Gauss constraint", "counting metric", "retained global incidence archive"],
            "scope": "exact finite two-cell overlap theorem across all peer/linked branches; it proves full-archive failure without the derived seam and dimensionally closes this composition square with it, but does not prove the three-cell associator or four-cell pentagon, an arbitrary-cover geometry functor, recovery of the full 467/576 multi-decision mass, or selection of state/kernel/phase",
            "source": "overlapping_geometry_junction_seam_composition_theorem.md; support_overlapping_geometry_junction_seam_composition_gate.json",
            "falsifier": "a merged-boundary local archive with the full global fiber rank, a global boundary with other than three compatible local allocations, a geometry branch with seam quotient dimension other than one, or failure of the retained allocation seam to parameterize the global conserved-flow fiber",
        },
        {
            "id": "C36",
            "status": "conditional_extension",
            "observable": "associativity of three overlapping geometry-fibered incidence junctions",
            "prediction": "conditional on the C34/C35 Gauss/counting bridge, every one of the eight peer/linked three-cell branches has a common 2187-label scalar boundary and global cycle rank exactly two above the sum of local ranks; every merged boundary has nine compatible local source/cap allocations, and the ((UV)W) and (U(VW)) seam bases are related by the nonidentity determinant-one matrix [[2,2],[1,0]] in GL(2,3), equivalently by the boundary-controlled affine permutation (x,y)->(y,Q-x-y); all 19683 allocations have zero roundtrip, associator and three-chart cocycle failures, so the archive is pseudonaturally associative with a strict chart cocycle rather than literally strict in one coordinate basis; all eight nontrivial scalar seam Fourier modes survive, and the full F3^2 decoration retains all 80 nontrivial modes on its 81-state seam while all 5832 endpoint-geometry probability branches remain normalized; no associator phase or new primitive register is required",
            "dependencies": ["C34 finite geometry-fibered junction", "C35 retained boundary-allocation seam", "oriented F3 incidence flow", "internal Gauss neutrality", "counting metric", "D41 symmetric endpoint kernel"],
            "scope": "exact finite three-cell theorem across all peer/linked branches and all boundary allocations; it proves this associator and strict chart cocycle but not the four-cell pentagon, arbitrary-cover geometry functor, full multi-decision CSG recovery, or selection of state/kernel/cap phase",
            "source": "three_geometry_junction_seam_associator_theorem.md; support_three_geometry_junction_seam_associator_gate.json",
            "falsifier": "a three-cell branch with seam quotient dimension other than two, a noninvertible parenthesization map, any allocation/cocycle defect, loss of a seam Fourier mode, or a geometry-dependent associator correction",
        },
        {
            "id": "C37",
            "status": "conditional_extension",
            "observable": "four-cell Stasheff pentagon for overlapping geometry-fibered incidence junctions",
            "prediction": "conditional on the C34--C36 Gauss/counting bridge, all sixteen peer/linked four-cell branches have a common 19683-label scalar boundary and global cycle rank exactly three above the sum of local ranks; every merged boundary has 27 compatible source/cap allocations, all 531441 of which conserve the cap flow; each of the five binary parenthesizations independently supplies a rank-three seam basis completing the actual incidence cycle archive, every pentagon edge is an invertible GL(3,3) permutation of the 27 seam states, and the long and short Stasheff routes agree with zero defect while all five-chart cocycles close; all 26 nontrivial scalar Fourier modes survive, the full F3^2 decoration retains all 728 nontrivial modes on its 729-state seam, and all 104976 endpoint-geometry probability branches remain normalized; the incidence seam sector therefore has a canonical phase-free pentagon with no new register, without proving that a separate quantum comparison 3-cocycle is absent or selected",
            "dependencies": ["C34 finite geometry-fibered junction", "C35 retained allocation seam", "C36 three-cell associator", "oriented F3 incidence flow", "internal Gauss neutrality", "counting metric", "D41 symmetric endpoint kernel"],
            "scope": "exact finite common-source/cap four-cell theorem across every peer/linked branch and all boundary allocations; it proves the incidence-seam pentagon on this carrier, not arbitrary-cover coherence, an all-causet geometry functor, uniqueness of the quantum associator phase, full multi-decision CSG recovery, or state/kernel/cap-phase selection",
            "source": "four_geometry_junction_seam_pentagon_theorem.md; support_four_geometry_junction_seam_pentagon_gate.json",
            "falsifier": "an incomplete tree seam basis, singular pentagon edge, nonzero long-versus-short route defect, lost Fourier mode, or geometry-dependent pentagon correction",
        },
        {
            "id": "C38",
            "status": "conditional_extension",
            "observable": "all-rank functoriality of common-interface geometry-fibered incidence junctions",
            "prediction": "conditional on the C34--C37 Gauss/counting bridge, every finite family of n>=2 connected edge-disjoint cells sharing exactly a source and cap has global cycle dimension sum_i beta_i+n-1 and an affine F3^(n-1) local-boundary allocation seam over each merged boundary; every ordered full binary tree is a bijective chart given by left-subtree source totals, its directed source-to-cap path basis completes the actual incidence archive, and the transitions T_ST=encode_T o decode_S obey T_TU T_ST=T_SU, so every associahedron coherence diagram commutes; the C34 cell family has boundary dimension 2n+1, retains all 3^(n-1)-1 scalar seam Fourier modes and all 3^(2(n-1))-1 full-F3^2 modes, and keeps endpoint weights normalized; finite corroboration checks all 196 trees, all associahedron rotation edges and all 252 peer/linked branches through n=7 with zero defects",
            "dependencies": ["C34 finite geometry-fibered junction", "C35 retained allocation seam", "C36 associator", "C37 pentagon", "connected edge-disjoint common-source/cap cells", "internal Gauss neutrality", "counting metric"],
            "scope": "analytic for every finite n in the exact common-source/cap overlap family, with finite corroboration through n=7; it does not cover unequal pairwise overlaps, nontrivial triple intersections, cyclic/general cover nerves, arbitrary causets, or selection of the separate quantum comparison cocycle, state, kernel, or cap phase",
            "source": "all_n_common_interface_geometry_junction_functor_theorem.md; support_all_n_common_interface_geometry_junction_functor_gate.json",
            "falsifier": "a common-interface family with a different Euler seam rank, a nonbijective binary-tree chart, an incomplete path seam basis, a noncommuting associahedron route, or loss of a Fourier mode",
        },
        {
            "id": "C39",
            "status": "conditional_extension",
            "observable": "descent of geometry-fibered incidence junctions on the minimal cyclic cover nerve",
            "prediction": "conditional on the C34--C38 Gauss/counting bridge, three connected edge-disjoint linked/peer cells with three disjoint two-vertex pairwise overlaps, empty triple intersection and triangle nerve have global cycle rank exactly four above the embedded local ranks in all eight geometry branches; the three original reduced-H0 pairwise seams have rank only three and leave one missing scalar trit, while an explicit lifted H1(nerve) cycle completes every global incidence archive; every one of the 243 global boundary labels has 81 compatible local boundary allocations, but original pairwise reads produce only 27 values with three preimages each; all three iterated-gluing charts are affine GL(4,3), reconstruct all 19683 allocation rows and obey the strict cocycle, so recomputing composite intersections or retaining the equivalent derived Cech/chain ledger restores exact associative composition without a new primitive register; omission is short by factor three for scalar F3 and factor nine for F3^2",
            "dependencies": ["C34 finite geometry-fibered junction", "C35 retained allocation seam", "C38 common-interface functor boundary", "three-cell triangle cover", "oriented F3 incidence flow", "internal Gauss neutrality", "counting metric"],
            "scope": "exact finite theorem for the minimal non-star cyclic cover across all eight peer/linked branches and every boundary allocation; it proves one nerve-H1 correction but not arbitrary nerves, higher Cech degrees, nonempty triple intersections, an all-causet geometry functor, or selection of the separate quantum comparison cocycle, state, kernel, or phase",
            "source": "triangle_nerve_geometry_junction_cech_theorem.md; support_triangle_nerve_geometry_junction_cech_gate.json",
            "falsifier": "rank-four original pairwise seam reads, a nerve-cycle lift inside the local-plus-pairwise span, a boundary fiber other than 81, or a nonbijective/nonassociative iterated-gluing chart",
        },
        {
            "id": "C40",
            "status": "conditional_extension",
            "observable": "Čech-boundary relation for geometry-fibered incidence junctions with a nonempty triple overlap",
            "prediction": "conditional on the C34--C39 Gauss/counting bridge, three connected edge-disjoint linked/peer cells whose three two-component pairwise overlaps share one common triple-overlap vertex have a filled triangle nerve with H1=0 and global cycle rank exactly three above the embedded local ranks in all eight geometry branches; the three original reduced-H0 pairwise seams now complete every global archive, while the path lift of the apparent triangle loop is closed but adds zero quotient rank and is a pairwise-seam combination modulo local cycles; all 27 global boundary labels have exactly 27 compatible local allocations and the three pairwise reads are bijective on all 729 rows; all three iterated-gluing charts are affine GL(3,3) and obey the strict cocycle, so the triple overlap removes exactly the one scalar nerve trit present in C39, or two F3 coordinates for the full F3^2 decoration, without a new phase or primitive register",
            "dependencies": ["C34 finite geometry-fibered junction", "C35 retained allocation seam", "C39 empty-triple triangle control", "one common triple-overlap vertex", "oriented F3 incidence flow", "internal Gauss neutrality", "counting metric"],
            "scope": "exact finite filled-triangle theorem across all eight peer/linked branches and every boundary allocation; it proves the first Čech-boundary relation but not arbitrary-cover descent, higher Čech degrees, physical gauge flatness, an all-causet geometry functor, or selection of a quantum comparison cocycle, state, kernel, or phase",
            "source": "filled_triangle_geometry_junction_cech_boundary_theorem.md; support_filled_triangle_geometry_junction_cech_boundary_gate.json",
            "falsifier": "a fourth quotient dimension, a pairwise-read ambiguity, a lifted triangle loop independent modulo local cycles, or a nonbijective/nonassociative three-coordinate gluing chart",
        },
        {
            "id": "C41",
            "status": "conditional_extension",
            "observable": "all-finite conserved-flow descent on connected edge-disjoint vertex-overlap cell covers",
            "prediction": "conditional on the C34--C40 Gauss/counting bridge, for every finite connected union G of connected cells U_i with disjoint edge sets and vertex-only overlaps, construct the bipartite incidence multinerve K with one node per cell, one node per shared global vertex and one incidence edge for each membership; then H1(G;F3)/direct_sum_i H1(U_i;F3) is naturally isomorphic to H1(K;F3), with connected-cover seam dimension sum_v(m_v-1)-number_of_cells+1; K-cycles lift to actual global flows and complete the local cycle archive, while every cell insertion contributes the Mayer--Vietoris component increment and all orders telescope to the same rank; 1167 connected cover patterns, 18872 independent local tree/cycle geometry branches and 50126 insertion orders pass exactly through exhaustive rank four plus structured rank seven, including 869 controls where the ordinary simple nerve one-skeleton gives the wrong count; C35--C40 are therefore instances of one component-sensitive multinerve theorem and no new primitive seam register is required",
            "dependencies": ["C34 finite geometry-fibered junction", "C35--C40 seam and triangle certificates", "finite connected cover", "connected edge-disjoint cells", "vertex-only overlaps", "oriented F3 incidence flow", "internal Gauss neutrality", "counting metric"],
            "scope": "analytic for every finite connected edge-disjoint vertex-overlap cover, with exhaustive finite corroboration through four cells/four shared vertices and structured families through seven cells; shared-edge or higher-chain overlaps require the full Cech--cellular total complex and remain open, as do quantum comparison phases, state/kernel selection, all-causet dynamics and continuum physics",
            "source": "general_vertex_overlap_incidence_multinerve_theorem.md; support_general_vertex_overlap_incidence_multinerve_gate.json",
            "falsifier": "a cover satisfying the hypotheses whose global-mod-local cycle rank differs from H1(K), a multinerve cycle without a global lift, an order-dependent Mayer--Vietoris total, or a shared-edge extension incorrectly captured by the vertex-only formula",
        },
        {
            "id": "C42",
            "status": "conditional_extension",
            "observable": "two-cell conserved-flow descent with an arbitrary shared edge subgraph",
            "prediction": "conditional on the C34--C41 Gauss/counting bridge, for any two connected graph cells U,V with finite shared subgraph I and connected union G, the exact sequence 0->H1(I)->H1(U) direct_sum H1(V)->H1(G)->reduced_H0(I)->0 gives beta1(G)=beta1(U)+beta1(V)-beta1(I)+c(I)-1; overlap H1 is exactly the relation space identifying duplicated local cycles, while reduced H0(I) is exactly the new seam quotient; the Cech mapping cone T2=C1(I), T1=C1(U)+C1(V)+C0(I), T0=C0(U)+C0(V) satisfies d1d2=0 and reproduces H1(G), with shared-edge boundaries removing |V(I)|-c(I) false vertex-multinerve seam directions; every one of 1099 labeled overlap graphs through five vertices and all 4396 private tree/cycle branches passes with zero failures, while the C41 vertex-only rule fails on the 1094 overlaps containing at least one edge; no new primitive register is added because every cone term is an existing cell or intersection chain",
            "dependencies": ["C41 vertex-overlap multinerve theorem", "two connected graph cells", "finite shared subgraph", "connected union", "oriented F3 incidence chains", "internal Gauss neutrality", "counting metric"],
            "scope": "analytic for every finite two-cell graph cover with arbitrary shared subgraph, with exhaustive labeled corroboration through five overlap vertices; three-or-more-cell shared-chain descent requires the full multi-column Cech--cellular total complex and remains open, as do quantum comparison phases, state/kernel selection, all-causet dynamics and continuum physics",
            "source": "two_cell_shared_edge_cech_mapping_cone_theorem.md; support_two_cell_shared_edge_cech_mapping_cone_gate.json",
            "falsifier": "a two-cell cover violating the Mayer--Vietoris formula, an overlap cycle not producing one local relation, an additional overlap component not producing one seam, a non-chain mapping cone, or mapping-cone H1 differing from global H1",
        },
        {
            "id": "C43",
            "status": "conditional_extension",
            "observable": "all-finite graph-chain descent through the Čech--cellular total complex",
            "prediction": "conditional on the C34--C42 Gauss/counting bridge, for any finite graph G covered by subgraphs U_i, the double complex C_pq=direct_sum over (p+1)-fold intersections of C_q with total differential d=partial_cellular+(-1)^q partial_Cech augments quasi-isomorphically to C_*(G), because the horizontal row belonging to each graph vertex or edge is the exact augmented simplex complex on the cells containing it; hence total homology equals graph homology for every finite cover and all higher total homology vanishes; in the first three-cell shared-chain gate, triple C0 relates pairwise seam allocations and triple C1 relates pairwise shared-edge identifications, with 515 overlap configurations and 4120 private-cycle branches giving zero defects, while omitting triple C0 overcounts H1 in 467 configurations and omitting triple C1 leaves spurious H2 in 98; every total-complex group is an existing intersection chain and every differential a canonical boundary/inclusion, so finite graph-chain descent requires no new primitive seam register",
            "dependencies": ["C41 incidence multinerve theorem", "C42 two-cell mapping cone", "finite graph cover by subgraphs", "all nonempty finite intersections", "oriented F3 cellular chains", "internal Gauss neutrality", "counting metric"],
            "scope": "analytic for every finite graph-subcomplex cover with arbitrary vertex/edge overlaps and any finite number of cells, with exhaustive first higher-column corroboration on three cells; this closes chain kinematics, not derivation of the cover from CST, Hilbert metric, quantum comparison cocycle, cosmological state, publication trigger, growth dynamics, all-causet amplitude functor, or continuum physics",
            "source": "finite_graph_cover_cech_cellular_total_complex_theorem.md; support_three_cell_shared_chain_cech_total_complex_gate.json",
            "falsifier": "a finite subgraph cover whose total differential does not square to zero, whose simplex membership row is not exact, whose total homology differs from union homology, or a three-cell triple-overlap relation not supplied by the stated C0/C1 columns",
        },
        {
            "id": "C44",
            "status": "conditional_extension",
            "observable": "append/refoliation naturality of the intrinsic maximal-shadow conserved-flow archive",
            "prediction": "conditional on the C34--C43 Gauss/counting bridge and the previously declared intrinsic causal-shadow cover U_b=G(P)|J^-(b), every causet append canonically induces a subordinate cover map: an old maximum maps to itself if it survives and otherwise to the newborn whose shadow contains its entire old shadow; the induced normalized Cech--cellular chain map commutes with augmentation; for two disjoint births, the raw composite cover maps differ exactly when an old maximum lies in both precursors, but the two maps are contiguous and the signed Cech prism gives an explicit all-degree chain homotopy, so the archive is functorial in the homotopy category; the induced H1 map is the literal Hasse-graph inclusion, is injective, and is strictly independent of birth order; all 3645 disjoint append squares on naturally labelled old causets through four events, involving 4510 distinct shadow complexes and 1275 noncommuting raw path pairs, pass with 1275 explicit nonzero homotopies and zero lost H1 classes",
            "dependencies": ["C43 finite graph-cover total-complex theorem", "intrinsic maximal-shadow cover Q_shadow", "finite causet append", "disjoint newborns", "oriented F3 Hasse-graph chains", "internal Gauss neutrality", "counting metric"],
            "scope": "analytic for every finite causet append and every disjoint append square at graph-chain level, with exhaustive finite corroboration through four old events; this derives the classical chain comparison and its refoliation homotopy, not a preferred raw Cech representative, quantum inner product, amplitude/phase on the prism, coherent Q compatibility, publication trigger, comparison of inequivalent final causets, state selection, or continuum physics",
            "source": "causal_shadow_append_homotopy_naturality_theorem.md; support_causal_shadow_append_naturality_gate.json",
            "falsifier": "an append whose old maximal shadow is contained in neither its surviving nor newborn target cell, a non-chain induced Cech map, a disjoint square whose two cover maps are noncontiguous, a failed prism identity, an order-dependent induced H1 map, or loss of an old H1 class",
        },
        {
            "id": "C45",
            "status": "conditional_extension",
            "observable": "quantum coisometry/instrument lift of the intrinsic causal-shadow refoliation prism",
            "prediction": "conditional on C44 and the declared counting/Haar metric, dualizing each injective append map i on H1 gives a surjective holonomy restriction r=i^*, whose normalized finite-group pushforward Q_r|x>=|r(x)>/sqrt(|ker r|) is a coisometry; surjective kernel sizes multiply, so sequential and direct Q maps compose exactly, and C44 path equality makes both disjoint birth orders literally the same Q rather than merely the same channel; Q completes without postselection through the complementary projector I-Q^*Q, and every pulled-back effect, including a non-diagonal Fourier effect, is refoliation independent; all 3645 C44 squares and 4510 shadow complexes pass through final H1 rank four and Hilbert dimension 81; phase uniqueness is classified rather than assumed: exhausting 19683 cube-root phase functions on F3^2->F3 leaves exactly the three constant phases under translation covariance, while a nontrivial scalar square holonomy survives the three-birth braid, so chain homotopy and triple coherence alone do not kill a projective append cocycle; the existing positive counting-cone/cross-context Q convention fixes the remaining scalar to phase zero, hence no new phase is needed inside the adopted branch but bare CST has not selected that branch",
            "dependencies": ["C44 causal-shadow append homotopy functor", "finite H1/H^1 duality over F3", "counting/Haar Hilbert metric", "normalized positive cone Q", "cross-context phase-zero theorem", "outcome-complete complement"],
            "scope": "analytic for every finite C44 append/refoliation square inside the counting/Haar branch, with exhaustive finite corroboration through four old events; strict Q transport and instrument/effect naturality are derived conditionally, while selection of the counting-positive branch, observability or exclusion of projective append cocycles outside it, publication, inequivalent-final-causet comparison, cosmological state and continuum physics remain open",
            "source": "causal_shadow_quantum_prism_lift_theorem.md; support_causal_shadow_quantum_prism_lift_gate.json",
            "falsifier": "a C44 inclusion with nonsurjective dual restriction, failure of normalized Q composition or coisometry, an incomplete complementary instrument, an order-dependent non-diagonal effect, a label-dependent translation-covariant phase, or a nonzero phase surviving the adopted positive cross-context Q convention",
        },
        {
            "id": "C46",
            "status": "conditional_extension",
            "observable": "operational accessibility of a projective refoliation-square phase under durable schedule records",
            "prediction": "conditional on the C45 two-path quantum lift, a scalar square holonomy phi is exactly observable on a coherent route pointer through <X>=cos(phi) and <Y>=sin(phi), with positive outcome-complete complementary instruments; copying which order occurred into N durable orthogonal schedule records produces a GHZ phase whose every proper-subsystem marginal and every computational/classical schedule observable is exactly phi independent, while global X parity and YX parity on all N+1 order systems recover its cosine and sine; the nontrivial F3^3->F3 C45 Q control factors the final archive from this phase for basis, uniform and generic complex inputs, and disjoint spectators do not change eraser probabilities; zero through five redundant copies and the phases 0,+2pi/3,-2pi/3 pass all 14 tests; therefore the optional cocycle is operationally superselected by the current durable classical schedule algebra and changes no existing prediction, but becomes measurable after adding coherent preparation of alternative birth orders and a new completed-common-future quantum-eraser instrument with nonclassical access to every schedule copy and all outcomes retained",
            "dependencies": ["C45 positive-Haar quantum prism lift", "coherent superposition of the two birth orders", "durable orthogonal schedule copies", "complete complementary X/Y parity instrument", "existing schedule-record complementarity theorem"],
            "scope": "analytic for a scalar phase between equal C45 path maps with any finite number of perfectly copied orthogonal order records, with explicit finite checks through five copies; superselection holds for the frozen classical schedule observer algebra, while coherent path preparation and the full-record completed-region quantum eraser are conditional new bridges, and no inequivalent-final-causet, publication-selection, cosmological-state or continuum claim follows",
            "source": "refoliation_phase_superselection_quantum_eraser_theorem.md; support_refoliation_phase_observability_gate.json",
            "falsifier": "a phase-sensitive proper-subsystem or classical-record statistic, failure of the full X/Y fringe, a nonpositive/incomplete eraser outcome, phase dependence of the unread archive or disjoint spectator, or an existing record-preserving cap implementation of the required global recovery",
        },
        {
            "id": "C47",
            "status": "conditional_extension",
            "observable": "normalized quantum comparison of inequivalent causal boundaries inside a specified common future",
            "prediction": "conditional on C45's positive counting/Haar transport and a specified common-future cospan P->R<-P', the cross operator K_R=Q_r Q_s^* is a partial isometry whose rank is exactly 3^c, where c=dim H1(P)+dim H1(P')-rank(r,s) is the shared embedded cycle dimension; its nonzero matrix elements equal the normalized common-extension fiber count 3^((p+q)/2-j), K is a contraction, K^*K and I-K^*K form a positive complete binary instrument, and every further common append leaves K literally unchanged; all 8852 nonisomorphic incomparable stem cospans through five common-future events and 1040 intrinsic complexes pass all rank, spectrum, amplitude, instrument and future-enlargement checks, while named inequivalent shared-cycle and independent-cycle examples give ranks three and one; the same abstract one-cycle endpoints admit both ranks under different embeddings, so the cospan is physical comparison data and no canonical inner product between unrelated final universes is claimed",
            "dependencies": ["C45 positive-Haar quantum prism lift", "specified finite common-future cospan", "injective durable H1 inclusions", "counting/Haar metric", "outcome-complete complement"],
            "scope": "analytic for every finite pair of stems in a specified common future in the positive counting/Haar branch, with exhaustive naturally labelled corroboration through five common-future events and larger named shared-cycle controls; this derives cospan-relative comparison and later-future independence, not selection or summation of cospans, an endpoint-only inner product, the counting-positive branch, a cosmological state, publication, or continuum physics",
            "source": "common_future_causal_boundary_comparison_theorem.md; support_common_future_cross_comparison_gate.json",
            "falsifier": "a specified cospan violating the shared-cycle rank or unit singular-spectrum law, a nonpositive complement, a further common append changing K, or two coordinate/refoliation descriptions of one cospan giving inequivalent operators",
        },
        {
            "id": "C48",
            "status": "conditional_extension",
            "observable": "common-refinement sectors and the information retained by the positive-Haar boundary comparison",
            "prediction": "conditional on C47 and fixed endpoint causets, two finite common-future cospans admit a common injective stem refinement exactly when their induced endpoint-union boundary spans are endpoint-compatibly isomorphic; sufficiency is constructive by free amalgamation along that common downset; every compatible refinement preserves the full K operator, not only its rank; K factors through the subdirect relation L_D=im[H^1(D)->H^1(P) plus H^1(P')], and in fixed endpoint charts support(K)=L_D, so K is faithful on cohomological relations while shared dimension alone is not; the causet census checks 17406 refinement legs over 8852 endpoint spans, 12583 compatible apex pairs and 1111 genuinely branching pairs with zero defects, and the independent census exhausts all 107 subdirect F3 relations through two trits per endpoint with zero operator collisions; nevertheless K is not a complete causal-sector invariant, because identified versus distinct singleton endpoint spans have the same trivial K=(1) but no common injective refinement; full causal sectors are boundary-span sectors, while K classifies their cohomological comparison image",
            "dependencies": ["C47 specified-common-future comparison", "fixed endpoint causets and injective stem maps", "endpoint-compatible span isomorphism", "finite free amalgamation over a downset", "positive counting/Haar metric"],
            "scope": "analytic for finite causal cospans over fixed endpoints and their F3 cohomology relations, with exhaustive causet corroboration through five final events and exhaustive subdirect-relation corroboration through two trits per endpoint; this classifies refinement equivalence and the exact information loss of K, but does not select or sum boundary spans, select the positive-Haar branch, construct a cosmological state, or derive continuum physics",
            "source": "common_refinement_boundary_span_sector_theorem.md; support_common_refinement_comparison_sector_gate.json",
            "falsifier": "two endpoint-compatible equal spans without a free common stem amalgam, a compatible refinement changing K, distinct subdirect relations with the same positive-Haar operator, or a common injective refinement between the identified and distinct singleton spans",
        },
        {
            "id": "C49",
            "status": "conditional_extension",
            "observable": "classical and coherent measures over C48 boundary-span sectors under CSG growth",
            "prediction": "conditional on a positive CSG coupling sequence, the sequential law gives a normalized projectively consistent DGC measure mu_n on causet histories, but it does not select which unordered pair of embedded stems is the comparison query; after any normalized relabeling-covariant selector s(alpha|C) is declared, the C48 span pushforward nu_n(D)=sum_C mu_n(C) sum_alpha s(alpha|C)1[D(alpha)=D] is automatically a normalized classical measure, and storing D in an orthogonal durable record makes that measure exactly cut consistent; across four positive coupling families through five events, 1628 transition cases, 352 coupling-resolved isomorphism classes and 816 selector/state cases have zero normalization, DGC, covariance and durable-cut defects; nevertheless uniform-occurrence and size-biased selectors are both covariant but differ by total variation 0.360084, 0.292524, 0.176671 and 0.331602 in the four families, proving selector nonuniqueness; the retained-record comparison is block diagonal, while phases 0,+/-2pi/3 leave its density matrix unchanged but change a complete coherent eraser probability from 1 to 1/4, so coherent span interference additionally requires relative phases and a nonclassical eraser not supplied by CSG probabilities",
            "dependencies": ["C48 boundary-span refinement sectors", "chosen positive CSG coupling sequence", "declared normalized relabeling-covariant endpoint-pair selector", "durable orthogonal span record", "C47 complete span comparison instruments"],
            "scope": "analytic for finite CSG history cylinders and every already-specified covariant span selector, with exact rational corroboration through five events for four positive coupling families and two inequivalent selectors; this derives classical pushforward normalization and durable-cut consistency, not a unique endpoint-pair selector, coherent relative phases, a span-record eraser, an all-causet cosmological state or continuum physics",
            "source": "csg_history_vs_boundary_span_measure_theorem.md; support_csg_boundary_span_measure_gate.json",
            "falsifier": "a normalized CSG parent whose span pushforward fails normalization, a relabeling-covariant selector violating DGC, a retained span record changing under later identity growth, covariance uniquely forcing the two tested selectors to agree, or a CSG probability determining the coherent relative phase without added structure",
        },
        {
            "id": "C50",
            "status": "conditional_extension",
            "observable": "intrinsic causal geometry response of the D41 symmetric endpoint-type kernel along a matched-order finite scaling trajectory",
            "prediction": "conditional on the abstract D41 durable endpoint types and an independently retuned finite RG family, the symmetric contrast p_same=p0(1+c), p_diff=p0[1-c S/(1-S)] with S=sum_a mu_a^2 keeps the iid endpoint-pair mean exactly p0 while changing unmarked causal shape after transitive closure; the biased strong cell mu=(1/2,1/4,1/4), c=3/2 crosses from worsening the 4D interval profile at N=512 to improving it at N=2048 and 4096; a fresh-seed held-out gate with a regenerated Minkowski reference validates reductions in interval-profile TV from 0.0645 to 0.0318 and 0.0880 to 0.0697 at N=2048, and from 0.0860 to 0.0362 and 0.1158 to 0.0564 at N=4096 for observation sizes 40 and 80, with all bootstrap bounds clearing reference noise and realized ordering differences at most 0.00249; however, the frozen candidate fails the independent exact-cardinality midpoint-scaling gate and significantly worsens the 64--127 interval residual by 0.1029 at N=2048 and 0.0534 at N=4096, proving that a real interval-abundance repair is not yet manifoldlike multiscale geometry",
            "dependencies": ["D41 symmetric endpoint-kernel marked CSG", "declared biased durable type state mu=(1/2,1/4,1/4)", "declared strong symmetric contrast c=3/2", "independently retuned p0(N) finite RG family", "4D Minkowski sprinkling references", "Myrheim-Meyer, interval-abundance and midpoint-scaling diagnostics"],
            "scope": "finite numerical scaling classification through N=4096 with fresh-seed held-out interval validation and an independent midpoint falsifier; it establishes intrinsic diagonal decoration/state-to-geometry response and a partial locality repair, not selection of mu, c or p0(N), an all-causet incidence/provenance realization of the endpoint type, a projective continuum law, manifoldlikeness, an intrinsic metric or Einstein dynamics",
            "source": "typed_endpoint_geometry_scaling_classification_theorem.md; support_typed_endpoint_geometry_observables_gate.json; support_typed_endpoint_geometry_scaling_gate.json; support_typed_endpoint_geometry_heldout_gate.json; support_typed_endpoint_midpoint_crosscheck_gate.json",
            "falsifier": "failure of the held-out matched-order interval reductions under exact reproduction, a midpoint improvement satisfying the rejected preregistered criterion, or an independent larger-N test showing that the interval signal is a finite-size reversal rather than a stable scaling window",
        },
        {
            "id": "C51",
            "status": "conditional_extension",
            "observable": "causal-process consistency of one genuine sharp holonomy-publication event on the D45 all-causet carrier",
            "prediction": "conditional on adding a generative rule that fires at an intrinsic rank-one cycle closure, the minimal four-event diamond has gauge-invariant F3^2 holonomy h=a01-a02+a13-a23 and the unique sharp faithful nondemolition publication is the nine-state controlled copy; on the chosen D45 edge-Haar state all outcomes have probability 1/9, the unread source has purity 1/9 and its old relative mode lies at trace distance 8/9 from the unmeasured coherent parent; nevertheless outcome cylinders marginalize exactly to every prior geometry weight, repeat readers agree, disjoint durable spectators are unchanged, and two edge-disjoint closures give 81 normalized branchwise-commuting outcomes; D45 joint uncomputation restores the counterfactual unmeasured parent but erases the fact, whereas pointer-local do(R=0) leaves the source dephased and h Haar while conditioning on R=0 selects h=0, producing exact TV 8/9; a zero-Fourier pointer-erasure branch restores coherence with probability 1/9; hence the closure-copy law defines a causal stochastic process without a distinguished final boundary, but the publication trigger remains new conditional dynamics rather than a consequence of CST, conservation or Omega",
            "dependencies": ["D45 coherent edge-Haar carrier and view-aware restriction", "intrinsic rank-one diamond closure", "new sharp faithful closure-publication trigger", "orthogonal durable nine-state pointer", "causal intervention semantics"],
            "scope": "exact on the minimal rank-one F3^2 diamond and arbitrary edge-disjoint tensor repetitions, with exhaustive 6561 edge assignments, 6561 gauge potentials, 3888 affine intertwining checks and 81 two-closure branches; this integrates one stochastic instrument but does not derive its trigger, treat overlapping closures without a declared causal order or joint instrument, assemble all contextual payload/cap instruments, select Omega or CSG couplings, or establish continuum quantum gravity",
            "source": "rank_one_closure_publication_process_theorem.md; support_rank_one_closure_publication_process_gate.json",
            "falsifier": "a non-gauge-invariant diamond holonomy, incomplete publication effects, failure of cylinder marginalization or spectator locality, noncommuting edge-disjoint branches, equality of do-reset and conditioning, deterministic eraser recovery, or derivation that a terminal boundary is required for the displayed generative process",
        },
        {
            "id": "C52",
            "status": "conditional_extension",
            "observable": "local amplitudes for two nonisomorphic fifth-event appends controlled by inherited gauge-invariant diamond holonomy",
            "prediction": "conditional on a binary local decision between the legal open-lower-diamond and full-diamond precursors and on a positive nondemolition holonomy control, GL(2,3) has exactly the zero and nonzero orbits on F3^2, so every equivariant binary isometry is specified by one unit C2 amplitude vector per orbit; the canonical probability family is (p_zero,p_nonzero) in [0,1]^2 with coherent relative phases, and the explicit p_zero=4/5, p_nonzero=1/5 witness is complete, gauge invariant, GL-covariant, spectator-local and exactly commuting under disjoint refoliation while its open Kraus operator lies 0.397523195999963 from the closest fibre-blind scalar; on Haar h it gives P(open)=4/15, P(h=0|open)=1/3 versus prior 1/9, and orbit/geometry mutual information 0.114712647054 bits; full physical holonomy-translation symmetry would collapse the two orbits and force fibre blindness, but that symmetry changes h and is not vertex gauge redundancy",
            "dependencies": ["D45 inherited rank-one F3^2 holonomy carrier", "declared binary subset of two legal nonisomorphic append targets", "positive diagonal/nondemolition geometry instrument", "GL(2,3) covariance rather than full holonomy-translation invariance"],
            "scope": "exact classification of the smallest declared local binary geometry decision; it proves admissibility of non-fibre-blind state-to-geometry amplitudes without CSG but does not select their two orbit vectors, normalize over every possible child, construct a global growth law, cover holonomy-changing instruments, or imply continuum quantum gravity",
            "source": "minimal_holonomy_controlled_geometry_amplitude_classification.md; support_minimal_holonomy_controlled_geometry_amplitude_gate.json",
            "falsifier": "a third GL(2,3) orbit on F3^2, failure of gauge invariance or completeness, spectator or refoliation dependence of the displayed instrument, isomorphism of the two target children, forced equality of the zero/nonzero orbit vectors under only the declared symmetries, or a global extension obstruction if the local result were promoted to a full law",
        },
        {
            "id": "C25",
            "status": "conditional_extension",
            "observable": "Haar provenance statistics from a closure-indexed derived Cech public holonomy ledger",
            "prediction": "conditional on the new generative law that each intrinsic cycle closure creates a sharp faithful public record of the full newly extended H^1 class, D33 forces exact dephasing in the controlled-copy presentation and hence the conjugate finite Fourier provenance read is Haar; D37 adds an equivalent birth-cut presentation in which the new holonomy and pointer co-emerge from one affine-covariant joint-birth isometry, rather than an h-dependent channel reading a pre-existing source; D38 globalizes that presentation to every rank and overlap: positive projective Omega disintegrations compose across refoliations, and retaining the Mayer-Vietoris seam gives lossless descent with uniform conditional seam entropy s ln(3), but this very classification proves that functoriality does not select Haar amplitudes; this law is compatible with refoliations, connected acyclic spectators, and arbitrary finite graph covers, but it is not the existing full-support Weyl leaf instrument, its publication trigger and Omega remain unselected by current CST growth axioms, D34 finds no trigger on the first cycle-supporting common future, D35 proves that no larger scan of the unchanged I_h tensor Phi dynamics can supply one after h is durable, D36 separates it from transported causal-cut records, and D37 shows that an inaccessible primordial tape is visibly equivalent only by paying exponential memory for independent ongoing facts or imposing maximal cross-cycle dependence",
            "dependencies": ["D31 delayed theta-closure copy", "D32 public-holonomy ledger theorem", "D33 sharp-publication uniqueness", "D34 existing-growth trigger negative", "D35 all-depth h-blind no-publication theorem", "D36 fresh-cycle law/state/intervention discriminator", "D37 causal-comb memory-allocation theorem", "D38 all-rank joint-birth/seam functor", "closure-triggered public-fact law", "finite Fourier evaluation pairing"],
            "scope": "all finite Hasse graphs over F3 at the kinematic/instrument level; dynamical selection of publication and extension to the complete quantum-causal state remain open",
            "source": "support_theta_closure_public_holonomy_lock_gate.json; general_public_holonomy_ledger_theorem.md; support_general_public_holonomy_ledger_theorem_gate.json; all_rank_joint_birth_seam_functor_theorem.md; support_all_rank_joint_birth_seam_functor_gate.json",
            "falsifier": "failure of publication dephasing or Haar Fourier statistics, nonassociative overlap gluing, Bell leakage, or an obstruction/derivation theorem for the all-causet closure-copy law",
        },
        {
            "id": "C26",
            "status": "conditional_extension",
            "observable": "relation between Mayer-Vietoris seam information and the topological entropy unit of the candidate pointed center",
            "prediction": "conditional on the group-matched pointed D(Z3) center dictionary, every F3 Mayer-Vietoris seam trit contributes exactly ln(3)=gamma[D(Z3)], so a seam of dimension s carries s candidate topological entropy units; the C4 witness has seam entropy, direct flat-state edge entropy, and pointed-center gamma all equal to ln(3), but the connected-overlap K(2,4) control has zero seam and raw edge entropy ln(3), and 2274 of 12769 four-vertex covers likewise separate the quantities; throughout that census raw edge entropy is seam plus a nonnegative cut excess, so the seam is a group-matched topological edge-mode contribution rather than the complete entanglement entropy; D(Z3^2) and doubled Fibonacci have different gamma, the match does not select a unique category, and physical TEE still requires a two-dimensional thickening, gapped vacuum, boundary-factorization prescription, and area-law subtraction",
            "dependencies": ["D38 Mayer-Vietoris seam entropy", "conditional D(Z3) quantum-double skeleton", "pointed-center total quantum dimension", "extended-edge flat gauge-state comparison"],
            "scope": "exact categorical entropy-unit comparison and exhaustive four-vertex graph-cover control; conditional on the D(Z3) dictionary and not a derived CST center functor, physical modular theory, or topological-entanglement-entropy observable",
            "source": "mayer_vietoris_tqft_entropy_junction_classification.md; support_mayer_vietoris_tqft_entropy_junction_gate.json",
            "falsifier": "a group-matched pointed center with gamma different from ln(3), negative raw-minus-seam excess on the stated census, or a physical thickened-TV entropy subtraction that fails to leave the predicted seam contribution",
        },
        {
            "id": "C27",
            "status": "conditional_extension",
            "observable": "two-dimensional pointed-TV entropy subtraction associated with a Mayer-Vietoris seam",
            "prediction": "conditional on the D(Z3) vacuum bridge and a two-dimensional cell thickening, the exact boundary-matched annular combination Q=S(U)+S(V)-S(U intersection V)-S(U union V) cancels local boundary length and equals 2s ln(3), not s ln(3); an independent contractible-disk Kitaev-Preskill tripartite combination has I3=-ln(3), fixing gamma_KP=ln(3), and therefore the correctly normalized junction identity is S_seam=s gamma_KP=Q/2; connected-overlap s=0 controls give Q=0; the result is exact across 120 configurations spanning p=2,3,5, sizes 8,10,12, thicknesses 1,2, and four local edge-ownership conventions, with zero entropy and convention residual; this establishes the TEE normalization inside the pointed bridge but does not derive D(Z3), the thickening, modular/ribbon observables, or a continuum limit from bare CST",
            "dependencies": ["C26 group-matched seam/TQFT entropy-unit junction", "conditional D(Z3) vacuum bridge", "two-dimensional torus cellulation", "extended edge algebra", "Kitaev-Preskill and annular boundary-matched entropy subtractions"],
            "scope": "exact finite-field subgroup-state theorem on the declared 120 pointed D(Zp) cellulation/region configurations; conditional bridge statement rather than a bare-CST categorical or continuum derivation",
            "source": "pointed_tv_thickened_seam_entropy_theorem.md; support_pointed_tv_thickened_seam_entropy_gate.json",
            "falsifier": "a declared regulator or factorization convention with noncancelling boundary combination, annular Q different from 2s ln(p), disk gamma different from ln(p), or a future CST-derived physical completion with a different normalized seam entropy",
        },
        {
            "id": "C28",
            "status": "conditional_extension",
            "observable": "functorial pointed-double boundary transport of the CST H1 holonomy and Fourier-dual provenance ledgers",
            "prediction": "conditional on assigning the pointed-double sector space D(H)=H x H* to each finite F3 holonomy ledger, every surjective restriction f:H_child->H_parent has a canonical positive coisometry Q_f: flux pushes forward to f(x), charge survives exactly when it is the pullback f*(b), and the surviving amplitude is 3^(-dim ker(f)/2); these maps compose exactly, their adjoints give normalized growth isometries, and they compress the candidate pointed modular S and the already physical character-transport T with residuals below 1.6e-16; kernel-translation covariance removes phases within fibers, candidate-S compression removes relative sector phases, and vacuum normalization fixes the global phase; for overlap seam dimension s, compatible local doubled data are short by 2s trits, so lossless quantum gluing requires both the intrinsic seam flux K and dual seam provenance K*, with flux-only retention still short by s; this identifies the annular 2s ln(3) signal with the full doubled seam while s ln(3) is one KP unit per public seam; the correspondence is an explicit functorial construction but bare CST still does not select D(H), realize physical modular S, or supply ribbon framing/Dehn twist",
            "dependencies": ["D38 all-rank H1 restriction/seam ledger", "C22/C23 Fourier evaluation and naturality", "C27 pointed-TV entropy normalization", "conditional D(H) pointed-center assignment", "character-transport cylinder"],
            "scope": "analytic finite-vector-space construction for every surjective F3 restriction, explicitly audited on all 61 maps through rank two, 223705 basis-sector compositions, and 12769 covers; candidate modular compatibility is conditional and is not promoted to a CST-derived physical center or ribbon theory",
            "source": "cst_pointed_double_boundary_functor_theorem.md; support_cst_pointed_double_boundary_functor_gate.json",
            "falsifier": "a failed coisometry/composition or S/T compression, a cover whose doubled deficit is not 2s, a lossless flux-only seam construction, or a CST-derived physical modular/ribbon action incompatible with Q_f",
        },
        {
            "id": "C29",
            "status": "conditional_extension",
            "observable": "physical realizability of pointed-double modular S as an invertible timelike-core boundary operation",
            "prediction": "conditional on the pointed-double mixed flux/charge dictionary, the unpolarized torus quarter-turn J=[[0,-1],[1,0]] becomes exactly the D(Z3) modular S matrix after Fourier transforming longitude holonomy to charge, with residual below 4.3e-16; however, the previously derived temporal class tau makes ker(tau) a canonical meridian line that every causal boundary endomorphism must preserve, while J has irreducible characteristic polynomial x^2+1 over F3 and neither it nor any of its six conjugates preserves an F3 line; all 48 GL(2,3) maps and four projective lines are exhausted, the full line stabilizer has 12 elements, and the exact tau- and orientation-preserving subgroup consists of the same three shears already realized by the oriented crown frames, none of which realizes S; therefore physical modular S is not an invertible evolution in the present timelike-core causal boundary category and can arise only by changing or forgetting temporal polarization, through an out-of-scope noninvertible/coherent cobordism, or as an external Euclidean/TQFT bridge",
            "dependencies": ["C28 pointed-double boundary correspondence", "timelike-core canonical temporal class and meridian kernel", "oriented crown C3 framing shears", "conditional partial-Fourier pointed-double dictionary"],
            "scope": "exact GL(2,3) no-go for invertible boundary maps retaining the existing temporal class; it does not exclude noninvertible cobordisms, coherent sums over causal polarizations, topology change, or infrared modular symmetry after the temporal record becomes unread",
            "source": "causal_modular_s_boundary_rotation_no_go_theorem.md; support_causal_modular_s_boundary_rotation_gate.json",
            "falsifier": "a tau-preserving causal boundary operation in the modular-exchange conjugacy class, failure of the partial-Fourier J-to-S identity, or a valid causal boundary contract in which the retained temporal class does not define an invariant line",
        },
        {
            "id": "C30",
            "status": "conditional_extension",
            "observable": "descent of the pointed-double modular action after covariant contraction of causal temporal polarization",
            "prediction": "after Fourier transforming charge to a second holonomy, every pointed-double coisometry has the exact all-rank form Q_f|x,l>=3^(-dim ker f)|f(x),f(l)>, so it is normalized double pushforward, composes, and intertwines the scalar SL(2,3) action on the holonomy pair; all 61 surjections through rank two, 1464 mapping-class/restriction squares, and every composition square pass below 4.5e-16, upgrading candidate-S compression to full modular naturality; the four temporal lines form one transitive SL(2,3) orbit whose positive invariant contraction E=<u| tensor I is unique up to global phase, is a coisometry, and commutes exactly with every Q_f and mapping-class map; contracting only the line context leaves modular J nontrivial, whereas gauging the complete simultaneous SL(2,3) action makes J trivial; therefore modular covariance descends consistently after causal-polarization forgetting, but E is a noninvertible cap/coarse-graining or boundary evaluation and is not derived as unitary causal retirement of a durable record",
            "dependencies": ["C28 pointed-double boundary correspondence", "C29 fixed-polarization modular-S obstruction", "conditional charge-to-second-holonomy Fourier dictionary", "admission of a noninvertible temporal-line evaluation/coarse-graining"],
            "scope": "analytic double-pushforward and scalar-SL(2,3) naturality at arbitrary finite rank, audited through rank two; conditional physical interpretation because no existing CST retirement law has yet been shown to implement the uniform line contraction, and no continuum or ribbon-T emergence is claimed",
            "source": "polarization_forgetting_modular_descent_theorem.md; support_polarization_forgetting_modular_descent_gate.json",
            "falsifier": "a surjective restriction for which Fourier-transformed Q_f is not normalized double pushforward, a failed SL(2,3) or composition square, a nonunique positive covariant line contraction, trivial modular J after line-only forgetting, or a durable-record theorem forbidding every physical realization of the contraction",
        },
        {
            "id": "C31",
            "status": "conditional_extension",
            "observable": "retirement/sink realization of operational causal-polarization forgetting and its distinction from coherent boundary evaluation",
            "prediction": "conditional on treating temporal polarization as an independently retireable context handle, the certified immutable-archive ontology has a minimal no-deletion Stinespring realization |L,z>->|z>_accessible|L>_sink with a four-dimensional sink; the global map is exactly reversible and SL(2,3)-equivariant, while restricting the active read gives the deterministic CPTP channel Tr_line, whose accessible modular covariance residual is below 1.2e-16, whose arbitrary qutrit spectator marginal is unchanged, and whose 244 line-resolved squares commute exactly with every Q_f through rank two; hence modular covariance is operationally emergent for the infrared observer although the global append-only state retains the causal line; the coherent cap E=<u| tensor I is not this channel because E^dagger E is a rank-one line-sector projector with trace-preservation spectral defect one and its branch probability separates uniform from orthogonal line phases by exactly one, whereas the existing Bell-compatible retirement effect is identity on the unread archive and phase-blind; E is available only as a new covariant completed-boundary outcome or is deterministic on a supplied uniform-line boundary state",
            "dependencies": ["C30 polarization-forgetting modular descent", "quantum archive/active-pointer retirement instrument", "register-aware Bell identity on unread archive cycles", "assignment of temporal-line context to a retireable handle"],
            "scope": "exact four-line Stinespring/channel theorem with scalar SL(2,3), every Q_f through rank two, and arbitrary disjoint spectators; conditional on selective retirement of the line context, and explicitly not a derivation of the coherent Hartle-Hawking cap, its measurement trigger, retirement timing, continuum modular invariance, or ribbon dynamics",
            "source": "polarization_retirement_operational_modularity_theorem.md; support_polarization_retirement_sink_channel_gate.json",
            "falsifier": "failure of global recovery, Kraus completeness, modular or Q_f covariance, spectator locality, a deterministic CPTP realization of E on all line sectors, or an existing Bell-compatible retirement branch whose odds depend on unread line coherence",
        },
        {
            "id": "C32",
            "status": "conditional_extension",
            "observable": "outcome-complete integration of operational polarization retirement and coherent modular evaluation at a completed region",
            "prediction": "conditional on admitting the invariant/complement temporal-line measurement only at a completed boundary, its product with the existing yes/no geometry cap is a normalized strongly positive four-outcome decoherence instrument; across 60 cap/coupling instances, all nine F3^2 records, nine line-state controls, and 4860 four-outcome state instances, the minimum eigenvalue is above -8.9e-17, normalization closes below 6.7e-16, summing the line outcome recovers the sink-trace channel and old geometry functional below 3.4e-16, and summing every outcome recovers the classical decorated-CSG diagonal below 4.5e-16; the retained invariant outcome on the uniform line state reproduces the coherent E cap exactly, while the complement is a nonzero fine-history null kernel with zero probability and zero coarse geometry contribution; invariant and aggregated-complement outcomes are SL(2,3)-covariant, all 244 Q_f Kraus squares close, and cap/refoliation, DGC, spectator, bulk-CSG, and retirement marginals remain unchanged; the architecture therefore hosts coherent modular evaluation as one valid completed-boundary branch but does not select that branch or the uniform-line cosmological state",
            "dependencies": ["C31 operational polarization retirement channel", "completed-region geometry/provenance decoherence functional", "covariant invariant/complement line-sector measurement", "retention of all four joint boundary outcomes"],
            "scope": "exact finite completed-region theorem on the declared cap family with analytic product-effect completeness; conditional because the completed-boundary line measurement, its trigger, selected outcome, and uniform-line state are not derived, and no continuum or ribbon dynamics is claimed",
            "source": "completed_region_polarization_instrument_theorem.md; support_completed_region_polarization_instrument_gate.json",
            "falsifier": "a negative joint kernel, incomplete four-outcome sum, failure to recover sink traceout or classical decorated CSG when outcomes are unread, failed modular/Q_f/cap/spectator covariance, or selection of the invariant branch by the unchanged bulk and retirement laws",
        },
        {
            "id": "C33",
            "status": "conditional_extension",
            "observable": "active-mass scaling at the closure endpoint of the law/state compatibility cone",
            "prediction": "within the declared fixed-width retirement model, put s=sqrt(q0)=1-epsilon and t=s/(2+s) on the equality face; the iid endpoint retirement activity is (4/3)epsilon+O(epsilon^2), while the already-certified charge-blind drift equations give the exact joint-limit condensation crossover rho=z/K => E[Q]/E[M^2]->1/(1+z); 57 charge-resolved trajectories with exact append-only mass conservation give activity/epsilon=1.325204, fixed-K mean-mass exponent -0.931083 against -1, and maximum condensation residuals 0.032743 after activity matching and 0.034379 against the parameter-free curve 1/(1+4K epsilon/3); equal-pair and conjugate-pair newborn controls retain the crossover, so the endpoint is a finite-model mean-field condensation locus rather than the generic cone face being critical",
            "dependencies": ["bounded fixed-width active-front extension", "equality-face approach to q0=1,t=1/3", "uniform DGC-compatible pair selector", "declared one- and two-newborn state laws"],
            "scope": "exact constant-hazard moment theorem plus finite K<=128 charge-resolved scaling scan; conditional as a cosmological/continuum claim because the retirement model is an effective extension, the all-causet Omega and two-birth state remain unselected, and no metric, dimension, manifoldlikeness, or Lorentzian propagation is derived",
            "source": "law_state_endpoint_condensation_crossover_theorem.md; support_law_state_endpoint_mass_scaling_gate_result.md; support_law_state_endpoint_mass_scaling_gate.json",
            "falsifier": "failure of the exact moment identity, loss of inverse-epsilon mass scaling or K-epsilon collapse at larger widths, strong dependence on admissible newborn correlations, or a geometric scaling observable incompatible with mean-field condensation",
        },
        {
            "id": "O1",
            "status": "open",
            "observable": "global cosmological state",
            "prediction": "a finite E3-to-E6 coherent restriction is now classified: character-pullback dual charts and Fourier evaluation commute with every anchor and all six named birth orders, and any dual-diagonal restriction gives Haar newborn Born probabilities while retaining coherence, purity, phase, and correlation data; however, durable memory and conservation do not force the unmeasured global state to be dual diagonal, because coherent records retain phase information and the full Weyl algebra has scalar center; completed-region cap contraction also does not force diagonality, since it has the same cap POVM with or without a separate holonomy publication expectation; public H is uniquely compatible with h up to charge conjugation but their locked versus independent joint law is not selected, and the only finite constructive lock is a new delayed closure-copy law whose invariant record is the full H^1 restriction ledger with Mayer-Vietoris seam data; if a sharp faithful public fact exists its channel is uniquely dephasing, but the natural identity/no-record control proves that the publication trigger is still not selected, the first dynamic trigger audit finds zero Wilson information in one or two new disjoint fragments under bare CSG plus the existing leaf, and the all-depth I_h tensor Phi theorem proves that no larger scan of this unchanged factorized dynamics can publish it; D43-D44 prove that deterministic exact-sum CPTP blocking does not select coherent Haar from finite heat; D45 constructs, after the trivial coherent-character ray is supplied, a projective edge-Haar state on every finite causet and an exactly composable view-aware restriction for every deterministic archive view, while proving that bare partial trace of forgotten recomputed reads instead produces order-one dephasing; C51 now integrates one actual rank-one closure-publication instrument: its history cylinders, spectators and edge-disjoint refoliations close, do-reset differs from conditioning by TV 8/9, and no final boundary is required, but the trigger is explicitly a new conditional law; the core carrier and first stochastic record are therefore mutually consistent, while selection of the Haar ray or trigger and assembly with overlapping/contextual payload instruments and completed-boundary outcomes remain open",
            "dependencies": ["chosen all-causet edge-Haar ray and D45 view-aware restriction", "C51 conditional rank-one closure-publication process", "extension of the finite Fourier-dual natural tower into overlapping stochastic payload/record processes", "choice of causal-process versus whole-history intervention semantics", "D43-D44 exact-sum purity obstruction when coarse blocking is proposed as the selector"],
            "scope": "all decorated causets and all register sectors jointly; D45 closes the immutable edge archive and deterministic materialized views after the state ray is chosen, and C51 closes one rank-one stochastic publication plus arbitrary edge-disjoint repetitions after its trigger is supplied; overlapping/contextual payload instruments, completed-boundary outcomes and their all-causet composition are not yet assembled; D36 separately proves that projective future-record correlations do not by themselves define how surgical interventions act",
            "source": "support_one_event_fourier_dual_tower_gate.json; support_dual_diagonality_record_superselection_gate.json; support_completed_cap_holonomy_read_gate.json; support_internal_public_holonomy_identification_gate.json; support_theta_closure_public_holonomy_lock_gate.json; support_general_public_holonomy_ledger_theorem_gate.json; support_public_holonomy_publication_uniqueness_gate.json; support_existing_growth_holonomy_redundant_record_trigger_gate.json; h_blind_append_no_publication_theorem.md; support_h_blind_append_no_publication_theorem_gate.json; fresh_cycle_law_state_intervention_theorem.md; support_fresh_cycle_law_state_intervention_gate.json; covariant_exact_sum_channel_purity_theorem.md; support_full_covariant_pure_output_feasibility_gate.json; all_causet_edge_haar_state_process_theorem.md; support_all_causet_edge_haar_state_gate.json; rank_one_closure_publication_process_theorem.md; support_rank_one_closure_publication_process_gate.json; open problem",
            "falsifier": "construction or obstruction theorem",
        },
        {
            "id": "O2",
            "status": "open",
            "observable": "all-causet contextual net of completed-boundary instruments",
            "prediction": "an exact positive all-n effect/record tower and provenance-retaining Stinespring lift exist; Q_shadow is not decoration-faithful and the stacky enrichment distinguishes filling groupoids; on the fixed S3 support only F3 produces the modular and nonsplit global one-dimensional quotient with a unique direct-lift section; the earlier two diagonal points m=3/F3 and m=5/F5 are subsumed by the exact rank-(m-2) divisibility theorem on the declared support family, with full-isotropy descent iff the characteristic divides m and a direct m=6/F3 quotient of dimension four; the W_m public quotients are contextual reads rather than autonomous append states, and their exact one-F3-register composition defect is minimally repaired by retaining the durable archive's nonsplit provenance extension E_m=A_m, whose isotropy action is a skew-product cocycle; the branch-complete m=3-to-4-to-5-to-6 realization is pseudonatural, carries E4/E5 through nonpublic stages, and refoliates across all six birth orders; its amplitude classification proves vacuum-only strict preparation from E3 alone, a still-unselected common CP2 ray under fresh factorization, and a larger Bell-compatible Sym3(C3) shared-past sector, so Haar amplitudes are state data rather than a derived growth law; the holonomy and E3 label modules are not equivariantly identical but possess an essentially unique Fourier evaluation pairing, under which a dual-diagonal Omega conditionally forces Haar provenance probabilities while retaining its parameter as coherence; this Fourier dual is natural through the full E3-to-E6 segment: character pullback forces every dual chart, partial traces equal dual marginals, and all six dual endpoints agree; durable memory and conservation do not force dual diagonality, since coherent record copying preserves global phase and the full Weyl algebra has scalar center; moreover, the completed cap contracts the rank-two boundary carrier rather than the archive, because coherent and dephased GL(2,3)-covariant record completions share every certified diagonal block and cap POVM; the internal public H and conserved h are uniquely equivariantly/additively compatible up to charge conjugation, but locked and independent joint laws share all certified marginals; the strict eventwise lock fails because the existing leaf has full nonzero support on tree prefixes, while the unique minimal delayed theta-closure copy passes its finite tests; the general theorem identifies exactly r=d-s trits of extension capacity as a restriction-fiber torsor and rejects an ordinary H^1 cosheaf on disconnected overlaps, replacing it with the full H^1 restriction ledger or an equivalent derived Cech/chain ledger carrying Mayer-Vietoris seam data; if sharp faithful publication occurs, its channel is uniquely H^1 dephasing and its minimal affine/channel-local dilation is controlled copy, but probability Bell locality alone permits hidden spectator twists and the natural identity channel proves that the trigger remains unselected; the first dynamical trigger audit strengthens that negative: bare CSG plus the existing public-Weyl leaf puts zero Wilson information in one or two new disjoint fragments and leaves source off-diagonal 1/9 unchanged, while shared causal access is not copying and the free zero/nonzero response is only a partial conditional orbit record; the all-depth I_h tensor Phi theorem closes this route by proving that no larger adaptive/refoliated scan of the unchanged factorized channel can publish holonomy, while also showing that equal visible probabilities alone would not suffice to establish the no-go; operational holonomy reads with Haar conjugate outcomes therefore require the new h-dependent closure-copy publication law or an h-correlated boundary state, with shared-source access classified separately; coherent chart policy and growth amplitudes remain bridge/open data, and so do the event-level H/h coupling and intrinsic publication criterion, now narrowing the residual freedom to density matrices, phases, correlations, and the all-causet Fourier extension; positive filling weights, derivation of that metric, other support families, and global extension of Q_stack remain open",
            "dependencies": ["complete growth 2-functor", "projectively consistent contextual observer law", "C51 rank-one causal publication process", "causal intervention or final-boundary reconditioning semantics"],
            "scope": "arbitrary completed regions, their overlaps, and nonisomorphic internal fillings; C51 supplies causal intervention semantics for one rank-one closure and edge-disjoint repetitions, but overlapping/contextual publication is not assembled and passive whole-history correlations are not promoted to a causal publication process",
            "source": "support_endpoint_crossing_decoherence_gate.json; support_decorated_union_carrier_observer_fork_gate.json; support_three_cap_contextual_net_gate.json; support_three_cap_exact_threshold_gate.json; support_two_cycle_shared_pair_descent_gate.json; support_s4_four_cap_optimal_resolution_gate.json; support_s5_same_carrier_resolution_profile_gate.json; support_canonical_pair_reentrant_compatibility_gate.json; support_postprocessed_projective_descent_gate.json; support_correlated_native_carrier_repair_gate.json; support_successive_native_carrier_composition_gate.json; support_recursive_resolution_obstruction_gate.json; support_frame_povm_projective_tower_gate.json; support_frame_povm_cp_instrument_lift_gate.json; support_frame_povm_provenance_archive_lift_gate.json; support_frame_weyl_mixed_coherence_gate.json; support_oriented_doublet_frame_weyl_bridge_gate.json; support_oriented_doublet_module_action_gate.json; support_module_frame_instrument_null_deletion_gate.json; support_module_overlap_context_gluing_gate.json; support_intrinsic_causal_shadow_context_gate.json; support_fixed_shadow_decorated_filling_comparison_gate.json; support_stacky_shadow_invariant_sector_gate.json; support_three_filling_stack_triangle_gate.json; support_fixed_shadow_filling_groupoid_census_gate.json; support_common_qutrit_karoubi_retract_gate.json; support_decoration_characteristic_isotropy_resonance_gate.json; support_isotropy_matched_characteristic_family_gate.json; support_isotropy_divisibility_representation_theorem_gate.json; support_modular_quotient_append_composition_gate.json; support_minimal_provenance_augmented_growth_state_gate.json; support_one_event_provenance_growth_tower_gate.json; support_one_event_branch_amplitude_classification_gate.json; support_holonomy_provenance_fourier_omega_bridge_gate.json; support_one_event_fourier_dual_tower_gate.json; support_dual_diagonality_record_superselection_gate.json; support_completed_cap_holonomy_read_gate.json; support_internal_public_holonomy_identification_gate.json; support_theta_closure_public_holonomy_lock_gate.json; support_general_public_holonomy_ledger_theorem_gate.json; support_public_holonomy_publication_uniqueness_gate.json; support_existing_growth_holonomy_redundant_record_trigger_gate.json; h_blind_append_no_publication_theorem.md; support_h_blind_append_no_publication_theorem_gate.json",
            "falsifier": "an all-causet construction or an obstruction theorem",
        },
        {
            "id": "O3",
            "status": "open",
            "observable": "continuum spacetime, dimension, metric, Einstein limit",
            "prediction": "the compatibility-cone closure endpoint supplies an internally selected mean-field mass-condensation crossover with scaling variable K epsilon, while D39 proves that this mass/status process alone does not define replacement-birth causal geometry; D40 supplies the canonical ambient maximal-event working set and its N/log(N) tuned-trajectory scale; D41 proves exact symmetric endpoint-kernel diagonal state-to-geometry backreaction on abstract marked causets; D42 forces geometry-indexed provenance fibers; C34 constructs the smallest such linked/peer junction with a shared conserved-flow boundary, normalized one-decision birth and complete coherent cap while retaining all cycle modes; C35--C40 establish its seams, common-interface coherence and empty/filled triangle descent, C41 proves all-finite conserved-flow descent for every connected edge-disjoint vertex-overlap cover, C42 closes arbitrary shared-subgraph descent for every finite two-cell graph cover, C43 proves all-finite graph-chain descent for arbitrary finite subgraph covers through the full Cech--cellular total complex, C44 derives the intrinsic maximal-shadow cover's append comparison as a refoliation-covariant homotopy functor with injective durable H1 transport, C45 gives that prism a strict coisometric quantum/instrument lift in the positive counting/Haar branch while proving that homotopy alone leaves an optional scalar projective cocycle, C46 proves that such a cocycle is globally X/Y observable but exactly superselected by every proper or classical durable schedule algebra unless a new complete-record quantum eraser is added, C47 gives a normalized partial-isometry comparison between inequivalent boundaries whenever a common-future cospan is specified, with exact shared-cycle rank and invariance under every later common append, C48 proves that compatible-refinement sectors are exactly endpoint-union boundary-span sectors while K faithfully records only their subdirect cohomology relation and can forget cycle-blind causal overlap data, C49 proves that CSG gives normalized history weights and classical span pushforwards only after an endpoint-pair selector is supplied, while covariance leaves distinct selectors and coherent span phases/erasers unselected, and C50 proves that a biased symmetric endpoint-type kernel can reproducibly halve the large-N interval-abundance error at matched ordering density but fails the independent midpoint-scaling test on the largest local intervals; D52 further proves that the conditional finite causal-cycle-capacity support cannot select geometry because it retains both chains and antichains with zero cost at every size; nevertheless an intrinsic selector or sum of boundary spans, comparison of unrelated endpoints, selection of the counting-positive branch or eraser algebra, recovery of the multi-decision quantum law, and the Gauss/counting/type/kernel/state data remain unproved or unselected; no intrinsic metric response or Einstein limit follows, and no projective manifoldlike limit has been established",
            "dependencies": ["C33 endpoint mass crossover", "D39 replacement-birth precursor nonselection", "D40 canonical maximal-event CSG frontier", "D41 symmetric endpoint-kernel marked CSG", "D42 provenance support-closure no-go", "C34 finite geometry-fibered junction", "C35-C42 seam descent", "C43 finite graph-cover total-complex theorem", "C44 causal-shadow append homotopy functor", "C45 positive-Haar quantum prism lift", "C46 phase-superselection/quantum-eraser theorem", "C47 common-future cospan comparison theorem", "C48 common-refinement boundary-span sector theorem", "C49 CSG history-versus-span measure theorem", "C50 typed-endpoint geometry scaling classification", "intrinsic endpoint-pair selector or sum of boundary spans", "selection of the counting-positive branch or global eraser algebra", "controlled joint scaling limit", "manifoldlikeness", "infrared metric observables"],
            "scope": "continuum quantum gravity; canonical causal geometry, an intrinsic active/archive split, a consistent abstract diagonal backreaction family, one conditional coherent geometry-fibered junction, all-finite graph-chain descent, a CST-derived intrinsic classical comparison/refoliation functor, its conditional positive-Haar quantum prism lift, the observer-algebra classification of optional projective phases, cospan-relative comparison of inequivalent boundaries, exact finite boundary-span refinement sectors, selector-conditional classical CSG span measures, and a held-out partial interval-locality repair with an explicit midpoint-scaling falsifier are present, but the full CST-derived cover/comparison/amplitude functor, an intrinsic selector or sum of boundary spans, an endpoint-only comparison of unrelated universes, coherent span phases/eraser, counting/state/global-eraser selection, a joint multiscale manifoldlike trajectory, intrinsic metric observables, and continuum dynamics are not derived",
            "source": "open problem",
            "falsifier": "a controlled geometric scaling derivation from the endpoint, or a theorem that its condensation precludes every extended causal continuum",
        },
        {
            "id": "O4",
            "status": "open",
            "observable": "intrinsic growth drive, clock, and conditional branch measure",
            "prediction": "D46 proves that the present covariance, projectivity, conservation, locality and state contracts define an admissible arena but neither force appends nor select their timing or branch probabilities; D47 strengthens this to amplitudes: tensoring any valid scalar or operator-valued base append functor with D45 preserves all of its equations without selecting it, while C51-type records modify only the off-diagonal decoherence functional and a will-have-been route selection requires an added path-sensitive boundary effect; C52 proves that the no-coupling option is nevertheless false locally, because zero/nonzero holonomy-orbit amplitude vectors can control two nonisomorphic appends while passing gauge, GL, spectator and refoliation tests; D48 then proves that directly normalizing those local orbit weights over every child preserves the tested spectator odds but breaks refoliation, while every positive endpoint-consistent repair is Doob/harmonic data, finite repairs depend on the future cap, and the minimal horizon-independent inherited-holonomy exponential is fibre blind; D49 closes the simplest newborn-increment martingale route: compressed Haar holonomy has only constant positive harmonic functions, while nonconstant archive martingales are freely chosen Radon--Nikodym derivatives and leave geometry marginals unchanged when conditionally normalized; D50 closes bare support coupling: every legal maximal append has a nonempty 9^k decorated fiber and normalized Haar mass one, while raw multiplicity or a target charge changes geometry only after an additional measure or state choice; D51 gives the exhaustive finite-instrument normal form, locating diagonal backreaction in non-scalar branch effects, state/resource kernels, or boundary conditioning; C53 proves that a finite causal-cycle capacity is a consistent support-changing access mechanism, but D52 shows it retains chain and antichain extremes at every size and therefore fails as a standalone geometry selector; D53 then proves that the established internal public-holonomy observer algebra admits abundant non-scalar all-child effects and a globally consistent sector-controlled construction, but neither the observer nor current symmetries select the pair of base laws or cone point; hard-constraint maximum caliber returns its reference and even the comparison-only CSG family contains inequivalent laws; an additional physical principle must therefore specify or derive update existence, a holding rate when physical timing is claimed, and a global conditional amplitude or instrument with genuinely branch-coupled, shape-sensitive, evolving, nonergodic, or boundary-state data, separately from publication and future conditioning",
            "dependencies": ["a physical update principle beyond the present carrier/state contracts", "an independently justified clock or holding rate if waiting times are physical", "a covariant projective amplitude or branch-law selector", "separate publication law or boundary-state/effect account"],
            "scope": "all-causet dynamics and typical geometry; the open problem is stated without assuming CSG and does not invalidate the established decorated kinematics or conditional process constructions",
            "source": "growth_drive_maxcal_nonselection_theorem.md; open problem",
            "falsifier": "a unique update, rate and branch law derived from the existing contracts without an unselected reference, target moment, boundary state, or convenience axiom",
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
        "all_source_certificates_match_their_declared_scope": all(row["pass"] for row in sources.values()),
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
                and "new generative law" in row["prediction"]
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
                and "Mayer-Vietoris seam" in row["prediction"]
                and "remain unselected by current CST growth axioms" in row["prediction"]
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
                and "D33 forces exact dephasing in the controlled-copy presentation" in row["prediction"]
                and "publication trigger and Omega remain unselected" in row["prediction"]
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
        "fresh_cycle_separates_causal_transport_without_overclaiming_global_Omega": (
            any(
                row["id"] == "D36"
                and row["status"] == "derived_contract"
                and "complete h'-blind reset" in row["prediction"]
                and "I(h':R)=ln(9)" in row["prediction"]
                and "does not distinguish the law by passive statistics from every global state" in row["prediction"]
                and "surgical do(R=0)" in row["prediction"]
                and "exact TV difference 8/9" in row["prediction"]
                and "not promoted to a causal process" in row["scope"]
                for row in predictions
            )
            and any(
                row["id"] == "C25"
                and row["status"] == "conditional_extension"
                and "D36 separates it from transported causal-cut records" in row["prediction"]
                and "inaccessible primordial tape" in row["prediction"]
                and "D36 fresh-cycle law/state/intervention discriminator" in row["dependencies"]
                for row in predictions
            )
            and "choice of causal-process versus whole-history intervention semantics" in next(
                row["dependencies"] for row in predictions if row["id"] == "O1"
            )
            and "passive whole-history correlations are not promoted to a causal publication process" in next(
                row["scope"] for row in predictions if row["id"] == "O2"
            )
        ),
        "causal_comb_equivalence_is_priced_by_primordial_memory_not_called_a_no_go": (
            any(
                row["id"] == "D37"
                and row["status"] == "derived_contract"
                and "two exactly identical visible realizations" in row["prediction"]
                and "I(h:R|lambda)=0" in row["prediction"]
                and "D>=9^N" in row["prediction"]
                and "mutual information ln(9)" in row["prediction"]
                and "coherent nine-dimensional tape" in row["prediction"]
                and "does not derive the joint-birth amplitudes" in row["scope"]
                and "prices rather than forbids an infinite Hartle-Hawking tape" in row["scope"]
                for row in predictions
            )
            and any(
                row["id"] == "C25"
                and row["status"] == "conditional_extension"
                and "new generative law" in row["prediction"]
                and "holonomy and pointer co-emerge" in row["prediction"]
                and "exponential memory" in row["prediction"]
                and "D37 causal-comb memory-allocation theorem" in row["dependencies"]
                for row in predictions
            )
        ),
        "all_rank_joint_birth_is_globalized_without_promoting_state_or_trigger_to_a_theorem": (
            any(
                row["id"] == "D38"
                and row["status"] == "derived_contract"
                and "every positive projectively compatible Omega" in row["prediction"]
                and "uniform counting amplitudes are one admissible case" in row["prediction"]
                and "uniform conditional seam entropy s ln(3)" in row["prediction"]
                and "not yet certified as topological entanglement entropy" in row["prediction"]
                and "does not derive the publication trigger" in row["scope"]
                for row in predictions
            )
            and any(
                row["id"] == "C25"
                and row["status"] == "conditional_extension"
                and "D38 globalizes that presentation" in row["prediction"]
                and "functoriality does not select Haar amplitudes" in row["prediction"]
                and "D38 all-rank joint-birth/seam functor" in row["dependencies"]
                for row in predictions
            )
        ),
        "seam_TQFT_junction_is_recorded_as_conditional_unit_match_not_physical_TEE": any(
            row["id"] == "C26"
            and row["status"] == "conditional_extension"
            and "ln(3)=gamma[D(Z3)]" in row["prediction"]
            and "K(2,4) control has zero seam and raw edge entropy ln(3)" in row["prediction"]
            and "2274 of 12769" in row["prediction"]
            and "nonnegative cut excess" in row["prediction"]
            and "does not select a unique category" in row["prediction"]
            and "not a derived CST center functor" in row["scope"]
            for row in predictions
        ),
        "thickened_pointed_TV_gate_keeps_factor_two_and_bridge_scope_honest": any(
            row["id"] == "C27"
            and row["status"] == "conditional_extension"
            and "equals 2s ln(3), not s ln(3)" in row["prediction"]
            and "I3=-ln(3)" in row["prediction"]
            and "S_seam=s gamma_KP=Q/2" in row["prediction"]
            and "across 120 configurations" in row["prediction"]
            and "does not derive D(Z3)" in row["prediction"]
            and "conditional bridge statement rather than a bare-CST" in row["scope"]
            for row in predictions
        ),
        "pointed_double_boundary_functor_is_explicit_but_physical_selection_remains_conditional": any(
            row["id"] == "C28"
            and row["status"] == "conditional_extension"
            and "canonical positive coisometry Q_f" in row["prediction"]
            and "short by 2s trits" in row["prediction"]
            and "dual seam provenance K*" in row["prediction"]
            and "annular 2s ln(3) signal" in row["prediction"]
            and "does not select D(H)" in row["prediction"]
            and "not promoted to a CST-derived physical center" in row["scope"]
            for row in predictions
        ),
        "causal_temporal_polarization_obstructs_modular_S_without_overclaiming": any(
            row["id"] == "C29"
            and row["status"] == "conditional_extension"
            and "becomes exactly the D(Z3) modular S matrix" in row["prediction"]
            and "neither it nor any of its six conjugates preserves an F3 line" in row["prediction"]
            and "same three shears already realized by the oriented crown frames" in row["prediction"]
            and "not an invertible evolution" in row["prediction"]
            and "does not exclude noninvertible cobordisms" in row["scope"]
            for row in predictions
        ),
        "polarization_forgetting_restores_modularity_but_is_priced_as_boundary_evaluation": any(
            row["id"] == "C30"
            and row["status"] == "conditional_extension"
            and "normalized double pushforward" in row["prediction"]
            and "upgrading candidate-S compression to full modular naturality" in row["prediction"]
            and "contracting only the line context leaves modular J nontrivial" in row["prediction"]
            and "gauging the complete simultaneous SL(2,3) action makes J trivial" in row["prediction"]
            and "not derived as unitary causal retirement" in row["prediction"]
            and "conditional physical interpretation" in row["scope"]
            for row in predictions
        ),
        "retirement_derives_operational_modularity_without_promoting_coherent_cap_to_law": any(
            row["id"] == "C31"
            and row["status"] == "conditional_extension"
            and "minimal no-deletion Stinespring realization" in row["prediction"]
            and "244 line-resolved squares commute exactly" in row["prediction"]
            and "operationally emergent for the infrared observer" in row["prediction"]
            and "trace-preservation spectral defect one" in row["prediction"]
            and "existing Bell-compatible retirement effect is identity" in row["prediction"]
            and "not a derivation of the coherent Hartle-Hawking cap" in row["scope"]
            for row in predictions
        ),
        "completed_boundary_hosts_coherent_cap_without_hidden_postselection_or_state_promotion": any(
            row["id"] == "C32"
            and row["status"] == "conditional_extension"
            and "normalized strongly positive four-outcome" in row["prediction"]
            and "summing every outcome recovers the classical decorated-CSG diagonal" in row["prediction"]
            and "nonzero fine-history null kernel" in row["prediction"]
            and "all 244 Q_f Kraus squares close" in row["prediction"]
            and "does not select that branch or the uniform-line cosmological state" in row["prediction"]
            and "selected outcome" in row["scope"]
            for row in predictions
        ),
        "endpoint_mass_crossover_is_recorded_without_promoting_condensation_to_continuum_QG": (
            any(
                row["id"] == "C33"
                and row["status"] == "conditional_extension"
                and "E[Q]/E[M^2]->1/(1+z)" in row["prediction"]
                and "activity/epsilon=1.325204" in row["prediction"]
                and "mean-field condensation locus" in row["prediction"]
                and "no metric, dimension, manifoldlikeness, or Lorentzian propagation is derived" in row["scope"]
                for row in predictions
            )
            and any(
                row["id"] == "O3"
                and row["status"] == "open"
                and "compatibility-cone closure endpoint supplies an internally selected mean-field mass-condensation crossover" in row["prediction"]
                and "no intrinsic metric response or Einstein limit follows" in row["prediction"]
                for row in predictions
            )
        ),
        "retirement_geometry_nonselection_blocks_dimension_claims_until_the_precursor_bridge_exists": (
            any(
                row["id"] == "D39"
                and row["status"] == "derived_contract"
                and "three parent-exchange precursor orbits" in row["prediction"]
                and "all 336 local survive/retire policy pairs commute" in row["prediction"]
                and "ordering fractions 0,1/3,2/3" in row["prediction"]
                and "no replacement-birth precursor law" in row["scope"]
                for row in predictions
            )
            and any(
                row["id"] == "O3"
                and "D39 proves that this mass/status process alone does not define replacement-birth causal geometry" in row["prediction"]
                and "D40 supplies the canonical ambient maximal-event working set" in row["prediction"]
                for row in predictions
            )
        ),
        "canonical_maximal_frontier_is_derived_without_identifying_p_with_q0_or_claiming_backreaction": any(
            row["id"] == "D40"
            and row["status"] == "derived_contract"
            and "K_(n+1)=1+Binomial(K_n,1-p)" in row["prediction"]
            and "376292 disjoint append squares" in row["prediction"]
            and "N/(a log N+b)" in row["prediction"]
            and "structurally inequivalent" in row["prediction"]
            and "neither decoration-sensitive backreaction" in row["scope"]
            for row in predictions
        ) and any(
            row["id"] == "O3"
            and row["status"] == "open"
            and "D40 supplies the canonical ambient maximal-event working set" in row["prediction"]
            and "D41 proves exact symmetric endpoint-kernel diagonal state-to-geometry backreaction" in row["prediction"]
            for row in predictions
        ),
        "symmetric_endpoint_kernel_is_exact_backreaction_without_promoting_the_archive_bridge_or_quantum_coherence": any(
            row["id"] == "D41"
            and row["status"] == "derived_contract"
            and "DGC iff p(a,b)=p(b,a)" in row["prediction"]
            and "160293 masks" in row["prediction"]
            and "asymmetric source-only control fails" in row["prediction"]
            and "not coherent quantum geometry" in row["scope"]
            and "all-causet type functor" in row["scope"]
            for row in predictions
        ) and any(
            row["id"] == "O3"
            and row["status"] == "open"
            and "D41 proves exact symmetric endpoint-kernel diagonal state-to-geometry backreaction" in row["prediction"]
            and "C34 constructs the smallest such linked/peer junction" in row["prediction"]
            and "no intrinsic metric response or Einstein limit follows" in row["prediction"]
            for row in predictions
        ),
        "provenance_tower_realization_is_chart_safe_but_fails_support_closure_without_overturning_D41": any(
            row["id"] == "D42"
            and row["status"] == "derived_finite_support"
            and "7614 anchor-chart comparisons" in row["prediction"]
            and "probability only 109/576" in row["prediction"]
            and "maximum exact DGC defect 4/665" in row["prediction"]
            and "(q_same-q_different)^2/3" in row["prediction"]
            and "support-closure no-go" in row["scope"]
            for row in predictions
        ) and any(
            row["id"] == "O3"
            and row["status"] == "open"
            and "D42 forces geometry-indexed provenance fibers" in row["prediction"]
            and "C34 constructs the smallest such linked/peer junction" in row["prediction"]
            for row in predictions
        ),
        "geometry_fibered_junction_closes_one_decision_without_promoting_overlap_or_continuum": any(
            row["id"] == "C34"
            and row["status"] == "conditional_extension"
            and "F3^3 torsor of 27 fillings and one filling per boundary" in row["prediction"]
            and "retains all 26 nontrivial cycle modes" in row["prediction"]
            and "maximum unitarity residual 2.220e-16" in row["prediction"]
            and "not the full 467/576 three-peer missing mass" in row["scope"]
            and "overlapping-junction associativity" in row["scope"]
            for row in predictions
        ) and any(
            row["id"] == "O3"
            and row["status"] == "open"
            and "C34 constructs the smallest such linked/peer junction" in row["prediction"]
            and "C35--C40 establish its seams" in row["prediction"]
            and "C41 proves all-finite conserved-flow descent" in row["prediction"]
            and "no intrinsic metric response or Einstein limit follows" in row["prediction"]
            for row in predictions
        ),
        "overlapping_junction_composition_requires_exactly_the_derived_seam": any(
            row["id"] == "C35"
            and row["status"] == "conditional_extension"
            and "global cycle dimensions 7,4,4,1" in row["prediction"]
            and "short by a factor three" in row["prediction"]
            and "already-present F3 allocation seam" in row["prediction"]
            and "full F3^2 decoration retains a nine-state two-trit allocation seam" in row["prediction"]
            and "does not prove the three-cell associator or four-cell pentagon" in row["scope"]
            for row in predictions
        ) and any(
            row["id"] == "O3"
            and "C35--C40 establish its seams" in row["prediction"]
            and "C41 proves all-finite conserved-flow descent" in row["prediction"]
            for row in predictions
        ),
        "three_junction_associator_is_strict_without_promoting_the_pentagon": any(
            row["id"] == "C36"
            and row["status"] == "conditional_extension"
            and "common 2187-label scalar boundary" in row["prediction"]
            and "[[2,2],[1,0]] in GL(2,3)" in row["prediction"]
            and "all 19683 allocations" in row["prediction"]
            and "retains all 80 nontrivial modes" in row["prediction"]
            and "not the four-cell pentagon" in row["scope"]
            for row in predictions
        ) and any(
            row["id"] == "O3"
            and "C35--C40 establish its seams" in row["prediction"]
            and "C41 proves all-finite conserved-flow descent" in row["prediction"]
            and "no intrinsic metric response or Einstein limit follows" in row["prediction"]
            for row in predictions
        ),
        "four_junction_incidence_pentagon_closes_without_erasing_phase_scope": any(
            row["id"] == "C37"
            and row["status"] == "conditional_extension"
            and "common 19683-label scalar boundary" in row["prediction"]
            and "all 531441" in row["prediction"]
            and "long and short Stasheff routes agree with zero defect" in row["prediction"]
            and "retains all 728 nontrivial modes" in row["prediction"]
            and "without proving that a separate quantum comparison 3-cocycle is absent or selected" in row["prediction"]
            and "not arbitrary-cover coherence" in row["scope"]
            for row in predictions
        ) and any(
            row["id"] == "O3"
            and "C35--C40 establish its seams" in row["prediction"]
            and "C41 proves all-finite conserved-flow descent" in row["prediction"]
            for row in predictions
        ),
        "all_n_common_interface_functor_closes_without_promoting_general_covers": any(
            row["id"] == "C38"
            and row["status"] == "conditional_extension"
            and "global cycle dimension sum_i beta_i+n-1" in row["prediction"]
            and "T_TU T_ST=T_SU" in row["prediction"]
            and "all 196 trees" in row["prediction"]
            and "all 252 peer/linked branches" in row["prediction"]
            and "does not cover unequal pairwise overlaps" in row["scope"]
            for row in predictions
        ) and any(
            row["id"] == "O3"
            and "C41 proves all-finite conserved-flow descent" in row["prediction"]
            and "CST-derived cover/comparison/amplitude functor" in row["scope"]
            for row in predictions
        ),
        "triangle_nerve_requires_derived_Cech_cycle_without_claiming_general_descent": any(
            row["id"] == "C39"
            and row["status"] == "conditional_extension"
            and "three original reduced-H0 pairwise seams have rank only three" in row["prediction"]
            and "lifted H1(nerve) cycle" in row["prediction"]
            and "all 19683 allocation rows" in row["prediction"]
            and "without a new primitive register" in row["prediction"]
            and "not arbitrary nerves" in row["scope"]
            and "higher Cech degrees" in row["scope"]
            for row in predictions
        ) and any(
            row["id"] == "O3"
            and "C35--C40 establish its seams" in row["prediction"]
            and "C41 proves all-finite conserved-flow descent" in row["prediction"]
            and "CST-derived cover/comparison/amplitude functor" in row["scope"]
            for row in predictions
        ),
        "filled_triangle_Cech_boundary_kills_only_the_nerve_cycle": any(
            row["id"] == "C40"
            and row["status"] == "conditional_extension"
            and "filled triangle nerve with H1=0" in row["prediction"]
            and "adds zero quotient rank" in row["prediction"]
            and "all 729 rows" in row["prediction"]
            and "triple overlap removes exactly the one scalar nerve trit" in row["prediction"]
            and "not arbitrary-cover descent" in row["scope"]
            and "not" in row["scope"]
            and "physical gauge flatness" in row["scope"]
            for row in predictions
        ) and any(
            row["id"] == "O3"
            and "C35--C40 establish its seams" in row["prediction"]
            and "C41 proves all-finite conserved-flow descent" in row["prediction"]
            and "CST-derived cover/comparison/amplitude functor" in row["scope"]
            for row in predictions
        ),
        "general_vertex_overlap_descent_is_closed_without_promoting_shared_edges": any(
            row["id"] == "C41"
            and row["status"] == "conditional_extension"
            and "H1(G;F3)/direct_sum_i H1(U_i;F3)" in row["prediction"]
            and "sum_v(m_v-1)-number_of_cells+1" in row["prediction"]
            and "1167 connected cover patterns" in row["prediction"]
            and "18872 independent local tree/cycle geometry branches" in row["prediction"]
            and "50126 insertion orders" in row["prediction"]
            and "869 controls" in row["prediction"]
            and "shared-edge or higher-chain overlaps" in row["scope"]
            and "remain open" in row["scope"]
            for row in predictions
        ) and any(
            row["id"] == "O3"
            and "C41 proves all-finite conserved-flow descent" in row["prediction"]
            and "C42 closes arbitrary shared-subgraph descent" in row["prediction"]
            and "CST-derived cover/comparison/amplitude functor" in row["scope"]
            for row in predictions
        ),
        "two_cell_shared_edge_mapping_cone_separates_seams_from_local_relations": any(
            row["id"] == "C42"
            and row["status"] == "conditional_extension"
            and "0->H1(I)->H1(U) direct_sum H1(V)->H1(G)->reduced_H0(I)->0" in row["prediction"]
            and "overlap H1 is exactly the relation space" in row["prediction"]
            and "reduced H0(I) is exactly the new seam quotient" in row["prediction"]
            and "1099 labeled overlap graphs" in row["prediction"]
            and "4396 private tree/cycle branches" in row["prediction"]
            and "1094 overlaps containing at least one edge" in row["prediction"]
            and "three-or-more-cell shared-chain descent" in row["scope"]
            and "remains open" in row["scope"]
            for row in predictions
        ) and any(
            row["id"] == "O3"
            and "C42 closes arbitrary shared-subgraph descent" in row["prediction"]
            and "C43 proves all-finite graph-chain descent" in row["prediction"]
            and "CST-derived cover/comparison/amplitude functor" in row["scope"]
            for row in predictions
        ),
        "three_cell_total_complex_closes_graph_kinematics_without_promoting_quantum_dynamics": any(
            row["id"] == "C43"
            and row["status"] == "conditional_extension"
            and "d=partial_cellular+(-1)^q partial_Cech" in row["prediction"]
            and "515 overlap configurations" in row["prediction"]
            and "4120 private-cycle branches" in row["prediction"]
            and "467 configurations" in row["prediction"]
            and "98" in row["prediction"]
            and "no new primitive seam register" in row["prediction"]
            and "this closes chain kinematics" in row["scope"]
            and "not derivation of the cover from CST" in row["scope"]
            for row in predictions
        ) and any(
            row["id"] == "O3"
            and "C43 proves all-finite graph-chain descent" in row["prediction"]
            and "C44 derives the intrinsic maximal-shadow cover's append comparison" in row["prediction"]
            and "CST-derived cover/comparison/amplitude functor" in row["scope"]
            for row in predictions
        ),
        "causal_shadow_append_maps_are_homotopy_natural_and_H1_strict": any(
            row["id"] == "C44"
            and row["status"] == "conditional_extension"
            and "3645 disjoint append squares" in row["prediction"]
            and "4510 distinct shadow complexes" in row["prediction"]
            and "1275 noncommuting raw path pairs" in row["prediction"]
            and "signed Cech prism" in row["prediction"]
            and "H1 map is the literal Hasse-graph inclusion" in row["prediction"]
            and "quantum inner product" in row["scope"]
            and "comparison of inequivalent final causets" in row["scope"]
            for row in predictions
        ) and any(
            row["id"] == "O3"
            and "C44 derives the intrinsic maximal-shadow cover's append comparison" in row["prediction"]
            and "quantum prism lift" in row["scope"]
            for row in predictions
        ),
        "causal_shadow_prism_has_a_strict_positive_Haar_Q_lift_with_priced_phase_scope": any(
            row["id"] == "C45"
            and row["status"] == "conditional_extension"
            and "Q_r|x>=|r(x)>/sqrt(|ker r|)" in row["prediction"]
            and "3645 C44 squares" in row["prediction"]
            and "Hilbert dimension 81" in row["prediction"]
            and "19683 cube-root phase functions" in row["prediction"]
            and "projective append cocycle" in row["prediction"]
            and "bare CST has not selected that branch" in row["prediction"]
            and "selection of the counting-positive branch" in row["scope"]
            for row in predictions
        ) and any(
            row["id"] == "O3"
            and "C45 gives that prism a strict coisometric quantum/instrument lift" in row["prediction"]
            and "counting/state/global-eraser selection" in row["scope"]
            for row in predictions
        ),
        "projective_refoliation_phase_is_globally_observable_but_schedule_superselected": any(
            row["id"] == "C46"
            and row["status"] == "conditional_extension"
            and "<X>=cos(phi)" in row["prediction"]
            and "global X parity and YX parity" in row["prediction"]
            and "zero through five redundant copies" in row["prediction"]
            and "all 14 tests" in row["prediction"]
            and "operationally superselected" in row["prediction"]
            and "quantum-eraser instrument" in row["prediction"]
            and "coherent path preparation" in row["scope"]
            for row in predictions
        ) and any(
            row["id"] == "O3"
            and "C46 proves that such a cocycle is globally X/Y observable" in row["prediction"]
            and "global-eraser selection" in row["scope"]
            for row in predictions
        ),
        "inequivalent_boundaries_are_compared_only_relative_to_a_specified_common_future": any(
            row["id"] == "C47"
            and row["status"] == "conditional_extension"
            and "K_R=Q_r Q_s^*" in row["prediction"]
            and "rank is exactly 3^c" in row["prediction"]
            and "all 8852" in row["prediction"]
            and "every further common append leaves K literally unchanged" in row["prediction"]
            and "no canonical inner product between unrelated final universes is claimed" in row["prediction"]
            and "selection or summation of cospans" in row["scope"]
            for row in predictions
        ) and any(
            row["id"] == "O3"
            and "C47 gives a normalized partial-isometry comparison" in row["prediction"]
            and "an intrinsic selector or sum of boundary spans" in row["scope"]
            for row in predictions
        ),
        "common_refinement_sectors_are_boundary_spans_and_K_is_their_lossy_cohomological_image": any(
            row["id"] == "C48"
            and row["status"] == "conditional_extension"
            and "exactly when their induced endpoint-union boundary spans" in row["prediction"]
            and "17406 refinement legs" in row["prediction"]
            and "all 107 subdirect F3 relations" in row["prediction"]
            and "same trivial K=(1) but no common injective refinement" in row["prediction"]
            and "does not select or sum boundary spans" in row["scope"]
            for row in predictions
        ) and any(
            row["id"] == "O3"
            and "C48 proves that compatible-refinement sectors are exactly endpoint-union boundary-span sectors" in row["prediction"]
            and "an intrinsic selector or sum of boundary spans" in row["scope"]
            for row in predictions
        ),
        "CSG_history_weights_induce_only_selector_conditional_classical_span_measures": any(
            row["id"] == "C49"
            and row["status"] == "conditional_extension"
            and "nu_n(D)=sum_C mu_n(C)" in row["prediction"]
            and "1628 transition cases" in row["prediction"]
            and "total variation 0.360084, 0.292524, 0.176671 and 0.331602" in row["prediction"]
            and "change a complete coherent eraser probability from 1 to 1/4" in row["prediction"]
            and "not a unique endpoint-pair selector" in row["scope"]
            for row in predictions
        ) and any(
            row["id"] == "O3"
            and "C49 proves that CSG gives normalized history weights" in row["prediction"]
            and "an intrinsic selector or sum of boundary spans" in row["scope"]
            and "coherent span phases/eraser" in row["scope"]
            for row in predictions
        ),
        "typed_endpoint_backreaction_repairs_interval_abundance_but_not_midpoint_scaling": any(
            row["id"] == "C50"
            and row["status"] == "conditional_extension"
            and "0.1158 to 0.0564" in row["prediction"]
            and "fails the independent exact-cardinality midpoint-scaling gate" in row["prediction"]
            and "not selection of mu, c or p0(N)" in row["scope"]
            and "not yet manifoldlike multiscale geometry" in row["prediction"]
            for row in predictions
        ) and any(
            row["id"] == "O3"
            and "C50 proves that a biased symmetric endpoint-type kernel" in row["prediction"]
            and "joint multiscale manifoldlike trajectory" in row["scope"]
            for row in predictions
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
        "exact_sum_channel_normal_form_is_general_but_does_not_select_record_alignment": (
            any(
                row["id"] == "D43"
                and row["status"] == "derived_contract"
                and "neither selects an environment Gram kernel" in row["scope"]
                for row in predictions
            )
        ),
        "finite_heat_full_covariant_purity_no_go_is_not_promoted_to_all_causet_RG": (
            any(
                row["id"] == "D44"
                and row["status"] == "derived_finite_support"
                and "not an all-causet RG theorem" in row["scope"]
                and "does not select coherent Haar" in row["scope"]
                for row in predictions
            )
            and any(
                row["id"] == "O1" and row["status"] == "open"
                for row in predictions
            )
        ),
        "full_covariant_cone_closes_pure_finite_heat_loophole_but_not_mixed_channel_choice": (
            sources["full_covariant_pure_output_feasibility"]["pass"]
            and "does not select coherent Haar" in next(
                row["scope"] for row in predictions if row["id"] == "D44"
            )
        ),
        "all_causet_edge_Haar_existence_is_not_promoted_to_state_selection": (
            sources["all_causet_edge_haar_state_process"]["pass"]
            and any(
                row["id"] == "D45"
                and row["status"] == "derived_contract"
                and "does not derive that ray" in row["scope"]
                for row in predictions
            )
            and any(row["id"] == "O1" and row["status"] == "open" for row in predictions)
        ),
        "materialized_read_defect_is_record_backaction_not_conservation_failure": (
            "order-one dephasing" in next(
                row["prediction"] for row in predictions if row["id"] == "O1"
            )
            and "bare partial trace" in next(
                row["scope"] for row in predictions if row["id"] == "D45"
            )
            and "full incidence view" in next(
                row["prediction"] for row in predictions if row["id"] == "D45"
            )
        ),
        "view_aware_restriction_closes_deterministic_views_but_only_one_stochastic_record_is_now_integrated": (
            "stochastic payload instruments" in next(
                row["scope"] for row in predictions if row["id"] == "D45"
            )
            and "overlapping/contextual payload instruments" in next(
                row["prediction"] for row in predictions if row["id"] == "O1"
            )
            and any(row["id"] == "C51" and row["status"] == "conditional_extension" for row in predictions)
        ),
        "rank_one_publication_is_conditional_new_dynamics_not_a_derived_trigger": (
            sources["rank_one_closure_publication_process"]["pass"]
            and any(
                row["id"] == "C51"
                and row["status"] == "conditional_extension"
                and "does not derive its trigger" in row["scope"]
                for row in predictions
            )
        ),
        "publication_process_projectivity_does_not_require_coherence_preserving_partial_trace": (
            "outcome cylinders marginalize exactly" in next(
                row["prediction"] for row in predictions if row["id"] == "C51"
            )
            and "trace distance 8/9" in next(
                row["prediction"] for row in predictions if row["id"] == "C51"
            )
        ),
        "no_final_boundary_claim_is_scoped_to_the_conditional_generative_process": (
            "no final boundary is required" in next(
                row["prediction"] for row in predictions if row["id"] == "O1"
            )
            and "trigger is explicitly a new conditional law" in next(
                row["prediction"] for row in predictions if row["id"] == "O1"
            )
        ),
        "growth_drive_nonselection_is_not_misreported_as_a_selected_law": (
            sources["growth_drive_maxcal_nonselection"]["pass"]
            and any(
                row["id"] == "D46"
                and row["status"] == "derived_contract"
                and "explicitly does not adopt CSG" in row["scope"]
                for row in predictions
            )
            and any(
                row["id"] == "O4"
                and row["status"] == "open"
                and "additional physical principle" in row["prediction"]
                for row in predictions
            )
        ),
        "growth_publication_and_clock_are_kept_distinct": (
            "update existence, event rate, branch selection and publication trigger are distinct" in next(
                row["prediction"] for row in predictions if row["id"] == "D46"
            )
            and "separately from publication and future conditioning" in next(
                row["prediction"] for row in predictions if row["id"] == "O4"
            )
        ),
        "amplitude_lift_nonselection_is_separated_from_record_decoherence": (
            sources["amplitude_fiber_blind_lift"]["pass"]
            and any(
                row["id"] == "D47"
                and row["status"] == "derived_contract"
                and "neither selects nor repairs" in row["prediction"]
                and "preserving every diagonal history weight" in row["prediction"]
                for row in predictions
            )
            and "additional physical principle" in next(
                row["prediction"] for row in predictions if row["id"] == "O4"
            )
        ),
        "future_cap_conditioning_is_not_promoted_to_forward_dynamics": (
            "will-have-been selection requires an added" in next(
                row["prediction"] for row in predictions if row["id"] == "D47"
            )
            and "does not select an amplitude law" in next(
                row["scope"] for row in predictions if row["id"] == "D47"
            )
        ),
        "minimal_non_fibre_blind_geometry_amplitude_is_conditional_not_selected": (
            sources["minimal_holonomy_controlled_geometry_amplitude"]["pass"]
            and any(
                row["id"] == "C52"
                and row["status"] == "conditional_extension"
                and "does not select their two orbit vectors" in row["scope"]
                and "without CSG" in row["scope"]
                for row in predictions
            )
            and "directly normalizing those local orbit weights over every child" in next(
                row["prediction"] for row in predictions if row["id"] == "O4"
            )
        ),
        "vertex_gauge_and_physical_holonomy_translation_are_not_conflated": (
            "not vertex gauge redundancy" in next(
                row["prediction"] for row in predictions if row["id"] == "C52"
            )
        ),
        "global_positive_amplitude_repairs_are_priced_as_harmonic_data": (
            sources["global_holonomy_amplitude_extension"]["pass"]
            and any(
                row["id"] == "D48"
                and row["status"] == "derived_contract"
                and "passes normalization on 857 states" in row["prediction"]
                and "fails 186 of 576 refoliation squares" in row["prediction"]
                and "finite-terminal payoffs" in row["prediction"]
                for row in predictions
            )
        ),
        "finite_cap_Doob_repair_is_not_promoted_to_autonomous_law": (
            "first-step laws vary with cap horizon" in next(
                row["prediction"] for row in predictions if row["id"] == "D48"
            )
            and "do not adopt CSG" in next(
                row["scope"] for row in predictions if row["id"] == "D48"
            )
            and "boundary-state data" in next(
                row["prediction"] for row in predictions if row["id"] == "O4"
            )
        ),
        "newborn_increment_martingale_is_not_misreported_as_geometry_drive": (
            sources["newborn_increment_martingale"]["pass"]
            and any(
                row["id"] == "D49"
                and row["status"] == "derived_contract"
                and "Radon--Nikodym" in row["prediction"]
                and "TV zero" in row["prediction"]
                for row in predictions
            )
            and "closes the simplest newborn-increment martingale route" in next(
                row["prediction"] for row in predictions if row["id"] == "O4"
            )
        ),
        "durable_archive_martingale_freedom_is_kept_distinct_from_compressed_harmonicity": (
            "only constant harmonic functions" in next(
                row["prediction"] for row in predictions if row["id"] == "D49"
            )
            and "archive is essential" in next(
                row["prediction"] for row in predictions if row["id"] == "D49"
            )
            and "does not exclude more general history-dependent martingales" in next(
                row["scope"] for row in predictions if row["id"] == "D49"
            )
        ),
        "decoration_extension_support_is_not_misreported_as_geometry_selection": (
            sources["decoration_extension_fiber"]["pass"]
            and any(
                row["id"] == "D50"
                and row["status"] == "derived_contract"
                and "canonical fiber G^k of cardinality 9^k" in row["prediction"]
                and "normalized Haar assigns the whole fiber conditional mass one" in row["prediction"]
                for row in predictions
            )
            and "D50 closes bare support coupling" in next(
                row["prediction"] for row in predictions if row["id"] == "O4"
            )
        ),
        "raw_fiber_counting_and_supplied_charge_are_priced_as_extra_data": (
            "raw cardinality shifts the diamond control" in next(
                row["prediction"] for row in predictions if row["id"] == "D50"
            )
            and "additional state or measure choices" in next(
                row["prediction"] for row in predictions if row["id"] == "D50"
            )
            and "no CSG law is used" in next(
                row["scope"] for row in predictions if row["id"] == "D50"
            )
        ),
        "backreaction_origin_normal_form_is_exhaustive_but_not_a_selector": (
            sources["backreaction_origin_cycle_capacity"]["pass"]
            and any(
                row["id"] == "D51"
                and row["status"] == "derived_contract"
                and "if and only if every E_D=k_D I" in row["prediction"]
                and "does not select an effect family" in row["scope"]
                for row in predictions
            )
        ),
        "causal_cycle_capacity_is_conditional_and_not_promoted_to_derived_physics": (
            any(
                row["id"] == "C53"
                and row["status"] == "conditional_extension"
                and "neither the existence nor finiteness of the resource nor B is derived" in row["scope"]
                and "selects no update existence" in row["scope"]
                for row in predictions
            )
            and "C53 proves that a finite causal-cycle capacity is a consistent" in next(
                row["prediction"] for row in predictions if row["id"] == "O4"
            )
        ),
        "cycle_capacity_geometry_insufficiency_is_recorded_without_measure_smuggling": (
            sources["cycle_capacity_geometry"]["pass"]
            and any(
                row["id"] == "D52"
                and row["status"] == "derived_contract"
                and "both the n-antichain and n-chain" in row["prediction"]
                and "diagnostic measure choices rather than predictions" in row["prediction"]
                and "does not rule out resources sensitive to the chain-antichain distinction" in row["scope"]
                for row in predictions
            )
            and "D52 further proves" in next(
                row["prediction"] for row in predictions if row["id"] == "O3"
            )
        ),
        "internal_observer_location_and_effect_nonselection_are_kept_distinct": (
            sources["observer_geometry_effect_cone"]["pass"]
            and any(
                row["id"] == "D53"
                and row["status"] == "derived_contract"
                and "20 non-scalar" in row["prediction"]
                and "permit but do not select" in row["prediction"]
                and "publication triggering remains conditional" in row["scope"]
                and "is not adopted" in row["scope"]
                and "causal access to the controller by every newborn is not established" in row["scope"]
                for row in predictions
            )
            and "D53 then proves" in next(
                row["prediction"] for row in predictions if row["id"] == "O4"
            )
        ),
        "overlapping_observer_effect_contraction_is_conditional_and_non_scalar": (
            sources["overlapping_observer_effect_compatibility"]["pass"]
            and any(
                row["id"] == "C54"
                and row["status"] == "conditional_extension"
                and "exactly on the hexagon" in row["prediction"]
                and "maximum surviving sector contrast different from 2/3" in row["falsifier"]
                and "Haar restriction is explicit conditional state/evaluation data" in row["scope"]
                and "full five-orbit multioutcome cone" in row["scope"]
                for row in predictions
            )
        ),
        "multioutcome_overlap_forces_unsharpness_without_selecting_a_law": (
            sources["overlapping_observer_multioutcome_effect"]["pass"]
            and any(
                row["id"] == "C55"
                and row["status"] == "conditional_extension"
                and "exactly 105 vertices" in row["prediction"]
                and "all 20 deterministic non-scalar" in row["prediction"]
                and "Haar remains conditional input" in row["scope"]
                and "no unique cone point" in row["scope"]
                for row in predictions
            )
        ),
        "actual_carrier_CP_refoliation_is_a_nondemolition_nonselector": (
            sources["actual_carrier_observer_CP_refoliation"]["pass"]
            and any(
                row["id"] == "C56"
                and row["status"] == "conditional_extension"
                and "seven S4 orbits" in row["prediction"]
                and "CP refoliation adds no further effect selection" in row["prediction"]
                and "not an autonomous normalized Markov law" in row["scope"]
                and "coherent prepublication instruments" in row["scope"]
                for row in predictions
            )
        ),
        "prepublication_full_core_refoliation_forces_only_a_conditional_center_quotient": (
            sources["prepublication_coherent_actual_core"]["pass"]
            and any(
                row["id"] == "C57"
                and row["status"] == "conditional_extension"
                and "commutant M2+M3+C+C of dimension fifteen" in row["prediction"]
                and "fails strict refoliation for every lambda>0" in row["prediction"]
                and "maximum sector TV (197/486)lambda" in row["prediction"]
                and "multiplicity-basis blindness is not a derived CST axiom" in row["scope"]
                and "collective multi-birth instrument" in row["scope"]
                for row in predictions
            )
        ),
        "full_internal_covariance_rejects_the_C57_tensor_carrier_as_intrinsic": (
            sources["full_core_coherent_GL2_covariance"]["pass"]
            and any(
                row["id"] == "D54"
                and row["status"] == "derived_contract"
                and "other 46 fail" in row["prediction"]
                and "not intrinsic full-F3^2 objects" in row["prediction"]
                and "not a no-go for coherent full-core carriers" in row["scope"]
                and "regular 729-character representation" in row["scope"]
                for row in predictions
            )
        ),
        "minimum_joint_covariant_carrier_and_continuity_cost_are_separated": (
            sources["minimal_joint_covariant_coherent_carrier"]["pass"]
            and any(
                row["id"] == "D55"
                and row["status"] == "derived_contract"
                and "unique 24-character rank-one orbit is the exact minimum" in row["prediction"]
                and "five-dimensional center" in row["prediction"]
                and "exact dimension 241" in row["prediction"]
                and "adopts neither" in row["scope"]
                for row in predictions
            )
        ),
        "minimum_carrier_phase_frame_is_conditional_informative_and_refoliating": (
            sources["minimal_joint_covariant_coherent_carrier"]["pass"]
            and any(
                row["id"] == "C58"
                and row["status"] == "conditional_extension"
                and "strict independent-branch refoliation is automatic" in row["prediction"]
                and "maximum TV 64/81" in row["prediction"]
                and "classical postprocessing" in row["scope"]
                and "24- and 241-state continuity branches" in row["scope"]
                for row in predictions
            )
        ),
        "intrinsic_carrier_section_obstruction_is_derived_without_denying_operational_descent": (
            sources["intrinsic_carrier_theta_descent"]["pass"]
            and any(
                row["id"] == "D56"
                and row["status"] == "derived_contract"
                and "none is causal-S3 equivariant" in row["prediction"]
                and "maximum overlap only 3/4" in row["prediction"]
                and "does not rule out arbitrary quantum compressions" in row["scope"]
                for row in predictions
            )
        ),
        "intrinsic_carrier_Haar_descent_recovers_local_M3_without_promoting_C58": (
            sources["intrinsic_carrier_theta_descent"]["pass"]
            and any(
                row["id"] == "C59"
                and row["status"] == "conditional_extension"
                and "direct-sum_(u nonzero) M3 of dimension 72" in row["prediction"]
                and "four M6 sectors" in row["prediction"]
                and "conditional on C58" in row["scope"]
                and "does not select the phase fiducial" in row["scope"]
                for row in predictions
            )
        ),
        "rankwise_minimality_failure_and_support_natural_120_minimum_are_separated": (
            sources["k25_intrinsic_carrier_tower"]["pass"]
            and any(
                row["id"] == "D57"
                and row["status"] == "derived_contract"
                and "absolute projective minimum is 40" in row["prediction"]
                and "unique minimum support-natural carrier of dimension 120" in row["prediction"]
                and "retains the mathematically valid 40-state carrier" in row["scope"]
                and "does not prove" in row["scope"]
                for row in predictions
            )
        ),
        "five_branch_phase_tower_is_conditional_and_provenance_retaining": (
            sources["k25_intrinsic_carrier_tower"]["pass"]
            and any(
                row["id"] == "C60"
                and row["status"] == "conditional_extension"
                and "maximum exact sector TV 502/729" in row["prediction"]
                and "all twenty" in row["prediction"]
                and "durable parent provenance" in row["prediction"]
                and "uniform fiducial remains unselected" in row["scope"]
                and "no arbitrary-rank tower" in row["scope"]
                for row in predictions
            )
        ),
        "all_rank_four_support_formula_is_derived_without_absolute_minimality_overclaim": (
            sources["k26_four_support_carrier"]["pass"]
            and any(
                row["id"] == "D58"
                and row["status"] == "derived_contract"
                and "dimension 24 binom(n,4)" in row["prediction"]
                and "C(R) intersect C(S)=C(R intersect S)" in row["prediction"]
                and "one 360-state joint orbit" in row["prediction"]
                and "does not claim absolute projective minimality" in row["scope"]
                and "corrects unique parent-face provenance" in row["scope"]
                for row in predictions
            )
        ),
        "rank_six_phase_obstruction_is_derived_without_repair_smuggling": (
            sources["k26_four_support_carrier"]["pass"]
            and any(
                row["id"] == "D59"
                and row["status"] == "derived_contract"
                and "C^13 direct-sum M2 direct-sum M2" in row["prediction"]
                and "span dimension 13" in row["prediction"]
                and "generate the full 21-dimensional commutant" in row["prediction"]
                and "does not satisfy strict independent-branch refoliation" in row["prediction"]
                and "no center quotient" in row["scope"]
                for row in predictions
            )
        ),
        "unordered_parent_context_is_derived_without_a_pointer": (
            sources["k26_overlap_context_refoliation"]["pass"]
            and any(
                row["id"] == "D60"
                and row["status"] == "derived_contract"
                and "zero S6-equivariant single-parent selectors" in row["prediction"]
                and "unordered parent pair/minimal support" in row["scope"]
                and "does not publish" in row["scope"]
                for row in predictions
            )
        ),
        "inter_support_phase_obstruction_is_not_mistaken_for_a_normalized_channel": (
            sources["k26_overlap_context_refoliation"]["pass"]
            and any(
                row["id"] == "D61"
                and row["status"] == "derived_contract"
                and "generated algebra dimension five" in row["prediction"]
                and "completeness weight only 0.791643" in row["prediction"]
                and "real support-changing channel branch" in row["prediction"]
                and "does not promote support dephasing" in row["scope"]
                for row in predictions
            )
        ),
        "context_first_phase_repair_is_conditional_not_adopted": (
            sources["k26_overlap_context_refoliation"]["pass"]
            and any(
                row["id"] == "C61"
                and row["status"] == "conditional_extension"
                and "normalized 105-outcome instrument" in row["prediction"]
                and "dimension 75" in row["prediction"]
                and "zero covariance failures" in row["prediction"]
                and "not an adopted measurement law" in row["scope"]
                for row in predictions
            )
        ),
        "context_first_tower_is_natural_but_inequivalent_to_C60": (
            sources["context_first_phase_tower"]["pass"]
            and any(
                row["id"] == "D62"
                and row["status"] == "derived_contract"
                and "all thirty" in row["prediction"]
                and "intersect in only two dimensions" in row["prediction"]
                and "neither instrument is a classical postprocessing" in row["prediction"]
                and "does not select that family over C60" in row["scope"]
                for row in predictions
            )
        ),
        "all_rank_context_first_family_remains_conditional": (
            sources["context_first_phase_tower"]["pass"]
            and any(
                row["id"] == "C62"
                and row["status"] == "conditional_extension"
                and "rank-five member of 35 outcomes" in row["prediction"]
                and "rank-six member C61 of 105 outcomes" in row["prediction"]
                and "not a selected measurement or growth law" in row["scope"]
                for row in predictions
            )
        ),
        "observer_event_purity_and_geometry_nonresponse_are_derived": (
            sources["occasional_observer_event"]["pass"]
            and any(
                row["id"] == "D63"
                and row["status"] == "derived_contract"
                and "pure Stinespring completion" in row["prediction"]
                and "product_k(1-p_k)" in row["prediction"]
                and "support-diagonal record-blind geometry effect" in row["prediction"]
                and "does not select p" in row["scope"]
                for row in predictions
            )
        ),
        "occasional_observer_hazard_is_conditional_and_feedback_priced": (
            sources["occasional_observer_event"]["pass"]
            and any(
                row["id"] == "C63"
                and row["status"] == "conditional_extension"
                and "remaining coherence (1-p)^N" in row["prediction"]
                and "record-conditioned append feedback" in row["prediction"]
                and "no hazard, eligibility predicate, feedback kernel" in row["scope"]
                for row in predictions
            )
        ),
        "serial_record_feedback_is_future_directed_without_excluding_joint_birth_reads": (
            sources["occasional_observer_future_append"]["pass"]
            and any(
                row["id"] == "D64"
                and row["status"] == "derived_contract"
                and "serial publication-then-feedback mechanism" in row["prediction"]
                and "same-update joint completed-region birth/read instrument" in row["prediction"]
                and "diagonal geometry effects are exactly observation blind" in row["prediction"]
                and "stronger unearned rule" in row["scope"]
                for row in predictions
            )
        ),
        "observer_future_geometry_responses_exist_but_are_not_selected": (
            sources["occasional_observer_future_append"]["pass"]
            and any(
                row["id"] == "C64"
                and row["status"] == "conditional_extension"
                and "-0.377123617 and +0.2" in row["prediction"]
                and "opposite signs forbid" in row["scope"]
                and "no parameter, mechanism, all-causet extension" in row["scope"]
                for row in predictions
            )
        ),
        "universal_two_observer_classical_induction_scalarizes": (
            sources["two_observer_geometry_induction"]["pass"]
            and any(
                row["id"] == "D65"
                and row["status"] == "derived_contract"
                and "centered conditional-expectation eigenvalue -1/5" in row["prediction"]
                and "universal two-sided projective classical induction is geometry blind" in row["prediction"]
                and "does not apply when projectivity is defined relative to a chosen Omega" in row["scope"]
                for row in predictions
            )
        ),
        "Omega_relative_geometry_induction_is_martingale_not_drive": (
            sources["two_observer_geometry_induction"]["pass"]
            and any(
                row["id"] == "C65"
                and row["status"] == "conditional_extension"
                and "beta_2=(5/4)beta_1" in row["prediction"]
                and "unread geometry probability exactly 1/2" in row["prediction"]
                and "not an unconditional geometry drive or selected induction" in row["scope"]
                for row in predictions
            )
        ),
        "affine_active_drift_interval_and_event_count_obstruction_are_derived": (
            sources["two_observer_geometry_drift"]["pass"]
            and any(
                row["id"] == "D66"
                and row["status"] == "derived_contract"
                and "-1/24<=delta<=7/48" in row["prediction"]
                and "double charges two copies of the same durable fact" in row["prediction"]
                and "proves neither that records source geometry" in row["scope"]
                for row in predictions
            )
        ),
        "accessible_record_algebra_drift_is_conditional_not_gravity": (
            sources["two_observer_geometry_drift"]["pass"]
            and any(
                row["id"] == "C66"
                and row["status"] == "conditional_extension"
                and "full distinct publication raises Pr(y<g) from 1/2 to 2/3" in row["prediction"]
                and "full duplicate publication raises it only to 7/12" in row["prediction"]
                and "not an adopted gravitational law" in row["scope"]
                for row in predictions
            )
        ),
        "three_observer_atom_census_corrects_generator_language_without_breaking_composition": (
            sources["three_observer_record_valuation"]["pass"]
            and any(
                row["id"] == "D67"
                and row["status"] == "derived_contract"
                and "exactly seven joint atoms" in row["prediction"]
                and "separate as log2(7) and 3" in row["prediction"]
                and "withdraws its identification with integer generator count" in row["scope"]
                for row in predictions
            )
        ),
        "higher_context_record_valuation_remains_a_conditional_family": (
            sources["three_observer_record_valuation"]["pass"]
            and any(
                row["id"] == "C67"
                and row["status"] == "conditional_extension"
                and "p0+p1+p2-(3-log2(7))p0p1p2" in row["prediction"]
                and "every symmetric triple value in [2,3]" in row["prediction"]
                and "not a selected induction or gravitational law" in row["scope"]
                for row in predictions
            )
        ),
        "Bell_and_refoliation_locality_do_not_imply_extensive_geometry_drive": (
            sources["disjoint_record_capacity_additivity"]["pass"]
            and any(
                row["id"] == "D68"
                and row["status"] == "derived_contract"
                and "positive exactly for gamma in [-2/3,1/3]" in row["prediction"]
                and "additive common-future drift is not implied" in row["prediction"]
                and "does not claim that the established immutable archive fails to factor" in row["scope"]
                for row in predictions
            )
        ),
        "Hartley_uniqueness_requires_explicit_tensor_extensivity_and_no_synergy": (
            sources["disjoint_record_capacity_additivity"]["pass"]
            and any(
                row["id"] == "C68"
                and row["status"] == "conditional_extension"
                and "v(C^n)=log2(n) uniquely" in row["prediction"]
                and "R(3)+R(5)=5 while R(15)=4" in row["prediction"]
                and "not a consequence of Bell locality" in row["scope"]
                for row in predictions
            )
        ),
        "intrinsic_event_roles_form_a_vector_ledger_not_a_selected_geometry_law": (
            sources["intrinsic_typed_event_capacity"]["pass"]
            and any(
                row["id"] == "D69"
                and row["status"] == "derived_contract"
                and "five distinct linearly independent" in row["prediction"]
                and "closure-copy is the composite signature (1,1,1,0,1)" in row["prediction"]
                and "map from the derived type vector to geometry is not selected" in row["prediction"]
                and "no geometry coupling" in row["scope"]
                for row in predictions
            )
        ),
        "signed_capacity_potential_geometry_response_is_kept_conditional": (
            sources["intrinsic_typed_event_capacity"]["pass"]
            and any(
                row["id"] == "C69"
                and row["status"] == "conditional_extension"
                and "-delta log2(3)" in row["prediction"]
                and "+delta log2(9)" in row["prediction"]
                and "conditional constitutive law" in row["scope"]
                for row in predictions
            )
        ),
        "typed_growth_roles_are_stratified_before_normalization": (
            sources["stratified_typed_growth"]["pass"]
            and any(
                row["id"] == "D70"
                and row["status"] == "derived_contract"
                and "flattening either register overcounts its cylinder by nine" in row["prediction"]
                and "global one-move softmax histories differ by Z_A/Z_B" in row["prediction"]
                and "does not derive the active-front proposal domain" in row["scope"]
                for row in predictions
            )
        ),
        "finite_typed_growth_process_is_existence_not_selection": (
            sources["stratified_typed_growth"]["pass"]
            and any(
                row["id"] == "C70"
                and row["status"] == "conditional_extension"
                and "separately normalized conditional fibers" in row["prediction"]
                and "a symmetric external schedule" in row["prediction"]
                and "not a selection theorem" in row["scope"]
                for row in predictions
            )
        ),
        "uniform_Haar_state_is_a_conditional_not_derived_prediction": any(
            row["id"] == "C1" and row["status"] == "conditional_extension" for row in predictions
        ),
        "ambient_cycle_response_is_not_mistaken_for_a_causally_local_read": (
            sources["overlap_capacity_locality"]["pass"]
            and any(row["id"] == "D71"
                    and row["status"] == "derived_contract"
                    and "forces every f(k)=f(0)" in row["prediction"]
                    and "not a no-go for general local quantum effects" in row["scope"]
                    for row in predictions)
        ),
        "overlap_audit_does_not_reopen_old_capacity_or_clock_repairs": (
            sources["overlap_capacity_locality"]["pass"]
            and any(row["id"] == "D71" and "already C53" in row["scope"]
                    and "no replacement dynamics or C71 law is adopted" in row["scope"]
                    for row in predictions)
            and any(row["id"] == "C70" and "no overlapping-front or arbitrary-causet extension is certified" in row["scope"]
                    for row in predictions)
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
            "state_sensitive_diagonal_backreaction": "present both in the bounded active-front extension and as an exact all-depth abstract marked-CSG symmetric endpoint-kernel family; C50 shows that the latter changes unmarked causal geometry and can repair large-N interval abundances for a declared biased state/contrast, while its realization from the actual conserved archive remains open",
            "internally_selected_scaling_locus": "the compatibility-cone closure endpoint has inverse-epsilon active-mass divergence and a K-epsilon mean-field condensation crossover; the canonical maximal-event frontier scales as N/log(N) on the tuned transitive-percolation trajectory; C50 adds a held-out interval-abundance improvement through N=4096 but its independent midpoint-scaling failure leaves a joint manifoldlike continuum trajectory open",
            "canonical_causal_working_set": "present: the maximal events of ambient transitive-percolation CST obey an exact variable-width retirement law with finite fixed-p mean and subextensive tuned-continuum growth",
            "endpoint_geometry_bridge": "finite graph-chain descent is closed; the intrinsic maximal-shadow cover has a CST-derived append/refoliation homotopy functor and a strict positive-Haar coisometry/instrument lift. Optional projective phases are exactly superselected by the frozen durable schedule algebra and globally observable only after a new full-record quantum-eraser bridge. A specified common-future cospan canonically compares inequivalent boundaries by a future-stable partial isometry. Compatible-refinement sectors are exactly endpoint-union boundary spans; K faithfully records their subdirect cohomology relation but forgets cycle-blind causal overlap data. CSG gives normalized history weights and a classical span measure only after a covariant endpoint-pair selector is supplied; covariance does not select it, and coherent span phases/erasure remain extra data. An intrinsic selector, comparison of unrelated endpoints, selection of the positive branch or eraser, and Gauss/counting/type/kernel/state data remain open",
            "completed_boundary_interference_between_distinct_internal_geometries": "present on certified supports for tau>0",
            "interference_between_inequivalent_final_boundary_conditions": "derived conditionally for boundaries embedded in a specified common-future cospan and invariant within its boundary-span refinement sector; CSG supplies only selector-conditional classical sector weights, while unrelated endpoints, intrinsic query selection and coherent cross-span phases/erasure remain unselected",
            "overlapping_observer_law": "an internal observer is operationally a causally supported carrier with a durable orthogonal record and the algebra readable in its causal future, not an external agent or singled-out event. An exact positive all-n frame-POVM tower, provenance Stinespring lift, and conditional nonfactorizing archive module action are certified; Q_shadow gives intrinsic finite-causet contexts but is not decoration-faithful; the matched-pair Q_stack derives one common conserved qutrit but leaves its positive filling weight as state data. D53 classifies the completed-diamond public-holonomy observer cone and proves non-scalar geometry effects are globally admissible but unselected. Conditional on canonical Haar restriction, C54 contracts each binary overlap square to a hexagon, and C55 closes the complete five-outcome version: every sharp non-scalar D53 extreme is forbidden, while an eight-dimensional body with 100 intrinsically unsharp non-scalar vertices survives. C56 corrects both the actual seven-orbit K(2,4) append carrier and its 729-state G=F3^2 record; the full-core compatible body has 294 non-scalar vertices and maximum TV 8/9, while canonical strongly nondemolition diagonal CP refoliation is automatic on every local two-birth square, adds no selection, and fails for an identical-effect record-disturbing completion. C57 tests a frame-relative coherent tensor candidate; D54 rejects it as intrinsic because only 2 of 48 internal GL(2,3) charts preserve its characters. D55 replaces that premise with an exact 24-character joint-covariant intrinsic minimum whose invariant algebra is Abelian with five sectors, while preserving the old tensor frame instead costs 241 states. C58 supplies a conditional normalized phase read on the 24-carrier with sector TV 64/81 and automatic refoliation. D56 proves that no causal-equivariant section to a theta exists and that the old global M4 simplex is absent; C59 nevertheless proves that section-free Haar descent recovers eight covariant old-M3 sectors per theta and sews the complete theta cover into four projective-axis M6 sectors. D57 then proves that independent rankwise minimality fails at five branches: the 40-state minimum has no support-local four-face sector, whereas the unique minimum support-natural carrier has 120 states and is five disjoint S5-covariant copies of D55. C60 gives its eleven-sector Abelian phase read and exact C58/C59 descent on all twenty three-level chains. D58 derives the arbitrary-rank correction: the atoms are minimal four-branch supports, with dimension 24 binom(n,4) and overlapping rather than independent parent faces. D59 then finds the first honest coherence obstruction at n=6: two multiplicity qubits make the commutant non-Abelian and the uniform phase read generates it, so C58/C60 strict refoliation does not extend unchanged. D60 proves that the intrinsic context is an unordered parent pair and forbids a covariant parent pointer. D61 locates the obstruction in coherent inter-support recoupling and shows that compressing old roots loses 0.208357 channel weight. C61 supplies a valid covariant refoliating support-first instrument, but only conditionally on publishing that context. D63 allows observer-events to occur with a covariant hazard while preserving global purity, and D64 proves that causal support containment delays any full-support geometry response to a descendant. C64 realizes both coherent and relational record-mediated future responses on an actual append square, but their opposite signs show that observer frequency is not itself a geometry law. Publication triggering, autonomous all-causet normalization, response selection, and state selection remain open",
            "exact_sum_coarse_graining_and_state_selection": "D43 classifies every finite deterministic exact-sum CPTP channel by its environment-record Gram matrix, fixes the classical-convolution output diagonal, and makes pure coarse output equivalent to cross-fiber record collinearity. D44 closes the full translation-covariant F3^2 finite-heat loophole: no allowed kernel has a pure output, with purity at most 0.922460661278, while coherent Haar is an exceptional permitted ray because all eight nontrivial relative Fourier sectors vanish. This proves an obstruction to deriving Haar from finite heat by this coarse-graining cell, not an all-causet RG no-go or a selection of the cosmological state.",
            "all_causet_cosmological_state": "D45 constructs a projective coherent state on the immutable Hasse-edge archive of every finite causet after the trivial Haar character ray is supplied, proves exact automorphism/refoliation covariance and compatibility t=1/3 with 0<q0<1, and extends it to every deterministic incidence/holonomy/seam view through a composable view-aware restriction channel. Bare partial trace after forgetting a recomputed orthogonal incidence view fails by the exact trace distance 1-9^(-rank B_+), identifying ordinary record backaction rather than a conservation defect. Haar-ray selection, stochastic payload instruments, completed-boundary outcomes and durable measurement-record composition remain open.",
            "first_stochastic_all_causet_process_layer": "C51 conditionally integrates the unique sharp faithful rank-one closure-copy instrument with D45. Its nine holonomy branches normalize and marginalize to prior CSG cylinders, disjoint spectators are fixed, edge-disjoint closures commute, and do-reset differs from conditioning by TV 8/9. Unread publication dephases rather than satisfying coherence-preserving partial trace; D45 recovery is a counterfactual joint uncompute that erases the fact. The displayed generative process needs no terminal cap, but the publication trigger is new law data and overlapping/contextual stochastic composition remains open.",
            "growth_drive_and_measure_selection": "D46 proves a clean nonselection theorem without adopting CSG: hard-constraint MaxCal returns its reference; fixed-horizon uniformity is covariant but not projective; local-uniform appends are projective but not covariant; and inequivalent covariant/projective comparison laws exist. The stationary identity channel also shows that current quantum kinematics do not force an append, while a branch kernel leaves holding rates free. D47 upgrades the result to scalar and operator-valued amplitudes: the strict D45 tensor lift preserves every base normalization/refoliation equation and every defect, so it selects no amplitude functor; retained publication acts instead as a positive record-Gram multiplier on history off-diagonals, and path-sensitive future selection requires a chosen boundary effect. C52 then proves that non-fibre-blind backreaction is locally admissible without CSG: two GL(2,3) holonomy-orbit amplitude vectors can control two nonisomorphic appends while passing gauge, spectator and refoliation gates. D48 shows why that is not yet a global law: direct all-child normalization preserves tested spectator odds but breaks refoliation, while positive path-consistent repairs are Doob transforms by harmonic endpoint data; finite caps are horizon dependent and the minimal autonomous inherited-holonomy exponential is fibre blind. D49 closes the simplest intrinsic-martingale escape: compressed Haar holonomy admits only constants, and nonconstant retained-archive martingales are unselected alternative-law likelihood ratios that leave geometry marginals unchanged under branchwise normalization. D50 closes bare decoration-support selection: every legal maximal append has a nonempty 9^k archive fiber with unit normalized-Haar mass; raw multiplicity, target charge, nonzero flux, or resource bounds are extra measure/state/law inputs. D51 classifies every diagonal finite-instrument response by geometry effects E_D and proves scalar effects are exactly state blind. C53 supplies a clean access-model witness, but D52 proves that it retains chain and antichain extremes and fails as a standalone geometry selector. D53 proves instead that the established public-holonomy observer algebra has an eight-dimensional all-child effect cone with 20 non-scalar extreme points and admits globally consistent sector-controlled backreaction; neither observers nor present symmetry/locality contracts select a cone point or pair of base laws. C54 and C55 prove that overlap removes every sharp non-scalar response but leaves a full-dimensional unsharp family. C56 shows that post-publication diagonal CP/refoliation composition cannot narrow it further. C57's frame-relative coherent contraction is not intrinsic by D54; D55 derives the corrected 24-character minimum and C58 shows its invariant phase read refoliates automatically but still does not select geometry. D56/C59 resolve operational local continuity, and D57/C60 show that the next rank requires a 120-state support-induced carrier rather than the 40-state absolute minimum. D58 generalizes the support capacity exactly as 24 binom(n,4), but D59 proves that the phase read's refoliation success ends at n=5. D60/D61 identify the obstruction as support-changing overlap recoupling, not two classical parent bits; C61 restores refoliation only by a new support-first publication instrument. Update existence, event rate, amplitude law, publication, the treatment of multiplicity context, geometry response and boundary conditioning remain distinct; the still-free geometry kernel remains open.",
            "all_causet_quantum_growth_functor": "open",
            "continuum_gravity": "open",
            "accurate_label": "decorated quantum-causal process toy model with finite completed-region quantum geometry and semiclassical backreaction",
        },
        "tests": tests,
        "all_tests_pass": all(tests.values()),
    }
    # Narrow D64 after the locality audit: the derived statement concerns
    # serial use of a durable record, not all joint region-supported reads.
    payload["program_status"]["overlapping_observer_law"] = payload["program_status"]["overlapping_observer_law"].replace(
        "D64 proves that causal support containment delays any full-support geometry response to a descendant",
        "D64 proves that serial durable-record feedback is confined to the publisher's future while same-update joint birth/read instruments remain a distinct allowed mechanism",
    )
    payload["program_status"]["overlapping_observer_law"] += (
        " D65 then proves the two-observer induction trilemma: universal "
        "state-independent two-sided projectivity scalarizes classical geometry "
        "response; a nontrivial uniform-Omega martingale response requires the "
        "exact 5/4 overlap renormalization but leaves every unread hazard-averaged "
        "geometry marginal fixed; unconditional drive therefore belongs to active "
        "publication or coherent joint dynamics, not informational refinement alone."
    )
    payload["program_status"]["overlapping_observer_law"] += (
        " D66 classifies the smallest affine active escape: positivity allows "
        "-1/24<=delta<=7/48, but drive per publication event fails durable-fact "
        "idempotence by double charging duplicate copies. C66 conditionally "
        "replaces event count by the rank of the accessible commutative record "
        "algebra; this changes the unread geometry marginal and passes the finite "
        "order, S6, locality, purity and duplication gates, while the coupling, "
        "delta, its sign and higher-context composition remain unselected."
    )
    payload["program_status"]["overlapping_observer_law"] += (
        " D67 closes the first three-context composition gate and corrects "
        "the interpretation: the accessible algebra has atom counts 1,2,4,7, "
        "so literal C66 log-atom rank is Hartley capacity log2(7), not the "
        "integer binary-generator count 3. Both are flat duplicate-idempotent "
        "endpoint coboundaries and agree on every lower face; indeed every "
        "symmetric triple value in [2,3] composes. Higher-context valuation "
        "choice is therefore new C67 law data rather than a derived consequence."
    )
    payload["program_status"]["overlapping_observer_law"] += (
        " D68 then proves that Bell/spectator locality and refoliation force "
        "neither full Cartesian record support nor additive common-future "
        "response: a finite gamma interaction survives every local restriction, "
        "both causal orders, swap covariance, positivity and pure completion. "
        "C68 uniquely selects Hartley log dimension only after adding full-product "
        "support, algebra-isomorphism invariance, normalization, monotonicity and "
        "tensor additivity; additive geometry further requires the independent "
        "no-synergy axiom gamma=0. None of those extra premises is yet derived."
    )
    payload["program_status"]["overlapping_observer_law"] += (
        " D69 answers the typed-event question: transport, closure, publication, "
        "seam completion and common-future join form five independent intrinsic "
        "causal/read/write/homology directions, with closure-copy a composite. "
        "The F3^2 ledger fixes hidden-cycle, public-access and seam capacities "
        "and exact signed interaction indices, but multiple positive coupling "
        "covectors—including zero immediate response in the certified C51/C35 "
        "processes—survive. C69 conditionally maps Hartley-Mobius increments to "
        "geometry with one delta; the algebra fixes relative signs and ratios, "
        "not that constitutive coupling or its scale."
    )
    payload["program_status"]["overlapping_observer_law"] += (
        " D70 then prevents those coordinates from being mistaken for one flat "
        "species menu. Causal geometry proposals normalize at level zero; "
        "publication outcomes and Mayer-Vietoris seam values are conditional "
        "nine-state fibers whose sums must preserve an already selected cylinder. "
        "Flat counting produces an order-one fake closure force. A chosen positive "
        "response gives a valid local transport/closure kernel, but global one-move "
        "softmax fails unequal-partition refoliation squares. C70 repairs the finite "
        "cell with conditional fibers and a separate symmetric scheduler, while "
        "leaving proposal domain, response, trigger and scheduler as named law data."
    )

    payload["program_status"]["overlapping_observer_law"] += (
        " D71 blocks the proposed scalar overlapping-front extension: ambient "
        "cycle increments can read outside-precursor connectivity, and positive "
        "rank-only weights are precursor-Bell local only when constant. The "
        "precursor-local alternative is already C53, with D52's insufficiency "
        "and D48's normalization problem intact. Literal nonempty current-maxima "
        "eligibility cannot generate the fixed V cell from a singleton seed; "
        "clock rescaling cannot repair jump-law covariance. C70 remains a "
        "fixed-cell example, not an overlapping-front growth law. No replacement "
        "law is adopted and the scalar-capacity/clock scan is paused."
    )

    payload["program_status"]["geometry_effect_assembly_audit"] = (
        "geometry_effect_assembly_audit.md separates formal normalized existence "
        "from causal/current-parent assembly and law selection. D53 supplies a "
        "central-sector family, not an every-newborn local controller; its Bell "
        "checks are sector-conditioned. C56 supplies a remembered-base two-slot "
        "instrument, not a rule for its changed-parent menu. C64 supplies a "
        "prescribed causal experiment with located observer record, but "
        "c64_successor_interface_audit.md finds anchor transport and the "
        "successor question/context update unspecified; blind descendant "
        "reuse fails even though same-context sibling reuse composes. Their different "
        "carriers and context updates have not been identified by a common "
        "instrument family. Zero-weight appends and retained context remain "
        "allowed if explicitly specified. No new law or theorem ID is added."
    )

    payload["program_status"]["experimental_single_question_completion"] = (
        "c64_pending_context_process_specification.md supplies an experimental "
        "pointed single-question completion: one prepared arm, one live-memory "
        "owner, retry while pending and identity transport after joining. Its "
        "successor maps are complete and cylinder normalization telescopes at "
        "arbitrary depth; the executable checks actual trees through depth four. "
        "These context/eligibility choices are supplied, not selected. No general "
        "local scheduler, generated inventory of questions, autonomous all-causet "
        "law or memory-splitting rule is established. The protocol is not adopted "
        "and adds no prediction ID or source-certificate count."
    )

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

### The closure endpoint has a mass-condensation crossover

The generic equality face is not critical: its one zero-retirement charge
pair fuses to zero and destroys itself.  Its closure endpoint is different.
Writing `s=sqrt(q0)=1-epsilon` and `t=s/(2+s)`, the total retirement activity
obeys

```text
rho_bar=(4/3)epsilon+O(epsilon^2).
```

The exact constant-hazard moment equations give

```text
rho=z/K  =>  E[Q]/E[M^2] -> 1/(1+z),
```

so the charge-resolved prediction is the parameter-free curve
`1/(1+4K epsilon/3)`.  A 57-run scan through `K=128`, with every charge and
mass correlation retained, finds activity/epsilon `1.325204`, mean-mass
exponent `-0.931083` against `-1`, and maximum curve residual `0.034379`.
The endpoint is therefore a genuine mean-field condensation crossover of the
bounded-front model.

This is not yet a spacetime continuum.  It says that one or a few active
causal blocks can carry macroscopic mass when `K epsilon` is small; that may
obstruct rather than create extended geometry.  The next continuum gate must
measure an intrinsic geometric distance or causal-interval observable on
these mass partitions.  See
`support_law_state_endpoint_mass_scaling_gate_result.md`.

### Why the endpoint does not yet have a dimension

The required geometry audit stops a hidden assumption before simulation.
The retirement transaction fixes the number and mass of replacement
singletons but never fixes their causal precursor down-sets.  Over two opaque
singleton parents, one birth has three parent-exchange precursor orbits and
two exchangeable births have seven.  Even requiring one genuine common-future
cap leaves three retirement orbits.  All 336 local branch combinations pass
disjoint refoliation, so DGC does not choose among them; meanwhile the same
mass update already realizes ordering fractions `0`, `1/3`, and `2/3`.

If an ambient causet is retained, block union has the unique induced order and
old cross-relations cannot be added later.  The missing law is the precursor
of each new replacement event.  The preferred architectural bridge is
therefore an ambient decorated-CSG birth law with retirement acting only on
eligibility/backreaction.  The project has not yet constructed that coupled
kernel.  See
`support_retirement_geometry_precursor_nonselection_gate_result.md`.

### Canonical ambient frontier

The first half of that bridge is already present in ordinary CST.  In
transitive percolation the intrinsic active set is the maximal-event frontier.
If its width is `K_n`, then exactly

```text
K_(n+1)=1+Binomial(K_n,1-p).
```

At fixed `p` its limiting mean and variance are `1/p` and
`(1-p)/[p(2-p)]`; one old maximal event retires per append on average, while
the event and all of its records remain in the immutable archive.  The finite
census checks 12,131 direct-selection transitions, all 4,824 naturally
labelled six-event causets, and 376,292 disjoint append squares.  Complete
path weights depend only on Hasse-link and incomparable-pair counts, so DGC
is exact.

On the independently tuned trajectory `p(N)~(a log N+b)/N`, this theorem
predicts `E[K_N]~N/(a log N+b)`: the working frontier diverges but becomes a
vanishing fraction of history.  This removes the need for artificial filler
births in the fundamental geometry.  It does not identify `p` with the old
fixed-width survival scale `q0`, and it does not yet make growth weights
decoration- or state-sensitive.  That Bell-causal, DGC-preserving
backreaction classification is now the missing bridge.  See
`support_canonical_maximal_frontier_csg_retirement_gate_result.md`.

### Symmetric endpoint-kernel backreaction

The first exact ambient backreaction family is now available on abstract
marked causets.  Give each event a durable type `a`; sample newborn type `b`
from a diagonal state `mu`; and independently select old event `x` with
probability `p(a_x,b)`.  After transitive closure, the precursor weight is

```text
mu(b) product_(x in Max(P)) p(a_x,b)
      product_(y outside P) [1-p(a_y,b)].
```

It normalizes identically and disjoint Bell spectators cancel.  The two-birth
antichain supplies the load-bearing classification: DGC holds on full-support
types exactly when `p(a,b)=p(b,a)`.  The complete path weight is consequently
a function of the final marked causet, with endpoint factors on Hasse links
and incomparable pairs.

For the symmetric `Z3` equality/difference kernel, the same bare precursor
comparison changes by a factor of nine when only the durable marks change;
changing the reflection-even diagonal newborn state also shifts the geometry
marginal and stationary frontier width.  Exact audits cover 160,293 selection
masks, 86,751 marked five-event causets, 111,573 DGC squares, and 59,976 Bell
comparisons.

This is diagonal state-to-geometry backreaction, not yet coherent quantum
backreaction or a selected law.  The endpoint type is primitive in the
abstract theorem.  The next bridge must realize it chart-independently from
the certified incidence/provenance/Fourier archive and recover the symmetric
kernel after marginalizing actual edge-decoration outcomes.  See
`support_symmetric_endpoint_kernel_csg_backreaction_gate_result.md`.

### Provenance-tower realization gate

Installing that kernel on the existing `A3 -> A6` tower produces a precise
partial pass.  The newborn provenance type is invariant across all 7,614
anchor comparisons.  On the peer cylinder it has a nine-outcome refinement
`t=g0+g1+g2 mod 3`; all 19,683 three-birth edge refinements commute and
marginalize correctly.  The raw cylinder and final `E6` archive also
refoliate in all six orders.

The tower nevertheless contains only the unlinked peer outcome.  For the
nonconstant symmetric kernel its total mass is `109/576`; linked-cap
geometries carry `467/576` and have a different Hasse support and cycle rank.
Conditioning each step back onto the peer family creates 162 order failures,
with exact maximum DGC defect `4/665`.  Analytically, the allowed third-birth
masses after equal and different type pairs differ by
`(q_same-q_different)^2/3`; the constant-kernel control alone removes it.

This does not retract D41.  It proves that a nontrivial normalized kernel
cannot live on only one of its positive geometry branches.  The required next
object is a provenance functor fibered over linked and peer causal geometries,
with comparison/interchanger maps on their common completed boundary.  See
`support_endpoint_kernel_provenance_tower_realization_gate_result.md`.

### Minimal geometry-fibered junction

The required two-fiber completion exists on the smallest common-boundary
cell.  Three boundary sources and one common future cap enclose either peer
internal events or a linked pair.  With oriented `F3` edge labels and declared
zero internal divergence, both bulks map onto the same 27-label `A4` boundary.
The peer fiber is an `F3^3` cycle torsor with 27 fillings per boundary; the
linked fiber is a singleton.

Normalized uniform-fiber maps are exact boundary isometries/coisometries.
Cycle translations uniquely select the uniform peer evaluation line, while
the other 26 Fourier modes remain archived.  Consequently

```text
J_ab=sqrt(1-p_ab)V_peer direct-sum sqrt(p_ab)V_link
```

is an isometric, type-sensitive birth for every endpoint pair.  A complete
two-outcome peer/link rotation supplies a coherent boundary comparison with
unitarity residual `2.220e-16`, retains every complementary outcome and cycle
mode, and passes disjoint refoliation and Bell spectator checks.  The full
`F3^2` tensor lift has 729 boundary labels and 729 peer fillings per boundary.

This repairs one local support decision, not the entire earlier `467/576`
multi-decision deficit.  Internal Gauss neutrality, the counting metric,
endpoint-type identification, kernel/state and cap phase remain bridge data.
See `support_geometry_fibered_incidence_provenance_junction_gate_result.md`.

### Seam-completed overlap and associator

The first full-archive overlap square is exact only when the relative
source/cap flow allocation is retained.  For two cells this is one `F3` seam
trit: every merged boundary has three local allocations, and discarding that
coordinate loses a factor three in every peer/linked branch.  This is not a
new primitive register; it is boundary data already present before merging.

For three cells the quotient has dimension two and every merged boundary has
nine allocations.  Across all eight peer/linked branches, the seam bases for
`((UV)W)` and `(U(VW))` are related by one determinant-one `GL(2,3)` matrix.
All 19,683 allocations obey exact roundtrip and three-chart cocycle identities.
The full `F3^2` seam has 81 states and retains all 80 nontrivial Fourier modes.
Thus the three-cell associator is a pseudonatural archive-coordinate change
with a strict chart cocycle and no new phase or register.  See
`support_three_geometry_junction_seam_associator_gate_result.md`.

The four-cell Stasheff pentagon now closes on the same incidence-seam logic.
All five binary trees independently furnish rank-three seam bases completing
the global cycle space in all sixteen peer/linked branches.  Each of 19,683
merged scalar boundaries has 27 local allocations, and all 531,441 conserve
the cap flow.  The five tree changes are invertible `GL(3,3)` permutations;
the long and short pentagon routes agree exactly, as do all five-chart
cocycles.  The full `F3^2` seam has 729 states and retains all 728 nontrivial
Fourier modes.  This supplies a canonical phase-free incidence pentagon, not
a proof that a separate quantum comparison 3-cocycle is absent or uniquely
selected.  Arbitrary cover nerves remain open.  See
`support_four_geometry_junction_seam_pentagon_gate_result.md`.

The rank pattern now has an all-finite proof.  For `n` connected edge-disjoint
cells sharing only source and cap, Euler counting gives
`beta_global=sum beta_i+n-1`; compatible local boundaries form an affine
`F3^(n-1)` allocation torsor.  Every binary tree records its left-subtree
source totals and recursively reconstructs the leaves, so chart transitions
obey the strict encode/decode groupoid law and every associahedron commutes.
Directed source-to-cap paths realize those coordinates as a genuine complement
of the local incidence cycles.  Corroboration through `n=7` checks all 196
trees, 252 peer/linked branches, and every rotation edge with zero defects.
This closes the common-interface family, not general overlap nerves.  See
`support_all_n_common_interface_geometry_junction_functor_gate_result.md`.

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

The fresh-cycle discriminator resolves what “boundary state” means in that
trilemma.  The theta top birth creates a new `F3^2` holonomy after a tree cut.
For a causally prepared cut state, complete `h'`-blind archive reset followed
by any `h'`-blind process leaves zero future record information, whereas
closure-copy produces `ln(9)` and dephases the source.  This separates an
ongoing publication law from transport of primordial records available at the
cut.  A whole-history projective `Omega` is more general: explicit independent
and common-latent towers place `ln(9)` directly in every future `(h',R)` pair
and are projectively consistent at all depths.  They match the law passively
but do not define a causal channel.  Surgical `do(R=0)` leaves `h'` uniform,
while boundary conditioning on `R=0` selects one holonomy, an exact marginal
TV of `8/9`.  Thus the remaining fork is causal process-state semantics versus
final-boundary reconditioning, not merely two parameterizations of one
initial density matrix.

The causal-comb gate then finds that final-boundary correlations are not
automatically noncausal.  A hidden cosmological `lambda` gives a normalized
comb with `h=R=lambda`; conditional on `lambda`, `I(h:R|lambda)=0`, and every
visible pointer intervention sees exactly the same process as a fresh
joint-birth law.  The distinction is a resource allocation.  Deterministic
primordial memory of dimension `D` can carry at most `ln D` sequence entropy,
so `N` independent sharp `F3^2` publications require `D>=9^N`.  Fixed
nine-state memory survives all depths only with maximal cross-cycle mutual
information; the displayed tower makes all closures equal.  Alternatively a
closure transition can generate each new `h/R` pair.  This joint-birth
presentation is a new birth-time escape from the durable-input premise of
`I_h tensor Phi`, not a violation of that theorem.  Hence finite primordial
information plus positive ongoing fact entropy forces generative capacity
into the law, while a pure state account remains possible only with an
unbounded boundary tape or detectable long-range constraints.

## Exact-sum coarse graining does not select the coherent state

The new D43 channel theorem closes a recurring ambiguity.  Any deterministic
CPTP operation that maps two decoration labels `(x,y)` exactly to `x+y` has a
Stinespring record for every microscopic decomposition.  Records within one
sum fiber are orthogonal, so the environment has dimension at least `|G|` and
the coarse output diagonal is always the classical convolution.  A pure output
occurs exactly when the conditional environment vectors associated with every
sum are collinear.  This is an alignment between law and state, not a
consequence of addition.

D44 then exhausts the full translation-covariant channel cone for the
`F3^2` finite-heat blocking cell.  Finite Bochner theory makes the cone a
product of nine 8-simplices with `9^9` extreme points.  All nine relative
Fourier sectors of finite heat are nonzero, their normalized magnitude
profiles have rank four, their smallest character-alignment defect is
`0.732636161568`, and every covariant exact-sum output obeys

```text
purity <= 0.922460661278 < 1.
```

Thus no untested covariant environment kernel can derive a pure coarse state
from finite heat.  Coherent Haar is an exceptional permitted ray because its
eight nontrivial relative Fourier sectors vanish, but neither exact sum nor
covariance selects it.  The earlier conditional coherent blocking result is
therefore correctly classified as a completed-boundary/selected outcome, not
as trace-preserving RG.  See
`covariant_exact_sum_channel_purity_theorem.md` and
`support_full_covariant_pure_output_feasibility_gate_result.md`.

## All-causet state: carrier solved, process assembly narrowed

D45 supplies the first literal all-finite-causet state section.  Once the
trivial coherent-character/Haar ray is chosen, tensoring it over the immutable
Hasse edges is projective under maximal append, invariant under causet
automorphisms, and exactly covariant on independent-birth refoliation squares.
Its nonzero linear cycle reads are Haar, so `t=1/3`, `r=1` and the compatibility
cone becomes `0<q0<1`.

The construction also exposes why “put every register into one pure state and
partially trace” was too crude.  If a recomputed full incidence view is copied
orthogonally and then forgotten, the old coherent archive is dephased by

```text
D = 1-9^(-rank_F3 B_+).
```

The view-aware restriction that uncomputes the child view, traces new archive
factors, and recomputes the parent view is CPTP and composes exactly.  Thus the
correct all-causet object is a state/process with named restriction channels.
This closes the immutable archive and deterministic views after the state ray
is supplied.  It does not select that ray or yet assemble stochastic payload
instruments, completed-boundary outcomes, and actual durable measurement
records.  See `all_causet_edge_haar_state_process_theorem.md` and
`support_all_causet_edge_haar_state_gate_result.md`.

## First stochastic publication layer

C51 attaches the unique sharp faithful publication instrument to the minimal
rank-one diamond closure.  On the D45 edge-Haar state its nine gauge-invariant
holonomy outcomes have probability `1/9`.  Outcome cylinders marginalize to
the prior geometry weight, disjoint durable spectators are unchanged, and two
edge-disjoint closures commute on all 81 branches.

Unread publication correctly dephases the old relative mode by trace distance
`8/9`.  Jointly uncomputing the pointer restores the counterfactual unmeasured
parent but erases the fact.  A pointer-local `do(R=0)` instead leaves holonomy
Haar, whereas conditioning on `R=0` selects zero; their TV distance is `8/9`.
The conditional generative process therefore has well-defined intervention
semantics and needs no terminal cap.  Its publication trigger is nevertheless
new law data.  Overlapping/contextual closure instruments and the remaining
payload/cap sectors are still open.  See
`rank_one_closure_publication_process_theorem.md` and
`support_rank_one_closure_publication_process_gate_result.md`.

## Assembly scope audit

`geometry_effect_assembly_audit.md` separates three different achievements:
D53's formally central-sector-controlled normalized family, C56's complete
remembered-base two-slot instrument, and C64's causally located serial
feedback example. No source identifies all three as one autonomous family on
successive actual decorated parents. D53's spectator checks are conditioned
on its sector, and do not establish every-newborn causal access or the
sector-forgotten Bell identity. Retained context, restricted support and joint
regional instruments remain admissible interpretations when explicitly
specified. This is an assembly and scope audit, not a new law-selection
theorem; it adds no derived-claim count.

An experimental completion is now specified in
`c64_pending_context_process_specification.md`: a supplied located mark,
single prepared arm and live-memory owner, retry while pending, then
identity transport after joining. Its complete successor maps give
telescoping cylinder normalization. This closes one explicitly conditional
single-question protocol, not the combined all-causet programme; question
creation/allocation and a general scheduler remain open. It is not adopted
and adds no prediction ID or source-certificate count.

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
exact-sum CPTP coarse-state classification   YES; finite heat cannot purify covariantly
coherent-Haar cosmological-state selection   NOT DERIVED
all-causet immutable edge-state existence    YES, after the state ray is supplied
all-causet deterministic-view restriction    YES, through named recovery channels
all-causet stochastic record/payload process ONE RANK-ONE LAW PASSES; GENERAL OPEN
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
