"""Minimal holonomy-controlled geometry-amplitude classification gate.

This is a conditional local decision cell, not a global growth law and not a
CSG construction.  A completed rank-one F3^2 holonomy register controls two
nonisomorphic legal append targets.  We classify the positive nondemolition
two-outcome isometries that are covariant under GL(2,3), then test gauge
invariance, CPTP completeness, disjoint-spectator locality, and refoliation.

GL(2,3) has two orbits on F3^2: zero and nonzero.  Therefore the canonical
positive family has two independent probabilities p_zero and p_nonzero.
The constraints admit non-fibre-blind coupling but do not select its two
parameters.  Adding full holonomy-translation invariance collapses the two
orbits and forces the fibre-blind subfamily; that translation is a global
physical symmetry, not vertex gauge redundancy.
"""

from __future__ import annotations

import itertools
import json
import math
from fractions import Fraction
from pathlib import Path

import numpy as np


HERE = Path(__file__).resolve().parent
JSON_PATH = HERE / "support_minimal_holonomy_controlled_geometry_amplitude_gate.json"
RESULT_PATH = HERE / "support_minimal_holonomy_controlled_geometry_amplitude_gate_result.md"
MOD = 3
GROUP = tuple(itertools.product(range(MOD), repeat=2))
GROUP_INDEX = {value: index for index, value in enumerate(GROUP)}
TOL = 1e-12


def serializable(value):
    if isinstance(value, Fraction):
        return str(value)
    if isinstance(value, complex):
        return {"real": value.real, "imag": value.imag}
    if isinstance(value, np.generic):
        return value.item()
    if isinstance(value, dict):
        return {str(key): serializable(item) for key, item in value.items()}
    if isinstance(value, (tuple, list, set, frozenset)):
        return [serializable(item) for item in value]
    return value


def add(left, right):
    return tuple((a + b) % MOD for a, b in zip(left, right))


def sub(left, right):
    return tuple((a - b) % MOD for a, b in zip(left, right))


def mat_vec(matrix, vector):
    return tuple(sum(matrix[row][column] * vector[column] for column in range(2)) % MOD for row in range(2))


def gl23():
    matrices = []
    for entries in itertools.product(range(MOD), repeat=4):
        matrix = ((entries[0], entries[1]), (entries[2], entries[3]))
        determinant = (entries[0] * entries[3] - entries[1] * entries[2]) % MOD
        if determinant:
            matrices.append(matrix)
    return tuple(matrices)


def action_orbits(actions):
    unseen = set(GROUP)
    orbits = []
    while unseen:
        seed = min(unseen)
        orbit = {action(seed) for action in actions}
        changed = True
        while changed:
            enlarged = orbit | {action(value) for value in tuple(orbit) for action in actions}
            changed = enlarged != orbit
            orbit = enlarged
        orbits.append(tuple(sorted(orbit)))
        unseen -= orbit
    return tuple(sorted(orbits, key=lambda orbit: (len(orbit), orbit)))


def downsets(past):
    return tuple(
        mask
        for mask in range(1 << len(past))
        if all(not ((mask >> vertex) & 1) or not (past[vertex] & ~mask) for vertex in range(len(past)))
    )


def append_maximal(past, precursor):
    return tuple(past) + (precursor,)


def relations(past):
    return frozenset(
        (source, target)
        for target, target_past in enumerate(past)
        for source in range(target)
        if (target_past >> source) & 1
    )


def canonical_key(past):
    relation = relations(past)
    return min(
        tuple(sorted((permutation[left], permutation[right]) for left, right in relation))
        for permutation in itertools.permutations(range(len(past)))
    )


def geometry_cell():
    # 0<1<3 and 0<2<3.  Precursors 0b0111 and 0b1111 give legal,
    # nonisomorphic children with three versus four new causal relations.
    parent = (0, 1, 1, 7)
    precursor_open = 7
    precursor_full = 15
    child_open = append_maximal(parent, precursor_open)
    child_full = append_maximal(parent, precursor_full)
    return {
        "parent": parent,
        "precursors": (precursor_open, precursor_full),
        "both_legal": precursor_open in downsets(parent) and precursor_full in downsets(parent),
        "children_nonisomorphic": canonical_key(child_open) != canonical_key(child_full),
        "new_relation_counts": (
            len(relations(child_open) - relations(parent)),
            len(relations(child_full) - relations(parent)),
        ),
    }


