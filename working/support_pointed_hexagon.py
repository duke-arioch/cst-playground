"""Pointed braided-hexagon feasibility for the certified Z3^3 associator.

For a scalar braiding c(x,y)=omega^r(x,y), the two hexagons become linear
equations for r.  Their left sides have exchange symmetries that provide a
compact inconsistency certificate for the two nonzero orientation sectors.
"""

import itertools
import json
import runpy
from pathlib import Path

import numpy as np


HERE = Path(__file__).resolve().parent
pentagon = runpy.run_path(str(HERE / "support_associator_pentagon.py"),
                          run_name="support_pentagon_module")
MOD = 3
TOL = pentagon["TOL"]


GROUP = tuple(itertools.product(range(MOD), repeat=3))
ZERO = (0, 0, 0)
FULL = (1, 0, 0)
SUPPORT_P = (0, 1, 0)
SUPPORT_Q = (0, 0, 1)


def add(left, right):
    return tuple((left[index] + right[index]) % MOD for index in range(3))


def alpha_exponent(orientation, first, second, third):
    form = np.asarray(((0, orientation), (-orientation, 0)), dtype=int) % MOD
    second_support = np.asarray(second[1:], dtype=int)
    third_support = np.asarray(third[1:], dtype=int)
    return int(-first[0] * second_support @ form @ third_support) % MOD


def first_hexagon_rhs(orientation, first, second, third):
    """r(x,y+z)-r(x,y)-r(x,z)."""
    return (
        alpha_exponent(orientation, second, first, third)
        - alpha_exponent(orientation, first, second, third)
        - alpha_exponent(orientation, second, third, first)
    ) % MOD


def second_hexagon_rhs(orientation, first, second, third):
    """r(x+y,z)-r(x,z)-r(y,z)."""
    return (
        alpha_exponent(orientation, first, second, third)
        + alpha_exponent(orientation, third, first, second)
        - alpha_exponent(orientation, first, third, second)
    ) % MOD


def scalar_hexagon_residual(orientation, braiding_exponent):
    maximum = 0
    equations = 0
    for first in GROUP:
        for second in GROUP:
            first_plus_second = add(first, second)
            for third in GROUP:
                second_plus_third = add(second, third)
                left_one = (
                    braiding_exponent[(first, second_plus_third)]
                    - braiding_exponent[(first, second)]
                    - braiding_exponent[(first, third)]
                ) % MOD
                left_two = (
                    braiding_exponent[(first_plus_second, third)]
                    - braiding_exponent[(first, third)]
                    - braiding_exponent[(second, third)]
                ) % MOD
                maximum = max(
                    maximum,
                    (left_one - first_hexagon_rhs(
                        orientation, first, second, third
                    )) % MOD,
                    (left_two - second_hexagon_rhs(
                        orientation, first, second, third
                    )) % MOD,
                )
                equations += 2
    return maximum, equations


def orientation_audit(orientation):
    first_violations = []
    second_violations = []
    triples_checked = 0
    for first in GROUP:
        for second in GROUP:
            for third in GROUP:
                rhs_first = first_hexagon_rhs(
                    orientation, first, second, third
                )
                rhs_first_swapped = first_hexagon_rhs(
                    orientation, first, third, second
                )
                if rhs_first != rhs_first_swapped:
                    first_violations.append((first, second, third,
                                             rhs_first, rhs_first_swapped))

                rhs_second = second_hexagon_rhs(
                    orientation, first, second, third
                )
                rhs_second_swapped = second_hexagon_rhs(
                    orientation, second, first, third
                )
                if rhs_second != rhs_second_swapped:
                    second_violations.append((first, second, third,
                                              rhs_second,
                                              rhs_second_swapped))
                triples_checked += 1

    generator_rhs = {
        "F_P_Q": first_hexagon_rhs(
            orientation, FULL, SUPPORT_P, SUPPORT_Q
        ),
        "F_Q_P": first_hexagon_rhs(
            orientation, FULL, SUPPORT_Q, SUPPORT_P
        ),
    }
    feasible = not first_violations and not second_violations

    # The zero sector has the explicit symmetric bicharacter r=0 solution.
    explicit_solution_residual = None
    explicit_solution_equations = 0
    if orientation == 0:
        zero_braiding = {(first, second): 0
                          for first in GROUP for second in GROUP}
        explicit_solution_residual, explicit_solution_equations = (
            scalar_hexagon_residual(orientation, zero_braiding)
        )

    def compact(violation):
        if not violation:
            return None
        first, second, third, rhs, swapped = violation[0]
        return {
            "first": list(first),
            "second": list(second),
            "third": list(third),
            "rhs": rhs,
            "swapped_rhs": swapped,
        }

    return {
        "orientation": orientation,
        "triples_checked": triples_checked,
        "first_hexagon_exchange_violations": len(first_violations),
        "second_hexagon_exchange_violations": len(second_violations),
        "first_hexagon_example": compact(first_violations),
        "second_hexagon_example": compact(second_violations),
        "generator_first_hexagon_rhs": generator_rhs,
        "scalar_braiding_feasible": feasible,
        "explicit_zero_solution_residual": explicit_solution_residual,
        "explicit_zero_solution_equations": explicit_solution_equations,
    }


def run_test():
    audits = [orientation_audit(orientation) for orientation in (0, 1, 2)]
    return {
        "experiment": "pointed scalar braided-hexagon feasibility",
        "group": "Z3^3",
        "group_order": len(GROUP),
        "unknown_scalar_braiding_entries": len(GROUP) ** 2,
        "total_hexagon_equations": 2 * len(GROUP) ** 3,
        "orientation_audits": audits,
        "compact_certificate": (
            "For x=F, {y,z}={P,Q}, the first-hexagon left side is "
            "symmetric in y,z, while its two right sides are +j and -j."
        ),
        "scope": (
            "This excludes scalar pointed braidings. The qutrit Weyl "
            "crossings are operator-valued and require a non-pointed fusion "
            "completion before categorical hexagons are defined."
        ),
    }


def main():
    result = run_test()
    print("=== pointed scalar hexagon feasibility ===")
    print("group order / scalar R entries     : %d / %d" %
          (result["group_order"], result["unknown_scalar_braiding_entries"]))
    print("hexagon equations represented      : %d" %
          result["total_hexagon_equations"])
    for audit in result["orientation_audits"]:
        print("j=%d H1/H2 exchange violations      : %d / %d" %
              (audit["orientation"],
               audit["first_hexagon_exchange_violations"],
               audit["second_hexagon_exchange_violations"]))
        print("    generator RHS F,P,Q / F,Q,P : %d / %d; feasible=%s" %
              (audit["generator_first_hexagon_rhs"]["F_P_Q"],
               audit["generator_first_hexagon_rhs"]["F_Q_P"],
               audit["scalar_braiding_feasible"]))
    trivial = result["orientation_audits"][0]
    nonzero = result["orientation_audits"][1:]
    if (trivial["explicit_zero_solution_residual"] != 0
            or trivial["explicit_zero_solution_equations"]
               != result["total_hexagon_equations"]
            or not trivial["scalar_braiding_feasible"]
            or any(row["scalar_braiding_feasible"] for row in nonzero)
            or any(row["generator_first_hexagon_rhs"]["F_P_Q"]
                   == row["generator_first_hexagon_rhs"]["F_Q_P"]
                   for row in nonzero)):
        raise AssertionError("pointed hexagon feasibility audit failed")
    output = HERE / "support_pointed_hexagon.json"
    output.write_text(json.dumps(result, indent=2), encoding="utf-8")
    print("saved", output)


if __name__ == "__main__":
    main()
