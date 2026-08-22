"""Register-aware Bell-causality gate for collective cycle backreaction.

The gate separates three logically different requirements:

1. strict tensor spectators commute with a local cycle instrument;
2. in the legal second-incomparable-top growth M3 -> M9, the *effects* seen by
   either top obey the required ancestral/Bell marginals;
3. the particular square-root (Lueders) realization is tested separately for
   instrument-level spectator transparency.

The second distinction matters: Bell causality constrains growth weights, hence
effects.  It does not by itself select a post-measurement instrument among all
instruments realizing those effects.
"""

from __future__ import annotations

import importlib.util
import itertools
import json
from pathlib import Path

import numpy as np


HERE = Path(__file__).resolve().parent
TOL = 1e-10
LAMBDAS = tuple(np.linspace(0.0, 1.0, 11))


def load_module(name: str, filename: str):
    spec = importlib.util.spec_from_file_location(name, HERE / filename)
    module = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(module)
    return module


sewing = load_module("overlapping_theta_global_sewing", "overlapping_theta_global_sewing.py")
second = load_module("second_top_growth", "second_top_growth.py")


def max_abs(value) -> float:
    return float(np.max(np.abs(value)))


def operation_super(operation, input_dimension: int, output_dimension: int):
    """Matrix of a linear matrix operation in the row-major matrix basis."""
    columns = []
    for row in range(input_dimension):
        for col in range(input_dimension):
            unit = np.zeros((input_dimension, input_dimension), dtype=complex)
            unit[row, col] = 1.0
            columns.append(operation(unit).reshape(output_dimension ** 2))
    return np.column_stack(columns)


def partial_trace_new(density):
    """Trace the second qutrit from C3(old) tensor C3(new)."""
    tensor = density.reshape(3, 3, 3, 3)
    return np.einsum("iaja->ij", tensor)


def strict_tensor_spectator_control(local_endpoint):
    """Positive control: a genuinely disjoint two-level spectator."""
    gamma = 0.37
    l0 = np.diag((1.0, np.sqrt(1.0 - gamma))).astype(complex)
    l1 = np.array(((0.0, np.sqrt(gamma)), (0.0, 0.0)), dtype=complex)
    spectator_kraus = (l0, l1)
    identity3 = np.eye(3, dtype=complex)
    identity2 = np.eye(2, dtype=complex)
    worst_kraus_commutator = 0.0
    worst_channel_order = 0.0

    for lam in LAMBDAS:
        effects = sewing.local_family(lam, local_endpoint)
        for effect in effects:
            local_kraus = sewing.positive_sqrt(effect)
            selected = np.kron(local_kraus, identity2)
            spectator = tuple(np.kron(identity3, item) for item in spectator_kraus)
            worst_kraus_commutator = max(
                worst_kraus_commutator,
                *(max_abs(selected @ item - item @ selected) for item in spectator),
            )

            selected_super = operation_super(
                lambda rho, k=selected: k @ rho @ k.conj().T, 6, 6
            )
            spectator_super = operation_super(
                lambda rho, ks=spectator: sum(k @ rho @ k.conj().T for k in ks),
                6,
                6,
            )
            worst_channel_order = max(
                worst_channel_order,
                float(np.linalg.norm(
                    selected_super @ spectator_super
                    - spectator_super @ selected_super
                )),
            )

    return {
        "spectator": "disjoint amplitude-damping qubit",
        "worst_kraus_commutator": worst_kraus_commutator,
        "worst_channel_order_residual": worst_channel_order,
        "pass": max(worst_kraus_commutator, worst_channel_order) < TOL,
    }


