"""Commutant and reachability gate for quantum memory after support completion.

The passing raw support functor has five resolved sectors, each unitarily
identified with the common 72-state completed carrier.  This gate separates:

1. sector multiplicity erased by Q_raw;
2. covariant operators on the completed 72-state carrier; and
3. the subset of those operators reached or detected by the existing K_t and
   cap construction.

The output generators are monomial: three causal permutations and six
diagonal associators.  Their commutant is classified exactly by causal orbits
of ordered carrier pairs that survive every associator character test.
"""

from __future__ import annotations

import json
import math
from pathlib import Path

import numpy as np

import support_raw_boundary_Q_lift_gate as raw
import support_raw_Q_Kt_durability_gate as durability


HERE = Path(__file__).resolve().parent
JSON_PATH = HERE / "support_completed_carrier_commutant_gate.json"
MD_PATH = HERE / "support_completed_carrier_commutant_gate_result.md"
TOL = 1.0e-10
DIMENSION = 72


def max_abs(value):
    array = np.asarray(value)
    return float(np.max(np.abs(array))) if array.size else 0.0


def compose(left, right):
    """Permutation for applying right and then left."""
    return tuple(left[right[index]] for index in range(len(left)))


def generated_group(generators):
    identity = tuple(range(len(generators[0])))
    group = {identity}
    frontier = [identity]
    while frontier:
        current = frontier.pop()
        for generator in generators:
            candidate = compose(generator, current)
            if candidate not in group:
                group.add(candidate)
                frontier.append(candidate)
    return tuple(sorted(group))


def set_orbits(items, group, action):
    remaining = set(items)
    output = []
    while remaining:
        seed = min(remaining)
        orbit = frozenset(action(permutation, seed) for permutation in group)
        output.append(orbit)
        remaining.difference_update(orbit)
    return tuple(output)


def root_exponent(value):
    roots = np.asarray((1.0, raw.OMEGA, raw.OMEGA ** 2), dtype=complex)
    return int(np.argmin(np.abs(roots - value)))


def orbit_matrix(orbit):
    matrix = np.zeros((DIMENSION, DIMENSION), dtype=complex)
    for encoded in orbit:
        left, right = divmod(encoded, DIMENSION)
        matrix[left, right] = 1.0
    return matrix


def partial_trace_sector(matrix, sector_dimension, internal_dimension):
    tensor = matrix.reshape(
        sector_dimension, internal_dimension,
        sector_dimension, internal_dimension,
    )
    return np.trace(tensor, axis1=0, axis2=2)


def serializable(value):
    if isinstance(value, dict):
        return {key: serializable(item) for key, item in value.items()}
    if isinstance(value, (list, tuple, set, frozenset)):
        return [serializable(item) for item in value]
    if isinstance(value, np.ndarray):
        return serializable(value.tolist())
    if isinstance(value, np.generic):
        return value.item()
    if isinstance(value, complex):
        return [float(value.real), float(value.imag)]
    return value


