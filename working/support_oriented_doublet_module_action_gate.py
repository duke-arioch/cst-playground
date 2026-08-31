"""Module-action completion of the conditional oriented-doublet cap bridge.

The braided hexagon failed because the completed-cap observer was treated as
an interchangeable object of the twisted history category.  This gate tests
the weaker structure actually required by append-like growth: a left module
category for Vec_G^alpha, G=Z3^3.

The module orbit is X=G/H=Z3 with H=ker(g -> g_F).  Since the certified
type-III cocycle is identically trivial on H, this is an admissible transitive
module orbit.  A three-state orthogonal module/provenance register is retained
in the archive; it is not hidden on the nonorthogonal frame rays.  The gate
constructs an explicit module associator and exhausts its pentagon.
"""

from __future__ import annotations

import itertools
import json
from pathlib import Path

import numpy as np

from support_frame_povm_projective_tower_gate import frame_parent
from support_postprocessed_projective_descent_gate import permutation_representation
from support_two_cycle_shared_pair_descent_gate import max_abs


HERE = Path(__file__).resolve().parent
OUT = HERE / "support_oriented_doublet_module_action_gate.json"
ASSOCIATOR_JSON = HERE / "support_associator_pentagon.json"
BRIDGE_JSON = HERE / "support_oriented_doublet_frame_weyl_bridge_gate.json"
MIXED_JSON = HERE / "support_frame_weyl_mixed_coherence_gate.json"
MOD = 3
OMEGA = np.exp(2.0j * np.pi / MOD)
TOL = 1.0e-9
GROUP = tuple(itertools.product(range(MOD), repeat=3))


def add(left, right):
    return tuple((left[index] + right[index]) % MOD for index in range(3))


def wedge(left, right):
    return int(left[1] * right[2] - left[2] * right[1]) % MOD


def associator_exponent(orientation, first, second, third):
    return int(-orientation * first[0] * wedge(second, third)) % MOD


def beta_exponent(first, second):
    f0, f1, f2 = first
    s0, s1, s2 = second
    return int(
        -f0 * f1 * s2
        + f0 * f2 * s1
        - f1 * s0 * s2
        + f2 * s0 * s1
    ) % MOD


def module_exponent(orientation, module_label, first, second):
    """Exponent of the module associator m_(first,second,label)."""
    return int(
        -module_label * wedge(first, second)
        + orientation * beta_exponent(first, second)
    ) % MOD


def module_shift(orientation, group_element):
    return int(orientation * group_element[0]) % MOD


def module_pentagon_audit():
    maximum_phase_residual = 0.0
    maximum_operator_residual = 0.0
    maximum_control_residual = 0.0
    nonzero_associators = 0
    failures = []
    equations = 0
    for orientation in (1, 2):
        for module_label in range(MOD):
            for first in GROUP:
                for second in GROUP:
                    first_second = add(first, second)
                    for third in GROUP:
                        second_third = add(second, third)
                        upper = (
                            module_exponent(
                                orientation,
                                module_label,
                                first_second,
                                third,
                            )
                            + module_exponent(
                                orientation,
                                (
                                    module_label
                                    + module_shift(orientation, third)
                                ) % MOD,
                                first,
                                second,
                            )
                        ) % MOD
                        lower = (
                            associator_exponent(
                                orientation, first, second, third
                            )
                            + module_exponent(
                                orientation,
                                module_label,
                                first,
                                second_third,
                            )
                            + module_exponent(
                                orientation,
                                module_label,
                                second,
                                third,
                            )
                        ) % MOD
                        residual = abs(OMEGA ** upper - OMEGA ** lower)
                        maximum_phase_residual = max(
                            maximum_phase_residual, float(residual)
                        )
                        control_residual = abs(
                            1.0
                            - OMEGA ** associator_exponent(
                                orientation, first, second, third
                            )
                        )
                        maximum_control_residual = max(
                            maximum_control_residual,
                            float(control_residual),
                        )
                        nonzero_associators += int(
                            module_exponent(
                                orientation,
                                module_label,
                                first,
                                second,
                            )
                            != 0
                        )
                        equations += 1
                        if upper != lower and len(failures) < 8:
                            failures.append({
                                "orientation": orientation,
                                "module_label": module_label,
                                "first": first,
                                "second": second,
                                "third": third,
                                "upper": upper,
                                "lower": lower,
                            })
    for orientation in (1, 2):
        for first in GROUP:
            for second in GROUP:
                first_second = add(first, second)
                first_second_module = module_phase_matrix(
                    orientation, first, second
                )
                for third in GROUP:
                    shift = shift_matrix(module_shift(orientation, third))
                    upper = (
                        module_phase_matrix(
                            orientation, first_second, third
                        )
                        @ shift.conj().T
                        @ first_second_module
                        @ shift
                    )
                    lower = (
                        OMEGA ** associator_exponent(
                            orientation, first, second, third
                        )
                        * module_phase_matrix(
                            orientation, first, add(second, third)
                        )
                        @ module_phase_matrix(
                            orientation, second, third
                        )
                    )
                    maximum_operator_residual = max(
                        maximum_operator_residual, max_abs(upper - lower)
                    )
    return {
        "equations": equations,
        "maximum_phase_residual": maximum_phase_residual,
        "maximum_operator_residual": maximum_operator_residual,
        "maximum_strict_control_residual": maximum_control_residual,
        "nonzero_associator_evaluations": nonzero_associators,
        "failures": failures,
    }


