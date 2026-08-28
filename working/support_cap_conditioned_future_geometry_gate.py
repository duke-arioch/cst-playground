"""Operational continuation after the endpoint-crossing cap.

The four-sector endpoint cap is followed by every legal one-birth CSG
extension of the completed nine-event support causet.  Future outcomes are
grouped both by intrinsic precursor signature and by parent-automorphism
orbit.  The inherited Markov continuation is tested for cap/future
correlation, unread CSG recovery, operation-order independence, and exterior
spectator locality.

An explicitly labelled balanced-correlation control classifies what could be
added if the cap outcome were retained as a causal feedback record.  It is an
underdetermination witness, not proposed dynamics.
"""

from __future__ import annotations

import itertools
import json
import math
from pathlib import Path

import numpy as np


HERE = Path(__file__).resolve().parent
OUT = HERE / "support_cap_conditioned_future_geometry_gate.json"
TOL = 1.0e-11
VERTICES = tuple(range(9))
COVERS = (
    (0, 1), (0, 2), (0, 3),
    (1, 4), (2, 4), (3, 4),
    (1, 5), (2, 5), (3, 5),
    (1, 6), (2, 6),
    (2, 7), (3, 7),
    (3, 8), (1, 8),
)


def max_abs(value):
    array = np.asarray(value)
    return float(np.max(np.abs(array))) if array.size else 0.0


def transitive_relation():
    relation = set(COVERS)
    changed = True
    while changed:
        changed = False
        additions = {
            (left, right)
            for left, middle in relation
            for middle2, right in relation
            if middle == middle2 and left != right
        }
        if not additions <= relation:
            relation |= additions
            changed = True
    return relation


RELATION = transitive_relation()
PAST = {
    vertex: {left for left, right in RELATION if right == vertex}
    for vertex in VERTICES
}


def order_ideals():
    ideals = []
    for mask in range(1 << len(VERTICES)):
        ideal = frozenset(
            vertex for vertex in VERTICES if mask & (1 << vertex)
        )
        if all(PAST[vertex] <= ideal for vertex in ideal):
            ideals.append(ideal)
    return ideals


def maximal_count(ideal):
    return sum(
        not any((vertex, other) in RELATION for other in ideal)
        for vertex in ideal
    )


def signature(ideal):
    return len(ideal), maximal_count(ideal)


def lambda_value(varpi, maxima, couplings):
    return sum(
        math.comb(varpi - maxima, index - maxima) * couplings[index]
        for index in range(maxima, varpi + 1)
    )


def coupling_families():
    output = {
        f"percolation_{value}": tuple(value ** index for index in range(10))
        for value in (0.2, 0.7, 1.4)
    }
    output["generic_positive"] = (
        1.0, 0.61, 0.23, 0.087, 0.031,
        0.011, 0.004, 0.0015, 0.0005, 0.0002,
    )
    return output


def compose_permutations(left, right):
    return tuple(left[right[index]] for index in VERTICES)


def automorphism_group():
    identity = tuple(VERTICES)
    generators = (
        (0, 2, 3, 1, 4, 5, 7, 8, 6),
        (0, 3, 2, 1, 4, 5, 7, 6, 8),
        (0, 1, 2, 3, 5, 4, 6, 7, 8),
    )
    group = {identity}
    frontier = [identity]
    while frontier:
        current = frontier.pop()
        for generator in generators:
            candidate = compose_permutations(generator, current)
            if candidate not in group:
                group.add(candidate)
                frontier.append(candidate)
    return tuple(sorted(group))


AUTOMORPHISMS = automorphism_group()


def ideal_mask(ideal):
    return sum(1 << vertex for vertex in ideal)


def orbit_key(ideal):
    return min(
        ideal_mask(frozenset(permutation[vertex] for vertex in ideal))
        for permutation in AUTOMORPHISMS
    )


def k_state(tau):
    return ((1.0 - tau) * np.eye(4) + tau * np.ones((4, 4))) / 4.0


def projector(vector):
    vector = np.asarray(vector, dtype=float)
    return np.outer(vector, vector)


def partial_trace_last(matrix, first_dimension, last_dimension):
    reshaped = np.asarray(matrix).reshape(
        first_dimension, last_dimension, first_dimension, last_dimension
    )
    return np.trace(reshaped, axis1=1, axis2=3)


