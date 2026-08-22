"""Coherent newborn-only growth and a top-symmetric Z3 interchanger.

The null model attaches a minimal Lüders Stinespring dilation only to the
newborn memory factor and retains its outcome record.  Independent full and
partial births then commute after swapping their record-bearing factors.

The smallest oriented entangling deformation lets a partial birth apply the
controlled clock Z^(k p) to every full-top qutrit already present.  A full top
born before the partial event receives this phase; one born after it does not.
The two causal orders therefore differ by the exact bicharacter interchanger
R_k(f,p)=omega^(k f p).  This formulation is symmetric in all full tops.
"""

import json
import runpy
from pathlib import Path

import numpy as np


HERE = Path(__file__).resolve().parent
mixed = runpy.run_path(str(HERE / "mixed_partial_top_diamond.py"),
                       run_name="mixed_partial_top_module")
TRIANGLE = mixed["TRIANGLE"]
PAIR = mixed["PAIR"]
OMEGA = mixed["base"]["OMEGA"]
TOL = mixed["TOL"]


def coherent_factor(carrier, coordinate_count, lam):
    _, endpoints = mixed["phase_frame"](carrier, coordinate_count)
    effects = mixed["unsharp_family"](lam, endpoints)
    dimension = len(carrier)
    outcome_count = len(effects)
    tensor = np.zeros((dimension, outcome_count, dimension), dtype=complex)
    effect_residual = 0.0
    for outcome, effect in enumerate(effects):
        kraus = mixed["positive_sqrt"](effect)
        tensor[:, outcome, :] = kraus
        effect_residual = max(
            effect_residual,
            mixed["base"]["max_abs"](kraus.conj().T @ kraus - effect)
        )
    stinespring = tensor.reshape(dimension * outcome_count, dimension)
    isometry_residual = mixed["base"]["max_abs"](
        stinespring.conj().T @ stinespring - np.eye(dimension)
    )
    plus = np.ones((dimension, 1), dtype=complex) / np.sqrt(dimension)
    newborn_vector = stinespring @ plus
    record_probabilities = np.sum(
        np.abs(newborn_vector.reshape(dimension, outcome_count)) ** 2,
        axis=0,
    )
    born_probabilities = np.asarray([
        float((plus.conj().T @ effect @ plus)[0, 0].real)
        for effect in effects
    ])
    record_probability_residual = mixed["base"]["max_abs"](
        record_probabilities - born_probabilities
    )
    return {
        "dimension": dimension,
        "outcome_count": outcome_count,
        "stinespring": stinespring,
        "newborn_vector": newborn_vector,
        "effect_residual": effect_residual,
        "isometry_residual": isometry_residual,
        "record_probability_residual": record_probability_residual,
    }


def canonical_product_vectors(full, partial):
    identity = np.eye(3, dtype=complex)
    full_first = np.kron(
        identity, np.kron(full["newborn_vector"],
                          partial["newborn_vector"])
    ).reshape(3, 3, 9, 2, 3, 3)
    partial_first_raw = np.kron(
        identity, np.kron(partial["newborn_vector"],
                          full["newborn_vector"])
    ).reshape(3, 2, 3, 3, 9, 3)
    # Swap the record-bearing newborn blocks (P,RP) and (F,RF).
    partial_first = np.transpose(partial_first_raw, (0, 3, 4, 1, 2, 5))
    return full_first, partial_first


def apply_controlled_shift(tensor):
    output = np.zeros_like(tensor)
    for full_value in range(3):
        output[:, full_value, ...] = np.roll(
            tensor[:, full_value, ...], shift=full_value, axis=0
        )
    return output


def apply_controlled_clock(tensor, coupling):
    output = tensor.copy()
    for ancestor in range(3):
        for partial_value in range(2):
            output[ancestor, ..., partial_value, :, :] *= (
                OMEGA ** ((coupling * ancestor * partial_value) % 3)
            )
    return output


