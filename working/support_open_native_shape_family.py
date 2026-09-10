"""Finite support atlas above a record-bearing base. No growth probabilities.

Enumerates future posets, quotients names, and checks native append squares.
The nine-valued decoration group imposes no event-count or valence quota.
"""
from collections import Counter
from fractions import Fraction
from itertools import permutations, product
import hashlib
import json
from pathlib import Path

import support_native_record_geometry_cycle_gate as native

HERE = Path(__file__).resolve().parent
a = native.resource.archive
BASE = (0, 0, 3, 3, 15, 31)
BASE_MASK = 63


def lift(future):
    return BASE + tuple(BASE_MASK | (p << 6) for p in future)


def relations(past):
    return {(i, j) for j, p in enumerate(past) for i in range(len(past)) if p & (1 << i)}


def canonical(past):
    """Exact unlabeled order key, NOT a histogram of graph invariants."""
    n = len(past)
    rel = relations(past)
    return min((sum(1 << (mapping[i] * n + mapping[j]) for i, j in rel)
                for mapping in permutations(range(n))), default=0)


def invariants(future):
    n = len(future)
    height = []
    for p in future:
        height.append(1 + max((height[i] for i in range(len(height)) if p & (1 << i)), default=0))
    width = max((mask.bit_count() for mask in range(1 << n)
                 if all(not (p & mask) for j, p in enumerate(future) if mask & (1 << j))), default=0)
    edges = a.hasse_edges(lift(future))
    beta = a.cycle_rank(6 + n, edges) - 2
    return {"height_future": max(height, default=0), "width_future": width,
            "new_cycle_rank": beta, "future_past_masks": future}


