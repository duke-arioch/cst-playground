"""Native overlapping-read audit. Prescribed operations, not a birth law.

The shared-past phase probe is a conditional negative control: this script
does NOT assume it is an executable operation at a spacelike reader.
"""
from fractions import Fraction as F
import hashlib
import itertools
import json
from pathlib import Path

import numpy as np

import support_open_native_shape_family as shape

HERE = Path(__file__).resolve().parent


def main():
    # s is the maximum of the established six-event base. u,v are two arms;
    # x,y are incomparable joins. Older factors and records are identities.
    source = shape.lift((0, 0))
    precursor = (1 << len(source))-1
    endpoint = source + (precursor, precursor)
    active_edges = ((5, 6), (5, 7), (6, 8), (7, 8), (6, 9), (7, 9))
    hx = np.array([1, -1, 1, -1, 0, 0])
    hy = np.array([1, -1, 0, 0, 1, -1])
    unsigned = np.zeros((len(endpoint), 6), dtype=int)
    oriented = unsigned.copy()
    for j, (u, v) in enumerate(active_edges):
        unsigned[u, j] = unsigned[v, j] = 1
        oriented[u, j], oriented[v, j] = -1, 1
    group = np.array(list(itertools.product(range(3), repeat=2)), dtype=np.int16)
    codes = np.indices((9,)*6, dtype=np.int16).reshape(6, -1).T
    values = group[codes]

    def read(coefficients):
        pair = np.einsum('e,nec->nc', coefficients, values) % 3
        return 3*pair[:, 0] + pair[:, 1]

    xread, yread = read(hx), read(hy)
    old_code = 9*codes[:, 0]+codes[:, 1]
    # Counts for every source basis column and all 81 joint record outcomes.
    counts = np.bincount(old_code*81+xread*9+yread, minlength=81*81).reshape(81, 81)
    joint_branch_effect = F(int(counts[0, 0]), 9**4)
    # Off-diagonal source matrix elements vanish in each pulled-back effect,
    # because source edge labels are retained in mutually orthogonal outputs.
    single_counts = counts.reshape(81, 9, 9).sum(axis=2)
    single_branch_effect = F(int(single_counts[0, 0]), 9**4)

    # Complete x publication has dual Schur multiplier [hx(a)=hx(a')].
    # All y diagonal reads commute; every y-new-edge translation preserves hx.
    translations = []
    for gu, gv in itertools.product(group, repeat=2):
        change = np.zeros((6, 2), dtype=int)
        change[4], change[5] = gu, gv
        translations.append(bool(np.all((hx @ change) % 3 == 0)))

    # A sharper anti-smuggling control uses old shared edges, is charge
    # preserving, and is supported in y's inclusive causal past.
    z = np.array([1, -1, 0, 0, -1, 1])
    vertex_parameter = np.zeros(len(endpoint), dtype=int)
    vertex_parameter[6], vertex_parameter[7] = 1, -1
    full_gradient = oriented.T @ vertex_parameter
    omitted_x_shift = np.array([0, 0, 1, -1, 0, 0])
    probe_rows = []
    for g in group[1:]:
        shift = z[:, None]*g[None, :]
        dx, dy = (hx @ shift) % 3, (hy @ shift) % 3
        # The equality is independent of edge assignment. Check all columns.
        translated = (values + shift[None, :, :]) % 3
        translated_pair = np.einsum('e,nec->nc', hx, translated) % 3
        translated_x = 3*translated_pair[:, 0]+translated_pair[:, 1]
        retained_fraction = F(int(np.count_nonzero(translated_x == xread)), len(codes))
        probe_rows.append({"g": g.tolist(), "changes_x_read": dx.tolist(),
                           "changes_y_read": dy.tolist(),
                           "incidence_delta_zero": bool(np.all((unsigned @ shift) % 3 == 0)),
                           "Haar_T_expectation_before": F(1),
                           "Haar_T_expectation_after_unread_x_publication": retained_fraction,
                           "phase_effect_probability_before": F(1),
                           "phase_effect_probability_after": (1+retained_fraction)/2})

    # Each candidate's own append instrument has total effect I. They are
    # alternative destinations, not four outcomes of one normalized trial.
    menu = shape.a.downsets((0, 0))
    menu_effects = []
    for J in menu:
        I = 63 | (J << 6)
        row = shape.a.transition_row(source, I, source+(I,))
        menu_effects.append(row["normalized_Haar_fiber_mass"])
    uniform_paths = [F(1, len(menu)*len(shape.a.downsets((0, 0, J)))) for J in (0, 3)]
    # p=1/3 is an existing supplied control, not selected by these isometries.
    supplied_weights = [F(4, 9), F(2, 9), F(2, 9), F(1, 9)]

    source_path = HERE / "support_spectator_operational_locality_audit.json"
    prior = json.loads(source_path.read_text(encoding="utf-8"))
    swap = tuple(range(8))+(9, 8)
    read_swap = [0, 1, 4, 5, 2, 3]
    checks = {
        "upstream_assumption_audit_passes": prior["all_checks_pass"],
        "actual_endpoint_has_the_six_declared_active_edges": set(shape.a.hasse_edges(endpoint))-set(shape.a.hasse_edges(shape.BASE)) == set(active_edges),
        "two_publishers_are_incomparable": not (endpoint[9] & (1 << 8)) and not (endpoint[8] & (1 << 9)),
        "both_holonomies_are_gauge_invariant": bool(np.all((oriented @ hx) % 3 == 0) and np.all((oriented @ hy) % 3 == 0)),
        "all_native_joint_outcomes_have_equal_effect": bool(np.all(counts == 81)) and joint_branch_effect == F(1, 81),
        "single_and_joint_instruments_complete": bool(np.all(single_counts == 729)) and 9*single_branch_effect == 81*joint_branch_effect == 1,
        "retained_copy_maps_commute_under_newborn_identification": np.array_equal(hx[read_swap], hy) and {(swap[u], swap[v]) for u, v in shape.relations(endpoint)} == shape.relations(endpoint),
        "y_private_translation_read_algebra_is_x_publication_invariant": all(translations) and len(translations) == 81,
        "shared_probe_support_omits_x_and_its_new_edges": z[2] == z[3] == 0 and all(endpoint[9] & (1 << v) or v == 9 for e, c in zip(active_edges, z) if c for v in e),
        "shared_probe_preserves_all_incidence_and_y_value": all(r["incidence_delta_zero"] and r["changes_y_read"] == [0, 0] for r in probe_rows),
        "shared_probe_is_a_boundary_truncation_not_a_full_gauge_gradient": np.array_equal(z, full_gradient+omitted_x_shift) and bool(np.any((hx @ z) % 3)),
        "shared_probe_detects_complete_x_publication_without_outcome_selection": all(r["phase_effect_probability_after"] == F(1, 2) for r in probe_rows),
        "combining_complete_candidates_is_not_one_complete_trial": menu_effects == [1]*4 and sum(menu_effects) == 4,
        "uniform_candidate_repair_repeats_known_square_failure": uniform_paths == [F(1, 32), F(1, 20)],
        "supplied_geometry_weights_normalize_but_are_extra_data": sum(supplied_weights) == 1 and len(set(supplied_weights)) > 1,
    }
    payload = {"status": "restricted native instruments pass; selection missing; broad shared-past operation rule rejected conditionally",
               "source_certificate_sha256": hashlib.sha256(source_path.read_bytes()).hexdigest(),
               "active_edges": active_edges, "native_group": "F3^2", "active_assignments": len(codes),
               "source_basis_columns": 81, "joint_record_values": 81,
               "joint_read_effect_each": joint_branch_effect, "single_read_effect_each": single_branch_effect,
               "private_translation_combinations": len(translations),
               "conditional_shared_past_probe": {"shift_coefficients": z.tolist(), "cases": probe_rows,
                   "full_vertex_gradient": full_gradient.tolist(), "missing_x_edge_compensation": omitted_x_shift.tolist(),
                   "warning": "Gauge/charge-compatible archive operator, NOT a certified operation local to y"},
               "sum_of_unweighted_candidate_effects": sum(menu_effects),
               "uniform_menu_path_probabilities": uniform_paths, "supplied_p_one_third_weights": supplied_weights,
               "not_derived": ["joint operational access net", "physical publication choice", "autonomous birth-selection weights", "clock or opportunities", "geometry or QG limit"],
               "checks": checks, "all_checks_pass": all(checks.values())}

    def serialize(value):
        if isinstance(value, F):
            return str(value)
        if isinstance(value, np.generic):
            return value.item()
        raise TypeError(type(value).__name__)

    (HERE / "support_native_instrument_scheduler_audit.json").write_text(json.dumps(payload, indent=2, default=serialize), encoding="utf-8")
    print(f"Native instrument/selector audit: {sum(checks.values())}/{len(checks)}")
    print("Native assignments:", len(codes), "joint effect:", joint_branch_effect)
    print("Private translations:", len(translations), "shared-past phase probability: 1 -> 1/2")
    print("Unweighted menu effect:", sum(menu_effects), "uniform paths:", uniform_paths)
    if not all(checks.values()):
        raise SystemExit(str([name for name, passed in checks.items() if not passed]))


if __name__ == "__main__":
    main()
