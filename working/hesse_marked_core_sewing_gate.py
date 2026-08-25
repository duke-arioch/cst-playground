"""Smallest operator-level sewing gate for marked Hesse read cores.

Two incomparable births read overlapping parts of the same two-top theta
memory: one reads a marked singleton core and the other the marked pair core.
The endpoint effects have already passed covariance, incidence, positivity and
spectator gates.  Here we test the canonical selective Lüders completion.

For effects S and P, the two path CP maps have one Kraus operator each,

    A = sqrt(P) sqrt(S),       B = sqrt(S) sqrt(P).

Their Choi matrices are rank-one dyads |A>><<A| and |B>><<B|.  Therefore CP-map
proportionality can be decided without constructing an enormous superoperator.
If it fails, no scalar occurrence rates can repair this square: both paths
contain the same singleton and pair factors, so their scalar products agree.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np


HERE = Path(__file__).resolve().parent
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))

import hesse_geometry_comparison_gate as hesse  # noqa: E402
import hesse_unsharp_extension_gate as unsharp  # noqa: E402


TOL = 1.0e-9


def max_abs(value):
    return float(np.max(np.abs(value)))


def positive_sqrt(operator):
    values, vectors = np.linalg.eigh(operator)
    if float(np.min(values)) < -TOL:
        raise AssertionError("attempted square root of a nonpositive effect")
    return (vectors * np.sqrt(np.maximum(values, 0.0))) @ vectors.conj().T


def frobenius(operator):
    return float(np.linalg.norm(operator, "fro"))


def rank_one_cp_comparison(first_kraus, second_kraus):
    """Exact dyadic Choi comparison from Kraus Hilbert--Schmidt data."""
    vector_a = first_kraus.reshape(-1)
    vector_b = second_kraus.reshape(-1)
    norm_a_sq = float(np.vdot(vector_a, vector_a).real)
    norm_b_sq = float(np.vdot(vector_b, vector_b).real)
    inner = np.vdot(vector_b, vector_a)
    ray_overlap = float(abs(inner) ** 2 / (norm_a_sq * norm_b_sq))
    ray_overlap = min(1.0, max(0.0, ray_overlap))

    # Best complex amplitude comparison A ~ alpha B.
    alpha = inner / norm_b_sq
    kraus_relative_residual = frobenius(first_kraus - alpha * second_kraus) / np.sqrt(
        norm_a_sq
    )

    # Best nonnegative Choi scale |A>><<A| ~ c |B>><<B|.
    best_choi_scale = float(abs(inner) ** 2 / norm_b_sq ** 2)
    best_scaled_choi_relative_residual = float(np.sqrt(max(0.0, 1.0 - ray_overlap ** 2)))
    normalized_choi_distance = float(np.sqrt(max(0.0, 2.0 - 2.0 * ray_overlap)))

    return {
        "kraus_ray_overlap": ray_overlap,
        "best_amplitude_scale": [float(alpha.real), float(alpha.imag)],
        "best_amplitude_relative_residual": kraus_relative_residual,
        "best_positive_Choi_scale": best_choi_scale,
        "best_scaled_Choi_relative_residual": best_scaled_choi_relative_residual,
        "normalized_Choi_ray_distance": normalized_choi_distance,
        "CP_maps_are_proportional": bool(best_scaled_choi_relative_residual < TOL),
    }


def main():
    labels, states, _shift, _clock = hesse.hesse_states()
    comparison = np.column_stack(states) / np.sqrt(3.0)
    sharp_effect = comparison.conj().T @ comparison

    (_labels_check, sharp_check, top_swap,
     embedding, _intersection) = unsharp.build_geometry()
    if max_abs(sharp_check - sharp_effect) > TOL:
        raise AssertionError("Hesse effect mismatch across source gates")

    eta, reduced_d, halmos = unsharp.optimal_reduced_d(sharp_effect)
    pair_target = unsharp.parent_effect(eta, sharp_effect)
    pair_effect = unsharp.child_effect_from_reduced(
        pair_target, reduced_d, top_swap, embedding
    )

    # The two-top history coordinates are (g,h) in Z3^2 x Z3^2.  The marked
    # singleton-4 effect reads g and identities the relative h register.
    singleton_4 = np.kron(sharp_effect, np.eye(9, dtype=complex))
    singleton_5 = top_swap @ singleton_4 @ top_swap

    positivity = {
        "singleton_minimum": float(np.min(np.linalg.eigvalsh(singleton_4))),
        "singleton_complement_minimum": float(
            np.min(np.linalg.eigvalsh(np.eye(81) - singleton_4))
        ),
        "pair_minimum": float(np.min(np.linalg.eigvalsh(pair_effect))),
        "pair_complement_minimum": float(
            np.min(np.linalg.eigvalsh(np.eye(81) - pair_effect))
        ),
        "pair_swap_residual": max_abs(top_swap @ pair_effect @ top_swap - pair_effect),
        "pair_parent_pullback_residual": max_abs(
            embedding.conj().T @ pair_effect @ embedding - pair_target
        ),
    }

    sqrt_pair = positive_sqrt(pair_effect)
    path_rows = []
    for name, singleton in (("singleton_4_then_pair_45", singleton_4),
                            ("singleton_5_then_pair_45", singleton_5)):
        sqrt_singleton = positive_sqrt(singleton)
        # Apply the singleton first and the pair second, versus reverse order.
        first = sqrt_pair @ sqrt_singleton
        second = sqrt_singleton @ sqrt_pair
        cp = rank_one_cp_comparison(first, second)

        effect_commutator = pair_effect @ singleton - singleton @ pair_effect
        kraus_commutator = first - second
        probability_effect_first = first.conj().T @ first
        probability_effect_second = second.conj().T @ second
        probability_difference = probability_effect_first - probability_effect_second
        probability_scale = max(
            float(np.max(np.linalg.eigvalsh(probability_effect_first))),
            float(np.max(np.linalg.eigvalsh(probability_effect_second))),
        )
        path_rows.append({
            "marked_path": name,
            "effect_commutator_maximum": max_abs(effect_commutator),
            "effect_commutator_relative_Frobenius": (
                frobenius(effect_commutator)
                / max(frobenius(pair_effect @ singleton), TOL)
            ),
            "Kraus_order_maximum": max_abs(kraus_commutator),
            "Kraus_order_relative_Frobenius": (
                frobenius(kraus_commutator) / max(frobenius(first), TOL)
            ),
            "maximum_path_probability_difference": float(
                np.max(np.abs(np.linalg.eigvalsh(probability_difference)))
            ),
            "relative_path_probability_difference": float(
                np.max(np.abs(np.linalg.eigvalsh(probability_difference)))
                / probability_scale
            ),
            **cp,
        })

    # Symmetry and tensor-spectator controls.  Simultaneous conjugation and
    # tensoring both path maps with the same identity preserve the Choi ray
    # overlap analytically.  We verify the nontrivial top-exchange equality
    # directly and a two-dimensional spectator at Kraus level.
    symmetry_residual = max(
        abs(path_rows[0]["kraus_ray_overlap"] - path_rows[1]["kraus_ray_overlap"]),
        abs(
            path_rows[0]["best_scaled_Choi_relative_residual"]
            - path_rows[1]["best_scaled_Choi_relative_residual"]
        ),
    )
    sqrt_s4 = positive_sqrt(singleton_4)
    first_local = sqrt_pair @ sqrt_s4
    second_local = sqrt_s4 @ sqrt_pair
    spectator = np.eye(2, dtype=complex)
    spectator_comparison = rank_one_cp_comparison(
        np.kron(first_local, spectator),
        np.kron(second_local, spectator),
    )
    spectator_overlap_residual = abs(
        spectator_comparison["kraus_ray_overlap"]
        - path_rows[0]["kraus_ray_overlap"]
    )

    proportional = all(row["CP_maps_are_proportional"] for row in path_rows)
    checks = {
        "source_effects_are_positive": min(positivity.values()) > -TOL,
        "pair_effect_has_required_swap_and_pullback": max(
            positivity["pair_swap_residual"],
            positivity["pair_parent_pullback_residual"],
        ) < TOL,
        "top_exchange_gives_same_sewing_diagnostic": symmetry_residual < TOL,
        "neutral_spectator_preserves_sewing_diagnostic": spectator_overlap_residual < TOL,
        "canonical_Luders_paths_are_proportional": proportional,
    }

    decision = {
        "canonical_Luders_marked_core_sewing_passes": proportional,
        "scalar_rate_equation_exists_for_this_square": proportional,
        "scalar_rates_can_repair_failure": False,
        "reason": (
            "both orders contain the same singleton and pair scalar factors, so "
            "their product cancels before the operator comparison"
        ),
        "architecture_rejected": False,
        "scope": (
            "rejects only the canonical selective Luders completion of the certified "
            "endpoint effects; a covariant retained-record Stinespring instrument "
            "with an interchanger remains open"
        ),
        "Perron_conversion_operator_licensed": False,
        "next_gate": (
            "construct the minimal covariant pure/Stinespring instruments for the "
            "singleton and pair Hesse effects and solve their retained-record "
            "interchanger square"
        ),
    }

    result = {
        "experiment": "smallest marked Hesse singleton/pair operator sewing square",
        "geometry": {
            "ambient_history_dimension": 81,
            "cycle_coordinates": "two-top theta core (g,h) in Z3^2 x Z3^2",
            "incomparable_reads": ["marked singleton top", "marked pair of tops"],
            "boundary_register_sector": (
                "neutral allowed sector, so neither birth shifts the other birth's "
                "read class; failure here cannot be excused by chart transport"
            ),
            "visibility": eta,
        },
        "positivity_and_parent_controls": positivity,
        "path_comparisons": path_rows,
        "symmetry_and_spectator_controls": {
            "top_exchange_diagnostic_residual": symmetry_residual,
            "two_dimensional_identity_spectator_overlap_residual": spectator_overlap_residual,
        },
        "checks": checks,
        "premortem": {
            "analytical_test_first": "rank-one Choi proportionality is decided by one Hilbert--Schmidt overlap",
            "observable": "equality up to positive scale of complete selective CP maps on the full 81-dimensional ancestral core",
            "smuggled_assumption": "Luders square roots are explicitly a tested completion, not claimed to follow from CST",
            "algorithm_artifact": "both top-related marked occurrences and an identity spectator are controlled",
            "effect_size": "reported as normalized Choi-ray and worst-case probability defects",
            "simplest_alternative": "noncommuting square-root instruments, not a failure of the endpoint POVMs",
            "falsifier": "Choi-ray residual below tolerance would permit a scalar sewing equation",
        },
        "decision": decision,
    }

    output = HERE / "hesse_marked_core_sewing_gate.json"
    output.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(result, indent=2))

    control_checks = {key: value for key, value in checks.items()
                      if key != "canonical_Luders_paths_are_proportional"}
    if not all(control_checks.values()):
        raise AssertionError("a source, symmetry, or spectator control failed")


if __name__ == "__main__":
    main()