def main():
    levels = {0: {()}}
    for n in range(5):
        levels[n + 1] = {p + (I,) for p in levels[n] for I in a.downsets(p)}
    rows, atlas = [], {}
    all_lifted_ideals_match = True
    all_lifts = True
    transitions = 0
    max_arity = 0
    for n, level in levels.items():
        representatives = {}
        for future in sorted(level):
            representatives.setdefault(canonical(future), future)
            parent = lift(future)
            actual = {I for I in a.downsets(parent) if I & (1 << 5)}
            expected = {BASE_MASK | (J << 6) for J in a.downsets(future)}
            all_lifted_ideals_match &= actual == expected
            if n < 5:
                for J in a.downsets(future):
                    I = BASE_MASK | (J << 6)
                    row = a.transition_row(parent, I, parent + (I,))
                    d = row["new_edge_count"]
                    max_arity = max(max_arity, d)
                    all_lifts &= (row["old_edges_persist"] and row["new_star_incidence_rank"] == d
                                  and row["fresh_cycle_rank"] == d - 1
                                  and row["normalized_Haar_fiber_mass"] == 1
                                  and row["unrestricted_archive_fiber_size"] == 9 ** d)
                    transitions += 1
        inv = [invariants(p) for p in representatives.values()]
        atlas[n] = inv
        hist = dict(sorted(Counter(x["new_cycle_rank"] for x in inv).items()))
        rows.append({"future_events": n, "naturally_labeled_orders": len(level),
                     "unlabeled_shapes": len(representatives),
                     "unlabeled_cycle_rank_histogram": hist,
                     "future_height_range": [min(x["height_future"] for x in inv), max(x["height_future"] for x in inv)],
                     "future_width_range": [min(x["width_future"] for x in inv), max(x["width_future"] for x in inv)]})

    square_count = 0
    square_failures = 0
    normalization_controls = []
    for n in range(4):
        for future in sorted(levels[n]):
            parent = lift(future)
            ideals = [BASE_MASK | (J << 6) for J in a.downsets(future)]
            for I, J in product(ideals, repeat=2):
                # Both births use fixed old precursors, so they are unrelated.
                ij, ji = parent + (I, J), parent + (J, I)
                m = len(parent)
                swap = {i: (m + 1 if i == m else m if i == m + 1 else i) for i in range(m + 2)}
                moved = {(swap[u], swap[v]) for u, v in relations(ji)}
                eq = moved == relations(ij)
                di, dj = len(a.precursor_maxima(parent, I)), len(a.precursor_maxima(parent, J))
                eq &= a.precursor_maxima(parent + (I,), J) == a.precursor_maxima(parent, J)
                eq &= a.precursor_maxima(parent + (J,), I) == a.precursor_maxima(parent, I)
                # Haar preparation is uniform on exactly the same named new
                # edges; equality includes the amplitude, not only support.
                eq &= Fraction(1, 3 ** (di + dj)) == Fraction(1, 3 ** di) * Fraction(1, 3 ** dj)
                square_failures += not eq
                square_count += 1
            # Diagnostic only: the tempting equiprobable menu is NOT adopted.
            if n == 2 and future == (0, 0):
                J_empty, J_full = BASE_MASK, BASE_MASK | (3 << 6)
                after_empty = sum(bool(I & (1 << 5)) for I in a.downsets(parent + (J_empty,)))
                after_full = sum(bool(I & (1 << 5)) for I in a.downsets(parent + (J_full,)))
                normalization_controls = [str(Fraction(1, len(ideals) * after_empty)),
                                          str(Fraction(1, len(ideals) * after_full))]

    examples = {
        "chain": (0, 1, 3, 7, 15),
        "five_parallel_arms": (0, 0, 0, 0, 0),
        "binary_reconvergence": (0, 0, 3),
        "three_way_reconvergence": (0, 0, 0, 7),
        "four_way_reconvergence": (0, 0, 0, 0, 15),
        "overlapping_binary_joins": (0, 0, 0, 3, 6),
    }
    examples = {name: invariants(p) for name, p in examples.items()}
    # Sharing an old input does not identify the two joins or consume it.
    overlap = lift((0, 0, 0))
    I, J = BASE_MASK | (3 << 6), BASE_MASK | (6 << 6)
    overlap_ok = (I in a.downsets(overlap + (J,)) and J in a.downsets(overlap + (I,)))
    # In F3^2 the two coordinates each range over 0,1,2. This does not
    # restrict the integer number of independent group-valued loop reads.
    group = list(product(range(3), repeat=2))
    checks = {
        "base_is_exact_native_two_reader_endpoint": relations(BASE) == {(BASE_NAMES.index(u), BASE_NAMES.index(v)) for u, v in native.sequential.geometry()[0]["final_relations"]},
        "all_candidate_precursors_biject_with_future_order_ideals": all_lifted_ideals_match,
        "all_enumerated_appends_have_native_support_and_unit_Haar_mass": all_lifts,
        "independent_birth_support_and_Haar_squares_commute": square_failures == 0,
        "exact_unlabeled_counts_through_five_future_events": [r["unlabeled_shapes"] for r in rows] == [1, 1, 2, 5, 16, 63],
        "all_finite_scan_heights_and_widths_reach_both_extremes": all(r["future_height_range"] == [1, r["future_events"]] and r["future_width_range"] == [1, r["future_events"]] for r in rows[1:]),
        "chain_and_wide_fan_both_have_no_new_cycles": examples["chain"]["new_cycle_rank"] == examples["five_parallel_arms"]["new_cycle_rank"] == 0,
        "multiway_reconvergence_has_k_minus_one_new_cycles": [examples[name]["new_cycle_rank"] for name in ("binary_reconvergence", "three_way_reconvergence", "four_way_reconvergence")] == [1, 2, 3],
        "overlapping_joins_share_input_without_consuming_it": overlap_ok and examples["overlapping_binary_joins"]["new_cycle_rank"] == 2,
        "group_has_nine_values_without_arity_three_bound": len(group) == 9 and max_arity == 4,
        "blind_row_normalization_still_fails_path_equality": normalization_controls == ["1/32", "1/20"],
    }
    source_path = HERE / "support_native_menu_locality_audit.json"
    source = json.loads(source_path.read_text(encoding="utf-8"))
    checks["stored_menu_audit_passes"] = source["all_checks_pass"]
    payload = {"status": "support and shape atlas only; no probabilities, geometry selection or new prediction ID",
               "scope": "All new events lie above the declared record-bearing base; no consumed ports or compulsory publication.",
               "source_certificate_sha256": hashlib.sha256(source_path.read_bytes()).hexdigest(),
               "shape_census": rows, "shape_representatives": atlas, "examples": examples,
               "native_transitions_checked": transitions, "independent_squares_checked": square_count,
               "square_failures": square_failures, "equal_menu_path_control": normalization_controls,
               "checks": checks, "all_checks_pass": all(checks.values())}
    (HERE / "support_open_native_shape_family.json").write_text(json.dumps(payload, indent=2), encoding="utf-8")
    print(f"Open native shape family: {sum(checks.values())}/{len(checks)} checks")
    for row in rows:
        print(row)
    print("Transitions / independent squares:", transitions, square_count)
    print("Equal-menu control:", normalization_controls)
    if not all(checks.values()):
        raise SystemExit("shape family audit failed")


BASE_NAMES = ("a", "b", "x", "y", "r", "s")
if __name__ == "__main__":
    main()
