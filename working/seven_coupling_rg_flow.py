"""Physical coordinates, positivity, and fixed points of the rank-seven span.

The first three coordinates are analytic microscopic structures:

  C   curvature heat harmonic,
  Q   collective quantum frame,
  CQ  their product.

Two principal covariant residuals are added at subdivision depth one and two
more at depth two.  The script audits positivity rays, known fixed points,
linearized flow at the uniform point, and whether arbitrary convex mixtures in
the seven-dimensional span remain closed under the Lueders subdivision map.
"""

from __future__ import annotations

import importlib.util
import itertools
import json
from pathlib import Path

import numpy as np


HERE = Path(__file__).resolve().parent
TOL = 1e-9


def load_module(name, filename):
    spec = importlib.util.spec_from_file_location(name, HERE / filename)
    module = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(module)
    return module


rg = load_module("seven_rg_core", "subdivision_rg_closure.py")
sewing = rg.sewing
LABELS = rg.LABELS


def family_vector(family):
    return rg.family_coordinates(family)


def vector_family(vector):
    return rg.family_from_coordinates(vector)


def canonical_sign(vector):
    vector = vector.copy()
    index = int(np.argmax(np.abs(vector)))
    if vector[index] < 0:
        vector *= -1.0
    return vector


def orthonormalize(vectors):
    basis = []
    for vector in vectors:
        residual = vector.copy()
        for known in basis:
            residual -= known * float(known @ residual)
        norm = float(np.linalg.norm(residual))
        if norm > 1e-10:
            basis.append(canonical_sign(residual / norm))
    return np.column_stack(basis)


def extend_principal(basis, families, reference, count):
    columns = []
    for family in families:
        vector = family_vector(family) - reference
        vector -= basis @ (basis.T @ vector)
        columns.append(vector)
    matrix = np.column_stack(columns)
    u, singular, _vh = np.linalg.svd(matrix, full_matrices=False)
    additions = []
    for index in range(count):
        additions.append(canonical_sign(u[:, index]))
    combined = orthonormalize([*(basis[:, index]
                                 for index in range(basis.shape[1])),
                               *additions])
    return combined, singular


def coordinates(family, reference, basis):
    vector = family_vector(family) - reference
    return basis.T @ vector, float(np.linalg.norm(
        vector - basis @ (basis.T @ vector)
    ))


def reconstruct(point, reference, basis):
    return vector_family(reference + basis @ np.asarray(point, dtype=float))


def ray_bounds(reference_family, basis_family):
    lower, upper = -np.inf, np.inf
    for reference, direction in zip(reference_family, basis_family):
        # Reference is I/9, hence commutes with every direction.
        for eigenvalue in np.linalg.eigvalsh(direction).real:
            if eigenvalue > 1e-12:
                lower = max(lower, -1.0 / (9.0 * eigenvalue))
            elif eigenvalue < -1e-12:
                upper = min(upper, -1.0 / (9.0 * eigenvalue))
    return float(lower), float(upper)


def minimum_eigenvalue(family):
    return min(float(np.min(np.linalg.eigvalsh(effect).real))
               for effect in family)


def greedy_anchors(families, reference, basis):
    anchors = [vector_family(reference)]
    coordinate_columns = []
    current_rank = 0
    for family in families:
        point, residual = coordinates(family, reference, basis)
        if residual > 1e-7:
            continue
        trial = np.column_stack(coordinate_columns + [point])
        rank = int(np.linalg.matrix_rank(trial, tol=1e-8))
        if rank > current_rank:
            anchors.append(family)
            coordinate_columns.append(point)
            current_rank = rank
        if current_rank == basis.shape[1]:
            break
    return tuple(anchors)


def convex_mixtures(anchors):
    mixtures = list(anchors)
    for first in range(len(anchors)):
        for second in range(first + 1, len(anchors)):
            mixtures.append(tuple(
                0.5 * (left + right)
                for left, right in zip(anchors[first], anchors[second])
            ))
    mixtures.append(tuple(
        sum(family[index] for family in anchors) / len(anchors)
        for index in range(9)
    ))
    for shift in range(len(anchors)):
        weights = np.asarray([
            (index + shift) % len(anchors) + 1
            for index in range(len(anchors))
        ], dtype=float)
        weights /= np.sum(weights)
        mixtures.append(tuple(
            sum(weight * family[index]
                for weight, family in zip(weights, anchors))
            for index in range(9)
        ))
    return tuple(mixtures)


def rescaled_inversion(family):
    """Relabel a doubled Z3^2 outcome by multiplication with 2 inverse = 2."""
    output = []
    for label in LABELS:
        source = tuple((-value) % 3 for value in label)
        output.append(family[LABELS.index(source)])
    return tuple(output)


def canonical_rg(family):
    """Two-site block followed by the inverse-of-two Z3 label rescaling."""
    return rescaled_inversion(rg.compose(family, family))


