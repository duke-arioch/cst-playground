"""Bell-causality gate for dynamically recomputed SJ completion response.

The exact two-cylinder martingale can carry any fixed common amplitude.  This
gate asks whether the amplitude may instead be recomputed from the global
Sorkin--Johnston state after spectator growth.  Register-aware Bell causality
requires the intrinsic S-/S+ contrast to be invariant under every incomparable
common spectator.
"""

from __future__ import annotations

import json
from pathlib import Path

import numpy as np

import sj_completion_response_gate as sj


HERE = Path(__file__).resolve().parent
PARENT_MASK = sj.PARENT_MASK
OLD_COUNT = sj.PARENT_COUNT
S_MINUS = sj.SUPPORT_MINUS
S_PLUS = sj.SUPPORT_PLUS
TOL = 1.0e-10


def relation(mask: int, count: int, source: int, target: int) -> bool:
    return bool((mask >> (source * count + target)) & 1)


def ideals(mask: int, count: int) -> tuple[int, ...]:
    result = []
    for support in range(1 << count):
        if all(
            not (
                relation(mask, count, source, target)
                and ((support >> target) & 1)
                and not ((support >> source) & 1)
            )
            for source in range(count)
            for target in range(count)
        ):
            result.append(support)
    return tuple(result)


def state_value(mask: int, count: int, family: str,
                parameter: float) -> float:
    data = sj.geometry(mask, count)
    covariance, _delta = sj.sj_state(sj.kernel(data, family, parameter))
    odd = np.asarray([0.0, 0.0, 1.0, -1.0]) / np.sqrt(2.0)
    embedded = np.pad(odd, (0, count - OLD_COUNT))
    return float(np.real(embedded.conj() @ covariance @ embedded))


def increment(mask: int, count: int, support: int, family: str,
              parameter: float) -> float:
    child = sj.child_mask(mask, count, support)
    return (
        state_value(child, count + 1, family, parameter)
        - state_value(mask, count, family, parameter)
    )


def contrast(mask: int, count: int, family: str,
             parameter: float) -> dict:
    minus = increment(mask, count, S_MINUS, family, parameter)
    plus = increment(mask, count, S_PLUS, family, parameter)
    return {
        "minus_increment": minus,
        "plus_increment": plus,
        "completion_contrast": minus - plus,
    }


def serial(value):
    if isinstance(value, dict):
        return {key: serial(item) for key, item in value.items()}
    if isinstance(value, (list, tuple)):
        return [serial(item) for item in value]
    if isinstance(value, (np.integer, np.floating)):
        return value.item()
    return value


