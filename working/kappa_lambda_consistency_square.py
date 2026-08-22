"""Exact kappa-lambda consistency square on the collective qutrit frame.

Curvature contributes the Z3 heat-kernel weight p_x(ell(h)), x=kappa*t,
while the quantum read contributes E_h(lambda).  The candidate joint effects
are

    M_h(x,lambda;ell) = 3 p_x(ell(h)) E_h(lambda).

All four projective covectors ell on Z3^2 are classified.  We test POVM
completeness, theta-path covariance, archive Bell factorization, and the
Lueders retained-record instrument under a two-face subdivision.
"""

from __future__ import annotations

import importlib.util
import itertools
import json
from pathlib import Path

import numpy as np


HERE = Path(__file__).resolve().parent
MOD = 3
TOL = 1e-10
LABELS = tuple(itertools.product(range(MOD), repeat=2))
PROJECTIVE_DIRECTIONS = ((1, 0), (0, 1), (1, 1), (1, 2))


def load_module(name, filename):
    spec = importlib.util.spec_from_file_location(name, HERE / filename)
    module = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(module)
    return module


sewing = load_module("square_sewing", "overlapping_theta_global_sewing.py")
theta = load_module("square_theta", "theta_hasse_basis_change.py")


def max_abs(value):
    return float(np.max(np.abs(value)))


def mod_inverse(matrix):
    matrix = np.asarray(matrix, dtype=int) % MOD
    augmented = np.concatenate((matrix.copy(), np.eye(2, dtype=int)), axis=1)
    for column in range(2):
        pivot = next(row for row in range(column, 2)
                     if augmented[row, column] % MOD)
        augmented[[column, pivot]] = augmented[[pivot, column]]
        augmented[column] = (
            augmented[column]
            * pow(int(augmented[column, column]), -1, MOD)
        ) % MOD
        for row in range(2):
            if row != column and augmented[row, column] % MOD:
                augmented[row] = (
                    augmented[row]
                    - augmented[row, column] * augmented[column]
                ) % MOD
    return augmented[:, 2:] % MOD


def canonical_direction(vector):
    vector = tuple(int(value) % MOD for value in vector)
    first = next(value for value in vector if value)
    inverse = pow(first, -1, MOD)
    return tuple(value * inverse % MOD for value in vector)


def dot(covector, label):
    return int(np.asarray(covector, dtype=int) @ np.asarray(label, dtype=int)) % MOD


def add(first, second):
    return tuple((first[index] + second[index]) % MOD for index in range(2))


def heat_kernel(scale):
    mode = np.exp(-scale)
    return np.asarray(((1.0 + 2.0 * mode) / 3.0,
                       (1.0 - mode) / 3.0,
                       (1.0 - mode) / 3.0))


def weighted_effects(covector, scale, lam, endpoint):
    base = sewing.local_family(lam, endpoint)
    weights = heat_kernel(scale)
    return tuple(
        3.0 * weights[dot(covector, label)] * effect
        for label, effect in zip(LABELS, base)
    )


def fibre_projector_audit(endpoint):
    identity = np.eye(3, dtype=complex)
    projectors = tuple(3.0 * effect for effect in endpoint)
    rows = []
    for covector in PROJECTIVE_DIRECTIONS:
        residuals = []
        spectra = []
        for flux in range(MOD):
            summed = sum(
                projectors[index]
                for index, label in enumerate(LABELS)
                if dot(covector, label) == flux
            )
            residuals.append(max_abs(summed - identity))
            spectra.append(np.linalg.eigvalsh(summed).real.tolist())
        rows.append({
            "covector": covector,
            "fibre_sum_residuals_from_identity": residuals,
            "fibre_sum_spectra": spectra,
            "balanced": max(residuals) < TOL,
        })
    return rows


