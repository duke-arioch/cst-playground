"""Does the existing crown frame canonically supply braid-crossing memory?

The six auxiliary crown frames form an S3 torsor.  Cyclic C3 changes are frame
gauge, while reflections reverse the physical orientation doublet.  A local
crossing ledger compatible with that structure is therefore an F3-valued
twisted 1-cocycle

    z(gh) = z(g) + sign(g) z(h).

Open values can change by a twisted coboundary.  Closed two-reflection histories
must be gauge invariant.  This script exhausts all 3^6 functions S3 -> F3,
classifies the cocycles and tests canceling/positive/negative pure braids.
"""

from __future__ import annotations

import itertools
import json
from pathlib import Path


HERE = Path(__file__).resolve().parent
MOD = 3


def compose(left, right):
    """Permutation composition left after right."""
    return tuple(left[right[index]] for index in range(3))


def inverse(permutation):
    out = [0, 0, 0]
    for index, image in enumerate(permutation):
        out[image] = index
    return tuple(out)


def power(element, exponent):
    if exponent < 0:
        return power(inverse(element), -exponent)
    out = IDENTITY
    for _ in range(exponent):
        out = compose(out, element)
    return out


def parity(permutation):
    inversions = sum(
        permutation[left] > permutation[right]
        for left in range(3)
        for right in range(left + 1, 3)
    )
    return -1 if inversions % 2 else 1


def element_name(element):
    if element == IDENTITY:
        return "e"
    for exponent in range(1, 3):
        if element == power(ROTATION, exponent):
            return "r" if exponent == 1 else "r^2"
    for exponent in range(3):
        if element == compose(power(ROTATION, exponent), REFLECTION):
            return "s" if exponent == 0 else f"r^{exponent}s"
    raise AssertionError("unknown S3 element")


ELEMENTS = tuple(itertools.permutations(range(3)))
IDENTITY = (0, 1, 2)
ROTATION = (1, 2, 0)
REFLECTION = (0, 2, 1)
ELEMENT_INDEX = {element: index for index, element in enumerate(ELEMENTS)}


def cocycle_value(table, element):
    return table[ELEMENT_INDEX[element]]


def is_twisted_cocycle(table):
    for left, right in itertools.product(ELEMENTS, repeat=2):
        lhs = cocycle_value(table, compose(left, right))
        rhs = (
            cocycle_value(table, left)
            + parity(left) * cocycle_value(table, right)
        ) % MOD
        if lhs != rhs:
            return False
    return True


def gauge_transform(table, potential):
    # Twisted coboundary delta u(g) = g.u - u.
    return tuple(
        (
            cocycle_value(table, element)
            + (parity(element) - 1) * potential
        )
        % MOD
        for element in ELEMENTS
    )


def compose_path(steps):
    total = IDENTITY
    for step in steps:
        total = compose(step, total)
    return total


def twisted_path_value(table, steps):
    # If total_new = step * total_old, the cocycle law gives this recursion.
    value = 0
    for step in steps:
        value = (cocycle_value(table, step) + parity(step) * value) % MOD
    return value


def table_dict(table):
    return {
        element_name(element): cocycle_value(table, element)
        for element in ELEMENTS
    }


