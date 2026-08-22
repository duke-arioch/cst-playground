"""Support-intersection Weyl test and colored Yang--Baxter defect.

The two partial cycles P01 and Q12 span the standard two-dimensional middle
branch-difference representation.  Its alternating form is unique up to sign
and reverses under causal reflections.  We realize the two signs by letting P
act with the qutrit clock Z and Q with X^(j q), then compare the two colored
braid routes from F,P,Q to Q,P,F.
"""

import itertools
import json
import runpy
from pathlib import Path

import numpy as np


HERE = Path(__file__).resolve().parent
overlap = runpy.run_path(str(HERE / "overlapping_partial_sewing.py"),
                         run_name="overlapping_partial_module")
mixed = overlap["mixed"]
OMEGA = overlap["OMEGA"]
MOD = 3
TOL = overlap["TOL"]


# On e01,e12: r=(012) is orientation preserving; s=(02) reverses it.
ROTATION = np.asarray(((0, 2), (1, 2)), dtype=int)
REFLECTION = np.asarray(((0, 2), (2, 0)), dtype=int)


def determinant_mod(matrix):
    return int(round(np.linalg.det(matrix))) % MOD


def alternating_pairings():
    pairings = []
    for entries in itertools.product(range(MOD), repeat=4):
        form = np.asarray(entries, dtype=int).reshape(2, 2)
        if np.any(np.diag(form) % MOD):
            continue
        if np.any((form + form.T) % MOD):
            continue
        covariant = True
        for generator in (ROTATION, REFLECTION):
            target = determinant_mod(generator) * form
            if np.any((generator.T @ form @ generator - target) % MOD):
                covariant = False
                break
        if covariant:
            pairings.append(form)
    return tuple(pairings)


def qutrit_weyl():
    shift = np.zeros((3, 3), dtype=complex)
    for value in range(3):
        shift[(value + 1) % 3, value] = 1.0
    clock = np.diag([OMEGA ** value for value in range(3)])
    return shift, clock


def route_operators(orientation, pair_phase_exponents=(0, 0, 0, 0)):
    """Return the two F,P,Q -> Q,P,F colored braid routes.

    F-P crossing contributes Z_F^p, F-Q contributes X_F^(j q), and
    P-Q may carry any label-preserving phase supplied by the four exponents.
    """
    route_left = np.zeros((12, 12), dtype=complex)
    route_right = np.zeros((12, 12), dtype=complex)
    for full in range(3):
        for partial_p in range(2):
            for partial_q in range(2):
                source = (full * 2 + partial_p) * 2 + partial_q
                shifted_full = (full + orientation * partial_q) % MOD
                target = (partial_q * 2 + partial_p) * 3 + shifted_full
                pair_phase = pair_phase_exponents[2 * partial_p + partial_q]

                # s1 s2 s1: cross F-P, then F-Q, then P-Q.
                exponent_left = full * partial_p + pair_phase
                # s2 s1 s2: cross P-Q, then F-Q, then shifted F-P.
                exponent_right = (pair_phase
                                  + shifted_full * partial_p)
                route_left[target, source] = OMEGA ** (exponent_left % MOD)
                route_right[target, source] = OMEGA ** (exponent_right % MOD)
    return route_left, route_right


def associator(orientation):
    diagonal = []
    for full in range(3):
        for partial_p in range(2):
            for partial_q in range(2):
                diagonal.append(
                    OMEGA ** ((-orientation * partial_p * partial_q) % MOD)
                )
    return np.diag(diagonal)


def orientation_audit(orientation):
    shift, clock = qutrit_weyl()
    shifted = np.linalg.matrix_power(shift, orientation)
    weyl_residual = mixed["base"]["max_abs"](
        clock @ shifted - (OMEGA ** orientation) * shifted @ clock
    )

    route_left, route_right = route_operators(orientation)
    raw_yang_baxter_residual = mixed["base"]["max_abs"](
        route_left - route_right
    )
    defect = route_right.conj().T @ route_left
    expected_associator = associator(orientation)
    defect_residual = mixed["base"]["max_abs"](
        defect - expected_associator
    )
    repaired_residual = mixed["base"]["max_abs"](
        route_left - route_right @ expected_associator
    )
    unitarity_residual = max(
        mixed["base"]["max_abs"](
            route.conj().T @ route - np.eye(12)
        )
        for route in (route_left, route_right)
    )

    phase_search = []
    for exponents in itertools.product(range(MOD), repeat=4):
        candidate_left, candidate_right = route_operators(
            orientation, exponents
        )
        phase_search.append(mixed["base"]["max_abs"](
            candidate_left - candidate_right
        ))

    eigenvalues = np.linalg.eigvals(defect)
    multiplicities = {
        "one": int(sum(abs(value - 1.0) < 1e-9 for value in eigenvalues)),
        "omega": int(sum(abs(value - OMEGA) < 1e-9 for value in eigenvalues)),
        "omega2": int(sum(abs(value - OMEGA ** 2) < 1e-9
                          for value in eigenvalues)),
    }
    return {
        "orientation": orientation,
        "support_pairing": orientation,
        "weyl_residual": weyl_residual,
        "raw_colored_yang_baxter_residual": raw_yang_baxter_residual,
        "defect_associator_residual": defect_residual,
        "associator_repaired_residual": repaired_residual,
        "unitarity_residual": unitarity_residual,
        "pairwise_diagonal_phases_searched": len(phase_search),
        "minimum_pairwise_phase_residual": min(phase_search),
        "maximum_pairwise_phase_residual": max(phase_search),
        "defect_spectrum_multiplicities": multiplicities,
    }