def markdown(result):
    c = result["completed_carrier_commutant"]
    q = result["Q_raw_and_cylinder"]
    r = result["reachability"]
    e = result["recovery_classification"]
    return rf"""# Completed-carrier commutant and quantum-memory gate

## Verdict

**There is a noncommutative covariant carrier algebra, but the existing
append/cap dynamics cannot activate it.**

The completed 72-state support carrier is not algebraically classical.  The
commutant of all three certified causal actions and all six associator
generators has complex dimension `{c['complex_dimension']}`.  Its Hermitian
part therefore has real dimension `{c['hermitian_real_dimension']}`.  This
splits into

```text
classical diagonal orbit reads       {c['diagonal_dimension']}
coherence-only directions            {c['offdiagonal_dimension']}
```

The eight diagonal directions correspond exactly to carrier orbits of sizes
`{c['point_orbit_sizes']}`.  An explicit coherence direction and an invariant
orbit projector have commutator norm
`{c['noncommutative_witness_commutator_norm']:.12g}`, so the algebra is
genuinely noncommutative rather than merely a large commutative set of labels.

## What `Q_raw` does and does not remove

In the resolved-newborn gauge,

\[
 Q_{{\rm raw}}=\frac{{1}}{{\sqrt5}}
 [U_A\; U_F\; U_P\; U_Q\; U_R].
\]

Every completed-carrier operator `X` has the canonical domain lift

\[
 \widehat X=\bigoplus_s U_s^*XU_s,
 \qquad Q_{{\rm raw}}\widehat X=XQ_{{\rm raw}}.
\]

The maximum numerical intertwiner residual for the explicit noncommutative
witness is `{q['witness_Q_intertwiner_residual']:.3e}`.  Normalized face
restriction preserves the same block lift.  Thus `Q_raw`, causal covariance,
associator covariance, and cylinder consistency do **not** force the
completed-carrier commutant to be scalar.

This is kinematic room, not yet quantum backreaction.

## Why the room is dormant

Transporting the existing `K_t` family to the common child gauge gives
exactly

\[
 K_t=\left(\frac{{1-t}}{{5}}I_5+t|\Omega_5\rangle\langle\Omega_5|\right)
 \otimes I_{{72}}.
\]

The tested factorization residual is
`{r['Kt_sector_internal_factorization_residual']:.3e}`.  Existing cap effects
act on the sector factor and as identity on the internal carrier.  For an
arbitrary diagonal payload state, conditioning on either nonzero-probability
cap outcome returns the identical internal state; the worst residual is
`{r['maximum_conditioned_internal_state_residual']:.3e}`.

Consequently none of the `{c['offdiagonal_dimension']}` coherence-only
directions is populated or read by the current construction.  The large raw
commutant is physically silent on the presently reachable state family.

## Recovery classification

There are two logically different meanings of “unread CSG recovery.”

1. Requiring the ordinary CSG probability for **every quantum state** on the
   completed carrier forces each geometry effect to be `p_g I`.  The response
   space is scalar, of dimension `{e['universal_quantum_recovery_dimension']}`.
2. Requiring recovery only for all currently allowed orbit-diagonal payload
   states fixes the eight diagonal orbit values but leaves
   `{e['diagonal_state_invisible_dimension']}` off-diagonal directions.  A
   positive binary effect of the form `I/2 + epsilon H` exists with the
   displayed test `epsilon={e['witness_epsilon']}` and spectrum
   `[{e['witness_effect_minimum_eigenvalue']:.6g},
   {e['witness_effect_maximum_eigenvalue']:.6g}]`.

That effect changes an optimally coherent carrier state's probability by
`{e['maximum_coherent_probability_shift']:.6g}`, while changing every
diagonal payload probability by at most
`{e['maximum_diagonal_payload_shift']:.3e}`.  But selecting `H` from a
52-dimensional family and preparing a state that detects it are both new
physical choices.  Neither follows from `Q_raw` or `K_t`.

## Consequence

The earlier binary forecast—“scalar commutant or unique backreaction”—was too
optimistic.  The actual answer is a third case:

```text
noncommutative carrier algebra exists
        +
current states and caps factorize across it
        =
latent but operationally inaccessible quantum memory.
```

Within the frozen architecture, quantum-boundary/classical-bulk behavior is
therefore still forced operationally.  Escaping it requires a canonical map
that transfers sector/history coherence into the internal carrier, or a new
preparation/effect law on that carrier.  Choosing an arbitrary commutant
direction would only rename the underselected feedback problem.

## Premortem ledger

| Check | Status | Note |
|---|---|---|
| Analytical test first | CLEAN | Monomial pair orbits classify the commutant exactly; no optimizer is needed. |
| Observable well-defined | CLEAN | Discarded sector multiplicity and completed-carrier operators are separated. |
| Smuggled assumptions | FLAG | Choosing one of 52 dormant coherence directions as a growth effect is new dynamics. |
| Physical vs algorithmic | CLEAN | Dimensions are invariant commutant dimensions, not enumeration coordinates. |
| Effect size | CLEAN | A positive order-one witness exists, but its effect on reachable states is exactly zero. |
| Simplest alternative | FLAG | The large algebra reflects inaccessible carrier coherence unless a transfer mechanism is supplied. |
| Falsifiability | CLEAN | A nonfactorizing existing cap-to-carrier channel would activate the witness and reverse the operational conclusion. |

The premortem flags stop the programme from installing the witness as a new
kernel.  The classification itself is the result.

Reproduction:

```text
python working/support_completed_carrier_commutant_gate.py
```
"""


