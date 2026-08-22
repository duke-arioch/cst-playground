"""Classify and audit the minimal decorated diamond decoherence kernel.

Histories are (o,g), with o in {AB,BA} the two linear extensions of a
diamond and g in G=Z3^2 the identical conserved final interface.  The legal
classical diagonal is p_g/2 per order.  Off-diagonals are restricted to the
same g:

    D[(0,g),(1,g)] = p_g z(g)/2.

The archive-overlap condition requires z to be a normalized positive-definite
function on G.  Fourier coefficients are therefore nonnegative probabilities.
S3 covariance and conjugation make them constant on dual-character orbits.
Normalization then classifies the admissible orbit mixture.
"""

from __future__ import annotations

import importlib.util
import itertools
import json
from pathlib import Path

import numpy as np


HERE = Path(__file__).resolve().parent
MOD = 3
OMEGA = np.exp(2j * np.pi / MOD)
TOL = 1e-10
SCALES = (0.10, 0.57, 2.00)
LAMBDAS = (0.20, 0.80)


def load(name, filename):
    spec = importlib.util.spec_from_file_location(name, HERE / filename)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def max_abs(value):
    return float(np.max(np.abs(value)))


def character(ell, g):
    return OMEGA ** ((ell[0] * g[0] + ell[1] * g[1]) % MOD)


def dual_character_orbits(retained, labels):
    _permutations, duals, _unitaries = retained.closure.rg.group_data()
    actions = [np.asarray(matrix, dtype=int).T % MOD for matrix in duals]
    remaining = set(range(len(labels)))
    raw = []
    while remaining:
        seed = min(remaining)
        vector = np.asarray(labels[seed], dtype=int)
        orbit = {
            labels.index(tuple(int(value) for value in (action @ vector) % MOD))
            for action in actions
        }
        raw.append(tuple(sorted(orbit)))
        remaining -= orbit

    # Antiunitary conjugation identifies ell and -ell.  Merge raw orbits that
    # are exchanged by negation.
    merged = []
    used = set()
    for index, orbit in enumerate(raw):
        if index in used:
            continue
        negative = {
            labels.index(tuple((-np.asarray(labels[item])) % MOD))
            for item in orbit
        }
        partner = next(
            candidate for candidate, other in enumerate(raw)
            if set(other) == negative
        )
        combined = tuple(sorted(set(orbit) | set(raw[partner])))
        merged.append(combined)
        used.update((index, partner))
    merged.sort(key=lambda orbit: (0 not in orbit, len(orbit), orbit))
    return tuple(merged), actions


def orbit_function(orbit, labels):
    return np.asarray([
        sum(character(labels[index], g) for index in orbit) / len(orbit)
        for g in labels
    ])


def probabilities(retained, scale, lam):
    point = retained.point_from_scale_lambda(scale, lam)
    effects = retained.family_from_point(point)
    return np.asarray([np.trace(effect).real / 3.0 for effect in effects])


def build_kernel(probability, overlap):
    size = len(probability)
    kernel = np.zeros((2 * size, 2 * size), dtype=complex)
    for g in range(size):
        kernel[g, g] = probability[g] / 2.0
        kernel[size + g, size + g] = probability[g] / 2.0
        kernel[g, size + g] = probability[g] * overlap[g] / 2.0
        kernel[size + g, g] = np.conjugate(kernel[g, size + g])
    return kernel


def quantum_measure(kernel, indices):
    chosen = np.asarray(tuple(indices), dtype=int)
    if len(chosen) == 0:
        return 0.0
    return float(np.sum(kernel[np.ix_(chosen, chosen)]).real)


def grade2_residual(kernel):
    first = (0, 1, 2)
    second = (3, 4, 5)
    third = (6, 7, 8)
    union = lambda *parts: sorted(set().union(*map(set, parts)))
    return abs(
        quantum_measure(kernel, union(first, second, third))
        - quantum_measure(kernel, union(first, second))
        - quantum_measure(kernel, union(first, third))
        - quantum_measure(kernel, union(second, third))
        + quantum_measure(kernel, first)
        + quantum_measure(kernel, second)
        + quantum_measure(kernel, third)
    )