def legal_second_top_gate(local_labels, local_endpoint):
    """Bell and ancestry tests for the legal M3 -> M9 second-top map."""
    product9 = tuple(tuple(first + latter)
                     for first in second.TRIANGLE for latter in second.TRIANGLE)
    labels9, _states9, endpoint9 = second.phase_frame(product9)
    newborn = np.ones(3, dtype=complex) / np.sqrt(3.0)
    embedding = np.kron(np.eye(3), newborn.reshape(3, 1))
    identity3 = np.eye(3, dtype=complex)

    rows = []
    endpoint_effect_residual = 0.0
    intercept_effect_residual = 0.0
    worst_old_instrument_residual = 0.0
    worst_new_spectator_disturbance = 0.0
    all_positive_refinements_nonscalar = True

    for lam in LAMBDAS:
        global_effects = second.unsharp_family(lam, endpoint9, 9)
        local_effects = sewing.local_family(lam, local_endpoint)
        rectangular = tuple(
            second.positive_sqrt(effect) @ embedding for effect in global_effects
        )

        old_effect_residual = 0.0
        new_bell_effect_residual = 0.0
        old_instrument_residual = 0.0
        new_spectator_disturbance = 0.0
        new_refinement_nonscalarity = 0.0

        for old_label in local_labels:
            indices = [
                index for index, label in enumerate(labels9)
                if label[:2] == old_label
            ]
            pulled = sum(rectangular[index].conj().T @ rectangular[index]
                         for index in indices)
            local_index = local_labels.index(old_label)
            old_effect_residual = max(
                old_effect_residual,
                max_abs(pulled - local_effects[local_index]),
            )

            recovered_super = operation_super(
                lambda rho, inds=indices: partial_trace_new(sum(
                    rectangular[index] @ rho @ rectangular[index].conj().T
                    for index in inds
                )),
                3,
                3,
            )
            local_kraus = sewing.positive_sqrt(local_effects[local_index])
            local_super = operation_super(
                lambda rho, k=local_kraus: k @ rho @ k.conj().T, 3, 3
            )
            old_instrument_residual = max(
                old_instrument_residual,
                float(np.linalg.norm(recovered_super - local_super)),
            )

        for new_label in local_labels:
            indices = [
                index for index, label in enumerate(labels9)
                if label[2:] == new_label
            ]
            pulled = sum(rectangular[index].conj().T @ rectangular[index]
                         for index in indices)
            local_effect = local_effects[local_labels.index(new_label)]
            local_probability = float(
                np.vdot(newborn, local_effect @ newborn).real
            )
            new_bell_effect_residual = max(
                new_bell_effect_residual,
                max_abs(pulled - local_probability * identity3),
            )

            # If the coarse newborn operation were exactly
            # p(new_label) * identity-channel, its Choi matrix would have rank
            # one.  Every CP refinement would then be proportional to that
            # same identity channel and every refined effect would be scalar.
            # Non-scalar joint effects therefore give an instrument-independent
            # obstruction to retaining the old label while leaving it untouched.
            for index in indices:
                refined_effect = (
                    rectangular[index].conj().T @ rectangular[index]
                )
                scalar_part = np.trace(refined_effect).real / 3.0 * identity3
                new_refinement_nonscalarity = max(
                    new_refinement_nonscalarity,
                    float(np.linalg.norm(refined_effect - scalar_part)),
                )

            recovered_super = operation_super(
                lambda rho, inds=indices: partial_trace_new(sum(
                    rectangular[index] @ rho @ rectangular[index].conj().T
                    for index in inds
                )),
                3,
                3,
            )
            transparent_super = local_probability * np.eye(9, dtype=complex)
            new_spectator_disturbance = max(
                new_spectator_disturbance,
                float(np.linalg.norm(recovered_super - transparent_super)),
            )

        rows.append({
            "lambda": float(lam),
            "old_effect_ancestry_residual": old_effect_residual,
            "new_effect_bell_residual": new_bell_effect_residual,
            "old_lueders_instrument_residual": old_instrument_residual,
            "new_top_spectator_disturbance": new_spectator_disturbance,
            "joint_refinement_nonscalarity": new_refinement_nonscalarity,
        })
        worst_old_instrument_residual = max(
            worst_old_instrument_residual, old_instrument_residual
        )
        worst_new_spectator_disturbance = max(
            worst_new_spectator_disturbance, new_spectator_disturbance
        )
        if lam > TOL:
            all_positive_refinements_nonscalar &= (
                new_refinement_nonscalarity > TOL
            )
        if np.isclose(lam, 0.0):
            intercept_effect_residual = max(
                old_effect_residual, new_bell_effect_residual
            )
        if np.isclose(lam, 1.0):
            endpoint_effect_residual = max(
                old_effect_residual, new_bell_effect_residual
            )

    # Both effect identities are affine in lambda.  Vanishing intercept and
    # endpoint coefficients therefore prove the entire interval, not just the
    # displayed grid.
    affine_effect_residual = max(
        intercept_effect_residual, endpoint_effect_residual
    )
    return {
        "geometry": "legal second incomparable top, K2,3 -> K3,3",
        "effect_affine_coefficient_residual": affine_effect_residual,
        "effect_level_bell_pass_all_lambda": affine_effect_residual < TOL,
        "worst_old_lueders_instrument_residual": worst_old_instrument_residual,
        "worst_new_top_spectator_disturbance": worst_new_spectator_disturbance,
        "lueders_instrument_transparency_pass": max(
            worst_old_instrument_residual,
            worst_new_spectator_disturbance,
        ) < TOL,
        "refined_transparency_obstructed_for_all_positive_lambda": (
            all_positive_refinements_nonscalar
        ),
        "obstruction": (
            "A transparent coarse newborn operation p_v*Id has rank-one Choi "
            "matrix. Every CP refinement must therefore be proportional to Id "
            "and have scalar effect, but the retained joint old/new effects are "
            "non-scalar for every positive lambda. Transparency is recovered by "
            "coarse-graining away the spectator label before choosing the event "
            "instrument."
        ),
        "rows": rows,
    }