def apply_symmetric_partial_clock(tensor, coupling, include_new_full):
    """Apply Z^(kp) to every full-top qutrit currently present."""
    output = tensor.copy()
    for ancestor in range(3):
        for full_value in range(3):
            for partial_value in range(2):
                total_full = ancestor
                if include_new_full:
                    total_full += full_value
                output[ancestor, full_value, :, partial_value, :, :] *= (
                    OMEGA ** ((coupling * total_full * partial_value) % 3)
                )
    return output


def apply_interchanger(tensor, coupling):
    output = tensor.copy()
    for full_value in range(3):
        for partial_value in range(2):
            output[:, full_value, :, partial_value, :, :] *= (
                OMEGA ** ((coupling * full_value * partial_value) % 3)
            )
    return output


def isometry_residual(tensor):
    matrix = tensor.reshape(-1, tensor.shape[-1])
    return mixed["base"]["max_abs"](
        matrix.conj().T @ matrix - np.eye(matrix.shape[1])
    )


def operator_connection_residual(coupling):
    # Test C_(A,F;P) = R_(F,P) C_(A;P) on all of A x F x P.
    identity = np.eye(18, dtype=complex).reshape(3, 3, 2, 18)

    def clock_small(tensor, include_new_full):
        output = tensor.copy()
        for ancestor in range(3):
            for full_value in range(3):
                for partial_value in range(2):
                    total_full = ancestor
                    if include_new_full:
                        total_full += full_value
                    output[ancestor, full_value, partial_value, :] *= (
                        OMEGA ** ((coupling * total_full * partial_value) % 3)
                    )
        return output

    def interchanger_small(tensor):
        output = tensor.copy()
        for full_value in range(3):
            for partial_value in range(2):
                output[:, full_value, partial_value, :] *= (
                    OMEGA ** ((coupling * full_value * partial_value) % 3)
                )
        return output

    full_then_partial = clock_small(identity, include_new_full=True)
    partial_then_full = clock_small(identity, include_new_full=False)
    return mixed["base"]["max_abs"](
        full_then_partial - interchanger_small(partial_then_full)
    )


def top_swap_residual(coupling):
    """The partial clock depends only on a+f and is exactly top symmetric."""
    phases = np.zeros((3, 3, 2), dtype=complex)
    for ancestor in range(3):
        for full_value in range(3):
            for partial_value in range(2):
                phases[ancestor, full_value, partial_value] = OMEGA ** (
                    (coupling * (ancestor + full_value) * partial_value) % 3
                )
    return mixed["base"]["max_abs"](
        phases - np.transpose(phases, (1, 0, 2))
    )


def interchanger_phases(coupling):
    return np.asarray([
        OMEGA ** ((coupling * full_value * partial_value) % 3)
        for full_value in range(3) for partial_value in range(2)
    ])


def reflection_coboundary_residual(coupling):
    """Middle swap acts by f->1-f and p->1-p in affine carrier gauges."""
    transformed = np.zeros((3, 2), dtype=complex)
    target_with_coboundary = np.zeros((3, 2), dtype=complex)
    for full_value in range(3):
        for partial_value in range(2):
            old_full = (1 - full_value) % 3
            old_partial = 1 - partial_value
            transformed[full_value, partial_value] = OMEGA ** (
                (coupling * old_full * old_partial) % 3
            )
            # omega^(k(1-f-p)) is a product of a global phase and one-body
            # full/partial rephasings, hence an allowed 2-coboundary.
            coboundary = OMEGA ** (
                (coupling * (1 - full_value - partial_value)) % 3
            )
            target = OMEGA ** (
                (coupling * full_value * partial_value) % 3
            )
            target_with_coboundary[full_value, partial_value] = (
                coboundary * target
            )
    return mixed["base"]["max_abs"](
        transformed - target_with_coboundary
    )


