"""Exact finite gate for the remaining positive-history weights.

This deliberately separates:
  (i) CSG law couplings t_k,
  (ii) natural-order / missing-sector weights conditional on a fixed causet,
  (iii) positive diagonal states on the bounded newborn carrier.

The test is finite and combinatorial.  It imports the already-certified raw carrier
construction only to recover its carrier and causal affine actions.
"""

from __future__ import annotations

import importlib.util
import itertools
import json
import math
from pathlib import Path

import numpy as np


HERE = Path(__file__).resolve().parent
RAW_PATH = HERE / "support_raw_boundary_Q_lift_gate.py"
OUT_PATH = HERE / "support_history_weight_classification_gate.json"


def load_module(path: Path, name: str):
    spec = importlib.util.spec_from_file_location(name, path)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"cannot load {path}")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def adjacent_swap_gate(items):
    orders = list(itertools.permutations(items))
    index = {order: i for i, order in enumerate(orders)}
    edges = set()
    for order in orders:
        i = index[order]
        for position in range(len(order) - 1):
            swapped = list(order)
            swapped[position], swapped[position + 1] = (
                swapped[position + 1],
                swapped[position],
            )
            j = index[tuple(swapped)]
            edges.add(tuple(sorted((i, j))))

    incidence = np.zeros((len(edges), len(orders)), dtype=float)
    for row, (i, j) in enumerate(sorted(edges)):
        incidence[row, i] = 1.0
        incidence[row, j] = -1.0
    rank = int(np.linalg.matrix_rank(incidence))
    return {
        "birth_count": len(items),
        "natural_order_count": len(orders),
        "adjacent_swap_edge_count": len(edges),
        "diamond_constraint_rank": rank,
        "solution_nullity": len(orders) - rank,
        "normalized_order_weight": 1.0 / len(orders),
    }, orders


def lambda_coefficients(varpi: int, m: int, max_k: int):
    coeffs = []
    for k in range(max_k + 1):
        if m <= k <= varpi:
            coeffs.append(math.comb(varpi - m, k - m))
        else:
            coeffs.append(0)
    return coeffs


def permutation_from_matrix(matrix):
    matrix = np.asarray(matrix)
    permutation = []
    for column in range(matrix.shape[1]):
        nonzero = np.flatnonzero(np.abs(matrix[:, column]) > 0.5)
        if len(nonzero) != 1:
            raise AssertionError("not a permutation matrix")
        permutation.append(int(nonzero[0]))
    return tuple(permutation)


def generated_orbits(size, generators):
    unseen = set(range(size))
    orbits = []
    while unseen:
        seed = min(unseen)
        orbit = {seed}
        frontier = [seed]
        while frontier:
            point = frontier.pop()
            for generator in generators:
                image = generator[point]
                if image not in orbit:
                    orbit.add(image)
                    frontier.append(image)
        unseen.difference_update(orbit)
        orbits.append(sorted(orbit))
    return sorted(orbits, key=lambda orbit: (len(orbit), orbit[0]))


def carrier_orbit_gate(raw):
    carrier = [tuple(int(x) for x in point) for point in raw.product_carrier()]
    carrier_set = set(carrier)
    size = len(carrier)

    # First certify whether the carrier has any nontrivial affine translation
    # stabilizer.  If not, each admissible affine lift of a given linear causal
    # action is unique, so the orbit census is not a witness-choice artifact.
    shifts = list(itertools.product(range(3), repeat=7))
    translation_stabilizers = []
    for shift in shifts:
        shifted = {
            tuple((point[i] - shift[i]) % 3 for i in range(7))
            for point in carrier
        }
        if shifted == carrier_set:
            translation_stabilizers.append(shift)

    named_actions = (
        "middle_rotation",
        "middle_reflection",
        "full_top_swap",
    )
    generators = []
    for name in named_actions:
        matrix, _ = raw.carrier_permutation(name)
        generators.append(permutation_from_matrix(matrix))

    orbits = generated_orbits(size, generators)
    orbit_masses = np.arange(1, len(orbits) + 1, dtype=float)
    orbit_masses /= np.sum(orbit_masses)
    invariant_weights = np.zeros(size, dtype=float)
    for mass, orbit in zip(orbit_masses, orbits):
        invariant_weights[orbit] = mass / len(orbit)
    invariance_residual = max(
        float(np.max(np.abs(invariant_weights[list(generator)] - invariant_weights)))
        for generator in generators
    )
    return {
        "carrier_size": size,
        "translation_stabilizer_size": len(translation_stabilizers),
        "translation_stabilizers": [list(shift) for shift in translation_stabilizers],
        "causal_generator_count": len(generators),
        "orbit_count": len(orbits),
        "orbit_sizes": [len(orbit) for orbit in orbits],
        "normalized_invariant_diagonal_state_dimension": len(orbits) - 1,
        "transitive": len(orbits) == 1,
        "unequal_orbit_mass_control": [float(x) for x in orbit_masses],
        "unequal_orbit_mass_invariance_residual": invariance_residual,
    }


