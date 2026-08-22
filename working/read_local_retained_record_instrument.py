"""Explicit Bell-local retained-record instrument for cycle backreaction.

The input splits into a legitimate event-read qutrit L and an unread ancestral
qutrit S.  The nine collective cycle effects act on L only.  A Stinespring
record stores the outcome, while S is transported identically.  A maximally
entangled newborn/shield pair supplies the neutral initialization required by
the combined charge-cycle census without turning the birth into a reset.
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


def load_module(name, filename):
    spec = importlib.util.spec_from_file_location(name, HERE / filename)
    module = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(module)
    return module


sewing = load_module("retained_sewing", "overlapping_theta_global_sewing.py")


def max_abs(value):
    return float(np.max(np.abs(value)))


def matrix_units(dimension):
    for row in range(dimension):
        for col in range(dimension):
            unit = np.zeros((dimension, dimension), dtype=complex)
            unit[row, col] = 1.0
            yield unit


def retained_record_isometry(effects):
    """W=sum_r |r> Record tensor |Omega> Shield tensor sqrt(E_r)_L tensor I_S."""
    identity_s = np.eye(3, dtype=complex)
    omega = np.zeros(9, dtype=complex)
    for index in range(3):
        omega[3 * index + index] = 1.0 / np.sqrt(3.0)

    outcome_maps = []
    for outcome, effect in enumerate(effects):
        local_archive = np.kron(sewing.positive_sqrt(effect), identity_s)
        record = np.zeros(9, dtype=complex)
        record[outcome] = 1.0
        ancilla = np.kron(record, omega).reshape(81, 1)
        outcome_maps.append(np.kron(ancilla, local_archive))
    isometry = sum(outcome_maps)
    return tuple(outcome_maps), isometry


def phase_states(local_endpoint):
    states = []
    for effect in local_endpoint:
        values, vectors = np.linalg.eigh(effect)
        state = vectors[:, int(np.argmax(values))]
        states.append(state)
    return tuple(states)


def main():
    labels, endpoint = sewing.local_canonical_endpoint()
    probe_states = phase_states(endpoint)
    identity_l = np.eye(3, dtype=complex)
    identity_s = np.eye(3, dtype=complex)
    identity_input = np.eye(9, dtype=complex)
    identity_ancilla = np.eye(81, dtype=complex)

    rows = []
    worst_isometry = 0.0
    worst_effect = 0.0
    worst_archive_intertwiner = 0.0
    worst_record_orthogonality = 0.0
    worst_archive_probability_dependence = 0.0

    for lam in LAMBDAS:
        effects = sewing.local_family(lam, endpoint)
        outcome_maps, isometry = retained_record_isometry(effects)
        isometry_residual = max_abs(isometry.conj().T @ isometry - identity_input)
        effect_residual = max(
            max_abs(operator.conj().T @ operator
                    - np.kron(effect, identity_s))
            for operator, effect in zip(outcome_maps, effects)
        )

        record_orthogonality = max(
            max_abs(outcome_maps[first].conj().T @ outcome_maps[second])
            for first in range(9) for second in range(9) if first != second
        )

        archive_intertwiner = 0.0
        for archive_operator in matrix_units(3):
            input_action = np.kron(identity_l, archive_operator)
            output_action = np.kron(
                identity_ancilla, np.kron(identity_l, archive_operator)
            )
            archive_intertwiner = max(
                archive_intertwiner,
                max_abs(output_action @ isometry - isometry @ input_action),
            )

        # Probabilities may depend on the legitimate local state, but not on
        # any unread archive state.  Test the full phase-frame state set.
        archive_probability_dependence = 0.0
        for local_state in probe_states:
            for outcome_map in outcome_maps:
                probabilities = []
                for archive_state in probe_states:
                    state = np.kron(local_state, archive_state)
                    probabilities.append(float(np.linalg.norm(outcome_map @ state) ** 2))
                archive_probability_dependence = max(
                    archive_probability_dependence,
                    max(probabilities) - min(probabilities),
                )

        response = 0.0
        for outcome, outcome_map in enumerate(outcome_maps):
            probabilities = []
            archive_state = probe_states[0]
            for local_state in probe_states:
                state = np.kron(local_state, archive_state)
                probabilities.append(float(np.linalg.norm(outcome_map @ state) ** 2))
            response = max(response, max(probabilities) - min(probabilities))

        rows.append({
            "lambda": float(lam),
            "isometry_residual": isometry_residual,
            "pulled_effect_residual": effect_residual,
            "record_orthogonality_residual": record_orthogonality,
            "archive_bimodule_residual": archive_intertwiner,
            "archive_probability_dependence": archive_probability_dependence,
            "legitimate_local_probability_response": response,
        })
        worst_isometry = max(worst_isometry, isometry_residual)
        worst_effect = max(worst_effect, effect_residual)
        worst_archive_intertwiner = max(
            worst_archive_intertwiner, archive_intertwiner
        )
        worst_record_orthogonality = max(
            worst_record_orthogonality, record_orthogonality
        )
        worst_archive_probability_dependence = max(
            worst_archive_probability_dependence,
            archive_probability_dependence,
        )

    maximum_residual = max(
        worst_isometry,
        worst_effect,
        worst_archive_intertwiner,
        worst_record_orthogonality,
        worst_archive_probability_dependence,
    )
    result = {
        "experiment": "read-local retained-record cycle instrument",
        "input_factorization": "legitimate read M3 tensor unread archive M3",
        "outcomes": 9,
        "newborn_initialization": (
            "maximally entangled qutrit/shield pair; reduced newborn I3/3"
        ),
        "worst_isometry_residual": worst_isometry,
        "worst_pulled_effect_residual": worst_effect,
        "worst_record_orthogonality_residual": worst_record_orthogonality,
        "worst_archive_bimodule_residual": worst_archive_intertwiner,
        "worst_archive_probability_dependence": (
            worst_archive_probability_dependence
        ),
        "maximum_gate_residual": maximum_residual,
        "pass": maximum_residual < TOL,
        "rows": rows,
        "verdict": (
            "An explicit pure Stinespring birth exists for every lambda. The "
            "collective cycle effect acts only on the event-read interface "
            "qutrit, the unread ancestral qutrit is an exact bimodule factor, "
            "and an orthogonal retained record prevents outcome erasure. The "
            "neutral newborn state is purified locally rather than introduced "
            "as mixed/reset dynamics."
        ),
    }
    output = HERE / "read_local_retained_record_instrument.json"
    output.write_text(json.dumps(result, indent=2), encoding="utf-8")

    print("=== read-local retained-record instrument ===")
    print("worst isometry residual             : %.3e" % worst_isometry)
    print("worst pulled-effect residual        : %.3e" % worst_effect)
    print("worst record orthogonality          : %.3e" % worst_record_orthogonality)
    print("worst archive bimodule residual     : %.3e" % worst_archive_intertwiner)
    print("archive probability dependence     : %.3e" % worst_archive_probability_dependence)
    print("local response at lambda=0 / 1      : %.6f / %.6f" % (
        rows[0]["legitimate_local_probability_response"],
        rows[-1]["legitimate_local_probability_response"],
    ))
    if not result["pass"]:
        raise AssertionError("retained-record instrument failed")
    print("saved", output)
    print("ALL RETAINED-RECORD CHECKS PASSED")


if __name__ == "__main__":
    main()
