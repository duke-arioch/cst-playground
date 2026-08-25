"""Can the old public Z3^2 interface label be derived as K2,2 holonomy?

The previous decorated-diamond kernel is indexed by a public archive label g.
The new character-twisted propagator is indexed by a Wilson exponent h on a
K2,2 Hasse cycle.  Their O6 Fourier functions agree if one identifies g=h.
This gate tests whether that identification follows from the existing
unsigned-incidence conservation law, rather than from a new restriction on
hidden edge lifts.
"""

from __future__ import annotations

import itertools
import json
from pathlib import Path

import numpy as np


HERE = Path(__file__).resolve().parent
MOD = 3
TOL = 1.0e-12
GROUP = tuple(itertools.product(range(MOD), repeat=2))
ZERO = (0, 0)
K22_EDGES = ((0, 2), (0, 3), (1, 2), (1, 3))
O6 = ((0, 1), (0, 2), (1, 0), (1, 1), (2, 0), (2, 2))
OMEGA = np.exp(2j * np.pi / MOD)


def add(left: tuple[int, int], right: tuple[int, int]) -> tuple[int, int]:
    return tuple((a + b) % MOD for a, b in zip(left, right))


def neg(value: tuple[int, int]) -> tuple[int, int]:
    return tuple((-entry) % MOD for entry in value)


def sub(left: tuple[int, int], right: tuple[int, int]) -> tuple[int, int]:
    return add(left, neg(right))


def group_sum(values) -> tuple[int, int]:
    total = ZERO
    for value in values:
        total = add(total, value)
    return total


def dot(left: tuple[int, int], right: tuple[int, int]) -> int:
    return sum(a * b for a, b in zip(left, right)) % MOD


def character(label: tuple[int, int], value: tuple[int, int]) -> complex:
    return OMEGA ** dot(label, value)


def o6_kernel(value: tuple[int, int]) -> complex:
    return sum(character(label, value) for label in O6) / len(O6)


def unsigned_charges(edge_values: tuple[tuple[int, int], ...]):
    charges = [ZERO for _ in range(4)]
    for (source, target), value in zip(K22_EDGES, edge_values):
        charges[source] = add(charges[source], value)
        charges[target] = add(charges[target], value)
    return tuple(charges)


def public_archive_label(edge_values: tuple[tuple[int, int], ...]):
    """The certified old ledger: archive label = -sum vertex charges = sum edges."""
    return group_sum(edge_values)


def wilson_exponent(edge_values: tuple[tuple[int, int], ...]):
    a, b, c, d = edge_values
    return add(sub(a, c), sub(d, b))


def cycle_shift(flow: tuple[int, int]):
    return (flow, neg(flow), neg(flow), flow)


def shift_edges(edge_values, delta):
    return tuple(add(left, right) for left, right in zip(edge_values, delta))


def cycle_rank(vertices: int, edges: int, components: int = 1) -> int:
    return edges - vertices + components


def invertible_matrices():
    result = []
    for entries in itertools.product(range(MOD), repeat=4):
        matrix = np.asarray(entries, dtype=int).reshape(2, 2)
        determinant = int(round(np.linalg.det(matrix))) % MOD
        if determinant != 0:
            result.append(matrix)
    return tuple(result)


def apply_matrix(matrix: np.ndarray, value: tuple[int, int]):
    vector = matrix @ np.asarray(value, dtype=int)
    return tuple(int(entry % MOD) for entry in vector)