def inward_scaling(name, fixed, perturbed, reference, basis):
    """One-sided linear scaling along a physical curve into the positivity cone."""
    input_vector = family_vector(perturbed) - family_vector(fixed)
    output_vector = (
        family_vector(canonical_rg(perturbed)) - family_vector(fixed)
    )
    input_norm = float(np.linalg.norm(input_vector))
    output_norm = float(np.linalg.norm(output_vector))
    alignment = float(
        (input_vector @ output_vector) / (input_norm * output_norm)
    ) if output_norm > 1e-15 else 0.0
    _point, outside = coordinates(
        canonical_rg(perturbed), reference, basis
    )
    return {
        "direction": name,
        "norm_scaling": output_norm / input_norm,
        "input_output_alignment": alignment,
        "output_span_residual": outside,
    }


def fixed_point_row(name, family, reference, basis):
    coarse = rg.compose(family, family)
    point, input_outside = coordinates(family, reference, basis)
    output_point, output_outside = coordinates(coarse, reference, basis)
    direct = max(rg.max_abs(left - right)
                 for left, right in zip(coarse, family))
    inverted = rescaled_inversion(coarse)
    rescaled = max(rg.max_abs(left - right)
                   for left, right in zip(inverted, family))
    return {
        "name": name,
        "coordinates": point.tolist(),
        "minimum_effect_eigenvalue": minimum_eigenvalue(family),
        "input_span_residual": input_outside,
        "output_span_residual": output_outside,
        "direct_fixed_residual": direct,
        "fixed_residual_after_Z3_doubling_rescale": rescaled,
        "output_coordinates": output_point.tolist(),
    }


def uniform_jacobian(reference, basis):
    dimension = basis.shape[1]
    epsilon = 1e-6
    jacobian = np.zeros((dimension, dimension))
    outside = 0.0
    for column in range(dimension):
        plus = reconstruct(epsilon * np.eye(dimension)[column], reference, basis)
        minus = reconstruct(-epsilon * np.eye(dimension)[column], reference, basis)
        coarse_plus = rg.compose(plus, plus)
        coarse_minus = rg.compose(minus, minus)
        point_plus, residual_plus = coordinates(
            coarse_plus, reference, basis
        )
        point_minus, residual_minus = coordinates(
            coarse_minus, reference, basis
        )
        jacobian[:, column] = (point_plus - point_minus) / (2.0 * epsilon)
        outside = max(outside, residual_plus, residual_minus)
    eigenvalues = np.linalg.eigvals(jacobian)
    return jacobian, eigenvalues, outside


