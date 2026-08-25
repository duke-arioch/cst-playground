"""Exact small-causet gate for state-first completion response.

The gate compares Sorkin--Johnston covariances for the K2,2 parent and three
five-event children.  It tests the symmetry-protected completion-odd response,
not a fitted growth probability.
"""

from __future__ import annotations

import json
from pathlib import Path

import numpy as np


HERE = Path(__file__).resolve().parent
PARENT_MASK = 204
PARENT_COUNT = 4
SUPPORT_MINUS = 7
SUPPORT_MINUS_REFLECTED = 11
SUPPORT_PLUS = 15
TOL = 1.0e-10


def child_mask(parent_mask: int, count: int, support: int) -> int:
    child_count = count + 1
    result = 0
    for source in range(count):
        for target in range(count):
            if (parent_mask >> (source * count + target)) & 1:
                result |= 1 << (source * child_count + target)
    for source in range(count):
        if (support >> source) & 1:
            result |= 1 << (source * child_count + count)
    return result


def causal_matrix(mask: int, count: int) -> np.ndarray:
    return np.asarray([
        [float((mask >> (source * count + target)) & 1)
         for target in range(count)]
        for source in range(count)
    ])


def link_matrix(causal: np.ndarray) -> np.ndarray:
    count = causal.shape[0]
    result = np.zeros_like(causal)
    for source in range(count):
        for target in range(count):
            if not causal[source, target]:
                continue
            if not any(
                causal[source, middle] and causal[middle, target]
                for middle in range(count)
            ):
                result[source, target] = 1.0
    return result


def geometry(mask: int, count: int) -> dict[str, np.ndarray]:
    causal = causal_matrix(mask, count)
    return {"causal": causal, "link": link_matrix(causal)}


def kernel(data: dict[str, np.ndarray], family: str,
           parameter: float) -> np.ndarray:
    causal = data["causal"]
    link = data["link"]
    if family == "interval":
        return link + parameter * (causal - link)
    if family == "path":
        return causal + parameter * (causal @ causal)
    raise ValueError(f"unknown kernel family {family}")


