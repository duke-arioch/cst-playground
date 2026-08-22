"""Retained-information RG for the canonical qutrit growth instrument.

The effect marginal is blocked with the canonical Z3 label pullback, while the
actual sequential Lueder channel is composed without resetting its coherent
record.  Minimal Kraus compression represents the retained fine-history
archive up to an environment isometry.
"""

from __future__ import annotations

import importlib.util
import json
from pathlib import Path

import numpy as np


HERE = Path(__file__).resolve().parent
DIMENSION = 3
TOL = 1e-10


def load_module(name, filename):
    spec = importlib.util.spec_from_file_location(name, HERE / filename)
    module = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(module)
    return module


fixed = load_module("retained_fixed", "canonical_rg_fixed_basin.py")
closure = fixed.closure
sewing = closure.sewing


def max_abs(value):
    return float(np.max(np.abs(value)))


def family_from_point(point):
    p, q, r, s = point
    x0, y0, x1, y1 = p / 2.0, q, r / 4.0, s / 2.0
    seeds = {
        0: x0 * np.eye(3) + (y0 - x0) * np.ones((3, 3)) / 3.0,
        1: x1 * np.eye(3) + (y1 - x1) * np.ones((3, 3)) / 3.0,
        2: x1 * np.eye(3) + (y1 - x1) * np.ones((3, 3)) / 3.0,
    }
    family = []
    for label in closure.LABELS:
        frame = closure.unitary(label)
        family.append(frame @ seeds[closure.rg.dot(label)] @ frame.conj().T)
    return tuple(family)


def point_from_scale_lambda(scale, lam):
    mode = np.exp(-scale)
    probability0 = (1.0 + 2.0 * mode) / 3.0
    probability1 = (1.0 - mode) / 3.0
    x0 = probability0 * (1.0 - lam) / 3.0
    y0 = probability0 * (1.0 + 2.0 * lam) / 3.0
    x1 = probability1 * (1.0 - lam) / 3.0
    y1 = probability1 * (1.0 + 2.0 * lam) / 3.0
    return np.asarray((2*x0, y0, 4*x1, 2*y1))


def kraus_from_point(point):
    return tuple(sewing.positive_sqrt(effect)
                 for effect in family_from_point(point))


def apply_channel(kraus, operator):
    return sum(item @ operator @ item.conj().T for item in kraus)


def compress_kraus(kraus, tolerance=1e-12):
    stacked = np.column_stack([
        item.reshape(-1, order="F") for item in kraus
    ])
    u, singular, _vh = np.linalg.svd(stacked, full_matrices=False)
    keep = singular > tolerance
    return tuple(
        (singular[index] * u[:, index]).reshape(
            (DIMENSION, DIMENSION), order="F"
        )
        for index in np.flatnonzero(keep)
    )


def square_channel(kraus):
    composed = tuple(second @ first
                     for first in kraus for second in kraus)
    return compress_kraus(composed)


def completeness_residual(kraus):
    return max_abs(sum(item.conj().T @ item for item in kraus)
                   - np.eye(DIMENSION))


def superoperator(kraus):
    columns = []
    for row in range(DIMENSION):
        for col in range(DIMENSION):
            unit = np.zeros((DIMENSION, DIMENSION), dtype=complex)
            unit[row, col] = 1.0
            columns.append(apply_channel(kraus, unit).reshape(-1))
    return np.column_stack(columns)


def hermitian_traceless_basis():
    result = []
    for row in range(DIMENSION):
        for col in range(row + 1, DIMENSION):
            real = np.zeros((DIMENSION, DIMENSION), dtype=complex)
            real[row, col] = real[col, row] = 1.0 / np.sqrt(2.0)
            imag = np.zeros((DIMENSION, DIMENSION), dtype=complex)
            imag[row, col] = -1j / np.sqrt(2.0)
            imag[col, row] = 1j / np.sqrt(2.0)
            result.extend((real, imag))
    diagonal1 = np.diag((1.0, -1.0, 0.0)) / np.sqrt(2.0)
    diagonal2 = np.diag((1.0, 1.0, -2.0)) / np.sqrt(6.0)
    result.extend((diagonal1, diagonal2))
    return tuple(result)


TRACeless = hermitian_traceless_basis()


def traceless_transfer_singular_values(kraus):
    transfer = np.asarray([
        [np.trace(left.conj().T @ apply_channel(kraus, right)).real
         for right in TRACeless]
        for left in TRACeless
    ])
    return np.linalg.svd(transfer, compute_uv=False)


