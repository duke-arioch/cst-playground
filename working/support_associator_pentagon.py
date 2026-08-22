"""Four-object pentagon for the support-intersection associator.

Geometry: one existing full top A, then four incomparable births--a new full
top F and the three partial supports P01, Q12, R20.  The local colored-braid
defect fixes A_j(F,S,T)=omega^(-Omega_j(S,T) s t).  This script verifies the
legal growth geometry, covariance of M72, uniqueness of the causal-S3
coefficient extension, and the two pentagon paths.
"""

import itertools
import json
import runpy
from pathlib import Path

import numpy as np


HERE = Path(__file__).resolve().parent
weyl = runpy.run_path(str(HERE / "support_weyl_yang_baxter.py"),
                      run_name="support_weyl_module")
mixed = weyl["mixed"]
TRIANGLE = weyl["overlap"]["TRIANGLE"]
PAIR = weyl["overlap"]["PAIR"]
OMEGA = weyl["OMEGA"]
MOD = 3
TOL = weyl["TOL"]


# Vertices b,m0,m1,m2,A,F,P01,Q12,R20.
EDGES = (
    (0, 1), (0, 2), (0, 3),
    (1, 4), (2, 4), (3, 4),
    (1, 5), (2, 5), (3, 5),
    (1, 6), (2, 6),
    (2, 7), (3, 7),
    (3, 8), (1, 8),
)
EVENT_DATA = {
    "F": (5, (6, 7, 8)),
    "P": (6, (9, 10)),
    "Q": (7, (11, 12)),
    "R": (8, (13, 14)),
}
ORDERS = tuple(itertools.permutations(("F", "P", "Q", "R")))


def incidence():
    matrix = np.zeros((9, 15), dtype=int)
    for edge, (source, target) in enumerate(EDGES):
        matrix[source, edge] = -1
        matrix[target, edge] = 1
    return matrix % MOD


def cycle_basis():
    cycles = np.zeros((15, 7), dtype=int)
    paths = (
        ((0, 3), (1, 4)),
        ((1, 4), (2, 5)),
        ((0, 6), (1, 7)),
        ((1, 7), (2, 8)),
        ((0, 9), (1, 10)),
        ((1, 11), (2, 12)),
        ((2, 13), (0, 14)),
    )
    for column, (positive, negative) in enumerate(paths):
        cycles[list(positive), column] = 1
        cycles[list(negative), column] = -1
    return cycles % MOD


INCIDENCE = incidence()
CYCLES = cycle_basis()


def cycle_rank_for(events):
    vertices = {0, 1, 2, 3, 4}
    edges = set(range(6))
    for event in events:
        vertex, new_edges = EVENT_DATA[event]
        vertices.add(vertex)
        edges.update(new_edges)
    submatrix = INCIDENCE[np.ix_(sorted(vertices), sorted(edges))]
    return len(edges) - mixed["base"]["mod_rank"](submatrix)


def solve_cycle_coordinates(vector):
    for coefficients in itertools.product(range(MOD), repeat=7):
        candidate = np.asarray(coefficients, dtype=int)
        if np.array_equal((CYCLES @ candidate) % MOD, vector % MOD):
            return candidate
    raise ValueError("edge vector is outside the displayed cycle span")


def induced_cycle_action(vertex_permutation):
    edge_lookup = {edge: index for index, edge in enumerate(EDGES)}
    edge_action = np.zeros((15, 15), dtype=int)
    for old, (source, target) in enumerate(EDGES):
        mapped = (vertex_permutation[source], vertex_permutation[target])
        edge_action[edge_lookup[mapped], old] = 1
    return np.column_stack([
        solve_cycle_coordinates((edge_action @ CYCLES[:, column]) % MOD)
        for column in range(7)
    ]) % MOD


def product_carrier():
    return tuple(tuple(a + f + p + q + r)
                 for a in TRIANGLE for f in TRIANGLE
                 for p in PAIR for q in PAIR for r in PAIR)


