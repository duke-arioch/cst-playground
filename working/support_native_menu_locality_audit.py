"""Audit exact three-slot eligibility, without introducing a growth kernel."""
from fractions import Fraction as F
import hashlib
import itertools
import json
from pathlib import Path

import support_native_record_geometry_cycle_gate as native

HERE = Path(__file__).resolve().parent
resource = native.resource
BASE = ("a", "b", "x", "y", "r", "s")
REL = set(map(tuple, native.sequential.geometry()[0]["final_relations"]))


def fan(n):
    vertices, relations = BASE, set(REL)
    for i in range(n):
        vertices, relations = resource.poset.append_event(vertices, relations, f"arm{i}", set(BASE))
    return vertices, relations


def rooted_menu(vertices, relations, anchor):
    """Covariant diagnostic replacement for the supplied external slots.

    Uses the WHOLE rooted parent, not just a candidate's precursor. Only
    reproduces this finite protocol; it is not adopted as a law.
    """
    base = frozenset({anchor} | {u for u, v in relations if v == anchor})
    future = frozenset(v for u, v in relations if u == anchor)
    if len(future) == 0:
        return {base}
    if len(future) == 1:
        return {base, base | future}
    if len(future) == 2:
        return {base | future}
    return set()


def restricted_view(vertices, relations, precursor):
    edges = resource.covers(vertices, relations)
    # Zero cochains are a reachable common witness. Ambient q=B_+a also
    # vanishes, so it cannot covertly encode the number of external arms.
    return {"vertices": sorted(precursor),
            "relations": sorted((u, v) for u, v in relations if u in precursor and v in precursor),
            "edge_labels": [(u, v, (0, 0)) for u, v in sorted(edges) if u in precursor and v in precursor],
            "incidence_values": [(v, (0, 0)) for v in sorted(precursor)],
            "records": [("r", (0, 0)), ("s", (0, 0))]}


