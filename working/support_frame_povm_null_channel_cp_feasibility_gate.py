"""Convex feasibility test for the full-rank null branch at 4-to-3.

Cap effects are rank one, so their operations are parameterized exactly by
post-measurement density matrices.  The null operations are represented by
real Choi matrices.  All four deletion naturality squares, branch effects,
and unit-trace conditions are affine.  Alternating orthogonal projection
between that affine space and the product PSD cone is a dependency-free SDP
feasibility method for this small gate.

This is a finite numerical construction/obstruction probe, not an analytic
all-n theorem.
"""

from __future__ import annotations

import json
from pathlib import Path

import numpy as np
from scipy.optimize import differential_evolution, minimize

from support_frame_povm_cp_instrument_lift_gate import deletion_comparison
from support_frame_povm_projective_tower_gate import frame_parent
from support_two_cycle_shared_pair_descent_gate import max_abs


HERE = Path(__file__).resolve().parent
OUT = HERE / "support_frame_povm_null_channel_cp_feasibility_gate.json"


def layout(n):
    blocks = []
    for outcome in range(1, n + 1):
        blocks.append((f"target_cap_{outcome}", n))
    for outcome in range(1, n + 2):
        blocks.append((f"source_cap_{outcome}", n + 1))
    blocks.extend((("target_null_choi", n * n), ("source_null_choi", (n + 1) ** 2)))
    offsets = {}
    start = 0
    for name, dimension in blocks:
        stop = start + dimension * dimension
        offsets[name] = (start, stop, dimension)
        start = stop
    return blocks, offsets, start


def unpack(vector, offsets):
    return {
        name: vector[start:stop].reshape(dimension, dimension)
        for name, (start, stop, dimension) in offsets.items()
    }


def partial_trace_output(choi, dimension):
    result = np.zeros((dimension, dimension))
    for a in range(dimension):
        for b in range(dimension):
            result[a, b] = sum(
                choi[a * dimension + mu, b * dimension + mu]
                for mu in range(dimension)
            )
    return result


def heisenberg_from_choi(choi, matrix, dimension):
    output = np.zeros((dimension, dimension))
    for a in range(dimension):
        for b in range(dimension):
            block = choi[
                a * dimension:(a + 1) * dimension,
                b * dimension:(b + 1) * dimension,
            ]
            output[b, a] = np.trace(matrix @ block)
    return output


def affine_residual(vector, n, lam, offsets):
    blocks = unpack(vector, offsets)
    residual = []
    for matrix in blocks.values():
        residual.extend((matrix - matrix.T).ravel())

    target_states = {
        outcome: blocks[f"target_cap_{outcome}"]
        for outcome in range(1, n + 1)
    }
    source_states = {
        outcome: blocks[f"source_cap_{outcome}"]
        for outcome in range(1, n + 2)
    }
    for state in list(target_states.values()) + list(source_states.values()):
        residual.append(float(np.trace(state)) - 1.0)

    target_effects = frame_parent(n, lam)["effects"]
    source_effects = frame_parent(n + 1, lam)["effects"]
    target_choi = blocks["target_null_choi"]
    source_choi = blocks["source_null_choi"]
    residual.extend((
        partial_trace_output(target_choi, n) - target_effects[0].T
    ).ravel())
    residual.extend((
        partial_trace_output(source_choi, n + 1) - source_effects[0].T
    ).ravel())

    for deleted in range(n + 1):
        comparison, remaining = deletion_comparison(n, deleted)
        for target_index, source_index in enumerate(remaining, start=1):
            residual.extend((
                source_states[source_index + 1]
                - comparison.T @ target_states[target_index] @ comparison
            ).ravel())

        deleted_effect = source_effects[deleted + 1]
        deleted_state = source_states[deleted + 1]
        for a in range(n + 1):
            for b in range(n + 1):
                matrix = np.zeros((n + 1, n + 1))
                matrix[a, b] = 1.0
                source_null = heisenberg_from_choi(
                    source_choi, matrix, n + 1
                )
                source_deleted = (
                    np.trace(deleted_state @ matrix) * deleted_effect
                )
                left = comparison @ (source_null + source_deleted) @ comparison.T
                compressed = comparison @ matrix @ comparison.T
                right = heisenberg_from_choi(target_choi, compressed, n)
                residual.extend((left - right).ravel())
    return np.asarray(residual)


def psd_project(vector, offsets):
    projected = vector.copy()
    for start, stop, dimension in offsets.values():
        matrix = projected[start:stop].reshape(dimension, dimension)
        matrix = (matrix + matrix.T) / 2.0
        values, vectors = np.linalg.eigh(matrix)
        matrix = (vectors * np.maximum(values, 0.0)) @ vectors.T
        projected[start:stop] = matrix.ravel()
    return projected


def minimum_block_eigenvalue(vector, offsets):
    blocks = unpack(vector, offsets)
    return float(min(
        np.min(np.linalg.eigvalsh((matrix + matrix.T) / 2.0))
        for matrix in blocks.values()
    ))


