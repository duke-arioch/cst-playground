"""Gauss-singlet quotient versus covariance/commutant cap gate.

Existing CST caps are history-sector effects tensored with identity on the
internal qutrit.  This gate tests whether their naturality nevertheless forces
the qutrit singlet, and compares them with a genuinely scalar amplitude cap to
the empty boundary.
"""

from __future__ import annotations

import collections
import itertools
import json
import math
from pathlib import Path

import numpy as np

import support_quantum_exchangeable_phase_gate as quantum
import support_three_patch_cst_carrier_gate as three


HERE = Path(__file__).resolve().parent
JSON_PATH = HERE / "support_gauss_vs_covariance_cap_gate.json"
MD_PATH = HERE / "support_gauss_vs_covariance_cap_gate_result.md"
TOL = 1.0e-9


def max_abs(value):
    array = np.asarray(value)
    return float(np.max(np.abs(array))) if array.size else 0.0


def density(vector):
    vector = np.asarray(vector, dtype=complex)
    return np.outer(vector, vector.conj())


def label_only_group(n):
    states = tuple(np.ndindex((3,) * n))
    lookup = {state: index for index, state in enumerate(states)}
    return tuple(
        tuple(
            lookup[tuple(label_permutation[value] for value in state)]
            for state in states
        )
        for label_permutation in itertools.permutations(range(3))
    )


def point_orbits(group, dimension):
    return three.set_orbits(
        range(dimension), group,
        lambda permutation, point: permutation[point],
    )


def orbit_vector(orbit, dimension):
    vector = np.zeros(dimension, dtype=complex)
    vector[list(orbit)] = 1.0 / math.sqrt(len(orbit))
    return vector


def equality_partition(state):
    return tuple(sorted(collections.Counter(state).values(), reverse=True))


def serializable(value):
    if isinstance(value, dict):
        return {key: serializable(item) for key, item in value.items()}
    if isinstance(value, (list, tuple)):
        return [serializable(item) for item in value]
    if isinstance(value, np.ndarray):
        return serializable(value.tolist())
    if isinstance(value, np.generic):
        return value.item()
    if isinstance(value, complex):
        return [float(value.real), float(value.imag)]
    return value