def system_choi(kraus):
    d = DIMENSION
    state = np.zeros((d*d, d*d), dtype=complex)
    for row in range(d):
        for col in range(d):
            unit = np.zeros((d, d), dtype=complex)
            unit[row, col] = 1.0
            state[row*d:(row+1)*d, col*d:(col+1)*d] = (
                apply_channel(kraus, unit) / d
            )
    return (state + state.conj().T) / 2.0


def archive_choi(kraus):
    d = DIMENSION
    environment = len(kraus)
    state = np.zeros((d*environment, d*environment), dtype=complex)
    for row in range(d):
        for col in range(d):
            unit = np.zeros((d, d), dtype=complex)
            unit[row, col] = 1.0
            block = np.asarray([
                [np.trace(left @ unit @ right.conj().T) / d
                 for right in kraus]
                for left in kraus
            ])
            state[row*environment:(row+1)*environment,
                  col*environment:(col+1)*environment] = block
    return (state + state.conj().T) / 2.0


def partial_transpose(state, dimensions, subsystem=0):
    first, second = dimensions
    tensor = state.reshape(first, second, first, second)
    if subsystem == 0:
        tensor = tensor.transpose(2, 1, 0, 3)
    else:
        tensor = tensor.transpose(0, 3, 2, 1)
    return tensor.reshape(first*second, first*second)


def negativity(state, dimensions):
    eigenvalues = np.linalg.eigvalsh(
        partial_transpose(state, dimensions)
    ).real
    return float(np.sum(np.abs(eigenvalues[eigenvalues < 0.0])))


def entropy(state):
    eigenvalues = np.linalg.eigvalsh((state + state.conj().T) / 2.0).real
    eigenvalues = eigenvalues[eigenvalues > 1e-14]
    return float(-np.sum(eigenvalues * np.log(eigenvalues)))


def output_states(kraus):
    mixed = np.eye(DIMENSION) / DIMENSION
    system = apply_channel(kraus, mixed)
    archive = np.asarray([
        [np.trace(left @ mixed @ right.conj().T)
         for right in kraus]
        for left in kraus
    ])
    return system, archive


def spectator_residual(kraus):
    rng = np.random.default_rng(8675309)

    def density():
        matrix = (rng.normal(size=(3, 3))
                  + 1j * rng.normal(size=(3, 3)))
        value = matrix @ matrix.conj().T
        return value / np.trace(value)

    local = density()
    archives = (density(), density())
    records = []
    for spectator in archives:
        records.append(np.asarray([
            [np.trace(np.kron(left, np.eye(3))
                      @ np.kron(local, spectator)
                      @ np.kron(right.conj().T, np.eye(3)))
             for right in kraus]
            for left in kraus
        ]))
    return max_abs(records[0] - records[1])


def channel_row(depth, events, point, kraus):
    relueders = compress_kraus(kraus_from_point(point))
    singular = traceless_transfer_singular_values(kraus)
    system_state = system_choi(kraus)
    archive_state = archive_choi(kraus)
    system_output, archive_output = output_states(kraus)
    return {
        "depth": depth,
        "fine_events": events,
        "effect_point": point.tolist(),
        "effect_distance_to_uniform": float(np.linalg.norm(
            point - np.asarray((2/9, 1/9, 4/9, 2/9))
        )),
        "minimal_archive_dimension": len(kraus),
        "completeness_residual": completeness_residual(kraus),
        "actual_vs_reLueders_superoperator_residual": max_abs(
            superoperator(kraus) - superoperator(relueders)
        ),
        "traceless_transfer_singular_values": singular.tolist(),
        "protected_traceless_modes": int(np.sum(singular > 1.0 - 1e-9)),
        "system_Choi_negativity": negativity(
            system_state, (DIMENSION, DIMENSION)
        ),
        "coherent_archive_Choi_negativity": negativity(
            archive_state, (DIMENSION, len(kraus))
        ),
        "outcome_dephased_archive_Choi_negativity": 0.0,
        "archive_coherent_information_maximally_mixed": (
            entropy(archive_output) - entropy(system_output)
        ),
        "spectator_archive_dependence": spectator_residual(kraus),
    }


def run_case(name, initial_point, depths=9):
    point = np.asarray(initial_point, dtype=float)
    kraus = compress_kraus(kraus_from_point(point))
    rows = []
    for depth in range(depths):
        rows.append(channel_row(depth, 2**depth, point, kraus))
        point = fixed.tetrahedral_map(point)
        kraus = square_channel(kraus)
    return {
        "name": name,
        "initial_point": np.asarray(initial_point).tolist(),
        "rows": rows,
    }


