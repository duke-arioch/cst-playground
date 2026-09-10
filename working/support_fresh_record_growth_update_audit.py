"""Native publication works; audit two restricted growth-update ansatzes.

No update is adopted. A passing audit certifies the stated failures, NOT a
successful general fresh-record feedback dynamics.
"""
from fractions import Fraction as F
import hashlib
import itertools
import json
from pathlib import Path

import numpy as np

import support_located_record_open_growth_gate as prior

HERE = Path(__file__).resolve().parent
a = prior.a
shapes = prior.shapes
FIRST = shapes.native.first
PUBLISHED = (0, 0, 3)  # future arms u,v and their publisher/closure w
W = 2
P_OLD, P_NEW = F(1, 3), F(2, 3)


def kernel(P, J, p):
    return prior.benchmark.transitive_percolation_weight(P, J, p)


def accessible(J):
    return bool(J & (1 << W))


def cone_mass(P, p):
    return sum(kernel(P, J, p) for J in a.downsets(P) if accessible(J))


def raw_splice(P, J, old, new):
    return kernel(P, J, new if accessible(J) else old)


def budget_splice(P, J, old, new):
    if not accessible(J):
        return kernel(P, J, old)
    return cone_mass(P, old) * kernel(P, J, new) / cone_mass(P, new)


def native_publication():
    # Four actual diamond edges su,sv,uw,vw. The first two already exist.
    codes = np.array(list(itertools.product(range(9), repeat=4)))
    values = FIRST.GROUP[codes]
    cycle = np.array([1, -1, 1, -1])
    ell = FIRST.gid(np.einsum("e,nec->nc", cycle, values) % 3)
    incidence_boundary = np.zeros((4, 4), dtype=int)
    for i, (u, v) in enumerate(((0, 1), (0, 2), (1, 3), (2, 3))):
        incidence_boundary[i, u], incidence_boundary[i, v] = 1, -1
    counts = np.array([np.bincount(ell[j:j + 81], minlength=9) for j in range(0, 6561, 81)])
    psi = (1 + np.arange(81) % 5) * np.exp(1j * np.arange(81) / 7)
    psi /= np.linalg.norm(psi)
    amplitudes = np.repeat(psi, 81) / 9
    copied = np.zeros((6561, 9), dtype=complex)
    copied[np.arange(6561), ell] = amplitudes
    outcome_masses = np.sum(abs(copied) ** 2, axis=0)
    C = shapes.lift((0, 0))
    I = shapes.BASE_MASK | (3 << 6)
    row = a.transition_row(C, I, C + (I,))
    return {"edge_assignments_checked": 6561, "old_arm_assignments": 81,
            "cap_assignments_per_old_arm_and_record": sorted(set(counts.ravel().tolist())),
            "gauge_boundary_residual": int(np.max(abs(cycle @ incidence_boundary))),
            "copy_norm_residual": abs(float(np.vdot(copied, copied).real) - 1),
            "non_Haar_record_uniformity_residual": float(np.max(abs(outcome_masses - 1 / 9))),
            "joint_geometry_record_mass_each_given_old_zero_record": kernel((0, 0), 3, P_OLD) / 9,
            "new_native_edges": row["new_edge_count"], "new_cycle_rank": row["fresh_cycle_rank"]}


