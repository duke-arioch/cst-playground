"""Equivariant dual cohomology and minimal memory for shared-edge diamonds.

The naive local self-pairings of two shared-edge Z3 cycles have rank one even
though H1 has rank two.  This script resolves whether that is a coordinate
problem or a physical obstruction:

1. classify every strict cycle-exchange-equivariant dual L with L C = I2;
2. quotient representatives by vertex-charge reads (rowspace of incidence);
3. determine whether one protected M2 can faithfully carry Z3^2 observables;
4. audit the minimal Fibonacci-native enlargement, one tube-right qubit per
   independent minimal cycle, with product trine backreaction instruments.
"""

from __future__ import annotations

import contextlib
import io
import itertools
import json
import runpy
from pathlib import Path

import numpy as np


HERE = Path(__file__).resolve().parent
with contextlib.redirect_stdout(io.StringIO()):
    homology = runpy.run_path(str(HERE / "overlapping_diamond_homology.py"))
    backreaction = runpy.run_path(
        str(HERE / "cst_fibonacci_backreaction_instrument.py")
    )

MOD = 3
INCIDENCE = homology["INCIDENCE"]
CYCLE_A = homology["CYCLE_A"] % MOD
CYCLE_B = homology["CYCLE_B"] % MOD
CYCLES = np.column_stack((CYCLE_A, CYCLE_B))
mod_rank = homology["mod_rank"]
charges = homology["charges"]
ROTATION = backreaction["ROTATION"]
I2 = backreaction["I2"]
right_kraus_at_sharpness = backreaction["right_kraus_at_sharpness"]
trine_effects = backreaction["trine_effects"]
mutual_information = backreaction["mutual_information"]
max_abs = backreaction["max_abs"]
TOL = 5e-11

# Edge exchange induced by the only nontrivial poset automorphism:
# (2,3) <-> (4,5), while the shared 0<1 edge is fixed.
EDGE_SWAP = np.array([0, 4, 5, 6, 1, 2, 3], dtype=int)


def swap_row(row):
    return np.asarray(row, dtype=int)[EDGE_SWAP] % MOD


def dual_values(dual, edges):
    return tuple(int(x) for x in (dual @ np.asarray(edges, dtype=int)) % MOD)


def rowspace_member(row, matrix=INCIDENCE):
    return mod_rank(np.vstack((matrix, np.asarray(row, dtype=int))), MOD) == mod_rank(matrix, MOD)


def qubit_adjoint_kernel(character_a, character_b):
    delta = (np.asarray(character_b) - np.asarray(character_a)) % MOD
    return tuple(
        h for h in itertools.product(range(MOD), repeat=2)
        if int(delta @ np.asarray(h)) % MOD == 0
    )


def swap_qubits():
    operator = np.zeros((4, 4), dtype=complex)
    for a in range(2):
        for b in range(2):
            operator[2 * b + a, 2 * a + b] = 1.0
    return operator


def cp_map_distance(operator_a, operator_b):
    va = operator_a.reshape(-1)
    vb = operator_b.reshape(-1)
    return max_abs(np.outer(va, va.conj()) - np.outer(vb, vb.conj()))


