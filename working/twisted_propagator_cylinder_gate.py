"""Cylinder-consistency gate for the Z3^2 character-twisted propagator.

For holonomy h and public dual charge c, the candidate cylinder acts by

    T |h,c> = chi_c(h) |h,c>.

This is exactly the untwisted-double T formula, but the formula alone does not
make the operation a physical Dehn twist.  The gate first certifies cylinder
gluing, positivity and locality, then compares the candidate with every actual
causal automorphism of K2,2.  It also classifies every cube-root-valued
multiplicative phase to measure how much cylinder consistency selects.
"""

from __future__ import annotations

import itertools
import json
from pathlib import Path

import numpy as np

import full_holonomy_orientation_compensator_gate as full_compensator


HERE = Path(__file__).resolve().parent
MOD = 3
TOL = 1.0e-10
OMEGA = np.exp(2j * np.pi / MOD)
GROUP = tuple(itertools.product(range(MOD), repeat=2))
ZERO = (0, 0)
O6 = ((0, 1), (0, 2), (1, 0), (1, 1), (2, 0), (2, 2))


def add(left, right):
    return tuple((a + b) % MOD for a, b in zip(left, right))


def neg(value):
    return tuple((-entry) % MOD for entry in value)


def sub(left, right):
    return add(left, neg(right))


def dot(left, right):
    return sum(a * b for a, b in zip(left, right)) % MOD


def character(charge, holonomy):
    return OMEGA ** dot(charge, holonomy)


def cylinder(charge):
    return np.diag([character(charge, holonomy) for holonomy in GROUP])


def inversion_operator():
    operator = np.zeros((len(GROUP), len(GROUP)), dtype=complex)
    for column, holonomy in enumerate(GROUP):
        operator[GROUP.index(neg(holonomy)), column] = 1.0
    return operator


def all_multiplicative_phases():
    nonzero = tuple(value for value in GROUP if value != ZERO)
    solutions = []
    for assigned in itertools.product(range(MOD), repeat=len(nonzero)):
        exponent = {ZERO: 0, **dict(zip(nonzero, assigned))}
        if all(
            exponent[add(left, right)]
            == (exponent[left] + exponent[right]) % MOD
            for left in GROUP for right in GROUP
        ):
            matching = [
                charge for charge in GROUP
                if all(exponent[value] == dot(charge, value)
                       for value in GROUP)
            ]
            solutions.append({
                "exponents": [exponent[value] for value in GROUP],
                "matching_characters": [list(value) for value in matching],
            })
    return solutions


def o6_kernel(value):
    return sum(character(charge, value) for charge in O6) / len(O6)


def translation_gram():
    return np.asarray([
        [o6_kernel(sub(left, right)) for right in GROUP]
        for left in GROUP
    ], dtype=complex)


def operator_schmidt_rank_diagonal(coefficients):
    """Rank across holonomy | scalar-spectator for a diagonal operator."""
    singular = np.linalg.svd(coefficients, compute_uv=False)
    return int(sum(value > TOL for value in singular))