def covariance_residual(kernel, actions, labels):
    size = len(labels)
    worst = 0.0
    for action in actions:
        permutation = [
            labels.index(tuple(int(value) for value in
                               (action.T @ np.asarray(g, dtype=int)) % MOD))
            for g in labels
        ]
        full = permutation + [size + value for value in permutation]
        transformed = kernel[np.ix_(full, full)]
        worst = max(worst, max_abs(transformed - kernel))
    return worst


def main():
    retained = load("diamond_retained", "retained_information_rg.py")
    labels = tuple(retained.closure.LABELS)
    orbits, actions = dual_character_orbits(retained, labels)
    functions = [orbit_function(orbit, labels) for orbit in orbits]

    rows = []
    for scale in SCALES:
        for lam in LAMBDAS:
            p = probabilities(retained, scale, lam)
            expectations = np.asarray([
                float(np.dot(p, function).real) for function in functions
            ])
            # A convex orbit mixture has expectation dot(w,expectations).
            # At finite scale the only zero-expectation orbit is selected.
            zero_orbits = np.flatnonzero(np.abs(expectations) < TOL)
            unique = len(zero_orbits) == 1
            selected = int(zero_orbits[0]) if unique else None
            overlap = functions[selected] if unique else np.zeros(len(labels))
            kernel = build_kernel(p, overlap)
            size = len(labels)

            order_swap = list(range(size, 2 * size)) + list(range(size))
            swapped = kernel[np.ix_(order_swap, order_swap)]
            pulled_order_kernel = np.asarray([
                [sum(kernel[o * size + g, q * size + g]
                     for g in range(size)) for q in range(2)]
                for o in range(2)
            ])

            # A diagonal unread spectator must factor and disappear on
            # marginalization.
            spectator_probability = np.asarray((0.2, 0.3, 0.5))
            with_spectator = np.kron(kernel, np.diag(spectator_probability))
            marginalized = np.zeros_like(kernel)
            for left in range(2 * size):
                for right in range(2 * size):
                    marginalized[left, right] = sum(
                        with_spectator[3 * left + s, 3 * right + s]
                        for s in range(3)
                    )

            sector_measures = np.asarray([
                quantum_measure(kernel, (g, size + g)) for g in range(size)
            ])
            row = {
                "scale": scale,
                "lambda": lam,
                "probabilities": p.tolist(),
                "orbit_expectations": expectations.tolist(),
                "zero_expectation_orbits": zero_orbits.tolist(),
                "unique_selected_orbit": unique,
                "selected_orbit": selected,
                "overlap_z": [[float(value.real), float(value.imag)]
                              for value in overlap],
                "normalization_residual": abs(
                    quantum_measure(kernel, range(2 * size)) - 1.0
                ),
                "minimum_eigenvalue": float(
                    np.min(np.linalg.eigvalsh(kernel)).real
                ),
                "Hermiticity_residual": max_abs(kernel - kernel.conj().T),
                "diagonal_residual": max_abs(
                    np.diag(kernel) - np.tile(p / 2.0, 2)
                ),
                "off_interface_residual": max(
                    abs(kernel[g, size + h])
                    for g in range(size) for h in range(size) if g != h
                ),
                "order_exchange_residual": max_abs(swapped - kernel),
                "S3_covariance_residual": covariance_residual(
                    kernel, actions, labels
                ),
                "grade2_residual": grade2_residual(kernel),
                "parent_pullback_residual": max_abs(
                    pulled_order_kernel - np.eye(2) / 2.0
                ),
                "spectator_marginal_residual": max_abs(
                    marginalized - kernel
                ),
                "sector_quantum_measures": sector_measures.tolist(),
                "sector_classical_probabilities": p.tolist(),
                "sector_measure_ratios": (sector_measures / p).tolist(),
            }
            rows.append(row)
            print(
                f"scale={scale:.2f} lambda={lam:.2f}: "
                f"expect={np.round(expectations, 6)} orbit={selected} "
                f"minEig={row['minimum_eigenvalue']:.2e} "
                f"norm={row['normalization_residual']:.2e}",
                flush=True,
            )

    selected_indices = {row["selected_orbit"] for row in rows}
    uniform_probability = np.ones(len(labels)) / len(labels)
    uniform_expectations = np.asarray([
        float(np.dot(uniform_probability, function).real)
        for function in functions
    ])
    uniform_zero_orbits = np.flatnonzero(
        np.abs(uniform_expectations) < TOL
    )
    maximum_residual = max(
        max(
            row["normalization_residual"], row["Hermiticity_residual"],
            row["diagonal_residual"], row["off_interface_residual"],
            row["order_exchange_residual"], row["S3_covariance_residual"],
            row["grade2_residual"], row["parent_pullback_residual"],
            row["spectator_marginal_residual"],
            max(0.0, -row["minimum_eigenvalue"]),
        )
        for row in rows
    )
    decision = {
        "unique_character_orbit_selected_at_all_finite_scales": (
            all(row["unique_selected_orbit"] for row in rows)
            and len(selected_indices) == 1
        ),
        "selected_orbit_index": next(iter(selected_indices))
        if len(selected_indices) == 1 else None,
        "maximum_gate_residual": maximum_residual,
        "nonclassical_sector_redistribution": any(
            max_abs(np.asarray(row["sector_measure_ratios"]) - 1.0) > 0.1
            for row in rows
        ),
        "decorated_diamond_kernel_pass": False,
        "geometry_marginal_changed": False,
        "unique_at_exact_uniform_fixed_point": len(uniform_zero_orbits) == 1,
        "continuous_finite_scale_branch_has_a_uniform_limit": True,
    }
    decision["decorated_diamond_kernel_pass"] = bool(
        decision["unique_character_orbit_selected_at_all_finite_scales"]
        and maximum_residual < TOL
        and decision["nonclassical_sector_redistribution"]
    )

    result = {
        "experiment": "classified decorated diamond decoherence kernel",
        "history_space": "two linear extensions x final G=Z3^2 interface",
        "diagonal": "legal conditional decoration probability p_g/2 per order",
        "offdiagonal": "same-interface archive Gram overlap p_g z(g)/2",
        "archive_overlap_class": (
            "normalized positive-definite functions on G; nonnegative "
            "Fourier weights constant on S3+conjugation character orbits"
        ),
        "character_orbits": [
            [labels[index] for index in orbit] for orbit in orbits
        ],
        "orbit_functions": [
            [[float(value.real), float(value.imag)] for value in function]
            for function in functions
        ],
        "rows": rows,
        "uniform_fixed_point_audit": {
            "orbit_expectations": uniform_expectations.tolist(),
            "zero_expectation_orbits": uniform_zero_orbits.tolist(),
            "interpretation": (
                "finite-scale uniqueness is lost exactly at the uniform "
                "endpoint; the selected six-character branch still has a "
                "continuous limit, but continuity becomes an extra criterion"
            ),
        },
        "decision": decision,
        "scope": (
            "conditional decorated diamond; CSG geometry factors multiply "
            "the diagonal and kernel block. Full multi-diamond quantum Bell "
            "consistency and geometric redistribution are not yet proved."
        ),
    }
    (HERE / "decorated_diamond_decoherence_kernel.json").write_text(
        json.dumps(result, indent=2), encoding="utf-8"
    )
    print("=== decision ===")
    print(json.dumps(decision, indent=2))
    print("DECORATED DIAMOND DECOHERENCE KERNEL COMPLETE")


if __name__ == "__main__":
    main()