def main():
    print("=== equivariant dual-cohomology classification ===")
    cycle_swap_residual = max_abs(
        np.column_stack((swap_row(CYCLE_A), swap_row(CYCLE_B)))
        - np.column_stack((CYCLE_B, CYCLE_A))
    )
    solutions = []
    for row_a in itertools.product(range(MOD), repeat=7):
        row_a = np.array(row_a, dtype=int)
        if int(row_a @ CYCLE_A) % MOD != 1:
            continue
        if int(row_a @ CYCLE_B) % MOD != 0:
            continue
        row_b = swap_row(row_a)
        dual = np.vstack((row_a, row_b)) % MOD
        if not np.array_equal((dual @ CYCLES) % MOD, np.eye(2, dtype=int)):
            raise AssertionError("cycle exchange did not complete the dual")
        if not np.array_equal(swap_row(row_b), row_a):
            raise AssertionError("dual is not strictly exchange equivariant")
        solutions.append(dual)

    support_weights = [int(np.count_nonzero(dual[0])) for dual in solutions]
    minimum_support = min(support_weights)
    sparse = [dual for dual, weight in zip(solutions, support_weights)
              if weight == minimum_support]
    canonical = next(
        dual for dual in sparse
        if np.array_equal(dual[0], np.array([0, 0, 0, 1, 0, 0, 0]))
    )
    incidence_rank = mod_rank(INCIDENCE, MOD)
    cohomologous = all(
        rowspace_member((dual[row] - canonical[row]) % MOD)
        for dual in solutions for row in range(2)
    )
    strict_equivariance = all(
        np.array_equal(swap_row(dual[0]), dual[1])
        and np.array_equal(swap_row(dual[1]), dual[0])
        for dual in solutions
    )
    print("cycle-swap residual                       : %.0f" %
          cycle_swap_residual)
    print("strict equivariant dual representatives   : %d" % len(solutions))
    print("minimum row support / sparse representatives: %d / %d" %
          (minimum_support, len(sparse)))
    print("representative L=[e23;e45]:\n%s" % canonical)
    print("all representatives differ by charge reads: %s" % cohomologous)
    print("strict exchange equivariance               : %s" %
          strict_equivariance)
    if cycle_swap_residual > 0 or len(solutions) != 3 ** 5:
        raise AssertionError("equivariant dual solution count is wrong")
    if minimum_support != 1 or len(sparse) != 3:
        raise AssertionError("sparse dual classification changed")
    if not cohomologous or not strict_equivariance:
        raise AssertionError("dual cohomology class is not canonical")

    print("\n=== complete fixed-charge coordinate test ===")
    configurations = tuple(itertools.product(range(MOD), repeat=7))
    joint = set()
    fibres = {}
    for edges in configurations:
        q = charges(edges)
        t = dual_values(canonical, edges)
        joint.add((q, t))
        fibres.setdefault(q, set()).add(t)
    fibre_coordinate_sizes = sorted({len(values) for values in fibres.values()})
    joint_rank = mod_rank(np.vstack((INCIDENCE, canonical)), MOD)
    print("rank(B plus equivariant dual)              : %d / 7" % joint_rank)
    print("joint (charge,dual) reads                  : %d / 2187" % len(joint))
    print("dual coordinate pairs per charge fibre    : %s" %
          fibre_coordinate_sizes)
    if joint_rank != 7 or len(joint) != 2187 or fibre_coordinate_sizes != [9]:
        raise AssertionError("equivariant dual does not resolve fixed-charge H1")

    print("\n=== one-M2 memory theorem ===")
    characters = tuple(itertools.product(range(MOD), repeat=2))
    kernel_sizes = []
    for character_a in characters:
        for character_b in characters:
            kernel_sizes.append(len(qubit_adjoint_kernel(character_a, character_b)))
    best_kernel = min(kernel_sizes)
    faithful_qubit_representations = sum(size == 1 for size in kernel_sizes)

    # Three characters 0, x, y give a faithful M3 adjoint action.
    m3_characters = ((0, 0), (1, 0), (0, 1))
    m3_kernel = []
    for h in itertools.product(range(MOD), repeat=2):
        phases = [int(np.asarray(character) @ np.asarray(h)) % MOD
                  for character in m3_characters]
        if len(set(phases)) == 1:
            m3_kernel.append(h)

    # The Fibonacci-native alternative is two right qubits, one per cycle.
    two_qubit_kernel = []
    for a, b in itertools.product(range(MOD), repeat=2):
        unitary = np.kron(
            np.linalg.matrix_power(ROTATION, a),
            np.linalg.matrix_power(ROTATION, b),
        )
        scalar = np.trace(unitary) / 4.0
        if max_abs(unitary - scalar * np.eye(4)) < TOL:
            two_qubit_kernel.append((a, b))
    print("2D character-pair representations checked : %d" % len(kernel_sizes))
    print("best one-M2 adjoint kernel / faithful count: %d / %d" %
          (best_kernel, faithful_qubit_representations))
    print("faithful M3 adjoint kernel                 : %s" % m3_kernel)
    print("two-qubit adjoint kernel                   : %s" %
          two_qubit_kernel)
    if best_kernel != 3 or faithful_qubit_representations != 0:
        raise AssertionError("one M2 unexpectedly resolves Z3^2")
    if m3_kernel != [(0, 0)] or two_qubit_kernel != [(0, 0)]:
        raise AssertionError("enlarged memory is not faithful")

    print("\n=== Fibonacci-native two-memory sewing ===")
    eta = 1.0 / np.sqrt(2.0)  # illustrative interior point, not derived
    kraus = right_kraus_at_sharpness(eta)
    identity_kraus = np.eye(2, dtype=complex)
    swap = swap_qubits()
    order_residual = 0.0
    cp_order_residual = 0.0
    swap_covariance = 0.0
    joint_kraus = []
    for outcome_a in range(3):
        for outcome_b in range(3):
            on_a = np.kron(kraus[outcome_a], identity_kraus)
            on_b = np.kron(identity_kraus, kraus[outcome_b])
            ab = on_b @ on_a
            ba = on_a @ on_b
            order_residual = max(order_residual, max_abs(ab - ba))
            cp_order_residual = max(cp_order_residual, cp_map_distance(ab, ba))
            product = np.kron(kraus[outcome_a], kraus[outcome_b])
            joint_kraus.append(product)
            swap_covariance = max(
                swap_covariance,
                max_abs(swap @ product @ swap
                        - np.kron(kraus[outcome_b], kraus[outcome_a])),
            )
    joint_tp = max_abs(
        sum(operator.conj().T @ operator for operator in joint_kraus)
        - np.eye(4)
    )

    # Unequal sharpnesses break the automorphism that exchanges the cycles.
    kraus_a = right_kraus_at_sharpness(0.4)
    kraus_b = right_kraus_at_sharpness(0.7)
    unequal_swap_defect = max(
        max_abs(
            swap @ np.kron(kraus_a[a], kraus_b[b]) @ swap
            - np.kron(kraus_a[b], kraus_b[a])
        )
        for a in range(3) for b in range(3)
    )
    print("eta benchmark                            : %.6f" % eta)
    print("outcome Kraus / CP-map order residual     : %.3e / %.3e" %
          (order_residual, cp_order_residual))
    print("joint TP / cycle-swap covariance          : %.3e / %.3e" %
          (joint_tp, swap_covariance))
    print("unequal-eta cycle-swap defect             : %.6f" %
          unequal_swap_defect)
    if max(order_residual, cp_order_residual, joint_tp, swap_covariance) > TOL:
        raise AssertionError("two-memory outcome-resolved sewing failed")
    if unequal_swap_defect < 0.05:
        raise AssertionError("cycle exchange did not force equal eta")

    print("\n=== single-M2 sewing control ===")
    single_cp_defect = 0.0
    single_commutator = 0.0
    for outcome_a in range(3):
        for outcome_b in range(3):
            ab = kraus[outcome_b] @ kraus[outcome_a]
            ba = kraus[outcome_a] @ kraus[outcome_b]
            single_commutator = max(single_commutator, max_abs(ab - ba))
            single_cp_defect = max(single_cp_defect, cp_map_distance(ab, ba))
    eta_grid = np.linspace(0.0, 1.0, 101)
    sewing_etas = []
    for candidate_eta in eta_grid:
        candidate = right_kraus_at_sharpness(float(candidate_eta))
        defect = max(
            cp_map_distance(candidate[b] @ candidate[a],
                            candidate[a] @ candidate[b])
            for a in range(3) for b in range(3)
        )
        if defect < 1e-10:
            sewing_etas.append(float(candidate_eta))
    print("single-M2 Kraus / CP-map defect           : %.6f / %.6f" %
          (single_commutator, single_cp_defect))
    print("single-M2 sewing eta values on grid       : %s" % sewing_etas)
    if min(single_commutator, single_cp_defect) < 0.01:
        raise AssertionError("single M2 unexpectedly sews at nonzero eta")
    if sewing_etas != [0.0]:
        raise AssertionError("single-M2 sewing should force zero backreaction")

    # Product aligned inputs give a product response on all nine homology
    # outcomes, showing that every fixed-charge history is now represented.
    effects = trine_effects(eta)
    projectors = tuple(1.5 * effect for effect in trine_effects(1.0))
    single_response = np.array([
        [np.trace(effect @ state).real for effect in effects]
        for state in projectors
    ])
    joint_information = 2.0 * mutual_information(single_response)
    print("joint fixed-charge outcome count          : 9")
    print("product state-to-H1 mutual information    : %.6f bits" %
          joint_information)

    result = {
        "experiment": "equivariant dual cohomology and minimal shared-edge memory",
        "dual_classification": {
            "strict_equivariant_representatives": len(solutions),
            "minimum_support": minimum_support,
            "sparse_representatives": len(sparse),
            "canonical_representative": canonical.tolist(),
            "all_cohomologous_mod_charge": cohomologous,
            "joint_rank": joint_rank,
            "joint_read_count": len(joint),
        },
        "memory_theorem": {
            "one_m2_best_adjoint_kernel": best_kernel,
            "one_m2_faithful_representations": faithful_qubit_representations,
            "minimum_faithful_matrix_dimension": 3,
            "m3_kernel": m3_kernel,
            "two_qubit_kernel": two_qubit_kernel,
        },
        "two_memory_sewing": {
            "eta_benchmark": eta,
            "kraus_order_residual": order_residual,
            "cp_order_residual": cp_order_residual,
            "joint_tp_residual": joint_tp,
            "cycle_swap_covariance": swap_covariance,
            "unequal_eta_swap_defect": unequal_swap_defect,
            "joint_outcomes": 9,
            "mutual_information_bits": joint_information,
        },
        "single_m2_control": {
            "kraus_commutator": single_commutator,
            "cp_map_order_defect": single_cp_defect,
            "sewing_eta_grid_values": sewing_etas,
        },
        "verdict": (
            "The read obstruction is coordinate, not a loss of H1: a unique "
            "cycle-exchange-equivariant dual cohomology class resolves all nine "
            "histories per fixed charge. The genuine obstruction is memory: one "
            "M2 cannot faithfully carry Z3^2 and outcome sewing forces eta=0. "
            "One Fibonacci tube-right qubit per independent cycle gives exact "
            "outcome-resolved sewing and cycle exchange forces their eta values "
            "to agree, though it does not fix the common value."
        ),
    }
    output = HERE / "overlapping_diamond_dual_memory.json"
    output.write_text(json.dumps(result, indent=2), encoding="utf-8")
    print("\nVERDICT")
    print("The dual read exists uniquely modulo vertex charges and is equivariant under")
    print("cycle exchange.  The real obstruction is one-M2 capacity: it loses one Z3")
    print("direction and nonzero backreaction instruments do not sew on a shared qubit.")
    print("Two Fibonacci tube-right memories, one per H1 generator, sew exactly; the")
    print("causet automorphism forces equal eta but does not select its common value.")
    print("saved", output)
    print("ALL CHECKS PASSED")


if __name__ == "__main__":
    main()
