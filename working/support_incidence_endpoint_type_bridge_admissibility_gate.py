"""Admissibility classification for incidence-derived endpoint types.

This gate does not install a bridge or alter the growth law.  It classifies
candidate reads of the existing F3^2 incidence/provenance archive against the
requirements of the abstract symmetric endpoint-kernel theorem.

The exact new calculation asks whether the full birth-star flux

    t = sum_e g_e in F3^2

is a more canonical candidate than a chosen scalar trit.  It audits GL(2,3)
and SL(2,3) covariance, scalar-compression obstructions, star-fiber counts,
and the empty-star/full-support obstruction.  All claims about support closure
and dynamics are inherited conservatively from existing machine certificates.
"""

from __future__ import annotations

import itertools
import json
from pathlib import Path


HERE = Path(__file__).resolve().parent
P = 3
VECTORS = tuple(itertools.product(range(P), repeat=2))


def determinant(matrix):
    return (matrix[0][0] * matrix[1][1] - matrix[0][1] * matrix[1][0]) % P


def matrix_group(det_value=None):
    rows = []
    for entries in itertools.product(range(P), repeat=4):
        matrix = ((entries[0], entries[1]), (entries[2], entries[3]))
        det = determinant(matrix)
        if det == 0:
            continue
        if det_value is None or det == det_value:
            rows.append(matrix)
    return tuple(rows)


def act(matrix, vector):
    return (
        (matrix[0][0] * vector[0] + matrix[0][1] * vector[1]) % P,
        (matrix[1][0] * vector[0] + matrix[1][1] * vector[1]) % P,
    )


def add_vectors(vectors):
    return (
        sum(vector[0] for vector in vectors) % P,
        sum(vector[1] for vector in vectors) % P,
    )


def orbits(group):
    unseen = set(VECTORS)
    rows = []
    while unseen:
        seed = min(unseen)
        orbit = {act(matrix, seed) for matrix in group}
        rows.append(tuple(sorted(orbit)))
        unseen -= orbit
    return tuple(sorted(rows, key=lambda row: (len(row), row)))


def fixed_covectors(group):
    """Linear ell with ell(Mv)=ell(v) for every M and v."""
    fixed = []
    for covector in VECTORS:
        if all(
            (
                covector[0] * act(matrix, vector)[0]
                + covector[1] * act(matrix, vector)[1]
            )
            % P
            == (covector[0] * vector[0] + covector[1] * vector[1]) % P
            for matrix in group
            for vector in VECTORS
        ):
            fixed.append(covector)
    return tuple(fixed)


def equivariant_surjective_three_colorings(group):
    """Count surjections V->3 whose colors carry an induced group action."""
    count = 0
    for coloring in itertools.product(range(3), repeat=len(VECTORS)):
        if len(set(coloring)) != 3:
            continue
        equivariant = True
        for matrix in group:
            induced = {}
            for index, vector in enumerate(VECTORS):
                source_color = coloring[index]
                target_index = VECTORS.index(act(matrix, vector))
                target_color = coloring[target_index]
                previous = induced.get(source_color)
                if previous is not None and previous != target_color:
                    equivariant = False
                    break
                induced[source_color] = target_color
            if not equivariant:
                break
            if len(set(induced.values())) != 3:
                equivariant = False
                break
        if equivariant:
            count += 1
    return count


def star_flux_fibers(edge_count):
    counts = {vector: 0 for vector in VECTORS}
    for assignment in itertools.product(VECTORS, repeat=edge_count):
        counts[add_vectors(assignment)] += 1
    return counts