def covariance_data(endpoint):
    characters = ((1, 1), (0, 1), (0, 0))
    path_permutations = tuple(itertools.permutations(range(3)))
    homology = tuple(theta.induced_h1_matrix(item) for item in path_permutations)
    duals = tuple(theta.inverse_transpose_2x2(item) for item in homology)
    intertwiners = tuple(
        theta.find_intertwiner(characters, dual)[0] for dual in duals
    )

    endpoint_covariance = 0.0
    weighted_covariance = 0.0
    direction_orbits = {direction: set() for direction in PROJECTIVE_DIRECTIONS}
    for dual, unitary in zip(duals, intertwiners):
        inverse = mod_inverse(dual)
        for covector in PROJECTIVE_DIRECTIONS:
            transformed_covector = tuple(
                int(value) for value in
                (np.asarray(covector, dtype=int) @ inverse % MOD)
            )
            direction_orbits[covector].add(
                canonical_direction(transformed_covector)
            )
            source = weighted_effects(covector, 0.73, 0.61, endpoint)
            target = weighted_effects(transformed_covector, 0.73, 0.61, endpoint)
            for label, effect in zip(LABELS, source):
                transformed_label = tuple(
                    int(value) for value in
                    (dual @ np.asarray(label, dtype=int) % MOD)
                )
                endpoint_covariance = max(
                    endpoint_covariance,
                    max_abs(unitary @ endpoint[LABELS.index(label)]
                            @ unitary.conj().T
                            - endpoint[LABELS.index(transformed_label)]),
                )
                weighted_covariance = max(
                    weighted_covariance,
                    max_abs(unitary @ effect @ unitary.conj().T
                            - target[LABELS.index(transformed_label)]),
                )
    unique_orbits = sorted({
        tuple(sorted(values)) for values in direction_orbits.values()
    })
    return {
        "endpoint_covariance_residual": endpoint_covariance,
        "weighted_family_covariance_residual": weighted_covariance,
        "projective_direction_orbits": unique_orbits,
    }


def completeness_scan(endpoint):
    identity = np.eye(3, dtype=complex)
    rows = []
    for covector in PROJECTIVE_DIRECTIONS:
        worst = 0.0
        minimum_eigenvalue = 1.0
        failures = []
        for scale in (0.0, 0.1, 0.5, 1.0, 2.0, 8.0):
            for lam in (0.0, 0.25, 0.5, 0.75, 1.0):
                effects = weighted_effects(covector, scale, lam, endpoint)
                residual = max_abs(sum(effects) - identity)
                minimum_eigenvalue = min(
                    minimum_eigenvalue,
                    *(float(np.min(np.linalg.eigvalsh(effect).real))
                      for effect in effects),
                )
                worst = max(worst, residual)
                if residual > TOL:
                    failures.append({
                        "scale": scale, "lambda": lam, "residual": residual
                    })
        rows.append({
            "covector": covector,
            "worst_completeness_residual": worst,
            "minimum_effect_eigenvalue": minimum_eigenvalue,
            "pass": worst < TOL and minimum_eigenvalue > -TOL,
            "failures": failures,
        })
    return rows


def best_affine_target(coarse, covector, total_scale, endpoint):
    zero = weighted_effects(covector, total_scale, 0.0, endpoint)
    one = weighted_effects(covector, total_scale, 1.0, endpoint)
    base = np.concatenate([item.reshape(-1) for item in zero])
    direction = np.concatenate([
        (right - left).reshape(-1) for left, right in zip(zero, one)
    ])
    observed = np.concatenate([item.reshape(-1) for item in coarse])
    numerator = np.vdot(direction, observed - base).real
    denominator = np.vdot(direction, direction).real
    lam = float(np.clip(numerator / denominator, 0.0, 1.0))
    target = tuple(
        left + lam * (right - left) for left, right in zip(zero, one)
    )
    residual = max(max_abs(item - expected)
                   for item, expected in zip(coarse, target))
    return lam, residual


def coarse_lueders(effects_first, effects_second):
    kraus_first = tuple(sewing.positive_sqrt(item) for item in effects_first)
    kraus_second = tuple(sewing.positive_sqrt(item) for item in effects_second)
    forward = [np.zeros((3, 3), dtype=complex) for _ in LABELS]
    reverse = [np.zeros((3, 3), dtype=complex) for _ in LABELS]
    for first_label, first_kraus in zip(LABELS, kraus_first):
        for second_label, second_kraus in zip(LABELS, kraus_second):
            total = add(first_label, second_label)
            index = LABELS.index(total)
            forward[index] += (
                first_kraus.conj().T @ second_kraus.conj().T
                @ second_kraus @ first_kraus
            )
            reverse[index] += (
                second_kraus.conj().T @ first_kraus.conj().T
                @ first_kraus @ second_kraus
            )
    return tuple(forward), tuple(reverse)


def subdivision_scan(endpoint, passing_directions):
    identity = np.eye(3, dtype=complex)
    rows = []
    for covector in passing_directions:
        for lam in (0.0, 0.25, 0.5, 0.75, 1.0):
            first = weighted_effects(covector, 0.3, lam, endpoint)
            second = weighted_effects(covector, 0.7, lam, endpoint)
            forward, reverse = coarse_lueders(first, second)
            forward_completeness = max_abs(sum(forward) - identity)
            order_defect = max(
                max_abs(left - right) for left, right in zip(forward, reverse)
            )
            output_lambda, closure_residual = best_affine_target(
                forward, covector, 1.0, endpoint
            )
            rows.append({
                "covector": covector,
                "input_lambda": lam,
                "best_output_lambda": output_lambda,
                "closure_residual": closure_residual,
                "order_defect": order_defect,
                "coarse_completeness_residual": forward_completeness,
            })
    return rows


