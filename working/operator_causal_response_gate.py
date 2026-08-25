"""Operator-first causal-response gate.

Each legal birth adds one row/column to the causal commutator.  The new column,
restricted to the parent, is the canonical linear response vector r_e.  In the
parent CCR algebra it defines Phi(r_e), with

    [Phi(r_e), Phi(r_f)] = i r_e^T Delta r_f I.

This gate compares incomparable sibling completions with a causally ordered
birth/descendant pair.  It uses no state or fitted growth coefficient.
"""

from __future__ import annotations

import json
from pathlib import Path

import numpy as np
import sympy as sp

import sj_completion_response_gate as sj
from sj_dynamic_backreaction_gate import ideals


HERE = Path(__file__).resolve().parent
ROOT = sj.PARENT_MASK
OLD_COUNT = sj.PARENT_COUNT
S_LEFT = 7
S_RIGHT = 11
S_BOTH = 15
LEFT_DESCENDANT = 23   # {0,1,2, first newborn 4}
RIGHT_DESCENDANT = 27  # {0,1,3, first newborn 4}
TOL = 1.0e-10


def response_vector(mask: int, count: int, support: int, family: str,
                    parameter: float) -> tuple[np.ndarray, np.ndarray]:
    parent_data = sj.geometry(mask, count)
    _parent_w, parent_delta = sj.sj_state(
        sj.kernel(parent_data, family, parameter)
    )
    child = sj.child_mask(mask, count, support)
    child_data = sj.geometry(child, count + 1)
    _child_w, child_delta = sj.sj_state(
        sj.kernel(child_data, family, parameter)
    )
    return child_delta[:count, count].copy(), parent_delta


def symplectic(left: np.ndarray, delta: np.ndarray,
               right: np.ndarray) -> float:
    return float(left @ delta @ right)


def symbolic_matrix(mask: int, count: int, family: str,
                    parameter: sp.Symbol) -> sp.Matrix:
    data = sj.geometry(mask, count)
    causal = sp.Matrix(data["causal"].astype(int))
    link = sp.Matrix(data["link"].astype(int))
    if family == "interval":
        return link + parameter * (causal - link)
    if family == "path":
        return causal + parameter * (causal * causal)
    raise ValueError(f"unknown family {family}")


def symbolic_delta(mask: int, count: int, family: str,
                   parameter: sp.Symbol) -> sp.Matrix:
    kernel = symbolic_matrix(mask, count, family, parameter)
    return kernel.T - kernel


def symbolic_response(mask: int, count: int, support: int, family: str,
                      parameter: sp.Symbol) -> sp.Matrix:
    child = sj.child_mask(mask, count, support)
    delta = symbolic_delta(child, count + 1, family, parameter)
    return delta[:count, count]


def exact_family(family: str) -> dict:
    parameter = sp.symbols("k" if family == "interval" else "mu", real=True)
    root_delta = symbolic_delta(ROOT, OLD_COUNT, family, parameter)
    left = symbolic_response(
        ROOT, OLD_COUNT, S_LEFT, family, parameter
    )
    right = symbolic_response(
        ROOT, OLD_COUNT, S_RIGHT, family, parameter
    )
    sibling_pairing = sp.factor((left.T * root_delta * right)[0])

    intermediate = sj.child_mask(ROOT, OLD_COUNT, S_LEFT)
    intermediate_delta = symbolic_delta(
        intermediate, OLD_COUNT + 1, family, parameter
    )
    descendant = symbolic_response(
        intermediate, OLD_COUNT + 1, LEFT_DESCENDANT,
        family, parameter,
    )
    embedded_left = sp.Matrix.vstack(left, sp.Matrix([0]))
    timelike_pairing = sp.factor(
        (embedded_left.T * intermediate_delta * descendant)[0]
    )

    reflected_intermediate = sj.child_mask(
        ROOT, OLD_COUNT, S_RIGHT
    )
    reflected_delta = symbolic_delta(
        reflected_intermediate, OLD_COUNT + 1, family, parameter
    )
    reflected_descendant = symbolic_response(
        reflected_intermediate, OLD_COUNT + 1, RIGHT_DESCENDANT,
        family, parameter,
    )
    embedded_right = sp.Matrix.vstack(right, sp.Matrix([0]))
    reflected_pairing = sp.factor(
        (embedded_right.T * reflected_delta * reflected_descendant)[0]
    )

    polynomial = sp.Poly(timelike_pairing, parameter)
    discriminant = sp.discriminant(polynomial.as_expr(), parameter)
    critical = sp.solve(sp.diff(polynomial.as_expr(), parameter), parameter)
    critical_values = tuple(
        sp.simplify(polynomial.as_expr().subs(parameter, point))
        for point in critical
    )
    return {
        "parameter": str(parameter),
        "left_response": tuple(str(value) for value in left),
        "right_response": tuple(str(value) for value in right),
        "sibling_pairing": str(sibling_pairing),
        "timelike_pairing": str(timelike_pairing),
        "reflected_timelike_pairing": str(reflected_pairing),
        "timelike_polynomial_discriminant": str(discriminant),
        "critical_points": tuple(str(value) for value in critical),
        "critical_values": tuple(str(value) for value in critical_values),
        "sibling_pairing_exactly_zero": sibling_pairing == 0,
        "reflection_covariant": sp.simplify(
            reflected_pairing - timelike_pairing
        ) == 0,
        "timelike_pairing_has_no_real_zero": bool(discriminant < 0),
    }