def aggregate(values, keys):
    output = {}
    for value, key in zip(values, keys):
        output[key] = output.get(key, 0.0) + float(value)
    return output


def total_variation(left, right):
    keys = set(left) | set(right)
    return 0.5 * sum(abs(left.get(key, 0.0) - right.get(key, 0.0))
                     for key in keys)


def main():
    ideals = order_ideals()
    signatures = [signature(ideal) for ideal in ideals]
    orbit_keys = [orbit_key(ideal) for ideal in ideals]
    unique_signatures = sorted(set(signatures))
    unique_orbits = sorted(set(orbit_keys))

    # Verify that the generated permutations are actual order automorphisms.
    automorphism_residual = 0
    for permutation in AUTOMORPHISMS:
        mapped = {(permutation[left], permutation[right])
                  for left, right in RELATION}
        automorphism_residual = max(
            automorphism_residual, len(mapped.symmetric_difference(RELATION))
        )

    e_yes = np.ones((4, 4)) / 4.0
    e_no = np.eye(4) - e_yes
    cap_effects = {"yes": e_yes, "no": e_no}
    spectators = {
        "diagonal_binary": np.diag((0.3, 0.7)),
        "coherent_binary": np.asarray(((0.5, 0.2), (0.2, 0.5))),
        "pure_ternary": np.ones((3, 3)) / 3.0,
    }

    family_rows = []
    max_csg_normalization = 0.0
    max_conditional_orbit_tv = 0.0
    max_conditional_signature_tv = 0.0
    max_unread_recovery = 0.0
    max_order_residual = 0.0
    max_coarse_residual = 0.0
    max_spectator_residual = 0.0
    feedback_rows = []

    for family, couplings in coupling_families().items():
        denominator = lambda_value(len(VERTICES), 0, couplings)
        raw_weights = np.asarray([
            lambda_value(*signature(ideal), couplings) for ideal in ideals
        ], dtype=float)
        probabilities = raw_weights / denominator
        normalization_residual = abs(float(np.sum(probabilities)) - 1.0)
        max_csg_normalization = max(max_csg_normalization,
                                    normalization_residual)
        orbit_distribution = aggregate(probabilities, orbit_keys)
        signature_distribution = aggregate(probabilities, signatures)
        family_tau_rows = []

        future_state = np.diag(probabilities)
        orbit_masks = {
            key: np.diag(np.asarray([1.0 if item == key else 0.0
                                     for item in orbit_keys]))
            for key in unique_orbits
        }

        for tau in (0.0, 0.25, 0.5, 0.75, 1.0):
            cap_state = k_state(tau)
            joint_state = np.kron(cap_state, future_state)
            outcome_probabilities = {
                name: float(np.real(np.trace(effect @ cap_state)))
                for name, effect in cap_effects.items()
            }
            joint_orbit = {name: {} for name in cap_effects}
            fine_joint = {name: np.zeros(len(ideals)) for name in cap_effects}
            local_order_residual = 0.0
            local_coarse_residual = 0.0

            for outcome, cap_effect in cap_effects.items():
                for index in range(len(ideals)):
                    future_effect = np.zeros((len(ideals), len(ideals)))
                    future_effect[index, index] = 1.0
                    combined_effect = np.kron(cap_effect, future_effect)
                    direct = float(np.real(np.trace(combined_effect @ joint_state)))

                    # Cap-first and future-first Lüders routes commute because
                    # they act on distinct factors.
                    cap_first = np.kron(cap_effect, np.eye(len(ideals)))
                    future_first = np.kron(np.eye(4), future_effect)
                    staged_left = float(np.real(np.trace(
                        future_first @ cap_first @ joint_state @ cap_first
                    )))
                    staged_right = float(np.real(np.trace(
                        cap_first @ future_first @ joint_state @ future_first
                    )))
                    local_order_residual = max(
                        local_order_residual,
                        abs(direct - staged_left),
                        abs(direct - staged_right),
                    )
                    fine_joint[outcome][index] = direct

                joint_orbit[outcome] = aggregate(
                    fine_joint[outcome], orbit_keys
                )
                for key, mask in orbit_masks.items():
                    direct_coarse = float(np.real(np.trace(
                        np.kron(cap_effect, mask) @ joint_state
                    )))
                    local_coarse_residual = max(
                        local_coarse_residual,
                        abs(direct_coarse - joint_orbit[outcome][key]),
                    )

            conditional_orbits = {}
            conditional_signatures = {}
            for outcome, probability in outcome_probabilities.items():
                if probability > TOL:
                    conditional_orbits[outcome] = {
                        key: value / probability
                        for key, value in joint_orbit[outcome].items()
                    }
                    signature_joint = aggregate(
                        fine_joint[outcome], signatures
                    )
                    conditional_signatures[outcome] = {
                        key: value / probability
                        for key, value in signature_joint.items()
                    }

            orbit_tvs = {
                outcome: total_variation(distribution, orbit_distribution)
                for outcome, distribution in conditional_orbits.items()
            }
            signature_tvs = {
                outcome: total_variation(distribution, signature_distribution)
                for outcome, distribution in conditional_signatures.items()
            }
            max_conditional_orbit_tv = max(
                max_conditional_orbit_tv, *orbit_tvs.values()
            )
            max_conditional_signature_tv = max(
                max_conditional_signature_tv, *signature_tvs.values()
            )

            unread = sum(fine_joint.values())
            unread_residual = max_abs(unread - probabilities)
            max_unread_recovery = max(max_unread_recovery, unread_residual)
            max_order_residual = max(max_order_residual, local_order_residual)
            max_coarse_residual = max(max_coarse_residual,
                                      local_coarse_residual)

            # Explicit exterior spectator pullback on the full joint state.
            local_spectator_residual = 0.0
            for spectator in spectators.values():
                spectator = spectator / np.trace(spectator)
                extended = np.kron(joint_state, spectator)
                recovered = partial_trace_last(
                    extended, joint_state.shape[0], spectator.shape[0]
                )
                local_spectator_residual = max(
                    local_spectator_residual,
                    max_abs(recovered - joint_state),
                )
            max_spectator_residual = max(
                max_spectator_residual, local_spectator_residual
            )

            family_tau_rows.append({
                "tau": tau,
                "cap_outcome_probabilities": outcome_probabilities,
                "maximum_orbit_conditional_TV_from_CSG": max(orbit_tvs.values()),
                "maximum_signature_conditional_TV_from_CSG": max(
                    signature_tvs.values()
                ),
                "unread_fine_CSG_residual": unread_residual,
                "cap_future_order_residual": local_order_residual,
                "fine_to_orbit_coarse_graining_residual": local_coarse_residual,
                "spectator_pullback_residual": local_spectator_residual,
            })

            # One declared feedback-control witness at a nondegenerate state.
            if tau == 0.5:
                cap_vector = np.asarray((
                    outcome_probabilities["yes"],
                    outcome_probabilities["no"],
                ))
                orbit_vector = np.asarray([
                    orbit_distribution[key] for key in unique_orbits
                ])
                base = np.outer(cap_vector, orbit_vector)
                selected = np.argsort(orbit_vector)[-2:]
                epsilon = 0.25 * min(
                    base[0, selected[0]], base[0, selected[1]],
                    base[1, selected[0]], base[1, selected[1]],
                )
                feedback = base.copy()
                feedback[0, selected[0]] += epsilon
                feedback[0, selected[1]] -= epsilon
                feedback[1, selected[0]] -= epsilon
                feedback[1, selected[1]] += epsilon
                conditional_yes = feedback[0] / cap_vector[0]
                conditional_no = feedback[1] / cap_vector[1]
                feedback_rows.append({
                    "family": family,
                    "tau": tau,
                    "transportation_polytope_dimension": len(unique_orbits) - 1,
                    "minimum_joint_probability": float(np.min(feedback)),
                    "cap_marginal_residual": max_abs(
                        np.sum(feedback, axis=1) - cap_vector
                    ),
                    "unread_CSG_orbit_residual": max_abs(
                        np.sum(feedback, axis=0) - orbit_vector
                    ),
                    "conditional_yes_no_TV": 0.5 * float(np.sum(
                        np.abs(conditional_yes - conditional_no)
                    )),
                    "status": (
                        "allowed classical causal feedback if the outcome is "
                        "retained, but not selected by the inherited Markov law"
                    ),
                })

        family_rows.append({
            "family": family,
            "denominator": denominator,
            "fine_ideal_count": len(ideals),
            "orbit_count": len(unique_orbits),
            "signature_count": len(unique_signatures),
            "CSG_normalization_residual": normalization_residual,
            "orbit_distribution": {
                str(key): value for key, value in orbit_distribution.items()
            },
            "signature_distribution": {
                str(key): value for key, value in signature_distribution.items()
            },
            "tau_rows": family_tau_rows,
        })

    assert automorphism_residual == 0
    assert len(AUTOMORPHISMS) == 12
    assert max_csg_normalization < TOL
    assert max_conditional_orbit_tv < TOL
    assert max_conditional_signature_tv < TOL
    assert max_unread_recovery < TOL
    assert max_order_residual < TOL
    assert max_coarse_residual < TOL
    assert max_spectator_residual < TOL
    assert all(row["conditional_yes_no_TV"] > 0 for row in feedback_rows)
    assert all(row["cap_marginal_residual"] < TOL
               and row["unread_CSG_orbit_residual"] < TOL
               and row["minimum_joint_probability"] >= -TOL
               for row in feedback_rows)

    result = {
        "gate": "cap_conditioned_future_geometry",
        "premortem": [
            {"check": "1. Analytical test first", "status": "CLEAN", "note": "Markov screening after common completion forces a product cap/future state."},
            {"check": "2. Observable well-defined", "status": "CLEAN", "note": "Future geometry is read by intrinsic precursor signatures and parent-automorphism orbits."},
            {"check": "3. Smuggled assumptions", "status": "CLEAN", "note": "The inherited gate contains no outcome-dependent transition; feedback appears only as a labelled underdetermination control."},
            {"check": "4. Physical vs artifact", "status": "CLEAN", "note": "Every legal ideal and all twelve parent automorphisms are included."},
            {"check": "5. Effect size", "status": "CLEAN", "note": "The inherited conditional dependence is identically zero."},
            {"check": "6. Simplest alternative", "status": "CLEAN", "note": "The null result is exactly causet-plus-ledger Markov screening at the common completion."},
            {"check": "7. Falsifiability", "status": "CLEAN", "note": "Any inherited nonfactorizing transition or nonzero conditional TV would reverse the conclusion."},
        ],
        "future_census": {
            "completed_parent_events": len(VERTICES),
            "legal_ideal_count": len(ideals),
            "parent_automorphism_group_order": len(AUTOMORPHISMS),
            "automorphism_relation_residual": automorphism_residual,
            "future_geometry_orbit_count": len(unique_orbits),
            "precursor_signature_count": len(unique_signatures),
            "precursor_signatures": [list(value) for value in unique_signatures],
        },
        "inherited_markov_continuation": {
            "formula": "rho_cap_future = K_tau tensor diag(p_CSG)",
            "families": family_rows,
            "maximum_CSG_normalization_residual": max_csg_normalization,
            "maximum_conditional_orbit_TV_from_CSG": max_conditional_orbit_tv,
            "maximum_conditional_signature_TV_from_CSG": (
                max_conditional_signature_tv
            ),
            "maximum_unread_CSG_recovery_residual": max_unread_recovery,
            "maximum_cap_future_order_residual": max_order_residual,
            "maximum_fine_to_orbit_residual": max_coarse_residual,
            "maximum_spectator_pullback_residual": max_spectator_residual,
            "nontrivial_conditioned_future_geometry": False,
        },
        "feedback_underdetermination_control": {
            "purpose": (
                "show that fixed cap and CSG marginals plus positivity do not "
                "select a joint correlation"
            ),
            "rows": feedback_rows,
            "interpretation": (
                "If a classical cap outcome is retained in the causal past, "
                "many positive feedback channels preserve unread CSG exactly. "
                "Choosing one is new response dynamics, not a prediction of Q_raw."
            ),
        },
        "decision": {
            "conditioned_future_dependence_gate": False,
            "unread_CSG_recovery_gate": True,
            "spacelike_Bell_spectator_gate": True,
            "legal_factorization_gate": True,
            "reason": (
                "The completed cap alternatives have reconverged to the same "
                "decorated Markov state, so standard CSG continuation is identity "
                "on cap memory tensor the classical future distribution."
            ),
            "nontrivial_dependence_requires": [
                "a causally retained outcome followed by an explicit feedback law",
                "or a non-Markov whole-history decoherence functional coupling the cap and future",
            ],
            "verdict": (
                "Three consistency requirements pass, but the requested nontrivial "
                "conditional prediction fails exactly. Completed-region quantum "
                "interference has no later geometric consequence under the frozen "
                "Markov CSG continuation."
            ),
        },
    }
    OUT.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()

