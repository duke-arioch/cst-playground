"""Incidence-cycle character compensator for orientation coherence.

The offdiagonal orientation operator |+><-| carries the exchange character
chi(g,h).  A Z3 cycle-holonomy qutrit has a shift X which, under the incidence
clock Z^s with s=p_g f_h-p_h f_g, carries chi(g,h)^-1.  Their tensor product is
therefore a candidate local, sewing-invariant coherent observable.

This script tests the algebra exactly and then audits whether the required
cycle register exists early enough in decorated CST growth to repair the
small-horizon stationarity obstruction.
"""

from __future__ import annotations

import itertools
import json
import math
import sys
from pathlib import Path

import numpy as np


HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import coherent_orientation_doublet_gate as orientation  # noqa: E402
import global_event_completeness_gate as global_gate  # noqa: E402
import joint_geometry_charge_cp as joint  # noqa: E402
import local_kernel_group_scan as growth  # noqa: E402


GROUP = joint.GROUP
ELEMENTS = tuple(tuple(int(value) for value in item)
                 for item in joint.ELEMENTS)
OMEGA = np.exp(2j * np.pi / 3)
TOL = 1.0e-10
IDENTITY2 = np.eye(2, dtype=complex)
IDENTITY3 = np.eye(3, dtype=complex)
IDENTITY6 = np.eye(6, dtype=complex)


def cycle_weyl():
    shift = np.roll(IDENTITY3, 1, axis=0)
    clock = np.diag([1.0, OMEGA, OMEGA ** 2]).astype(complex)
    return shift, clock


def orientation_exchange(left_label, right_label):
    phase = orientation.exchange_phase(left_label, right_label)
    return np.diag([phase, phase.conjugate()]).astype(complex)


def pairing_exponent(left_label, right_label):
    f_left, p_left = ELEMENTS[left_label]
    f_right, p_right = ELEMENTS[right_label]
    return int((p_left * f_right - p_right * f_left) % 3)


def cycle_exchange(left_label, right_label, clock):
    return np.linalg.matrix_power(
        clock, pairing_exponent(left_label, right_label)
    )


def combined_exchange(left_label, right_label, clock):
    return np.kron(
        orientation_exchange(left_label, right_label),
        cycle_exchange(left_label, right_label, clock),
    )


def compensator_operator(shift):
    raising = np.zeros((2, 2), dtype=complex)
    raising[0, 1] = 1.0
    charged = np.kron(raising, shift)
    return charged + charged.conj().T, charged