def main():
    labels, endpoint = sewing.local_canonical_endpoint()
    if labels != LABELS:
        raise AssertionError("unexpected labels")

    identity = np.eye(3, dtype=complex)
    uniform_family = tuple(identity / 9.0 for _ in LABELS)
    reference = family_vector(uniform_family)
    projectors = tuple(3.0 * effect for effect in endpoint)

    # M = U + r*C + lambda*Q + r*lambda*CQ.
    curvature = tuple(
        (2.0 if rg.dot(label) == 0 else -1.0) * identity / 9.0
        for label in LABELS
    )
    quantum = tuple(projector / 3.0 - identity / 9.0
                    for projector in projectors)
    mixed = tuple(
        (2.0 if rg.dot(label) == 0 else -1.0) * effect
        for label, effect in zip(LABELS, quantum)
    )
    microscopic = orthonormalize([
        family_vector(curvature),
        family_vector(quantum),
        family_vector(mixed),
    ])

    scales = (0.2, 0.6, 1.1, 2.0)
    lambdas = (0.0, 0.2, 0.5, 0.8)
    depth0 = tuple(rg.weighted_effects(scale, lam, endpoint)
                   for scale in scales for lam in lambdas)
    depth1 = tuple(rg.compose(first, second)
                   for first in depth0 for second in depth0)
    basis5, singular1 = extend_principal(
        microscopic, depth1, reference, 2
    )
    depth2 = tuple(rg.compose(first, second)
                   for first in depth1 for second in depth0)
    basis7, singular2 = extend_principal(basis5, depth2, reference, 2)
    names = ("C", "Q", "CQ", "N1_first", "N2_first",
             "N3_second", "N4_second")

    span_residual = max(
        coordinates(family, reference, basis7)[1]
        for family in depth0 + depth1 + depth2
    )
    basis_families = tuple(
        vector_family(basis7[:, index]) for index in range(7)
    )
    positivity_rays = {
        name: ray_bounds(uniform_family, family)
        for name, family in zip(names, basis_families)
    }

    anchors = greedy_anchors(depth0 + depth1 + depth2, reference, basis7)
    mixtures = convex_mixtures(anchors)
    mixture_composites = tuple(
        rg.compose(first, second)
        for first in mixtures for second in mixtures
    )
    convex_outside = max(
        coordinates(family, reference, basis7)[1]
        for family in mixture_composites
    )
    combined_rank_reference, combined_basis, _combined_singular = rg.affine_span(
        depth0 + depth1 + depth2 + mixture_composites
    )

    flat_scalar = rg.weighted_effects(0.0, 0.0, endpoint)
    flat_sharp = rg.weighted_effects(0.0, 1.0, endpoint)
    uniform_quantum = endpoint
    fixed_rows = (
        fixed_point_row("uniform", uniform_family, reference, basis7),
        fixed_point_row("flat scalar", flat_scalar, reference, basis7),
        fixed_point_row("flat sharp basis", flat_sharp, reference, basis7),
        fixed_point_row("uniform-curvature sharp quantum", uniform_quantum,
                        reference, basis7),
    )

    jacobian, eigenvalues, jacobian_outside = uniform_jacobian(
        reference, basis7
    )
    spectral = sorted((complex(value) for value in eigenvalues),
                      key=lambda value: -abs(value))

    epsilon = 1e-6
    near_flat_scale = -np.log(1.0 - epsilon)
    boundary_scalings = {
        "flat scalar": (
            inward_scaling(
                "turn on heat/curvature width",
                flat_scalar,
                rg.weighted_effects(near_flat_scale, 0.0, endpoint),
                reference, basis7,
            ),
            inward_scaling(
                "turn on qutrit read",
                flat_scalar,
                rg.weighted_effects(0.0, epsilon, endpoint),
                reference, basis7,
            ),
        ),
        "flat sharp basis": (
            inward_scaling(
                "turn on heat/curvature width",
                flat_sharp,
                rg.weighted_effects(near_flat_scale, 1.0, endpoint),
                reference, basis7,
            ),
            inward_scaling(
                "soften qutrit read",
                flat_sharp,
                rg.weighted_effects(0.0, 1.0 - epsilon, endpoint),
                reference, basis7,
            ),
        ),
    }

    result = {
        "experiment": "seven-coupling RG coordinates and fixed points",
        "coordinate_names": names,
        "coordinate_meaning": {
            "C": "Z3 heat/curvature harmonic",
            "Q": "collective qutrit phase-frame response",
            "CQ": "microscopic curvature-quantum product",
            "N1_first": "leading first-subdivision disturbance residual",
            "N2_first": "second first-subdivision disturbance residual",
            "N3_second": "leading genuinely second-layer memory residual",
            "N4_second": "second genuinely second-layer memory residual",
        },
        "basis_orthonormality_residual": rg.max_abs(
            basis7.T @ basis7 - np.eye(7)
        ),
        "generated_span_residual": span_residual,
        "first_layer_singular_values": singular1[:8].tolist(),
        "second_layer_singular_values": singular2[:8].tolist(),
        "positivity_cone": {
            "definition": "I3/9 + sum_i c_i B_i(h) >= 0 for all nine outcomes",
            "coordinate_axis_intervals": positivity_rays,
        },
        "convex_closure_control": {
            "affinely_independent_anchors": len(anchors),
            "convex_mixtures": len(mixtures),
            "pair_composites": len(mixture_composites),
            "distance_outside_rank7_span": convex_outside,
            "combined_affine_rank": combined_basis.shape[1],
        },
        "fixed_point_controls": fixed_rows,
        "uniform_linearization": {
            "jacobian": jacobian.tolist(),
            "eigenvalues": [
                {"real": value.real, "imag": value.imag,
                 "modulus": abs(value)} for value in spectral
            ],
            "distance_outside_rank7_span": jacobian_outside,
            "relevant_count": int(sum(abs(value) > 1.0 + 1e-6
                                      for value in eigenvalues)),
            "marginal_count": int(sum(abs(abs(value) - 1.0) <= 1e-6
                                      for value in eigenvalues)),
        },
        "boundary_fixed_point_inward_scalings": boundary_scalings,
        "verdict": (
            "The seven coordinates give a physical chart and an exact LMI "
            "positivity definition. The convex-mixture control determines "
            "whether the rank-seven trajectory span is a genuine closed theory "
            "space. Fixed-point and Jacobian controls then identify the coarse-"
            "graining endpoints and relevant directions wherever the map stays "
            "inside that chart."
        ),
    }
    output = HERE / "seven_coupling_rg_flow.json"
    output.write_text(json.dumps(result, indent=2), encoding="utf-8")

    print("=== seven-coupling RG flow ===")
    print("basis / generated-span residual      : %.3e / %.3e" %
          (result["basis_orthonormality_residual"], span_residual))
    print("positivity coordinate intervals      :", positivity_rays)
    print("anchors / mixtures / composites      :", len(anchors), len(mixtures),
          len(mixture_composites))
    print("convex composites outside rank seven : %.6e" % convex_outside)
    print("rank after convex closure control     :", combined_basis.shape[1])
    print("fixed-point residuals                 :", {
        row["name"]: (row["direct_fixed_residual"],
                      row["fixed_residual_after_Z3_doubling_rescale"])
        for row in fixed_rows
    })
    print("uniform Jacobian eigenvalue moduli    :", [abs(value) for value in spectral])
    print("uniform Jacobian outside rank seven   : %.3e" % jacobian_outside)
    print("boundary inward norm scalings         :", {
        fixed: {row["direction"]: row["norm_scaling"] for row in rows}
        for fixed, rows in boundary_scalings.items()
    })
    print("saved", output)

    if max(result["basis_orthonormality_residual"], span_residual) > TOL:
        raise AssertionError("seven-coordinate construction failed")
    print("SEVEN-COUPLING AUDIT COMPLETE")


if __name__ == "__main__":
    main()
