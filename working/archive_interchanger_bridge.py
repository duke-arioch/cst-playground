"""Bridge the finite M9 archive cocycle to the causal interchanger classes."""

from __future__ import annotations

import importlib.util
import json
from pathlib import Path

import numpy as np


HERE = Path(__file__).resolve().parent
MOD = 3
TOL = 1e-10


def load_module(name, filename):
    spec = importlib.util.spec_from_file_location(name, HERE / filename)
    module = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(module)
    return module


weyl = load_module("bridge_weyl", "weyl_archive_functor.py")
LABELS = weyl.LABELS
OMEGA = np.exp(2j*np.pi/3)


def max_abs(value):
    return float(np.max(np.abs(value)))


def sigma_k(left, right, coupling):
    """Earlier connection cocycle: omega^(k p_left f_right)."""
    _full_left, partial_left = left
    full_right, _partial_right = right
    return OMEGA ** ((coupling*partial_left*full_right) % MOD)


def archive_sigma(left, right):
    return weyl.multiplication_phase(left, right)


def commutator_phase(left, right):
    return archive_sigma(left, right)/archive_sigma(right, left)


def alternating_exponent(left, right):
    full, partial = left
    other_full, other_partial = right
    return (partial*other_full-other_partial*full) % MOD


def cocycle_residual():
    worst = 0.0
    for first in LABELS:
        for second in LABELS:
            for third in LABELS:
                first_second = weyl.add(first, second)
                second_third = weyl.add(second, third)
                left = archive_sigma(first, second)*archive_sigma(
                    first_second, third
                )
                right = archive_sigma(second, third)*archive_sigma(
                    first, second_third
                )
                worst = max(worst, abs(left-right))
    return worst


def compressor_exchange_residual(first_probability, second_probability):
    """C_pq = C_qp Swap R for the archive commutator interchanger."""
    combined, forward = weyl.archive_coisometry(
        first_probability, second_probability
    )
    reverse_combined, reverse = weyl.archive_coisometry(
        second_probability, first_probability
    )
    swap = np.zeros((81, 81), dtype=complex)
    interchanger = np.zeros((81, 81), dtype=complex)
    for first_index, first in enumerate(LABELS):
        for second_index, second in enumerate(LABELS):
            source = 9*first_index+second_index
            target = 9*second_index+first_index
            swap[target, source] = 1.0
            interchanger[source, source] = commutator_phase(first, second)
    repaired = reverse @ swap @ interchanger
    return {
        "probability_commutativity_residual": max_abs(
            combined-reverse_combined
        ),
        "compressor_exchange_residual": max_abs(forward-repaired),
        "interchanger_unitarity_residual": max_abs(
            interchanger.conj().T @ interchanger-np.eye(81)
        ),
    }


def noncommuting_pair_mass(probability):
    return float(sum(
        probability[first_index]*probability[second_index]
        for first_index, first in enumerate(LABELS)
        for second_index, second in enumerate(LABELS)
        if abs(commutator_phase(first, second)-1.0) > TOL
    ))


