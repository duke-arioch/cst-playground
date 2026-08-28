"""Operational phase-response ledger for the exchangeable CST qutrit.

The append/cap laws leave an extremal boundary phase [sigma] in D3/S3.
This gate asks which *already licensed invariant boundary observables* can
distinguish such phases.  Raw matrix entries, named-label projectors, added
pointers, and scalar empty-boundary caps are kept out of the intrinsic
prediction set.
"""

from __future__ import annotations

import itertools
import json
import math
from pathlib import Path

import numpy as np

import support_quantum_exchangeable_phase_gate as quantum


HERE = Path(__file__).resolve().parent
JSON_PATH = HERE / "support_phase_response_ledger.json"
MD_PATH = HERE / "support_phase_response_ledger_result.md"
TOL = 1.0e-9


def max_abs(value):
    array = np.asarray(value)
    return float(np.max(np.abs(array))) if array.size else 0.0


def density(vector):
    vector = np.asarray(vector, dtype=complex)
    return np.outer(vector, vector.conj())


def expectation(state, observable):
    value = np.trace(state @ observable)
    assert abs(value.imag) < 100 * TOL
    return float(value.real)


def traceless_hermitian_basis():
    """Hilbert--Schmidt orthonormal basis for traceless Hermitian 3x3 matrices."""
    eye = np.eye(3, dtype=complex)
    basis = [
        np.diag([1.0, -1.0, 0.0]) / math.sqrt(2.0),
        np.diag([1.0, 1.0, -2.0]) / math.sqrt(6.0),
    ]
    for left, right in itertools.combinations(range(3), 2):
        ket_left = eye[:, left]
        ket_right = eye[:, right]
        matrix_unit = np.outer(ket_left, ket_right)
        transpose_unit = np.outer(ket_right, ket_left)
        basis.append((matrix_unit + transpose_unit) / math.sqrt(2.0))
        basis.append((-1.0j * matrix_unit + 1.0j * transpose_unit) / math.sqrt(2.0))
    gram = np.asarray([[np.vdot(a, b) for b in basis] for a in basis])
    assert max_abs(gram - np.eye(8)) < TOL
    return tuple(basis)


def response_jacobian(sigma, n, basis, epsilon=1.0e-6):
    columns = []
    for direction in basis:
        plus = quantum.orbit_phase(sigma + epsilon * direction, n)
        minus = quantum.orbit_phase(sigma - epsilon * direction, n)
        derivative = (plus - minus) / (2.0 * epsilon)
        columns.append(derivative.reshape(-1))
    complex_jacobian = np.stack(columns, axis=1)
    return np.concatenate([complex_jacobian.real, complex_jacobian.imag], axis=0)


def basis_permutation(n, site_map):
    states = tuple(np.ndindex((3,) * n))
    lookup = {state: index for index, state in enumerate(states)}
    permutation = tuple(
        lookup[tuple(state[site_map[index]] for index in range(n))]
        for state in states
    )
    return quantum.permutation_matrix(permutation)


def equality_projector(n):
    diagonal = np.asarray([
        float(len(set(state)) == 1) for state in np.ndindex((3,) * n)
    ])
    return np.diag(diagonal).astype(complex)


def positive_projector(matrix, threshold=1.0e-10):
    hermitian = (matrix + matrix.conj().T) / 2.0
    values, vectors = np.linalg.eigh(hermitian)
    selected = vectors[:, values > threshold]
    if selected.shape[1] == 0:
        return np.zeros_like(matrix), values
    return selected @ selected.conj().T, values


