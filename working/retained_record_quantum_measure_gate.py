"""Minimal quantum-measure gate for the retained-record archive instrument.

Two sequential local outcomes define fine histories alpha=(a,b) with class
operator C_alpha=K_b K_a.  The script compares:

1. the physical retained-record decoherence functional, whose orthogonal
   record states impose delta_(alpha,beta);
2. an unrecorded/coherently-erased Gram functional that sums class operators
   before squaring.

The second object is strongly positive and grade-2 additive automatically, but
it is a physical candidate only if normalization and coarse probabilities are
invariant under outcome-Kraus rephasings that leave the CP instrument exactly
unchanged.  The derived Z3 Heisenberg cocycle k=0,1,2 is also audited.
"""

from __future__ import annotations

import importlib.util
import itertools
import json
import math
from pathlib import Path

import numpy as np


HERE = Path(__file__).resolve().parent
SEED = 20260824
PHASE_GAUGE_SAMPLES = 40
TOL = 1e-10


def load(name, filename):
    spec = importlib.util.spec_from_file_location(name, HERE / filename)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def max_abs(value):
    return float(np.max(np.abs(value)))


def decoherence(class_operators, rho):
    count = len(class_operators)
    result = np.empty((count, count), dtype=complex)
    for i, left in enumerate(class_operators):
        for j, right in enumerate(class_operators):
            result[i, j] = np.trace(left @ rho @ right.conj().T)
    return (result + result.conj().T) / 2.0


def quantum_measure(matrix, indices):
    chosen = np.asarray(tuple(indices), dtype=int)
    if len(chosen) == 0:
        return 0.0
    return float(np.sum(matrix[np.ix_(chosen, chosen)]).real)


def grade2_residual(matrix, first, second, third):
    union = lambda *parts: sorted(set().union(*map(set, parts)))
    return abs(
        quantum_measure(matrix, union(first, second, third))
        - quantum_measure(matrix, union(first, second))
        - quantum_measure(matrix, union(first, third))
        - quantum_measure(matrix, union(second, third))
        + quantum_measure(matrix, first)
        + quantum_measure(matrix, second)
        + quantum_measure(matrix, third)
    )


def phase_weight(label_a, label_b, coupling):
    # Heisenberg/Weyl cocycle sigma_k((f,p),(f',p'))=omega^(k p f').
    omega = np.exp(2j * np.pi / 3.0)
    return omega ** ((coupling * label_a[1] * label_b[0]) % 3)


def coarse_measures(matrix, groups):
    return {
        str(label): quantum_measure(matrix, indices)
        for label, indices in groups.items()
    }