def affine_covariance_witness(carrier, linear):
    original = [tuple(point) for point in carrier]
    original_set = set(original)
    transformed = [tuple((linear @ np.asarray(point, dtype=int)) % MOD)
                   for point in carrier]
    for target in original:
        shift = tuple((np.asarray(transformed[0])
                       - np.asarray(target)) % MOD)
        shifted_back = [tuple((np.asarray(point) - np.asarray(shift)) % MOD)
                        for point in transformed]
        if set(shifted_back) == original_set:
            return tuple(int(value) for value in shift)
    return None


def coefficient_systems():
    """All alternating support coefficients with D3 orientation covariance."""
    systems = []
    reflection = (1, 0, 2)
    for entries in itertools.product(range(MOD), repeat=9):
        coefficients = np.asarray(entries, dtype=int).reshape(3, 3)
        if np.any(np.diag(coefficients) % MOD):
            continue
        if np.any((coefficients + coefficients.T) % MOD):
            continue
        rotation_ok = all(
            coefficients[(left + 1) % 3, (right + 1) % 3]
            == coefficients[left, right]
            for left in range(3) for right in range(3)
        )
        reflection_ok = all(
            coefficients[reflection[left], reflection[right]] % MOD
            == (-coefficients[left, right]) % MOD
            for left in range(3) for right in range(3)
        )
        if rotation_ok and reflection_ok:
            systems.append(coefficients)
    return tuple(systems)


def support_coefficient(orientation):
    supports = (
        np.asarray((1, 0), dtype=int),
        np.asarray((0, 1), dtype=int),
        np.asarray((2, 2), dtype=int),
    )
    form = np.asarray(((0, orientation), (-orientation, 0)), dtype=int) % MOD
    coefficients = np.zeros((3, 3), dtype=int)
    for left in range(3):
        for right in range(3):
            coefficients[left, right] = int(
                -supports[left] @ form @ supports[right]
            ) % MOD
    return coefficients


def associator_phase(coefficients, left_labels, right_labels):
    exponent = int(np.asarray(left_labels, dtype=int)
                   @ coefficients
                   @ np.asarray(right_labels, dtype=int)) % MOD
    return OMEGA ** exponent


def pentagon_audit(coefficients):
    maximum_residual = 0.0
    rows = []
    for partial_p, partial_q, partial_r in itertools.product(range(2), repeat=3):
        p = np.asarray((partial_p, 0, 0), dtype=int)
        q = np.asarray((0, partial_q, 0), dtype=int)
        r = np.asarray((0, 0, partial_r), dtype=int)

        # Upper three-edge path:
        # (((FP)Q)R) -> ((F(PQ))R) -> F((PQ)R) -> F(P(QR)).
        a_f_p_q = associator_phase(coefficients, p, q)
        a_f_pq_r = associator_phase(coefficients, (p + q) % MOD, r)
        a_p_q_r = 1.0  # no full object in the first block
        upper = a_f_p_q * a_f_pq_r * a_p_q_r

        # Lower two-edge path:
        # (((FP)Q)R) -> (FP)(QR) -> F(P(QR)).
        a_fp_q_r = associator_phase(coefficients, q, r)
        a_f_p_qr = associator_phase(coefficients, p, (q + r) % MOD)
        lower = a_fp_q_r * a_f_p_qr
        residual = abs(upper - lower)
        maximum_residual = max(maximum_residual, residual)
        rows.append({
            "labels": [partial_p, partial_q, partial_r],
            "upper_real": float(np.real(upper)),
            "upper_imag": float(np.imag(upper)),
            "lower_real": float(np.real(lower)),
            "lower_imag": float(np.imag(lower)),
            "residual": float(residual),
        })
    return maximum_residual, rows