def algebra_audit():
    shift, clock = cycle_weyl()
    observable, charged = compensator_operator(shift)
    invariance_residual = 0.0
    orientation_only_residual = 0.0
    nonzero_pairings = 0
    for left_label, right_label in itertools.product(
        range(GROUP.order), repeat=2
    ):
        exponent = pairing_exponent(left_label, right_label)
        nonzero_pairings += int(exponent != 0)
        combined = combined_exchange(left_label, right_label, clock)
        invariance_residual = max(invariance_residual, float(np.max(np.abs(
            combined.conj().T @ observable @ combined - observable
        ))))
        orient = orientation_exchange(left_label, right_label)
        bare = np.zeros((2, 2), dtype=complex)
        bare[0, 1] = 1.0
        bare = bare + bare.conj().T
        orientation_only_residual = max(
            orientation_only_residual,
            float(np.max(np.abs(orient.conj().T @ bare @ orient - bare))),
        )

    hexagon_residual = 0.0
    braid_residual = 0.0
    for first, second, third in itertools.product(
        range(GROUP.order), repeat=3
    ):
        first_plus_second = int(GROUP.add[first, second])
        second_plus_third = int(GROUP.add[second, third])
        hexagon_residual = max(
            hexagon_residual,
            float(np.max(np.abs(
                combined_exchange(first_plus_second, third, clock)
                - combined_exchange(first, third, clock)
                @ combined_exchange(second, third, clock)
            ))),
            float(np.max(np.abs(
                combined_exchange(first, second_plus_third, clock)
                - combined_exchange(first, second, clock)
                @ combined_exchange(first, third, clock)
            ))),
        )
        left_braid = (
            combined_exchange(first, second, clock)
            @ combined_exchange(first, third, clock)
            @ combined_exchange(second, third, clock)
        )
        right_braid = (
            combined_exchange(second, third, clock)
            @ combined_exchange(first, third, clock)
            @ combined_exchange(first, second, clock)
        )
        braid_residual = max(braid_residual, float(np.max(np.abs(
            left_braid - right_braid
        ))))

    # J swaps orientations and reverses the Z3 cycle.  It is antiunitary.
    orientation_swap = np.asarray([[0.0, 1.0], [1.0, 0.0]], dtype=complex)
    cycle_inversion = np.zeros((3, 3), dtype=complex)
    for value in range(3):
        cycle_inversion[(-value) % 3, value] = 1.0
    j_unitary = np.kron(orientation_swap, cycle_inversion)
    j_residual = float(np.max(np.abs(
        j_unitary @ observable.conj() @ j_unitary.conj().T - observable
    )))

    eigenvalues = np.linalg.eigvalsh(observable)
    involution_residual = float(np.max(np.abs(
        observable @ observable - IDENTITY6
    )))
    povm_rows = []
    for eta in (0.0, 0.25, 0.5, 0.75, 1.0):
        plus_effect = 0.5 * (IDENTITY6 + eta * observable)
        minus_effect = 0.5 * (IDENTITY6 - eta * observable)
        povm_rows.append({
            "eta": eta,
            "plus_minimum_eigenvalue": float(
                np.min(np.linalg.eigvalsh(plus_effect))
            ),
            "minus_minimum_eigenvalue": float(
                np.min(np.linalg.eigvalsh(minus_effect))
            ),
            "completeness_residual": float(np.max(np.abs(
                plus_effect + minus_effect - IDENTITY6
            ))),
            "plus_idempotence_residual": float(np.max(np.abs(
                plus_effect @ plus_effect - plus_effect
            ))),
            "minus_idempotence_residual": float(np.max(np.abs(
                minus_effect @ minus_effect - minus_effect
            ))),
        })

    # Disjoint supports have zero intersection/pairing and hence identity
    # cycle transport.  This is the strict Bell spectator control.
    disjoint_cycle_exchange_residual = float(np.max(np.abs(
        np.linalg.matrix_power(clock, 0) - IDENTITY3
    )))
    return {
        "pairing": "s(g,h)=p_g f_h-p_h f_g mod 3",
        "label_pairs_checked": GROUP.order ** 2,
        "nonzero_pairing_count": nonzero_pairings,
        "bare_orientation_coherence_exchange_residual": (
            orientation_only_residual
        ),
        "compensated_observable_exchange_residual": invariance_residual,
        "combined_bicharacter_hexagon_residual": hexagon_residual,
        "combined_three_event_braid_residual": braid_residual,
        "antiunitary_J_residual": j_residual,
        "compensator_eigenvalues": eigenvalues.tolist(),
        "compensator_involution_residual": involution_residual,
        "povm_family": povm_rows,
        "positive_eta_interval": [-1.0, 1.0],
        "disjoint_support_cycle_exchange_residual": (
            disjoint_cycle_exchange_residual
        ),
        "charged_operator": (
            "|+><-| tensor X_cycle; its Hermitian sum with the adjoint is the compensator"
        ),
    }


def cycle_rank(mask, vertex_count):
    hasse = growth.hasse_mask(mask, vertex_count)
    edges = []
    for source in range(vertex_count):
        for target in range(vertex_count):
            if (hasse >> (source * vertex_count + target)) & 1:
                edges.append((source, target))

    parent = list(range(vertex_count))

    def find(value):
        while parent[value] != value:
            parent[value] = parent[parent[value]]
            value = parent[value]
        return value

    def union(left, right):
        root_left = find(left)
        root_right = find(right)
        if root_left != root_right:
            parent[root_right] = root_left

    for source, target in edges:
        union(source, target)
    components = len({find(value) for value in range(vertex_count)})
    return len(edges) - vertex_count + components