def main():
    states = [fan(n) for n in range(7)]
    base = frozenset(BASE)
    views = [restricted_view(v, r, base) for v, r in states]
    menu_bits = [base in rooted_menu(v, r, "s") for v, r in states]
    witnesses = [{"existing_sibling_arms": n, "base_candidate_protocol_enabled": menu_bits[n],
                  "local_view_equal_to_initial": view == views[0]}
                 for n, view in enumerate(views)]
    # All label permutations of the eight-event fork prefix; the anchor is
    # transported as part of the already declared record/provenance context.
    vertices, relations = states[2]
    menu = rooted_menu(vertices, relations, "s")
    covariance_failures = 0
    for permutation in itertools.permutations(range(8)):
        relabel = dict(zip(vertices, permutation))
        moved = {(relabel[u], relabel[v]) for u, v in relations}
        actual = rooted_menu(permutation, moved, relabel["s"])
        expected = {frozenset(relabel[v] for v in ideal) for ideal in menu}
        covariance_failures += actual != expected
    spectator_v, spectator_r = resource.poset.append_event(vertices, relations, "outside", set())
    # Exact three-slot menu matches all reachable prefixes of BOTH motifs.
    protocol_matches = []
    for branch in ("chain", "fork"):
        v, r = BASE, set(REL)
        for stage, event in enumerate(("u", "v", "w")):
            expected = ({base} if stage == 0 else
                        {base, base | {"u"}} if stage == 1 else
                        {base | {"u", "v"}})
            protocol_matches.append(rooted_menu(v, r, "s") == expected)
            precursor = base if stage == 0 or (stage == 1 and branch == "fork") else frozenset(v)
            v, r = resource.poset.append_event(v, r, event, set(precursor))
        protocol_matches.append(rooted_menu(v, r, "s") == set())
    # A third arm is a perfectly legal native append, not a conservation
    # failure. This is the excluded candidate after the two-arm prefix.
    parent = native.past_tuple(vertices, relations)
    mask = sum(1 << i for i, v in enumerate(vertices) if v in base)
    cv, cr = resource.poset.append_event(vertices, relations, "third", set(base))
    extension = resource.archive.transition_row(parent, mask, native.past_tuple(cv, cr))
    # Reconvergence IS recognizable from its own past; an extra sibling
    # outside that past leaves the same proposed two-arm cap available.
    cap = base | {"arm0", "arm1"}
    cap_views = [restricted_view(*states[n], cap) for n in (2, 3)]
    cap_parent_local = {v for v in cap if v not in base}
    cap_recognized = (len(cap_parent_local) == 2
                      and not any((u, v) in states[2][1] for u, v in itertools.permutations(cap_parent_local, 2)))
    source_path = HERE / "support_native_record_geometry_cycle_gate.json"
    source = json.loads(source_path.read_text(encoding="utf-8"))
    # These are prescribed instrument probabilities, NOT raw rates. The
    # support contradiction uses only positive versus zero, not their size.
    p_zero_record = [F(1), F(1, 5), F(0)]
    checks = {
        "stored_native_geometry_certificate_passes": source["all_checks_pass"],
        "rooted_parent_rule_reproduces_both_finite_protocols": all(protocol_matches),
        "all_40320_fork_prefix_relabelings_are_covariant": covariance_failures == 0,
        "disconnected_spectator_does_not_change_rooted_menu": rooted_menu(spectator_v, spectator_r, "s") == menu,
        "all_seven_restricted_record_and_archive_views_identical": all(v == views[0] for v in views),
        "exact_menu_changes_support_on_identical_local_view": menu_bits[:3] == [True, True, False],
        "reachable_zero_incidence_witness_needs_no_hidden_counter": all(all(q == (0, 0) for _, q in v["incidence_values"]) for v in views),
        "deleting_outside_siblings_changes_eligibility": base not in menu and base in rooted_menu(*states[0], "s"),
        "third_arm_is_a_legal_downset_append": mask in resource.archive.downsets(parent),
        "third_arm_has_nine_supported_native_extensions": extension["unrestricted_archive_fiber_size"] == 9 and extension["new_star_incidence_rank"] == 1 and extension["old_edges_persist"],
        "third_arm_adds_no_cycle_and_has_unit_Haar_mass": extension["fresh_cycle_rank"] == 0 and extension["normalized_Haar_fiber_mass"] == 1,
        "cap_pattern_is_visible_in_its_own_precursor": cap_recognized,
        "outside_third_arm_does_not_change_local_cap_view": cap_views[0] == cap_views[1],
        "support_obstruction_is_positive_to_zero_not_a_ratio_claim": p_zero_record[0] > 0 and p_zero_record[1] > 0 and p_zero_record[2] == 0,
    }
    payload = {"status": "eligibility audit; parent-covariant but not strictly precursor-local exact menu; no new law or prediction ID",
               "source_certificate_sha256": hashlib.sha256(source_path.read_bytes()).hexdigest(),
               "premortem_flag": "Do not infer precursor-local eligibility from a relabeling-invariant parent count.",
               "scope": "Immutable restricted edge archive and published values; no consumable ports, updated frontier memory, or external slot identity.",
               "witnesses": witnesses, "common_local_view": views[0],
               "zero_record_candidate_probabilities": list(map(str, p_zero_record)),
               "relabelings_checked": 40320, "covariance_failures": covariance_failures,
               "third_arm_transition": extension,
               "checks": checks, "all_checks_pass": all(checks.values())}
    (HERE / "support_native_menu_locality_audit.json").write_text(json.dumps(payload, indent=2, default=resource.archive.serializable), encoding="utf-8")
    print(f"Native menu locality audit: {sum(checks.values())}/{len(checks)} checks")
    print("Identical local view; base-candidate support:", menu_bits)
    print("Zero-record prescribed probabilities:", list(map(str, p_zero_record)))
    print("Relabeling failures:", covariance_failures)
    for name, passed in checks.items():
        if not passed:
            print("FAILED:", name)
    if not all(checks.values()):
        raise SystemExit("menu locality audit failed")


if __name__ == "__main__":
    main()
