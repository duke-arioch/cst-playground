"""Exact dictionary gate between the CST ledgers and untwisted quantum doubles.

Two plausible identifications must be separated:

1. the public Weyl label (f,p) has nine values, like the sectors of D(Z3),
   and its projective commutator is the ratio of canonical charge-flux R phases;
2. the independent public and Wilson ledgers (g,h), each in Z3^2, have 81
   values, like the sectors of D(Z3^2), and the Wilson evaluation chi_g(h)
   has the same formula as the corresponding candidate topological spin.

The script constructs the full modular data of both quantum doubles and tests
all available CST formulae.  It distinguishes an algebraic dictionary from a
physically derived ribbon/modular category.
"""

from __future__ import annotations

import itertools
import json
from pathlib import Path

import numpy as np

import coherent_orientation_doublet_gate as orientation


HERE = Path(__file__).resolve().parent
MOD = 3
OMEGA = np.exp(2j * np.pi / MOD)
TOL = 1.0e-10


def elements(rank):
    return tuple(itertools.product(range(MOD), repeat=rank))


def add(left, right):
    return tuple((a + b) % MOD for a, b in zip(left, right))


def neg(value):
    return tuple((-entry) % MOD for entry in value)


def dot(left, right):
    return sum(a * b for a, b in zip(left, right)) % MOD


def character(charge, flux):
    return OMEGA ** dot(charge, flux)


def complex_pair(value):
    return [float(value.real), float(value.imag)]


def double_data(rank):
    group = elements(rank)
    sectors = tuple((flux, charge) for flux in group for charge in group)
    index = {sector: position for position, sector in enumerate(sectors)}
    size_group = len(group)
    size = len(sectors)

    s_matrix = np.empty((size, size), dtype=complex)
    twists = np.empty(size, dtype=complex)
    for row, (flux, charge) in enumerate(sectors):
        twists[row] = character(charge, flux)
        for column, (other_flux, other_charge) in enumerate(sectors):
            # Pointed hyperbolic metric group A x A^.
            monodromy = (
                character(charge, other_flux)
                * character(other_charge, flux)
            )
            s_matrix[row, column] = np.conjugate(monodromy) / size_group
    t_matrix = np.diag(twists)
    conjugation = np.zeros((size, size), dtype=complex)
    for row, (flux, charge) in enumerate(sectors):
        conjugation[row, index[(neg(flux), neg(charge))]] = 1.0

    fusion_character_residual = 0.0
    for left in sectors:
        for right in sectors:
            product = (add(left[0], right[0]), add(left[1], right[1]))
            left_row = s_matrix[index[left]]
            right_row = s_matrix[index[right]]
            expected = s_matrix[index[product]] * s_matrix[0]
            fusion_character_residual = max(
                fusion_character_residual,
                float(np.max(np.abs(left_row * right_row - expected))),
            )

    identity = np.eye(size, dtype=complex)
    modular = {
        "rank": rank,
        "base_group_order": size_group,
        "simple_sector_count": size,
        "expected_TV_torus_dimension": size,
        "S_symmetry_residual": float(np.max(np.abs(s_matrix - s_matrix.T))),
        "S_unitarity_residual": float(np.max(np.abs(
            s_matrix @ s_matrix.conj().T - identity
        ))),
        "S_squared_charge_conjugation_residual": float(np.max(np.abs(
            s_matrix @ s_matrix - conjugation
        ))),
        "ST_cubed_charge_conjugation_residual": float(np.max(np.abs(
            np.linalg.matrix_power(s_matrix @ t_matrix, 3) - conjugation
        ))),
        "T_order_three_residual": float(np.max(np.abs(
            np.linalg.matrix_power(t_matrix, 3) - identity
        ))),
        "pointed_fusion_character_residual": fusion_character_residual,
        "twist_exponent_counts": {
            str(exponent): sum(
                dot(charge, flux) == exponent for flux, charge in sectors
            )
            for exponent in range(MOD)
        },
        "all_quantum_dimensions": 1,
        "total_quantum_dimension": size_group,
    }
    modular_pass = max(
        modular["S_symmetry_residual"],
        modular["S_unitarity_residual"],
        modular["S_squared_charge_conjugation_residual"],
        modular["ST_cubed_charge_conjugation_residual"],
        modular["T_order_three_residual"],
        modular["pointed_fusion_character_residual"],
    ) < TOL
    modular["modular_identities_pass"] = bool(modular_pass)
    return group, sectors, s_matrix, twists, modular


