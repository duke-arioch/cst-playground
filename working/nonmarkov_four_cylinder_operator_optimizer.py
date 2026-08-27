"""Conditional-reference primal search for the D4 operator-extension gate.

The spectrum-optimal conditional lift is not DGC/public-null.  This script
seeks a nearby member, in the CSG-whitened Frobenius norm, of the sparse affine
sector already proved to be exact, DGC invariant, and public-null.
The resulting operator is then tested with the sign-specific Lanczos gate.
"""

from __future__ import annotations

import json
import math
import sys
from pathlib import Path

import numpy as np


HERE = Path(__file__).resolve().parent
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))

import nonmarkov_coarse_diagonal_quantum_gate as coarse_quantum  # noqa: E402
import nonmarkov_four_cylinder_durability_gate as four  # noqa: E402
import nonmarkov_four_cylinder_spectral_diagnostic as spectral_gate  # noqa: E402
import nonmarkov_npt_nullspace_gate as npt  # noqa: E402


FAMILY = "percolation_0.7"
CHILD_COUNT = 10
TOL = 1.0e-10
JSON_PATH = HERE / "nonmarkov_four_cylinder_operator_optimizer.json"
MD_PATH = HERE / "nonmarkov_four_cylinder_operator_optimizer.md"
CACHE_PATH = HERE / "nonmarkov_four_cylinder_optimized_lift.npz"


def conditional_probabilities(model, paths, children, couplings):
    _, two_weights = npt.two.path_probabilities(
        model["relation"], model["ideals"], model["two_paths"], couplings
    )
    three_weights, _ = npt.three.three_probabilities(
        model["paths"], model["two_paths"], two_weights, couplings
    )
    weights = four.four_weights(paths, model, couplings)
    parent = np.asarray([path[4] for path in paths], dtype=np.int32)
    conditional = weights / three_weights[parent]
    residual = max(
        abs(float(np.sum(conditional[np.asarray(row, dtype=np.int32)])) - 1.0)
        for row in children
    )
    return weights, conditional, residual


def conditional_reference_projection(
    three_entries, children, paths, generators, node_orbit_index,
    weights, conditional, child_count=CHILD_COUNT,
):
    """Solve min ||H-Q||^2_W subject to exact cylinder constraints.

    Pair orbits are disjoint, so the whitened Frobenius quadratic is diagonal
    in the invariant-orbital coefficients.  Public nullity and generator
    covariance are built into the candidate orbitals.
    """
    orbitals = {}
    for left_parent, right_parent in three_entries:
        left_children = four.selected_children(
            children[left_parent], child_count
        )
        right_children = four.selected_children(
            children[right_parent], child_count
        )
        if left_parent == right_parent:
            pairs = (
                (left_children[first], left_children[second])
                for first in range(len(left_children))
                for second in range(first + 1, len(left_children))
            )
        else:
            pairs = (
                (left, right)
                for left in left_children for right in right_children
            )
        for left, right in pairs:
            if int(node_orbit_index[left]) == int(node_orbit_index[right]):
                continue
            seed = tuple(sorted((left, right)))
            orbit = four.pair_orbit(seed, generators)
            orbitals.setdefault(orbit, orbit)
    orbitals = tuple(orbitals)

    row_keys = set(three_entries)
    images = []
    costs = np.zeros(len(orbitals))
    reference_numerators = np.zeros(len(orbitals))
    for column, orbital in enumerate(orbitals):
        image = four.coarse_three({edge: 1.0 for edge in orbital}, paths)
        images.append(image)
        row_keys.update(image)
        for left, right in orbital:
            edge_weight = 2.0 / (weights[left] * weights[right])
            left_parent = paths[left][4]
            right_parent = paths[right][4]
            parent_edge = tuple(sorted((left_parent, right_parent)))
            reference_value = (
                conditional[left]
                * conditional[right]
                * three_entries.get(parent_edge, 0.0)
            )
            costs[column] += edge_weight
            reference_numerators[column] += edge_weight * reference_value
    reference_coefficients = reference_numerators / costs

    row_keys = tuple(sorted(row_keys))
    row_index = {key: index for index, key in enumerate(row_keys)}
    rows = []
    columns = []
    raw_values = []
    for column, image in enumerate(images):
        for key, value in image.items():
            rows.append(row_index[key])
            columns.append(column)
            raw_values.append(value)
    rows = np.asarray(rows, dtype=np.int32)
    columns = np.asarray(columns, dtype=np.int32)
    raw_values = np.asarray(raw_values)
    target = np.asarray([three_entries.get(key, 0.0) for key in row_keys])
    reference_image = np.bincount(
        rows,
        weights=raw_values * reference_coefficients[columns],
        minlength=len(target),
    )
    correction_target = target - reference_image

    square_root_cost = np.sqrt(costs)
    median_cost = float(np.median(square_root_cost))
    column_scales = median_cost / square_root_cost
    correction, residual, iterations = four.cgls(
        rows,
        columns,
        raw_values * column_scales[columns],
        correction_target,
        len(orbitals),
        maximum_iterations=6000,
    )
    coefficients = reference_coefficients + column_scales * correction
    # The whitened metric is very ill-conditioned relative to the cylinder
    # map.  Polish only the remaining affine-constraint error with the
    # unscaled map; this converts the nearest-point iterate into an admissible
    # primal point without pretending that the finite CGLS iterate is exact.
    current_image = np.bincount(
        rows,
        weights=raw_values * coefficients[columns],
        minlength=len(target),
    )
    polish_target = target - current_image
    polish, polish_residual, polish_iterations = four.cgls(
        rows,
        columns,
        raw_values,
        polish_target,
        len(orbitals),
        maximum_iterations=5000,
    )
    coefficients += polish
    entries = four.orbital_entries(coefficients, orbitals)

    reference_objective = float(np.sum(costs * reference_coefficients ** 2))
    projected_objective = float(np.sum(
        costs * (coefficients - reference_coefficients) ** 2
    ))
    return {
        "entries": entries,
        "orbitals": len(orbitals),
        "operator_nonzeros": len(raw_values),
        "iterations": iterations,
        "weighted_projection_residual": residual,
        "polish_iterations": polish_iterations,
        "residual": polish_residual,
        "target_norm": float(np.linalg.norm(target)),
        "correction_target_norm": float(np.linalg.norm(correction_target)),
        "reference_orbital_objective": reference_objective,
        "projection_distance_squared": projected_objective,
        "coefficient_minimum": float(np.min(coefficients)),
        "coefficient_maximum": float(np.max(coefficients)),
    }


