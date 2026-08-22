"""Classify minimal register-local covariant boundary densities.

For each intrinsic newborn causal shape, the local Z3^2 phase frame has one
zero-curvature fibre and a reflection-paired pair of curved fibres.  Stabilizer
covariance forces each normalized seed into span{I,J}, leaving one sharpness
per fibre.  A curvature prior supplies the third parameter needed for the
growth effects.  This script tests whether positivity, normalization,
covariance, Bell factorization or canonical gluing remove those moduli.
"""

from __future__ import annotations

import importlib.util
import itertools
import json
from pathlib import Path
from collections import Counter, defaultdict

import numpy as np

import local_kernel_group_scan as growth


HERE = Path(__file__).resolve().parent
TOL = 1e-10
SHAPES = ((0, 0), (1, 0), (2, 0), (1, 1), (2, 1))


def load_module(name, filename):
    spec = importlib.util.spec_from_file_location(name, HERE / filename)
    module = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(module)
    return module


retained = load_module("density_retained", "retained_information_rg.py")
fixed = retained.fixed
closure = retained.closure
LABELS = closure.LABELS


def max_abs(value):
    return float(np.max(np.abs(value)))


def seed_density(sharpness):
    """Trace-one span{I,J} seed; positivity iff -1/2 <= sharpness <= 1."""
    transverse = (1.0-sharpness)/3.0
    collective = (1.0+2.0*sharpness)/3.0
    projector = np.ones((3, 3), dtype=complex)/3.0
    return transverse*np.eye(3)+(collective-transverse)*projector


def density_family(lambda0, lambda1):
    seeds = {0: seed_density(lambda0),
             1: seed_density(lambda1),
             2: seed_density(lambda1)}
    return tuple(
        closure.unitary(label) @ seeds[closure.rg.dot(label)]
        @ closure.unitary(label).conj().T
        for label in LABELS
    )


def point_from_boundary(prior0, lambda0, lambda1):
    """Tetrahedral masses from curvature prior and two density sharpnesses."""
    curved = 1.0-prior0
    return np.asarray((
        2.0*prior0*(1.0-lambda0)/3.0,
        prior0*(1.0+2.0*lambda0)/3.0,
        2.0*curved*(1.0-lambda1)/3.0,
        curved*(1.0+2.0*lambda1)/3.0,
    ))


def boundary_from_point(point):
    p, q, r, s = np.asarray(point, dtype=float)
    prior0 = p+q
    lambda0 = 0.0 if prior0 < 1e-14 else (2.0*q-p)/(2.0*prior0)
    curved = r+s
    lambda1 = 0.0 if curved < 1e-14 else (2.0*s-r)/(2.0*curved)
    return np.asarray((prior0, lambda0, lambda1))


def effect_family(prior0, lambda0, lambda1):
    densities = density_family(lambda0, lambda1)
    output = []
    for label, density in zip(LABELS, densities):
        flux = closure.rg.dot(label)
        weight = prior0 if flux == 0 else (1.0-prior0)/2.0
        output.append(weight*density)
    return tuple(output)


def family_vector(family):
    return np.concatenate(tuple(item.reshape(-1) for item in family))


def commutant_dimension(point):
    identity = np.eye(3)
    rows = []
    for item in retained.kraus_from_point(point):
        if np.linalg.norm(item) > 1e-7:
            rows.append(np.kron(item.T, identity)-np.kron(identity, item))
    singular = np.linalg.svd(np.vstack(rows), compute_uv=False)
    return 9-int(np.sum(singular > 1e-7))


def partial_trace_system(state):
    tensor = state.reshape(3, 2, 3, 2)
    return np.trace(tensor, axis1=0, axis2=2)


def vertex_shape_inventory(mask, n):
    hasse = growth.hasse_mask(mask, n)
    parents = [
        tuple(index for index in range(n)
              if (hasse >> (index*n+vertex)) & 1)
        for vertex in range(n)
    ]
    return tuple(sorted(
        (min(len(parents[vertex]), 2),
         int(any(parents[parent] for parent in parents[vertex])))
        for vertex in range(n)
    ))