def sj_state(retarded_upper: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    delta = retarded_upper.T - retarded_upper
    hermitian = 1j * delta
    values, vectors = np.linalg.eigh(hermitian)
    covariance = (
        (vectors * np.maximum(values, 0.0)) @ vectors.conj().T
    )
    return covariance, delta


def max_abs(value: np.ndarray) -> float:
    return float(np.max(np.abs(np.asarray(value))))


def block_sum(left: np.ndarray, right: np.ndarray) -> np.ndarray:
    result = np.zeros(
        (left.shape[0] + right.shape[0], left.shape[1] + right.shape[1]),
        dtype=left.dtype,
    )
    result[:left.shape[0], :left.shape[1]] = left
    result[left.shape[0]:, left.shape[1]:] = right
    return result


def permutation_matrix(permutation: tuple[int, ...]) -> np.ndarray:
    result = np.zeros((len(permutation), len(permutation)))
    for old, new in enumerate(permutation):
        result[new, old] = 1.0
    return result


def serial(value):
    if isinstance(value, dict):
        return {key: serial(item) for key, item in value.items()}
    if isinstance(value, (list, tuple)):
        return [serial(item) for item in value]
    if isinstance(value, np.ndarray):
        if np.iscomplexobj(value):
            return [
                [[float(item.real), float(item.imag)] for item in row]
                for row in value
            ]
        return value.tolist()
    if isinstance(value, (np.floating, np.integer)):
        return value.item()
    return value


def evaluate(family: str, parameter: float, geometries: dict) -> dict:
    parent_kernel = kernel(geometries["parent"], family, parameter)
    parent_w, parent_delta = sj_state(parent_kernel)
    odd = np.asarray([0.0, 0.0, 1.0, -1.0]) / np.sqrt(2.0)

    child_rows = {}
    positivity_floor = float(np.min(np.linalg.eigvalsh(parent_w)))
    commutator_residual = max_abs(
        parent_w - parent_w.T - 1j * parent_delta
    )
    for name in ("minus", "minus_reflected", "plus"):
        child_kernel = kernel(geometries[name], family, parameter)
        child_w, child_delta = sj_state(child_kernel)
        old_w = child_w[:PARENT_COUNT, :PARENT_COUNT]
        old_delta = child_delta[:PARENT_COUNT, :PARENT_COUNT]
        update = old_w - parent_w
        activation = float(np.real(odd.conj() @ update @ odd))
        positivity_floor = min(
            positivity_floor,
            float(np.min(np.linalg.eigvalsh(child_w))),
        )
        commutator_residual = max(
            commutator_residual,
            max_abs(child_w - child_w.T - 1j * child_delta),
        )
        child_rows[name] = {
            "activation": activation,
            "old_state_update_frobenius": float(np.linalg.norm(update)),
            "old_commutator_change_residual": max_abs(
                old_delta - parent_delta
            ),
            "odd_commutator_null_norm": float(
                np.linalg.norm(child_delta @ np.pad(odd, (0, 1)))
            ),
            "state_update": update,
            "covariance": child_w,
            "kernel": child_kernel,
        }

    swap5 = permutation_matrix((0, 1, 3, 2, 4))
    covariance_residual = max_abs(
        child_rows["minus_reflected"]["covariance"]
        - swap5 @ child_rows["minus"]["covariance"] @ swap5.T
    )

    # A disconnected spectator is a direct-sum zero block.  The SJ spectral
    # projection must therefore leave the original covariance unchanged.
    spectator_residual = 0.0
    for name, source_kernel in (
        ("parent", parent_kernel),
        ("minus", child_rows["minus"]["kernel"]),
        ("plus", child_rows["plus"]["kernel"]),
    ):
        source_w = parent_w if name == "parent" else child_rows[name]["covariance"]
        with_spectator, _ = sj_state(block_sum(source_kernel, np.zeros((1, 1))))
        spectator_residual = max(
            spectator_residual,
            max_abs(with_spectator[:source_w.shape[0], :source_w.shape[1]] - source_w),
        )

    return {
        "family": family,
        "parameter": parameter,
        "parent_odd_null_norm": float(np.linalg.norm(parent_delta @ odd)),
        "parent_odd_variance": float(np.real(odd.conj() @ parent_w @ odd)),
        "minus_activation": child_rows["minus"]["activation"],
        "minus_reflected_activation": child_rows["minus_reflected"]["activation"],
        "plus_activation": child_rows["plus"]["activation"],
        "minus_old_state_update_frobenius": child_rows["minus"][
            "old_state_update_frobenius"
        ],
        "plus_old_state_update_frobenius": child_rows["plus"][
            "old_state_update_frobenius"
        ],
        "maximum_old_commutator_change_residual": max(
            row["old_commutator_change_residual"]
            for row in child_rows.values()
        ),
        "plus_odd_commutator_null_norm": child_rows["plus"][
            "odd_commutator_null_norm"
        ],
        "minus_odd_commutator_image_norm": child_rows["minus"][
            "odd_commutator_null_norm"
        ],
        "minimum_covariance_eigenvalue": positivity_floor,
        "commutator_identity_residual": commutator_residual,
        "exchange_covariance_residual": covariance_residual,
        "disconnected_spectator_residual": spectator_residual,
    }


def main() -> None:
    geometries = {
        "parent": geometry(PARENT_MASK, PARENT_COUNT),
        "minus": geometry(
            child_mask(PARENT_MASK, PARENT_COUNT, SUPPORT_MINUS), 5
        ),
        "minus_reflected": geometry(
            child_mask(
                PARENT_MASK, PARENT_COUNT, SUPPORT_MINUS_REFLECTED
            ), 5
        ),
        "plus": geometry(
            child_mask(PARENT_MASK, PARENT_COUNT, SUPPORT_PLUS), 5
        ),
    }
    grids = {
        "interval": np.linspace(0.0, 2.0, 81),
        "path": np.linspace(-1.0, 1.0, 81),
    }
    rows = [
        evaluate(family, float(parameter), geometries)
        for family, parameters in grids.items()
        for parameter in parameters
    ]

    maximum_plus = max(abs(row["plus_activation"]) for row in rows)
    minimum_minus = min(row["minus_activation"] for row in rows)
    maximum_minus = max(row["minus_activation"] for row in rows)
    maximum_commutator_change = max(
        row["maximum_old_commutator_change_residual"] for row in rows
    )
    minimum_minus_image = min(
        row["minus_odd_commutator_image_norm"] for row in rows
    )
    maximum_parent_null = max(row["parent_odd_null_norm"] for row in rows)
    maximum_plus_null = max(
        row["plus_odd_commutator_null_norm"] for row in rows
    )
    maximum_positivity_violation = max(
        0.0, -min(row["minimum_covariance_eigenvalue"] for row in rows)
    )
    maximum_ccr = max(row["commutator_identity_residual"] for row in rows)
    maximum_exchange = max(row["exchange_covariance_residual"] for row in rows)
    maximum_spectator = max(
        row["disconnected_spectator_residual"] for row in rows
    )

    result = {
        "experiment": "state-first SJ completion response on K2,2",
        "geometries": {
            name: {
                "causal_matrix": value["causal"],
                "link_matrix": value["link"],
                "relation_count": int(np.sum(value["causal"])),
                "link_count": int(np.sum(value["link"])),
            }
            for name, value in geometries.items()
        },
        "kernel_families": {
            "interval": "L + k(C-L), k in [0,2], link coefficient fixed to 1",
            "path": "C + mu C^2, mu in [-1,1], link coefficient fixed to 1",
        },
        "grid_point_count": len(rows),
        "summary": {
            "maximum_absolute_plus_activation": maximum_plus,
            "minimum_minus_activation": minimum_minus,
            "maximum_minus_activation": maximum_minus,
            "minus_activation_variation_ratio": maximum_minus / minimum_minus,
            "minimum_minus_odd_commutator_image_norm": minimum_minus_image,
            "maximum_parent_odd_null_norm": maximum_parent_null,
            "maximum_plus_odd_null_norm": maximum_plus_null,
            "maximum_old_commutator_change_residual": maximum_commutator_change,
            "maximum_covariance_positivity_violation": maximum_positivity_violation,
            "maximum_commutator_identity_residual": maximum_ccr,
            "maximum_exchange_covariance_residual": maximum_exchange,
            "maximum_disconnected_spectator_residual": maximum_spectator,
        },
        "decision": {
            "sj_covariances_positive_and_canonical_commutator": (
                maximum_positivity_violation < TOL and maximum_ccr < TOL
            ),
            "old_algebra_commutator_unchanged": maximum_commutator_change < TOL,
            "plus_birth_preserves_completion_odd_null_mode": (
                maximum_parent_null < TOL
                and maximum_plus_null < TOL
                and maximum_plus < TOL
            ),
            "minus_birth_activates_completion_odd_mode": (
                minimum_minus_image > TOL and minimum_minus > TOL
            ),
            "exchange_covariant": maximum_exchange < TOL,
            "disconnected_spectator_local": maximum_spectator < TOL,
            "kernel_robust_zero_nonzero_selector_found": (
                maximum_plus < TOL and minimum_minus > TOL
            ),
            "unique_backreaction_strength_found": False,
            "growth_probability_law_found": False,
        },
        "rows": rows,
    }

    output = HERE / "sj_completion_response_gate.json"
    output.write_text(json.dumps(serial(result), indent=2), encoding="utf-8")
    print("SJ completion-response gate")
    print(f"grid points                         : {len(rows)}")
    print(f"max |plus activation|              : {maximum_plus:.3e}")
    print(f"minus activation range             : [{minimum_minus:.12f}, {maximum_minus:.12f}]")
    print(f"minus variation ratio              : {maximum_minus / minimum_minus:.6f}")
    print(f"max old commutator change          : {maximum_commutator_change:.3e}")
    print(f"max positivity violation           : {maximum_positivity_violation:.3e}")
    print(f"max exchange residual              : {maximum_exchange:.3e}")
    print(f"max disconnected spectator residual: {maximum_spectator:.3e}")
    print("zero/nonzero selector              :", result["decision"][
        "kernel_robust_zero_nonzero_selector_found"
    ])
    print("unique strength                    :", result["decision"][
        "unique_backreaction_strength_found"
    ])
    print("saved", output)


if __name__ == "__main__":
    main()