def exact_controls():
    gl = matrix_group()
    sl = matrix_group(det_value=1)
    gl_orbits = orbits(gl)
    sl_orbits = orbits(sl)
    gl_fixed = fixed_covectors(gl)
    sl_fixed = fixed_covectors(sl)
    gl_equivariant_colorings = equivariant_surjective_three_colorings(gl)
    sl_equivariant_colorings = equivariant_surjective_three_colorings(sl)

    fiber_rows = {}
    for edge_count in range(5):
        counts = star_flux_fibers(edge_count)
        fiber_rows[str(edge_count)] = {
            "counts_by_flux": {
                str(vector): count for vector, count in counts.items()
            },
            "distinct_counts": sorted(set(counts.values())),
            "full_support": all(count > 0 for count in counts.values()),
        }

    checks = {
        "GL_order_is_48": len(gl) == 48,
        "SL_order_is_24": len(sl) == 24,
        "GL_flux_orbits_are_zero_and_nonzero": sorted(map(len, gl_orbits)) == [1, 8],
        "SL_flux_orbits_are_zero_and_nonzero": sorted(map(len, sl_orbits)) == [1, 8],
        "no_nonzero_GL_invariant_linear_scalar_read": gl_fixed == ((0, 0),),
        "no_nonzero_SL_invariant_linear_scalar_read": sl_fixed == ((0, 0),),
        "no_surjective_invariant_scalar_trit_read": (
            len(gl_orbits) < 3 and len(sl_orbits) < 3
        ),
        "no_surjective_equivariant_GL_three_state_quotient": (
            gl_equivariant_colorings == 0
        ),
        "no_surjective_equivariant_SL_three_state_quotient": (
            sl_equivariant_colorings == 0
        ),
        "full_vector_flux_is_covariant": all(
            act(matrix, add_vectors(assignment))
            == add_vectors(tuple(act(matrix, vector) for vector in assignment))
            for matrix in gl
            for assignment in itertools.product(VECTORS, repeat=3)
        ),
        "equality_kernel_is_GL_invariant": all(
            (left == right) == (act(matrix, left) == act(matrix, right))
            for matrix in gl
            for left in VECTORS
            for right in VECTORS
        ),
        "nonempty_Haar_stars_have_uniform_flux_fibers": all(
            fiber_rows[str(edge_count)]["distinct_counts"]
            == [9 ** (edge_count - 1)]
            for edge_count in range(1, 5)
        ),
        "empty_star_flux_lacks_full_support": (
            not fiber_rows["0"]["full_support"]
            and fiber_rows["0"]["counts_by_flux"][str((0, 0))] == 1
        ),
    }
    return {
        "checks": checks,
        "all_pass": all(checks.values()),
        "group_data": {
            "GL_order": len(gl),
            "SL_order": len(sl),
            "GL_orbits": [[list(vector) for vector in orbit] for orbit in gl_orbits],
            "SL_orbits": [[list(vector) for vector in orbit] for orbit in sl_orbits],
            "GL_fixed_covectors": [list(value) for value in gl_fixed],
            "SL_fixed_covectors": [list(value) for value in sl_fixed],
            "invariant_scalar_maps_to_F3": 3 ** len(gl_orbits),
            "surjective_invariant_scalar_maps_to_F3": 0,
            "surjective_GL_equivariant_three_colorings": gl_equivariant_colorings,
            "surjective_SL_equivariant_three_colorings": sl_equivariant_colorings,
        },
        "star_flux_fibers": fiber_rows,
    }


