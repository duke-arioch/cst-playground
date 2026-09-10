"""Source-linked assembly audit, not a new growth model or physics theorem.

Stored source certificates are checked, not all upstream experiments rerun.
The three small interface diagnostics are recomputed with exact arithmetic.
"""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction as F
from pathlib import Path

from support_observer_geometry_effect_cone_gate import DIAMOND, kernel
from support_growth_drive_maxcal_nonselection_gate import append_maximal, downsets

HERE = Path(__file__).resolve().parent
SOURCES = {
    "D45": "support_all_causet_edge_haar_state_gate",
    "C51": "support_rank_one_closure_publication_process_gate",
    "C52": "support_minimal_holonomy_controlled_geometry_amplitude_gate",
    "D53": "support_observer_geometry_effect_cone_gate",
    "C55": "support_overlapping_observer_multioutcome_effect_gate",
    "C56": "support_actual_carrier_observer_cp_refoliation_gate",
    "C61": "support_k26_overlap_context_refoliation_gate",
    "C64": "support_occasional_observer_future_append_square_gate",
    "C34": "support_geometry_fibered_incidence_provenance_junction_gate",
    "C38": "support_all_n_common_interface_geometry_junction_functor_gate",
}


def encode(value):
    if isinstance(value, F):
        return str(value)
    if isinstance(value, dict):
        return {str(k): encode(v) for k, v in value.items()}
    if isinstance(value, (tuple, list)):
        return [encode(v) for v in value]
    return value


def main():
    sources = {}
    for claim, stem in SOURCES.items():
        path = HERE / (stem + ".json")
        data = json.loads(path.read_text(encoding="utf-8"))
        sources[claim] = {
            "file": path.name,
            "stored_certificate_passes": data["all_tests_pass"],
            "certificate_sha256": hashlib.sha256(path.read_bytes()).hexdigest(),
            "implementation_sha256": hashlib.sha256((HERE / (stem + ".py")).read_bytes()).hexdigest(),
        }

    # D53's central controller is available to the global instrument. It is
    # not automatically available to an event whose precursor is empty.
    empty = (kernel(DIAMOND, 0, True), kernel(DIAMOND, 0, False))
    full_mask = (1 << len(DIAMOND)) - 1
    full = (kernel(DIAMOND, full_mask, True), kernel(DIAMOND, full_mask, False))
    spectator_parent = append_maximal(DIAMOND, 0)
    extra_empty = tuple(kernel(spectator_parent, 0, s) for s in (True, False))
    extra_full = tuple(kernel(spectator_parent, full_mask, s) for s in (True, False))
    sector_odds = tuple(full[i] / empty[i] for i in range(2))
    spectator_sector_odds = tuple(extra_full[i] / extra_empty[i] for i in range(2))
    prior = (F(1, 9), F(8, 9))
    average = lambda values: sum((p * value for p, value in zip(prior, values)), F(0))
    mixture_odds = average(full) / average(empty)
    spectator_mixture_odds = average(extra_full) / average(extra_empty)

    # These are the actual C56 base downsets, not five abstract D53 outcomes.
    base = (0, 1, 1, 1, 1, 31)
    old_menu = set(downsets(base))
    after = []
    for first in sorted(old_menu):
        child = append_maximal(base, first)
        current = set(downsets(child))
        new_menu = current - old_menu
        after.append({
            "first_precursor_mask": first,
            "remembered_base_options": len(old_menu),
            "current_parent_options": len(current),
            "new_options_containing_first_newborn": len(new_menu),
            "new_options_all_use_first_newborn": all(mask & (1 << len(base)) for mask in new_menu),
        })

    checks = {
        "stored_source_certificates_pass": all(row["stored_certificate_passes"] for row in sources.values()),
        "D53_empty_past_effect_is_non_scalar_16_over_81_vs_1_over_81": empty == (F(16, 81), F(1, 81)),
        "D53_original_spectator_odds_are_preserved_conditioned_on_sector": sector_odds == spectator_sector_odds,
        "averaging_sector_does_not_preserve_that_same_ratio_identity": mixture_odds == F(153, 8) and spectator_mixture_odds == F(243, 20),
        "C56_remembered_menu_is_a_proper_subset_after_every_first_append": len(old_menu) == 18 and all(row["current_parent_options"] > 18 and row["new_options_all_use_first_newborn"] for row in after),
        "C56_extreme_child_menus_are_36_after_empty_and_19_after_full": after[0]["current_parent_options"] == 36 and after[-1]["current_parent_options"] == 19,
    }
    payload = {
        "title": "Geometry-effect assembly audit",
        "status": "source/scope audit with three exact interface controls; no new law or theorem identifier",
        "sources": sources,
        "D53_control_scope": {
            "empty_precursor_sector_probabilities": empty,
            "empty_effect_contrast": empty[0] - empty[1],
            "sector_conditioned_full_to_empty_odds": sector_odds,
            "spectator_sector_conditioned_odds": spectator_sector_odds,
            "fixed_Haar_sector_prior": prior,
            "sector_averaged_odds": mixture_odds,
            "spectator_sector_averaged_odds": spectator_mixture_odds,
            "interpretation": "central-sector normalized existence remains valid; it does not establish precursor-local implementation or the different sector-forgotten Bell identity",
        },
        "C56_child_menu_audit": after,
        "support_caveat": "newly legal children may be assigned zero, or the remembered base retained as physical context; either requires an explicit support/state rule. Larger menus alone are not an impossibility theorem.",
        "decision": "missing causal/current-parent assembly and unselected law inputs are separate; do not repeat scalar-capacity scans or infer a common carrier from matching effect labels",
        "checks": checks,
        "all_checks_pass": all(checks.values()),
    }
    (HERE / "support_geometry_effect_assembly_audit.json").write_text(json.dumps(encode(payload), indent=2), encoding="utf-8")
    print(json.dumps(encode({"checks": checks, "D53_control_scope": payload["D53_control_scope"],
                            "C56_menu_sizes": sorted({r["current_parent_options"] for r in after})}), indent=2))
    if not all(checks.values()):
        raise SystemExit("assembly audit failed")


if __name__ == "__main__":
    main()