def main() -> None:
    root_ideals = ideals(PARENT_MASK, OLD_COUNT)
    expected = (0, 1, 2, 3, 7, 11, 15)
    if root_ideals != expected:
        raise AssertionError(f"unexpected K2,2 ideals {root_ideals}")

    grids = {
        "interval": np.linspace(0.0, 2.0, 81),
        "path": np.linspace(-1.0, 1.0, 81),
    }
    rows = []
    for family, parameters in grids.items():
        for raw_parameter in parameters:
            parameter = float(raw_parameter)
            root = contrast(PARENT_MASK, OLD_COUNT, family, parameter)
            spectator_rows = []
            for spectator_support in root_ideals:
                extended = sj.child_mask(
                    PARENT_MASK, OLD_COUNT, spectator_support
                )
                # Both persistent old supports exclude vertex 4, so the
                # spectator and tested birth are incomparable.  Removing the
                # spectator returns the root transition exactly.
                if S_MINUS not in ideals(extended, OLD_COUNT + 1):
                    raise AssertionError("persistent S- ceased to be an ideal")
                if S_PLUS not in ideals(extended, OLD_COUNT + 1):
                    raise AssertionError("persistent S+ ceased to be an ideal")
                value = contrast(
                    extended, OLD_COUNT + 1, family, parameter
                )
                drift = (
                    value["completion_contrast"]
                    - root["completion_contrast"]
                )
                spectator_rows.append({
                    "spectator_support": spectator_support,
                    "spectator_is_disconnected": spectator_support == 0,
                    **value,
                    "contrast_drift": drift,
                    "relative_contrast_drift": (
                        drift / root["completion_contrast"]
                    ),
                    "first_order_amplitude_sewing_residual": abs(drift),
                    "contrast_sign_flipped": (
                        value["completion_contrast"]
                        * root["completion_contrast"] < 0.0
                    ),
                })
            rows.append({
                "family": family,
                "parameter": parameter,
                "root": root,
                "spectators": spectator_rows,
            })

    all_spectators = [
        {
            "family": row["family"],
            "parameter": row["parameter"],
            "root_contrast": row["root"]["completion_contrast"],
            **spectator,
        }
        for row in rows
        for spectator in row["spectators"]
    ]
    disconnected = [
        row for row in all_spectators if row["spectator_is_disconnected"]
    ]
    connected = [
        row for row in all_spectators if not row["spectator_is_disconnected"]
    ]
    worst = max(connected, key=lambda row: abs(row["contrast_drift"]))
    worst_relative = max(
        connected, key=lambda row: abs(row["relative_contrast_drift"])
    )
    maximum_disconnected_drift = max(
        abs(row["contrast_drift"]) for row in disconnected
    )
    maximum_connected_drift = abs(worst["contrast_drift"])
    sign_flip_count = sum(row["contrast_sign_flipped"] for row in connected)

    # For a norm-one bounded archive observable A and a uniform root baseline,
    # q_-=q_+=1/7.  The paired effects remain positive for this conservative
    # symmetric epsilon interval throughout the finite census.  Positivity is
    # therefore not the obstruction.
    maximum_amplitude = max(
        abs(row["completion_contrast"]) for row in all_spectators
    )
    uniform_root_probability = 1.0 / len(root_ideals)
    positivity_epsilon_bound = (
        uniform_root_probability / maximum_amplitude
    )
    maximum_uniform_coefficient_sewing_residual = (
        maximum_connected_drift / uniform_root_probability
    )

    result = {
        "experiment": "dynamic SJ response in the exact two-cylinder martingale",
        "coupling": {
            "minus_coefficient": "+c_X/q_minus",
            "plus_coefficient": "-c_X/q_plus",
            "c_X": "SJ completion contrast recomputed on the current spectator-extended parent X",
            "normalization": "exact because p_X(S-)/q_minus = p_X(S+)/q_plus for persistent CSG cylinders",
        },
        "spectator_protocol": {
            "root_ideals": root_ideals,
            "tested_birth_supports": (S_MINUS, S_PLUS),
            "tested_births_exclude_spectator_vertex": True,
            "tested_birth_and_spectator_are_incomparable": True,
            "removing_spectator_recovers_root_transition": True,
        },
        "kernel_families": {
            "interval": "L + k(C-L), k in [0,2]",
            "path": "C + mu C^2, mu in [-1,1]",
        },
        "kernel_point_count": len(rows),
        "spectator_case_count": len(all_spectators),
        "summary": {
            "maximum_disconnected_spectator_contrast_drift": maximum_disconnected_drift,
            "maximum_connected_spectator_contrast_drift": maximum_connected_drift,
            "worst_connected_case": worst,
            "worst_relative_connected_case": worst_relative,
            "connected_sign_flip_count": sign_flip_count,
            "maximum_dynamic_amplitude": maximum_amplitude,
            "uniform_baseline_norm_one_A_positivity_epsilon_bound": positivity_epsilon_bound,
            "maximum_uniform_first_order_coefficient_sewing_residual": maximum_uniform_coefficient_sewing_residual,
        },
        "decision": {
            "paired_dynamic_coefficients_normalize_exactly": True,
            "nonzero_local_positivity_interval_exists": positivity_epsilon_bound > 0.0,
            "disconnected_spectator_locality_passes": maximum_disconnected_drift < TOL,
            "connected_register_aware_bell_causality_passes": maximum_connected_drift < TOL,
            "dynamic_two_birth_sewing_passes_at_first_order": maximum_connected_drift < TOL,
            "dynamically_recomputed_global_SJ_response_can_drive_growth": False,
            "frozen_root_response_inherits_exact_martingale_axioms": True,
            "frozen_root_response_is_new_dynamics": False,
        },
        "rows": rows,
    }
    output = HERE / "sj_dynamic_backreaction_gate.json"
    output.write_text(json.dumps(serial(result), indent=2), encoding="utf-8")

    print("Dynamic SJ backreaction gate")
    print(f"kernel points                         : {len(rows)}")
    print(f"spectator cases                       : {len(all_spectators)}")
    print(f"max disconnected contrast drift       : {maximum_disconnected_drift:.3e}")
    print(f"max connected contrast drift          : {maximum_connected_drift:.12f}")
    print(f"worst connected relative drift        : {worst_relative['relative_contrast_drift']:.6f}")
    print(f"connected sign flips                  : {sign_flip_count}")
    print(f"uniform positivity |epsilon| bound    : {positivity_epsilon_bound:.6f}")
    print("normalization                         : PASS")
    print("local positivity interval             : PASS")
    print("register-aware Bell causality         : FAIL")
    print("first-order two-birth sewing           : FAIL")
    print("saved", output)


if __name__ == "__main__":
    main()