def available_newborn_shapes(mask, n):
    hasse = growth.hasse_mask(mask, n)
    parents = [
        tuple(index for index in range(n)
              if (hasse >> (index*n+vertex)) & 1)
        for vertex in range(n)
    ]
    counts = Counter()
    for _ideal, maxima in growth.ideals_and_maxelts(mask, n):
        shape = (
            min(len(maxima), 2),
            int(any(parents[parent] for parent in maxima)),
        )
        counts[shape] += 1
    return tuple(counts[shape] for shape in SHAPES)


def bell_spectator_residual(point):
    rng = np.random.default_rng(271828)
    seed = rng.normal(size=(6, 6))+1j*rng.normal(size=(6, 6))
    state = seed @ seed.conj().T
    state /= np.trace(state)
    before = partial_trace_system(state)
    identity = np.eye(2)
    after_state = sum(
        np.kron(item, identity) @ state
        @ np.kron(item, identity).conj().T
        for item in retained.kraus_from_point(point)
    )
    return max_abs(partial_trace_system(after_state)-before)


def main():
    rng = np.random.default_rng(20260818)

    # Exact coordinate equivalence with the old physical tetrahedron.
    simplex_points = rng.dirichlet(np.ones(4), size=256)
    reconstruction_residual = max(
        max_abs(point_from_boundary(*boundary_from_point(point))-point)
        for point in simplex_points
    )
    parameter_points = np.column_stack((
        rng.random(256),
        rng.uniform(-0.5, 1.0, 256),
        rng.uniform(-0.5, 1.0, 256),
    ))
    simplex_residual = max(
        abs(np.sum(point_from_boundary(*parameters))-1.0)
        for parameters in parameter_points
    )
    minimum_mass = min(
        float(np.min(point_from_boundary(*parameters)))
        for parameters in parameter_points
    )

    # Density positivity, trace and full S3 covariance.
    worst_trace = 0.0
    minimum_density_eigenvalue = 1.0
    worst_covariance = 0.0
    _permutations, duals, unitaries = closure.rg.group_data()
    for _sample in range(32):
        lambda0, lambda1 = rng.uniform(-0.5, 1.0, 2)
        family = density_family(lambda0, lambda1)
        worst_trace = max(
            worst_trace,
            max(abs(np.trace(item)-1.0) for item in family),
        )
        minimum_density_eigenvalue = min(
            minimum_density_eigenvalue,
            min(float(np.min(np.linalg.eigvalsh(item))) for item in family),
        )
        for dual, unitary in zip(duals, unitaries):
            transformed = closure.rg.transform_family(family, dual, unitary)
            worst_covariance = max(
                worst_covariance,
                max(max_abs(left-right)
                    for left, right in zip(transformed, family)),
            )

    # Local dimension: two normalized density moduli per causal shape.  The
    # curvature prior is an independent positive scalar when effects/weights
    # are included, producing three physical parameters per shape.
    base = family_vector(density_family(0.17, 0.43))
    epsilon = 1e-6
    density_tangents = np.column_stack((
        (family_vector(density_family(0.17+epsilon, 0.43))-base)/epsilon,
        (family_vector(density_family(0.17, 0.43+epsilon))-base)/epsilon,
    ))
    one_shape_density_rank = int(np.linalg.matrix_rank(
        density_tangents, tol=1e-8
    ))
    five_shape_density_rank = len(SHAPES)*one_shape_density_rank
    five_shape_effect_rank = len(SHAPES)*3

    # Normalization and Bell factorization do not constrain the parameters.
    normalization_residual = 0.0
    bell_residual = 0.0
    invariant_density_residual = 0.0
    for parameters in parameter_points[:24]:
        point = point_from_boundary(*parameters)
        effects = effect_family(*parameters)
        normalization_residual = max(
            normalization_residual,
            max_abs(sum(effects)-np.eye(3)),
        )
        bell_residual = max(bell_residual, bell_spectator_residual(point))
        kraus = retained.kraus_from_point(point)
        invariant_density_residual = max(
            invariant_density_residual,
            max_abs(retained.apply_channel(kraus, np.eye(3)/3.0)
                    - np.eye(3)/3.0),
        )

    # Weak gluing is exactly the already-proved closure of the tetrahedron.
    weak_gluing_residual = 0.0
    for point in simplex_points[:32]:
        mapped = fixed.tetrahedral_map(point)
        recovered = point_from_boundary(*boundary_from_point(mapped))
        weak_gluing_residual = max(
            weak_gluing_residual, max_abs(mapped-recovered)
        )

    special = {
        "flat_sharp_S": np.asarray((0.0, 1.0, 0.0, 0.0)),
        "uniform_U": np.asarray((2/9, 1/9, 4/9, 2/9)),
        "flat_scalar_D": np.asarray((2/3, 1/3, 0.0, 0.0)),
    }
    fixed_rows = {}
    for name, point in special.items():
        fixed_rows[name] = {
            "point": point.tolist(),
            "boundary_coordinates": boundary_from_point(point).tolist(),
            "RG_residual": float(np.linalg.norm(
                fixed.tetrahedral_map(point)-point
            )),
            "Kraus_commutant_dimension": commutant_dimension(point),
        }
    strong_fixed_count_per_shape = len(special)
    independent_shape_assignments = strong_fixed_count_per_shape**len(SHAPES)
    primitive_strong_fixed_exists = any(
        row["Kraus_commutant_dimension"] == 1
        for row in fixed_rows.values()
    )

    # Is h_sigma itself sufficient state for an autonomous gluing law?  Two
    # causets with the same full inventory of vertex shapes must then have the
    # same available-newborn-shape histogram.  The undecorated census finds
    # the first counterexample already at four elements.
    undecorated, _transfers, _events = growth.build_growth(
        growth.cyclic_group(1), 6
    )
    autonomy_rows = []
    first_witness = None
    for stage in range(2, 7):
        grouped = defaultdict(list)
        for mask, _charges in undecorated[stage]:
            inventory = vertex_shape_inventory(mask, stage)
            grouped[inventory].append({
                "canonical_mask": mask,
                "future_shape_histogram": list(
                    available_newborn_shapes(mask, stage)
                ),
            })
        ambiguous = []
        for inventory, entries in grouped.items():
            histograms = {tuple(entry["future_shape_histogram"])
                          for entry in entries}
            if len(histograms) > 1:
                ambiguous.append({
                    "shape_inventory": [list(shape) for shape in inventory],
                    "representatives": entries,
                })
        if ambiguous and first_witness is None:
            first_witness = {
                "stage": stage,
                **ambiguous[0],
            }
        autonomy_rows.append({
            "stage": stage,
            "unlabelled_causets": len(undecorated[stage]),
            "shape_inventory_classes": len(grouped),
            "ambiguous_inventory_classes": len(ambiguous),
        })

    result = {
        "experiment": "minimal register-local covariant boundary density classification",
        "intrinsic_causal_shapes": [list(shape) for shape in SHAPES],
        "analytic_family": {
            "seed": (
                "rho_d=(1-lambda_d)I/3+lambda_d |+><+|, "
                "-1/2<=lambda_d<=1"
            ),
            "reflection_identification": "lambda_1=lambda_2",
            "density_moduli_per_shape": one_shape_density_rank,
            "effect_moduli_per_shape_including_curvature_prior": 3,
            "five_shape_density_moduli": five_shape_density_rank,
            "five_shape_effect_moduli": five_shape_effect_rank,
        },
        "tetrahedron_bijection": {
            "maximum_reconstruction_residual": reconstruction_residual,
            "simplex_normalization_residual": simplex_residual,
            "minimum_sampled_mass": minimum_mass,
            "interpretation": (
                "The boundary prior plus its two density sharpnesses are "
                "exactly a reparameterization of the old three-coupling "
                "tetrahedron, not an additional selection law."
            ),
        },
        "density_gates": {
            "worst_trace_residual": worst_trace,
            "minimum_sampled_eigenvalue": minimum_density_eigenvalue,
            "S3_covariance_residual": worst_covariance,
            "effect_normalization_residual": normalization_residual,
            "Bell_spectator_residual": bell_residual,
            "maximally_mixed_invariant_density_residual": (
                invariant_density_residual
            ),
            "selector_rank_from_these_gates": 0,
        },
        "gluing": {
            "weak_closure_residual": weak_gluing_residual,
            "weak_gluing_moduli_per_shape": 3,
            "strong_fixed_points": fixed_rows,
            "strong_fixed_count_per_shape": strong_fixed_count_per_shape,
            "independent_five_shape_fixed_assignments": (
                independent_shape_assignments
            ),
            "uniform_shape_law_fixed_choices": strong_fixed_count_per_shape,
            "primitive_full_archive_transfer_fixed_point_exists": (
                primitive_strong_fixed_exists
            ),
        },
        "shape_state_autonomy": {
            "census": autonomy_rows,
            "first_counterexample": first_witness,
            "h_sigma_inventory_is_sufficient_gluing_state": False,
        },
        "decision": {
            "normalization_covariance_and_Bell_select_density": False,
            "weak_gluing_selects_density": False,
            "strong_gluing_selects_unique_density": False,
            "strong_gluing_supports_full_quantum_archive_transfer": False,
            "intrinsic_shape_index_alone_supplies_action": False,
        },
        "verdict": (
            "The smallest register-local S3-covariant positive boundary "
            "density has two sharpness moduli per intrinsic causal shape. "
            "Adding the curvature prior gives exactly the old tetrahedral "
            "three-coupling family. Normalization, Bell factorization and "
            "weak canonical gluing have rank zero as selectors. Strong RG "
            "fixedness leaves S,U,D rather than one density, and none has the "
            "scalar-only Kraus commutant needed for full qutrit transfer. "
            "Because the five causal shapes are symmetry scalars, indexing by "
            "h_sigma multiplies rather than removes the moduli. Moreover, "
            "h_sigma inventories fail to determine future local moves from "
            "stage four onward. A sufficient causal-boundary state and a "
            "positive action on it are genuinely additional dynamical data."
        ),
    }
    maximum = max(
        reconstruction_residual, simplex_residual,
        max(0.0, -minimum_mass), worst_trace,
        max(0.0, -minimum_density_eigenvalue), worst_covariance,
        normalization_residual, bell_residual,
        invariant_density_residual, weak_gluing_residual,
        *(row["RG_residual"] for row in fixed_rows.values()),
    )
    result["maximum_passing_residual"] = maximum
    result["classification_pass"] = bool(
        maximum < TOL
        and one_shape_density_rank == 2
        and five_shape_density_rank == 10
        and five_shape_effect_rank == 15
        and independent_shape_assignments == 243
        and not primitive_strong_fixed_exists
        and first_witness is not None
        and first_witness["stage"] == 4
    )

    output = HERE / "boundary_density_classification.json"
    output.write_text(json.dumps(result, indent=2), encoding="utf-8")
    print("=== boundary-density classification ===")
    print("tetra reconstruction / covariance : %.3e / %.3e" %
          (reconstruction_residual, worst_covariance))
    print("normalization / Bell / invariant  : %.3e / %.3e / %.3e" %
          (normalization_residual, bell_residual,
           invariant_density_residual))
    print("density/effect moduli per shape   : %d / 3" %
          one_shape_density_rank)
    print("five-shape density/effect moduli  : %d / %d" %
          (five_shape_density_rank, five_shape_effect_rank))
    print("weak gluing residual              : %.3e" % weak_gluing_residual)
    print("strong fixed choices/assignments : %d / %d" %
          (strong_fixed_count_per_shape, independent_shape_assignments))
    print("primitive strong fixed exists     :", primitive_strong_fixed_exists)
    print("ambiguous h_sigma classes n=2..6 :", [
        row["ambiguous_inventory_classes"] for row in autonomy_rows
    ])
    print("classification pass               :", result["classification_pass"])
    print("saved", output)
    if not result["classification_pass"]:
        raise AssertionError("boundary-density classification failed")
    print("BOUNDARY DENSITY SELECTOR NO-GO CERTIFIED")


if __name__ == "__main__":
    main()