def main():
    seam = json.loads(
        (HERE / "crown_seam_transport_classification.json").read_text(
            encoding="utf-8"
        )
    )
    frame = json.loads(
        (HERE / "crown_frame_groupoid_winding_gate.json").read_text(
            encoding="utf-8"
        )
    )

    # Presentation checks for D3 = S3.
    assert power(ROTATION, 3) == IDENTITY
    assert power(REFLECTION, 2) == IDENTITY
    assert compose(REFLECTION, compose(ROTATION, REFLECTION)) == power(ROTATION, -1)
    assert sum(parity(element) == 1 for element in ELEMENTS) == 3

    all_tables = tuple(itertools.product(range(MOD), repeat=len(ELEMENTS)))
    cocycles = tuple(table for table in all_tables if is_twisted_cocycle(table))
    cocycle_set = set(cocycles)

    # Quotient by open-chart gauge.  The invariant will be k=z(r).
    unseen = set(cocycles)
    gauge_orbits = []
    while unseen:
        seed = min(unseen)
        orbit = {gauge_transform(seed, potential) for potential in range(MOD)}
        if not orbit.issubset(cocycle_set):
            raise AssertionError("twisted gauge transform left cocycle space")
        unseen -= orbit
        invariants = {cocycle_value(table, ROTATION) for table in orbit}
        if len(invariants) != 1:
            raise AssertionError("rotation holonomy changed under open-chart gauge")
        k = next(iter(invariants))
        canonical = next(
            table
            for table in orbit
            if cocycle_value(table, REFLECTION) == 0
        )
        gauge_orbits.append(
            {
                "k": k,
                "size": len(orbit),
                "canonical_table": table_dict(canonical),
                "all_tables": [table_dict(table) for table in sorted(orbit)],
                "reflection_partner_k": (-k) % MOD,
            }
        )
    gauge_orbits.sort(key=lambda row: row["k"])

    # The three reflections are different lifts of an unoriented local swap.
    # A closed two-swap history is nevertheless invariant:
    #   s,s       -> e       (canceling/unlinked)
    #   s,rs      -> r       (positive full winding)
    #   rs,s      -> r^-1    (negative full winding).
    second_reflection = compose(ROTATION, REFLECTION)
    history_specs = (
        ("unlinked_canceling", (REFLECTION, REFLECTION)),
        ("positive_full_twist", (REFLECTION, second_reflection)),
        ("negative_full_twist", (second_reflection, REFLECTION)),
    )
    history_rows = []
    for orbit in gauge_orbits:
        k = orbit["k"]
        orbit_tables = [
            table
            for table in cocycles
            if cocycle_value(table, ROTATION) == k
        ]
        for history_name, steps in history_specs:
            total = compose_path(steps)
            values = {twisted_path_value(table, steps) for table in orbit_tables}
            direct_values = {cocycle_value(table, total) for table in orbit_tables}
            history_rows.append(
                {
                    "class_k": k,
                    "history": history_name,
                    "step_names": [element_name(step) for step in steps],
                    "total_morphism": element_name(total),
                    "path_values_over_all_open_gauges": sorted(values),
                    "direct_cocycle_values": sorted(direct_values),
                    "open_gauge_independent": len(values) == 1,
                    "cocycle_composition_exact": values == direct_values,
                }
            )

    # Change cyclic origin by simultaneous conjugation with r^j.  The closed
    # positive and negative histories must remain k and -k respectively.
    basepoint_violations = 0
    for table in cocycles:
        k = cocycle_value(table, ROTATION)
        for origin in range(3):
            change = power(ROTATION, origin)
            change_inverse = inverse(change)
            conjugated_steps = tuple(
                compose(change, compose(step, change_inverse))
                for step in (REFLECTION, second_reflection)
            )
            positive_value = twisted_path_value(table, conjugated_steps)
            basepoint_violations += int(positive_value != k)

    # An orientation-only rule factors through parity.  Such rules are exactly
    # the k=0 orbit and therefore cannot remember a signed braid.
    orientation_only = []
    for table in cocycles:
        values_by_parity = {
            sign: {
                cocycle_value(table, element)
                for element in ELEMENTS
                if parity(element) == sign
            }
            for sign in (-1, 1)
        }
        if all(len(values) == 1 for values in values_by_parity.values()):
            orientation_only.append(table)
    orientation_only_classes = sorted(
        {cocycle_value(table, ROTATION) for table in orientation_only}
    )

    seam_classes = sorted(
        orbit["closed_character_indices"][0]
        for orbit in seam["analytic_classification"]["gauge_orbits"]
    )
    crossing_classes = [row["k"] for row in gauge_orbits]

    expected_history = {
        0: {"unlinked_canceling": 0, "positive_full_twist": 0, "negative_full_twist": 0},
        1: {"unlinked_canceling": 0, "positive_full_twist": 1, "negative_full_twist": 2},
        2: {"unlinked_canceling": 0, "positive_full_twist": 2, "negative_full_twist": 1},
    }
    for row in history_rows:
        assert row["path_values_over_all_open_gauges"] == [
            expected_history[row["class_k"]][row["history"]]
        ]

    result = {
        "experiment": "crown-frame twisted crossing-cocycle classification",
        "input_structure": {
            "frame_group": "S3 = C3 semidirect C2",
            "cyclic_C3_role": "auxiliary frame-origin gauge",
            "reflection_role": "physical orientation reversal",
            "coefficient_module": "F3 with reflections acting by negation",
            "twisted_cocycle_law": "z(gh)=z(g)+sign(g)z(h)",
            "inherited_frame_gate_pass": frame["decision"][
                "cyclic_basepoint_is_auxiliary_gauge"
            ],
        },
        "exact_classification": {
            "all_functions_S3_to_F3": len(all_tables),
            "twisted_cocycles": len(cocycles),
            "open_gauge_orbits": len(gauge_orbits),
            "orbit_rows": gauge_orbits,
            "cohomology": "H1(S3; F3_sign) = F3",
            "gauge_invariant": "k=z(r)",
            "orientation_only_cocycle_count": len(orientation_only),
            "orientation_only_classes": orientation_only_classes,
        },
        "closed_braid_histories": {
            "rows": history_rows,
            "cyclic_basepoint_violations": basepoint_violations,
            "unlinked_value": "0 in every class",
            "positive_value": "k",
            "negative_value": "-k",
        },
        "seam_cross_check": {
            "existing_seam_classes": seam_classes,
            "crossing_cocycle_classes": crossing_classes,
            "class_sets_identical": seam_classes == crossing_classes,
            "identification": (
                "The seam invariant W^3=omega^(k m) and the closed two-crossing "
                "holonomy z(r)=k are the same Z3 groupoid-cohomology choice."
            ),
        },
        "decision": {
            "existing_frame_data_supports_signed_crossing_cocycle": True,
            "open_crossing_sign_is_gauge_invariant": False,
            "closed_pure_braid_value_is_gauge_invariant": True,
            "orientation_doublet_alone_detects_braid": False,
            "full_frame_groupoid_quantizes_crossing_memory": True,
            "faithful_crossing_class_unique_up_to_orientation": True,
            "trivial_crossing_class_survives": True,
            "current_cst_axioms_select_faithful_class": False,
            "new_continuous_parameter_required": False,
            "new_discrete_bridge_choice_required": True,
            "verdict": (
                "The crown frame does not canonically manufacture faithful braid memory. "
                "It supplies the exact twisted cohomology slot in which such memory lives "
                "and quantizes it to k=0,+1,-1.  The nontrivial pair is one unoriented "
                "faithful theory, but the trivial class remains fully coherent."
            ),
            "conceptual_gain": (
                "The seam twist class and the two-core crossing ledger are not separate "
                "postulates: they are two readings of the same S3 twisted-cocycle class."
            ),
            "recommended_stopping_point": (
                "Adopt one explicit discrete principle—closed oriented causal windings "
                "faithfully read conserved Wilson holonomy—or retain k=0 and k=+/-1 as "
                "distinct superselection theories. Further frame-only searches cannot select k."
            ),
        },
        "premortem": {
            "analytical_test_first": "CLEAN: all 729 functions on S3 are exhausted exactly.",
            "observable_well_defined": "CLEAN: only closed two-exchange holonomy is interpreted physically; open values are gauge dependent.",
            "smuggled_assumption": "CLEAN: all cocycles are classified and k=1 is never assumed.",
            "algorithm_artifact": "CLEAN: finite group identities, not simulation or move ordering.",
            "effect_size": "CLEAN: residues 0,+1,-1 are exact.",
            "simplest_alternative": "SURVIVES: the k=0 cocycle passes every frame, gluing, reflection, and history condition.",
            "falsifiability": "CLEAN: an inherited axiom eliminating the k=0 orbit would reverse the verdict.",
        },
    }

    # Hard gates.
    assert len(all_tables) == 729
    assert len(cocycles) == 9
    assert len(gauge_orbits) == 3
    assert all(row["size"] == 3 for row in gauge_orbits)
    assert crossing_classes == [0, 1, 2]
    assert orientation_only_classes == [0]
    assert basepoint_violations == 0
    assert all(row["open_gauge_independent"] for row in history_rows)
    assert all(row["cocycle_composition_exact"] for row in history_rows)
    assert seam_classes == crossing_classes

    output = HERE / "crown_crossing_cocycle_gate.json"
    output.write_text(json.dumps(result, indent=2), encoding="utf-8")
    print("CROWN CROSSING-COCYCLE GATE")
    print("functions / cocycles / gauge classes:", len(all_tables), len(cocycles), len(gauge_orbits))
    print("orientation-only classes:", orientation_only_classes)
    print("crossing classes:", crossing_classes)
    print("matches seam classes:", seam_classes == crossing_classes)
    print("faithful selected:", False)
    print(output)


if __name__ == "__main__":
    main()