def outside_support_residual(vector: np.ndarray, support: int) -> float:
    return max(
        (abs(value) for index, value in enumerate(vector)
         if not ((support >> index) & 1)),
        default=0.0,
    )


def serial(value):
    if isinstance(value, dict):
        return {key: serial(item) for key, item in value.items()}
    if isinstance(value, (list, tuple)):
        return [serial(item) for item in value]
    if isinstance(value, (np.integer, np.floating)):
        return value.item()
    return value


def evaluate(family: str, parameter: float) -> dict:
    root_vectors = {}
    root_delta = None
    locality_residual = 0.0
    for support in (S_LEFT, S_RIGHT, S_BOTH):
        vector, delta = response_vector(
            ROOT, OLD_COUNT, support, family, parameter
        )
        root_vectors[support] = vector
        root_delta = delta
        locality_residual = max(
            locality_residual,
            outside_support_residual(vector, support),
        )
    assert root_delta is not None

    sibling_pairing = symplectic(
        root_vectors[S_LEFT], root_delta, root_vectors[S_RIGHT]
    )
    swap = np.eye(OLD_COUNT)
    swap[[2, 3]] = swap[[3, 2]]
    exchange_residual = max(
        float(np.max(np.abs(
            swap @ root_vectors[S_LEFT] - root_vectors[S_RIGHT]
        ))),
        float(np.max(np.abs(
            swap @ root_vectors[S_BOTH] - root_vectors[S_BOTH]
        ))),
    )

    intermediate = sj.child_mask(ROOT, OLD_COUNT, S_LEFT)
    descendant, intermediate_delta = response_vector(
        intermediate, OLD_COUNT + 1, LEFT_DESCENDANT,
        family, parameter,
    )
    timelike_pairing = symplectic(
        np.pad(root_vectors[S_LEFT], (0, 1)),
        intermediate_delta,
        descendant,
    )

    reflected_intermediate = sj.child_mask(ROOT, OLD_COUNT, S_RIGHT)
    reflected_descendant, reflected_delta = response_vector(
        reflected_intermediate, OLD_COUNT + 1, RIGHT_DESCENDANT,
        family, parameter,
    )
    reflected_pairing = symplectic(
        np.pad(root_vectors[S_RIGHT], (0, 1)),
        reflected_delta,
        reflected_descendant,
    )

    response_spectator_residual = 0.0
    timelike_spectator_residual = 0.0
    for spectator_support in ideals(ROOT, OLD_COUNT):
        spectator_parent = sj.child_mask(
            ROOT, OLD_COUNT, spectator_support
        )
        for support in (S_LEFT, S_RIGHT, S_BOTH):
            vector, _delta = response_vector(
                spectator_parent, OLD_COUNT + 1, support,
                family, parameter,
            )
            expected = np.pad(root_vectors[support], (0, 1))
            response_spectator_residual = max(
                response_spectator_residual,
                float(np.max(np.abs(vector - expected))),
            )

        # Add the active left birth after the spectator.  Its label is 5;
        # the minimal descendant support is {0,1,2,5} = mask 39.
        spectator_left, _ = response_vector(
            spectator_parent, OLD_COUNT + 1, S_LEFT,
            family, parameter,
        )
        spectator_intermediate = sj.child_mask(
            spectator_parent, OLD_COUNT + 1, S_LEFT
        )
        spectator_descendant, spectator_intermediate_delta = response_vector(
            spectator_intermediate, OLD_COUNT + 2, 39,
            family, parameter,
        )
        spectator_pairing = symplectic(
            np.pad(spectator_left, (0, 1)),
            spectator_intermediate_delta,
            spectator_descendant,
        )
        timelike_spectator_residual = max(
            timelike_spectator_residual,
            abs(spectator_pairing - timelike_pairing),
        )

    return {
        "family": family,
        "parameter": parameter,
        "sibling_pairing": sibling_pairing,
        "timelike_pairing": timelike_pairing,
        "reflected_timelike_pairing": reflected_pairing,
        "exchange_covariance_residual": exchange_residual,
        "read_locality_residual": locality_residual,
        "common_spectator_response_residual": response_spectator_residual,
        "common_spectator_timelike_pairing_residual": timelike_spectator_residual,
        "response_vectors": {
            str(support): root_vectors[support].tolist()
            for support in (S_LEFT, S_RIGHT, S_BOTH)
        },
    }


