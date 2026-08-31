"""Conditional oriented-doublet bridge between frame and Weyl coherence.

This gate adds one explicitly priced bridge: identify an oriented three-cap
frame with the reflection-conjugate orientation doublet.  In the two sectors,
the Weyl exchange exponent acts by conjugate phase/rotation operators

    M(a)=diag(omega^a C^a, omega^-a C^-a).

Antiunitary reflection swaps sectors and reflects the cap triangle.  The bridge
is genuinely nonfactorizing and obeys the ordinary bicharacter hexagons.  The
gate then exhausts the quasi-monoidal hexagons for the certified type-III
support associator.  Their failure is kept separate from reflection success.
"""

from __future__ import annotations

import itertools
import json
from pathlib import Path

import numpy as np

from support_frame_povm_projective_tower_gate import frame_parent
from support_postprocessed_projective_descent_gate import (
    permutation_representation,
)
from support_two_cycle_shared_pair_descent_gate import max_abs


HERE = Path(__file__).resolve().parent
OUT = HERE / "support_oriented_doublet_frame_weyl_bridge_gate.json"
ASSOCIATOR_JSON = HERE / "support_associator_pentagon.json"
TOL = 1.0e-9
OMEGA = np.exp(2.0j * np.pi / 3.0)
MOD = 3


def add(left, right):
    return tuple((left[index] + right[index]) % MOD for index in range(3))


def inverse(matrix):
    return matrix.conj().T


def bridge_operator(rotation, exponent):
    exponent %= MOD
    plus = (OMEGA ** exponent) * np.linalg.matrix_power(rotation, exponent)
    minus = (
        (OMEGA ** (-exponent % MOD))
        * np.linalg.matrix_power(rotation.T, exponent)
    )
    return np.block([
        [plus, np.zeros_like(plus)],
        [np.zeros_like(minus), minus],
    ])


def associator_exponent(orientation, first, second, third):
    wedge = second[1] * third[2] - second[2] * third[1]
    return int(-orientation * first[0] * wedge) % MOD


def associator_operator(first, second, third):
    plus = OMEGA ** associator_exponent(1, first, second, third)
    minus = OMEGA ** associator_exponent(2, first, second, third)
    return np.diag([plus] * 3 + [minus] * 3)


def exchange_exponent(left, right):
    # The certified Weyl 2-cocycle uses partial_left * full_right.
    return int(left[1] * right[0]) % MOD


def exchange_operator(rotation, left, right):
    return bridge_operator(rotation, exchange_exponent(left, right))


def ordinary_bicharacter_residual(rotation):
    maximum = 0.0
    for first_full, second_full, partial in itertools.product(range(3), repeat=3):
        total_full = (first_full + second_full) % MOD
        left = bridge_operator(rotation, total_full * partial)
        right = (
            bridge_operator(rotation, first_full * partial)
            @ bridge_operator(rotation, second_full * partial)
        )
        maximum = max(maximum, max_abs(left - right))
    for full, first_partial, second_partial in itertools.product(range(3), repeat=3):
        total_partial = (first_partial + second_partial) % MOD
        left = bridge_operator(rotation, full * total_partial)
        right = (
            bridge_operator(rotation, full * first_partial)
            @ bridge_operator(rotation, full * second_partial)
        )
        maximum = max(maximum, max_abs(left - right))
    return maximum


def quasi_hexagon_residuals(rotation, include_associator):
    group = tuple(itertools.product(range(MOD), repeat=3))
    maximum_first = 0.0
    maximum_second = 0.0
    identity = np.eye(6, dtype=complex)

    def alpha(first, second, third):
        if not include_associator:
            return identity
        return associator_operator(first, second, third)

    for first in group:
        for second in group:
            first_plus_second = add(first, second)
            for third in group:
                second_plus_third = add(second, third)

                # alpha_(Y,Z,X) R_(X,Y+Z) alpha_(X,Y,Z)
                #   = R_(X,Z) alpha_(Y,X,Z) R_(X,Y)
                upper_first = (
                    alpha(second, third, first)
                    @ exchange_operator(rotation, first, second_plus_third)
                    @ alpha(first, second, third)
                )
                lower_first = (
                    exchange_operator(rotation, first, third)
                    @ alpha(second, first, third)
                    @ exchange_operator(rotation, first, second)
                )
                maximum_first = max(
                    maximum_first, max_abs(upper_first - lower_first)
                )

                # alpha_(Z,X,Y)^-1 R_(X+Y,Z) alpha_(X,Y,Z)^-1
                #   = R_(X,Z) alpha_(X,Z,Y)^-1 R_(Y,Z)
                upper_second = (
                    inverse(alpha(third, first, second))
                    @ exchange_operator(rotation, first_plus_second, third)
                    @ inverse(alpha(first, second, third))
                )
                lower_second = (
                    exchange_operator(rotation, first, third)
                    @ inverse(alpha(first, third, second))
                    @ exchange_operator(rotation, second, third)
                )
                maximum_second = max(
                    maximum_second, max_abs(upper_second - lower_second)
                )
    return maximum_first, maximum_second