def cocycle_and_hexagon_residuals(coupling):
    """Audit the Z3^2 Heisenberg cocycle extending the restricted R phase."""
    def sigma(left, right):
        full_left, partial_left = left
        full_right, _ = right
        return OMEGA ** ((coupling * partial_left * full_right) % 3)

    cocycle_residual = 0.0
    group = tuple((full, partial)
                  for full in range(3) for partial in range(3))
    for first in group:
        for second in group:
            for third in group:
                first_plus_second = tuple(
                    (first[index] + second[index]) % 3 for index in range(2)
                )
                second_plus_third = tuple(
                    (second[index] + third[index]) % 3 for index in range(2)
                )
                left = sigma(first, second) * sigma(first_plus_second, third)
                right = sigma(second, third) * sigma(first, second_plus_third)
                cocycle_residual = max(cocycle_residual, abs(left - right))

    hexagon_residual = 0.0
    for first_full in range(3):
        for second_full in range(3):
            for first_partial in range(3):
                for second_partial in range(3):
                    r_full_sum = OMEGA ** (
                        (coupling * ((first_full + second_full) % 3)
                         * first_partial) % 3
                    )
                    r_full_product = (
                        OMEGA ** ((coupling * first_full * first_partial) % 3)
                        * OMEGA ** ((coupling * second_full * first_partial) % 3)
                    )
                    r_partial_sum = OMEGA ** (
                        (coupling * first_full
                         * ((first_partial + second_partial) % 3)) % 3
                    )
                    r_partial_product = (
                        OMEGA ** ((coupling * first_full * first_partial) % 3)
                        * OMEGA ** ((coupling * first_full * second_partial) % 3)
                    )
                    hexagon_residual = max(
                        hexagon_residual,
                        abs(r_full_sum - r_full_product),
                        abs(r_partial_sum - r_partial_product),
                    )
    return cocycle_residual, hexagon_residual


def run_test():
    rows = []
    for lam in np.linspace(0.0, 1.0, 101):
        full = coherent_factor(TRIANGLE, 2, float(lam))
        partial = coherent_factor(PAIR, 1, float(lam))
        full_base, partial_base = canonical_product_vectors(full, partial)
        swap_residual = mixed["base"]["max_abs"](
            full_base - partial_base
        )
        for coupling in range(3):
            full_then_partial = apply_symmetric_partial_clock(
                full_base, coupling, include_new_full=True
            )
            partial_then_full = apply_symmetric_partial_clock(
                partial_base, coupling, include_new_full=False
            )
            repaired = apply_interchanger(partial_then_full, coupling)
            rows.append({
                "lambda": float(lam),
                "coupling": coupling,
                "record_swap_residual": swap_residual,
                "diamond_residual": mixed["base"]["max_abs"](
                    full_then_partial - repaired
                ),
                "full_path_isometry_residual": isometry_residual(
                    full_then_partial
                ),
                "partial_path_isometry_residual": isometry_residual(
                    partial_then_full
                ),
                "full_factor_effect_residual": full["effect_residual"],
                "partial_factor_effect_residual": partial["effect_residual"],
                "full_stinespring_residual": full["isometry_residual"],
                "partial_stinespring_residual": partial["isometry_residual"],
                "record_probability_residual": max(
                    full["record_probability_residual"],
                    partial["record_probability_residual"],
                ),
            })

    connection_residuals = {
        str(coupling): operator_connection_residual(coupling)
        for coupling in range(3)
    }
    top_swap_residuals = {
        str(coupling): top_swap_residual(coupling)
        for coupling in range(3)
    }
    phases = {str(coupling): interchanger_phases(coupling)
              for coupling in range(3)}
    conjugate_pair_residual = mixed["base"]["max_abs"](
        phases["1"].conj() - phases["2"]
    )
    reflection_residuals = {
        str(coupling): reflection_coboundary_residual(coupling)
        for coupling in range(3)
    }
    cocycle_hexagon = {
        str(coupling): cocycle_and_hexagon_residuals(coupling)
        for coupling in range(3)
    }
    identity_distances = {
        str(coupling): mixed["base"]["max_abs"](
            phase - np.ones_like(phase)
        )
        for coupling, phase in ((key, phases[key]) for key in phases)
    }
    return {
        "experiment": "coherent newborn factors and bicharacter interchanger",
        "factor_dimensions": {"full": 3, "partial": 2},
        "record_dimensions": {"full": 9, "partial": 3},
        "couplings": {
            "0": "trivial product connection",
            "1": "oriented bicharacter connection",
            "2": "complex-conjugate oriented bicharacter connection",
        },
        "rows": rows,
        "max_record_swap_residual": max(
            row["record_swap_residual"] for row in rows
        ),
        "max_diamond_residual": max(row["diamond_residual"] for row in rows),
        "max_isometry_residual": max(
            max(row["full_path_isometry_residual"],
                row["partial_path_isometry_residual"],
                row["full_stinespring_residual"],
                row["partial_stinespring_residual"])
            for row in rows
        ),
        "max_effect_residual": max(
            max(row["full_factor_effect_residual"],
                row["partial_factor_effect_residual"])
            for row in rows
        ),
        "max_record_probability_residual": max(
            row["record_probability_residual"] for row in rows
        ),
        "operator_connection_residuals": connection_residuals,
        "full_top_swap_residuals": top_swap_residuals,
        "middle_reflection_coboundary_residuals": reflection_residuals,
        "cocycle_residuals": {
            coupling: residuals[0]
            for coupling, residuals in cocycle_hexagon.items()
        },
        "hexagon_residuals": {
            coupling: residuals[1]
            for coupling, residuals in cocycle_hexagon.items()
        },
        "interchanger_identity_distances": identity_distances,
        "conjugate_pair_residual": conjugate_pair_residual,
    }


