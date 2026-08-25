"""Repeatability/sharpness gate for the Hesse-invariant effect family.

The symmetry commutant gate proved that every invariant selected effect is

    F(a,b) = a E_H + b (I-E_H),  0 <= a,b <= 1.

This gate separates three conditions that are often conflated:

1. fresh remeasurement of the quantum ledger has the same outcome;
2. a once-published append-only outcome can be reread from its record;
3. the unread measurement does not disturb the quantum ledger.

Only (1) forces sharpness.  Condition (2) holds for every effect after a
classical outcome is appended, while (3) forces a=b and hence no information.
"""

from __future__ import annotations

import itertools
import json
import sys
from pathlib import Path

import numpy as np


HERE = Path(__file__).resolve().parent
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))

from append_only_hesse_cech_descent_gate import gl2, hesse_frame  # noqa: E402
from append_only_symmetry_commutant_gate import (  # noqa: E402
    affine_key,
    determinant_mod,
    hesse_monomial_lift,
    max_abs,
)


TOL = 1.0e-10


def trace_real(value):
    return float(np.real_if_close(np.trace(value)))


def density_from_vector(vector):
    normalized = vector / np.linalg.norm(vector)
    return np.outer(normalized, normalized.conj())


def json_default(value):
    if isinstance(value, np.generic):
        return value.item()
    raise TypeError(f"cannot serialize {type(value).__name__}")