def document_controls():
    endpoint_theorem = (HERE / "symmetric_endpoint_kernel_decorated_csg_theorem.md").read_text(
        encoding="utf-8"
    )
    tower = (HERE / "support_endpoint_kernel_provenance_tower_realization_gate_result.md").read_text(
        encoding="utf-8"
    )
    junction = (HERE / "support_geometry_fibered_incidence_provenance_junction_gate_result.md").read_text(
        encoding="utf-8"
    )
    one_event = (HERE / "support_one_event_provenance_growth_tower_gate_result.md").read_text(
        encoding="utf-8"
    )
    retract = (HERE / "support_common_qutrit_karoubi_retract_gate_result.md").read_text(
        encoding="utf-8"
    )
    chain = json.loads(
        (HERE / "chain_cp_archive_bridge_gate.json").read_text(encoding="utf-8")
    )

    endpoint_flat = " ".join(endpoint_theorem.lower().split())
    tower_flat = " ".join(tower.lower().split())
    junction_flat = " ".join(junction.lower().split())
    one_event_flat = " ".join(one_event.lower().split())
    retract_flat = " ".join(retract.lower().split())

    checks = {
        "D41_requires_finite_durable_types_and_full_support_state": (
            "finite set of durable event types" in endpoint_flat
            and "full-support probability state" in endpoint_flat
        ),
        "D41_type_is_not_mutable_vertex_charge": (
            "immutable provenance, not the mutable unsigned" in endpoint_flat
        ),
        "scalar_provenance_read_is_chart_safe_on_certified_tower": (
            "named newborn trit is a legitimate local provenance read" in tower_flat
            and "newborn-type transport" in tower_flat
        ),
        "fixed_peer_tower_fails_support_closure": (
            "does not realize the normalized backreaction law" in tower_flat
            and "omits positive linked-cap outcomes" in tower_flat
        ),
        "finite_geometry_junction_keeps_endpoint_type_declared": (
            "endpoint-type identification" in junction_flat
            and "declared inputs" in junction_flat
        ),
        "independent_newborn_trit_factor_fails_at_resonant_step": (
            "strictly factorized newborn law" in one_event_flat
            and "not a character of any three-dimensional" in one_event_flat
        ),
        "finite_field_common_qutrit_is_not_natural_on_all_test_fillings": (
            "no natural common karoubi retract" in retract_flat
        ),
        "Hilbert_qutrit_requires_counting_linearization": (
            "natural retract only after the existing quantum/hilbert linearization"
            in retract_flat
        ),
        "actual_chain_mark_law_is_context_dependent": (
            chain["mark_law"]["chain_profile_class_count"] == 9
            and chain["mark_law"]["chain_profile_TV_diameter"] > 0
        ),
        "existing_fixed_CP_bridge_is_not_selected": (
            not chain["decision"]["existing_CP_archive_selects_physical_chain_quantum_fiber"]
        ),
    }
    return {
        "checks": checks,
        "all_pass": all(checks.values()),
        "chain_mark_law": {
            "profile_classes": chain["mark_law"]["chain_profile_class_count"],
            "TV_diameter": chain["mark_law"]["chain_profile_TV_diameter"],
        },
    }


def candidates():
    return [
        {
            "candidate": "current unsigned vertex charge",
            "source": "incidence archive",
            "canonicality": "PASS as an F3^2-valued covariant",
            "durability": "FAIL for D41",
            "stationary_state": "FAIL",
            "support_closure": "not reached",
            "verdict": "REJECT as immutable endpoint type",
            "reason": (
                "D41 requires immutable provenance; the current charge is the "
                "mutable incidence sum and its mark law varies along the reachable sector."
            ),
        },
        {
            "candidate": "scalar projection ell(q) in F3",
            "source": "chosen covector on F3^2",
            "canonicality": "FAIL",
            "durability": "can be stored, but choice persists",
            "stationary_state": "unselected",
            "support_closure": "not reached",
            "verdict": "REJECT as canonical three-state bridge",
            "reason": (
                "Neither GL(2,3) nor SL(2,3) fixes a nonzero covector; every "
                "surjective scalar trit read selects extra frame data."
            ),
        },
        {
            "candidate": "named scalar birth-provenance trit",
            "source": "certified scalar peer-star refinement t=sum_i g_i",
            "canonicality": "PASS on certified scalar charts",
            "durability": "PASS on certified tower",
            "stationary_state": "Haar only before geometry conditioning",
            "support_closure": "FAIL on fixed peer tower",
            "verdict": "FINITE CONDITIONAL ONLY",
            "reason": (
                "It is chart-safe and locally refinable, but a nonconstant kernel "
                "assigns most probability to linked geometries with different fibers."
            ),
        },
        {
            "candidate": "full vector birth flux t=sum_i g_i in F3^2",
            "source": "full incidence birth star, stored as provenance",
            "canonicality": "PASS covariantly; equality kernel is invariant",
            "durability": "PASS if the birth read is archived",
            "stationary_state": "FAIL under current all-context evidence",
            "support_closure": "OPEN beyond finite junctions",
            "verdict": "BEST CURRENT CANDIDATE, NOT ADMISSIBLE YET",
            "reason": (
                "Every nonempty Haar star gives a uniform nine-state type without "
                "choosing a covector, but the empty star has only type zero and the "
                "actual chain mark law has nine context-dependent profiles. The "
                "iid full-support newborn state required by D41 is therefore not derived."
            ),
        },
        {
            "candidate": "common Hilbert qutrit retract",
            "source": "uniform cycle-fiber Hilbert comparison",
            "canonicality": "PASS only after counting/Hilbert linearization",
            "durability": "boundary-sector object, not event-local type",
            "stationary_state": "filling state unselected",
            "support_closure": "fixed support only",
            "verdict": "RETAIN AS BOUNDARY CARRIER, REJECT AS D41 TYPE",
            "reason": (
                "The finite-field retract is not natural on every filling; the "
                "Hilbert repair requires extra metric structure and remains a boundary read."
            ),
        },
        {
            "candidate": "fixed qutrit CP encoding of charge",
            "source": "previous chain-to-archive bridge",
            "canonicality": "public alphabets match only",
            "durability": "not reached",
            "stationary_state": "FAIL",
            "support_closure": "not reached",
            "verdict": "RULED OUT FOR THE TESTED INSTRUMENT",
            "reason": (
                "Nine charge states induce nine distinct mark laws and violate the "
                "proposed fixed-state/unitary-covariance bridge."
            ),
        },
        {
            "candidate": "full archive-dependent geometry kernel",
            "source": "uncompressed incidence/provenance state",
            "canonicality": "potentially PASS",
            "durability": "archive is durable",
            "stationary_state": "not a fixed finite D41 alphabet",
            "support_closure": "OPEN",
            "verdict": "OPEN ALTERNATIVE OUTSIDE PRESENT D41 THEOREM",
            "reason": (
                "Avoids a lossy type read but requires a new context-dependent "
                "normalization/DGC theorem rather than importing the D41 result."
            ),
        },
    ]


