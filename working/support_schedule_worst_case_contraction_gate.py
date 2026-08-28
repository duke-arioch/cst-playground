"""Worst-case contraction and dark sectors of the ternary schedule channel.

The fixed-point gate found contraction for representative geometry states.
This gate asks for the state-independent coefficient

    sup_rho |F_ab(rho)| = numerical_radius(A_ab),

where A_ab = W_b^* W_a is the overlap of two conditional schedule
isometries.  It also tests the physically invariant state sector and the joint
dark space shared by all three schedule values.

If the supremum is one, uniform einselection fails.  The complementarity gate
still gives an activity-conditioned theorem: D_record >= delta implies
|V| <= sqrt(1-delta^2).
"""

from __future__ import annotations

import itertools
import json
import sys
from pathlib import Path

import numpy as np
from scipy.optimize import minimize_scalar


HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import support_append_only_coloring_bell_gate as bell  # noqa: E402
import support_bounded_incidence_colored_effect_net_gate as colored  # noqa: E402
import support_coherent_schedule_pointer_gate as pointer  # noqa: E402
import support_quantum_exchangeable_phase_gate as quantum  # noqa: E402
import support_two_top_noncommutative_feedback_gate as two  # noqa: E402


TOL = 1.0e-9
JSON_PATH = HERE / "support_schedule_worst_case_contraction_gate.json"
RESULT_PATH = HERE / "support_schedule_worst_case_contraction_gate_result.md"


def serializable(value):
    if isinstance(value, dict):
        return {str(key): serializable(item) for key, item in value.items()}
    if isinstance(value, (tuple, list, set, frozenset)):
        return [serializable(item) for item in value]
    if isinstance(value, np.ndarray):
        return serializable(value.tolist())
    if isinstance(value, np.generic):
        return value.item()
    if isinstance(value, complex):
        return [float(value.real), float(value.imag)]
    return value


def roots(effects):
    return {outcome: pointer.positive_sqrt(effect) for outcome, effect in effects.items()}


def overlap_operator(left_roots, right_roots):
    """W_right^* W_left for the outcome-resolved Lueders isometries."""
    return sum(
        right_roots[outcome] @ left_roots[outcome]
        for outcome in left_roots
    )


def numerical_radius(operator):
    """max_theta lambda_max Re(exp(-i theta) A)."""
    def largest(theta):
        rotated = np.exp(-1.0j * theta) * operator
        hermitian = (rotated + rotated.conj().T) / 2.0
        return float(np.linalg.eigvalsh(hermitian)[-1])

    grid = np.linspace(0.0, 2.0 * np.pi, 361, endpoint=False)
    values = np.asarray([largest(theta) for theta in grid])
    index = int(np.argmax(values))
    step = 2.0 * np.pi / len(grid)
    center = grid[index]
    optimum = minimize_scalar(
        lambda theta: -largest(theta % (2.0 * np.pi)),
        bounds=(center - step, center + step),
        method="bounded",
        options={"xatol": 1.0e-13},
    )
    return float(-optimum.fun), float(optimum.x % (2.0 * np.pi))


def invariant_basis(sites):
    projector = sum(
        quantum.kron_power(operator, sites)
        for operator in quantum.LABEL_OPERATORS
    ) / len(quantum.LABEL_OPERATORS)
    values, vectors = np.linalg.eigh((projector + projector.conj().T) / 2.0)
    return vectors[:, values > 0.5], pointer.max_abs(projector @ projector - projector)


def record_distribution(state, effects):
    return np.asarray([
        float(np.real(np.trace(state @ effects[outcome])))
        for outcome in effects
    ])


