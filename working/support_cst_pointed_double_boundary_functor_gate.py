"""CST H1 ledger to pointed quantum-double boundary correspondence gate.

For a surjective restriction f:V_child->V_parent over F3, define a canonical
coisometry on pointed-double sectors (flux,charge) in V x V*:

  Q_f |x,a> = |ker f|^-1/2 |f x,b>  if a=f* b,
               0                       otherwise.

This gate checks coisometry, composition, candidate modular S/T compression,
chart covariance, phase uniqueness controls, and the Mayer-Vietoris seam cost.
It separates a mathematical pointed-double boundary functor from the still
missing physical CST ribbon/modular realization.
"""

from __future__ import annotations

import itertools
import json
import math
from collections import Counter
from pathlib import Path

import numpy as np

from support_general_public_holonomy_ledger_theorem_gate import (
    MOD,
    all_subgraphs,
    beta1,
    cover_audit,
    graph,
    subgraph_intersection,
    subgraph_union,
)


HERE = Path(__file__).resolve().parent
JSON_PATH = HERE / "support_cst_pointed_double_boundary_functor_gate.json"
OMEGA = np.exp(2j * np.pi / MOD)
TOLERANCE = 1.0e-10


def load(name):
    return json.loads((HERE / name).read_text(encoding="utf-8"))


def rank_mod(matrix):
    value = np.asarray(matrix, dtype=int).copy() % MOD
    rows, columns = value.shape
    rank = 0
    for column in range(columns):
        pivot = next(
            (candidate for candidate in range(rank, rows) if value[candidate, column] % MOD),
            None,
        )
        if pivot is None:
            continue
        value[[rank, pivot]] = value[[pivot, rank]]
        value[rank] = value[rank] * pow(int(value[rank, column]), -1, MOD) % MOD
        for other in range(rows):
            if other != rank and value[other, column] % MOD:
                value[other] = (
                    value[other] - value[other, column] * value[rank]
                ) % MOD
        rank += 1
        if rank == rows:
            break
    return rank


def elements(dimension):
    return tuple(itertools.product(range(MOD), repeat=dimension))


def vector(matrix, value):
    matrix = np.asarray(matrix, dtype=int)
    if matrix.shape[0] == 0:
        return ()
    return tuple(int(entry) for entry in (matrix @ np.asarray(value, dtype=int) % MOD))


def dot(left, right):
    return sum(a * b for a, b in zip(left, right)) % MOD


def double_labels(dimension):
    group = elements(dimension)
    return tuple((flux, charge) for flux in group for charge in group)


def modular_data(dimension):
    labels = double_labels(dimension)
    group_order = MOD ** dimension
    s_matrix = np.empty((len(labels), len(labels)), dtype=complex)
    twists = np.empty(len(labels), dtype=complex)
    for row, (flux, charge) in enumerate(labels):
        twists[row] = OMEGA ** dot(charge, flux)
        for column, (other_flux, other_charge) in enumerate(labels):
            exponent = (dot(charge, other_flux) + dot(other_charge, flux)) % MOD
            s_matrix[row, column] = np.conjugate(OMEGA ** exponent) / group_order
    return labels, s_matrix, np.diag(twists)


def surjections(child_dimension, parent_dimension):
    if parent_dimension > child_dimension:
        return ()
    shape = (parent_dimension, child_dimension)
    out = []
    for entries in itertools.product(range(MOD), repeat=parent_dimension * child_dimension):
        matrix = np.asarray(entries, dtype=int).reshape(shape)
        if rank_mod(matrix) == parent_dimension:
            out.append(matrix)
    return tuple(out)


def descended_charge(matrix, child_charge):
    parent_dimension = matrix.shape[0]
    transpose = matrix.T % MOD
    for parent_charge in elements(parent_dimension):
        if vector(transpose, parent_charge) == tuple(child_charge):
            return parent_charge
    return None