def diamond_holonomy(edges):
    a01, a02, a13, a23 = edges
    return add(sub(a01, a02), sub(a13, a23))


def gauge_transform(edges, potentials):
    phi0, phi1, phi2, phi3 = potentials
    a01, a02, a13, a23 = edges
    return (
        add(a01, sub(phi0, phi1)),
        add(a02, sub(phi0, phi2)),
        add(a13, sub(phi1, phi3)),
        add(a23, sub(phi2, phi3)),
    )


def scalar_gauge_census():
    # The two F3 coordinates transform independently.  Exhausting one
    # coordinate proves the F3^2 identity componentwise.
    failures = 0
    cases = 0
    for edges in itertools.product(range(MOD), repeat=4):
        h = (edges[0] - edges[1] + edges[2] - edges[3]) % MOD
        for phi1, phi2, phi3 in itertools.product(range(MOD), repeat=3):
            transformed = (
                (edges[0] - phi1) % MOD,
                (edges[1] - phi2) % MOD,
                (edges[2] + phi1 - phi3) % MOD,
                (edges[3] + phi2 - phi3) % MOD,
            )
            h_transformed = (
                transformed[0] - transformed[1] + transformed[2] - transformed[3]
            ) % MOD
            failures += h_transformed != h
            cases += 1
    return {"componentwise_cases": cases, "failures": failures}


def permutation_matrix(matrix):
    result = np.zeros((len(GROUP), len(GROUP)), dtype=complex)
    for value in GROUP:
        result[GROUP_INDEX[mat_vec(matrix, value)], GROUP_INDEX[value]] = 1
    return result


def translation_matrix(shift):
    result = np.zeros((len(GROUP), len(GROUP)), dtype=complex)
    for value in GROUP:
        result[GROUP_INDEX[add(value, shift)], GROUP_INDEX[value]] = 1
    return result


def partial_trace_first(matrix, first_dimension, second_dimension):
    reshaped = matrix.reshape(first_dimension, second_dimension, first_dimension, second_dimension)
    return np.trace(reshaped, axis1=0, axis2=2)


def controlled_instrument(p_zero, p_nonzero, relative_phase_nonzero=2 * math.pi / 3):
    p_by_h = np.array([
        float(p_zero if value == (0, 0) else p_nonzero)
        for value in GROUP
    ])
    k_open = np.diag(np.sqrt(p_by_h).astype(complex))
    phases = np.array([
        1 if value == (0, 0) else np.exp(1j * relative_phase_nonzero)
        for value in GROUP
    ])
    k_full = np.diag(np.sqrt(1 - p_by_h) * phases)
    return k_open, k_full


def mutual_information(joint):
    row = joint.sum(axis=1)
    column = joint.sum(axis=0)
    total = 0.0
    for left in range(joint.shape[0]):
        for right in range(joint.shape[1]):
            probability = joint[left, right]
            if probability:
                total += probability * math.log2(probability / (row[left] * column[right]))
    return total