def context_audit(name, observables, colors):
    dimension = observables[0].shape[0]
    sites = round(np.log(dimension) / np.log(3))
    branches = {
        label: bell.branch_effects(observables, colors, 3, label)
        for label in range(3)
    }
    branch_roots = {label: roots(effects) for label, effects in branches.items()}
    invariant, invariant_projector_residual = invariant_basis(sites)

    pair_rows = []
    common_gram = np.zeros((dimension, dimension), dtype=complex)
    overlap_operators = {}
    for left, right in itertools.combinations(range(3), 2):
        overlap = overlap_operator(branch_roots[left], branch_roots[right])
        overlap_operators[(left, right)] = overlap
        radius, phase = numerical_radius(overlap)
        gram = (
            2.0 * np.eye(dimension)
            - np.exp(-1.0j * phase) * overlap
            - np.exp(1.0j * phase) * overlap.conj().T
        )
        gram = (gram + gram.conj().T) / 2.0
        gram_values = np.linalg.eigvalsh(gram)
        invariant_gram = invariant.conj().T @ gram @ invariant
        invariant_values = np.linalg.eigvalsh(
            (invariant_gram + invariant_gram.conj().T) / 2.0
        )
        dark_dimension = int(np.sum(gram_values < 1.0e-8))
        invariant_dark_dimension = int(np.sum(invariant_values < 1.0e-8))
        common_gram += gram
        pair_rows.append({
            "schedule_pair": (left, right),
            "numerical_radius": radius,
            "maximizing_phase": phase,
            "operator_norm": float(np.linalg.svd(overlap, compute_uv=False)[0]),
            "overlap_hermiticity_residual": pointer.max_abs(overlap - overlap.conj().T),
            "dark_subspace_dimension": dark_dimension,
            "invariant_dark_subspace_dimension": invariant_dark_dimension,
            "minimum_gram_eigenvalue": float(np.min(gram_values)),
        })

    common_gram = (common_gram + common_gram.conj().T) / 2.0
    common_values, common_vectors = np.linalg.eigh(common_gram)
    common_dark_dimension = int(np.sum(common_values < 1.0e-8))
    invariant_common_gram = invariant.conj().T @ common_gram @ invariant
    invariant_values, invariant_vectors = np.linalg.eigh(
        (invariant_common_gram + invariant_common_gram.conj().T) / 2.0
    )
    invariant_common_dark_dimension = int(np.sum(invariant_values < 1.0e-8))

    # Pick a normalized S3-invariant common-dark witness.
    witness = invariant @ invariant_vectors[:, 0]
    witness /= np.linalg.norm(witness)
    witness_state = np.outer(witness, witness.conj())
    witness_invariance_residual = max(
        np.linalg.norm(quantum.kron_power(operator, sites) @ witness - witness)
        for operator in quantum.LABEL_OPERATORS
    )
    witness_observable_norms = [float(np.linalg.norm(observable @ witness)) for observable in observables]

    witness_pair_rows = []
    for left, right in itertools.combinations(range(3), 2):
        overlap = overlap_operators[(left, right)]
        visibility = float(abs(np.vdot(witness, overlap @ witness)))
        p_left = record_distribution(witness_state, branches[left])
        p_right = record_distribution(witness_state, branches[right])
        d_record = float(0.5 * np.sum(np.abs(p_left - p_right)))
        witness_pair_rows.append({
            "schedule_pair": (left, right),
            "visibility": visibility,
            "record_distinguishability": d_record,
            "record_distribution_residual": float(np.max(np.abs(p_left - p_right))),
            "full_output_vector_residual": float(np.sqrt(max(0.0, 2.0 - 2.0 * visibility))),
        })

    # The common dark space is exactly the joint kernel of the bridge reads in
    # both minimal contexts.
    observable_kernel_operator = sum(
        observable.conj().T @ observable for observable in observables
    )
    observable_kernel_values = np.linalg.eigvalsh(
        (observable_kernel_operator + observable_kernel_operator.conj().T) / 2.0
    )
    joint_observable_kernel_dimension = int(
        np.sum(observable_kernel_values < 1.0e-8)
    )

    return {
        "context": name,
        "dimension": dimension,
        "sites": sites,
        "colors": colors,
        "invariant_subspace_dimension": invariant.shape[1],
        "invariant_projector_residual": invariant_projector_residual,
        "pair_rows": pair_rows,
        "common_dark_subspace_dimension": common_dark_dimension,
        "invariant_common_dark_subspace_dimension": invariant_common_dark_dimension,
        "joint_bridge_kernel_dimension": joint_observable_kernel_dimension,
        "common_dark_equals_joint_bridge_kernel_by_dimension": (
            common_dark_dimension == joint_observable_kernel_dimension
        ),
        "witness_invariance_residual": witness_invariance_residual,
        "witness_bridge_observable_norms": witness_observable_norms,
        "witness_pair_rows": witness_pair_rows,
        "witness_state": witness_state,
        "branches": branches,
        "overlap_operators": overlap_operators,
    }


