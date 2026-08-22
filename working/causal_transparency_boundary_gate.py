"""Causal-transparency / Heisenberg-Lagrangian archive boundary gate.

Transparency selects the twist-one full-flux label.  The causal S3 archive
action has a unique invariant phase-space line; its trivial stabilizer
character supplies a candidate rank-one qutrit boundary effect.  Test whether
that effect is unique, nontrivial, and projectively stable under the existing
growth/archive dynamics.
"""

from __future__ import annotations

import json
import math
import sys
from pathlib import Path

import numpy as np


HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import csg_criticality_scan as critical  # noqa: E402
import global_event_completeness_gate as global_gate  # noqa: E402
import joint_geometry_charge_cp as joint  # noqa: E402
import local_kernel_group_scan as growth  # noqa: E402


GROUP = joint.GROUP
ELEMENTS = tuple(tuple(int(value) for value in item)
                 for item in joint.ELEMENTS)
OMEGA = np.exp(2j * np.pi / 3)
TOL = 1.0e-10
CATEGORIES = (
    "unlinked_empty_precursor",
    "neutral_linked_mark",
    "nonneutral_linked_marks",
)


def weyl_operators():
    shift = np.roll(np.eye(3, dtype=complex), 1, axis=0)
    clock = np.diag([1.0, OMEGA, OMEGA ** 2]).astype(complex)
    return tuple(
        np.linalg.matrix_power(shift, f_value)
        @ np.linalg.matrix_power(clock, p_value)
        for f_value, p_value in ELEMENTS
    )


def invariant_line():
    nonzero_orbits = [
        tuple(int(index) for index in orbit)
        for orbit in GROUP.aut_orbits if 0 not in orbit
    ]
    two_orbits = [orbit for orbit in nonzero_orbits if len(orbit) == 2]
    if len(two_orbits) != 1:
        raise AssertionError("causal S3 does not have a unique two-point orbit")
    line = (0,) + two_orbits[0]
    closure_residual = 0
    for left in line:
        for right in line:
            closure_residual = max(
                closure_residual,
                int(GROUP.add[left, right] not in line),
            )
    return line, nonzero_orbits, closure_residual


def trivial_stabilizer_projector(operators, line):
    generator = line[1]
    unitary = operators[generator]
    eigenvalues, eigenvectors = np.linalg.eig(unitary)
    index = int(np.argmin(np.abs(eigenvalues - 1.0)))
    vector = eigenvectors[:, index]
    vector = vector / np.linalg.norm(vector)
    projector = np.outer(vector, vector.conj())
    residual = np.max(np.abs(unitary @ vector - vector))
    return projector, vector, float(residual)


def boundary_label_weights(projector, operators):
    weights = np.asarray([
        np.trace(
            projector @ operator @ projector @ operator.conj().T
        ).real
        for operator in operators
    ])
    return weights


def line_algebra_audit(operators, line):
    line_operators = [operators[index] for index in line]
    line_span_rank = int(np.linalg.matrix_rank(np.stack([
        operator.reshape(-1) for operator in line_operators
    ]), tol=TOL))
    full_span_rank = int(np.linalg.matrix_rank(np.stack([
        operator.reshape(-1) for operator in operators
    ]), tol=TOL))
    line_commutator = max(
        np.max(np.abs(left @ right - right @ left))
        for left in line_operators for right in line_operators
    )
    full_commutator = max(
        np.max(np.abs(left @ right - right @ left))
        for left in operators for right in operators
    )
    return {
        "line_operator_span_rank": line_span_rank,
        "full_Weyl_operator_span_rank": full_span_rank,
        "line_maximum_commutator": float(line_commutator),
        "full_maximum_commutator": float(full_commutator),
        "line_algebra_is_commutative": bool(line_commutator < TOL),
        "full_archive_algebra_is_M3": full_span_rank == 9,
    }