def solve(n, lam, maximum_iterations=4000):
    _, offsets, variable_count = layout(n)
    zero = np.zeros(variable_count)
    offset = affine_residual(zero, n, lam, offsets)
    design = np.empty((len(offset), variable_count))
    for index in range(variable_count):
        unit = np.zeros(variable_count)
        unit[index] = 1.0
        design[:, index] = affine_residual(
            unit, n, lam, offsets
        ) - offset

    particular, _, rank, _ = np.linalg.lstsq(design, -offset, rcond=None)
    _, _, right = np.linalg.svd(design, full_matrices=True)
    null_basis = right[int(rank):].T

    def affine_project(vector):
        if null_basis.shape[1] == 0:
            return particular.copy()
        difference = vector - particular
        return particular + null_basis @ (null_basis.T @ difference)

    vector = affine_project(psd_project(particular, offsets))
    best = None
    for iteration in range(maximum_iterations + 1):
        psd_vector = psd_project(vector, offsets)
        cone_distance = float(np.linalg.norm(vector - psd_vector))
        vector = affine_project(psd_vector)
        affine_error = max_abs(design @ vector + offset)
        minimum_eigenvalue = minimum_block_eigenvalue(vector, offsets)
        score = max(cone_distance, affine_error, max(0.0, -minimum_eigenvalue))
        if best is None or score < best[0]:
            best = (score, iteration, cone_distance, affine_error, minimum_eigenvalue, vector.copy())
        if score < 2.0e-9:
            break

    score, iteration, cone_distance, affine_error, minimum_eigenvalue, vector = best

    null_names = ("target_null_choi", "source_null_choi")

    def null_margin(parameters):
        candidate = particular + null_basis @ parameters
        candidate_blocks = unpack(candidate, offsets)
        return float(min(
            np.min(np.linalg.eigvalsh(
                (candidate_blocks[name] + candidate_blocks[name].T) / 2.0
            ))
            for name in null_names
        ))

    if null_basis.shape[1]:
        rough = differential_evolution(
            lambda parameters: -null_margin(parameters),
            bounds=[(-4.0, 4.0)] * null_basis.shape[1],
            seed=1729,
            tol=1.0e-9,
            maxiter=160,
            polish=False,
            workers=1,
        )
        polished = minimize(
            lambda parameters: -null_margin(parameters),
            rough.x,
            method="Nelder-Mead",
            options={"maxiter": 5000, "xatol": 1.0e-11, "fatol": 1.0e-11},
        )
        optimized_null_margin = null_margin(polished.x)
    else:
        optimized_null_margin = null_margin(np.zeros(0))
    blocks = unpack(vector, offsets)
    null_minima = {
        name: float(np.min(np.linalg.eigvalsh((blocks[name] + blocks[name].T) / 2.0)))
        for name in ("target_null_choi", "source_null_choi")
    }
    state_minimum = float(min(
        np.min(np.linalg.eigvalsh((matrix + matrix.T) / 2.0))
        for name, matrix in blocks.items() if "cap" in name
    ))
    return {
        "lambda": lam,
        "variable_count": variable_count,
        "equation_count": len(offset),
        "affine_rank": int(rank),
        "affine_nullity": int(variable_count - rank),
        "iterations": iteration,
        "feasibility_score": score,
        "cone_distance": cone_distance,
        "affine_residual": affine_error,
        "minimum_block_eigenvalue": minimum_eigenvalue,
        "minimum_cap_state_eigenvalue": state_minimum,
        "null_choi_minimum_eigenvalues": null_minima,
        "optimized_maximum_null_choi_minimum_eigenvalue": optimized_null_margin,
        "optimized_null_Choi_PSD": optimized_null_margin > -2.0e-8,
        "numerical_feasible": score < 2.0e-8,
    }


def main():
    n = 3
    lambdas = (0.001, 0.01, 0.1, 0.5, 0.9, 1.0)
    rows = [solve(n, lam) for lam in lambdas]
    feasible = [row["lambda"] for row in rows if row["numerical_feasible"]]
    infeasible = [row["lambda"] for row in rows if not row["numerical_feasible"]]
    payload = {
        "gate": "full-rank null-channel CP feasibility at the 4-to-3 frame square",
        "scope": "finite real-Choi alternating-projection feasibility scan; a positive row is a numerical construction, while a negative row is not a dual obstruction certificate",
        "rows": rows,
        "feasible_lambdas": feasible,
        "unresolved_or_infeasible_lambdas": infeasible,
        "interpretation": (
            "the scan asks whether the full-rank null operation can absorb the "
            "deleted-cap incompatibility while every retained rank-one branch "
            "remains natural for all four deletions"
        ),
    }
    OUT.write_text(json.dumps(payload, indent=2), encoding="utf-8")
    print("=== FRAME-POVM NULL-CHANNEL CP FEASIBILITY ===")
    for row in rows:
        print(
            f"lambda={row['lambda']:.2f} score={row['feasibility_score']:.3e} "
            f"minEig={row['minimum_block_eigenvalue']:.3e} "
            f"optNull={row['optimized_maximum_null_choi_minimum_eigenvalue']:.3e} "
            f"feasible={row['numerical_feasible']}"
        )
    print(f"wrote {OUT}")


if __name__ == "__main__":
    main()