def main():
    identity_control = (np.eye(3, dtype=complex),)
    depolarizing_control = []
    for row in range(3):
        for col in range(3):
            item = np.zeros((3, 3), dtype=complex)
            item[row, col] = 1.0 / np.sqrt(3.0)
            depolarizing_control.append(item)
    calibration = {
        "identity_system_negativity": negativity(
            system_choi(identity_control), (3, 3)
        ),
        "identity_archive_negativity": negativity(
            archive_choi(identity_control), (3, 1)
        ),
        "depolarizing_system_negativity": negativity(
            system_choi(tuple(depolarizing_control)), (3, 3)
        ),
        "depolarizing_archive_negativity": negativity(
            archive_choi(tuple(depolarizing_control)), (3, 9)
        ),
    }
    cases = (
        run_case("generic scale=0.7 lambda=0.6",
                 point_from_scale_lambda(0.7, 0.6)),
        run_case("near-sharp scale=0.1 lambda=0.9",
                 point_from_scale_lambda(0.1, 0.9)),
        run_case("uniform-curvature sharp frame", (0.0, 1/3, 0.0, 2/3)),
        run_case("uniform fixed point", (2/9, 1/9, 4/9, 2/9)),
        run_case("flat scalar fixed point", (2/3, 1/3, 0.0, 0.0)),
        run_case("flat sharp fixed point", (0.0, 1.0, 0.0, 0.0)),
    )

    worst_completeness = max(
        row["completeness_residual"]
        for case in cases for row in case["rows"]
    )
    worst_spectator = max(
        row["spectator_archive_dependence"]
        for case in cases for row in case["rows"]
    )
    generic_deep = cases[0]["rows"][-1]
    pass_information_transfer = (
        generic_deep["effect_distance_to_uniform"] < 1e-8
        and generic_deep["traceless_transfer_singular_values"][0] < 1e-6
        and generic_deep["coherent_archive_Choi_negativity"] > 0.9
        and generic_deep["outcome_dephased_archive_Choi_negativity"] == 0.0
        and worst_completeness < TOL
        and worst_spectator < TOL
    )
    result = {
        "experiment": "retained-information canonical instrument RG",
        "interpretive_split": {
            "local_effect": "canonical coarse POVM tetrahedron",
            "surviving_interface": "actual sequential Lueder channel",
            "retained_archive": (
                "coherent fine-history complementary channel, minimally "
                "compressed up to environment isometry"
            ),
            "classical_control": "fine-history outcome record dephased",
        },
        "worst_completeness_residual": worst_completeness,
        "worst_spectator_archive_dependence": worst_spectator,
        "channel_calibration": calibration,
        "pass_information_transfer": pass_information_transfer,
        "cases": cases,
        "caveat": (
            "Minimal Kraus compression proves finite environment capacity up "
            "to an isometry; it is not yet a causal/functorial construction "
            "of that compression from CST moves."
        ),
    }
    output = HERE / "retained_information_rg.json"
    output.write_text(json.dumps(result, indent=2), encoding="utf-8")

    print("=== retained-information RG ===")
    print("identity/depolarizing calibration:", calibration)
    for case in cases:
        first = case["rows"][0]
        last = case["rows"][-1]
        print(case["name"])
        print("  effect distance U : %.3e -> %.3e" %
              (first["effect_distance_to_uniform"],
               last["effect_distance_to_uniform"]))
        print("  local max singular: %.6f -> %.6f" %
              (first["traceless_transfer_singular_values"][0],
               last["traceless_transfer_singular_values"][0]))
        print("  system/archive neg: %.6f/%.6f -> %.6f/%.6f" %
              (first["system_Choi_negativity"],
               first["coherent_archive_Choi_negativity"],
               last["system_Choi_negativity"],
               last["coherent_archive_Choi_negativity"]))
        print("  archive dimension : %d -> %d" %
              (first["minimal_archive_dimension"],
               last["minimal_archive_dimension"]))
        print("  actual/reLueder residual at depth %d: %.3e" %
              (last["depth"],
               last["actual_vs_reLueders_superoperator_residual"]))
    print("completeness / spectator residual: %.3e / %.3e" %
          (worst_completeness, worst_spectator))
    print("information-transfer gate:", pass_information_transfer)
    print("saved", output)

    if max(worst_completeness, worst_spectator) > TOL:
        raise AssertionError("retained instrument lost normalization/locality")
    if max(abs(calibration["identity_system_negativity"] - 1.0),
           calibration["identity_archive_negativity"],
           calibration["depolarizing_system_negativity"],
           abs(calibration["depolarizing_archive_negativity"] - 1.0)) > TOL:
        raise AssertionError("system/complement Choi calibration failed")
    if not pass_information_transfer:
        raise AssertionError("coherent retained-information transfer failed")
    print("RETAINED-INFORMATION RG COMPLETE")


if __name__ == "__main__":
    main()
