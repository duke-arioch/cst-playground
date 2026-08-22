"""Minimal collective qutrit replacement for the rejected product-eta dynamics.

The derived endpoint is the nine-effect three-MUB POVM obtained by restricting
two extremal trines to the theta M3 corner.  The only new modelling choice is
the affine unsharp interpolation

    E_j(lambda) = (1-lambda) I/9 + lambda E_j(1).

This script tests positivity, theta covariance, response, retained Bell-pair
negativity, and whether the old product-eta effects lie on this covariant line.
"""

from __future__ import annotations

import contextlib
import io
import json
import runpy
from pathlib import Path

import numpy as np


HERE = Path(__file__).resolve().parent
with contextlib.redirect_stdout(io.StringIO()):
    descent = runpy.run_path(str(HERE / "eta_gluing_descent.py"))

back = descent["back"]
glue = descent["glue"]
I3 = np.eye(3, dtype=complex)
TOL = 5e-10


def max_abs(value):
    return float(np.max(np.abs(value)))


def positive_sqrt(operator):
    values, vectors = np.linalg.eigh(operator)
    if values[0] < -1e-11:
        raise ValueError("effect is not positive")
    return ((vectors * np.sqrt(np.maximum(values, 0.0))) @ vectors.conj().T)


def qutrit_negativity(kraus):
    bell = np.zeros(9, dtype=complex)
    for index in range(3):
        bell[3 * index + index] = 1.0 / np.sqrt(3.0)
    density = np.outer(bell, bell.conj())
    output = np.zeros((9, 9), dtype=complex)
    for operator in kraus:
        full = np.kron(operator, I3)
        output += full @ density @ full.conj().T
    partial = output.reshape(3, 3, 3, 3).transpose(0, 3, 2, 1).reshape(9, 9)
    eigenvalues = np.linalg.eigvalsh(partial)
    return float(-np.sum(eigenvalues[eigenvalues < 0.0]))


def mutual_information(channel):
    joint = np.asarray(channel, dtype=float) / channel.shape[0]
    rows = np.sum(joint, axis=1)
    cols = np.sum(joint, axis=0)
    value = 0.0
    for i in range(joint.shape[0]):
        for j in range(joint.shape[1]):
            if joint[i, j] > 0.0:
                value += joint[i, j] * np.log2(
                    joint[i, j] / (rows[i] * cols[j])
                )
    return float(value)


def frame_data():
    r_su = glue["phase_stripped_r"]()
    values = (r_su[0, 0], r_su[1, 1])
    plus = glue["spectral_projector"](r_su, values[0], values[1])
    minus = glue["spectral_projector"](r_su, values[1], values[0])
    q = np.kron(minus, plus)
    p = np.eye(4, dtype=complex) - q
    effects = back["trine_effects"](1.0)
    products = tuple(np.kron(first, second)
                     for first in effects for second in effects)
    restricted = tuple(descent["restrict_corner"](p @ effect @ p)
                       for effect in products)
    projectors = tuple(3.0 * effect for effect in restricted)
    intertwiners, residual = descent["theta_intertwiners"](
        ((1, 1), (1, 2), (2, 2))
    )
    return restricted, projectors, intertwiners, residual, p


def family_data(lam, endpoint, states, intertwiners):
    effects = tuple((1.0 - lam) * I3 / 9.0 + lam * effect
                    for effect in endpoint)
    kraus = tuple(positive_sqrt(effect) for effect in effects)
    completeness = max_abs(sum(effects) - I3)
    positivity = min(float(np.linalg.eigvalsh(effect)[0]) for effect in effects)
    tp = max_abs(sum(k.conj().T @ k for k in kraus) - I3)
    unital = max_abs(sum(k @ k.conj().T for k in kraus) - I3)
    covariance, bijective = descent["outcome_set_covariance"](effects, intertwiners)
    response = np.array([
        [np.trace(effect @ state).real for effect in effects]
        for state in states
    ])
    total_variation = max(
        0.5 * float(np.sum(np.abs(row - np.ones(9) / 9.0)))
        for row in response
    )
    information = mutual_information(response)
    negativity = qutrit_negativity(kraus)
    return {
        "lambda": float(lam),
        "completeness_residual": completeness,
        "minimum_effect_eigenvalue": positivity,
        "tp_residual": tp,
        "unital_residual": unital,
        "path_covariance_residual": covariance,
        "outcome_bijection": bijective,
        "total_variation": total_variation,
        "mutual_information_bits": information,
        "bell_negativity": negativity,
    }


def product_effects_at_eta(eta, p):
    local = back["trine_effects"](eta)
    return tuple(
        descent["restrict_corner"](p @ np.kron(first, second) @ p)
        for first in local for second in local
    )


def affine_fit(effects, endpoint):
    base = tuple(I3 / 9.0 for _ in range(9))
    direction = np.concatenate([
        (effect - origin).reshape(-1)
        for effect, origin in zip(endpoint, base)
    ])
    target = np.concatenate([
        (effect - origin).reshape(-1)
        for effect, origin in zip(effects, base)
    ])
    lam = float(np.vdot(direction, target).real / np.vdot(direction, direction).real)
    fitted = tuple(origin + lam * (end - origin)
                   for origin, end in zip(base, endpoint))
    residual = np.linalg.norm(np.concatenate([
        (actual - prediction).reshape(-1)
        for actual, prediction in zip(effects, fitted)
    ])) / max(np.linalg.norm(direction), 1e-30)
    return lam, float(residual)