def group_cocycle_audit(orientation):
    """Exhaust the Z3^3 completion and evaluate its alternating invariant."""
    form = np.asarray(((0, orientation), (-orientation, 0)), dtype=int) % MOD
    group = tuple(itertools.product(range(MOD), repeat=3))

    def add(left, right):
        return tuple((left[index] + right[index]) % MOD for index in range(3))

    def alpha_exponent(first, second, third):
        second_support = np.asarray(second[1:], dtype=int)
        third_support = np.asarray(third[1:], dtype=int)
        return int(-first[0] * second_support @ form @ third_support) % MOD

    maximum_pentagon_exponent = 0
    equations_checked = 0
    for first in group:
        for second in group:
            first_plus_second = add(first, second)
            for third in group:
                second_plus_third = add(second, third)
                for fourth in group:
                    third_plus_fourth = add(third, fourth)
                    upper = (
                        alpha_exponent(second, third, fourth)
                        + alpha_exponent(first, second_plus_third, fourth)
                        + alpha_exponent(first, second, third)
                    ) % MOD
                    lower = (
                        alpha_exponent(first_plus_second, third, fourth)
                        + alpha_exponent(first, second, third_plus_fourth)
                    ) % MOD
                    maximum_pentagon_exponent = max(
                        maximum_pentagon_exponent, (upper - lower) % MOD
                    )
                    equations_checked += 1

    full = (1, 0, 0)
    support_p = (0, 1, 0)
    support_q = (0, 0, 1)
    alternating_invariant = (
        alpha_exponent(full, support_p, support_q)
        + alpha_exponent(support_p, support_q, full)
        + alpha_exponent(support_q, full, support_p)
        - alpha_exponent(full, support_q, support_p)
        - alpha_exponent(support_q, support_p, full)
        - alpha_exponent(support_p, full, support_q)
    ) % MOD
    return {
        "group_order": len(group),
        "pentagon_equations_checked": equations_checked,
        "maximum_pentagon_exponent_residual": maximum_pentagon_exponent,
        "alternating_tricharacter_exponent": alternating_invariant,
        "nontrivial_coboundary_witness": alternating_invariant != 0,
    }


def run_test():
    kernel_residual = mixed["base"]["max_abs"]((INCIDENCE @ CYCLES) % MOD)
    final_cycle_rank = 15 - mixed["base"]["mod_rank"](INCIDENCE)
    order_ranks = {}
    for order in ORDERS:
        prefixes = [order[:length] for length in range(5)]
        order_ranks["".join(order)] = [cycle_rank_for(prefix)
                                        for prefix in prefixes]

    rotation = (0, 2, 3, 1, 4, 5, 7, 8, 6)
    reflection = (0, 3, 2, 1, 4, 5, 7, 6, 8)
    top_swap = (0, 1, 2, 3, 5, 4, 6, 7, 8)
    actions = {
        "middle_rotation": induced_cycle_action(rotation),
        "middle_reflection": induced_cycle_action(reflection),
        "full_top_swap": induced_cycle_action(top_swap),
    }

    carrier = product_carrier()
    carrier_witnesses = {}
    for name, action in actions.items():
        # Project convention: character columns use the inverse induced H1
        # action.  (For the earlier involutions inverse and inverse-transpose
        # happened to give the same carrier verdict.)
        character_action = mixed["base"]["mod_inverse"](action) % MOD
        carrier_witnesses[name] = affine_covariance_witness(
            carrier, character_action
        )

    systems = coefficient_systems()
    local_values = [int(system[0, 1]) for system in systems]
    orientations = []
    for orientation in (0, 1, 2):
        coefficients = support_coefficient(orientation)
        matching = [index for index, system in enumerate(systems)
                    if np.array_equal(system, coefficients)]
        pentagon_residual, pentagon_rows = pentagon_audit(coefficients)
        cohomology = group_cocycle_audit(orientation)
        orientations.append({
            "orientation": orientation,
            "coefficients": coefficients.tolist(),
            "matching_covariant_systems": matching,
            "local_PQ_coefficient": int(coefficients[0, 1]),
            "cyclic_coefficients": [
                int(coefficients[0, 1]),
                int(coefficients[1, 2]),
                int(coefficients[2, 0]),
            ],
            "maximum_pentagon_residual": pentagon_residual,
            "pentagon_rows": pentagon_rows,
            "Z3_cubed_cohomology_audit": cohomology,
        })

    coefficient_one = support_coefficient(1)
    coefficient_two = support_coefficient(2)
    conjugate_phase_residual = 0.0
    for labels_left in itertools.product(range(2), repeat=3):
        for labels_right in itertools.product(range(2), repeat=3):
            conjugate_phase_residual = max(
                conjugate_phase_residual,
                abs(associator_phase(coefficient_one,
                                     labels_left, labels_right).conjugate()
                    - associator_phase(coefficient_two,
                                       labels_left, labels_right)),
            )

    return {
        "experiment": "support associator four-object pentagon",
        "geometry": {
            "vertices": 9,
            "edges": 15,
            "final_cycle_rank": final_cycle_rank,
            "cycle_basis_residual": kernel_residual,
            "birth_orders_checked": len(ORDERS),
            "birth_order_cycle_ranks": order_ranks,
        },
        "carrier": {
            "dimension": len(carrier),
            "affine_rank": mixed["base"]["affine_span_rank"](carrier),
            "factorization": "M3 x M3 x M2 x M2 x M2",
            "covariant": {name: witness is not None
                          for name, witness in carrier_witnesses.items()},
            "affine_shifts": {
                name: list(witness) if witness is not None else None
                for name, witness in carrier_witnesses.items()
            },
        },
        "coefficient_classification": {
            "systems": [system.tolist() for system in systems],
            "count": len(systems),
            "local_PQ_values": local_values,
            "unique_extension_for_each_local_value": (
                sorted(local_values) == [0, 1, 2]
            ),
        },
        "orientation_audits": orientations,
        "conjugate_associator_phase_residual": conjugate_phase_residual,
        "maximum_pentagon_residual": max(
            row["maximum_pentagon_residual"] for row in orientations
        ),
    }