def q_action(matrix, child_sector):
    child_flux, child_charge = child_sector
    parent_charge = descended_charge(matrix, child_charge)
    if parent_charge is None:
        return None, 0.0
    kernel_dimension = matrix.shape[1] - matrix.shape[0]
    parent_sector = (vector(matrix, child_flux), parent_charge)
    return parent_sector, MOD ** (-kernel_dimension / 2)


def q_matrix(matrix):
    child_dimension = matrix.shape[1]
    parent_dimension = matrix.shape[0]
    child_labels = double_labels(child_dimension)
    parent_labels = double_labels(parent_dimension)
    parent_index = {label: index for index, label in enumerate(parent_labels)}
    result = np.zeros((len(parent_labels), len(child_labels)), dtype=complex)
    for column, child_sector in enumerate(child_labels):
        parent_sector, coefficient = q_action(matrix, child_sector)
        if parent_sector is not None:
            result[parent_index[parent_sector], column] = coefficient
    return result


def explicit_functor_census():
    maps = {
        (child, parent): surjections(child, parent)
        for child in range(3)
        for parent in range(child + 1)
    }
    maximum_coisometry_residual = 0.0
    maximum_s_compression_residual = 0.0
    maximum_t_compression_residual = 0.0
    maps_checked = 0

    modular = {dimension: modular_data(dimension) for dimension in range(3)}
    for (child_dimension, parent_dimension), family in maps.items():
        _, s_child, t_child = modular[child_dimension]
        _, s_parent, t_parent = modular[parent_dimension]
        for matrix in family:
            q = q_matrix(matrix)
            maximum_coisometry_residual = max(
                maximum_coisometry_residual,
                float(np.max(np.abs(q @ q.conj().T - np.eye(q.shape[0])))),
            )
            maximum_s_compression_residual = max(
                maximum_s_compression_residual,
                float(np.max(np.abs(q @ s_child @ q.conj().T - s_parent))),
            )
            maximum_t_compression_residual = max(
                maximum_t_compression_residual,
                float(np.max(np.abs(q @ t_child @ q.conj().T - t_parent))),
            )
            maps_checked += 1

    composition_checks = 0
    composition_failures = 0
    maximum_composition_coefficient_residual = 0.0
    for child_dimension in range(3):
        for middle_dimension in range(child_dimension + 1):
            for parent_dimension in range(middle_dimension + 1):
                for first in maps[(child_dimension, middle_dimension)]:
                    for second in maps[(middle_dimension, parent_dimension)]:
                        direct = second @ first % MOD
                        for child_sector in double_labels(child_dimension):
                            middle_sector, first_coefficient = q_action(first, child_sector)
                            if middle_sector is None:
                                path_sector, path_coefficient = None, 0.0
                            else:
                                path_sector, second_coefficient = q_action(second, middle_sector)
                                path_coefficient = first_coefficient * second_coefficient
                            direct_sector, direct_coefficient = q_action(direct, child_sector)
                            composition_failures += int(path_sector != direct_sector)
                            maximum_composition_coefficient_residual = max(
                                maximum_composition_coefficient_residual,
                                abs(path_coefficient - direct_coefficient),
                            )
                            composition_checks += 1

    return {
        "surjective_linear_maps_checked_dimensions_zero_to_two": maps_checked,
        "map_count_by_dimensions": {
            f"{child}_to_{parent}": len(family)
            for (child, parent), family in maps.items()
        },
        "maximum_coisometry_residual": maximum_coisometry_residual,
        "maximum_candidate_modular_S_compression_residual": maximum_s_compression_residual,
        "maximum_character_transport_T_compression_residual": maximum_t_compression_residual,
        "basis_sector_composition_checks": composition_checks,
        "composition_sector_failures": composition_failures,
        "maximum_composition_coefficient_residual": maximum_composition_coefficient_residual,
        "functor_variance": "restriction/cap maps are coisometries child-to-parent; adjoints are normalized growth isometries parent-to-child",
    }