def normalized_functionals():
    representatives = []
    for functional in GROUP[1:]:
        first_nonzero = next(value for value in functional if value)
        inverse = 1 if first_nonzero == 1 else 2
        normalized = tuple((inverse * value) % MOD for value in functional)
        if normalized not in representatives:
            representatives.append(normalized)
    return tuple(representatives)


def rank_mod(matrix):
    work = np.asarray(matrix, dtype=int).copy() % MOD
    row = 0
    for column in range(work.shape[1]):
        pivot = next(
            (candidate for candidate in range(row, work.shape[0])
             if work[candidate, column] % MOD),
            None,
        )
        if pivot is None:
            continue
        work[[row, pivot]] = work[[pivot, row]]
        work[row] = (work[row] * pow(int(work[row, column]), -1, MOD)) % MOD
        for candidate in range(work.shape[0]):
            if candidate != row and work[candidate, column] % MOD:
                work[candidate] = (
                    work[candidate]
                    - work[candidate, column] * work[row]
                ) % MOD
        row += 1
        if row == work.shape[0]:
            break
    return row


def stabilizer_coboundary_audit(functional, orientation=1):
    subgroup = tuple(
        element for element in GROUP
        if sum(functional[index] * element[index] for index in range(3)) % MOD == 0
    )
    index = {element: position for position, element in enumerate(subgroup)}
    variable_count = len(subgroup) ** 2
    rows = []
    rhs = []
    for first in subgroup:
        for second in subgroup:
            for third in subgroup:
                row = np.zeros(variable_count, dtype=int)

                def position(left, right):
                    return index[left] * len(subgroup) + index[right]

                row[position(add(first, second), third)] += 1
                row[position(first, second)] += 1
                row[position(first, add(second, third))] -= 1
                row[position(second, third)] -= 1
                rows.append(row % MOD)
                rhs.append(
                    associator_exponent(orientation, first, second, third)
                )
    zero = (0, 0, 0)
    for element in subgroup:
        for left, right in ((zero, element), (element, zero)):
            row = np.zeros(variable_count, dtype=int)
            row[index[left] * len(subgroup) + index[right]] = 1
            rows.append(row)
            rhs.append(0)
    coefficient = np.asarray(rows, dtype=int) % MOD
    target = np.asarray(rhs, dtype=int).reshape(-1, 1) % MOD
    rank = rank_mod(coefficient)
    augmented_rank = rank_mod(np.hstack((coefficient, target)))
    pointwise_trivial = all(value == 0 for value in rhs[: len(subgroup) ** 3])
    return {
        "functional": functional,
        "subgroup_size": len(subgroup),
        "coefficient_rank": rank,
        "augmented_rank": augmented_rank,
        "coboundary_exists": rank == augmented_rank,
        "restriction_is_pointwise_trivial": pointwise_trivial,
    }


def shift_matrix(shift):
    matrix = np.zeros((MOD, MOD), dtype=complex)
    for label in range(MOD):
        matrix[(label + shift) % MOD, label] = 1.0
    return matrix