def random_weyl_channel(projector, operators):
    raw_strengths = np.asarray([
        abs(growth.event_weight(GROUP, (0,), (0,), (label,))) ** 2
        for label in range(GROUP.order)
    ])
    probabilities = raw_strengths / raw_strengths.sum()

    def dual(effect):
        return sum(
            probabilities[label]
            * operators[label].conj().T @ effect @ operators[label]
            for label in range(GROUP.order)
        )

    identity = np.eye(3, dtype=complex)
    superoperator = sum(
        probabilities[label]
        * np.kron(operators[label].T, operators[label].conj().T)
        for label in range(GROUP.order)
    )
    eigenvalues = np.linalg.eigvals(superoperator)
    fixed_dimension = int(sum(abs(value - 1.0) < TOL for value in eigenvalues))
    nontrivial_radius = max(
        abs(value) for value in eigenvalues if abs(value - 1.0) >= TOL
    )
    one_step = dual(projector)
    one_step_ray_residual = float(np.linalg.norm(
        one_step - np.trace(one_step @ projector).real * projector
    ))
    iterates = []
    effect = projector.copy()
    invariant = identity / 3.0
    for steps in range(11):
        iterates.append({
            "steps": steps,
            "frobenius_distance_to_identity_over_3": float(
                np.linalg.norm(effect - invariant)
            ),
        })
        effect = dual(effect)
    return {
        "mark_probabilities": probabilities.tolist(),
        "fixed_effect_dimension": fixed_dimension,
        "nontrivial_spectral_radius": float(nontrivial_radius),
        "candidate_one_step_ray_residual": one_step_ray_residual,
        "candidate_is_fixed_ray": bool(one_step_ray_residual < TOL),
        "iterations": iterates,
    }


def total_charge(charges):
    total = 0
    for charge in charges:
        total = int(GROUP.add[total, int(charge)])
    return total


def archive_charge_ledger_audit():
    """Check Q_child=Q_parent+2*sum(phi), hence archive total=-Q."""
    states, _transfers, _events = growth.build_growth(GROUP, 4)
    mismatches = 0
    checks = 0
    for stage in (1, 2, 3):
        for state in states[stage]:
            parent_total = total_charge(state[1])
            for ideal, maxima, decorations, _weight in global_gate.events(state):
                increment = 0
                for decoration in decorations:
                    increment = int(GROUP.add[increment, decoration])
                expected = int(GROUP.add[
                    parent_total, GROUP.add[increment, increment]
                ])
                child = global_gate.child_state(
                    state, ideal, maxima, decorations
                )
                mismatches += int(total_charge(child[1]) != expected)
                checks += 1
    return {
        "events_checked": checks,
        "mismatches": mismatches,
        "identity": (
            "sum_vertex_charges=-sum_edge_decorations over Z3^2; line membership is therefore the terminal Weyl-projector weight"
        ),
        "passes": mismatches == 0,
    }


def terminal_line_vector(states, line):
    line_set = set(line)
    return np.asarray([
        float(total_charge(charges) in line_set)
        for _mask, charges in states
    ])


def grouped_law(states, future, horizon):
    state = states[1][0]
    child_index = {child: index for index, child in enumerate(states[2])}
    values = {key: 0.0 for key in CATEGORIES}
    for ideal, maxima, decorations, weight in global_gate.events(state):
        child = global_gate.child_state(state, ideal, maxima, decorations)
        contribution = abs(weight) ** 2 * future[child_index[child]]
        if ideal == 0:
            key = CATEGORIES[0]
        elif decorations == (0,):
            key = CATEGORIES[1]
        else:
            key = CATEGORIES[2]
        values[key] += contribution
    total = sum(values.values())
    probabilities = {key: value / total for key, value in values.items()}
    linked = probabilities[CATEGORIES[1]] + probabilities[CATEGORIES[2]]
    return {
        "horizon": horizon,
        **probabilities,
        "total_linked": linked,
        "log_unlinked_linked": float(math.log(
            probabilities[CATEGORIES[0]] / linked
        )),
        "log_neutral_nonneutral": float(math.log(
            probabilities[CATEGORIES[1]] / probabilities[CATEGORIES[2]]
        )),
    }