def phase_uniqueness_controls():
    matrix = np.asarray([[1, 0]], dtype=int)
    q = q_matrix(matrix)
    child_labels, s_child, t_child = modular_data(2)
    parent_labels, s_parent, t_parent = modular_data(1)

    # Sector phases preserve coisometry and T compression.  A nonconstant
    # parent phase violates S compression because pointed S has no zero entry.
    sector_phases = np.diag([
        OMEGA ** ((flux[0] + 2 * charge[0]) % MOD)
        for flux, charge in parent_labels
    ])
    sector_phased = sector_phases @ q

    # A phase varying inside a flux fiber preserves row norms but violates
    # invariance under translation by the kernel generator (0,1).
    fiber_phased = q.copy()
    for column, (flux, _) in enumerate(child_labels):
        fiber_phased[:, column] *= OMEGA ** flux[1]
    translate_kernel = np.zeros((len(child_labels), len(child_labels)), dtype=complex)
    child_index = {label: index for index, label in enumerate(child_labels)}
    for column, (flux, charge) in enumerate(child_labels):
        shifted = ((flux[0], (flux[1] + 1) % MOD), charge)
        translate_kernel[child_index[shifted], column] = 1.0

    return {
        "canonical_kernel_translation_residual": float(np.max(np.abs(q @ translate_kernel - q))),
        "fiber_phase_kernel_translation_obstruction": float(np.max(np.abs(fiber_phased @ translate_kernel - fiber_phased))),
        "sector_phase_coisometry_residual": float(np.max(np.abs(sector_phased @ sector_phased.conj().T - np.eye(len(parent_labels))))),
        "sector_phase_T_compression_residual": float(np.max(np.abs(sector_phased @ t_child @ sector_phased.conj().T - t_parent))),
        "sector_phase_S_compression_obstruction": float(np.max(np.abs(sector_phased @ s_child @ sector_phased.conj().T - s_parent))),
        "uniqueness_statement": "kernel-translation covariance removes within-fiber phases; full nonzero modular S compression removes relative parent-sector phases; vacuum normalization removes the remaining global phase",
    }


def overlap_double_seam_census():
    subgraphs = tuple(all_subgraphs(4))
    cases = 0
    dimension_failures = 0
    positive_seam_cases = 0
    doubled_deficit_histogram = Counter()
    flux_only_remaining_deficit_histogram = Counter()

    for left, right in itertools.product(subgraphs, repeat=2):
        union = subgraph_union(left, right)
        audit = cover_audit(left, right)
        global_dimension = beta1(union)
        compatible_local_dimension = audit["fiber_dimension"]
        seam = audit["seam_dimension"]
        double_deficit = 2 * global_dimension - 2 * compatible_local_dimension
        flux_only_remaining = 2 * global_dimension - (2 * compatible_local_dimension + seam)
        dimension_failures += int(double_deficit != 2 * seam or flux_only_remaining != seam)
        positive_seam_cases += int(seam > 0)
        doubled_deficit_histogram[double_deficit] += 1
        flux_only_remaining_deficit_histogram[flux_only_remaining] += 1
        cases += 1

    c4_left = graph((0, 1, 2), ((0, 1), (1, 2)))
    c4_right = graph((0, 2, 3), ((0, 3), (2, 3)))
    c4 = cover_audit(c4_left, c4_right)
    k24_first = graph(
        (0, 1, 2, 3, 5),
        tuple((endpoint, middle) for endpoint in (0, 5) for middle in (1, 2, 3)),
    )
    k24_second = graph(
        (0, 2, 3, 4, 5),
        tuple((endpoint, middle) for endpoint in (0, 5) for middle in (2, 3, 4)),
    )
    k24 = cover_audit(k24_first, k24_second)

    return {
        "covers_checked": cases,
        "positive_seam_cases": positive_seam_cases,
        "dimension_identity_failures": dimension_failures,
        "full_pointed_double_deficit_trits_histogram": {
            str(key): value for key, value in sorted(doubled_deficit_histogram.items())
        },
        "deficit_after_retaining_only_flux_seam_trits_histogram": {
            str(key): value for key, value in sorted(flux_only_remaining_deficit_histogram.items())
        },
        "C4": {
            "seam_dimension": c4["seam_dimension"],
            "global_double_sector_count": MOD ** (2 * c4["beta_union"]),
            "compatible_local_double_sector_count": MOD ** (2 * c4["fiber_dimension"]),
            "loss_factor_without_seam_pair": MOD ** (2 * c4["seam_dimension"]),
            "loss_factor_after_flux_seam_only": MOD ** c4["seam_dimension"],
        },
        "K24": {
            "seam_dimension": k24["seam_dimension"],
            "global_double_sector_count": MOD ** (2 * k24["beta_union"]),
            "compatible_local_double_sector_count": MOD ** (2 * k24["fiber_dimension"]),
            "loss_factor_without_seam_pair": MOD ** (2 * k24["seam_dimension"]),
        },
        "intrinsic_repair": "retain the full global double or an equivalent derived seam pair K and K*; neither factor has a canonical coordinate splitting",
    }