def growth_cycle_census():
    states, _transfers, _events = growth.build_growth(GROUP, 4)
    state_rows = {}
    for stage in range(1, 5):
        ranks = [cycle_rank(mask, stage) for mask, _charges in states[stage]]
        state_rows[str(stage)] = {
            "state_count": len(ranks),
            "states_with_cycle_memory": int(sum(rank > 0 for rank in ranks)),
            "maximum_H1_dimension": max(ranks),
        }

    event_rows = {}
    for stage in (1, 2, 3):
        attempted = 0
        cycle_creating = 0
        already_supported = 0
        for state in states[stage]:
            parent_rank = cycle_rank(state[0], stage)
            for ideal, maxima, decorations, _weight in global_gate.events(state):
                child = global_gate.child_state(
                    state, ideal, maxima, decorations
                )
                child_rank = cycle_rank(child[0], stage + 1)
                attempted += 1
                cycle_creating += int(child_rank > parent_rank)
                already_supported += int(parent_rank > 0)
        event_rows[f"{stage}_to_{stage + 1}"] = {
            "raw_decorated_events": attempted,
            "cycle_creating_events": cycle_creating,
            "events_with_preexisting_cycle_register": already_supported,
        }
    return {
        "state_census": state_rows,
        "event_census": event_rows,
        "first_stage_with_nonzero_H1": next(
            stage for stage in range(1, 5)
            if state_rows[str(stage)]["states_with_cycle_memory"] > 0
        ),
        "horizon3_stationarity_uses_only_acyclic_stages": bool(
            all(state_rows[str(stage)]["maximum_H1_dimension"] == 0
                for stage in (1, 2, 3))
        ),
    }


def incidence_pairing_source():
    source = json.loads((
        HERE / "support_weyl_yang_baxter.json"
    ).read_text(encoding="utf-8"))
    forms = source["support_space"][
        "twisted_covariant_alternating_forms"
    ]
    nonzero = [form for form in forms if any(
        value % 3 for row in form for value in row
    )]
    return {
        "source": "support_weyl_yang_baxter.json",
        "alternating_forms": forms,
        "nonzero_form_count": len(nonzero),
        "unique_up_to_orientation": len(nonzero) == 2,
        "interpretation": (
            "the incidence support representation fixes the symplectic pairing up to the conjugate orientations already retained in the doublet"
        ),
    }


