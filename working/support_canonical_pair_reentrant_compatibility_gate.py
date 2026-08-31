"""Certify re-entrant global compatibility of the canonical pair-law family.

At n=10 the complete Hamming-orbit moment problem has positive parents at
eta=0.5 and eta=0.9, but a balanced PSD dual excludes eta=0.8.  Thus eta is
not a monotone noise/resolution order for the pair law used in the earlier
finite-context gates.  The cause is explicit: independent output blurring
scales pair correlations quadratically, while the canonical span coefficient
was reselected linearly at each eta.
"""

from __future__ import annotations

import json
import math
from pathlib import Path

from support_hamming_orbit_parent_scaling_gate import (
    canonical_pair_correlation,
    max_abs,
    maximize_scaled_margin,
    orbit_moment_system,
    span_projector,
)


HERE = Path(__file__).resolve().parent
OUT = HERE / "support_canonical_pair_reentrant_compatibility_gate.json"
N = 10
ETA_LOW = 0.5
ETA_MIDDLE = 0.8
ETA_HIGH = 0.9
TOL = 1.0e-9


def main():
    system = orbit_moment_system(N)
    low = maximize_scaled_margin(system, ETA_LOW, build_dual=False)
    middle = maximize_scaled_margin(system, ETA_MIDDLE, build_dual=True)
    high = maximize_scaled_margin(system, ETA_HIGH, build_dual=False)
    dual = middle["upper_dual"]

    c = system["c"]
    pair_ceiling = 1.0 / (c + math.sqrt(1.0 - c * c))
    ratio = ETA_MIDDLE / ETA_HIGH
    high_pair = canonical_pair_correlation(
        system["rays"], 0, 1, ETA_HIGH, c
    )
    blurred_pair = ratio * ratio * high_pair
    canonical_middle_pair = canonical_pair_correlation(
        system["rays"], 0, 1, ETA_MIDDLE, c
    )
    blur_residual = max_abs(blurred_pair - canonical_middle_pair)

    expected_span_mismatch = abs(
        ETA_MIDDLE * (c - math.sqrt(1.0 - c * c)) * (1.0 - ratio)
    )
    expected_difference = expected_span_mismatch * span_projector(
        (system["rays"][0], system["rays"][1])
    )
    span_identity_residual = max_abs(
        blurred_pair - canonical_middle_pair - expected_difference
    )
    gates = {
        "low_eta_parent_strictly_positive": low[
            "scaled_minimum_seed_eigenvalue"
        ] > 1.0e-6,
        "middle_eta_optimal_margin_negative": middle[
            "scaled_minimum_seed_eigenvalue"
        ] < -1.0e-3,
        "middle_eta_balanced_PSD_dual_exists": dual["success"],
        "middle_dual_parameter_balance_exact": dual.get(
            "parameter_balance_residual", 1.0
        ) < TOL,
        "middle_dual_trace_normalized": dual.get(
            "trace_normalization_residual", 1.0
        ) < TOL,
        "middle_dual_strictly_PSD": dual.get("minimum_eigenvalue", -1.0) > 0.0,
        "middle_dual_objective_negative": dual.get("objective", 0.0) < -1.0e-3,
        "high_eta_parent_strictly_positive": high[
            "scaled_minimum_seed_eigenvalue"
        ] > 1.0e-4,
        "high_eta_below_exact_pair_ceiling": ETA_HIGH < pair_ceiling,
        "all_three_moment_systems_exact": max(
            low["moment_residual"],
            middle["moment_residual"],
            high["moment_residual"],
        ) < TOL,
        "independent_blur_does_not_reproduce_canonical_middle_pair": (
            blur_residual > 1.0e-3
        ),
        "blur_mismatch_is_exactly_the_linear_span_term": (
            span_identity_residual < TOL
        ),
    }
    gates = {key: bool(value) for key, value in gates.items()}
    payload = {
        "gate": "canonical pair-law re-entrant global compatibility",
        "n": N,
        "ray_overlap": -c,
        "pair_ceiling": pair_ceiling,
        "positive_low_parent": low,
        "forbidden_middle": middle,
        "positive_high_parent": high,
        "classical_blur_control": {
            "eta_ratio": ratio,
            "maximum_pair_operator_residual": blur_residual,
            "expected_span_coefficient_mismatch": expected_span_mismatch,
            "span_operator_identity_residual": span_identity_residual,
            "diagnosis": (
                "independent output blur scales the high pair operator by r^2; "
                "the canonical span coefficient instead scales linearly in eta"
            ),
        },
        "interpretation": (
            "eta is not a monotone noise/resolution coordinate for this "
            "canonical pair-law family; the family is pointwise pair-compatible "
            "but not closed under classical coarse-graining"
        ),
        "gates": gates,
        "all_gates_pass": all(gates.values()),
    }
    OUT.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")

    print("=== CANONICAL PAIR-LAW RE-ENTRANCE GATE ===")
    print(f"low eta={ETA_LOW}: scaled floor {low['scaled_minimum_seed_eigenvalue']:.6e}")
    print(f"middle eta={ETA_MIDDLE}: dual objective {dual['objective']:.6e}")
    print(f"high eta={ETA_HIGH}: scaled floor {high['scaled_minimum_seed_eigenvalue']:.6e}")
    print(f"blur/canonical pair residual: {blur_residual:.6e}")
    print(f"gates: {sum(gates.values())}/{len(gates)}")
    print(f"all gates pass: {all(gates.values())}")
    print(f"wrote {OUT}")


if __name__ == "__main__":
    main()