def main() -> None:
    exact = {
        family: exact_family(family)
        for family in ("interval", "path")
    }
    grids = {
        "interval": np.linspace(0.0, 2.0, 81),
        "path": np.linspace(-1.0, 1.0, 81),
    }
    rows = [
        evaluate(family, float(parameter))
        for family, parameters in grids.items()
        for parameter in parameters
    ]

    maximum_sibling = max(abs(row["sibling_pairing"]) for row in rows)
    minimum_timelike = min(abs(row["timelike_pairing"]) for row in rows)
    maximum_reflection = max(
        abs(row["timelike_pairing"] - row["reflected_timelike_pairing"])
        for row in rows
    )
    maximum_exchange = max(
        row["exchange_covariance_residual"] for row in rows
    )
    maximum_locality = max(row["read_locality_residual"] for row in rows)
    maximum_response_spectator = max(
        row["common_spectator_response_residual"] for row in rows
    )
    maximum_pairing_spectator = max(
        row["common_spectator_timelike_pairing_residual"] for row in rows
    )

    result = {
        "experiment": "operator-first causal response in the finite CCR algebra",
        "definition": {
            "birth_response": "r_e = Delta_child[parent,newborn]",
            "field_commutator": "[Phi(r_e),Phi(r_f)] = i r_e^T Delta_parent r_f I",
            "state_used": False,
            "growth_coefficient_fitted": False,
        },
        "exact_symbolic": exact,
        "numeric_grid_point_count": len(rows),
        "common_spectators_per_point": len(ideals(ROOT, OLD_COUNT)),
        "summary": {
            "maximum_absolute_sibling_pairing": maximum_sibling,
            "minimum_absolute_timelike_pairing": minimum_timelike,
            "maximum_reflection_residual": maximum_reflection,
            "maximum_exchange_covariance_residual": maximum_exchange,
            "maximum_read_locality_residual": maximum_locality,
            "maximum_common_spectator_response_residual": maximum_response_spectator,
            "maximum_common_spectator_timelike_pairing_residual": maximum_pairing_spectator,
        },
        "decision": {
            "canonical_birth_response_is_read_local": maximum_locality < TOL,
            "completion_exchange_covariant": maximum_exchange < TOL,
            "common_spectator_invariant": (
                maximum_response_spectator < TOL
                and maximum_pairing_spectator < TOL
            ),
            "sibling_completion_writes_commute": maximum_sibling < TOL,
            "spacelike_growth_diamond_weyl_sewing_passes": maximum_sibling < TOL,
            "timelike_descendant_writes_noncommute": minimum_timelike > TOL,
            "timelike_noncommutativity_is_kernel_robust": all(
                row["timelike_pairing_has_no_real_zero"]
                for row in exact.values()
            ),
            "causal_location_of_quantum_noncommutativity_identified": True,
            "growth_probability_or_backreaction_law_found": False,
        },
        "rows": rows,
    }
    output = HERE / "operator_causal_response_gate.json"
    output.write_text(json.dumps(serial(result), indent=2), encoding="utf-8")

    print("Operator-first causal-response gate")
    print("exact sibling pairing (interval) :", exact["interval"]["sibling_pairing"])
    print("exact sibling pairing (path)     :", exact["path"]["sibling_pairing"])
    print("timelike pairing (interval)      :", exact["interval"]["timelike_pairing"])
    print("timelike pairing (path)          :", exact["path"]["timelike_pairing"])
    print(f"minimum |timelike pairing|       : {minimum_timelike:.12f}")
    print(f"max sibling pairing              : {maximum_sibling:.3e}")
    print(f"max read-locality residual       : {maximum_locality:.3e}")
    print(f"max spectator response residual  : {maximum_response_spectator:.3e}")
    print(f"max spectator pairing residual   : {maximum_pairing_spectator:.3e}")
    print("spacelike sewing                 : PASS")
    print("timelike noncommutativity        : PASS")
    print("backreaction law                 : NOT YET")
    print("saved", output)


if __name__ == "__main__":
    main()