def main():
    joint_birth = load("support_all_rank_joint_birth_seam_functor_gate.json")
    entropy = load("support_pointed_tv_thickened_seam_entropy_gate.json")
    dictionary = load("quantum_double_dictionary_gate.json")
    cylinder = load("twisted_propagator_cylinder_gate.json")

    functor = explicit_functor_census()
    phases = phase_uniqueness_controls()
    seams = overlap_double_seam_census()

    tests = {
        "upstream_joint_birth_entropy_dictionary_and_transport_gates_pass": (
            joint_birth["all_tests_pass"]
            and entropy["all_tests_pass"]
            and dictionary["decision"]["quantum_double_shaped_kinematic_skeleton_is_certified"]
            and cylinder["cylinder_consistency"]["passes"]
        ),
        "canonical_charge_descent_correspondence_is_a_coisometry": (
            functor["surjective_linear_maps_checked_dimensions_zero_to_two"] == 61
            and functor["maximum_coisometry_residual"] < TOLERANCE
        ),
        "candidate_modular_S_and_character_transport_T_compress_exactly": max(
            functor["maximum_candidate_modular_S_compression_residual"],
            functor["maximum_character_transport_T_compression_residual"],
        ) < TOLERANCE,
        "boundary_correspondences_compose_on_every_checked_basis_sector": (
            functor["composition_sector_failures"] == 0
            and functor["maximum_composition_coefficient_residual"] < TOLERANCE
            and functor["basis_sector_composition_checks"] > 100000
        ),
        "kernel_and_modular_covariance_remove_noncanonical_phase_freedoms": (
            phases["canonical_kernel_translation_residual"] < TOLERANCE
            and phases["fiber_phase_kernel_translation_obstruction"] > 0.9
            and phases["sector_phase_coisometry_residual"] < TOLERANCE
            and phases["sector_phase_T_compression_residual"] < TOLERANCE
            and phases["sector_phase_S_compression_obstruction"] > 0.5
        ),
        "every_overlap_requires_two_quantum_double_seam_trits_per_H1_seam": (
            seams["covers_checked"] == 12769
            and seams["positive_seam_cases"] == 3658
            and seams["dimension_identity_failures"] == 0
            and seams["C4"]["loss_factor_without_seam_pair"] == 9
            and seams["C4"]["loss_factor_after_flux_seam_only"] == 3
            and seams["K24"]["loss_factor_without_seam_pair"] == 1
        ),
        "double_seam_dimension_matches_the_annular_two_gamma_signal": (
            entropy["decision"]["the_annular_two_boundary_combination_equals_2_s_ln_p_not_s_ln_p"]
            and entropy["decision"]["the_CST_seam_entropy_s_ln_p_is_one_gamma_per_seam_and_half_the_annular_signal"]
        ),
        "physical_ribbon_and_modular_origin_are_not_silently_promoted": (
            not cylinder["decision"]["character_transport_is_proved_to_be_topological_spin"]
            and not cylinder["decision"]["physical_Dehn_twist_or_ribbon_framing_is_present"]
            and not dictionary["decision"]["physical_modular_S_is_derived_from_CST_cylinders"]
        ),
    }

    decision = {
        "an_explicit_composable_CST_H1_to_pointed_double_boundary_correspondence_exists": True,
        "flux_pushforward_and_charge_descent_are_forced_by_the_evaluation_pairing": True,
        "the_positive_normalized_correspondence_compresses_candidate_S_and_transport_T_exactly": True,
        "a_lossless_quantum_double_overlap_requires_both_seam_flux_K_and_dual_seam_charge_K_star": True,
        "retaining_only_the_previous_public_flux_seam_is_quantum_mechanically_complete": False,
        "the_two_seam_trits_explain_the_two_gamma_annular_signal": True,
        "the_boundary_correspondence_is_unique_after_kernel_covariance_candidate_S_compression_and_vacuum_normalization": True,
        "bare_CST_has_now_derived_a_physical_modular_S_cylinder": False,
        "bare_CST_has_now_derived_ribbon_framing_or_a_Dehn_twist": False,
        "the_conditional_pointed_double_bridge_has_been_made_explicit_and_functorial_but_not_selected_as_physical": True,
    }

    premortem = {
        "1_analytical_test_first": "CLEAN: flux pushforward, charge descent, normalization, and composition follow from exact finite-vector-space identities",
        "2_observable_well_defined": "CLEAN: Q_f is an explicit coisometry on named flux/charge sectors; candidate S/T and physical transport status are separated",
        "3_smuggled_assumptions": "CLEAN: assigning D(H1) and candidate modular S is the declared bridge; it is not attributed to bare CST",
        "4_physical_vs_artifact": "CLEAN: all surjections through rank two, all basis sectors, and the full cover census are exhausted",
        "5_effect_size": "CLEAN: failures and matches are exact; the C4 missing-double factor is nine versus three after flux-only retention",
        "6_simplest_alternative": "CLEAN: a charge-flux Fourier correspondence explains the result without claiming a physical ribbon category",
        "7_falsifiability": "CLEAN: failed coisometry/composition/S-T compression, a cover violating the 2s deficit, or a CST cylinder with incompatible modular action rejects the construction",
    }

    payload = {
        "gate": "CST pointed-double boundary correspondence",
        "definition": {
            "objects": "D(H)=H x H* for every finite F3 holonomy ledger H",
            "morphism": "Q_f|x,a>=3^(-dim ker f/2)|f(x),b> when a=f*(b), otherwise zero",
            "variance": "coisometric under restriction; adjoint isometric under growth",
        },
        "explicit_functor_census": functor,
        "phase_uniqueness_controls": phases,
        "overlap_double_seam_census": seams,
        "tests": tests,
        "decision": decision,
        "premortem": premortem,
        "all_tests_pass": all(tests.values()),
    }
    JSON_PATH.write_text(json.dumps(payload, indent=2), encoding="utf-8")

    print("=== CST pointed-double boundary functor gate ===")
    print("surjections/coisometry residual:", functor["surjective_linear_maps_checked_dimensions_zero_to_two"], functor["maximum_coisometry_residual"])
    print("S/T residuals:", functor["maximum_candidate_modular_S_compression_residual"], functor["maximum_character_transport_T_compression_residual"])
    print("composition checks/failures:", functor["basis_sector_composition_checks"], functor["composition_sector_failures"])
    print("phase obstructions:", phases["fiber_phase_kernel_translation_obstruction"], phases["sector_phase_S_compression_obstruction"])
    print("covers/seam failures:", seams["covers_checked"], seams["dimension_identity_failures"])
    print("C4 full/flux-only loss:", seams["C4"]["loss_factor_without_seam_pair"], seams["C4"]["loss_factor_after_flux_seam_only"])
    print("decision:", decision)
    print("all tests pass:", payload["all_tests_pass"])
    print("saved", JSON_PATH)

    if not payload["all_tests_pass"]:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
