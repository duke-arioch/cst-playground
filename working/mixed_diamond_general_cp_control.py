"""Exact control: endpoint-compatible CP instruments are too permissive.

For a growth isometry J and destination POVM {E_x}, let

    F_x = J^* E_x J

be the required effect on the ancestral memory.  For any destination density
matrix sigma, the outcome map

    Phi_x(rho) = Tr(F_x rho) sigma

is completely positive and has Phi_x^*(I) = F_x.  Summing over x gives a
trace-preserving reset channel.  Choosing the maximally mixed sigma at every
destination is covariant under every unitary causal-symmetry action and makes
the mixed full/partial-top diamond commute for every lambda.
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


def pulled_effects(effects, embedding):
    return tuple(embedding.conj().T @ effect @ embedding
                 for effect in effects)


def reset_choi(effect, sigma):
    """Input-major Choi matrix of rho -> Tr(effect rho) sigma."""
    return np.kron(effect.T, sigma)


def trace_output(choi, input_dimension, output_dimension):
    blocks = choi.reshape(input_dimension, output_dimension,
                          input_dimension, output_dimension)
    return np.einsum("iaja->ij", blocks)


def reset_instrument(effects, sigma, state):
    return tuple(float(np.trace(effect @ state).real) * sigma
                 for effect in effects)


def instrument_audit(effects, sigma):
    input_dimension = effects[0].shape[0]
    output_dimension = sigma.shape[0]
    chois = tuple(reset_choi(effect, sigma) for effect in effects)
    minimum_eigenvalue = min(float(np.linalg.eigvalsh(choi)[0])
                             for choi in chois)
    effect_residual = max(
        mixed["base"]["max_abs"](
            trace_output(choi, input_dimension, output_dimension)
            - effect.T
        )
        for choi, effect in zip(chois, effects)
    )
    tp_residual = mixed["base"]["max_abs"](
        sum(trace_output(choi, input_dimension, output_dimension)
            for choi in chois) - np.eye(input_dimension)
    )
    return {
        "minimum_choi_eigenvalue": minimum_eigenvalue,
        "effect_residual": effect_residual,
        "trace_preserving_residual": tp_residual,
    }


def run_control():
    product6 = tuple(tuple(theta + pair)
                     for theta in TRIANGLE for pair in PAIR)
    _, endpoint6 = mixed["phase_frame"](product6, 3)
    _, endpoint3 = mixed["phase_frame"](TRIANGLE, 2)
    _, endpoint2 = mixed["phase_frame"](PAIR, 1)

    uniform3 = np.ones(3, dtype=complex) / np.sqrt(3.0)
    uniform2 = np.ones(2, dtype=complex) / np.sqrt(2.0)
    from_vacuum_full = uniform3.reshape(3, 1)
    from_vacuum_partial = uniform2.reshape(2, 1)
    embed_full = np.kron(np.eye(3), uniform2.reshape(2, 1))
    embed_partial = np.kron(uniform3.reshape(3, 1), np.eye(2))

    sigma3 = np.eye(3, dtype=complex) / 3.0
    sigma2 = np.eye(2, dtype=complex) / 2.0
    sigma6 = np.eye(6, dtype=complex) / 6.0
    vacuum = np.ones((1, 1), dtype=complex)

    rows = []
    for lam in np.linspace(0.0, 1.0, 101):
        effects6 = mixed["unsharp_family"](float(lam), endpoint6)
        effects3 = mixed["unsharp_family"](float(lam), endpoint3)
        effects2 = mixed["unsharp_family"](float(lam), endpoint2)

        first_full = pulled_effects(effects3, from_vacuum_full)
        first_partial = pulled_effects(effects2, from_vacuum_partial)
        second_full = pulled_effects(effects6, embed_full)
        second_partial = pulled_effects(effects6, embed_partial)

        state3 = sum(reset_instrument(first_full, sigma3, vacuum))
        state2 = sum(reset_instrument(first_partial, sigma2, vacuum))
        final_full = sum(reset_instrument(second_full, sigma6, state3))
        final_partial = sum(reset_instrument(second_partial, sigma6, state2))

        audits = (
            instrument_audit(first_full, sigma3),
            instrument_audit(first_partial, sigma2),
            instrument_audit(second_full, sigma6),
            instrument_audit(second_partial, sigma6),
        )
        rows.append({
            "lambda": float(lam),
            "diamond_residual": mixed["base"]["max_abs"](
                final_full - final_partial
            ),
            "full_target_residual": mixed["base"]["max_abs"](
                final_full - sigma6
            ),
            "partial_target_residual": mixed["base"]["max_abs"](
                final_partial - sigma6
            ),
            "minimum_choi_eigenvalue": min(
                audit["minimum_choi_eigenvalue"] for audit in audits
            ),
            "maximum_effect_residual": max(
                audit["effect_residual"] for audit in audits
            ),
            "maximum_tp_residual": max(
                audit["trace_preserving_residual"] for audit in audits
            ),
        })

    return {
        "experiment": "general CP reset-instrument control",
        "construction": "Phi_x(rho) = Tr(J^* E_x J rho) I/d_out",
        "interpretation": (
            "Endpoint-compatible covariant CP instruments exist for every "
            "lambda; the unrestricted CP class cannot select the coupling."
        ),
        "scan": rows,
        "max_diamond_residual": max(row["diamond_residual"] for row in rows),
        "max_effect_residual": max(row["maximum_effect_residual"]
                                   for row in rows),
        "max_tp_residual": max(row["maximum_tp_residual"] for row in rows),
        "min_choi_eigenvalue": min(row["minimum_choi_eigenvalue"]
                                    for row in rows),
    }


def main():
    result = run_control()
    print("=== general CP reset-instrument control ===")
    print("lambda samples             :", len(result["scan"]))
    print("max diamond residual       : %.3e" %
          result["max_diamond_residual"])
    print("max endpoint-effect residual: %.3e" %
          result["max_effect_residual"])
    print("max trace-preserving residual: %.3e" %
          result["max_tp_residual"])
    print("minimum Choi eigenvalue    : %.3e" %
          result["min_choi_eigenvalue"])
    if (result["max_diamond_residual"] > TOL
            or result["max_effect_residual"] > TOL
            or result["max_tp_residual"] > TOL
            or result["min_choi_eigenvalue"] < -TOL):
        raise AssertionError("reset-instrument control failed")
    output = HERE / "mixed_diamond_general_cp_control.json"
    output.write_text(json.dumps(result, indent=2), encoding="utf-8")
    print("saved", output)


if __name__ == "__main__":
    main()