def main():
    resolved = load("resolved_quantum_measure", "outcome_resolved_archive_functor.py")
    point = resolved.retained.point_from_scale_lambda(0.57, 0.52)
    instrument = resolved.leaf_instrument(point)
    labels = tuple(resolved.LABELS)
    kraus = {label: instrument[label][0] for label in labels}
    rho = np.eye(3, dtype=complex) / 3.0

    histories = []
    for first, second in itertools.product(labels, repeat=2):
        histories.append({
            "first": first,
            "second": second,
            "total": resolved.add(first, second),
            "operator": kraus[second] @ kraus[first],
        })
    operators = tuple(history["operator"] for history in histories)
    raw = decoherence(operators, rho)
    retained = np.diag(np.diag(raw))
    groups = {
        label: tuple(
            index for index, history in enumerate(histories)
            if history["total"] == label
        )
        for label in labels
    }

    identity = np.eye(3, dtype=complex)
    sequential_completeness = sum(
        operator.conj().T @ operator for operator in operators
    )
    instrument_probabilities = coarse_measures(retained, groups)
    coherent_probabilities = coarse_measures(raw, groups)

    # Grade-2 audit on three disjoint nontrivial subsets of one coarse fibre.
    fibre = groups[labels[0]]
    first, second, third = fibre[:3], fibre[3:6], fibre[6:]

    # Kraus-phase gauge: independent rephasings at the two sequential stages
    # leave every leaf effect and the complete CP instrument invariant.
    rng = np.random.default_rng(SEED)
    gauge_totals = []
    gauge_coarse = {str(label): [] for label in labels}
    gauge_coarse_normalized = {str(label): [] for label in labels}
    maximum_effect_change = 0.0
    for _ in range(PHASE_GAUGE_SAMPLES):
        phases_first = {label: np.exp(1j * rng.uniform(0, 2*np.pi)) for label in labels}
        phases_second = {label: np.exp(1j * rng.uniform(0, 2*np.pi)) for label in labels}
        phased = tuple(
            phases_first[history["first"]]
            * phases_second[history["second"]]
            * history["operator"]
            for history in histories
        )
        phased_D = decoherence(phased, rho)
        gauge_total = quantum_measure(phased_D, range(len(histories)))
        gauge_totals.append(gauge_total)
        for label, indices in groups.items():
            coarse_value = quantum_measure(phased_D, indices)
            gauge_coarse[str(label)].append(coarse_value)
            gauge_coarse_normalized[str(label)].append(
                coarse_value / gauge_total if gauge_total > TOL else math.nan
            )
        maximum_effect_change = max(
            maximum_effect_change,
            max_abs(sum(item.conj().T @ item for item in phased)
                    - sequential_completeness),
        )

    gauge_ranges = {
        label: max(values) - min(values)
        for label, values in gauge_coarse.items()
    }
    gauge_normalized_ranges = {
        label: max(values) - min(values)
        for label, values in gauge_coarse_normalized.items()
    }

    # Discrete cocycle control.  It is derived structure, unlike the random
    # gauge phases, but it still must normalize the complete history space if
    # it is to define a scalar quantum measure by coherent erasure.
    cocycle_rows = []
    for coupling in (0, 1, 2):
        phased = tuple(
            phase_weight(history["first"], history["second"], coupling)
            * history["operator"]
            for history in histories
        )
        matrix = decoherence(phased, rho)
        cocycle_rows.append({
            "k": coupling,
            "total_quantum_measure": quantum_measure(
                matrix, range(len(histories))
            ),
            "coarse_total_H_measures": coarse_measures(matrix, groups),
            "minimum_eigenvalue": float(np.min(np.linalg.eigvalsh(matrix)).real),
            "grade2_residual": grade2_residual(
                matrix, first, second, third
            ),
        })

    diagonal = np.diag(raw)
    offdiagonal = raw - np.diag(diagonal)
    retained_total = quantum_measure(retained, range(len(histories)))
    raw_total = quantum_measure(raw, range(len(histories)))
    interference = {
        label: coherent_probabilities[str(label)] - instrument_probabilities[str(label)]
        for label in labels
    }
    relative_interference = {
        str(label): interference[label] / instrument_probabilities[str(label)]
        if instrument_probabilities[str(label)] > 0 else 0.0
        for label in labels
    }

    decision = {
        "retained_record_measure_normalized": abs(retained_total - 1.0) < TOL,
        "retained_record_interference_zero": max_abs(
            retained - np.diag(np.diag(retained))
        ) < TOL,
        "unrecorded_interference_nonzero": max_abs(offdiagonal) > 1e-6,
        "unrecorded_measure_canonically_normalized": abs(raw_total - 1.0) < TOL,
        "unrecorded_measure_Kraus_gauge_invariant": (
            max(gauge_normalized_ranges.values()) < TOL
        ),
        "derived_cocycle_supplies_normalized_measure": any(
            abs(row["total_quantum_measure"] - 1.0) < TOL
            for row in cocycle_rows
        ),
        "parameter_free_quantum_backreaction_pass": False,
    }
    decision["parameter_free_quantum_backreaction_pass"] = bool(
        not decision["retained_record_interference_zero"]
        and decision["unrecorded_measure_canonically_normalized"]
        and decision["unrecorded_measure_Kraus_gauge_invariant"]
    )

    result = {
        "experiment": "retained-record amplitude-level quantum-measure gate",
        "microscopic_point": {
            "scale": 0.57,
            "lambda": 0.52,
            "effect_point": point.tolist(),
        },
        "history_count": len(histories),
        "coarse_public_outcomes": len(groups),
        "controls": {
            "sequential_completeness_residual": max_abs(
                sequential_completeness - identity
            ),
            "raw_Hermiticity_residual": max_abs(raw - raw.conj().T),
            "raw_minimum_eigenvalue": float(np.min(np.linalg.eigvalsh(raw)).real),
            "retained_minimum_eigenvalue": float(
                np.min(np.linalg.eigvalsh(retained)).real
            ),
            "raw_grade2_residual": grade2_residual(raw, first, second, third),
            "retained_grade2_residual": grade2_residual(
                retained, first, second, third
            ),
            "Kraus_rephasing_effect_change": maximum_effect_change,
        },
        "retained_record": {
            "total_measure": retained_total,
            "coarse_probabilities": instrument_probabilities,
            "maximum_offdiagonal": max_abs(
                retained - np.diag(np.diag(retained))
            ),
        },
        "coherently_erased_record": {
            "canonical_gauge_total_measure": raw_total,
            "maximum_raw_history_offdiagonal": max_abs(offdiagonal),
            "coarse_measures": coherent_probabilities,
            "relative_interference_by_total_H": relative_interference,
            "maximum_absolute_relative_interference": max(
                abs(value) for value in relative_interference.values()
            ),
            "phase_gauge_total_range": max(gauge_totals) - min(gauge_totals),
            "phase_gauge_coarse_ranges": gauge_ranges,
            "maximum_phase_gauge_coarse_range": max(gauge_ranges.values()),
            "phase_gauge_unit_total_coarse_ranges": gauge_normalized_ranges,
            "maximum_phase_gauge_unit_total_coarse_range": max(
                gauge_normalized_ranges.values()
            ),
        },
        "Heisenberg_cocycle_control": cocycle_rows,
        "decision": decision,
        "scope": (
            "two sequential local public outcomes on the retained qutrit; "
            "the result tests whether the existing instrument alone defines "
            "a scalar quantum measure, not every possible archive readout"
        ),
    }
    (HERE / "retained_record_quantum_measure_gate.json").write_text(
        json.dumps(result, indent=2), encoding="utf-8"
    )
    print("=== retained-record quantum-measure gate ===")
    print(f"retained total/offdiag: {retained_total:.12f} / {result['retained_record']['maximum_offdiagonal']:.3e}")
    print(f"raw total/offdiag: {raw_total:.6f} / {max_abs(offdiagonal):.3e}")
    print(f"max relative interference: {result['coherently_erased_record']['maximum_absolute_relative_interference']:.3f}")
    print(f"phase-gauge total/coarse range: {max(gauge_totals)-min(gauge_totals):.3f} / {max(gauge_ranges.values()):.3f}")
    print(f"phase-gauge unit-total coarse range: {max(gauge_normalized_ranges.values()):.3f}")
    print("cocycle totals:", [round(row["total_quantum_measure"], 6) for row in cocycle_rows])
    print("decision:", decision)
    print("RETAINED-RECORD QUANTUM-MEASURE GATE COMPLETE")


if __name__ == "__main__":
    main()