def main():
    class_residuals = {}
    for coupling in range(3):
        class_residuals[str(coupling)] = max(
            abs(archive_sigma(left, right)-sigma_k(left, right, coupling))
            for left in LABELS for right in LABELS
        )

    commutator_residual = max(
        abs(commutator_phase(left, right)
            - OMEGA**alternating_exponent(left, right))
        for left in LABELS for right in LABELS
    )
    conjugate_residual = max(
        abs(np.conjugate(sigma_k(left, right, 1))
            - sigma_k(left, right, 2))
        for left in LABELS for right in LABELS
    )

    point_first = weyl.retained.point_from_scale_lambda(0.7, 0.6)
    point_second = weyl.retained.point_from_scale_lambda(1.1, 0.35)
    probability_first = weyl.clean_probabilities(
        weyl.channel_weyl_analysis(
            weyl.retained.kraus_from_point(point_first)
        )["probabilities"]
    )
    probability_second = weyl.clean_probabilities(
        weyl.channel_weyl_analysis(
            weyl.retained.kraus_from_point(point_second)
        )["probabilities"]
    )
    exchange = compressor_exchange_residual(
        probability_first, probability_second
    )

    active = [index for index, probability in enumerate(probability_first)
              if probability > 1e-12]
    active_noncommuting = []
    for first_index in active:
        for second_index in active:
            phase = commutator_phase(
                LABELS[first_index], LABELS[second_index]
            )
            if abs(phase-1.0) > TOL:
                active_noncommuting.append({
                    "left": LABELS[first_index],
                    "right": LABELS[second_index],
                    "joint_weight": float(
                        probability_first[first_index]
                        * probability_first[second_index]
                    ),
                    "phase": [float(phase.real), float(phase.imag)],
                })
    largest_active_weight = max(
        row["joint_weight"] for row in active_noncommuting
    )
    masses = []
    running_probability = probability_first.copy()
    events = 1
    for _depth in range(9):
        masses.append({
            "events": events,
            "noncommuting_pair_mass": noncommuting_pair_mass(
                running_probability
            ),
        })
        running_probability = weyl.convolution(
            running_probability, running_probability
        )
        events *= 2
    uniform_noncommuting_mass = noncommuting_pair_mass(np.ones(9)/9.0)

    # The commutator is gauge invariant on this abelian label group.  Its
    # nontriviality proves that the archive cocycle is not cohomologous to k=0.
    distance_from_trivial_commutator = max(
        abs(commutator_phase(left, right)-1.0)
        for left in LABELS for right in LABELS
    )

    result = {
        "experiment": "M9 archive to causal-interchanger bridge",
        "Weyl_convention": "W_(f,p)=X^f Z^p",
        "archive_cocycle": "sigma((f,p),(f',p'))=omega^(p f')",
        "connection_class_residuals": class_residuals,
        "selected_oriented_class": 1,
        "orientation_conjugate_class": 2,
        "cocycle_residual": cocycle_residual(),
        "commutator_bicharacter": {
            "formula": "omega^(p f'-p' f)",
            "alternating_form_residual": commutator_residual,
            "distance_from_trivial": distance_from_trivial_commutator,
            "orientation_conjugation_residual": conjugate_residual,
        },
        "compressor_naturality": exchange,
        "physical_support": {
            "active_labels": [LABELS[index] for index in active],
            "active_noncommuting_ordered_pairs": len(active_noncommuting),
            "largest_noncommuting_pair_weight": largest_active_weight,
            "example": active_noncommuting[0],
            "noncommuting_mass_under_blocking": masses,
            "uniform_archive_limit": uniform_noncommuting_mass,
            "depth_256_limit_residual": abs(
                masses[-1]["noncommuting_pair_mass"]
                - uniform_noncommuting_mass
            ),
        },
        "continuous_coupling_selection": False,
        "verdict": (
            "The fixed Weyl archive realizes exactly the nontrivial k=1 "
            "causal 2-cocycle in the chosen orientation; reflection/complex "
            "conjugation gives k=2. The k=0 product connection is excluded by "
            "the gauge-invariant commutator bicharacter whenever the generic "
            "archive support is occupied. The same interchanger is natural "
            "with M9 compression. This fixes the discrete connection class up "
            "to orientation, but it does not select the continuous tetrahedral "
            "probabilities."
        ),
    }
    maximum_passing_residual = max(
        class_residuals["1"], result["cocycle_residual"],
        commutator_residual, conjugate_residual,
        *exchange.values(),
    )
    result["maximum_passing_residual"] = maximum_passing_residual
    result["pass"] = bool(
        maximum_passing_residual < TOL
        and class_residuals["0"] > 1.0
        and class_residuals["2"] > 1.0
        and distance_from_trivial_commutator > 1.0
        and len(active_noncommuting) > 0
        and largest_active_weight > 1e-8
        and masses[-1]["noncommuting_pair_mass"] > 0.5
    )

    output = HERE / "archive_interchanger_bridge.json"
    output.write_text(json.dumps(result, indent=2), encoding="utf-8")
    print("=== archive/interchanger bridge ===")
    print("class residuals k=0,1,2 :", class_residuals)
    print("cocycle / alternating   : %.3e / %.3e" %
          (result["cocycle_residual"], commutator_residual))
    print("exchange naturality     :", exchange)
    print("active labels/pairs      : %d / %d" %
          (len(active), len(active_noncommuting)))
    print("largest active pair wt   : %.6e" % largest_active_weight)
    print("noncommuting mass 1->256 : %.6e -> %.6e (limit %.6e)" %
          (masses[0]["noncommuting_pair_mass"],
           masses[-1]["noncommuting_pair_mass"],
           uniform_noncommuting_mass))
    print("pass:", result["pass"])
    print("saved", output)
    if not result["pass"]:
        raise AssertionError("archive/interchanger bridge failed")
    print("ARCHIVE SELECTS THE ORIENTED NONTRIVIAL INTERCHANGER")


if __name__ == "__main__":
    main()