def premortem():
    return [
        ["1. Analytical test first", "CLEAN", "Group orbits, covectors and star fibers are enumerated exactly before any growth experiment."],
        ["2. Observable well-defined", "CLEAN", "The candidate is a covariant archived birth-star flux; only invariant kernels, not coordinate values, are treated as physical."],
        ["3. Smuggled assumptions", "CLEAN", "Storing the flux, choosing a state, and extending finite junctions are separately priced; none is promoted."],
        ["4. Physical vs artifact", "CLEAN", "All new results are finite-group and counting identities independent of simulation order or seed."],
        ["5. Effect size", "CLEAN", "No geometry effect is claimed for the nine-state candidate before a licensed law exists."],
        ["6. Simplest alternative", "CLEAN", "The scalar trit is tested against the boring explanation that it is merely a chosen covector; that explanation wins."],
        ["7. Falsifiability", "CLEAN", "Failure of stationary full support or all-branch closure blocks promotion; an all-causet closed functor would overturn the conditional verdict."],
    ]


def write_report(result):
    exact = result["exact_controls"]
    lines = [
        "# Incidence-to-endpoint-type bridge admissibility gate",
        "",
        "## Verdict",
        "",
        result["verdict"],
        "",
        "This is a classification outside the programme passport. No endpoint",
        "type, state or kernel is added to the model.",
        "",
        "## Exact new result",
        "",
        "The full birth-star flux",
        "",
        "```text",
        "t = sum_e g_e in F3^2",
        "```",
        "",
        "is covariant under both `GL(2,3)` and `SL(2,3)`, and an equality/difference",
        "kernel on its nine values is invariant. Both groups have only two orbits",
        "on a single flux vector: `{0}` and the eight nonzero vectors. Consequently",
        "there are only nine invariant scalar maps to `F3`, none surjective, and",
        "there is no nonzero invariant linear covector. Exhausting all `3^9`",
        "colorings gives no surjective three-state quotient even when the three",
        "colors are allowed to transform by an induced permutation action. A",
        "canonical three-state compression of one full incidence flux therefore",
        "does not exist without additional frame data.",
        "",
        "For `m>=1` Haar edge marks, every flux has exactly `9^(m-1)` preimages;",
        "the vector type is exactly uniform. At `m=0`, only `t=0` exists. Thus",
        "the attractive nine-state candidate has a canonical nonempty-star law",
        "but not the all-birth full-support state assumed by D41.",
        "",
        "| star edges m | distinct fiber counts | full support |",
        "|---:|---:|---:|",
    ]
    for edge_count, row in exact["star_flux_fibers"].items():
        lines.append(
            f"| {edge_count} | `{row['distinct_counts']}` | `{row['full_support']}` |"
        )
    lines.extend(
        [
            "",
            "## Candidate classification",
            "",
            "| candidate | canonicality | durability | newborn state | support | verdict |",
            "|---|---|---|---|---|---|",
        ]
    )
    for row in result["candidates"]:
        lines.append(
            f"| {row['candidate']} | {row['canonicality']} | {row['durability']} | "
            f"{row['stationary_state']} | {row['support_closure']} | **{row['verdict']}** |"
        )
    lines.extend(
        [
            "",
            "## Why the nine-state candidate is not promoted",
            "",
            "It clears more structural gates than the primitive three-state read:",
            "no covector is chosen, its equality kernel respects the full basis",
            "symmetry, and its nonempty Haar-star fibers are uniform. It still",
            "fails two load-bearing requirements of the existing D41 theorem:",
            "",
            "1. the empty precursor cannot generate a full-support flux state;",
            "2. the actual decorated chain kernel supplies nine distinct",
            f"   context-dependent mark profiles (TV diameter `{result['document_controls']['chain_mark_law']['TV_diameter']:.6f}`),",
            "   rather than one iid newborn state `mu`.",
            "",
            "In addition, the fixed peer tower is not closed under nonconstant",
            "backreaction, and the finite linked/peer repair still takes endpoint",
            "types as declared inputs. Using the nine-state flux today would",
            "therefore require a new state law and an all-geometry provenance",
            "functor. Those are precisely the missing physics, not technicalities.",
            "",
            "## Consequence",
            "",
            "The current three-state D41 geometry results cannot be attributed to",
            "incidence conservation. The most canonical incidence-derived candidate",
            "is instead nine-state and Haar only in restricted nonempty-star",
            "contexts. We should keep D41 as an abstract existence theorem and",
            "treat the nine-state birth flux as a priced bridge candidate—not tune",
            "its geometry until its state and support laws are derived.",
            "",
            "## Premortem",
            "",
            "| check | status | note |",
            "|---|---|---|",
        ]
    )
    for check, status, note in result["premortem"]:
        lines.append(f"| {check} | `{status}` | {note} |")
    lines.extend(
        [
            "",
            "## Reproduction",
            "",
            "```text",
            "python working/support_incidence_endpoint_type_bridge_admissibility_gate.py",
            "```",
        ]
    )
    (HERE / "support_incidence_endpoint_type_bridge_admissibility_gate_result.md").write_text(
        "\n".join(lines) + "\n", encoding="utf-8"
    )