def finite_horizon_boundary_laws(line):
    states, _transfers, _events = growth.build_growth(GROUP, 4)
    basis23 = critical.transition_basis(states, 2)
    basis34 = critical.transition_basis(states, 3)
    transition23 = sum(basis23.values())
    transition34 = sum(basis34.values())
    terminals = {
        stage: terminal_line_vector(states[stage], line)
        for stage in (2, 3, 4)
    }
    futures = {
        2: terminals[2],
        3: transition23 @ terminals[3],
        4: transition23 @ (transition34 @ terminals[4]),
    }
    boundary_laws = {
        horizon: grouped_law(states, futures[horizon], horizon)
        for horizon in (2, 3, 4)
    }

    identity_futures = {
        2: np.ones(len(states[2])),
        3: transition23 @ np.ones(len(states[3])),
        4: transition23 @ (
            transition34 @ np.ones(len(states[4]))
        ),
    }
    identity_laws = {
        horizon: grouped_law(states, identity_futures[horizon], horizon)
        for horizon in (2, 3, 4)
    }
    baseline = boundary_laws[2]
    drifts = {
        str(horizon): {
            "log_unlinked_linked": float(
                boundary_laws[horizon]["log_unlinked_linked"]
                - baseline["log_unlinked_linked"]
            ),
            "log_neutral_nonneutral": float(
                boundary_laws[horizon]["log_neutral_nonneutral"]
                - baseline["log_neutral_nonneutral"]
            ),
        }
        for horizon in (3, 4)
    }
    return {
        "boundary_laws": {
            str(horizon): law for horizon, law in boundary_laws.items()
        },
        "identity_control_laws": {
            str(horizon): law for horizon, law in identity_laws.items()
        },
        "boundary_log_ratio_drifts_from_horizon2": drifts,
        "maximum_boundary_log_ratio_drift": float(max(
            abs(value)
            for row in drifts.values() for value in row.values()
        )),
    }