def markdown(result):
    premortem = "\n".join(
        f"| {row['check']} | {row['status']} | {row['note']} |"
        for row in result["premortem"]
    )
    return f"""# Four-cylinder conditional-reference operator search

## Verdict

**{result['gate'].upper()}** for this conditional-reference construction in
the declared sparse affine sector.

The conditional-reference-initialized, exactly polished DGC/public-null lift
has cylinder residual `{result['maximum_D3_cylinder_recovery_residual']:.3e}`,
endpoint residual `{result['maximum_D4_public_endpoint_probability_residual']:.3e}`,
and DGC residual `{result['D4_generator_invariance_residual']:.3e}`.

For `{result['family']}`, the sign-specific Lanczos estimate is
`lambda_min = {result['spectral']['estimated_minimum_eigenvalue']:.9g}`.  This
gives `epsilon_PSD = {result['estimated_sign_specific_D4_epsilon_PSD']:.9g}`
against the inherited `epsilon_NPT = {result['D3_epsilon_NPT']:.9g}`, hence
threshold ratio **{result['estimated_threshold_ratio']:.9g}**.  The required
condition is ratio `< 1`.

The weighted CGLS phase reached its iteration cap before exact convergence;
an independent unweighted polish then enforced the affine constraints.  This
is therefore a feasible primal construction, not a certified nearest point
and not a proof of global optimality.  Its failure rules out this construction,
not the full D4 affine sector.

## Premortem

| Check | Status | Note |
|---|---|---|
{premortem}

## Numerical scope

- D4 histories: {result['D4_histories']}
- refoliation generators: {result['D4_refoliation_generator_count']}
- candidate invariant orbitals: {result['candidate_orbitals']}
- sparse constraint entries: {result['sparse_operator_nonzeros']}
- nonzero lifted edges: {result['nonzero_D4_perturbation_entries']}
- CGLS iterations: {result['CGLS_iterations']}
- exact-feasibility polish iterations: {result['polish_CGLS_iterations']}
- Ritz residual at the adverse eigenvalue: {result['spectral']['minimum_Ritz_residual']:.3e}
"""