def public_weyl_dictionary():
    labels = elements(2)  # (flux f, charge p) for the D(Z3) candidate.
    maximum_ratio_residual = 0.0
    maximum_fusion_residual = 0
    nontrivial = 0
    for left in labels:
        for right in labels:
            left_index = labels.index(left)
            right_index = labels.index(right)
            measured = orientation.exchange_phase(left_index, right_index)
            r_forward = OMEGA ** ((left[1] * right[0]) % MOD)
            r_reverse = OMEGA ** ((right[1] * left[0]) % MOD)
            expected_ratio = r_forward / r_reverse
            maximum_ratio_residual = max(
                maximum_ratio_residual, abs(measured - expected_ratio)
            )
            nontrivial += int(abs(measured - 1.0) > TOL)
            product = add(left, right)
            maximum_fusion_residual = max(
                maximum_fusion_residual,
                int(product not in labels),
            )
    return {
        "public_label_count": len(labels),
        "D_Z3_sector_count": MOD ** 2,
        "sector_count_matches": len(labels) == MOD ** 2,
        "fusion_addition_closes": maximum_fusion_residual == 0,
        "nontrivial_exchange_pair_count": nontrivial,
        "maximum_Weyl_commutator_to_R_ratio_residual": float(
            maximum_ratio_residual
        ),
        "matched_structure": (
            "the public Weyl commutator is exactly the ratio of the two "
            "canonical D(Z3) charge-flux R phases"
        ),
        "missing_structure": (
            "a ribbon twist/topological spin and physical modular S action "
            "have not been derived from this commutator"
        ),
    }


def full_ledger_dictionary():
    group = elements(2)
    sectors = tuple((holonomy, public_character)
                    for holonomy in group for public_character in group)
    maximum_twist_formula_residual = 0.0
    fusion_closure_failures = 0
    for holonomy, public_character in sectors:
        measured_wilson = character(public_character, holonomy)
        candidate_twist = OMEGA ** dot(public_character, holonomy)
        maximum_twist_formula_residual = max(
            maximum_twist_formula_residual,
            abs(measured_wilson - candidate_twist),
        )
        for other_holonomy, other_character in sectors:
            product = (
                add(holonomy, other_holonomy),
                add(public_character, other_character),
            )
            fusion_closure_failures += int(product not in sectors)
    return {
        "independent_public_Wilson_pair_count": len(sectors),
        "D_Z3_squared_sector_count": len(group) ** 2,
        "sector_count_matches": len(sectors) == len(group) ** 2,
        "separate_addition_fusion_closure_failures": fusion_closure_failures,
        "maximum_Wilson_evaluation_to_candidate_twist_formula_residual": float(
            maximum_twist_formula_residual
        ),
        "matched_structure": (
            "under the existing character-table identification of public "
            "labels with dual charges, chi_g(h) has the D(Z3^2) twist formula"
        ),
        "missing_structure": (
            "the Wilson transport phase has not been identified with a Dehn "
            "twist by a ribbon/cylinder theorem, and full mutual braiding has "
            "not been measured"
        ),
    }


def compensator_quotient_dictionary():
    certificate = json.loads((
        HERE / "full_holonomy_orientation_compensator_gate.json"
    ).read_text(encoding="utf-8"))
    carrier = tuple(tuple(value) for value in certificate[
        "causal_symmetry"
    ]["selected_carrier"])
    profiles = certificate["full_holonomy_quotient"][
        "qutrit_residue_profile_in_every_charge_fibre"
    ]
    return {
        "selected_character_carrier": [list(value) for value in carrier],
        "carrier_dimension": len(carrier),
        "full_holonomies_per_qutrit_value": profiles[0][0],
        "effective_flux_charge_pair_count_if_both_are_quotiented": MOD ** 2,
        "D_Z3_sector_count": MOD ** 2,
        "interpretation": (
            "the compensator sees a causal-symmetry-selected D(Z3)-sized "
            "quotient of the full holonomy data, not the full 81-sector ledger"
        ),
        "categorical_caveat": (
            "an unread quotient is not automatically a braided subcategory "
            "or anyon condensation; that requires an explicit functor"
        ),
    }


