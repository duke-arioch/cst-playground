"""Analytical gate for identifying separator keys with incidence translations."""

import json
import sys
from pathlib import Path


HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import conserved_flow_closure as incidence  # noqa: E402


def add(left, right):
    return tuple((a + b) % 3 for a, b in zip(left, right))


def main():
    census = json.loads(
        (HERE / "decorated_separator_memory_audit.json").read_text(
            encoding="utf-8"
        )
    )
    blocks = census["rows"][0]["separator_label_blocks"]
    ranks = {
        tuple(int(value) for value in key.strip("()").split(", ")): row["rank"]
        for key, row in blocks.items()
    }
    group = sorted(ranks)

    mismatches = []
    for shift in group:
        for key in group:
            target = add(key, shift)
            if ranks[key] != ranks[target]:
                mismatches.append({
                    "shift": list(shift),
                    "source": list(key),
                    "target": list(target),
                    "source_rank": ranks[key],
                    "target_rank": ranks[target],
                })

    antichain_edges = incidence.hasse_edges(0, 4)
    result = {
        "experiment": "fiber/incidence register-identification gate",
        "antichain_hasse_edges": antichain_edges,
        "fiber_ranks": {str(key): value for key, value in ranks.items()},
        "translation_comparisons": len(group) ** 2,
        "rank_mismatches_under_translation": len(mismatches),
        "mismatches": mismatches,
        "gates": {
            "fiber_square_has_incidence_generator": bool(antichain_edges),
            "fiber_rank_constant_on_translation_orbit": not mismatches,
            "direct_register_identification_allowed": (
                bool(antichain_edges) and not mismatches
            ),
        },
        "decision": (
            "reject direct identification; construct an invariant-key bridge "
            "on a nontrivial causal separator"
        ),
    }
    output = HERE / "fiber_incidence_bridge_gate.json"
    output.write_text(json.dumps(result, indent=2), encoding="utf-8")

    print("antichain Hasse edges:", antichain_edges)
    print("fiber ranks:", ranks)
    print("translation rank mismatches: %d/%d" % (
        len(mismatches), len(group) ** 2
    ))
    for gate, passed in result["gates"].items():
        print("PASS" if passed else "FAIL", gate)
    print("saved", output)


if __name__ == "__main__":
    main()