def minimum_orbit_trace_distance(left, right):
    return min(
        quantum.trace_distance(
            left, operator @ right @ operator.conj().T
        )
        for operator in quantum.LABEL_OPERATORS
    )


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
    basis = traceless_hermitian_basis()

    seed = np.asarray([
        [1.0, 0.20 + 0.10j, -0.10],
        [0.30, 0.80, 0.15 - 0.20j],
        [0.10j, -0.25, 0.65],
    ], dtype=complex)
    generic_sigma = seed @ seed.conj().T
    generic_sigma /= np.trace(generic_sigma)
    assert np.min(np.linalg.eigvalsh(generic_sigma)) > 0.1

    # Generic local identifiability of the orbit phase from the complete
    # invariant response at n tops.  Since orbit twirling makes rho_n itself
    # invariant, flattening rho_n tests the full lawful commutant response.
    rank_rows = []
    jacobians = {}
    for n in range(1, 4):
        jacobian = response_jacobian(generic_sigma, n, basis)
        singular_values = np.linalg.svd(jacobian, compute_uv=False)
        rank = int(np.linalg.matrix_rank(jacobian, tol=1.0e-8))
        jacobians[n] = jacobian
        rank_rows.append({
            "tops": n,
            "generic_differential_rank": rank,
            "phase_dimension": 8,
            "singular_values": singular_values,
        })
    assert [row["generic_differential_rank"] for row in rank_rows] == [1, 7, 8]

    # Seed-independence control for the generic-rank statement.
    rng = np.random.default_rng(20260828)
    rank_control_rows = []
    for control_index in range(12):
        control_sigma = quantum.random_density(rng)
        ranks = []
        kept_singular_values = []
        for n, expected_rank in ((1, 1), (2, 7), (3, 8)):
            control_jacobian = response_jacobian(control_sigma, n, basis)
            singular_values = np.linalg.svd(control_jacobian, compute_uv=False)
            rank = int(np.linalg.matrix_rank(control_jacobian, tol=1.0e-8))
            ranks.append(rank)
            kept_singular_values.append(float(singular_values[expected_rank - 1]))
        rank_control_rows.append({
            "control": control_index,
            "minimum_sigma_eigenvalue": float(np.min(np.linalg.eigvalsh(control_sigma))),
            "ranks_n1_n2_n3": ranks,
            "smallest_kept_singular_values_n1_n2_n3": kept_singular_values,
        })
    assert all(row["ranks_n1_n2_n3"] == [1, 7, 8] for row in rank_control_rows)

    # Turn the missing two-top tangent into a concrete blind-pair control.
    # rho_2 is quadratic, so sigma +/- delta*v have exactly matching two-top
    # responses when v lies in the Jacobian kernel at their midpoint.
    _, _, vh = np.linalg.svd(jacobians[2], full_matrices=False)
    null_coefficients = vh[-1]
    null_direction = sum(
        (coefficient * direction
         for coefficient, direction in zip(null_coefficients, basis)),
        np.zeros((3, 3), dtype=complex),
    )
    null_direction /= np.linalg.norm(null_direction)
    null_residual = float(np.linalg.norm(jacobians[2] @ null_coefficients))
    delta = 0.05
    sigma_minus = generic_sigma - delta * null_direction
    sigma_plus = generic_sigma + delta * null_direction
    minimum_blind_eigenvalue = float(min(
        np.min(np.linalg.eigvalsh(sigma_minus)),
        np.min(np.linalg.eigvalsh(sigma_plus)),
    ))
    assert minimum_blind_eigenvalue > TOL

    blind_rows = []
    blind_states = {}
    for n in range(1, 4):
        minus = quantum.orbit_phase(sigma_minus, n)
        plus_state = quantum.orbit_phase(sigma_plus, n)
        blind_states[n] = (minus, plus_state)
        blind_rows.append({
            "tops": n,
            "max_entry_response_difference": max_abs(plus_state - minus),
            "trace_distance": quantum.trace_distance(plus_state, minus),
        })
    assert blind_rows[0]["trace_distance"] < 1.0e-9
    assert blind_rows[1]["trace_distance"] < 1.0e-9
    assert blind_rows[2]["trace_distance"] > 1.0e-4
    blind_orbit_separation = minimum_orbit_trace_distance(sigma_plus, sigma_minus)
    assert blind_orbit_separation > 1.0e-4

    # A constructive lawful three-top witness for the blind pair.  The
    # positive Helstrom projector is in the invariant commutant because its
    # defining state difference is invariant.
    blind_delta3 = blind_states[3][1] - blind_states[3][0]
    helstrom_effect, blind_spectrum = positive_projector(blind_delta3)
    group3 = tuple(
        quantum.permutation_matrix(permutation)
        for permutation in quantum.canonical_group(3)
    )
    helstrom_invariance_residual = max(
        max_abs(operator @ helstrom_effect - helstrom_effect @ operator)
        for operator in group3
    )
    helstrom_response_minus = expectation(blind_states[3][0], helstrom_effect)
    helstrom_response_plus = expectation(blind_states[3][1], helstrom_effect)
    helstrom_gap = helstrom_response_plus - helstrom_response_minus
    assert helstrom_invariance_residual < TOL
    assert abs(helstrom_gap - blind_rows[2]["trace_distance"]) < 1.0e-8

    # Named low-degree invariant observables.
    swap12 = basis_permutation(2, (1, 0))
    equal12 = equality_projector(2)
    equal123 = equality_projector(3)
    cycle123 = basis_permutation(3, (2, 0, 1))
    cycle132 = cycle123.conj().T
    symmetric_cycle = (cycle123 + cycle132) / 2.0
    blind_symmetric_cycle_minus = expectation(blind_states[3][0], symmetric_cycle)
    blind_symmetric_cycle_plus = expectation(blind_states[3][1], symmetric_cycle)
    blind_symmetric_cycle_gap = (
        blind_symmetric_cycle_plus - blind_symmetric_cycle_minus
    )
    assert abs(blind_symmetric_cycle_gap) > 1.0e-5

    observable_invariance = {}
    for name, observable, n in (
        ("P_plus", p_plus, 1),
        ("E_equal_12", equal12, 2),
        ("Swap_12", swap12, 2),
        ("E_equal_123", equal123, 3),
        ("Symmetric_3_cycle", symmetric_cycle, 3),
    ):
        operators = tuple(
            quantum.permutation_matrix(permutation)
            for permutation in quantum.canonical_group(n)
        )
        residual = max(
            max_abs(operator @ observable - observable @ operator)
            for operator in operators
        )
        observable_invariance[name] = residual
        assert residual < TOL

    benchmark_sigmas = {
        "standard_sector": quantum.family_state(0.0),
        "maximally_mixed": quantum.family_state(1.0 / 3.0),
        "coherent_uniform": quantum.family_state(1.0),
        "generic_phase": generic_sigma,
    }
    benchmark_rows = []
    benchmark_states = {}
    for name, sigma in benchmark_sigmas.items():
        rho1 = quantum.orbit_phase(sigma, 1)
        rho2 = quantum.orbit_phase(sigma, 2)
        rho3 = quantum.orbit_phase(sigma, 3)
        benchmark_states[name] = {1: rho1, 2: rho2, 3: rho3}
        benchmark_rows.append({
            "phase": name,
            "P_plus": expectation(rho1, p_plus),
            "pair_equality": expectation(rho2, equal12),
            "swap_purity": expectation(rho2, swap12),
            "triple_equality": expectation(rho3, equal123),
            "symmetric_cycle_Tr_sigma_cubed": expectation(rho3, symmetric_cycle),
            "sigma_minimum_eigenvalue": float(np.min(np.linalg.eigvalsh(sigma))),
        })

    # Check the transparent formulas on the unbroken family.
    unbroken_rows = []
    for s in (0.0, 1.0 / 3.0, 0.71, 1.0):
        sigma = quantum.family_state(s)
        rho1 = quantum.orbit_phase(sigma, 1)
        rho2 = quantum.orbit_phase(sigma, 2)
        rho3 = quantum.orbit_phase(sigma, 3)
        row = {
            "s": s,
            "P_plus": expectation(rho1, p_plus),
            "pair_equality": expectation(rho2, equal12),
            "swap_purity": expectation(rho2, swap12),
            "triple_equality": expectation(rho3, equal123),
            "symmetric_cycle": expectation(rho3, symmetric_cycle),
        }
        row["formula_residuals"] = {
            "P_plus_equals_s": abs(row["P_plus"] - s),
            "pair_equality_equals_one_third": abs(row["pair_equality"] - 1.0 / 3.0),
            "purity": abs(row["swap_purity"] - (s * s + (1.0 - s) ** 2 / 2.0)),
            "triple_equality_equals_one_ninth": abs(row["triple_equality"] - 1.0 / 9.0),
            "cubic": abs(row["symmetric_cycle"] - (s ** 3 + (1.0 - s) ** 3 / 4.0)),
        }
        assert max(row["formula_residuals"].values()) < TOL
        unbroken_rows.append(row)

    distinguishability_rows = []
    for left_name, right_name in itertools.combinations(benchmark_sigmas, 2):
        row = {"left": left_name, "right": right_name}
        for n in range(1, 4):
            distance = quantum.trace_distance(
                benchmark_states[left_name][n], benchmark_states[right_name][n]
            )
            row[f"trace_distance_n{n}"] = distance
            row[f"optimal_equal_prior_success_n{n}"] = (1.0 + distance) / 2.0
        distinguishability_rows.append(row)

    with (HERE / "support_completed_carrier_commutant_gate.json").open() as handle:
        completed = json.load(handle)
    internal_factorization_residual = completed["reachability"][
        "Kt_sector_internal_factorization_residual"
    ]
    assert internal_factorization_residual < TOL

    response_ledger = [
        {
            "read": "P_plus",
            "minimum_tops": 1,
            "status": "intrinsic",
            "response": "Tr(sigma P_plus); equals s on sigma_s",
            "separates": "the complete unbroken one-parameter family",
            "scope": "collective boundary read, not a birth weight",
        },
        {
            "read": "pair equality E12",
            "minimum_tops": 2,
            "status": "intrinsic",
            "response": "sum_a sigma_aa^2",
            "separates": "part of the diagonal classical shadow; blind to s on sigma_s",
            "scope": "relational boundary read",
        },
        {
            "read": "swap S12",
            "minimum_tops": 2,
            "status": "intrinsic",
            "response": "Tr(sigma^2)",
            "separates": "purity and part of the coherent phase",
            "scope": "collective boundary read",
        },
        {
            "read": "complete A2 commutant response",
            "minimum_tops": 2,
            "status": "intrinsic",
            "response": "rho_2=(1/6) sum_g (P_g sigma P_g*)^tensor2",
            "separates": "generic differential rank 7 of 8; one continuous direction remains",
            "scope": "collective boundary tomography",
        },
        {
            "read": "triple equality E123",
            "minimum_tops": 3,
            "status": "intrinsic",
            "response": "sum_a sigma_aa^3",
            "separates": "third diagonal moment; blind to s on sigma_s",
            "scope": "relational boundary read",
        },
        {
            "read": "symmetric three-cycle",
            "minimum_tops": 3,
            "status": "intrinsic",
            "response": "Tr(sigma^3)",
            "separates": "a cubic spectral coordinate",
            "scope": "collective boundary read",
        },
        {
            "read": "complete A3 commutant response",
            "minimum_tops": 3,
            "status": "intrinsic",
            "response": "rho_3=(1/6) sum_g (P_g sigma P_g*)^tensor3",
            "separates": "all eight generic phase directions locally",
            "scope": "collective boundary tomography, not a proof of global injectivity",
        },
        {
            "read": "history K_t, Q, and current caps",
            "minimum_tops": 1,
            "status": "intrinsic null response",
            "response": "identity transport on sigma",
            "separates": "no phases through growth probability or current cap conditioning",
            "scope": "frozen dynamics",
        },
        {
            "read": "named-label projectors",
            "minimum_tops": 1,
            "status": "excluded",
            "response": "frame dependent",
            "separates": "not a physical read without a retained reference frame",
            "scope": "would smuggle in gauge/frame structure",
        },
        {
            "read": "durable label pointer or scalar singlet cap",
            "minimum_tops": 1,
            "status": "new structure",
            "response": "dephases sigma or projects onto P_plus",
            "separates": "changes/selects the state rather than merely reading it",
            "scope": "not in the frozen architecture",
        },
    ]

    result = {
        "experiment": "operational phase-response ledger",
        "verdict": (
            "the free boundary phase is operational rather than formal: P_plus "
            "separates the whole unbroken sigma_s family at one top, while the "
            "complete invariant response becomes locally complete for a generic "
            "D3/S3 phase first at three tops; current growth and caps remain "
            "phase-transparent"
        ),
        "premortem": [
            {"check": "1. Analytical test first", "status": "CLEAN",
             "note": "closed formulas and differential ranks replace a large simulation"},
            {"check": "2. Observable well-defined", "status": "CLEAN",
             "note": "only operators in the causal S3-by-top commutants count as intrinsic reads"},
            {"check": "3. Smuggled assumptions", "status": "FLAG CAUGHT",
             "note": "raw qutrit entries, pointers, and scalar caps are excluded from the prediction set"},
            {"check": "4. Physical vs artifact", "status": "CLEAN",
             "note": "responses are group-twirled states and invariant operator expectations"},
            {"check": "5. Effect size", "status": "CLEAN",
             "note": "trace distances and optimal discrimination probabilities quantify every benchmark"},
            {"check": "6. Simplest alternative", "status": "CLEAN",
             "note": "phase dependence is boundary phenomenology, not misreported growth backreaction"},
            {"check": "7. Falsifiability", "status": "CLEAN",
             "note": "failure of the 1,7,8 rank sequence or separation of the blind pair below three tops would reject the claim"},
        ],
        "generic_local_identifiability": {
            "phase_space": "D3/S3",
            "generic_real_dimension": 8,
            "rank_rows": rank_rows,
            "first_locally_complete_collective_depth": 3,
            "global_injectivity_claimed": False,
            "random_full_rank_controls": rank_control_rows,
            "all_random_controls_have_ranks_1_7_8": True,
        },
        "two_top_blind_pair": {
            "construction": "sigma_plus/minus=generic_sigma +/- 0.05 v_null",
            "jacobian_null_residual": null_residual,
            "minimum_density_eigenvalue": minimum_blind_eigenvalue,
            "minimum_single_copy_S3_orbit_trace_distance": blind_orbit_separation,
            "response_rows": blind_rows,
            "three_top_Helstrom_effect_rank": int(np.sum(blind_spectrum > 1.0e-10)),
            "three_top_Helstrom_effect_invariance_residual": helstrom_invariance_residual,
            "three_top_Helstrom_response_minus": helstrom_response_minus,
            "three_top_Helstrom_response_plus": helstrom_response_plus,
            "three_top_Helstrom_gap": helstrom_gap,
            "symmetric_three_cycle_response_minus": blind_symmetric_cycle_minus,
            "symmetric_three_cycle_response_plus": blind_symmetric_cycle_plus,
            "symmetric_three_cycle_gap": blind_symmetric_cycle_gap,
        },
        "named_observables": {
            "invariance_residuals": observable_invariance,
            "benchmark_rows": benchmark_rows,
            "unbroken_family_rows": unbroken_rows,
        },
        "operational_distinguishability": distinguishability_rows,
        "response_ledger": response_ledger,
        "frozen_dynamics": {
            "Kt_sector_internal_factorization_residual": internal_factorization_residual,
            "growth_or_current_caps_select_phase": False,
            "phase_dependence_is_currently_boundary_only": True,
        },
        "decision": {
            "remaining_phase_is_operationally_measurable": True,
            "s_one_third_and_s_one_distinguishable_at_one_top": True,
            "classical_equality_reads_distinguish_unbroken_s": False,
            "generic_one_top_response_complete": False,
            "generic_two_top_response_complete": False,
            "generic_three_top_response_locally_complete": True,
            "generic_three_top_response_globally_complete_proved": False,
            "current_growth_dynamics_responds_to_phase": False,
            "new_state_selection_axiom_installed": False,
        },
    }

    JSON_PATH.write_text(json.dumps(serializable(result), indent=2) + "\n")

    rank_table = "\n".join(
        f"| {row['tops']} | {row['generic_differential_rank']} | 8 |"
        for row in rank_rows
    )
    benchmark_table = "\n".join(
        "| {phase} | {P_plus:.6f} | {pair_equality:.6f} | "
        "{swap_purity:.6f} | {triple_equality:.6f} | "
        "{symmetric_cycle_Tr_sigma_cubed:.6f} |".format(**row)
        for row in benchmark_rows
    )
    blind_table = "\n".join(
        f"| {row['tops']} | {row['max_entry_response_difference']:.3e} | "
        f"{row['trace_distance']:.9f} |"
        for row in blind_rows
    )
    distance_table = "\n".join(
        f"| {row['left']} / {row['right']} | "
        f"{row['trace_distance_n1']:.6f} | {row['trace_distance_n2']:.6f} | "
        f"{row['trace_distance_n3']:.6f} |"
        for row in distinguishability_rows
    )
    ledger_table = "\n".join(
        f"| {row['read']} | {row['minimum_tops']} | {row['status']} | "
        f"{row['separates']} |"
        for row in response_ledger
    )

    md = fr"""# Operational phase-response ledger

## Verdict

**The free phase is measurable boundary data, not an empty parameter.**

The invariant one-top projector `P_plus` has expectation `s` and therefore
separates `s=1/3` from `s=1` immediately.  More generally, the complete
lawful collective response has generic differential ranks

| collective tops | response rank | phase dimension |
|---:|---:|---:|
{rank_table}

Thus three tops are the first depth at which the existing boundary algebra is
**locally complete** for all eight generic directions of `D3/S3`.  This is a
local-identifiability theorem, not yet a proof that no widely separated
phases share the same three-top response.  Twelve additional random full-rank
states reproduce the rank sequence `1,7,8` exactly.

## A genuine cubic witness

The missing two-top direction is not just dimension counting.  At the generic
control state, the two-top Jacobian has a null direction with residual
`{null_residual:.3e}`.  The two positive states

```text
sigma_plus/minus = sigma_generic +/- 0.05 v_null
```

are not related by `S3`; their minimum one-copy orbit distance is
`{blind_orbit_separation:.6f}`.  Nevertheless their *complete* invariant
responses obey

| tops | maximum entry difference | trace distance |
|---:|---:|---:|
{blind_table}

So every one- and two-top physical observable is blind to this pair, while a
three-top observable separates it.  Constructively, the positive Helstrom
projector of their three-top difference lies in the certified commutant with
invariance residual `{helstrom_invariance_residual:.3e}` and gives response
gap `{helstrom_gap:.9f}`.  Even the simple symmetric three-cycle read detects
the pair, with gap `{blind_symmetric_cycle_gap:.9f}`.  This is a genuine cubic
collective effect, not merely an optimized tomography witness.

## Named physical responses

The simplest invariant reads already have transparent meanings:

```text
<P_plus>                    = Tr(sigma P_plus)
<E_equal(12)>               = sum_a sigma_aa^2
<Swap(12)>                  = Tr(sigma^2)
<E_equal(123)>              = sum_a sigma_aa^3
<(Cycle_123+Cycle_132)/2>   = Tr(sigma^3).
```

Their benchmark responses are

| phase | `P_plus` | pair equality | purity/swap | triple equality | cubic cycle |
|---|---:|---:|---:|---:|---:|
{benchmark_table}

For the unbroken family `sigma_s`, pair and triple equality remain exactly
`1/3` and `1/9`; they cannot see `s`.  But `P_plus=s`,
`Swap=s^2+(1-s)^2/2`, and the symmetric cycle is
`s^3+(1-s)^3/4`.  The coherent coordinate is therefore visible without a raw
label frame.

Because each twirled state is itself invariant, its optimal Helstrom effect
also belongs to the lawful commutant.  Operational trace distances are

| phase pair | one top | two tops | three tops |
|---|---:|---:|---:|
{distance_table}

These trace distances determine the equal-prior single-shot success
probability `(1+D)/2`; they are not asymptotic or fitted effects.

## Prediction ledger

| read | minimum tops | status | what it distinguishes |
|---|---:|---|---|
{ledger_table}

The crucial null row is dynamical: present `K_t`, `Q`, and caps factor as the
identity on the internal qutrit (factorization residual
`{internal_factorization_residual:.3e}`).  They transport the phase but do not
feed it into visible growth probabilities.  Consequently the present model
predicts phase-dependent **collective boundary interference**, not
phase-dependent causal-set geometry.

## Consequence for the programme

The global state input now has an operational specification:

```text
one top    -> reads the unbroken coordinate s
two tops   -> supplies quadratic/equality/purity data, generic rank 7
three tops -> supplies the first locally complete generic phase response
growth     -> presently phase transparent.
```

This is enough to package the finite theory without choosing a vacuum.  A
benchmark state may be selected for a later continuum experiment, but its
status remains a boundary condition.  The next physics question is no longer
which state the frozen axioms secretly choose; it is whether a lawful
coarse-grained observable can carry one of these certified boundary response
coordinates into scalable geometric phenomenology.

No pointer, scalar cap, raw-label frame, backreaction law, or state-selection
axiom was added.
"""
    MD_PATH.write_text(md)
    print(json.dumps(serializable(result), indent=2))


if __name__ == "__main__":
    main()