def main():
    publication = native_publication()
    levels = {3: {PUBLISHED}}
    for n in (3, 4):
        levels[n + 1] = {P + (J,) for P in levels[n] for J in a.downsets(P)}
    raw_bad_rows = repaired_bad_rows = outside_failures = cone_formula_failures = 0
    parents = branches = 0
    for states in levels.values():
        for P in states:
            parents += 1
            ideals = a.downsets(P)
            raw_bad_rows += sum(raw_splice(P, J, P_OLD, P_NEW) for J in ideals) != 1
            repaired_bad_rows += sum(budget_splice(P, J, P_OLD, P_NEW) for J in ideals) != 1
            w_future = 1 + sum(bool(mask & (1 << W)) for mask in P)
            for p in (P_OLD, P_NEW):
                cone_formula_failures += cone_mass(P, p) != 1 - (1 - p) ** w_future
            for J in ideals:
                branches += 1
                if not accessible(J):
                    outside_failures += budget_splice(P, J, P_OLD, P_NEW) != kernel(P, J, P_OLD)
    squares = mixed_failures = inside_failures = outside_square_failures = null_failures = 0
    for n in (3, 4):
        for P in levels[n]:
            for I, J in itertools.product(a.downsets(P), repeat=2):
                squares += 1
                left = budget_splice(P, I, P_OLD, P_NEW) * budget_splice(P + (I,), J, P_OLD, P_NEW)
                right = budget_splice(P, J, P_OLD, P_NEW) * budget_splice(P + (J,), I, P_OLD, P_NEW)
                if left != right:
                    if accessible(I) != accessible(J):
                        mixed_failures += 1
                    elif accessible(I):
                        inside_failures += 1
                    else:
                        outside_square_failures += 1
                null_left = budget_splice(P, I, P_OLD, P_OLD) * budget_splice(P + (I,), J, P_OLD, P_OLD)
                null_right = budget_splice(P, J, P_OLD, P_OLD) * budget_splice(P + (J,), I, P_OLD, P_OLD)
                null_failures += null_left != null_right

    P, X, Y = PUBLISHED, 0, 7
    raw_sum = sum(raw_splice(P, J, P_OLD, P_NEW) for J in a.downsets(P))
    outside_before = kernel(P, X, P_OLD)
    outside_after_global_normalization = raw_splice(P, X, P_OLD, P_NEW) / raw_sum
    xy = budget_splice(P, X, P_OLD, P_NEW) * budget_splice(P + (X,), Y, P_OLD, P_NEW)
    yx = budget_splice(P, Y, P_OLD, P_NEW) * budget_splice(P + (Y,), X, P_OLD, P_NEW)
    C = shapes.lift(P)
    IX, IY = shapes.BASE_MASK, shapes.BASE_MASK | (Y << 6)
    end_xy, end_yx = C + (IX, IY), C + (IY, IX)
    N = len(C)
    swap = tuple(range(N)) + (N + 1, N)
    endpoint_same = shapes.relations(end_xy) == {(swap[u], swap[v]) for u, v in shapes.relations(end_yx)}
    edge_count_xy = len(a.hasse_edges(end_xy)) - len(a.hasse_edges(C))
    edge_count_yx = len(a.hasse_edges(end_yx)) - len(a.hasse_edges(C))
    before_publication = (0, 0)
    publish_then_outside = kernel(before_publication, 3, P_OLD) / 9 * kernel(PUBLISHED, 0, P_OLD)
    outside_then_publish = kernel(before_publication, 0, P_OLD) * kernel(before_publication + (0,), 3, P_OLD) / 9
    parameter_identity = []
    for old, new in itertools.product((F(1, 4), F(1, 3), F(2, 3), F(3, 4)), repeat=2):
        l = budget_splice(P, X, old, new) * budget_splice(P + (X,), Y, old, new)
        r = budget_splice(P, Y, old, new) * budget_splice(P + (Y,), X, old, new)
        parameter_identity.append(l / r == (1 - new) / (1 - old))
    source_path = HERE / "support_located_record_open_growth_gate.json"
    source = json.loads(source_path.read_text(encoding="utf-8"))
    checks = {
        "stored_fixed_record_process_passes": source["all_checks_pass"],
        "native_fresh_loop_copy_is_normalized_for_non_Haar_input": publication["copy_norm_residual"] < 3e-12,
        "all_nine_fresh_records_retained_with_correct_conditional_mass": publication["non_Haar_record_uniformity_residual"] < 3e-12 and publication["cap_assignments_per_old_arm_and_record"] == [9],
        "native_publication_reads_one_gauge_invariant_new_cycle": publication["gauge_boundary_residual"] == 0 and publication["new_native_edges"] == 2 and publication["new_cycle_rank"] == 1,
        "baseline_publication_outside_birth_weights_commute": publish_then_outside == outside_then_publish == F(8, 2187),
        "raw_descendant_only_switch_fails_normalization": raw_sum == F(4, 3) and raw_bad_rows > 0,
        "global_renormalization_leaks_new_record_into_outside_branch": outside_before == F(8, 27) and outside_after_global_normalization == F(2, 9),
        "cone_budget_splice_is_complete_on_every_tested_parent": repaired_bad_rows == 0,
        "cone_budget_splice_preserves_every_outside_probability": outside_failures == 0,
        "cone_budget_matches_inclusive_future_selection_formula": cone_formula_failures == 0,
        "singleton_accessible_menu_cannot_change_geometry_probabilities": all(budget_splice(P, J, P_OLD, P_NEW) == kernel(P, J, P_OLD) for J in a.downsets(P)),
        "witness_compares_identical_actual_causal_endpoints": endpoint_same and edge_count_xy == edge_count_yx == 2,
        "budget_splice_mixed_square_fails_by_exact_factor_two": (xy, yx, xy / yx) == (F(8, 243), F(16, 243), F(1, 2)),
        "analytic_q_new_over_q_old_ratio_crosschecks": all(parameter_identity),
        "no_update_control_keeps_all_squares": null_failures == 0,
    }
    payload = {"status": "fresh publication succeeds; two restricted feedback substitutions rejected; audit pass is not dynamics pass",
               "source_certificate_sha256": hashlib.sha256(source_path.read_bytes()).hexdigest(),
               "native_publication": publication, "conditional_update": {"old_parameter": P_OLD, "new_nonzero_record_parameter": P_NEW},
               "baseline_publication_square_mass_per_record": publish_then_outside,
               "census": {"parents": parents, "branches": branches, "squares": squares,
                          "raw_bad_rows": raw_bad_rows, "budget_bad_rows": repaired_bad_rows,
                          "budget_outside_probability_failures": outside_failures,
                          "mixed_square_failures": mixed_failures, "inside_square_failures": inside_failures,
                          "outside_square_failures": outside_square_failures, "no_update_square_failures": null_failures},
               "witness": {"parent_future": P, "outside_precursor": X, "inside_precursor": Y,
                           "raw_row_sum": raw_sum, "outside_probability_before": outside_before,
                           "outside_probability_after_global_normalization": outside_after_global_normalization,
                           "budget_outside_then_inside": xy, "budget_inside_then_outside": yx,
                           "same_endpoint": endpoint_same, "same_new_edge_count": edge_count_xy},
               "checks": checks, "all_checks_pass": all(checks.values())}
    (HERE / "support_fresh_record_growth_update_audit.json").write_text(json.dumps(payload, indent=2, default=prior.serialize), encoding="utf-8")
    print(f"Fresh-record update audit: {sum(checks.values())}/{len(checks)} checks")
    print("Census:", payload["census"])
    print("Publication:", publication)
    print("Square witness:", xy, yx, "ratio", xy / yx)
    for name, passed in checks.items():
        if not passed:
            print("FAILED:", name)
    if not all(checks.values()):
        raise SystemExit("fresh-record diagnostic failed")


if __name__ == "__main__":
    main()