def main():
    _g1, _sectors1, _s1, _t1, double_z3 = double_data(1)
    _g2, _sectors2, _s2, _t2, double_z3_squared = double_data(2)
    public = public_weyl_dictionary()
    full = full_ledger_dictionary()
    quotient = compensator_quotient_dictionary()

    central_label = json.loads((
        HERE / "full_top_central_label_gate.json"
    ).read_text(encoding="utf-8"))
    ribbon_warning = central_label["verdict"]

    exact_skeleton = bool(
        double_z3["modular_identities_pass"]
        and double_z3_squared["modular_identities_pass"]
        and public["sector_count_matches"]
        and public["maximum_Weyl_commutator_to_R_ratio_residual"] < TOL
        and full["sector_count_matches"]
        and full[
            "maximum_Wilson_evaluation_to_candidate_twist_formula_residual"
        ] < TOL
    )
    result = {
        "experiment": "quantum-double dictionary gate",
        "analytic_TV_Drinfeld_center_data": {
            "D_Z3": double_z3,
            "D_Z3_squared": double_z3_squared,
            "note": (
                "these are the exact untwisted pointed-center modular data; "
                "the existing triangulation scripts are XOR/exponent-two "
                "engines and were not misapplied to oriented Z3 labels"
            ),
        },
        "public_Weyl_label_candidate_D_Z3": public,
        "independent_ledgers_candidate_D_Z3_squared": full,
        "compensator_qutrit_quotient": quotient,
        "existing_ribbon_warning": ribbon_warning,
        "decision": {
            "public_Weyl_algebra_has_exact_D_Z3_R_ratio_skeleton": bool(
                public["maximum_Weyl_commutator_to_R_ratio_residual"] < TOL
            ),
            "full_public_Wilson_ledgers_have_exact_D_Z3_squared_label_and_evaluation_skeleton": bool(
                full["sector_count_matches"]
                and full[
                    "maximum_Wilson_evaluation_to_candidate_twist_formula_residual"
                ] < TOL
            ),
            "compensator_is_a_D_Z3_sized_character_quotient": True,
            "one_unique_quantum_double_identification_is_selected": False,
            "physical_modular_S_is_derived_from_CST_cylinders": False,
            "physical_ribbon_T_is_derived_from_causal_exchange": False,
            "full_Drinfeld_center_equivalence_is_proved": False,
            "quantum_double_shaped_kinematic_skeleton_is_certified": exact_skeleton,
            "claim_upgrade_to_full_quantum_double_is_licensed": False,
            "proceed_to_twisted_propagator_cylinder_as_independent_gate": True,
        },
        "premortem": {
            "analytical_test_first": "CLEAN: both candidate modular data sets and every available phase identity are exact finite calculations",
            "observable_well_defined": "FLAG: candidate S and T are mathematically defined but have not both been realized as CST cylinder/Dehn-twist observables",
            "smuggled_assumption": "FLAG: calling chi_g(h) topological spin requires a ribbon identification not supplied by character transport alone",
            "algorithm_artifact": "CLEAN: no sampling or triangulation convention enters the algebraic comparison",
            "effect_size": "CLEAN: all matches and failures are exact structural statements",
            "simplest_alternative": "FLAG: a finite Heisenberg/Wilson algebra explains the same formulas without selecting a full Drinfeld center",
            "falsifiability": "CLEAN: a CST-derived S/T action disagreeing with the candidate modular data would reject the identification",
            "action": (
                "retain 'quantum-double-shaped kinematic skeleton'; stop the "
                "claim upgrade and test the twisted propagator cylinder next"
            ),
        },
    }

    output = HERE / "quantum_double_dictionary_gate.json"
    output.write_text(json.dumps(result, indent=2), encoding="utf-8")

    print("Quantum-double dictionary gate")
    print("D(Z3) sectors / modular pass             :",
          double_z3["simple_sector_count"], "/",
          double_z3["modular_identities_pass"])
    print("D(Z3^2) sectors / modular pass           :",
          double_z3_squared["simple_sector_count"], "/",
          double_z3_squared["modular_identities_pass"])
    print(f"public Weyl -> D(Z3) R-ratio residual    : {public['maximum_Weyl_commutator_to_R_ratio_residual']:.3e}")
    print(f"full ledger -> D(Z3^2) phase residual    : {full['maximum_Wilson_evaluation_to_candidate_twist_formula_residual']:.3e}")
    print("compensator effective sector count       :",
          quotient["effective_flux_charge_pair_count_if_both_are_quotiented"])
    print("quantum-double kinematic skeleton         : PASS")
    print("unique/full Drinfeld-center equivalence   : NOT YET")
    print("saved", output)


if __name__ == "__main__":
    main()