def main():
    plus = np.ones(3, dtype=complex) / math.sqrt(3.0)
    p_plus = density(plus)
    p_standard = np.eye(3, dtype=complex) - p_plus

    # Existing boundary Q is an equivariant transport map H_history tensor H3
    # -> H3.  Naturality holds on both irreducible qutrit sectors.
    omega = np.ones(4, dtype=complex) / 2.0
    q = np.kron(omega.conj().reshape(1, 4), np.eye(3))
    q_shape = list(q.shape)
    q_coisometry_residual = max_abs(q @ q.conj().T - np.eye(3))
    q_naturality_residual = max(
        max_abs(
            q @ np.kron(np.eye(4), operator) - operator @ q
        )
        for operator in quantum.LABEL_OPERATORS
    )
    q_trivial_intertwiner_residual = max_abs(
        q @ np.kron(np.eye(4), p_plus) - p_plus @ q
    )
    q_standard_intertwiner_residual = max_abs(
        q @ np.kron(np.eye(4), p_standard) - p_standard @ q
    )
    assert q_shape == [3, 12]
    assert q_coisometry_residual < TOL
    assert q_naturality_residual < TOL
    assert q_trivial_intertwiner_residual < TOL
    assert q_standard_intertwiner_residual < TOL

    # A standard-sector state passes the current cap exactly.
    sigma_standard = p_standard / 2.0
    history_kernel = density(omega)
    post_standard = q @ np.kron(history_kernel, sigma_standard) @ q.conj().T
    post_standard /= np.trace(post_standard)
    standard_cap_residual = max_abs(post_standard - sigma_standard)
    assert standard_cap_residual < TOL

    # A genuinely scalar amplitude cap H3 -> C must be an invariant covector.
    # Hom_S3(H3,C) is one dimensional and spanned by <+|.
    epsilon = plus.conj().reshape(1, 3)
    epsilon_invariance_residual = max(
        max_abs(epsilon @ operator - epsilon)
        for operator in quantum.LABEL_OPERATORS
    )
    epsilon_standard_annihilation = max_abs(epsilon @ p_standard)
    epsilon_trivial_norm = float(np.linalg.norm(epsilon @ p_plus))
    assert epsilon_invariance_residual < TOL
    assert epsilon_standard_annihilation < TOL
    assert abs(epsilon_trivial_norm - 1.0) < TOL

    scalar_cap_rows = []
    for s in (0.0, 1.0 / 3.0, 0.71, 1.0):
        sigma = quantum.family_state(s)
        probability = float((epsilon @ sigma @ epsilon.conj().T)[0, 0].real)
        scalar_cap_rows.append({
            "s": s,
            "scalar_cap_probability": probability,
            "residual_from_s": abs(probability - s),
        })
        assert abs(probability - s) < TOL

    # Positive normalized states on the invariant observable algebra are much
    # less restrictive: omega_s(a P+ + b Pstd)=s a+(1-s)b for every s.
    functional_rows = []
    for s in (0.0, 1.0 / 3.0, 0.71, 1.0):
        rho = quantum.family_state(s)
        functional_rows.append({
            "s": s,
            "omega_identity": float(np.trace(rho).real),
            "omega_P_trivial": float(np.trace(rho @ p_plus).real),
            "omega_P_standard": float(np.trace(rho @ p_standard).real),
            "minimum_density_eigenvalue": float(
                np.min(np.linalg.eigvalsh(rho))
            ),
        })
    assert all(
        abs(row["omega_identity"] - 1.0) < TOL
        and row["minimum_density_eigenvalue"] > -TOL
        for row in functional_rows
    )

    # Count scalar cap rays invariant under label S3 alone, and under both
    # label S3 and top refoliation/permutation S_n.  The latter are normalized
    # equality-partition orbit sums and cease to be unique from n=2 onward.
    cap_space_rows = []
    product_group_orbits = {}
    for n in range(1, 5):
        dimension = 3 ** n
        label_group = label_only_group(n)
        product_group = quantum.canonical_group(n)
        label_orbits = point_orbits(label_group, dimension)
        product_orbits = point_orbits(product_group, dimension)
        product_group_orbits[n] = product_orbits
        cap_space_rows.append({
            "n": n,
            "label_singlet_subspace_dimension": len(label_orbits),
            "label_and_top_refoliation_invariant_dimension": len(product_orbits),
            "equality_partition_orbit_sizes": sorted(
                len(orbit) for orbit in product_orbits
            ),
        })
    assert [row["label_singlet_subspace_dimension"] for row in cap_space_rows] == [
        1, 2, 5, 14
    ]
    assert [
        row["label_and_top_refoliation_invariant_dimension"]
        for row in cap_space_rows
    ] == [1, 2, 3, 4]

    # Three-top explicit cap basis and the product positive-cone cap.
    n = 3
    dimension = 27
    states = tuple(np.ndindex((3, 3, 3)))
    orbit_rows = []
    orbit_vectors = []
    for orbit in product_group_orbits[n]:
        partitions = {
            equality_partition(states[index]) for index in orbit
        }
        assert len(partitions) == 1
        vector = orbit_vector(orbit, dimension)
        orbit_vectors.append(vector)
        orbit_rows.append({
            "equality_partition": list(partitions.pop()),
            "orbit_size": len(orbit),
        })
    product_plus = quantum.kron_power(p_plus, 3)
    product_plus_vector = quantum.kron_power(plus.reshape(-1, 1), 3).reshape(-1)
    product_coordinates = [
        float(abs(np.vdot(vector, product_plus_vector)) ** 2)
        for vector in orbit_vectors
    ]
    orbit_basis_gram = np.asarray([
        [np.vdot(left, right) for right in orbit_vectors]
        for left in orbit_vectors
    ])
    product_reconstruction = sum(
        (np.vdot(vector, product_plus_vector) * vector
         for vector in orbit_vectors),
        np.zeros(dimension, dtype=complex),
    )
    product_reconstruction_residual = max_abs(
        product_reconstruction - product_plus_vector
    )
    assert max_abs(orbit_basis_gram - np.eye(3)) < TOL
    assert product_reconstruction_residual < TOL
    assert abs(sum(product_coordinates) - 1.0) < TOL

    # Strict monoidality would select epsilon_n=<+|^tensor n, but it is not a
    # consequence of invariance: all equality-orbit covectors are separately
    # invariant.  Test their residuals directly.
    three_group_operators = tuple(
        quantum.permutation_matrix(permutation)
        for permutation in quantum.canonical_group(3)
    )
    alternative_invariance_residual = max(
        max_abs(vector.conj() @ operator - vector.conj())
        for vector in orbit_vectors
        for operator in three_group_operators
    )
    assert alternative_invariance_residual < TOL

    with (HERE / "support_completed_carrier_commutant_gate.json").open() as handle:
        completed = json.load(handle)
    with (HERE / "bond2_cap_covariance_gate.json").open() as handle:
        bond_cap = json.load(handle)
    assert completed["reachability"][
        "Kt_sector_internal_factorization_residual"
    ] < TOL

    result = {
        "experiment": "Gauss-singlet quotient versus cap/refoliation covariance",
        "verdict": (
            "existing cap/refoliation naturality is equivariant transport, not "
            "scalar closure, and preserves the standard S3 sector exactly; a "
            "new scalar cap to the empty boundary projects onto the singlet at "
            "one top, but multi-top label/refoliation-invariant cap spaces are "
            "nonunique unless strict monoidal factorization is added"
        ),
        "premortem": [
            {"check": "1. Analytical test first", "status": "CLEAN",
             "note": "Schur intertwiners and invariant-vector multiplicities decide the gate"},
            {"check": "2. Observable well-defined", "status": "CLEAN",
             "note": "transport caps and scalar empty-boundary caps are kept distinct"},
            {"check": "3. Smuggled assumptions", "status": "FLAG CAUGHT",
             "note": "the existing cap effect is not reinterpreted as a scalar amplitude cap"},
            {"check": "4. Physical vs artifact", "status": "CLEAN",
             "note": "all residuals are representation and orbit invariants"},
            {"check": "5. Effect size", "status": "CLEAN",
             "note": "the standard sector survives existing caps with zero residual"},
            {"check": "6. Simplest alternative", "status": "CLEAN",
             "note": "equivariant identity transport explains naturality without a Gauss law"},
            {"check": "7. Falsifiability", "status": "CLEAN",
             "note": "annihilation of P_standard by existing Q or a unique multi-top invariant cap would reverse the conclusion"},
        ],
        "existing_cap_classification": {
            "Q_shape": q_shape,
            "Q_output_is_scalar": False,
            "Q_coisometry_residual": q_coisometry_residual,
            "Q_S3_naturality_residual": q_naturality_residual,
            "Q_trivial_sector_intertwiner_residual": q_trivial_intertwiner_residual,
            "Q_standard_sector_intertwiner_residual": q_standard_intertwiner_residual,
            "standard_state_conditioned_cap_residual": standard_cap_residual,
            "Kt_cap_internal_factorization_residual": completed["reachability"][
                "Kt_sector_internal_factorization_residual"
            ],
            "bond2_cap_interpretation": bond_cap.get("verdict", (
                "positive/covariant at a chosen cap; final-boundary reading"
            )),
            "consequence": "naturality preserves irreps; it does not select one",
        },
        "new_scalar_empty_boundary_cap": {
            "formula": "epsilon=<+|",
            "Hom_S3_H3_to_C_dimension": 1,
            "invariance_residual": epsilon_invariance_residual,
            "P_standard_annihilation_residual": epsilon_standard_annihilation,
            "P_trivial_norm": epsilon_trivial_norm,
            "sigma_s_probabilities": scalar_cap_rows,
            "would_select_s1_if_required_deterministic": True,
            "exists_in_current_cap_family": False,
        },
        "positive_invariant_algebra_states": {
            "formula": "omega_s(aP+ + bPstd)=s a+(1-s)b",
            "rows": functional_rows,
            "naturality_selects_s": False,
        },
        "multi_top_scalar_cap_spaces": {
            "rows": cap_space_rows,
            "three_top_orbit_caps": orbit_rows,
            "three_top_product_cone_orbit_probabilities": product_coordinates,
            "product_cone_reconstruction_residual": product_reconstruction_residual,
            "alternative_cap_invariance_residual": alternative_invariance_residual,
            "refoliation_and_label_symmetry_select_unique_cap_for_n_ge_2": False,
            "strict_monoidal_cap_family": "epsilon_n=<+|^tensor n",
            "strict_monoidality_currently_derived": False,
        },
        "decision": {
            "existing_cap_naturality_demands_singlet_quotient": False,
            "standard_sector_passes_existing_caps": True,
            "scalar_one_top_empty_cap_would_select_s1": True,
            "scalar_empty_cap_is_existing_structure": False,
            "multi_top_refoliation_invariance_makes_scalar_cap_unique": False,
            "monoidal_factorization_would_select_product_singlet": True,
            "monoidal_factorization_is_currently_derived": False,
            "s1_derived": False,
            "remaining_state_freedom_is_irreducible_under_current_axioms": True,
        },
    }

    JSON_PATH.write_text(json.dumps(serializable(result), indent=2) + "\n")

    md = fr"""# Gauss quotient versus cap/refoliation covariance

## Verdict

**Existing cap/refoliation naturality does not demand a singlet Hilbert-space
quotient and does not derive `s=1`.**

The current boundary map has shape `{q_shape[0]} x {q_shape[1]}`:

\[
 Q=\langle\Omega_4|\otimes I_3:
 \mathcal H_{{\rm history}}\otimes\mathbb C^3\longrightarrow\mathbb C^3.
\]

It is an equivariant transport map, not a cap from the qutrit to the empty
boundary.  Its `S3` naturality residual is `{q_naturality_residual:.3e}`, and
it intertwines both `P_+` and `P_perp` exactly.  A state wholly in the standard
sector passes conditioning with residual `{standard_cap_residual:.3e}`.

Thus the most economical explanation wins: naturality follows because the
map is identity on the internal representation.  No Gauss law is needed.

## What a true scalar cap would do

A scalar amplitude cap

\[
 \epsilon:\mathbb C^3\to\mathbb C,
 \qquad \epsilon U_g=\epsilon,
\]

is unique up to scale at one top:

\[
 \epsilon=\langle+|.
\]

It annihilates the standard sector and gives cap probability `s` on
`sigma_s`.  Requiring this cap to occur deterministically would indeed force
`s=1`.  But no existing `Q`, `K_t`, or cap has scalar output on the internal
qutrit.  Adding `epsilon` is precisely the extra final-closure/Gauss input the
gate was supposed to test, not something naturality has already supplied.

Positive evaluation states on the invariant algebra are different.  Every

\[
 \omega_s(aP_+ + bP_\perp)=sa+(1-s)b,
 \qquad 0\le s\le1,
\]

is normalized and positive.  Algebraic covariance therefore leaves `s` free.

## Refoliation symmetry does not restore uniqueness

The dimensions of scalar invariant-cap spaces are

| tops `n` | label-singlet dimension | label + top-refoliation invariant dimension |
|---:|---:|---:|
| 1 | 1 | 1 |
| 2 | 2 | 2 |
| 3 | 5 | 3 |
| 4 | 14 | 4 |

At three tops the three refoliation-invariant cap rays are the normalized
sums over the all-equal, exactly-two-equal, and all-distinct basis states.
The coherent product cap `|+>^tensor3` is one particular superposition of
these rays, with squared orbit weights `{product_coordinates}`.  Every orbit
ray is separately invariant to residual `{alternative_invariance_residual:.3e}`.

Strict monoidality,

```text
epsilon_n = <+|^tensor n,
```

would select the coherent product family.  It is not implied by the present
caps, especially because the tops share a causal base rather than forming
independent disconnected components.

## Decision

The proposed last route to deriving `s=1` fails under the frozen axioms:

```text
existing cap naturality      -> equivariant transport of every irrep
new scalar one-top cap       -> singlet projection
symmetry at multiple tops    -> several invariant scalar cap rays
strict monoidal scalar caps  -> coherent product, but new factorization law
```

The internal phase is therefore genuine global state data in the current
theory.  Further attempts to select it by renaming an existing cap would be
circular.  The scientifically honest next step is to package the model with
`[sigma] in D3/S3` as its boundary-state input and turn to predictions that
vary across that phase space.

No scalar cap, Gauss constraint, or monoidal factorization axiom was added.
"""
    MD_PATH.write_text(md)
    print(json.dumps(serializable(result), indent=2))


if __name__ == "__main__":
    main()