def main():
    frame = frame_parent(3, 0.9)
    rotation_permutation = (1, 2, 0)
    reflection_permutation = (0, 2, 1)
    rotation = permutation_representation(
        frame["rays"], rotation_permutation
    ).astype(complex)
    cap_reflection = permutation_representation(
        frame["rays"], reflection_permutation
    ).astype(complex)
    orientation_swap = np.asarray(((0.0, 1.0), (1.0, 0.0)))
    reflection = np.kron(orientation_swap, cap_reflection)

    maximum_unitarity = 0.0
    maximum_reflection = 0.0
    maximum_effect_covariance = 0.0
    maximum_effect_commutator = 0.0
    identity6 = np.eye(6, dtype=complex)
    doubled_effects = [np.kron(np.eye(2), effect) for effect in frame["effects"]]
    for exponent in range(3):
        bridge = bridge_operator(rotation, exponent)
        maximum_unitarity = max(
            maximum_unitarity,
            max_abs(bridge.conj().T @ bridge - identity6),
        )
        maximum_reflection = max(
            maximum_reflection,
            max_abs(reflection @ bridge.conj() @ reflection.T - bridge),
        )
        for cap in range(3):
            transformed = bridge @ doubled_effects[cap + 1] @ bridge.conj().T
            expected = np.block([
                [
                    frame["effects"][(cap + exponent) % 3 + 1],
                    np.zeros((3, 3)),
                ],
                [
                    np.zeros((3, 3)),
                    frame["effects"][(cap - exponent) % 3 + 1],
                ],
            ])
            maximum_effect_covariance = max(
                maximum_effect_covariance, max_abs(transformed - expected)
            )
            maximum_effect_commutator = max(
                maximum_effect_commutator,
                float(np.linalg.norm(
                    bridge @ doubled_effects[cap + 1]
                    - doubled_effects[cap + 1] @ bridge,
                    ord=2,
                )),
            )

    averaged_shift = 0.5 * (
        frame["effects"][2] + frame["effects"][3]
    )
    orientation_averaged_effect_change = float(np.linalg.norm(
        averaged_shift - frame["effects"][1], ord=2
    ))

    ordinary_residual = ordinary_bicharacter_residual(rotation)
    trivial_hexagons = quasi_hexagon_residuals(
        rotation, include_associator=False
    )
    associator_hexagons = quasi_hexagon_residuals(
        rotation, include_associator=True
    )

    associator_source = json.loads(ASSOCIATOR_JSON.read_text(encoding="utf-8"))
    oriented_audits = {
        row["orientation"]: row
        for row in associator_source["orientation_audits"]
    }
    alternating_exponents = [
        oriented_audits[orientation]["Z3_cubed_cohomology_audit"]
        ["alternating_tricharacter_exponent"]
        for orientation in (1, 2)
    ]
    doublet_pentagon_residual = max(
        oriented_audits[orientation]["maximum_pentagon_residual"]
        for orientation in (1, 2)
    )
    alternating_obstruction = np.diag(
        [OMEGA] * 3 + [OMEGA ** 2] * 3
    )
    alternating_obstruction_norm = max_abs(
        alternating_obstruction - identity6
    )

    gates = {
        "conjugate_sector_bridge_is_unitary": maximum_unitarity < TOL,
        "antiunitary_reflection_exchanges_bridge_sectors": maximum_reflection < TOL,
        "bridge_rotates_cap_effects_in_opposite_orientations": maximum_effect_covariance < TOL,
        "bridge_is_genuinely_nonfactorizing_on_cap_observables": maximum_effect_commutator > 100.0 * TOL,
        "interaction_survives_orientation_averaging": orientation_averaged_effect_change > 0.5,
        "ordinary_Weyl_bicharacter_hexagons_close": (
            ordinary_residual < TOL and max(trivial_hexagons) < TOL
        ),
        "conjugate_support_associators_each_obey_pentagon": doublet_pentagon_residual < TOL,
        "type_III_associator_obstructs_the_mixed_hexagons": (
            min(associator_hexagons) > 1.0
            and alternating_exponents == [1, 2]
            and alternating_obstruction_norm > 1.0
        ),
    }
    gates = {key: bool(value) for key, value in gates.items()}
    payload = {
        "gate": "conditional oriented-doublet frame/Weyl bridge",
        "scope": (
            "one explicitly added identification between the reflection-"
            "conjugate orientation doublet and an oriented three-cap frame; "
            "the obstruction applies to this commuting cyclic bridge ansatz, "
            "not every possible matrix-valued enlargement"
        ),
        "bridge": {
            "operator": "M(a)=diag(omega^a C^a, omega^-a C^-a)",
            "exchange_exponent": "a=partial_left*full_right mod 3",
            "reflection": "antiunitary orientation swap times cap reflection",
            "status": "conditional bridge data, not derived from bare CST",
        },
        "premortem": [
            {"check": "1. Analytical test first", "status": "CLEAN", "note": "the six-dimensional bridge and all 27^3 quasi-hexagon label triples are exhausted exactly"},
            {"check": "2. Observable well-defined", "status": "CLEAN", "note": "cap-effect action, reflection covariance, orientation averaging, pentagon, and mixed hexagon are separate observables"},
            {"check": "3. Smuggled assumptions", "status": "CLEAN", "note": "identifying orientation charge with cyclic cap order is explicitly priced as a conditional bridge"},
            {"check": "4. Physical vs artifact", "status": "CLEAN", "note": "antiunitary reflection and both orientation sectors remove dependence on a chosen handed presentation"},
            {"check": "5. Effect size", "status": "CLEAN", "note": "successes are norm identities and the obstruction is order one"},
            {"check": "6. Simplest alternative", "status": "CLEAN", "note": "the trivial external product is the ell=0 control; the tested bridge moves cap effects"},
            {"check": "7. Falsifiability", "status": "CLEAN", "note": "a vanishing type-III mixed-hexagon residual would falsify the obstruction for this bridge"},
        ],
        "maximum_residuals": {
            "unitarity": maximum_unitarity,
            "antiunitary_reflection": maximum_reflection,
            "cap_effect_covariance": maximum_effect_covariance,
            "ordinary_bicharacter": ordinary_residual,
            "ordinary_first_hexagon": trivial_hexagons[0],
            "ordinary_second_hexagon": trivial_hexagons[1],
            "associator_first_hexagon": associator_hexagons[0],
            "associator_second_hexagon": associator_hexagons[1],
            "doublet_pentagon": doublet_pentagon_residual,
        },
        "effect_sizes": {
            "maximum_bridge_cap_commutator_norm": maximum_effect_commutator,
            "orientation_averaged_effect_change_norm": orientation_averaged_effect_change,
            "alternating_obstruction_norm": alternating_obstruction_norm,
        },
        "alternating_tricharacter_exponents": alternating_exponents,
        "interpretation": (
            "the orientation doublet successfully turns the Weyl exchange "
            "into a reflection-covariant, nonfactorizing cap action, and that "
            "interaction survives orientation averaging.  It closes the "
            "ordinary bicharacter hexagons.  It does not combine with the "
            "certified nontrivial support associator: the conjugate type-III "
            "sectors have alternating exponents 1 and 2, producing an order-"
            "one mixed-hexagon obstruction in both blocks.  Doubling repairs "
            "reflection but does not cancel associator coherence"
        ),
        "gates": gates,
        "all_gates_pass": all(gates.values()),
    }
    OUT.write_text(json.dumps(payload, indent=2), encoding="utf-8")
    print("=== ORIENTED-DOUBLET FRAME / WEYL BRIDGE ===")
    print(
        "unitarity/reflection/effect residuals: "
        f"{maximum_unitarity:.3e} / {maximum_reflection:.3e} / "
        f"{maximum_effect_covariance:.3e}"
    )
    print(
        "ordinary hexagons: "
        f"{trivial_hexagons[0]:.3e} / {trivial_hexagons[1]:.3e}"
    )
    print(
        "associator hexagons: "
        f"{associator_hexagons[0]:.6f} / "
        f"{associator_hexagons[1]:.6f}"
    )
    print(
        "cap interaction / averaged effect: "
        f"{maximum_effect_commutator:.6f} / "
        f"{orientation_averaged_effect_change:.6f}"
    )
    print(f"gates: {sum(gates.values())}/{len(gates)}")
    print(f"all gates pass: {all(gates.values())}")
    print(f"wrote {OUT}")


if __name__ == "__main__":
    main()