def module_phase_matrix(orientation, first, second):
    return np.diag([
        OMEGA ** module_exponent(orientation, label, first, second)
        for label in range(MOD)
    ])


def sector_action(orientation, group_element, cap_rotation):
    shift = module_shift(orientation, group_element)
    phase = OMEGA ** (orientation * group_element[0])
    return phase * np.kron(
        shift_matrix(shift),
        np.linalg.matrix_power(cap_rotation, shift),
    )


def doublet_block(plus, minus):
    zeros = np.zeros_like(plus)
    return np.block([[plus, zeros], [zeros, minus]])


def operator_audit():
    frame = frame_parent(3, 0.9)
    cap_rotation = permutation_representation(
        frame["rays"], (1, 2, 0)
    ).astype(complex)
    cap_reflection = permutation_representation(
        frame["rays"], (0, 2, 1)
    ).astype(complex)
    provenance_reflection = shift_matrix(0).copy()
    provenance_reflection[:] = 0.0
    for label in range(MOD):
        provenance_reflection[(-label) % MOD, label] = 1.0
    sector_reflection = np.kron(provenance_reflection, cap_reflection)
    zeros9 = np.zeros((9, 9), dtype=complex)
    reflection = np.block([
        [zeros9, sector_reflection],
        [sector_reflection, zeros9],
    ])
    identity18 = np.eye(18, dtype=complex)
    maximum_unitarity = 0.0
    maximum_action_composition = 0.0
    maximum_reflection = 0.0
    maximum_module_reflection = 0.0
    maximum_effect_covariance = 0.0
    maximum_effect_commutator = 0.0
    maximum_bridge_recovery = 0.0

    doubled_effects = []
    for effect in frame["effects"]:
        sector_effect = np.kron(np.eye(3), effect)
        doubled_effects.append(doublet_block(sector_effect, sector_effect))

    for first in GROUP:
        plus = sector_action(1, first, cap_rotation)
        minus = sector_action(2, first, cap_rotation)
        action = doublet_block(plus, minus)
        maximum_unitarity = max(
            maximum_unitarity,
            max_abs(action.conj().T @ action - identity18),
        )
        maximum_reflection = max(
            maximum_reflection,
            max_abs(reflection @ action.conj() @ reflection.T - action),
        )
        for cap in range(3):
            transformed = action @ doubled_effects[cap + 1] @ action.conj().T
            plus_expected = np.kron(
                np.eye(3), frame["effects"][(cap + first[0]) % 3 + 1]
            )
            minus_expected = np.kron(
                np.eye(3), frame["effects"][(cap - first[0]) % 3 + 1]
            )
            expected = doublet_block(plus_expected, minus_expected)
            maximum_effect_covariance = max(
                maximum_effect_covariance, max_abs(transformed - expected)
            )
            maximum_effect_commutator = max(
                maximum_effect_commutator,
                float(np.linalg.norm(
                    action @ doubled_effects[cap + 1]
                    - doubled_effects[cap + 1] @ action,
                    ord=2,
                )),
            )
        for second in GROUP:
            second_action = doublet_block(
                sector_action(1, second, cap_rotation),
                sector_action(2, second, cap_rotation),
            )
            combined = add(first, second)
            combined_action = doublet_block(
                sector_action(1, combined, cap_rotation),
                sector_action(2, combined, cap_rotation),
            )
            maximum_action_composition = max(
                maximum_action_composition,
                max_abs(action @ second_action - combined_action),
            )
            plus_module = np.kron(
                module_phase_matrix(1, first, second), np.eye(3)
            )
            minus_module = np.kron(
                module_phase_matrix(2, first, second), np.eye(3)
            )
            module_operator = doublet_block(plus_module, minus_module)
            maximum_module_reflection = max(
                maximum_module_reflection,
                max_abs(
                    reflection @ module_operator.conj() @ reflection.T
                    - module_operator
                ),
            )

    for partial_charge, full_charge in itertools.product(range(MOD), repeat=2):
        group_element = (full_charge, 0, 0)
        plus_cap = (
            OMEGA ** full_charge
            * np.linalg.matrix_power(cap_rotation, full_charge)
        )
        minus_cap = (
            OMEGA ** (-full_charge % MOD)
            * np.linalg.matrix_power(cap_rotation.T, full_charge)
        )
        powered = doublet_block(
            np.linalg.matrix_power(plus_cap, partial_charge),
            np.linalg.matrix_power(minus_cap, partial_charge),
        )
        exponent = (partial_charge * full_charge) % MOD
        expected = doublet_block(
            OMEGA ** exponent * np.linalg.matrix_power(cap_rotation, exponent),
            OMEGA ** (-exponent % MOD)
            * np.linalg.matrix_power(cap_rotation.T, exponent),
        )
        maximum_bridge_recovery = max(
            maximum_bridge_recovery, max_abs(powered - expected)
        )

    return {
        "maximum_unitarity_residual": maximum_unitarity,
        "maximum_action_composition_residual": maximum_action_composition,
        "maximum_antiunitary_reflection_residual": maximum_reflection,
        "maximum_module_associator_reflection_residual": maximum_module_reflection,
        "maximum_cap_effect_covariance_residual": maximum_effect_covariance,
        "maximum_cap_effect_commutator_norm": maximum_effect_commutator,
        "maximum_previous_bridge_recovery_residual": maximum_bridge_recovery,
    }