def main():
    raw = load_module(RAW_PATH, "raw_q_gate_for_weight_classification")

    five_gate, five_orders = adjacent_swap_gate(("A", "F", "P", "Q", "R"))
    four_gate, four_orders = adjacent_swap_gate(("F", "P", "Q", "R"))

    last_counts_five = {
        label: sum(order[-1] == label for order in five_orders)
        for label in ("A", "F", "P", "Q", "R")
    }
    last_counts_four = {
        label: sum(order[-1] == label for order in four_orders)
        for label in ("F", "P", "Q", "R")
    }

    # Full supports have (varpi,m)=(4,3), partial supports (3,2).
    full_coeffs = lambda_coefficients(4, 3, 4)
    partial_coeffs = lambda_coefficients(3, 2, 4)
    percolation_examples = []
    for x in (0.25, 0.5, 1.0, 2.0):
        t = [x**k for k in range(5)]
        full = sum(c * value for c, value in zip(full_coeffs, t))
        partial = sum(c * value for c, value in zip(partial_coeffs, t))
        denominator = 2.0 * full + 3.0 * partial
        percolation_examples.append(
            {
                "x": x,
                "full_weight": full,
                "partial_weight": partial,
                "full_to_partial_ratio": full / partial,
                "next_birth_full_type_probability": 2.0 * full / denominator,
                "next_birth_partial_type_probability": 3.0 * partial / denominator,
            }
        )

    q_coefficients = {
        "conditioned_four_sector_weights": {
            label: last_counts_four[label] / len(four_orders)
            for label in last_counts_four
        },
        "reduced_shape_weights": {
            "missing_full_F": last_counts_four["F"] / len(four_orders),
            "missing_one_of_PQR": sum(last_counts_four[x] for x in "PQR")
            / len(four_orders),
        },
        "reduced_Q_amplitudes": {
            "missing_full_F": math.sqrt(last_counts_four["F"] / len(four_orders)),
            "missing_one_of_PQR": math.sqrt(
                sum(last_counts_four[x] for x in "PQR") / len(four_orders)
            ),
        },
        "unconditioned_five_sector_weights": {
            label: last_counts_five[label] / len(five_orders)
            for label in last_counts_five
        },
    }

    payload_gate = carrier_orbit_gate(raw)

    result = {
        "premortem": {
            "claim_scope": "classification, not selection, of three distinct weight layers",
            "falsifiers": [
                "diamond equations have nullity greater than one on a fixed final causet",
                "the Q coefficients disagree with exact missing-sector counts",
                "positive CSG coupling families do not vary the full/partial ratio",
                "the certified causal affine action is transitive on the newborn carrier",
            ],
        },
        "conditional_natural_orders": {
            "five_birth_completion": five_gate,
            "four_birth_conditioned_completion": four_gate,
            "interpretation": (
                "Adjacent-swap diamonds generate the full natural-order graph. "
                "DGC therefore leaves one common conditional weight, fixed by normalization."
            ),
        },
        "Q_branch_counting": q_coefficients,
        "CSG_law_layer": {
            "full_signature": {"varpi": 4, "m": 3, "lambda_coefficients_t0_to_t4": full_coeffs},
            "partial_signature": {
                "varpi": 3,
                "m": 2,
                "lambda_coefficients_t0_to_t4": partial_coeffs,
            },
            "symbolic": {
                "full_weight": "t_3 + t_4",
                "partial_weight": "t_2 + t_3",
                "common_fixed-final-causet_numerator": "(t_3+t_4)^2 (t_2+t_3)^3",
            },
            "positive_transitive_percolation_examples": percolation_examples,
            "selected_by_BC_and_DGC": False,
            "interpretation": (
                "BC and DGC constrain transition weights to the CSG lambda form but retain "
                "the nonnegative coupling sequence t_k. This is local law freedom, not an "
                "extra probability for each history."
            ),
        },
        "newborn_payload_state_layer": payload_gate,
        "classification": {
            "fixed_law": (
                "Once the CSG coupling sequence and any decorated response kernel are fixed, "
                "history probabilities are products of transitions; there is no independent p_h per history."
            ),
            "forced": [
                "uniform natural-order weights conditional on a fixed final causet",
                "five raw missing-sector weights 1/5",
                "four conditioned missing-sector weights 1/4",
                "reduced Q squared coefficients 1/4 and 3/4",
            ],
            "not_forced": [
                "the CSG coupling sequence t_k",
                "constant-total decorated response-kernel orbit values",
                "the automorphism-invariant positive newborn payload state across distinct carrier orbits",
                "the durable global evaluation-state parameter t in K_t",
            ],
        },
    }

    OUT_PATH.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