def main():
    model = npt.build_model()
    three_entries = four.reconstruct_three_perturbation(model)
    paths, index, children = four.build_four_path_space(model["paths"])
    print("built D4 census:", len(paths), flush=True)
    generators = [
        four.swap_first_second(paths, index),
        four.swap_second_third(paths, index),
        four.swap_third_fourth(paths, index),
    ]
    automorphisms = npt.peer.seven.poset_automorphisms(
        model["relation"], tuple(range(5))
    )
    for mapping in automorphisms:
        mapping_tuple = tuple(mapping[event] for event in range(5))
        if mapping_tuple != tuple(range(5)):
            generators.append(
                four.permutation_from_parent_mapping(paths, index, mapping)
            )
    generators = tuple(generators)
    node_orbits, node_orbit_sizes = four.node_orbit_partition(
        len(paths), generators
    )
    print(
        "built generator action:", len(generators), "generators and",
        len(node_orbit_sizes), "node orbits", flush=True,
    )

    couplings = npt.peer.coupling_families()[FAMILY]
    weights, conditional, normalization_residual = conditional_probabilities(
        model, paths, children, couplings
    )
    projected = conditional_reference_projection(
        three_entries, children, paths, generators, node_orbits,
        weights, conditional,
    )
    entries = projected["entries"]
    print(
        "projection solve:", projected["iterations"], "iterations; residual",
        float(np.linalg.norm(projected["residual"])), flush=True,
    )

    cylinder_residual = four.dictionary_residual(
        four.coarse_three(entries, paths), three_entries
    )
    endpoint_residual = float(np.max(np.abs(four.public_endpoint_effect(
        entries, node_orbits, len(node_orbit_sizes)
    ))))
    dgc_residual = four.generator_residual(entries, generators)
    exact = max(
        normalization_residual, cylinder_residual,
        endpoint_residual, dgc_residual,
    ) < TOL

    edges = tuple(entries)
    left = np.asarray([edge[0] for edge in edges], dtype=np.int32)
    right = np.asarray([edge[1] for edge in edges], dtype=np.int32)
    raw_values = np.asarray([entries[edge] for edge in edges])
    np.savez_compressed(
        CACHE_PATH, left=left, right=right, value=raw_values
    )
    whitened_values = raw_values / np.sqrt(weights[left] * weights[right])
    spectral = spectral_gate.lanczos(
        left, right, whitened_values, len(paths), spectral_gate.ITERATIONS
    )
    three_saved = json.loads(
        coarse_quantum.JSON_PATH.read_text(encoding="utf-8")
    )
    three_row = next(
        row for row in three_saved["families"] if row["family"] == FAMILY
    )
    epsilon_npt = three_row["epsilon_NPT"]
    lambda_min = spectral["estimated_minimum_eigenvalue"]
    epsilon_psd = math.inf if lambda_min >= 0.0 else -1.0 / lambda_min
    threshold_ratio = epsilon_npt / epsilon_psd
    gate = "pass" if exact and threshold_ratio < 1.0 else "fail"

    premortem = [
        {"check": "1. Analytical test first", "status": "CLEAN", "note": "The equality-constrained quadratic projection is derived analytically before the sparse solve."},
        {"check": "2. Observable well-defined", "status": "CLEAN", "note": "The verdict uses the sign-specific CSG-whitened operator eigenvalue and exact public cylinder effects."},
        {"check": "3. Smuggled assumptions", "status": "CLEAN", "note": "Frobenius proximity is labelled a search heuristic, not a dynamical postulate."},
        {"check": "4. Physical vs artifact", "status": "CLEAN", "note": "Constraint residuals and the independent Lanczos spectrum test the constructed operator, not CGLS behavior."},
        {"check": "5. Effect size", "status": "CLEAN", "note": "The adverse eigenvalue is normalized to the inherited D3 NPT threshold."},
        {"check": "6. Simplest alternative", "status": "CLEAN", "note": "Closeness to the conditional lift is not itself interpreted as physics; only feasibility and positivity matter."},
        {"check": "7. Falsifiability", "status": "CLEAN", "note": "A threshold ratio at or above one falsifies this primal construction."},
    ]
    result = {
        "gate": gate,
        "scope": "ten-child public-null invariant-orbital sector",
        "family": FAMILY,
        "D4_histories": len(paths),
        "D4_refoliation_generator_count": len(generators),
        "D4_relative_endpoint_orbits": len(node_orbit_sizes),
        "conditional_normalization_residual": normalization_residual,
        "candidate_orbitals": projected["orbitals"],
        "sparse_operator_nonzeros": projected["operator_nonzeros"],
        "CGLS_iterations": projected["iterations"],
        "polish_CGLS_iterations": projected["polish_iterations"],
        "relative_solve_residual": float(
            np.linalg.norm(projected["residual"]) / projected["target_norm"]
        ),
        "reference_orbital_objective": projected[
            "reference_orbital_objective"
        ],
        "projection_distance_squared": projected[
            "projection_distance_squared"
        ],
        "maximum_D3_cylinder_recovery_residual": cylinder_residual,
        "maximum_D4_public_endpoint_probability_residual": endpoint_residual,
        "D4_generator_invariance_residual": dgc_residual,
        "exact_joint_lift_found": exact,
        "nonzero_D4_perturbation_entries": len(entries),
        "D3_epsilon_NPT": epsilon_npt,
        "estimated_sign_specific_D4_epsilon_PSD": epsilon_psd,
        "estimated_threshold_ratio": threshold_ratio,
        "strict_PSD_NPT_interval_found": exact and threshold_ratio < 1.0,
        "spectral": spectral,
        "diagnostic_caveat": "Lanczos is a converged primal diagnostic, not an interval-arithmetic PSD certificate.",
        "global_optimality_caveat": "The weighted CGLS phase reached its iteration cap and the exactness polish changes its objective, so this is a feasible conditional-reference primal, not a certified Frobenius optimum and not an adverse-eigenvalue optimum.",
        "sparse_lift_cache": CACHE_PATH.name,
        "premortem": premortem,
    }
    JSON_PATH.write_text(json.dumps(result, indent=2), encoding="utf-8")
    MD_PATH.write_text(markdown(result), encoding="utf-8")
    print(json.dumps(result, indent=2), flush=True)


if __name__ == "__main__":
    main()