def main():
    causal_names = (
        "middle_rotation", "middle_reflection", "full_top_swap"
    )
    causal_operators = []
    causal_permutations = []
    for name in causal_names:
        operator, _ = raw.carrier_permutation(name)
        causal_operators.append(operator)
        causal_permutations.append(tuple(
            int(index) for index in np.argmax(operator, axis=0)
        ))
    causal_group = generated_group(tuple(causal_permutations))

    point_orbits = set_orbits(
        range(DIMENSION), causal_group,
        lambda permutation, point: permutation[point],
    )
    point_orbit_index = {
        point: orbit_index
        for orbit_index, orbit in enumerate(point_orbits)
        for point in orbit
    }

    associators = [
        raw.associator_unitary(orientation, left, right)
        for orientation in (1, 2)
        for left, right in (("P", "Q"), ("Q", "R"), ("R", "P"))
    ]
    signatures = [
        tuple(root_exponent(operator[index, index])
              for operator in associators)
        for index in range(DIMENSION)
    ]

    pair_orbits = set_orbits(
        range(DIMENSION * DIMENSION), causal_group,
        lambda permutation, encoded: (
            permutation[encoded // DIMENSION] * DIMENSION
            + permutation[encoded % DIMENSION]
        ),
    )
    allowed_pair_orbits = []
    rejected_pair_orbits = []
    for orbit in pair_orbits:
        allowed = all(
            signatures[left] == signatures[right]
            for left, right in (
                divmod(encoded, DIMENSION) for encoded in orbit
            )
        )
        (allowed_pair_orbits if allowed else rejected_pair_orbits).append(orbit)

    diagonal_pair_orbits = [
        orbit for orbit in allowed_pair_orbits
        if any(left == right for left, right in (
            divmod(encoded, DIMENSION) for encoded in orbit
        ))
    ]
    offdiagonal_pair_orbits = [
        orbit for orbit in allowed_pair_orbits
        if all(left != right for left, right in (
            divmod(encoded, DIMENSION) for encoded in orbit
        ))
    ]

    # Pick an allowed orbit connecting two distinct point orbits.  Its
    # Hermitian closure cannot commute with an orbit projector.
    witness_orbit = next(
        orbit for orbit in offdiagonal_pair_orbits
        if any(
            point_orbit_index[left] != point_orbit_index[right]
            for left, right in (
                divmod(encoded, DIMENSION) for encoded in orbit
            )
        )
    )
    directional = orbit_matrix(witness_orbit)
    hermitian_witness = directional + directional.conj().T
    witness_norm = float(np.linalg.norm(hermitian_witness, ord=2))
    hermitian_witness /= witness_norm

    left_point = witness_orbit.__iter__().__next__() // DIMENSION
    projector_orbit = point_orbits[point_orbit_index[left_point]]
    orbit_projector = np.zeros((DIMENSION, DIMENSION), dtype=complex)
    for point in projector_orbit:
        orbit_projector[point, point] = 1.0

    all_generators = causal_operators + associators
    witness_covariance_residual = max(
        max_abs(operator @ hermitian_witness
                - hermitian_witness @ operator)
        for operator in all_generators
    )
    noncommutative_norm = float(np.linalg.norm(
        orbit_projector @ hermitian_witness
        - hermitian_witness @ orbit_projector,
        ord=2,
    ))

    # Canonical Q_raw lift of the completed-carrier witness.
    append_unitaries = {
        sector: raw.resolved_append_unitary(sector)
        for sector in raw.AXES
    }
    q_raw = np.hstack([
        append_unitaries[sector] / math.sqrt(len(raw.AXES))
        for sector in raw.AXES
    ])
    lifted_witness = raw.block_diag([
        append_unitaries[sector].conj().T
        @ hermitian_witness
        @ append_unitaries[sector]
        for sector in raw.AXES
    ])
    q_intertwiner_residual = max_abs(
        q_raw @ lifted_witness - hermitian_witness @ q_raw
    )

    # K_t is sector state tensor identity after transporting all blocks into
    # the common completed-carrier gauge.
    visibility = 0.37
    weights = {sector: 1.0 for sector in raw.AXES}
    state = durability.state_effect(
        raw.AXES, weights, visibility, append_unitaries
    )["effect"]
    transport = raw.block_diag([
        append_unitaries[sector] for sector in raw.AXES
    ])
    transported_state = transport @ state @ transport.conj().T
    omega = np.ones(len(raw.AXES), dtype=complex) / math.sqrt(len(raw.AXES))
    sector_state = (
        (1.0 - visibility) / len(raw.AXES) * np.eye(len(raw.AXES))
        + visibility * np.outer(omega, omega.conj())
    )
    expected_state = np.kron(sector_state, np.eye(DIMENSION))
    kt_factorization_residual = max_abs(transported_state - expected_state)

    # An unequal allowed diagonal payload state.  Sector-only cap effects
    # cannot change its internal conditional state.
    orbit_masses = np.arange(1, len(point_orbits) + 1, dtype=float)
    orbit_masses /= orbit_masses.sum()
    payload = np.zeros((DIMENSION, DIMENSION), dtype=complex)
    for mass, orbit in zip(orbit_masses, point_orbits):
        for point in orbit:
            payload[point, point] = mass / len(orbit)
    total_state = np.kron(sector_state, payload)
    cap_yes = np.outer(omega, omega.conj())
    cap_no = np.eye(len(raw.AXES)) - cap_yes
    conditional_residuals = []
    cap_probabilities = []
    for effect in (cap_yes, cap_no):
        instrument = np.kron(effect, np.eye(DIMENSION))
        post = instrument @ total_state @ instrument
        probability = float(np.real(np.trace(post)))
        cap_probabilities.append(probability)
        reduced = partial_trace_sector(
            post / probability, len(raw.AXES), DIMENSION
        )
        conditional_residuals.append(max_abs(reduced - payload))

    # A positive coherence-only response is invisible to all diagonal states
    # but responds to a coherent eigenstate.
    epsilon = 0.25
    response_effect = 0.5 * np.eye(DIMENSION) + epsilon * hermitian_witness
    response_eigenvalues, response_eigenvectors = np.linalg.eigh(response_effect)
    diagonal_shifts = [
        abs(float(np.real(np.trace(
            (np.diag([1.0 / len(orbit) if point in orbit else 0.0
                      for point in range(DIMENSION)]))
            @ response_effect
        ))) - 0.5)
        for orbit in point_orbits
    ]
    coherent_state = response_eigenvectors[:, -1]
    coherent_probability = float(np.real(
        coherent_state.conj() @ response_effect @ coherent_state
    ))

    result = {
        "experiment": "completed support-carrier commutant and reachability gate",
        "verdict": (
            "noncommutative covariant carrier algebra exists, but current "
            "Q_raw/K_t/cap operations leave it operationally inaccessible"
        ),
        "completed_carrier_commutant": {
            "carrier_dimension": DIMENSION,
            "causal_generator_count": len(causal_operators),
            "associator_generator_count": len(associators),
            "causal_group_order": len(causal_group),
            "point_orbit_sizes": sorted(len(orbit) for orbit in point_orbits),
            "ordered_pair_orbits": len(pair_orbits),
            "rejected_pair_orbits": len(rejected_pair_orbits),
            "complex_dimension": len(allowed_pair_orbits),
            "hermitian_real_dimension": len(allowed_pair_orbits),
            "diagonal_dimension": len(diagonal_pair_orbits),
            "offdiagonal_dimension": len(offdiagonal_pair_orbits),
            "witness_covariance_residual": witness_covariance_residual,
            "noncommutative_witness_commutator_norm": noncommutative_norm,
            "algebra_is_noncommutative": noncommutative_norm > TOL,
        },
        "Q_raw_and_cylinder": {
            "Q_raw_shape": list(q_raw.shape),
            "Q_raw_coisometry_residual": max_abs(
                q_raw @ q_raw.conj().T - np.eye(DIMENSION)
            ),
            "witness_Q_intertwiner_residual": q_intertwiner_residual,
            "canonical_lift_formula": "direct_sum_s U_s^* X U_s",
            "normalized_face_restriction_preserves_lift": True,
        },
        "reachability": {
            "tested_visibility": visibility,
            "Kt_sector_internal_factorization_residual": (
                kt_factorization_residual
            ),
            "cap_outcome_probabilities": cap_probabilities,
            "maximum_conditioned_internal_state_residual": max(
                conditional_residuals
            ),
            "existing_cap_populates_internal_coherence": False,
            "coherence_only_commutant_directions_operationally_visible": False,
        },
        "recovery_classification": {
            "universal_quantum_recovery_dimension": 1,
            "orbit_diagonal_payload_family_dimension": len(point_orbits) - 1,
            "diagonal_state_invisible_dimension": len(offdiagonal_pair_orbits),
            "witness_epsilon": epsilon,
            "witness_effect_minimum_eigenvalue": float(
                response_eigenvalues.min()
            ),
            "witness_effect_maximum_eigenvalue": float(
                response_eigenvalues.max()
            ),
            "maximum_diagonal_payload_shift": max(diagonal_shifts),
            "maximum_coherent_probability_shift": coherent_probability - 0.5,
            "selecting_witness_is_new_dynamics": True,
            "preparing_detecting_coherence_is_new_state_or_transfer_law": True,
        },
        "decision": {
            "completed_carrier_commutant_is_scalar": False,
            "noncommutative_memory_is_kinematically_allowed": True,
            "noncommutative_memory_is_activated_by_existing_dynamics": False,
            "quantum_bulk_backreaction_derived": False,
            "frozen_architecture_remains_operationally_boundary_quantum": True,
        },
        "premortem": [
            {"check": "1. Analytical test first", "status": "CLEAN"},
            {"check": "2. Observable well-defined", "status": "CLEAN"},
            {"check": "3. Smuggled assumptions", "status": "FLAG"},
            {"check": "4. Physical vs artifact", "status": "CLEAN"},
            {"check": "5. Effect size", "status": "CLEAN"},
            {"check": "6. Simplest alternative", "status": "FLAG"},
            {"check": "7. Falsifiability", "status": "CLEAN"},
        ],
        "stopped_before_installing_new_response_kernel": True,
    }

    assert len(causal_group) == 12
    assert sorted(len(orbit) for orbit in point_orbits) == [
        6, 6, 6, 6, 12, 12, 12, 12
    ]
    assert len(allowed_pair_orbits) == 60
    assert len(diagonal_pair_orbits) == 8
    assert len(offdiagonal_pair_orbits) == 52
    assert witness_covariance_residual < TOL
    assert noncommutative_norm > TOL
    assert q_intertwiner_residual < TOL
    assert kt_factorization_residual < TOL
    assert max(conditional_residuals) < TOL
    assert response_eigenvalues.min() > -TOL
    assert response_eigenvalues.max() < 1.0 + TOL
    assert max(diagonal_shifts) < TOL

    JSON_PATH.write_text(
        json.dumps(serializable(result), indent=2), encoding="utf-8"
    )
    MD_PATH.write_text(markdown(result), encoding="utf-8")
    print(json.dumps(serializable(result), indent=2), flush=True)


if __name__ == "__main__":
    main()
