"""Minimal operator-valued sector forced by the nontrivial support 3-cocycle.

Slanting the Z3^3 associator by the full-top generator gives a projective
multiplier on the support subgroup Z3^2.  For either nonzero orientation its
commutator pairing is nondegenerate, and the twisted group algebra is M3(C).
"""

import itertools
import json
import runpy
from pathlib import Path

import numpy as np


HERE = Path(__file__).resolve().parent
hexagon = runpy.run_path(str(HERE / "support_pointed_hexagon.py"),
                         run_name="support_hexagon_module")
OMEGA = hexagon["pentagon"]["OMEGA"]
TOL = hexagon["TOL"]
MOD = 3
SUPPORT_GROUP = tuple(itertools.product(range(MOD), repeat=2))


def add(left, right):
    return tuple((left[index] + right[index]) % MOD for index in range(2))


def pairing(orientation, left, right):
    form = np.asarray(((0, orientation), (-orientation, 0)), dtype=int) % MOD
    return int(np.asarray(left) @ form @ np.asarray(right)) % MOD


def beta_exponent(orientation, left, right):
    # Slant multiplier beta_F(x,y)=alpha(F,x,y).
    return (-pairing(orientation, left, right)) % MOD


def qutrit_weyl():
    shift = np.zeros((3, 3), dtype=complex)
    for value in range(3):
        shift[(value + 1) % 3, value] = 1.0
    clock = np.diag([OMEGA ** value for value in range(3)])
    return shift, clock


def projective_operator(orientation, element):
    first, second = element
    shift, clock = qutrit_weyl()
    phase = OMEGA ** ((orientation * first * second) % MOD)
    return (phase
            * np.linalg.matrix_power(shift, first)
            @ np.linalg.matrix_power(clock, (-orientation * second) % MOD))


def orientation_audit(orientation):
    cocycle_residual = 0
    cocycle_equations = 0
    projective_residual = 0.0
    for first in SUPPORT_GROUP:
        for second in SUPPORT_GROUP:
            for third in SUPPORT_GROUP:
                left = (
                    beta_exponent(orientation, first, second)
                    + beta_exponent(orientation, add(first, second), third)
                ) % MOD
                right = (
                    beta_exponent(orientation, second, third)
                    + beta_exponent(orientation, first, add(second, third))
                ) % MOD
                cocycle_residual = max(cocycle_residual,
                                        (left - right) % MOD)
                cocycle_equations += 1
            expected = (
                OMEGA ** beta_exponent(orientation, first, second)
                * projective_operator(orientation, add(first, second))
            )
            projective_residual = max(
                projective_residual,
                float(np.max(np.abs(
                    projective_operator(orientation, first)
                    @ projective_operator(orientation, second)
                    - expected
                ))),
            )

    commutator_residual = 0.0
    for left in SUPPORT_GROUP:
        for right in SUPPORT_GROUP:
            operator_left = projective_operator(orientation, left)
            operator_right = projective_operator(orientation, right)
            phase = OMEGA ** pairing(orientation, left, right)
            commutator_residual = max(
                commutator_residual,
                float(np.max(np.abs(
                    operator_left @ operator_right
                    - phase * operator_right @ operator_left
                ))),
            )

    radical = [
        list(left) for left in SUPPORT_GROUP
        if all(pairing(orientation, left, right) == 0
               for right in SUPPORT_GROUP)
    ]
    operator_rows = np.asarray([
        projective_operator(orientation, element).reshape(-1)
        for element in SUPPORT_GROUP
    ])
    twisted_algebra_rank = int(np.linalg.matrix_rank(operator_rows, tol=1e-9))

    shift, clock = qutrit_weyl()
    generator_residual = float(np.max(np.abs(
        clock @ np.linalg.matrix_power(shift, orientation)
        - (OMEGA ** orientation)
          * np.linalg.matrix_power(shift, orientation) @ clock
    )))
    return {
        "orientation": orientation,
        "support_2_cocycle_equations": cocycle_equations,
        "support_2_cocycle_residual": cocycle_residual,
        "projective_representation_residual": projective_residual,
        "projective_commutator_residual": commutator_residual,
        "commutator_radical": radical,
        "commutator_pairing_nondegenerate": radical == [[0, 0]],
        "twisted_group_algebra_matrix_rank": twisted_algebra_rank,
        "qutrit_generator_residual": generator_residual,
        "determinant_dimension_constraint": "dimension is divisible by 3",
        "minimal_irreducible_dimension": 3,
    }


def run_test():
    audits = [orientation_audit(orientation) for orientation in (1, 2)]
    conjugate_multiplier_residual = 0.0
    for first in SUPPORT_GROUP:
        for second in SUPPORT_GROUP:
            beta_one = OMEGA ** beta_exponent(1, first, second)
            beta_two = OMEGA ** beta_exponent(2, first, second)
            conjugate_multiplier_residual = max(
                conjugate_multiplier_residual,
                abs(beta_one.conjugate() - beta_two),
            )
    return {
        "experiment": "twisted qutrit sector from support cocycle slant",
        "support_group": "Z3^2",
        "support_group_order": len(SUPPORT_GROUP),
        "orientation_audits": audits,
        "conjugate_multiplier_residual": conjugate_multiplier_residual,
        "dimension_proof": (
            "If U_P U_Q=omega^j U_Q U_P in dimension d, determinants give "
            "omega^(j d)=1; for j nonzero, 3 divides d. The displayed "
            "qutrit representation attains d=3."
        ),
        "interpretation": (
            "The scalar pointed hexagon obstruction forces a non-pointed "
            "completion. The slant cocycle has a unique three-dimensional "
            "irreducible projective sector, realized by the qutrit Weyl "
            "memory."
        ),
    }


def main():
    result = run_test()
    print("=== twisted qutrit sector ===")
    print("support group order              :", result["support_group_order"])
    for audit in result["orientation_audits"]:
        print("j=%d cocycle/projective/commutator: %d / %.3e / %.3e" %
              (audit["orientation"], audit["support_2_cocycle_residual"],
               audit["projective_representation_residual"],
               audit["projective_commutator_residual"]))
        print("    radical / algebra rank / dmin: %s / %d / %d" %
              (audit["commutator_radical"],
               audit["twisted_group_algebra_matrix_rank"],
               audit["minimal_irreducible_dimension"]))
    print("conjugate multiplier residual    : %.3e" %
          result["conjugate_multiplier_residual"])
    if (any(audit["support_2_cocycle_residual"] != 0
            or audit["projective_representation_residual"] > TOL
            or audit["projective_commutator_residual"] > TOL
            or not audit["commutator_pairing_nondegenerate"]
            or audit["twisted_group_algebra_matrix_rank"] != 9
            or audit["qutrit_generator_residual"] > TOL
            or audit["minimal_irreducible_dimension"] != 3
            for audit in result["orientation_audits"])
            or result["conjugate_multiplier_residual"] > TOL):
        raise AssertionError("twisted qutrit sector audit failed")
    output = HERE / "support_twisted_qutrit_sector.json"
    output.write_text(json.dumps(result, indent=2), encoding="utf-8")
    print("saved", output)


if __name__ == "__main__":
    main()