def read_changing_negative_control(local_labels, local_endpoint):
    """A spectator that changes a read label is not required to be invisible."""
    first = local_labels.index((0, 0))
    shifted = local_labels.index((1, 0))
    rows = []
    for lam in LAMBDAS:
        effects = sewing.local_family(lam, local_endpoint)
        rows.append({
            "lambda": float(lam),
            "effect_change": float(np.linalg.norm(effects[first] - effects[shifted])),
        })
    return {
        "shift": "cycle read (0,0) -> (1,0)",
        "zero_at_lambda_zero": rows[0]["effect_change"] < TOL,
        "detected_for_every_positive_lambda": all(
            row["effect_change"] > TOL for row in rows[1:]
        ),
        "rows": rows,
    }


def main():
    local_labels, local_endpoint = sewing.local_canonical_endpoint()
    strict = strict_tensor_spectator_control(local_endpoint)
    legal = legal_second_top_gate(local_labels, local_endpoint)
    negative = read_changing_negative_control(local_labels, local_endpoint)

    result = {
        "experiment": "register-aware Bell causality of cycle-memory backreaction",
        "strict_disjoint_spectator_control": strict,
        "legal_shared_boundary_gate": legal,
        "read_changing_negative_control": negative,
        "verdict": (
            "The collective backreaction effects satisfy strict spectator locality "
            "and the legal second-top register-aware Bell/ancestry identities for "
            "the full affine lambda interval.  Thus cycle memory may feed growth "
            "weights without violating the tested Bell-causality gate.  The "
            "canonical square-root realization is a separate matter: its "
            "coarse-grained post-state maps are not spectator-transparent at "
            "generic lambda, so Bell causality preserves the effects but does not "
            "select or certify the Lueders update."
        ),
    }

    output = HERE / "cycle_memory_bell_causality.json"
    output.write_text(json.dumps(result, indent=2), encoding="utf-8")

    print("=== register-aware Bell gate ===")
    print("strict tensor Kraus residual       : %.3e" % strict["worst_kraus_commutator"])
    print("strict tensor channel residual     : %.3e" % strict["worst_channel_order_residual"])
    print("legal all-lambda effect residual   : %.3e" % legal["effect_affine_coefficient_residual"])
    print("effect-level Bell pass             :", legal["effect_level_bell_pass_all_lambda"])
    print("worst old-instrument residual      : %.6e" % legal["worst_old_lueders_instrument_residual"])
    print("worst newborn spectator disturbance: %.6e" % legal["worst_new_top_spectator_disturbance"])
    print("Lueders transparency pass          :", legal["lueders_instrument_transparency_pass"])
    print("refined transparency obstructed    :", legal["refined_transparency_obstructed_for_all_positive_lambda"])
    print("negative control detects read shift:", negative["detected_for_every_positive_lambda"])

    if not strict["pass"]:
        raise AssertionError("strict disjoint spectator control failed")
    if not legal["effect_level_bell_pass_all_lambda"]:
        raise AssertionError("cycle-memory growth effects fail Bell causality")
    if not negative["detected_for_every_positive_lambda"]:
        raise AssertionError("read-changing negative control is insensitive")
    if not legal["refined_transparency_obstructed_for_all_positive_lambda"]:
        raise AssertionError("refinement obstruction control was not detected")
    print("saved", output)
    print("ALL EFFECT-LEVEL BELL CHECKS PASSED")


if __name__ == "__main__":
    main()