def main():
    result = run_test()
    print("=== coherent newborn-factor control ===")
    print("lambda samples / couplings       : 101 / 3")
    print("max canonical record-swap residual: %.3e" %
          result["max_record_swap_residual"])
    print("max pulled-effect residual       : %.3e" %
          result["max_effect_residual"])
    print("max Stinespring/isometry residual: %.3e" %
          result["max_isometry_residual"])
    print("max record-probability residual  : %.3e" %
          result["max_record_probability_residual"])
    print("max repaired diamond residual    : %.3e" %
          result["max_diamond_residual"])
    print("operator connection residuals    :",
          result["operator_connection_residuals"])
    print("full-top swap residuals          :",
          result["full_top_swap_residuals"])
    print("reflection/coboundary residuals :",
          result["middle_reflection_coboundary_residuals"])
    print("Z3^2 cocycle residuals         :", result["cocycle_residuals"])
    print("bicharacter/hexagon residuals  :", result["hexagon_residuals"])
    print("R_k distance from identity       :",
          result["interchanger_identity_distances"])
    print("R_1 conjugate R_2 residual       : %.3e" %
          result["conjugate_pair_residual"])
    if (result["max_record_swap_residual"] > TOL
            or result["max_effect_residual"] > TOL
            or result["max_isometry_residual"] > TOL
            or result["max_record_probability_residual"] > TOL
            or result["max_diamond_residual"] > TOL
            or max(result["operator_connection_residuals"].values()) > TOL
            or max(result["full_top_swap_residuals"].values()) > TOL
            or max(result["middle_reflection_coboundary_residuals"].values()) > TOL
            or max(result["cocycle_residuals"].values()) > TOL
            or max(result["hexagon_residuals"].values()) > TOL
            or result["conjugate_pair_residual"] > TOL):
        raise AssertionError("coherent Weyl interchanger test failed")
    output = HERE / "coherent_weyl_interchanger.json"
    output.write_text(json.dumps(result, indent=2), encoding="utf-8")
    print("saved", output)


if __name__ == "__main__":
    main()
