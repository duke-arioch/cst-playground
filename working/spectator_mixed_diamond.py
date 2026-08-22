"""Minimal mixed-growth channel square with nontrivial ancestral memory.

One full top is already present, so the ancestral carrier is M3.  A second
full top (factor M3) and a partial top (factor M2) are then added in either
order.  The common final carrier is M18 = M3 x M3 x M2.  This compares the
complete M3 -> M18 channels, rather than only their action on a 1D vacuum.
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
TOL = mixed["TOL"]


def product(*carriers):
    result = ((),)
    for carrier in carriers:
        result = tuple(left + right for left in result for right in carrier)
    return result


def phase_luders_data(carrier, coordinate_count):
    _, endpoints = mixed["phase_frame"](carrier, coordinate_count)
    dimension = len(carrier)
    outcome_count = len(endpoints)
    frame_superoperator = np.zeros((dimension * dimension,
                                    dimension * dimension), dtype=complex)
    for endpoint in endpoints:
        projector = endpoint * outcome_count / dimension
        frame_superoperator += np.kron(projector.conj(), projector)
    return {
        "dimension": dimension,
        "outcome_count": outcome_count,
        "frame_superoperator": frame_superoperator,
    }


def luders_superoperator(lam, data):
    dimension = data["dimension"]
    outcome_count = data["outcome_count"]
    a = (1.0 - lam) / outcome_count
    b = lam * dimension / outcome_count
    alpha = np.sqrt(max(a, 0.0))
    beta = np.sqrt(max(a + b, 0.0)) - alpha
    identity_coefficient = (
        outcome_count * alpha * alpha
        + 2.0 * alpha * beta * outcome_count / dimension
    )
    return (identity_coefficient * np.eye(dimension * dimension)
            + beta * beta * data["frame_superoperator"])


def embedding_superoperator(embedding):
    return np.kron(embedding.conj(), embedding)


def choi_from_superoperator(superoperator, input_dimension, output_dimension):
    choi = np.zeros((input_dimension * output_dimension,
                     input_dimension * output_dimension), dtype=complex)
    for i in range(input_dimension):
        for j in range(input_dimension):
            column = i + j * input_dimension
            output = superoperator[:, column].reshape(
                (output_dimension, output_dimension), order="F"
            )
            choi[i * output_dimension:(i + 1) * output_dimension,
                 j * output_dimension:(j + 1) * output_dimension] = output
    return (choi + choi.conj().T) / 2.0


def trace_output(choi, input_dimension, output_dimension):
    blocks = choi.reshape(input_dimension, output_dimension,
                          input_dimension, output_dimension)
    return np.einsum("iaja->ij", blocks)


def run_test():
    carrier3 = TRIANGLE
    carrier9 = product(TRIANGLE, TRIANGLE)
    carrier6 = product(TRIANGLE, PAIR)
    carrier18 = product(TRIANGLE, TRIANGLE, PAIR)

    data9 = phase_luders_data(carrier9, 4)
    data6 = phase_luders_data(carrier6, 3)
    data18 = phase_luders_data(carrier18, 5)

    # Independent direct-sqrt check of the closed-form Lüders superoperator.
    _, audit_endpoints = mixed["phase_frame"](carrier6, 3)
    audit_lambda = 0.37
    direct_luders = np.zeros((36, 36), dtype=complex)
    for effect in mixed["unsharp_family"](audit_lambda, audit_endpoints):
        kraus = mixed["positive_sqrt"](effect)
        direct_luders += np.kron(kraus.conj(), kraus)
    formula_residual = mixed["base"]["max_abs"](
        direct_luders - luders_superoperator(audit_lambda, data6)
    )

    plus3 = np.ones((3, 1), dtype=complex) / np.sqrt(3.0)
    plus2 = np.ones((2, 1), dtype=complex) / np.sqrt(2.0)

    add_full = np.kron(np.eye(3), plus3)               # M3 -> M9
    add_partial = np.kron(np.eye(3), plus2)            # M3 -> M6
    partial_after_full = np.kron(np.eye(9), plus2)     # M9 -> M18
    full_after_partial = np.kron(
        np.eye(3), np.kron(plus3, np.eye(2))
    )                                                   # M6 -> M18

    composite_full_first = partial_after_full @ add_full
    composite_partial_first = full_after_partial @ add_partial
    memory_square_residual = mixed["base"]["max_abs"](
        composite_full_first - composite_partial_first
    )

    embed_full = embedding_superoperator(add_full)
    embed_partial = embedding_superoperator(add_partial)
    embed_partial_after_full = embedding_superoperator(partial_after_full)
    embed_full_after_partial = embedding_superoperator(full_after_partial)

    rows = []
    for lam in np.linspace(0.0, 1.0, 101):
        channel9 = luders_superoperator(float(lam), data9) @ embed_full
        channel6 = luders_superoperator(float(lam), data6) @ embed_partial
        channel18_from9 = (
            luders_superoperator(float(lam), data18)
            @ embed_partial_after_full
        )
        channel18_from6 = (
            luders_superoperator(float(lam), data18)
            @ embed_full_after_partial
        )
        full_first = channel18_from9 @ channel9
        partial_first = channel18_from6 @ channel6
        choi_full = choi_from_superoperator(full_first, 3, 18)
        choi_partial = choi_from_superoperator(partial_first, 3, 18)
        spectrum_full = np.sort(np.linalg.eigvalsh(choi_full))
        spectrum_partial = np.sort(np.linalg.eigvalsh(choi_partial))
        rows.append({
            "lambda": float(lam),
            "channel_residual": mixed["base"]["max_abs"](
                full_first - partial_first
            ),
            "choi_spectral_residual": mixed["base"]["max_abs"](
                spectrum_full - spectrum_partial
            ),
            "full_min_choi_eigenvalue": float(spectrum_full[0]),
            "partial_min_choi_eigenvalue": float(spectrum_partial[0]),
            "full_tp_residual": mixed["base"]["max_abs"](
                trace_output(choi_full, 3, 18) - np.eye(3)
            ),
            "partial_tp_residual": mixed["base"]["max_abs"](
                trace_output(choi_partial, 3, 18) - np.eye(3)
            ),
        })

    positive = [row for row in rows if row["lambda"] > 0.0]
    return {
        "experiment": "spectator mixed full/partial-top diamond",
        "carriers": {
            "ancestor": 3,
            "full_first_intermediate": 9,
            "partial_first_intermediate": 6,
            "final": 18,
        },
        "cycle_ranks": {
            "ancestor": 2,
            "full_first_intermediate": 4,
            "partial_first_intermediate": 3,
            "final": 5,
        },
        "memory_square_residual": memory_square_residual,
        "closed_form_luders_residual": formula_residual,
        "scan": rows,
        "display_rows": [rows[i] for i in (0, 25, 50, 75, 100)],
        "minimum_positive_grid_channel_residual": min(
            row["channel_residual"] for row in positive
        ),
        "minimum_positive_grid_choi_spectral_residual": min(
            row["choi_spectral_residual"] for row in positive
        ),
        "maximum_tp_residual": max(
            max(row["full_tp_residual"], row["partial_tp_residual"])
            for row in rows
        ),
        "minimum_choi_eigenvalue": min(
            min(row["full_min_choi_eigenvalue"],
                row["partial_min_choi_eigenvalue"])
            for row in rows
        ),
    }


def main():
    result = run_test()
    print("=== spectator mixed-diamond channel test ===")
    print("cycle ranks ancestor / branches / final: 2 / 4,3 / 5")
    print("carriers ancestor / branches / final   : 3 / 9,6 / 18")
    print("memory square residual                 : %.3e" %
          result["memory_square_residual"])
    print("closed-form Luders control             : %.3e" %
          result["closed_form_luders_residual"])
    print(" lambda   channel residual   Choi-spectrum residual")
    for row in result["display_rows"]:
        print(" %.2f       %.6e         %.6e" %
              (row["lambda"], row["channel_residual"],
               row["choi_spectral_residual"]))
    print("minimum positive-grid channel residual: %.3e" %
          result["minimum_positive_grid_channel_residual"])
    print("minimum positive-grid spectral residual: %.3e" %
          result["minimum_positive_grid_choi_spectral_residual"])
    print("maximum TP residual                    : %.3e" %
          result["maximum_tp_residual"])
    print("minimum Choi eigenvalue                : %.3e" %
          result["minimum_choi_eigenvalue"])
    if (result["memory_square_residual"] > TOL
            or result["closed_form_luders_residual"] > TOL
            or result["maximum_tp_residual"] > TOL
            or result["minimum_choi_eigenvalue"] < -TOL):
        raise AssertionError("spectator mixed-diamond control failed")
    output = HERE / "spectator_mixed_diamond.json"
    output.write_text(json.dumps(result, indent=2), encoding="utf-8")
    print("saved", output)


if __name__ == "__main__":
    main()