def main():
    associator_source = json.loads(ASSOCIATOR_JSON.read_text(encoding="utf-8"))
    bridge_source = json.loads(BRIDGE_JSON.read_text(encoding="utf-8"))
    mixed_source = json.loads(MIXED_JSON.read_text(encoding="utf-8"))
    pentagon = module_pentagon_audit()
    operators = operator_audit()
    stabilizers = [
        stabilizer_coboundary_audit(functional)
        for functional in normalized_functionals()
    ]
    chosen = next(
        row for row in stabilizers if row["functional"] == (1, 0, 0)
    )
    admissible_count = sum(row["coboundary_exists"] for row in stabilizers)
    pointwise_count = sum(
        row["restriction_is_pointwise_trivial"] for row in stabilizers
    )
    oriented_audits = {
        row["orientation"]: row
        for row in associator_source["orientation_audits"]
    }
    support_pentagon = max(
        oriented_audits[orientation]["maximum_pentagon_residual"]
        for orientation in (1, 2)
    )

    gates = {
        "input_associator_and_oriented_bridge_certificates_pass": (
            bridge_source["all_gates_pass"] and support_pentagon < TOL
        ),
        "chosen_rank_three_module_orbit_has_pointwise_trivial_stabilizer_restriction": (
            chosen["subgroup_size"] == 9
            and chosen["restriction_is_pointwise_trivial"]
            and chosen["coboundary_exists"]
        ),
        "explicit_module_associator_is_nontrivial_and_normalized": (
            pentagon["nonzero_associator_evaluations"] > 0
            and all(
                module_exponent(orientation, label, zero, element) == 0
                and module_exponent(orientation, label, element, zero) == 0
                for orientation in (1, 2)
                for label in range(MOD)
                for element in GROUP
                for zero in ((0, 0, 0),)
            )
        ),
        "module_pentagon_closes_on_every_label_triple": (
            pentagon["equations"] == 2 * 3 * 27 ** 3
            and pentagon["maximum_phase_residual"] < TOL
            and pentagon["maximum_operator_residual"] < TOL
            and not pentagon["failures"]
        ),
        "strict_module_associator_control_retains_the_type_III_obstruction": (
            abs(
                pentagon["maximum_strict_control_residual"] - np.sqrt(3.0)
            ) < TOL
        ),
        "archive_module_action_is_unitary_composable_and_reflection_covariant": (
            operators["maximum_unitarity_residual"] < TOL
            and operators["maximum_action_composition_residual"] < TOL
            and operators["maximum_antiunitary_reflection_residual"] < TOL
            and operators["maximum_module_associator_reflection_residual"] < TOL
        ),
        "module_action_moves_cap_effects_nontrivially_and_covariantly": (
            operators["maximum_cap_effect_covariance_residual"] < TOL
            and operators["maximum_cap_effect_commutator_norm"] > 100 * TOL
        ),
        "cap_action_recovers_the_previous_oriented_doublet_bridge": (
            operators["maximum_previous_bridge_recovery_residual"] < TOL
        ),
        "same_carrier_control_is_correctly_rejected_by_the_prior_commutant_theorem": (
            mixed_source["all_gates_pass"]
            and all(
                row["S_n_and_all_cap_effects_commutant_dimension"] == 1
                for row in mixed_source["carrier_commutant_rows"]
            )
        ),
    }
    gates = {name: bool(value) for name, value in gates.items()}
    payload = {
        "gate": "conditional oriented-doublet archive module action",
        "verdict": (
            "the type-III history associator admits a nonfactorizing, reflection-"
            "covariant module action on a three-state archive orbit; the braided "
            "obstruction is avoided by an explicit module associator, at the price "
            "of a retained orthogonal provenance register"
        ),
        "scope": (
            "G=Z3^3 completed-support history category, the two certified "
            "orientation sectors, and the non-null oriented three-cap frame; "
            "the Z3 module/provenance organization is conditional bridge data, "
            "and arbitrary causets plus the public null branch remain open"
        ),
        "construction": {
            "module_orbit": "X=G/ker(g_F)=Z3",
            "history_action": "q -> q + j*g_F in orientation sector j=1,2",
            "cap_action": "omega^(j*g_F) C^(j*g_F)",
            "module_associator_exponent": (
                "mu_j(q;g,h)=-q*(g1*h2-g2*h1)+j*beta(g,h) mod 3"
            ),
            "beta": (
                "-g0*g1*h2+g0*g2*h1-g1*h0*h2+g2*h0*h1"
            ),
            "categorical_price": (
                "one orthogonal Z3 module label retained in the durable archive; "
                "it cannot be hidden on the same frame carrier while preserving "
                "all cap effects"
            ),
        },
        "premortem": [
            {"check": "1. Analytical test first", "status": "CLEAN", "note": "the stabilizer criterion and an explicit F3 cochain replace a fitted search"},
            {"check": "2. Observable well-defined", "status": "CLEAN", "note": "module pentagon, cap-effect covariance, reflection, and archive price are separately audited"},
            {"check": "3. Smuggled assumptions", "status": "CLEAN", "note": "the Z3 module/provenance orbit is named conditional bridge data, not bare CST"},
            {"check": "4. Physical vs artifact", "status": "CLEAN", "note": "all group/module labels are intrinsic finite records and every label triple is exhausted"},
            {"check": "5. Effect size", "status": "CLEAN", "note": "closure is exact modulo F3 and the strict control fails by sqrt(3)"},
            {"check": "6. Simplest alternative", "status": "CLEAN", "note": "the same-carrier alternative is excluded by the prior effect-commutant theorem"},
            {"check": "7. Falsifiability", "status": "CLEAN", "note": "one failed module-pentagon equation or reflection/cap covariance residual rejects this construction"},
        ],
        "module_pentagon_audit": pentagon,
        "operator_audit": operators,
        "rank_three_stabilizer_audit": {
            "projective_functionals_tested": len(stabilizers),
            "admissible_coboundary_restrictions": admissible_count,
            "pointwise_trivial_restrictions": pointwise_count,
            "rows": stabilizers,
        },
        "gates": gates,
        "all_gates_pass": all(gates.values()),
    }
    OUT.write_text(json.dumps(payload, indent=2), encoding="utf-8")
    print("=== ORIENTED-DOUBLET ARCHIVE MODULE ACTION ===")
    print(
        "module pentagon / strict control: "
        f"{pentagon['maximum_phase_residual']:.3e} "
        f"(operator {pentagon['maximum_operator_residual']:.3e}) / "
        f"{pentagon['maximum_strict_control_residual']:.6f}"
    )
    print(
        "action/reflection/module-reflection: "
        f"{operators['maximum_action_composition_residual']:.3e} / "
        f"{operators['maximum_antiunitary_reflection_residual']:.3e} / "
        f"{operators['maximum_module_associator_reflection_residual']:.3e}"
    )
    print(
        "cap covariance / cap commutator: "
        f"{operators['maximum_cap_effect_covariance_residual']:.3e} / "
        f"{operators['maximum_cap_effect_commutator_norm']:.6f}"
    )
    print(
        "rank-three stabilizers admissible / pointwise trivial: "
        f"{admissible_count}/{len(stabilizers)} / "
        f"{pointwise_count}/{len(stabilizers)}"
    )
    print(f"gates: {sum(gates.values())}/{len(gates)}")
    print(f"all gates pass: {all(gates.values())}")
    print(f"wrote {OUT}")


if __name__ == "__main__":
    main()
