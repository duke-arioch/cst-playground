"""Quantum-exchangeable phase classification for the collective CST qutrits.

The three-top causal commutant is 4 C + 3 M3.  Before applying quantum de
Finetti, this gate verifies that its actual causal action is exactly the
canonical simultaneous-label S3 times top-permutation S3 action.  It then:

* constructs the invariant commutant tower through four tops;
* verifies partial-trace closure and an explicit product-orbit extension;
* classifies invariant infinite exchangeable extreme phases as S3 orbits of
  one qutrit density matrix sigma;
* separates gauge-invariant tail clustering from raw-frame clustering; and
* identifies the one-parameter unbroken-S3 coherent family hidden behind the
  single classical equality point U3.

No state-selection principle is introduced.
"""

from __future__ import annotations

import itertools
import json
import math
from pathlib import Path

import numpy as np

import support_AFG_collective_evaluation_state_gate as collective
import support_three_patch_cst_carrier_gate as three


HERE = Path(__file__).resolve().parent
JSON_PATH = HERE / "support_quantum_exchangeable_phase_gate.json"
MD_PATH = HERE / "support_quantum_exchangeable_phase_gate_result.md"
TOL = 1.0e-9


def max_abs(value):
    array = np.asarray(value)
    return float(np.max(np.abs(array))) if array.size else 0.0


def canonical_group(n):
    states = tuple(np.ndindex((3,) * n))
    lookup = {state: index for index, state in enumerate(states)}
    group = []
    for label_permutation in itertools.permutations(range(3)):
        for site_permutation in itertools.permutations(range(n)):
            group.append(tuple(
                lookup[tuple(
                    label_permutation[state[site_permutation[site]]]
                    for site in range(n)
                )]
                for state in states
            ))
    return tuple(sorted(set(group)))


def permutation_matrix(permutation):
    dimension = len(permutation)
    matrix = np.zeros((dimension, dimension), dtype=complex)
    matrix[permutation, np.arange(dimension)] = 1.0
    return matrix


def label_operators():
    return tuple(
        permutation_matrix(permutation)
        for permutation in itertools.permutations(range(3))
    )


LABEL_OPERATORS = label_operators()


def kron_power(matrix, n):
    result = np.asarray([[1.0 + 0.0j]])
    for _ in range(n):
        result = np.kron(result, matrix)
    return result


def orbit_phase(sigma, n):
    return sum(
        (kron_power(operator @ sigma @ operator.conj().T, n)
         for operator in LABEL_OPERATORS),
        np.zeros((3 ** n, 3 ** n), dtype=complex),
    ) / len(LABEL_OPERATORS)


def partial_trace_last(matrix, n):
    parent = 3 ** (n - 1)
    reshaped = np.asarray(matrix).reshape(parent, 3, parent, 3)
    return np.trace(reshaped, axis1=1, axis2=3)


def hs_projection(matrix, basis):
    return sum(
        (np.vdot(element, matrix) * element for element in basis),
        np.zeros_like(matrix, dtype=complex),
    )


def trace_distance(left, right):
    delta = (left - right + (left - right).conj().T) / 2.0
    return float(np.sum(np.abs(np.linalg.eigvalsh(delta))) / 2.0)


def raw_orbit_variance(sigma, observable):
    values = np.asarray([
        np.trace(
            operator @ sigma @ operator.conj().T @ observable
        ).real
        for operator in LABEL_OPERATORS
    ])
    return float(np.mean(values)), float(np.var(values))


def entropy(eigenvalues):
    return float(-sum(
        value * math.log(value)
        for value in eigenvalues if value > TOL
    ))


def random_density(rng):
    matrix = rng.normal(size=(3, 3)) + 1.0j * rng.normal(size=(3, 3))
    positive = matrix @ matrix.conj().T
    return positive / np.trace(positive)