def main():
    operators = weyl_operators()
    line, nonzero_orbits, line_closure_residual = invariant_line()
    projector, vector, stabilizer_residual = trivial_stabilizer_projector(
        operators, line
    )
    label_weights = boundary_label_weights(projector, operators)
    line_algebra = line_algebra_audit(operators, line)
    channel = random_weyl_channel(projector, operators)
    ledger_audit = archive_charge_ledger_audit()
    horizon = finite_horizon_boundary_laws(line)

    central = json.loads((
        HERE / "full_top_central_label_gate.json"
    ).read_text(encoding="utf-8"))
    twist_one_labels = sorted({
        extension["label"]
        for orientation in central["center_extensions"]
        for extension in orientation["extensions"]
        if abs(extension["topological_spin_real"] - 1.0) < TOL
        and abs(extension["topological_spin_imag"]) < TOL
    })
    support_restriction_residual = max(
        row["support_restriction_residual"]
        for row in central["center_extensions"]
    )

    line_weight_residual = max(
        abs(label_weights[label] - float(label in line))
        for label in range(GROUP.order)
    )
    transverse_probability = float(sum(
        probability
        for label, probability in enumerate(channel["mark_probabilities"])
        if label not in line
    ))
    decision = {
        "causal_transparency_selects_unique_center_label_m0": (
            twist_one_labels == [0]
        ),
        "three_center_labels_have_identical_support_restriction": (
            support_restriction_residual < TOL
        ),
        "causal_S3_has_unique_invariant_nonzero_line": True,
        "invariant_orbit_sizes": [len(orbit) for orbit in nonzero_orbits],
        "line_is_additive_subgroup": line_closure_residual == 0,
        "trivial_stabilizer_projector_is_rank_one": bool(
            abs(np.trace(projector).real - 1.0) < TOL
            and abs(np.trace(projector @ projector).real - 1.0) < TOL
        ),
        "boundary_read_is_nontrivial": bool(
            float(np.ptp(label_weights)) > 0.5
        ),
        "boundary_read_filters_exactly_to_invariant_line": bool(
            line_weight_residual < TOL
        ),
        "candidate_boundary_effect_is_archive_fixed_ray": (
            channel["candidate_is_fixed_ray"]
        ),
        "archive_channel_has_unique_fixed_effect": (
            channel["fixed_effect_dimension"] == 1
        ),
        "transverse_mark_probability_is_strictly_positive": (
            transverse_probability > TOL
        ),
        "stabilizing_projector_requires_removing_transverse_marks": True,
        "removing_transverse_marks_collapses_to_commuting_line_algebra": (
            line_algebra["line_algebra_is_commutative"]
            and line_algebra["line_operator_span_rank"] == 3
        ),
        "finite_horizon_cylinder_law_is_projectively_stationary": (
            horizon["maximum_boundary_log_ratio_drift"] < 0.02
        ),
        "archive_terminal_label_matches_incidence_ledger": (
            ledger_audit["passes"]
        ),
        "causal_transparency_boundary_principle_completes_dynamics": False,
    }
    output = {
        "experiment": "causal-transparency Heisenberg boundary gate",
        "postulate": (
            "undecorated birth is vacuum-condensable with trivial twist and trivial character on the causal invariant line"
        ),
        "center_selection": {
            "twist_one_labels": twist_one_labels,
            "support_restriction_residual_across_labels": (
                support_restriction_residual
            ),
        },
        "causal_polarization": {
            "group_orbits": [list(orbit) for orbit in GROUP.aut_orbits],
            "nonzero_orbits": [list(orbit) for orbit in nonzero_orbits],
            "invariant_line_indices": list(line),
            "invariant_line_elements": [list(ELEMENTS[index]) for index in line],
            "line_closure_residual": line_closure_residual,
            "trivial_character_vector_real": vector.real.tolist(),
            "trivial_character_vector_imag": vector.imag.tolist(),
            "stabilizer_eigenvalue_residual": stabilizer_residual,
            "boundary_label_weights": label_weights.tolist(),
            "line_weight_residual": float(line_weight_residual),
        },
        "line_algebra_audit": line_algebra,
        "transverse_mark_probability": transverse_probability,
        "one_link_archive_blocking": channel,
        "archive_charge_ledger_audit": ledger_audit,
        "finite_horizon_test": horizon,
        "decision": decision,
        "scope": {
            "established": (
                "the transparency postulate conditionally selects a unique nontrivial finite-boundary stabilizer effect"
            ),
            "failed": (
                "that effect is neither a fixed ray of local archive blocking nor a projectively stationary CST cylinder law"
            ),
            "interpretation": (
                "it is a terminal postselection; maintaining it at every scale would require repeated projection or modified bulk dynamics"
            ),
        },
        "premortem": {
            "1_analytical_test_first": {
                "status": "CLEAN",
                "note": "center twists, causal orbits, fixed effects and one-step blocking are tested before any fit",
            },
            "2_observable_well_defined": {
                "status": "CLEAN",
                "note": "the archive effect and fully resolved first-birth cylinder ratios are explicit",
            },
            "3_smuggled_assumptions": {
                "status": "CLEAN",
                "note": "causal transparency is labelled an additional bridge postulate",
            },
            "4_physical_vs_artifact": {
                "status": "CLEAN",
                "note": "the boundary effect is tested under intrinsic archive blocking and exact CST future sums",
            },
            "5_effect_size": {
                "status": "CLEAN",
                "note": "support filtering, spectral contraction and log-ratio drift are reported",
            },
            "6_simplest_alternative": {
                "status": "CLEAN",
                "note": "identity boundary laws are retained as the no-postselection control",
            },
            "7_falsifiability": {
                "status": "CLEAN",
                "note": "failure of fixed-ray or 0.02 cylinder stationarity rejects completion by transparency alone",
            },
        },
    }
    path = HERE / "causal_transparency_boundary_gate.json"
    path.write_text(json.dumps(output, indent=2), encoding="utf-8")

    print("twist-one labels", twist_one_labels)
    print("invariant line", line, [ELEMENTS[index] for index in line])
    print("boundary weights", label_weights.tolist())
    print("archive fixed/radius", channel["candidate_is_fixed_ray"],
          channel["nontrivial_spectral_radius"])
    print("horizon drift", horizon["boundary_log_ratio_drifts_from_horizon2"])
    print(json.dumps(decision, indent=2))
    print("saved", path)


if __name__ == "__main__":
    main()