def main():
    result = run_test()
    geometry = result["geometry"]
    carrier = result["carrier"]
    classification = result["coefficient_classification"]
    print("=== support associator pentagon ===")
    print("V / E / H1 rank                    : %d / %d / %d" %
          (geometry["vertices"], geometry["edges"],
           geometry["final_cycle_rank"]))
    print("cycle basis / birth orders          : %.3e / %d" %
          (geometry["cycle_basis_residual"],
           geometry["birth_orders_checked"]))
    print("carrier dimension / affine rank     : %d / %d" %
          (carrier["dimension"], carrier["affine_rank"]))
    print("carrier causal covariances           :", carrier["covariant"])
    print("covariant coefficient systems        :", classification["systems"])
    print("unique extension per local value     :",
          classification["unique_extension_for_each_local_value"])
    for audit in result["orientation_audits"]:
        print("j=%d cyclic coeffs / pentagon         : %s / %.3e" %
              (audit["orientation"], audit["cyclic_coefficients"],
               audit["maximum_pentagon_residual"]))
        print("    Z3^3 equations / alt invariant  : %d / %d" %
              (audit["Z3_cubed_cohomology_audit"]
                    ["pentagon_equations_checked"],
               audit["Z3_cubed_cohomology_audit"]
                    ["alternating_tricharacter_exponent"]))
    print("conjugate associator residual         : %.3e" %
          result["conjugate_associator_phase_residual"])

    valid_orders = all(ranks[0] == 2 and ranks[-1] == 7
                       for ranks in geometry["birth_order_cycle_ranks"].values())
    if (geometry["cycle_basis_residual"] > TOL
            or geometry["birth_orders_checked"] != 24
            or not valid_orders
            or carrier["dimension"] != 72
            or carrier["affine_rank"] != 7
            or not all(carrier["covariant"].values())
            or classification["count"] != 3
            or not classification["unique_extension_for_each_local_value"]
            or any(len(row["matching_covariant_systems"]) != 1
                   for row in result["orientation_audits"])
            or result["maximum_pentagon_residual"] > TOL
            or any(row["Z3_cubed_cohomology_audit"]
                       ["maximum_pentagon_exponent_residual"] != 0
                   for row in result["orientation_audits"])
            or sorted(row["Z3_cubed_cohomology_audit"]
                          ["alternating_tricharacter_exponent"]
                      for row in result["orientation_audits"]) != [0, 1, 2]
            or result["conjugate_associator_phase_residual"] > TOL):
        raise AssertionError("support associator pentagon test failed")
    output = HERE / "support_associator_pentagon.json"
    output.write_text(json.dumps(result, indent=2), encoding="utf-8")
    print("saved", output)


if __name__ == "__main__":
    main()