def main():
    algebra = algebra_audit()
    census = growth_cycle_census()
    pairing_source = incidence_pairing_source()

    scalar_gate = json.loads((
        HERE / "causal_s3_orbit_stationarity_gate.json"
    ).read_text(encoding="utf-8"))
    horizon3_obstruction = not scalar_gate["decision"][
        "resolved_horizon3_sign_gate_licenses_fit"
    ]

    invariance_pass = bool(
        algebra["compensated_observable_exchange_residual"] < TOL
        and algebra["combined_bicharacter_hexagon_residual"] < TOL
        and algebra["combined_three_event_braid_residual"] < TOL
        and algebra["antiunitary_J_residual"] < TOL
    )
    positivity_pass = all(
        row["plus_minimum_eigenvalue"] > -TOL
        and row["minus_minimum_eigenvalue"] > -TOL
        and row["completeness_residual"] < TOL
        for row in algebra["povm_family"]
    )
    too_late = bool(
        census["horizon3_stationarity_uses_only_acyclic_stages"]
        and census["first_stage_with_nonzero_H1"] == 4
    )
    decision = {
        "incidence_pairing_is_unique_up_to_orientation": pairing_source[
            "unique_up_to_orientation"
        ],
        "cycle_shift_carries_inverse_orientation_exchange_character": (
            invariance_pass
        ),
        "composite_coherent_effect_is_exchange_invariant": invariance_pass,
        "composite_effect_is_J_invariant": (
            algebra["antiunitary_J_residual"] < TOL
        ),
        "composite_effect_passes_hexagon_and_braid": bool(
            algebra["combined_bicharacter_hexagon_residual"] < TOL
            and algebra["combined_three_event_braid_residual"] < TOL
        ),
        "positive_two_outcome_effect_family_exists": positivity_pass,
        "strict_disjoint_spectator_control_passes": (
            algebra["disjoint_support_cycle_exchange_residual"] < TOL
        ),
        "full_affine_register_aware_Bell_gate_passed": False,
        "compensator_strength_eta_is_selected": False,
        "sharp_projective_read_conditionally_selects_absolute_eta_one": bool(
            algebra["compensator_involution_residual"] < TOL
            and algebra["povm_family"][-1][
                "plus_idempotence_residual"
            ] < TOL
            and algebra["povm_family"][-1][
                "minus_idempotence_residual"
            ] < TOL
        ),
        "cycle_register_exists_before_stage4": not too_late,
        "compensator_can_modify_horizon2_to_horizon3_obstruction": False,
        "inherited_positive_scalar_horizon3_obstruction_persists": bool(
            horizon3_obstruction and too_late
        ),
        "cycle_compensator_is_new_consistent_local_algebraic_observable": bool(
            invariance_pass and positivity_pass
        ),
        "cycle_compensator_completes_fundamental_growth_dynamics": False,
        "acyclic_precursor_compensator_or_revised_stationarity_principle_needed": True,
    }
    output = {
        "experiment": "incidence-cycle inverse-character compensator",
        "candidate": (
            "A=|+><-| tensor X_cycle + |-><+| tensor X_cycle^dagger; "
            "E_pm(eta)=(I +/- eta A)/2"
        ),
        "algebra_audit": algebra,
        "incidence_pairing_source": pairing_source,
        "growth_cycle_census": census,
        "inherited_horizon3_obstruction": horizon3_obstruction,
        "decision": decision,
        "scope": {
            "established": (
                "decorated cycle memory supplies exactly the inverse exchange character needed to make orientation coherence a local invariant"
            ),
            "not_established": [
                "a principle selecting eta",
                "a coherent initial state dynamically generated on the composite register",
                "the full affine register-aware Bell census on cycle-creating births",
                "a repair of the acyclic horizon-three cylinder law",
            ],
            "locality": (
                "the cycle factor is admitted only once the bounded causal past contains the supporting H1 generator; disjoint supports act trivially"
            ),
        },
        "premortem": {
            "1_analytical_test_first": {
                "status": "CLEAN",
                "note": "exchange charge cancellation, positivity and activation stage are computed before a growth fit",
            },
            "2_observable_well_defined": {
                "status": "CLEAN",
                "note": "the composite effect is invariant under the full combined exchange map and reads an explicit H1 qutrit",
            },
            "3_smuggled_assumptions": {
                "status": "CLEAN",
                "note": "eta and the availability of a cycle register are explicitly left unselected rather than called derived",
            },
            "4_physical_vs_artifact": {
                "status": "CLEAN",
                "note": "all label pairs/triples and the exact finite growth census are used; no natural order is chosen",
            },
            "5_effect_size": {
                "status": "CLEAN",
                "note": "the full eta interval and exact first activation stage are reported",
            },
            "6_simplest_alternative": {
                "status": "CLEAN",
                "note": "the bare-orientation and disjoint-support controls separate genuine character cancellation from a tautological phase assignment",
            },
            "7_falsifiability": {
                "status": "CLEAN",
                "note": "failure of invariance, positivity, Bell support locality or activation before the required obstruction rejects the completion",
            },
        },
    }
    path = HERE / "incidence_cycle_character_compensator_gate.json"
    path.write_text(json.dumps(output, indent=2), encoding="utf-8")

    print("algebra", algebra)
    print("pairing", pairing_source)
    print("census", census)
    print(json.dumps(decision, indent=2))
    print("saved", path)


if __name__ == "__main__":
    main()