def family_state(s):
    p_plus = np.ones((3, 3), dtype=complex) / 3.0
    p_standard = np.eye(3) - p_plus
    return s * p_plus + (1.0 - s) * p_standard / 2.0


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
    _, actual_three_group, _, actual_three_basis = collective.groups_and_basis()
    canonical_three_group = canonical_group(3)
    assert set(actual_three_group) == set(canonical_three_group)
    assert len(actual_three_basis) == 31

    groups = {n: canonical_group(n) for n in range(1, 5)}
    bases = {
        n: three.commutant_basis(groups[n], dimension=3 ** n)
        for n in range(1, 5)
    }
    dimensions = {n: len(bases[n]) for n in bases}
    assert dimensions == {1: 2, 2: 10, 3: 31, 4: 90}

    partial_trace_residuals = {}
    for n in range(2, 5):
        residual = max(
            max_abs(
                partial_trace_last(element, n)
                - hs_projection(partial_trace_last(element, n), bases[n - 1])
            )
            for element in bases[n]
        )
        partial_trace_residuals[f"A{n}_to_A{n-1}"] = residual
        assert residual < TOL

    # A full-rank coherent control with a six-element label orbit.
    seed_matrix = np.asarray([
        [1.0, 0.20 + 0.10j, -0.10],
        [0.30, 0.80, 0.15 - 0.20j],
        [0.10j, -0.25, 0.65],
    ], dtype=complex)
    generic_sigma = seed_matrix @ seed_matrix.conj().T
    generic_sigma /= np.trace(generic_sigma)
    generic_orbit = {
        tuple(np.round(
            (operator @ generic_sigma @ operator.conj().T).reshape(-1), 12
        ))
        for operator in LABEL_OPERATORS
    }
    assert len(generic_orbit) == 6

    phase_states = {n: orbit_phase(generic_sigma, n) for n in range(1, 5)}
    phase_projection_residuals = {
        n: max_abs(phase_states[n] - hs_projection(phase_states[n], bases[n]))
        for n in phase_states
    }
    phase_consistency_residuals = {
        f"rho{n}_to_rho{n-1}": max_abs(
            partial_trace_last(phase_states[n], n) - phase_states[n - 1]
        )
        for n in range(2, 5)
    }
    assert max(phase_projection_residuals.values()) < TOL
    assert max(phase_consistency_residuals.values()) < TOL

    # Invariant and raw controls. P_plus is a physical label-invariant read;
    # P0 and X01 use a named decoration frame.
    p_plus = np.ones((3, 3), dtype=complex) / 3.0
    p0 = np.diag([1.0, 0.0, 0.0]).astype(complex)
    x01 = np.zeros((3, 3), dtype=complex)
    x01[0, 1] = x01[1, 0] = 0.5
    invariant_mean, invariant_variance = raw_orbit_variance(
        generic_sigma, p_plus
    )
    p0_mean, p0_variance = raw_orbit_variance(generic_sigma, p0)
    x01_mean, x01_variance = raw_orbit_variance(generic_sigma, x01)
    assert invariant_variance < TOL
    assert p0_variance > TOL
    assert x01_variance > TOL

    # Full affine-hull test for restrictions of infinitely exchangeable
    # phases.  A full rank does not mean every covariant state extends; it
    # means extendibility imposes nonlinear, not affine, restrictions at n=3.
    rng = np.random.default_rng(20260828)
    extendible_states = [orbit_phase(np.eye(3) / 3.0, 3)]
    extendible_states.extend(
        orbit_phase(random_density(rng), 3) for _ in range(96)
    )
    coordinates = np.asarray([
        [np.vdot(element, rho) for element in bases[3]]
        for rho in extendible_states
    ])
    extendible_affine_rank, extendible_singular = collective.real_affine_rank(
        coordinates
    )
    assert extendible_affine_rank == 30

    # The complete unbroken-label family.  All states have uniform diagonal,
    # hence the same classical equality point U3, but their invariant P_plus
    # expectation, purity, entropy, and coherent n-top state differ.
    family_rows = []
    family_three_states = {}
    for name, s in (("standard", 0.0), ("maximally_mixed", 1.0 / 3.0),
                    ("coherent_uniform", 1.0)):
        sigma = family_state(s)
        commutator = max(
            max_abs(sigma @ operator - operator @ sigma)
            for operator in LABEL_OPERATORS
        )
        diagonal_residual = max_abs(np.diag(sigma).real - np.ones(3) / 3.0)
        eigenvalues = np.linalg.eigvalsh(sigma)
        raw_p0 = raw_orbit_variance(sigma, p0)[1]
        raw_x01 = raw_orbit_variance(sigma, x01)[1]
        rho3 = orbit_phase(sigma, 3)
        family_three_states[name] = rho3
        family_rows.append({
            "name": name,
            "s": s,
            "eigenvalues": [float(value) for value in eigenvalues],
            "purity": float(np.trace(sigma @ sigma).real),
            "entropy_nats": entropy(eigenvalues),
            "off_diagonal_entry": float(sigma[0, 1].real),
            "P_plus_expectation": float(np.trace(sigma @ p_plus).real),
            "label_commutator_residual": commutator,
            "uniform_diagonal_residual": diagonal_residual,
            "classical_x": 1.0 / 3.0,
            "classical_z": 1.0 / 9.0,
            "raw_P0_tail_variance": raw_p0,
            "raw_X01_tail_variance": raw_x01,
            "three_top_algebra_projection_residual": max_abs(
                rho3 - hs_projection(rho3, bases[3])
            ),
        })
        assert commutator < TOL
        assert diagonal_residual < TOL
        assert raw_p0 < TOL and raw_x01 < TOL

    family_distances = {
        "maximally_mixed--coherent_uniform": trace_distance(
            family_three_states["maximally_mixed"],
            family_three_states["coherent_uniform"],
        ),
        "standard--maximally_mixed": trace_distance(
            family_three_states["standard"],
            family_three_states["maximally_mixed"],
        ),
        "standard--coherent_uniform": trace_distance(
            family_three_states["standard"],
            family_three_states["coherent_uniform"],
        ),
    }
    assert min(family_distances.values()) > 0.1

    result = {
        "experiment": "quantum exchangeable collective-phase classification",
        "verdict": (
            "the collective algebra is an exact exchangeable-qutrit commutant "
            "tower; infinite extremal invariant phases are parameterized by "
            "D_3/S3 (eight real dimensions), while even unbroken label symmetry "
            "leaves a one-parameter unbroken-symmetry family inside the "
            "six-dimensional coherent fibre above the classical U3 point"
        ),
        "premortem": [
            {"check": "1. Analytical test first", "status": "CLEAN",
             "note": "the actual and canonical finite permutation groups are compared exactly"},
            {"check": "2. Observable well-defined", "status": "CLEAN",
             "note": "commutant reads are physical; named-frame reads are controls"},
            {"check": "3. Smuggled assumptions", "status": "CLEAN",
             "note": "repeatable full-top exchangeability is classified, not made dynamical"},
            {"check": "4. Physical vs artifact", "status": "CLEAN",
             "note": "group actions, partial traces, and state extensions are order independent"},
            {"check": "5. Effect size", "status": "CLEAN",
             "note": "dimensions and residuals are exact or machine precision"},
            {"check": "6. Simplest alternative", "status": "CLEAN",
             "note": "global boundary-state freedom is the explicit null explanation"},
            {"check": "7. Falsifiability", "status": "CLEAN",
             "note": "group mismatch or failure of partial-trace closure would reject the classification"},
        ],
        "tower_license": {
            "actual_three_top_group_order": len(actual_three_group),
            "canonical_S3_label_x_S3_top_order": len(canonical_three_group),
            "actual_equals_canonical": True,
            "three_top_commutant_dimension": len(actual_three_basis),
            "three_top_wedderburn_algebra": "4 C + 3 M3(C)",
            "commutant_dimensions_n1_to_n4": dimensions,
            "partial_trace_closure_residuals": partial_trace_residuals,
        },
        "quantum_de_finetti_classification": {
            "general_sequence": "rho_n=int sigma^tensor(n) dmu(sigma)",
            "label_covariance": "mu is invariant under sigma -> P_g sigma P_g^*",
            "extreme_invariant_sequence": (
                "uniform measure on one finite S3 orbit of sigma"
            ),
            "phase_space": "D_3/S3",
            "phase_space_real_dimension": 8,
            "classical_diagonal_shadow": "Delta_2/S3",
            "classical_shadow_dimension": 2,
            "generic_coherent_fiber_dimension": 6,
            "gauge_invariant_tail_clustering": True,
            "raw_frame_tail_clustering": (
                "iff sigma commutes with every label permutation"
            ),
        },
        "explicit_generic_phase": {
            "label_orbit_size": len(generic_orbit),
            "minimum_sigma_eigenvalue": float(
                np.min(np.linalg.eigvalsh(generic_sigma))
            ),
            "phase_projection_residuals": phase_projection_residuals,
            "phase_consistency_residuals": phase_consistency_residuals,
            "invariant_P_plus_mean": invariant_mean,
            "invariant_P_plus_tail_variance": invariant_variance,
            "raw_P0_mean": p0_mean,
            "raw_P0_tail_variance": p0_variance,
            "raw_X01_mean": x01_mean,
            "raw_X01_tail_variance": x01_variance,
        },
        "finite_three_top_extendible_set": {
            "sample_count": len(extendible_states),
            "affine_rank": extendible_affine_rank,
            "full_covariant_state_affine_dimension": 30,
            "smallest_kept_singular_value": float(
                extendible_singular[extendible_affine_rank - 1]
            ),
            "largest_rejected_singular_value": float(
                extendible_singular[extendible_affine_rank]
                if len(extendible_singular) > extendible_affine_rank else 0.0
            ),
            "interpretation": (
                "infinite extendibility has full affine hull at three tops; "
                "its restrictions are nonlinear positivity/separability constraints"
            ),
        },
        "unbroken_S3_family": {
            "formula": "sigma_s=s P_trivial + (1-s) P_standard/2, 0<=s<=1",
            "matrix_diagonal": "1/3",
            "matrix_off_diagonal": "(3s-1)/6",
            "eigenvalues": "s,(1-s)/2,(1-s)/2",
            "classical_equality_shadow": "U3=(1/3,1/9) for every s",
            "full_U3_coherent_fiber_real_dimension": 6,
            "rows": family_rows,
            "three_top_trace_distances": family_distances,
        },
        "decision": {
            "quantum_exchangeable_tower_licensed": True,
            "exchangeability_selects_unique_quantum_state": False,
            "gauge_invariant_tail_clustering_selects_unique_phase": False,
            "unbroken_label_symmetry_selects_unique_phase": False,
            "classical_U3_specifies_unique_quantum_state": False,
            "maximum_entropy_selects_s_one_third_but_is_new_state_input": True,
            "purity_selects_s_one_but_is_new_state_input": True,
            "new_state_axiom_installed": False,
        },
    }

    JSON_PATH.write_text(json.dumps(serializable(result), indent=2) + "\n")

    md = fr"""# Quantum-exchangeable collective-phase gate

## Verdict

**The coherent extension tower exists, but it enlarges rather than closes the
cosmological state freedom.**

The actual 36-element causal action on the three top qutrits is exactly the
canonical `S3_label x S3_top` action, not merely an isomorphic group with a
matching dimension.  Its commutant is the certified

```text
4 C + 3 M3(C)
```

algebra.  Repeating the full top gives commutant dimensions

```text
n=1: 2,  n=2: 10,  n=3: 31,  n=4: 90.
```

Every partial trace `A_(n+1) -> A_n` closes; the worst basis residual is
`{max(partial_trace_residuals.values()):.3e}`.  An explicit generic coherent
phase extends from one through four tops with consistency residual
`{max(phase_consistency_residuals.values()):.3e}`.  Quantum de Finetti is
therefore licensed on this repeated-top branch.

## Phase classification

Every infinite exchangeable qutrit sequence has

\[
 \rho_n=\int \sigma^{{\otimes n}}\,d\mu(\sigma).
\]

Simultaneous causal-label covariance makes `mu` invariant under
`sigma -> P_g sigma P_g^*`.  The extreme invariant sequences are uniform
measures on one finite `S3` orbit of a density matrix `sigma`:

\[
 \Omega_\sigma^{{(n)}}={{1\over6}}\sum_{{g\in S_3}}
 (P_g\sigma P_g^*)^{{\otimes n}}.
\]

Consequently the coherent extremal phase space is

```text
D_3 / S3,  real dimension 8,
```

not the two-dimensional classical space `Delta_2/S3`.  Taking the diagonal
of `sigma` gives the previous classical phase; the generic coherent fibre has
six additional real coordinates.

Gauge-invariant block observables cluster in every orbit phase.  A named-frame
observable instead has a persistent connected correlator equal to its
variance around the label orbit.  The generic witness gives

```text
Var_orbit(P0)  = {p0_variance:.9f}
Var_orbit(X01) = {x01_variance:.9f}
```

while the invariant `P_trivial` read has variance
`{invariant_variance:.3e}`.  Thus physical tail clustering still classifies
extreme orbit phases without selecting one.

## The coherent family hidden behind U3

Requiring even the *raw* label frame to cluster forces `sigma` to commute
with all `S3` label permutations.  It does **not** force `sigma=I/3`.  The
complete fixed family is

\[
 \sigma_s=sP_+ + {{1-s\over2}}P_\perp,\qquad 0\le s\le1,
\]

with eigenvalues `s,(1-s)/2,(1-s)/2`, diagonal entries `1/3`, and off-diagonal
entries `(3s-1)/6`.  Every member therefore has precisely the same classical
equality shadow

```text
U3 = (x,z) = (1/3,1/9).
```

But they are physically distinct under the invariant projector `P_+`, whose
expectation is `s`:

| state | `s` | purity | entropy (nats) | off diagonal |
|---|---:|---:|---:|---:|
| standard-sector mixed | 0 | 1/2 | log 2 | -1/6 |
| maximally mixed | 1/3 | 1/3 | log 3 | 0 |
| coherent uniform | 1 | 1 | 0 | 1/3 |

The earlier `I/27` independent-uniform state is the `s=1/3` product phase.
The earlier coherent uniform vector is the `s=1` product phase.  Their
three-top trace distance is
`{family_distances['maximally_mixed--coherent_uniform']:.6f}`, despite their
identical `(x,z)` data.

## What infinite extendibility accomplishes

Ninety-seven deterministic positive controls from infinite product-orbit
phases span affine rank `{extendible_affine_rank}` inside the 30-dimensional
three-top covariant state space.  Infinite extendibility can still impose
nonlinear separability/positivity restrictions, but it supplies no affine
state-coordinate contraction at three tops.

So the state-selection hierarchy is now exact:

```text
exchangeability + causal covariance   -> D3/S3 extremal phases (8D)
physical invariant tail clustering    -> one orbit phase, still 8D
classical U3 equality data             -> coherent fibre (6D)
unbroken raw label frame               -> sigma_s family (1D)
maximum entropy                        -> s=1/3, new state premise
purity/coherent vacuum                 -> s=1,   new state premise.
```

No current append, cap, covariance, or clustering law chooses between the
last two familiar states.  The old claim that `U3` names a quantum state must
therefore be softened: it names a classical equality shadow.

Scope: this theorem concerns the repeatable full-top qutrit tower over the
fixed causal base.  Its tail notion is exchangeable ergodicity, not a
large-spacetime-distance cluster limit, and it does not create bulk quantum
backreaction.

No new state axiom was installed.
"""
    MD_PATH.write_text(md)
    print(json.dumps(serializable(result), indent=2))


if __name__ == "__main__":
    main()