def run_test():
    forms = alternating_pairings()
    form_entries = [form.tolist() for form in forms]
    nonzero = [form for form in forms if np.any(form % MOD)]
    support_p = np.asarray((1, 0), dtype=int)
    support_q = np.asarray((0, 1), dtype=int)
    pairings = [int(support_p @ form @ support_q) % MOD
                for form in nonzero]

    rotation_determinant = determinant_mod(ROTATION)
    reflection_determinant = determinant_mod(REFLECTION)
    generator_residual = max(
        int(np.max(np.abs((np.linalg.matrix_power(ROTATION, 3)
                           - np.eye(2, dtype=int)) % MOD))),
        int(np.max(np.abs((np.linalg.matrix_power(REFLECTION, 2)
                           - np.eye(2, dtype=int)) % MOD))),
    )

    audits = [orientation_audit(orientation) for orientation in (0, 1, 2)]
    defect_one = associator(1)
    defect_two = associator(2)
    conjugate_defect_residual = mixed["base"]["max_abs"](
        defect_one.conj() - defect_two
    )

    return {
        "experiment": "support-intersection Weyl colored Yang-Baxter test",
        "support_space": {
            "field": "Z3",
            "rotation": ROTATION.tolist(),
            "reflection": REFLECTION.tolist(),
            "rotation_determinant": rotation_determinant,
            "reflection_determinant": reflection_determinant,
            "generator_order_residual": generator_residual,
            "twisted_covariant_alternating_forms": form_entries,
            "nonzero_form_count": len(nonzero),
            "P_Q_pairings": pairings,
        },
        "orientation_audits": audits,
        "conjugate_defect_residual": conjugate_defect_residual,
        "interpretation": (
            "The two nonzero incidence-orientation sectors yield conjugate "
            "projective colored braid defects. No context-independent "
            "label-preserving P-Q phase repairs them; a three-object "
            "associator is required."
        ),
    }


def main():
    result = run_test()
    support = result["support_space"]
    print("=== support-intersection Weyl test ===")
    print("rotation / reflection determinant : %d / %d" %
          (support["rotation_determinant"],
           support["reflection_determinant"]))
    print("twisted alternating forms         :",
          support["twisted_covariant_alternating_forms"])
    print("nonzero P-Q pairings              :", support["P_Q_pairings"])
    for audit in result["orientation_audits"]:
        print("j=%d Weyl/raw-YB/repaired          : %.3e / %.6e / %.3e" %
              (audit["orientation"], audit["weyl_residual"],
               audit["raw_colored_yang_baxter_residual"],
               audit["associator_repaired_residual"]))
        print("    pair-phase min / defect spec  : %.6e / %s" %
              (audit["minimum_pairwise_phase_residual"],
               audit["defect_spectrum_multiplicities"]))
    print("conjugate defect residual         : %.3e" %
          result["conjugate_defect_residual"])

    nonzero_audits = [audit for audit in result["orientation_audits"]
                      if audit["orientation"] != 0]
    if (support["generator_order_residual"] != 0
            or support["nonzero_form_count"] != 2
            or sorted(support["P_Q_pairings"]) != [1, 2]
            or max(audit["weyl_residual"] for audit in nonzero_audits) > TOL
            or min(audit["raw_colored_yang_baxter_residual"]
                   for audit in nonzero_audits) < 1.0
            or max(audit["defect_associator_residual"]
                   for audit in nonzero_audits) > TOL
            or max(audit["associator_repaired_residual"]
                   for audit in nonzero_audits) > TOL
            or min(audit["minimum_pairwise_phase_residual"]
                   for audit in nonzero_audits) < 1.0
            or result["conjugate_defect_residual"] > TOL):
        raise AssertionError("support Weyl/Yang-Baxter test failed")
    output = HERE / "support_weyl_yang_baxter.json"
    output.write_text(json.dumps(result, indent=2), encoding="utf-8")
    print("saved", output)


if __name__ == "__main__":
    main()