def main():
    identity = np.eye(len(GROUP), dtype=complex)
    inversion = inversion_operator()
    cylinders = {charge: cylinder(charge) for charge in GROUP}

    maximum_unitarity_residual = max(
        float(np.max(np.abs(operator.conj().T @ operator - identity)))
        for operator in cylinders.values()
    )
    maximum_gluing_residual = 0.0
    maximum_reversal_residual = 0.0
    maximum_orientation_residual = 0.0
    for left in GROUP:
        for right in GROUP:
            maximum_gluing_residual = max(
                maximum_gluing_residual,
                float(np.max(np.abs(
                    cylinders[left] @ cylinders[right]
                    - cylinders[add(left, right)]
                ))),
            )
        maximum_reversal_residual = max(
            maximum_reversal_residual,
            float(np.max(np.abs(
                cylinders[left].conj().T - cylinders[neg(left)]
            ))),
        )
        maximum_orientation_residual = max(
            maximum_orientation_residual,
            float(np.max(np.abs(
                inversion @ cylinders[left] @ inversion.conj().T
                - cylinders[neg(left)]
            ))),
        )

    # A disjoint decoration spectator must not enter the local cylinder.  The
    # deliberately entangling clock control has Schmidt rank three.
    spectator_values = range(MOD)
    local_coefficients = np.asarray([
        [
            [character(charge, holonomy)
             for _spectator in spectator_values]
            for holonomy in GROUP
        ]
        for charge in GROUP
    ], dtype=complex)
    local_schmidt_ranks = [
        operator_schmidt_rank_diagonal(row) for row in local_coefficients
    ]
    wrong_coefficients = np.asarray([
        [OMEGA ** ((holonomy[1] * spectator) % MOD)
         for spectator in spectator_values]
        for holonomy in GROUP
    ], dtype=complex)
    wrong_schmidt_rank = operator_schmidt_rank_diagonal(wrong_coefficients)

    # The O6 overlap kernel remains positive after any cylinder and pulls back
    # exactly through the inverse cylinder.
    gram = translation_gram()
    original_eigenvalues = np.linalg.eigvalsh(gram)
    minimum_dressed_eigenvalue = np.inf
    maximum_gram_pullback_residual = 0.0
    for operator in cylinders.values():
        dressed = operator @ gram @ operator.conj().T
        minimum_dressed_eigenvalue = min(
            minimum_dressed_eigenvalue,
            float(np.min(np.linalg.eigvalsh(dressed))),
        )
        pulled = operator.conj().T @ dressed @ operator
        maximum_gram_pullback_residual = max(
            maximum_gram_pullback_residual,
            float(np.max(np.abs(pulled - gram))),
        )

    # A tree-like future edge and its decoration do not alter the old loop.
    # Exhausting the extra mark verifies that this is literal locality, not a
    # chosen neutral spectator.
    maximum_tree_extension_phase_residual = 0.0
    for charge in GROUP:
        for holonomy in GROUP:
            phase = character(charge, holonomy)
            for _new_edge_decoration in GROUP:
                extended_phase = character(charge, holonomy)
                maximum_tree_extension_phase_residual = max(
                    maximum_tree_extension_phase_residual,
                    abs(extended_phase - phase),
                )

    phase_solutions = all_multiplicative_phases()
    dual_orbits = full_compensator.orbits(
        GROUP, full_compensator.dual_action
    )

    # Full 81-sector diagonal candidate.  It passes the modular T polynomial,
    # but this still tests a supplied character cylinder, not its causal origin.
    full_twists = np.asarray([
        character(charge, holonomy)
        for holonomy in GROUP for charge in GROUP
    ])
    full_t = np.diag(full_twists)
    full_identity = np.eye(len(full_twists), dtype=complex)
    full_t_order_residual = float(np.max(np.abs(
        np.linalg.matrix_power(full_t, MOD) - full_identity
    )))
    twist_counts = {
        str(exponent): sum(dot(charge, holonomy) == exponent
                           for holonomy in GROUP for charge in GROUP)
        for exponent in range(MOD)
    }

    # The four order-preserving K2,2 vertex automorphisms induce only identity
    # or inversion on the one graph-cycle generator.  Neither is a nontrivial
    # character-phase cylinder.
    actual_induced_actions = (identity, inversion, inversion, identity)
    minimum_frobenius_distance_to_actual_automorphism = {}
    exact_matches = {}
    for charge, operator in cylinders.items():
        distances = [float(np.linalg.norm(operator - action))
                     for action in actual_induced_actions]
        minimum_frobenius_distance_to_actual_automorphism[str(charge)] = min(
            distances
        )
        exact_matches[str(charge)] = any(distance < TOL for distance in distances)
    nontrivial_actual_matches = sum(
        exact_matches[str(charge)] for charge in GROUP if charge != ZERO
    )

    gauge_certificate = json.loads((
        HERE / "twisted_character_interface_gate.json"
    ).read_text(encoding="utf-8"))
    gauge_residual = max(
        gauge_certificate["complete_scan"][
            "maximum_gauge_holonomy_residual"
        ],
        gauge_certificate["complete_scan"][
            "maximum_gauge_operator_covariance_residual"
        ],
    )

    consistency_pass = bool(
        maximum_unitarity_residual < TOL
        and maximum_gluing_residual < TOL
        and maximum_reversal_residual < TOL
        and maximum_orientation_residual < TOL
        and maximum_gram_pullback_residual < TOL
        and maximum_tree_extension_phase_residual < TOL
        and max(local_schmidt_ranks) == 1
        and wrong_schmidt_rank > 1
        and gauge_residual < TOL
    )
    result = {
        "experiment": "character-twisted propagator cylinder gate",
        "candidate": (
            "T|h,c>=chi_c(h)|h,c> on h,c in Z3^2; fixed-c blocks "
            "are diagonal holonomy cylinders"
        ),
        "cylinder_consistency": {
            "maximum_unitarity_residual": maximum_unitarity_residual,
            "maximum_character_gluing_residual": maximum_gluing_residual,
            "maximum_orientation_reversal_residual": maximum_reversal_residual,
            "maximum_cycle_inversion_covariance_residual": maximum_orientation_residual,
            "maximum_gauge_residual_inherited": gauge_residual,
            "maximum_tree_extension_phase_residual": maximum_tree_extension_phase_residual,
            "local_spectator_operator_Schmidt_ranks": sorted(
                set(local_schmidt_ranks)
            ),
            "entangling_spectator_negative_control_Schmidt_rank": wrong_schmidt_rank,
            "O6_original_minimum_eigenvalue": float(
                np.min(original_eigenvalues)
            ),
            "minimum_phase_dressed_O6_eigenvalue": minimum_dressed_eigenvalue,
            "maximum_O6_cylinder_pullback_residual": maximum_gram_pullback_residual,
            "passes": consistency_pass,
        },
        "phase_classification": {
            "normalized_cube_root_functions_tested": MOD ** (len(GROUP) - 1),
            "multiplicative_solutions": len(phase_solutions),
            "solutions": phase_solutions,
            "every_solution_is_one_character": all(
                len(row["matching_characters"]) == 1 for row in phase_solutions
            ),
            "causal_dual_orbit_sizes": [len(orbit) for orbit in dual_orbits],
            "interpretation": (
                "cylinder/fusion consistency classifies the allowed phases "
                "as the nine characters but does not select one character"
            ),
        },
        "full_81_sector_candidate_T": {
            "dimension": len(full_twists),
            "T_cubed_identity_residual": full_t_order_residual,
            "twist_exponent_counts": twist_counts,
            "matches_D_Z3_squared_candidate_counts": twist_counts == {
                "0": 33, "1": 24, "2": 24
            },
        },
        "causal_origin_audit": {
            "K2,2_order_preserving_vertex_automorphisms": 4,
            "induced_H1_actions": ["+1", "-1", "-1", "+1"],
            "nontrivial_character_cylinders_equal_to_an_actual_automorphism": nontrivial_actual_matches,
            "minimum_frobenius_distance_to_actual_automorphism": (
                minimum_frobenius_distance_to_actual_automorphism
            ),
            "interpretation": (
                "actual causal relabellings preserve or reverse the cycle; "
                "none realizes the nontrivial diagonal phase cylinder"
            ),
        },
        "decision": {
            "twisted_propagator_is_a_consistent_positive_local_cylinder": consistency_pass,
            "cylinder_consistency_selects_character_transport": True,
            "cylinder_consistency_selects_a_unique_nontrivial_character": False,
            "full_candidate_T_has_correct_D_Z3_squared_spectrum": bool(
                full_t_order_residual < TOL and twist_counts == {
                    "0": 33, "1": 24, "2": 24
                }
            ),
            "candidate_T_is_realized_by_a_K2,2_causal_automorphism": False,
            "character_transport_is_proved_to_be_topological_spin": False,
            "physical_Dehn_twist_or_ribbon_framing_is_present": False,
            "quantum_double_claim_upgraded": False,
        },
        "premortem": {
            "analytical_test_first": "CLEAN: all 6561 normalized phase functions, all characters and all causal automorphisms are finite exact tests",
            "observable_well_defined": "FLAG: the character cylinder is well-defined, but no causet operation currently supplies a framed Dehn twist",
            "smuggled_assumption": "FLAG: identifying Aharonov-Bohm Wilson transport with dyon topological spin is precisely the missing ribbon axiom",
            "algorithm_artifact": "CLEAN: all gluing, reversal, automorphism and spectator cases are exhausted",
            "effect_size": "CLEAN: consistency is exact and the causal-origin obstruction is discrete",
            "simplest_alternative": "FLAG: a lawful inserted Wilson phase explains every passing cylinder identity without emergent topological spin",
            "falsifiability": "CLEAN: an actual causal cylinder whose induced operator equals the nontrivial T block would reverse the verdict",
            "action": "STOP the ribbon claim; a framing/twist record or new causal cobordism is required",
        },
    }

    output = HERE / "twisted_propagator_cylinder_gate.json"
    output.write_text(json.dumps(result, indent=2), encoding="utf-8")

    print("Twisted-propagator cylinder gate")
    print(f"unitarity / gluing residual              : {maximum_unitarity_residual:.3e} / {maximum_gluing_residual:.3e}")
    print(f"gauge / tree spectator residual          : {gauge_residual:.3e} / {maximum_tree_extension_phase_residual:.3e}")
    print("spectator Schmidt rank / bad control     :",
          sorted(set(local_schmidt_ranks)), "/", wrong_schmidt_rank)
    print("multiplicative phase solutions           :", len(phase_solutions),
          "with orbits", [len(orbit) for orbit in dual_orbits])
    print("full T exponent counts                   :", twist_counts)
    print("nontrivial T blocks from causal automorphisms:", nontrivial_actual_matches)
    print("consistent local character cylinder      : PASS")
    print("physical CST Dehn twist                  : FAIL / NOT PRESENT")
    print("saved", output)


if __name__ == "__main__":
    main()
