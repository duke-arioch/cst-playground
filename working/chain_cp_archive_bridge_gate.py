"""Analytical bridge gate between the chain incidence sector and CP/M9 archive."""

from __future__ import annotations

import importlib.util
import json
import sys
from pathlib import Path

import numpy as np


HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import joint_geometry_charge_cp as joint  # noqa: E402
import local_kernel_group_scan as growth  # noqa: E402


TOL = 1.0e-10
GROUP = joint.GROUP
ELEMENTS = tuple(tuple(int(value) for value in item)
                 for item in joint.ELEMENTS)


def load(name, filename):
    spec = importlib.util.spec_from_file_location(name, HERE / filename)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def normalized(values):
    values = np.asarray(values, dtype=float)
    return values / np.sum(values)


def total_variation(first, second):
    return float(np.sum(np.abs(np.asarray(first) - np.asarray(second))) / 2.0)


def profile_classes(profiles):
    classes = []
    for index, profile in enumerate(profiles):
        for row in classes:
            if np.allclose(profile, profiles[row[0]], atol=TOL, rtol=TOL):
                row.append(index)
                break
        else:
            classes.append([index])
    return classes


def main():
    resolved = load("chain_resolved", "outcome_resolved_archive_functor.py")
    record_gate = json.loads(
        (HERE / "retained_record_quantum_measure_gate.json").read_text(
            encoding="utf-8"
        )
    )

    cp_labels = tuple(resolved.LABELS)
    label_match = cp_labels == ELEMENTS
    addition_failures = []
    for first_index, first in enumerate(ELEMENTS):
        for second_index, second in enumerate(ELEMENTS):
            cp_sum = resolved.add(first, second)
            incidence_sum = ELEMENTS[int(GROUP.add[first_index, second_index])]
            if cp_sum != incidence_sum:
                addition_failures.append({
                    "first": list(first), "second": list(second),
                    "cp_sum": list(cp_sum),
                    "incidence_sum": list(incidence_sum),
                })

    point = resolved.retained.point_from_scale_lambda(0.57, 0.52)
    instrument = resolved.leaf_instrument(point)
    rho = np.eye(3, dtype=complex) / 3.0
    cp_probabilities = normalized([
        float(np.trace(
            instrument[label][0] @ rho @ instrument[label][0].conj().T
        ).real)
        for label in cp_labels
    ])

    # The reachable one-edge chain has charges (q,q), q in G.  A birth whose
    # maximal precursor is the upper endpoint creates one marked Hasse edge.
    # Its existing CST law supplies a q-dependent distribution over phi.
    growth_profiles = []
    for charge in range(GROUP.order):
        weights = [
            growth.event_weight(
                GROUP, (charge, charge), (1,), (decoration,)
            )
            for decoration in range(GROUP.order)
        ]
        growth_profiles.append(normalized([abs(value) ** 2 for value in weights]))

    classes = profile_classes(growth_profiles)
    diameter = max(
        total_variation(first, second)
        for first in growth_profiles for second in growth_profiles
    )
    cp_distances = [
        total_variation(cp_probabilities, profile)
        for profile in growth_profiles
    ]

    retained = record_gate["retained_record"]
    erased = record_gate["coherently_erased_record"]
    decision = {
        "public_label_sets_match": label_match,
        "public_addition_laws_match": not addition_failures,
        "fixed_covariant_leaf_state_reproduces_all_chain_mark_laws": (
            max(cp_distances) < TOL
        ),
        "physical_retained_record_has_interference": (
            retained["maximum_offdiagonal"] > TOL
        ),
        "coherent_erasure_is_Kraus_gauge_invariant": (
            erased["maximum_phase_gauge_unit_total_coarse_range"] < TOL
        ),
        "existing_CP_archive_selects_physical_chain_quantum_fiber": False,
    }
    result = {
        "experiment": "actual-chain CP/M9 archive bridge gate",
        "bridge_hypothesis": (
            "identify one-edge incidence decoration phi with one leaf-instrument "
            "public outcome"
        ),
        "public_ledger": {
            "label_sets_match": label_match,
            "addition_table_comparisons": GROUP.order ** 2,
            "addition_failures": addition_failures,
        },
        "mark_law": {
            "CP_point": {"scale": 0.57, "lambda": 0.52},
            "fixed_maximally_mixed_CP_probabilities": cp_probabilities.tolist(),
            "chain_growth_probability_profiles": [
                row.tolist() for row in growth_profiles
            ],
            "chain_profile_classes": classes,
            "chain_profile_class_count": len(classes),
            "chain_profile_TV_diameter": diameter,
            "universal_fixed_distribution_minimax_lower_bound": diameter / 2.0,
            "CP_to_chain_TV_distances": cp_distances,
            "maximum_CP_to_chain_TV_distance": max(cp_distances),
        },
        "retained_record_control": {
            "physical_total_measure": retained["total_measure"],
            "physical_maximum_offdiagonal": retained["maximum_offdiagonal"],
            "erased_maximum_history_offdiagonal": (
                erased["maximum_raw_history_offdiagonal"]
            ),
            "erased_unit_total_phase_gauge_coarse_range": (
                erased["maximum_phase_gauge_unit_total_coarse_range"]
            ),
        },
        "premortem": {
            "analytical_test_first": (
                "FLAG: compatible label algebra does not supply a compatible "
                "mark law or a gauge-invariant coherent read"
            ),
            "remaining_checks": (
                "not run under the stop-on-first-flag rule"
            ),
        },
        "decision": decision,
        "interpretation": (
            "The CP and incidence ledgers share the same additive alphabet, "
            "but this does not define their dynamical coupling.  The chain "
            "growth law varies within one incidence sector, whereas a fixed "
            "maximally mixed leaf instrument supplies one outcome law.  The "
            "physical retained record is diagonal, and coherent erasure is "
            "Kraus-gauge dependent.  A charge-to-qutrit state encoding and an "
            "explicit replace/multiply rule would be new physics."
        ),
    }
    output = HERE / "chain_cp_archive_bridge_gate.json"
    output.write_text(json.dumps(result, indent=2), encoding="utf-8")

    print("label/addition match", label_match, not addition_failures)
    print("chain mark-law classes", classes)
    print("chain TV diameter", diameter)
    print("CP max TV distance", max(cp_distances))
    print("physical/erased offdiagonal",
          retained["maximum_offdiagonal"],
          erased["maximum_raw_history_offdiagonal"])
    print("erased gauge range",
          erased["maximum_phase_gauge_unit_total_coarse_range"])
    print(json.dumps(decision, indent=2))
    print("saved", output)


if __name__ == "__main__":
    main()