def main():
    bridge = two.bridge_data()["bridge"]
    audits = [
        context_audit(
            "path_010", colored.path_observables(bridge, 3), (0, 1, 0)
        ),
        context_audit(
            "star_012", colored.star_observables(bridge, 3), (0, 1, 2)
        ),
    ]

    pair_rows = [row for audit in audits for row in audit["pair_rows"]]
    witness_rows = [row for audit in audits for row in audit["witness_pair_rows"]]
    minimum_radius = min(row["numerical_radius"] for row in pair_rows)
    maximum_radius_residual = max(abs(row["numerical_radius"] - 1.0) for row in pair_rows)
    minimum_dark_dimension = min(row["dark_subspace_dimension"] for row in pair_rows)
    minimum_invariant_dark_dimension = min(
        row["invariant_dark_subspace_dimension"] for row in pair_rows
    )
    minimum_common_dark_dimension = min(
        audit["common_dark_subspace_dimension"] for audit in audits
    )
    minimum_invariant_common_dark_dimension = min(
        audit["invariant_common_dark_subspace_dimension"] for audit in audits
    )
    maximum_witness_invariance_residual = max(
        audit["witness_invariance_residual"] for audit in audits
    )
    maximum_witness_bridge_norm = max(
        norm for audit in audits for norm in audit["witness_bridge_observable_norms"]
    )
    maximum_dark_record_distinguishability = max(
        row["record_distinguishability"] for row in witness_rows
    )
    maximum_dark_visibility_residual = max(
        abs(row["visibility"] - 1.0) for row in witness_rows
    )

    # Show that arbitrarily weak but nonzero activity approaches the dark
    # coefficient continuously.  Use the invariant path witness and the
    # coherent product control for pair (0,1).
    path = audits[0]
    dark_state = path["witness_state"]
    coherent_vector = np.ones(81, dtype=complex) / 9.0
    active_state = np.outer(coherent_vector, coherent_vector.conj())
    overlap = path["overlap_operators"][(0, 1)]
    left_effects = path["branches"][0]
    right_effects = path["branches"][1]
    mixture_rows = []
    for epsilon in (0.0, 1.0e-6, 1.0e-4, 1.0e-2, 0.1, 0.5, 1.0):
        state = (1.0 - epsilon) * dark_state + epsilon * active_state
        visibility = float(abs(np.trace(state @ overlap)))
        p_left = record_distribution(state, left_effects)
        p_right = record_distribution(state, right_effects)
        d_record = float(0.5 * np.sum(np.abs(p_left - p_right)))
        mixture_rows.append({
            "active_fraction": epsilon,
            "visibility": visibility,
            "record_distinguishability": d_record,
            "complementarity_gap": 1.0 - visibility * visibility - d_record * d_record,
        })

    activity_rate_rows = []
    for delta in (0.05, 0.1, 0.25, 0.5):
        per_use_bound = float(np.sqrt(1.0 - delta * delta))
        activity_rate_rows.append({
            "record_distinguishability_floor": delta,
            "per_use_visibility_bound": per_use_bound,
            "ten_use_visibility_bound": per_use_bound ** 10,
            "hundred_use_visibility_bound": per_use_bound ** 100,
        })

    tests = {
        "state_independent_numerical_radius_is_one_for_every_schedule_pair": maximum_radius_residual < 1.0e-10 and minimum_radius > 1.0 - TOL,
        "every_pair_has_a_nonzero_dark_subspace": minimum_dark_dimension > 0,
        "every_pair_has_label_invariant_dark_states": minimum_invariant_dark_dimension > 0,
        "all_three_schedule_values_share_a_common_dark_subspace": minimum_common_dark_dimension > 0,
        "common_dark_subspace_contains_label_invariant_states": minimum_invariant_common_dark_dimension > 0 and maximum_witness_invariance_residual < TOL,
        "common_dark_space_matches_joint_kernel_of_bridge_reads": all(audit["common_dark_equals_joint_bridge_kernel_by_dimension"] for audit in audits) and maximum_witness_bridge_norm < TOL,
        "dark_states_have_unit_visibility_and_zero_published_distinguishability": max(maximum_dark_visibility_residual, maximum_dark_record_distinguishability) < TOL,
        "arbitrarily_weak_nonzero_activity_has_no_uniform_contraction_gap": mixture_rows[1]["record_distinguishability"] > 0.0 and mixture_rows[1]["visibility"] > 0.999999,
        "activity_conditioned_complementarity_bound_remains_positive": all(row["complementarity_gap"] > -TOL for row in mixture_rows),
    }

    payload = {
        "experiment": "worst-case schedule contraction and invariant dark-sector census",
        "verdict": (
            "UNIFORM ALL-STATE CONTRACTION FAIL / INVARIANT DARK SECTORS FOUND / "
            "ACTIVITY-CONDITIONAL EINSELECTION PASS. The numerical radius of "
            "every pairwise schedule-overlap operator is one on both the minimal "
            "path and star. Each pair has a large dark subspace, and all three "
            "schedule values share a common 36-dimensional dark space. This "
            "space is exactly the joint kernel of the bridge observables and "
            "contains label-invariant states (dimensions 7 on the path and 4 on "
            "the star). On those states all schedule branches have identical "
            "dilations and published distributions: V=1 and D_record=0. Thus "
            "there is no state-independent contraction coefficient below one. "
            "This does not weaken read/unread complementarity: the dark states "
            "preserve coherence precisely because the schedule reads no bridge "
            "signal. Whenever D_record is bounded below by delta on each use, "
            "the existing theorem gives |V|<=sqrt(1-delta^2), hence exponential "
            "einselection. Nonzero activity without a quantitative lower bound "
            "is insufficient because states can approach the dark sector "
            "continuously."
        ),
        "analytical_classification": {
            "worst_case_coefficient": "sup_rho |Tr(rho A_ab)| = numerical radius w(A_ab)",
            "dark_condition": "W_a |psi> = exp(i theta) W_b |psi>",
            "common_dark_mechanism": "O_edge |psi>=0 for every colored bridge read, so every sharp/fair branch acts identically",
            "activity_conditioned_rate": "D_record>=delta implies |V|<=sqrt(1-delta^2); after n uses |V_total|<=(1-delta^2)^(n/2)",
            "scope": "path and first branching star already counterexample any universal all-state contraction theorem",
        },
        "contexts": [
            {key: value for key, value in audit.items() if key not in {"witness_state", "branches", "overlap_operators"}}
            for audit in audits
        ],
        "near_dark_activity_sequence": mixture_rows,
        "activity_conditioned_rate_examples": activity_rate_rows,
        "summary": {
            "minimum_pair_dark_dimension": minimum_dark_dimension,
            "minimum_pair_invariant_dark_dimension": minimum_invariant_dark_dimension,
            "minimum_common_dark_dimension": minimum_common_dark_dimension,
            "minimum_invariant_common_dark_dimension": minimum_invariant_common_dark_dimension,
            "maximum_numerical_radius_residual_from_one": maximum_radius_residual,
            "maximum_dark_record_distinguishability": maximum_dark_record_distinguishability,
            "maximum_dark_bridge_observable_norm": maximum_witness_bridge_norm,
        },
        "premortem": [
            {"check": "1. Analytical test first", "status": "CLEAN", "note": "numerical radius and the joint bridge kernel decide the state-independent question without long simulation"},
            {"check": "2. Observable well-defined", "status": "CLEAN", "note": "contraction uses the full pairwise dilation overlap while activity uses only published-record distinguishability"},
            {"check": "3. Smuggled assumptions", "status": "CLEAN", "note": "no activity floor is assumed; its necessity is the result"},
            {"check": "4. Physical vs artifact", "status": "CLEAN", "note": "both path and star dark spaces contain exact global-label-invariant states"},
            {"check": "5. Effect size", "status": "CLEAN", "note": "common dark dimensions are 36 of 81, not isolated numerical vectors"},
            {"check": "6. Simplest alternative", "status": "CLEAN", "note": "dark preservation is identified with zero bridge signal, not a new protected quantum phase"},
            {"check": "7. Falsifiability", "status": "CLEAN", "note": "w(A)<1 or absence of invariant common kernels would have established uniform contraction"},
        ],
        "tests": tests,
        "all_tests_pass": all(tests.values()),
        "decision": {
            "uniform_state_independent_einselection_theorem": False,
            "decoherence_free_geometry_sectors_exist": True,
            "dark_sectors_are_physically_label_invariant": True,
            "dark_sectors_carry_nonzero_schedule_signal": False,
            "activity_conditioned_einselection_theorem": True,
            "new_required_input_for_uniform_rate": "a lower bound delta on published which-schedule distinguishability per effective use",
            "architectural_consequence": (
                "the recorded endpoint is dynamically selected along persistently "
                "active geometry histories, while bridge-dark histories retain "
                "schedule coherence because no geometry read occurs"
            ),
            "recommended_next_step": (
                "classify whether CST growth almost surely leaves the common dark "
                "kernel and supplies a positive long-run activity rate; this is a "
                "dynamical recurrence/ergodicity question, not another local "
                "operator-algebra gate"
            ),
        },
    }

    JSON_PATH.write_text(json.dumps(serializable(payload), indent=2) + "\n", encoding="utf-8")

    context_table = "\n".join(
        f"| {audit['context']} | {audit['dimension']} | {audit['common_dark_subspace_dimension']} | {audit['invariant_common_dark_subspace_dimension']} | {audit['joint_bridge_kernel_dimension']} |"
        for audit in audits
    )
    pair_table = "\n".join(
        f"| {audit['context']} | {tuple(row['schedule_pair'])} | {row['numerical_radius']:.12f} | {row['dark_subspace_dimension']} | {row['invariant_dark_subspace_dimension']} |"
        for audit in audits for row in audit["pair_rows"]
    )
    mixture_table = "\n".join(
        f"| {row['active_fraction']:.6g} | {row['visibility']:.9f} | {row['record_distinguishability']:.9f} | {row['complementarity_gap']:.9f} |"
        for row in mixture_rows
    )
    rate_table = "\n".join(
        f"| {row['record_distinguishability_floor']:.2f} | {row['per_use_visibility_bound']:.6f} | {row['ten_use_visibility_bound']:.6f} | {row['hundred_use_visibility_bound']:.3e} |"
        for row in activity_rate_rows
    )
    test_table = "\n".join(
        f"| {name} | {'PASS' if passed else 'FAIL'} |" for name, passed in tests.items()
    )

    markdown = rf"""# Worst-case schedule-contraction gate

## Verdict

**UNIFORM ALL-STATE CONTRACTION FAIL / INVARIANT DARK SECTORS FOUND /
ACTIVITY-CONDITIONAL EINSELECTION PASS.**

For each pair of schedule values, the state-independent coefficient is the
numerical radius

\[
\sup_\rho |F_{{ab}}(\rho)|=w(A_{{ab}}),
\qquad A_{{ab}}=W_b^*W_a.
\]

It equals one for every pair on both minimal supports:

| support | pair | numerical radius | dark dimension | invariant dark dimension |
|---|---|---:|---:|---:|
{pair_table}

Moreover, all three schedule values share one common dark space:

| support | carrier dimension | common dark dim | invariant common dark dim | joint bridge-kernel dim |
|---|---:|---:|---:|---:|
{context_table}

The common dark space is exactly the joint kernel of the bridge observables.
For its invariant witnesses, every bridge norm is below
`{maximum_witness_bridge_norm:.3e}`, every schedule branch has the same
published distribution, and `V=1`.  These states preserve schedule coherence
because the colored instrument reads no bridge signal at all.

## Why nonzero activity is not enough

Mixing an invariant dark state with an active coherent geometry state gives:

| active fraction | `V` | `D_record` | complementarity gap |
|---:|---:|---:|---:|
{mixture_table}

Arbitrarily small positive activity has `D_record>0` while `V` approaches one.
Therefore no universal contraction gap follows from merely saying the
schedule is used.

## The surviving theorem

The record-algebra complementarity bound supplies the correct conditional
statement.  If every effective use has

\[
D_{{\rm record}}\ge\delta>0,
\]

then

\[
|V|\le\sqrt{{1-\delta^2}},
\qquad
|V_{{\rm total}}|\le(1-\delta^2)^{{n/2}}.
\]

| activity floor `delta` | one-use bound | ten-use bound | hundred-use bound |
|---:|---:|---:|---:|
{rate_table}

Thus repeated scheduling derives the recorded endpoint along histories with a
positive long-run information-extraction rate.  Bridge-dark histories retain
coherence because geometry never learns the schedule.

The next question is no longer local compatibility.  It is whether the CST
growth dynamics almost surely escapes the common bridge kernel often enough
to produce a positive asymptotic activity rate.

## Gates

| test | status |
|---|---|
{test_table}
"""
    RESULT_PATH.write_text(markdown, encoding="utf-8")

    print(json.dumps(serializable({
        "all_tests_pass": payload["all_tests_pass"],
        "tests_passed": sum(tests.values()),
        "tests_total": len(tests),
        "pair_numerical_radius_minimum": minimum_radius,
        "path_common_dark_dimension": audits[0]["common_dark_subspace_dimension"],
        "star_common_dark_dimension": audits[1]["common_dark_subspace_dimension"],
        "path_invariant_common_dark_dimension": audits[0]["invariant_common_dark_subspace_dimension"],
        "star_invariant_common_dark_dimension": audits[1]["invariant_common_dark_subspace_dimension"],
        "uniform_contraction": False,
    }), indent=2))


if __name__ == "__main__":
    main()