def main():
    exact = exact_controls()
    documents = document_controls()
    if not exact["all_pass"] or not documents["all_pass"]:
        raise AssertionError({"exact": exact, "documents": documents})
    result = {
        "experiment": "incidence-derived endpoint-type bridge admissibility classification",
        "status": "internal classification outside programme passport",
        "exact_controls": exact,
        "document_controls": documents,
        "candidates": candidates(),
        "premortem": premortem(),
        "verdict": (
            "NO CURRENT CANDIDATE COMPLETES THE BRIDGE. A CANONICAL SURJECTIVE "
            "THREE-STATE READ OF ONE F3^2 FLUX IS SYMMETRY-OBSTRUCTED. THE FULL "
            "NINE-STATE BIRTH FLUX IS THE BEST CANDIDATE: LOCAL, COVARIANT AND "
            "UNIFORM ON NONEMPTY HAAR STARS; BUT ITS ALL-BIRTH STATIONARY STATE "
            "AND ALL-GEOMETRY SUPPORT CLOSURE ARE NOT DERIVED."
        ),
    }
    (HERE / "support_incidence_endpoint_type_bridge_admissibility_gate.json").write_text(
        json.dumps(result, indent=2), encoding="utf-8"
    )
    write_report(result)
    print("=== incidence endpoint-type bridge admissibility ===")
    print(result["verdict"])
    print(json.dumps(exact["checks"], indent=2))
    print(json.dumps(documents["checks"], indent=2))


if __name__ == "__main__":
    main()