def main():
    matrices = gl23()
    linear_actions = tuple(lambda value, matrix=matrix: mat_vec(matrix, value) for matrix in matrices)
    translations = tuple(lambda value, shift=shift: add(value, shift) for shift in GROUP)
    linear_orbits = action_orbits(linear_actions)
    translation_orbits = action_orbits(translations)

    p_zero = Fraction(4, 5)
    p_nonzero = Fraction(1, 5)
    k_open, k_full = controlled_instrument(p_zero, p_nonzero)
    identity = np.eye(len(GROUP), dtype=complex)
    completeness_residual = float(np.max(np.abs(k_open.conj().T @ k_open + k_full.conj().T @ k_full - identity)))

    covariance_residual = 0.0
    for matrix in matrices:
        representation = permutation_matrix(matrix)
        for kraus in (k_open, k_full):
            covariance_residual = max(
                covariance_residual,
                float(np.max(np.abs(representation @ kraus - kraus @ representation))),
            )

    # Distance from the closest scalar operator witnesses a genuine
    # non-fibre-blind amplitude, not merely an overall branch coefficient.
    closest_scalar = np.trace(k_open) / len(GROUP)
    nonfactorization_norm = float(np.linalg.norm(k_open - closest_scalar * identity, ord=2))

    # Exact spectator and disjoint-refoliation controls.
    spectator_identity = np.eye(len(GROUP), dtype=complex)
    local_vector = np.array([complex(index + 1, 2 * index + 1) for index in range(len(GROUP))])
    local_vector /= np.linalg.norm(local_vector)
    spectator_vector = np.array([complex(2 * index + 1, len(GROUP) - index) for index in range(len(GROUP))])
    spectator_vector /= np.linalg.norm(spectator_vector)
    local_state = np.outer(local_vector, local_vector.conj())
    spectator_state = np.outer(spectator_vector, spectator_vector.conj())
    joint_state = np.kron(local_state, spectator_state)
    spectator_probability_residual = 0.0
    spectator_state_residual = 0.0
    refoliation_residual = 0.0
    shared_control_residual = 0.0
    for left in (k_open, k_full):
        lifted = np.kron(left, spectator_identity)
        local_probability = float(np.trace(left @ local_state @ left.conj().T).real)
        joint_post = lifted @ joint_state @ lifted.conj().T
        joint_probability = float(np.trace(joint_post).real)
        spectator_probability_residual = max(
            spectator_probability_residual,
            abs(local_probability - joint_probability),
        )
        reduced_spectator = partial_trace_first(
            joint_post / joint_probability, len(GROUP), len(GROUP)
        )
        spectator_state_residual = max(
            spectator_state_residual,
            float(np.max(np.abs(reduced_spectator - spectator_state))),
        )
        for right in (k_open, k_full):
            left_then_right = np.kron(left, identity) @ np.kron(identity, right)
            right_then_left = np.kron(identity, right) @ np.kron(left, identity)
            refoliation_residual = max(
                refoliation_residual,
                float(np.max(np.abs(left_then_right - right_then_left))),
            )
            shared_control_residual = max(
                shared_control_residual,
                float(np.max(np.abs(left @ right - right @ left))),
            )

    # Haar h-state: prior orbit probabilities are 1/9 and 8/9.  Geometry
    # outcome is correlated with the invariant zero/nonzero orbit.
    prior_zero = Fraction(1, 9)
    prior_nonzero = Fraction(8, 9)
    joint = np.array([
        [float(prior_zero * p_zero), float(prior_zero * (1 - p_zero))],
        [float(prior_nonzero * p_nonzero), float(prior_nonzero * (1 - p_nonzero))],
    ])
    open_probability = Fraction(1, 9) * p_zero + Fraction(8, 9) * p_nonzero
    zero_given_open = (prior_zero * p_zero) / open_probability
    information_bits = mutual_information(joint)

    # Full translations act transitively.  Any invariant diagonal amplitude
    # function is therefore constant, which is precisely the fibre-blind
    # subfamily.  This condition is deliberately not conflated with gauge.
    translation_covariance_residual = 0.0
    for shift in GROUP:
        translation = translation_matrix(shift)
        translation_covariance_residual = max(
            translation_covariance_residual,
            float(np.max(np.abs(translation @ k_open - k_open @ translation))),
        )
    scalar_control = complex(np.trace(k_open) / len(GROUP)) * identity
    scalar_translation_residual = max(
        float(np.max(np.abs(translation_matrix(shift) @ scalar_control - scalar_control @ translation_matrix(shift))))
        for shift in GROUP
    )

    gauge = scalar_gauge_census()
    cell = geometry_cell()
    decisions = {
        "binary_targets_are_legal_and_nonisomorphic": cell["both_legal"] and cell["children_nonisomorphic"],
        "diamond_holonomy_is_vertex_gauge_invariant": gauge["failures"] == 0,
        "GL23_has_exactly_zero_and_nonzero_holonomy_orbits": sorted(map(len, linear_orbits)) == [1, 8],
        "positive_two_outcome_instrument_is_complete": completeness_residual < TOL,
        "instrument_is_GL23_covariant": covariance_residual < TOL,
        "non_fibre_blind_amplitude_exists": nonfactorization_norm > 0.1,
        "disjoint_spectator_is_unchanged": (
            spectator_probability_residual < TOL and spectator_state_residual < TOL
        ),
        "disjoint_refoliation_commutes": refoliation_residual < TOL,
        "shared_nondemolition_controls_commute": shared_control_residual < TOL,
        "geometry_outcome_is_correlated_with_invariant_holonomy_orbit": information_bits > 0.05,
        "full_holonomy_translation_would_force_fibre_blindness": (
            len(translation_orbits) == 1
            and translation_covariance_residual > 0.1
            and scalar_translation_residual < TOL
        ),
        "current_constraints_select_p_zero_and_p_nonzero": False,
        "global_growth_law_constructed": False,
        "csg_used": False,
    }
    expected_false = {
        "current_constraints_select_p_zero_and_p_nonzero",
        "global_growth_law_constructed",
        "csg_used",
    }
    all_tests_pass = all(
        (not value) if key in expected_false else value
        for key, value in decisions.items()
    )

    payload = {
        "title": "Minimal holonomy-controlled geometry-amplitude classification",
        "status": "conditional admissibility and exact symmetry classification, not a selected law",
        "scope": {
            "geometry_cell": "two nonisomorphic legal appends from the completed four-event diamond",
            "control": "inherited rank-one F3^2 holonomy h",
            "instrument": "positive nondemolition binary geometry isometry",
            "symmetry": "vertex gauge invariance and GL(2,3) covariance",
            "excluded_claims": ["global normalization over every causet child", "parameter selection", "continuum geometry", "CSG"],
        },
        "classification": {
            "GL23_order": len(matrices),
            "GL23_holonomy_orbits": linear_orbits,
            "invariant_diagonal_function_dimension": len(linear_orbits),
            "canonical_positive_isometry": "|h> -> |h>[sqrt(p_orbit(h))|open> + exp(i delta_orbit(h))sqrt(1-p_orbit(h))|full>]",
            "probability_parameters": ["p_zero", "p_nonzero"],
            "phase_parameters": "one relative geometry phase on each GL orbit, modulo declared input/output phase conventions",
            "non_fibre_blind_condition": "the two orbit amplitude vectors are not equal up to a common h-sector phase",
            "translation_orbits": translation_orbits,
            "chosen_nonconstant_translation_covariance_residual": translation_covariance_residual,
            "scalar_translation_covariance_residual": scalar_translation_residual,
            "translation_warning": "holonomy translation is a global physical symmetry, not vertex gauge redundancy",
        },
        "chosen_nontrivial_witness": {
            "p_zero": p_zero,
            "p_nonzero": p_nonzero,
            "relative_phase_nonzero": "2*pi/3",
            "completeness_residual": completeness_residual,
            "GL23_covariance_residual": covariance_residual,
            "operator_distance_from_closest_scalar": nonfactorization_norm,
        },
        "geometry_cell_certificate": cell,
        "gauge_certificate": gauge,
        "locality_and_composition": {
            "spectator_probability_residual": spectator_probability_residual,
            "spectator_state_residual": spectator_state_residual,
            "disjoint_refoliation_residual": refoliation_residual,
            "shared_control_commutator_residual": shared_control_residual,
        },
        "state_response_on_Haar_h": {
            "open_probability": open_probability,
            "zero_prior": prior_zero,
            "zero_given_open": zero_given_open,
            "orbit_geometry_mutual_information_bits": information_bits,
            "zero_vs_nonzero_open_probability_contrast": p_zero - p_nonzero,
        },
        "decisions": decisions,
        "all_tests_pass": all_tests_pass,
        "interpretation": (
            "A genuine operator-valued geometry-amplitude backreaction cell is compatible with gauge invariance, "
            "GL covariance, spectator locality and refoliation.  Those contracts reduce the positive nondemolition "
            "family to zero/nonzero holonomy orbit data but do not choose the two amplitude vectors.  The no-coupling "
            "option is therefore false on this declared local cell, while a fundamental or global law remains open."
        ),
    }
    JSON_PATH.write_text(json.dumps(serializable(payload), indent=2) + "\n", encoding="utf-8")

    result = f"""# Minimal holonomy-controlled geometry-amplitude gate

## Decision

**PASS as a conditional admissibility/classification result; NOT a selected growth law.** A non-fibre-blind operator amplitude survives gauge invariance, `GL(2,3)` covariance, exact completeness, spectator locality, and refoliation. The existing contracts do not determine its parameters.

## Smallest concrete cell

The parent is the completed four-event causal diamond. Precursors `0b0111` and `0b1111` are both legal and produce nonisomorphic five-event children, adding respectively `{cell['new_relation_counts'][0]}` and `{cell['new_relation_counts'][1]}` causal relations. Their binary competition is the declared local decision cell; it is not claimed to exhaust every possible child of the parent.

The inherited conserved control is the gauge-invariant holonomy `h in F3^2`. Exhaustive componentwise verification covers `{gauge['componentwise_cases']}` edge/gauge cases with `{gauge['failures']}` failures.

## Exact classification

`GL(2,3)` has order `{len(matrices)}` and exactly two orbits on `F3^2`: `{{0}}` and the eight nonzero values. Hence every positive diagonal/nondemolition equivariant binary isometry has the form

`|h> -> |h>[sqrt(p_o)|open> + exp(i delta_o)sqrt(1-p_o)|full>]`,

with one unit amplitude vector for each orbit `o in {{zero, nonzero}}`. The canonical positive probability sector is therefore the square `(p_zero,p_nonzero) in [0,1]^2`, not a single selected point.

For the explicit witness `p_zero=4/5`, `p_nonzero=1/5`, `delta_nonzero=2*pi/3`:

- completeness residual: `{completeness_residual:.3e}`;
- `GL(2,3)` covariance residual: `{covariance_residual:.3e}`;
- distance of the open Kraus operator from its closest scalar: `{nonfactorization_norm:.12f}`;
- spectator probability/state, disjoint-refoliation, and shared-control commutator residuals: `{spectator_probability_residual:.3e}`, `{spectator_state_residual:.3e}`, `{refoliation_residual:.3e}`, `{shared_control_residual:.3e}`.

On the D45 Haar holonomy state, `P(open)={open_probability}` while `P(h=0|open)={zero_given_open}`, compared with prior `P(h=0)=1/9`. The exact branch contrast is `p_zero-p_nonzero={p_zero-p_nonzero}` and the orbit/geometry mutual information is `{information_bits:.12f}` bits. Thus the coupling genuinely changes geometry amplitudes according to conserved quantum data.

## The symmetry fork

Full translations `h -> h+g` act transitively and would force the two orbit vectors to coincide, recovering the fibre-blind law. But those translations change physical holonomy; they are not vertex gauge transformations. Imposing them is therefore a new global symmetry axiom, not a consequence of gauge redundancy.

## What was and was not obtained

The no-coupling theorem is false for this minimal declared cell: a local operator-valued backreaction exists. What remains unselected are its two probability parameters and relative phases, its embedding into a globally normalized all-child append law, and any continuum limit. This is an admissible categorical family, not yet an explanation of why a particular event occurs.
"""
    RESULT_PATH.write_text(result, encoding="utf-8")

    print(json.dumps(serializable({
        "GL23_order": len(matrices),
        "orbit_sizes": [len(orbit) for orbit in linear_orbits],
        "geometry_children_nonisomorphic": cell["children_nonisomorphic"],
        "completeness_residual": completeness_residual,
        "covariance_residual": covariance_residual,
        "nonfactorization_norm": nonfactorization_norm,
        "refoliation_residual": refoliation_residual,
        "mutual_information_bits": information_bits,
        "decisions": decisions,
        "all_tests_pass": all_tests_pass,
    }), indent=2))


if __name__ == "__main__":
    main()