def main() -> None:
    # The old kernel is abstractly indexed by two linear extensions and does
    # not define an edge lift.  The project's explicit minimal CST realization
    # of those two incomparable births is a V, hence has no Hasse cycle.
    old_v_cycle_rank = cycle_rank(vertices=3, edges=2)
    k22_cycle_rank = cycle_rank(vertices=4, edges=4)

    by_charges: dict[tuple, list[tuple[int, int]]] = {}
    by_public: dict[tuple[int, int], list[tuple[int, int]]] = {}
    pair_counts = {(g, h): 0 for g in GROUP for h in GROUP}
    assignments = []
    maximum_ledger_residual = 0

    for edge_values in itertools.product(GROUP, repeat=4):
        charges = unsigned_charges(edge_values)
        public = public_archive_label(edge_values)
        holonomy = wilson_exponent(edge_values)
        certified_from_charges = neg(group_sum(charges))
        maximum_ledger_residual = max(
            maximum_ledger_residual,
            int(public != certified_from_charges),
        )
        by_charges.setdefault(charges, []).append(holonomy)
        by_public.setdefault(public, []).append(holonomy)
        pair_counts[(public, holonomy)] += 1
        assignments.append((edge_values, charges, public, holonomy))

    charge_fibre_sizes = sorted({len(values) for values in by_charges.values()})
    charge_holonomy_counts = sorted({len(set(values)) for values in by_charges.values()})
    public_fibre_sizes = sorted({len(values) for values in by_public.values()})
    public_holonomy_counts = sorted({len(set(values)) for values in by_public.values()})
    pair_multiplicities = sorted(set(pair_counts.values()))

    # Direct contradiction to h=f(q): the zero lift and every nonzero cycle
    # shift have identical full vertex charges and public label, but distinct h.
    zero_edges = (ZERO,) * 4
    witness_rows = []
    for flow in GROUP:
        shifted = shift_edges(zero_edges, cycle_shift(flow))
        witness_rows.append({
            "flow": list(flow),
            "charges": [list(value) for value in unsigned_charges(shifted)],
            "public_label": list(public_archive_label(shifted)),
            "wilson_exponent": list(wilson_exponent(shifted)),
        })

    gl2 = invertible_matrices()
    automorphism_selection_counts = []
    automorphism_o6_mismatches = []
    for matrix in gl2:
        selected = 0
        mismatch = 0
        for _edges, _charges, public, holonomy in assignments:
            mapped_holonomy = apply_matrix(matrix, holonomy)
            selected += int(mapped_holonomy == public)
            mismatch += int(
                abs(o6_kernel(public) - o6_kernel(mapped_holonomy)) > TOL
            )
        automorphism_selection_counts.append(selected)
        automorphism_o6_mismatches.append(mismatch)

    direct_o6_mismatches = sum(
        count for (public, holonomy), count in pair_counts.items()
        if abs(o6_kernel(public) - o6_kernel(holonomy)) > TOL
    )
    direct_o6_maximum_difference = max(
        abs(o6_kernel(public) - o6_kernel(holonomy))
        for public in GROUP for holonomy in GROUP
    )

    # If h=A g is imposed, every charge sector retains one of its nine hidden
    # lifts.  Every nonzero cycle shift preserves q and g but changes h, so the
    # selected family is not closed under the existing incidence-kernel lifts.
    nonzero_cycle_closure_counts = []
    identity = np.eye(2, dtype=int)
    selected_identity = [
        row for row in assignments if row[3] == row[2]
    ]
    for edge_values, _charges, public, holonomy in selected_identity:
        closed = 0
        for flow in GROUP[1:]:
            shifted = shift_edges(edge_values, cycle_shift(flow))
            closed += int(wilson_exponent(shifted) == public)
        nonzero_cycle_closure_counts.append(closed)

    result = {
        "experiment": "public-interface / Wilson-ledger intertwiner gate",
        "old_two_order_kernel": {
            "edge_lift_or_wilson_loop_defined_in_kernel": False,
            "explicit_minimal_CST_realization": "V: one parent and two incomparable children",
            "vertices": 3,
            "hasse_edges": 2,
            "cycle_rank": old_v_cycle_rank,
            "supports_nontrivial_wilson_loop": old_v_cycle_rank > 0,
            "AB_BA_change_event_order_not_edge_assignment": True,
        },
        "K2,2_enlargement": {
            "vertices": 4,
            "hasse_edges": 4,
            "cycle_rank": k22_cycle_rank,
            "edge_assignments": len(assignments),
            "reachable_full_charge_sectors": len(by_charges),
            "charge_fibre_sizes": charge_fibre_sizes,
            "distinct_holonomies_per_full_charge_sector": charge_holonomy_counts,
            "public_label_sectors": len(by_public),
            "public_fibre_sizes": public_fibre_sizes,
            "distinct_holonomies_per_public_label": public_holonomy_counts,
            "multiplicity_of_each_public_holonomy_pair": pair_multiplicities,
            "certified_identity": "public g=-sum(vertex charges)=sum(edge decorations)",
            "maximum_certified_ledger_mismatch": maximum_ledger_residual,
        },
        "same_interface_counterexample": {
            "description": (
                "all nine cycle shifts of the zero lift have the same full "
                "vertex charges and public label g=0, while h runs over Z3^2"
            ),
            "rows": witness_rows,
        },
        "covariant_map_classification": {
            "GL_2_3_automorphisms_tested": len(gl2),
            "selected_assignments_if_public_equals_A_holonomy": sorted(
                set(automorphism_selection_counts)
            ),
            "selected_fraction": automorphism_selection_counts[0] / len(assignments),
            "interpretation": (
                "every automorphism condition chooses exactly one of nine "
                "hidden lifts in each conserved charge sector"
            ),
        },
        "O6_comparison": {
            "direct_matching_assignments": len(assignments) - direct_o6_mismatches,
            "direct_mismatching_assignments": direct_o6_mismatches,
            "direct_match_fraction": (
                (len(assignments) - direct_o6_mismatches) / len(assignments)
            ),
            "maximum_kernel_value_difference": float(direct_o6_maximum_difference),
            "mismatches_after_any_GL_2_3_automorphism": sorted(
                set(automorphism_o6_mismatches)
            ),
            "interpretation": (
                "the equal Fourier formula does not identify its arguments; "
                "public g and Wilson h are statistically independent ledgers"
            ),
        },
        "incidence_lift_closure": {
            "selected_identity_lifts": len(selected_identity),
            "nonzero_cycle_shifts_per_selected_lift": len(GROUP) - 1,
            "closed_nonzero_shifts_per_lift": sorted(
                set(nonzero_cycle_closure_counts)
            ),
            "interpretation": (
                "h=g is not selected by incidence conservation or the present "
                "positive-support growth law; it removes eight of nine "
                "reachable hidden lifts per public state"
            ),
        },
        "decision": {
            "old_two_order_kernel_supplies_cycle_holonomy": False,
            "wilson_exponent_is_function_of_full_vertex_charges": False,
            "wilson_exponent_is_function_of_public_archive_label": False,
            "any_covariant_automorphism_repairs_identification": False,
            "O6_functional_match_is_a_derived_physical_intertwiner": False,
            "imposing_h_equals_Ag_requires_new_dynamics_or_postselection": True,
            "downstream_sewing_gate_authorized_by_premortem": False,
            "character_twisted_propagator_itself_invalidated": False,
            "old_O6_decoherence_kernel_itself_invalidated": False,
        },
        "premortem": {
            "analytical_test_first": "CLEAN: graph homology and all 3^8 K2,2 edge assignments decide the premise",
            "observable_well_defined": "FLAG: public g is a retained physical mark, while Wilson h is a cycle observable with different transformation and support properties",
            "smuggled_assumption": "FLAG: identifying g with h selects one of nine hidden lifts and is not implied by conservation",
            "algorithm_artifact": "CLEAN: exact finite enumeration; no optimization, sampling, or birth-order convention",
            "effect_size": "CLEAN: the obstruction is exact and eight of nine lifts are excluded by the proposed equality",
            "simplest_alternative": "FLAG: the O6 match follows from evaluating the same character mixture on two independent copies of Z3^2",
            "falsifiability": "CLEAN: a unique h in every charge/public fibre would have passed the gate",
            "action": "STOP before future-extension sewing; the proposed ledger identification failed analytically",
        },
    }

    output = HERE / "wilson_public_ledger_intertwiner_gate.json"
    output.write_text(json.dumps(result, indent=2), encoding="utf-8")

    print("Public-interface / Wilson-ledger intertwiner gate")
    print("old V cycle rank                         :", old_v_cycle_rank)
    print("K2,2 charge sectors / edge lifts        :", len(by_charges), "/", len(assignments))
    print("hidden holonomies per full charge sector:", charge_holonomy_counts)
    print("multiplicity per (public g, Wilson h)    :", pair_multiplicities)
    print("GL(2,3) automorphisms tested            :", len(gl2))
    print("lifts retained by h=A g                 :", sorted(set(automorphism_selection_counts)))
    print("O6 mismatching assignments              :", direct_o6_mismatches, "/", len(assignments))
    print("nonzero cycle shifts preserving h=g     :", sorted(set(nonzero_cycle_closure_counts)))
    print("derived physical ledger intertwiner     : FAIL")
    print("twisted propagator / old O6 kernel       : NOT INVALIDATED")
    print("saved", output)


if __name__ == "__main__":
    main()