def main():
    print("=== derived collective qutrit endpoint ===")
    endpoint, states, intertwiners, theta_residual, p = frame_data()
    diagnostics = descent["sic_diagnostics"](endpoint)
    print("theta intertwiner residual          : %.3e" % theta_residual)
    print("effect span / ranks                 : %d / %s" %
          (diagnostics["span_rank"], diagnostics["ranks"]))
    print("overlap counts                      : %s" %
          diagnostics["overlap_counts"])
    if diagnostics["span_rank"] != 7 or diagnostics["ranks"] != (1,) * 9:
        raise AssertionError("endpoint is not the derived three-MUB frame")

    print("\n=== collective unsharp family ===")
    sample_lambdas = (0.0, 0.25, 0.5, 0.75, 1.0)
    rows = [family_data(lam, endpoint, states, intertwiners)
            for lam in sample_lambdas]
    print(" lambda  response   information  negativity  covariance")
    for row in rows:
        print("  %.2f    %.6f   %.6f     %.6f    %.3e" % (
            row["lambda"], row["total_variation"],
            row["mutual_information_bits"], row["bell_negativity"],
            row["path_covariance_residual"],
        ))
    worst_gate = max(
        max(row["completeness_residual"], row["tp_residual"],
            row["unital_residual"], row["path_covariance_residual"],
            max(0.0, -row["minimum_effect_eigenvalue"]))
        for row in rows
    )
    if worst_gate > TOL:
        raise AssertionError("collective qutrit family is not positive/CPTP/covariant")

    dense = [family_data(lam, endpoint, states, intertwiners)
             for lam in np.linspace(0.0, 1.0, 101)]
    viable = [row for row in dense
              if row["total_variation"] > 1e-6
              and row["bell_negativity"] > 1e-6]
    entanglement_zero = [row for row in dense
                         if row["bell_negativity"] <= 1e-8]
    print("positive-response + entanglement points: %d / 101" % len(viable))
    print("first sampled zero-negativity lambda : %s" %
          ("none" if not entanglement_zero
           else "%.2f" % entanglement_zero[0]["lambda"]))
    if len(viable) < 90 or not entanglement_zero \
            or abs(entanglement_zero[-1]["lambda"] - 1.0) > 1e-12:
        raise AssertionError("collective family lacks the expected quantum window")

    print("\n=== old product-eta family versus collective line ===")
    fits = []
    for eta in sample_lambdas:
        lam, residual = affine_fit(product_effects_at_eta(eta, p), endpoint)
        predicted_lambda = eta * (eta + 2.0) / 3.0
        predicted_residual = np.sqrt(2.0) * eta * (1.0 - eta) / 3.0
        fits.append({"eta": eta, "best_lambda": lam,
                     "predicted_lambda": predicted_lambda,
                     "relative_residual": residual,
                     "predicted_relative_residual": predicted_residual})
        print("eta %.2f -> lambda %.6f, relative residual %.6f" %
              (eta, lam, residual))
        if max(abs(lam - predicted_lambda),
               abs(residual - predicted_residual)) > TOL:
            raise AssertionError("product-family decomposition is not exact")
    if fits[0]["relative_residual"] > TOL or fits[-1]["relative_residual"] > TOL:
        raise AssertionError("collective family does not join the derived endpoints")
    if min(row["relative_residual"] for row in fits[1:-1]) < 0.02:
        raise AssertionError("old intermediate product weights unexpectedly lie on covariant line")

    result = {
        "experiment": "collective theta-qutrit backreaction family",
        "endpoint": diagnostics,
        "sample_rows": rows,
        "scan": {
            "points": len(dense),
            "viable_response_and_entanglement_count": len(viable),
            "first_zero_negativity_lambda": None if not entanglement_zero
                else entanglement_zero[0]["lambda"],
        },
        "product_eta_affine_fits": fits,
        "verdict": (
            "The affine collective unsharp deformation of the derived three-MUB "
            "qutrit POVM is positive, CPTP and theta covariant for every lambda. "
            "It has a broad window with both growth response and retained qutrit "
            "entanglement, while lambda=0 is trivial and lambda=1 is "
            "entanglement-breaking.  The old product-eta weights meet this family "
            "only at the endpoints; their intermediate shear defect is structural. "
            "Lambda remains a modelling parameter because the natural invariant "
            "metric-adjoint identity has no selecting power."
        ),
    }
    output = HERE / "collective_qutrit_backreaction.json"
    output.write_text(json.dumps(result, indent=2), encoding="utf-8")

    print("\nVERDICT")
    print("A collective qutrit instrument repairs the theta-shear failure and restores")
    print("a broad nontrivial response/entanglement window.  It is anchored at both")
    print("derived endpoints but is a new affine modelling choice between them; the")
    print("natural metric-adjoint condition still cannot determine its strength.")
    print("saved", output)
    print("ALL CHECKS PASSED")


if __name__ == "__main__":
    main()