def bell_archive_gate(endpoint, passing_directions):
    identity_archive = np.eye(3, dtype=complex)
    worst_effect_factor = 0.0
    worst_archive_commutator = 0.0
    for covector in passing_directions:
        effects = weighted_effects(covector, 0.73, 0.61, endpoint)
        for effect in effects:
            local_kraus = sewing.positive_sqrt(effect)
            full_kraus = np.kron(local_kraus, identity_archive)
            worst_effect_factor = max(
                worst_effect_factor,
                max_abs(full_kraus.conj().T @ full_kraus
                        - np.kron(effect, identity_archive)),
            )
            for row in range(3):
                for col in range(3):
                    unit = np.zeros((3, 3), dtype=complex)
                    unit[row, col] = 1.0
                    archive = np.kron(np.eye(3), unit)
                    worst_archive_commutator = max(
                        worst_archive_commutator,
                        max_abs(full_kraus @ archive - archive @ full_kraus),
                    )
    return {
        "pulled_effect_factor_residual": worst_effect_factor,
        "archive_commutator_residual": worst_archive_commutator,
        "pass": max(worst_effect_factor, worst_archive_commutator) < TOL,
    }


def main():
    labels, endpoint = sewing.local_canonical_endpoint()
    if labels != LABELS:
        raise AssertionError("unexpected local frame labels")

    fibres = fibre_projector_audit(endpoint)
    completeness = completeness_scan(endpoint)
    covariance = covariance_data(endpoint)
    passing = tuple(
        row["covector"] for row in completeness if row["pass"]
    )
    bell = bell_archive_gate(endpoint, passing)
    subdivision = subdivision_scan(endpoint, passing)

    positive_subdivision = [
        row for row in subdivision if row["input_lambda"] > 0.0
    ]
    lambda_zero_rows = [
        row for row in subdivision if row["input_lambda"] == 0.0
    ]
    result = {
        "experiment": "kappa-lambda curvature/instrument consistency square",
        "candidate": "M_h=3 p_(kappa t)(ell(h)) E_h(lambda)",
        "fibre_projector_classification": fibres,
        "completeness_and_positivity": completeness,
        "passing_projective_directions": passing,
        "theta_covariance": covariance,
        "archive_Bell_gate": bell,
        "lueders_subdivision": {
            "scales": (0.3, 0.7, 1.0),
            "rows": subdivision,
            "lambda_zero_max_residual": max(
                row["closure_residual"] for row in lambda_zero_rows
            ),
            "positive_lambda_min_residual": min(
                row["closure_residual"] for row in positive_subdivision
            ),
            "positive_lambda_max_order_defect": max(
                row["order_defect"] for row in positive_subdivision
            ),
        },
        "verdict": (
            "The square first selects which curvature covectors can weight the "
            "three-MUB qutrit frame without operator renormalization. For those "
            "directions, positivity, covariance and archive Bell factorization "
            "are exact. The final gate asks whether the explicit local Lueders "
            "instrument is closed under heat-kernel subdivision and whether a "
            "nontrivial lambda flow exists. Failure there is scoped to this "
            "instrument, not to all retained-record dilations."
        ),
    }
    output = HERE / "kappa_lambda_consistency_square.json"
    output.write_text(json.dumps(result, indent=2), encoding="utf-8")

    print("=== kappa-lambda consistency square ===")
    print("balanced curvature directions        :", [
        row["covector"] for row in fibres if row["balanced"]
    ])
    print("weighted-POVM passing directions     :", passing)
    print("direction symmetry orbits            :", covariance["projective_direction_orbits"])
    print("weighted covariance residual         : %.3e" % covariance["weighted_family_covariance_residual"])
    print("archive Bell residual                : %.3e" % max(
        bell["pulled_effect_factor_residual"],
        bell["archive_commutator_residual"],
    ))
    print("lambda=0 subdivision residual        : %.3e" % result["lueders_subdivision"]["lambda_zero_max_residual"])
    print("best positive-lambda closure residual: %.3e" % result["lueders_subdivision"]["positive_lambda_min_residual"])
    print("worst positive-lambda order defect   : %.3e" % result["lueders_subdivision"]["positive_lambda_max_order_defect"])
    print("saved", output)

    if (covariance["weighted_family_covariance_residual"] > TOL
            or not bell["pass"]
            or result["lueders_subdivision"]["lambda_zero_max_residual"] > TOL):
        raise AssertionError("kappa-lambda square controls failed")
    print("KAPPA-LAMBDA SQUARE COMPLETE")


if __name__ == "__main__":
    main()