def main():
    labels, _states, comparison, _parity = hesse_frame()
    hesse = comparison.conj().T @ comparison
    complement = np.eye(9, dtype=complex) - hesse
    hesse_rank = int(round(trace_real(hesse)))
    complement_rank = int(round(trace_real(complement)))

    # Reconstruct the complete orientation-preserving Hesse monomial group.
    hesse_group = []
    for matrix in gl2():
        if determinant_mod(matrix) != 1:
            continue
        for translation in labels:
            lift = hesse_monomial_lift(
                hesse, labels, matrix, translation
            )
            if lift is None:
                raise RuntimeError(
                    f"missing Hesse lift for {affine_key(matrix, translation)}"
                )
            hesse_group.append(lift)

    # Exhaust a rational 11x11 section of the complete invariant square.  The
    # repeatability classifications themselves use exact scalar identities,
    # so the analytical conclusion is continuous rather than grid-dependent.
    grid = tuple(value / 10.0 for value in range(11))
    rows = []
    maximum_cp_residual = 0.0
    maximum_covariance_residual = 0.0
    fresh_repeatable_points = []
    nontrivial_fresh_repeatable_points = []
    durable_record_repeatable_points = []
    nondisturbing_points = []
    informative_nondisturbing_points = []
    trace_three_points = []
    trace_three_repeatable_points = []

    rng = np.random.default_rng(314159)
    probes = []
    for _ in range(12):
        vector = rng.normal(size=9) + 1j * rng.normal(size=9)
        probes.append(density_from_vector(vector))

    record_projectors = (
        np.kron(np.eye(9), np.diag((1.0, 0.0))),
        np.kron(np.eye(9), np.diag((0.0, 1.0))),
    )
    maximum_record_probability_residual = 0.0
    maximum_record_cross_residual = 0.0

    for a, b in itertools.product(grid, repeat=2):
        effect = a * hesse + b * complement
        rejected = np.eye(9) - effect
        kraus_selected = np.sqrt(a) * hesse + np.sqrt(b) * complement
        kraus_rejected = (
            np.sqrt(1.0 - a) * hesse
            + np.sqrt(1.0 - b) * complement
        )

        cp_residual = max_abs(
            kraus_selected.conj().T @ kraus_selected
            + kraus_rejected.conj().T @ kraus_rejected
            - np.eye(9)
        )
        maximum_cp_residual = max(maximum_cp_residual, cp_residual)
        covariance_residual = max(
            max_abs(unitary.conj().T @ effect @ unitary - effect)
            for unitary in hesse_group
        )
        maximum_covariance_residual = max(
            maximum_covariance_residual, covariance_residual
        )

        # For the Lueder instrument, cross-outcome sequential effects are
        # F(I-F).  They vanish exactly iff a,b are each 0 or 1.
        sequential_cross = effect @ rejected
        fresh_cross_norm = float(np.linalg.norm(sequential_cross))
        fresh_repeatable = fresh_cross_norm < TOL
        selected_nonzero = a > TOL or b > TOL
        rejected_nonzero = a < 1.0 - TOL or b < 1.0 - TOL
        nontrivial = selected_nonzero and rejected_nonzero

        # The general-instrument necessity theorem reaches the same answer.
        # Exact repeatability of selected outcomes requires eigenvalue 1;
        # exact repeatability of rejected outcomes requires eigenvalue 0.
        spectrum = (a, b)
        general_repeatability_possible = (
            (not selected_nonzero or any(abs(value - 1.0) < TOL
                                         for value in spectrum))
            and (not rejected_nonzero or any(abs(value) < TOL
                                             for value in spectrum))
        )

        if fresh_repeatable:
            fresh_repeatable_points.append((a, b))
        if fresh_repeatable and nontrivial:
            nontrivial_fresh_repeatable_points.append((a, b))

        # A classical public record makes rereading repeatable for every a,b.
        record_repeat_residual = 0.0
        for density in probes:
            selected_branch = kraus_selected @ density @ kraus_selected.conj().T
            rejected_branch = kraus_rejected @ density @ kraus_rejected.conj().T
            recorded = (
                np.kron(selected_branch, np.diag((1.0, 0.0)))
                + np.kron(rejected_branch, np.diag((0.0, 1.0)))
            )
            original_probabilities = (
                trace_real(effect @ density),
                trace_real(rejected @ density),
            )
            reread_probabilities = tuple(
                trace_real(projector @ recorded)
                for projector in record_projectors
            )
            record_repeat_residual = max(
                record_repeat_residual,
                max(abs(first - second) for first, second in zip(
                    original_probabilities, reread_probabilities
                )),
                abs(trace_real(record_projectors[0] @ record_projectors[1]
                               @ recorded)),
            )
        maximum_record_probability_residual = max(
            maximum_record_probability_residual, record_repeat_residual
        )
        maximum_record_cross_residual = max(
            maximum_record_cross_residual,
            max_abs(record_projectors[0] @ record_projectors[1]),
        )
        durable_record_repeatable_points.append((a, b))

        # The unread Lueder channel multiplies P-Q coherences by this factor.
        coherence_factor = (
            np.sqrt(a * b)
            + np.sqrt((1.0 - a) * (1.0 - b))
        )
        nondisturbing = abs(coherence_factor - 1.0) < TOL
        informative = abs(a - b) > TOL
        if nondisturbing:
            nondisturbing_points.append((a, b))
        if nondisturbing and informative:
            informative_nondisturbing_points.append((a, b))

        fixed_trace_three = abs(
            hesse_rank * a + complement_rank * b - 3.0
        ) < TOL
        if fixed_trace_three:
            trace_three_points.append((a, b))
        if fixed_trace_three and fresh_repeatable and nontrivial:
            trace_three_repeatable_points.append((a, b))

        rows.append({
            "a": a,
            "b": b,
            "trace": hesse_rank * a + complement_rank * b,
            "informative": informative,
            "fresh_Lueders_cross_norm": fresh_cross_norm,
            "fresh_Lueders_repeatable": fresh_repeatable,
            "general_repeatability_spectral_condition": (
                general_repeatability_possible
            ),
            "durable_record_repeatable": True,
            "unread_coherence_factor": coherence_factor,
            "nondisturbing": nondisturbing,
        })

    # A direct coherent witness makes the information/disturbance tradeoff
    # visible rather than relying only on the scalar coherence formula.
    hesse_values, hesse_vectors = np.linalg.eigh(hesse)
    p_vector = hesse_vectors[:, int(np.argmax(hesse_values))]
    q_vector = hesse_vectors[:, int(np.argmin(hesse_values))]
    coherent_probe = density_from_vector(p_vector + q_vector)

    witness_a, witness_b = 0.70, 0.20
    witness_k0 = np.sqrt(witness_a) * hesse + np.sqrt(witness_b) * complement
    witness_k1 = (
        np.sqrt(1.0 - witness_a) * hesse
        + np.sqrt(1.0 - witness_b) * complement
    )
    witness_unread = (
        witness_k0 @ coherent_probe @ witness_k0.conj().T
        + witness_k1 @ coherent_probe @ witness_k1.conj().T
    )
    informative_state_disturbance = float(np.linalg.norm(
        witness_unread - coherent_probe
    ))

    result = {
        "experiment": (
            "repeatability, durable record, and nondisturbance on the complete "
            "Hesse-invariant effect family"
        ),
        "effect_family": {
            "form": "F(a,b)=a E_H+b(I-E_H)",
            "Hesse_rank": hesse_rank,
            "complement_rank": complement_rank,
            "Hesse_group_size": len(hesse_group),
            "grid_points_exhausted": len(rows),
            "maximum_CP_normalization_residual": maximum_cp_residual,
            "maximum_Hesse_covariance_residual": maximum_covariance_residual,
        },
        "fresh_quantum_remeasurement": {
            "theorem": (
                "a nontrivial exactly repeatable two-outcome instrument needs "
                "both eigenvalue 1 and eigenvalue 0 in its selected effect"
            ),
            "grid_repeatable_points": fresh_repeatable_points,
            "grid_nontrivial_repeatable_points": (
                nontrivial_fresh_repeatable_points
            ),
            "continuous_nontrivial_solutions": [[1.0, 0.0], [0.0, 1.0]],
            "fixed_trace_three_grid_points": trace_three_points,
            "fixed_trace_three_repeatable_points": (
                trace_three_repeatable_points
            ),
            "fixed_trace_three_unique_solution": [1.0, 0.0],
        },
        "durable_append_only_record": {
            "grid_repeatable_count": len(durable_record_repeatable_points),
            "all_grid_effects_repeatable_from_record": (
                len(durable_record_repeatable_points) == len(rows)
            ),
            "maximum_probability_copy_residual": (
                maximum_record_probability_residual
            ),
            "maximum_conflicting_record_projector_residual": (
                maximum_record_cross_residual
            ),
            "interpretation": (
                "stable rereading of an appended outcome does not constrain "
                "the sharpness of the original quantum effect"
            ),
        },
        "nondisturbance": {
            "grid_nondisturbing_points": nondisturbing_points,
            "continuous_condition": "a=b",
            "informative_nondisturbing_grid_points": (
                informative_nondisturbing_points
            ),
            "informative_witness": {
                "a": witness_a,
                "b": witness_b,
                "unread_state_Frobenius_disturbance": (
                    informative_state_disturbance
                ),
            },
            "interpretation": (
                "an unread measurement preserves every ledger state only when "
                "F is scalar and the outcome contains no Hesse information"
            ),
        },
        "premortem": {
            "analytical_test_first": (
                "the spectral repeatability theorem is proved before the grid "
                "certificate"
            ),
            "observable": (
                "fresh outcome agreement, record agreement, and quantum-state "
                "disturbance are reported separately"
            ),
            "smuggled_assumption": (
                "fresh quantum repeatability is an additional axiom, not a "
                "consequence of append-only durability"
            ),
            "algorithm_artifact": "all conditions are operator identities",
            "effect_size": "classification is exact, not statistical",
            "simplest_alternative": (
                "the public record, rather than sharpness, explains durable "
                "rereading"
            ),
            "falsifier": (
                "an unsharp F(a,b) admitting an exact two-sided repeatable "
                "instrument would refute the spectral theorem"
            ),
        },
        "grid_rows": rows,
    }

    result["gates"] = {
        "fresh_repeatability_forces_a_and_b_to_endpoints": (
            set(nontrivial_fresh_repeatable_points)
            == {(1.0, 0.0), (0.0, 1.0)}
            and all(
                row["fresh_Lueders_repeatable"]
                == row["general_repeatability_spectral_condition"]
                for row in rows
            )
        ),
        "trace_three_plus_repeatability_selects_Hesse": (
            trace_three_repeatable_points == [(1.0, 0.0)]
        ),
        "durable_record_repeatability_does_not_force_sharpness": (
            len(durable_record_repeatable_points) == len(rows)
            and maximum_record_probability_residual < TOL
            and maximum_record_cross_residual < TOL
        ),
        "nondisturbance_forces_uninformative_scalar_effect": (
            all(abs(a - b) < TOL for a, b in nondisturbing_points)
            and not informative_nondisturbing_points
            and informative_state_disturbance > 0.01
        ),
    }
    result["all_gates_pass"] = all(result["gates"].values())
    result["decision"] = (
        "sharpness follows from fresh quantum remeasurement repeatability, "
        "but append-only durable-record semantics alone does not impose that "
        "axiom; symmetry plus durability therefore still does not uniquely "
        "derive the Hesse instrument"
    )

    output_path = HERE / "append_only_repeatability_sharpness_gate.json"
    output_path.write_text(
        json.dumps(result, indent=2, default=json_default), encoding="utf-8"
    )
    print(json.dumps({
        key: value for key, value in result.items() if key != "grid_rows"
    }, indent=2, default=json_default))


if __name__ == "__main__":
    main()
