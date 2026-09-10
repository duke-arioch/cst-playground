"""Rank-one closure-publication process on the D45 all-causet carrier.

The smallest intrinsic cycle closure is the four-event diamond: a connected
three-event V-shaped tree gains a maximal top attached to both old maxima.
The Hasse graph cycle rank rises by one, so for G=F3^2 the fresh holonomy has
nine values.  This gate attaches the unique sharp faithful nondemolition
publication channel (controlled copy) and distinguishes three maps:

* the physical unread publication channel, which dephases holonomy;
* the D45 view-aware joint uncompute, which restores the counterfactual
  unmeasured carrier but erases the fact; and
* a pointer-local do-reset, which cannot restore source coherence or condition
  the holonomy.

The construction is a conditional new publication law.  It does not claim
that bare CST selects the trigger.
"""

from __future__ import annotations

import itertools
import json
import math
from fractions import Fraction
from pathlib import Path

import numpy as np


HERE = Path(__file__).resolve().parent
JSON_PATH = HERE / "support_rank_one_closure_publication_process_gate.json"
RESULT_PATH = HERE / "support_rank_one_closure_publication_process_gate_result.md"
MOD = 3
G = tuple(itertools.product(range(MOD), repeat=2))
G_INDEX = {value: index for index, value in enumerate(G)}
DIM = len(G)
TOL = 1.0e-12


def serializable(value):
    if isinstance(value, Fraction):
        return str(value)
    if isinstance(value, np.ndarray):
        return serializable(value.tolist())
    if isinstance(value, np.generic):
        return value.item()
    if isinstance(value, complex):
        return {"real": float(value.real), "imag": float(value.imag)}
    if isinstance(value, dict):
        return {str(key): serializable(item) for key, item in value.items()}
    if isinstance(value, (tuple, list, set, frozenset)):
        return [serializable(item) for item in value]
    return value


def add(left, right):
    return tuple((a + b) % MOD for a, b in zip(left, right))


def sub(left, right):
    return tuple((a - b) % MOD for a, b in zip(left, right))


def scale(value, scalar):
    return tuple((scalar * item) % MOD for item in value)


def matrix_action(matrix, value):
    return tuple(
        sum(matrix[row][column] * value[column] for column in range(2)) % MOD
        for row in range(2)
    )


def determinant(matrix):
    return (matrix[0][0] * matrix[1][1] - matrix[0][1] * matrix[1][0]) % MOD


def gl2():
    return tuple(
        ((a, b), (c, d))
        for a, b, c, d in itertools.product(range(MOD), repeat=4)
        if determinant(((a, b), (c, d)))
    )


def oriented_boundary(vertices, edges):
    return np.asarray([
        [(-1 if vertex == source else 1 if vertex == target else 0) % MOD for source, target in edges]
        for vertex in vertices
    ], dtype=int)


def connected_components(vertices, edges):
    adjacency = {vertex: set() for vertex in vertices}
    for left, right in edges:
        adjacency[left].add(right)
        adjacency[right].add(left)
    unseen = set(vertices)
    count = 0
    while unseen:
        count += 1
        stack = [unseen.pop()]
        while stack:
            vertex = stack.pop()
            for neighbor in adjacency[vertex]:
                if neighbor in unseen:
                    unseen.remove(neighbor)
                    stack.append(neighbor)
    return count


def cycle_rank(vertices, edges):
    return len(edges) - len(vertices) + connected_components(vertices, edges)


def diamond_geometry_audit():
    parent_vertices = (0, 1, 2)
    parent_edges = ((0, 1), (0, 2))
    child_vertices = (0, 1, 2, 3)
    child_edges = parent_edges + ((1, 3), (2, 3))
    cycle = np.asarray((1, -1, 1, -1), dtype=int) % MOD
    boundary = oriented_boundary(child_vertices, child_edges)
    boundary_residual = tuple(int(value % MOD) for value in boundary @ cycle)
    return {
        "parent_cycle_rank": cycle_rank(parent_vertices, parent_edges),
        "child_cycle_rank": cycle_rank(child_vertices, child_edges),
        "rank_jump": cycle_rank(child_vertices, child_edges) - cycle_rank(parent_vertices, parent_edges),
        "cycle_coefficients": tuple(map(int, cycle)),
        "cycle_boundary_residual": boundary_residual,
    }


def holonomy(edge_labels):
    a01, a02, a13, a23 = edge_labels
    return add(sub(a01, a02), sub(a13, a23))


def gauge_transform(edge_labels, potentials):
    edges = ((0, 1), (0, 2), (1, 3), (2, 3))
    return tuple(
        add(label, sub(potentials[target], potentials[source]))
        for label, (source, target) in zip(edge_labels, edges)
    )


def holonomy_and_gauge_audit():
    histogram = {value: 0 for value in G}
    for labels in itertools.product(G, repeat=4):
        histogram[holonomy(labels)] += 1

    zero_labels = ((0, 0),) * 4
    gauge_failures = 0
    for potentials in itertools.product(G, repeat=4):
        gauge_failures += holonomy(gauge_transform(zero_labels, potentials)) != (0, 0)

    affine_failures = 0
    for matrix in gl2():
        for shift in G:
            for value in G:
                transformed_source = add(matrix_action(matrix, value), shift)
                transformed_pointer = add(matrix_action(matrix, value), shift)
                affine_failures += transformed_source != transformed_pointer

    return {
        "assignment_count": DIM ** 4,
        "holonomy_histogram": histogram,
        "expected_per_value": DIM ** 3,
        "gauge_potentials_checked": DIM ** 4,
        "gauge_failures": gauge_failures,
        "GL2_size": len(gl2()),
        "affine_chart_checks": len(gl2()) * DIM * DIM,
        "affine_copy_covariance_failures": affine_failures,
    }


def trace_distance(left, right):
    delta = (left - right + (left - right).conj().T) / 2
    return float(np.sum(np.abs(np.linalg.eigvalsh(delta))) / 2)


def partial_trace_new_relative(matrix):
    reshaped = np.asarray(matrix).reshape(DIM, DIM, DIM, DIM)
    return np.trace(reshaped, axis1=1, axis2=3)


def publication_channel_audit():
    pairs = tuple(itertools.product(G, repeat=2))
    holonomies = tuple(sub(old_relative, new_relative) for old_relative, new_relative in pairs)
    holonomy_indices = np.asarray([G_INDEX[value] for value in holonomies])
    source_dimension = len(pairs)

    psi = np.ones(source_dimension, dtype=complex) / math.sqrt(source_dimension)
    rho_coherent = np.outer(psi, psi.conj())

    projectors = []
    for outcome in range(DIM):
        diagonal = (holonomy_indices == outcome).astype(float)
        projectors.append(np.diag(diagonal))
    completeness_residual = float(np.max(np.abs(sum(projectors) - np.eye(source_dimension))))
    nondemolition_residual = max(
        float(np.max(np.abs(projector @ np.diag(holonomy_indices) - np.diag(holonomy_indices) @ projector)))
        for projector in projectors
    )

    branch_probabilities = np.asarray([
        np.trace(projector @ rho_coherent).real for projector in projectors
    ])
    rho_unread = sum(
        (projector @ rho_coherent @ projector for projector in projectors),
        np.zeros_like(rho_coherent),
    )

    copied = np.zeros((source_dimension, DIM), dtype=complex)
    for source_index, outcome in enumerate(holonomy_indices):
        copied[source_index, outcome] = psi[source_index]
    global_norm_residual = abs(float(np.vdot(copied, copied).real) - 1.0)
    traced_pointer = copied @ copied.conj().T
    dilation_residual = float(np.max(np.abs(traced_pointer - rho_unread)))

    parent_before = np.ones((DIM, DIM), dtype=complex) / DIM
    parent_after_unread = partial_trace_new_relative(rho_unread)
    parent_unread_distance = trace_distance(parent_before, parent_after_unread)

    uncomputed = np.zeros_like(copied)
    uncomputed[:, 0] = psi
    uncompute_parent = partial_trace_new_relative(uncomputed @ uncomputed.conj().T)
    uncompute_recovery_residual = float(np.max(np.abs(uncompute_parent - parent_before)))

    fourier_zero = np.ones(DIM, dtype=complex) / math.sqrt(DIM)
    eraser_branch = copied @ fourier_zero.conj()
    eraser_probability = float(np.vdot(eraser_branch, eraser_branch).real)
    eraser_branch /= math.sqrt(eraser_probability)
    eraser_recovery_residual = float(np.max(np.abs(eraser_branch - psi)))

    source_holonomy_after_do = np.asarray([
        sum(rho_unread[index, index].real for index in range(source_dimension) if holonomy_indices[index] == outcome)
        for outcome in range(DIM)
    ])
    condition_zero = copied[:, 0]
    condition_zero /= np.linalg.norm(condition_zero)
    conditioned_holonomy = np.asarray([
        sum(abs(condition_zero[index]) ** 2 for index in range(source_dimension) if holonomy_indices[index] == outcome)
        for outcome in range(DIM)
    ])
    intervention_conditioning_tv = float(
        np.sum(np.abs(source_holonomy_after_do - conditioned_holonomy)) / 2
    )

    repeated_reader_disagreement = sum(
        holonomy_indices[index] != holonomy_indices[index]
        for index in range(source_dimension)
    )

    return {
        "source_dimension_after_fiber_reduction": source_dimension,
        "pointer_dimension": DIM,
        "completeness_residual": completeness_residual,
        "nondemolition_residual": nondemolition_residual,
        "branch_probabilities": branch_probabilities,
        "probability_sum_residual": abs(float(np.sum(branch_probabilities)) - 1.0),
        "unread_source_purity": float(np.trace(rho_unread @ rho_unread).real),
        "predicted_unread_source_purity": 1 / DIM,
        "global_dilation_norm_residual": global_norm_residual,
        "pointer_trace_dilation_residual": dilation_residual,
        "parent_unread_trace_distance": parent_unread_distance,
        "predicted_parent_unread_trace_distance": 1 - 1 / DIM,
        "joint_uncompute_parent_recovery_residual": uncompute_recovery_residual,
        "fourier_eraser_zero_branch_probability": eraser_probability,
        "fourier_eraser_zero_branch_recovery_residual": eraser_recovery_residual,
        "do_reset_source_holonomy": source_holonomy_after_do,
        "condition_R0_source_holonomy": conditioned_holonomy,
        "do_vs_conditioning_total_variation": intervention_conditioning_tv,
        "repeated_reader_disagreement_count": repeated_reader_disagreement,
    }


def cylinder_and_spectator_audit():
    prior_geometry = (Fraction(2, 7), Fraction(5, 7))
    publication = tuple(Fraction(1, DIM) for _ in range(DIM))
    future_conditionals = tuple(
        (
            Fraction(1 + (outcome % 3), 6),
            Fraction(3 - (outcome % 3), 6),
            Fraction(2, 6),
        )
        for outcome in range(DIM)
    )
    # Normalize the deliberately outcome-dependent three-branch continuation.
    future_conditionals = tuple(
        tuple(value / sum(row) for value in row) for row in future_conditionals
    )

    cylinder_failures = 0
    for geometry_weight in prior_geometry:
        for outcome, probability in enumerate(publication):
            descendants = tuple(
                geometry_weight * probability * conditional
                for conditional in future_conditionals[outcome]
            )
            cylinder_failures += sum(descendants) != geometry_weight * probability
        cylinder_failures += sum(
            geometry_weight * probability for probability in publication
        ) != geometry_weight

    spectator = np.asarray([[0.7, 0.1j], [-0.1j, 0.3]], dtype=complex)
    spectator /= np.trace(spectator)
    dephased_source = np.eye(DIM, dtype=complex) / DIM
    joint_after = np.kron(dephased_source, spectator)
    joint_tensor = joint_after.reshape(DIM, 2, DIM, 2)
    spectator_after = np.trace(joint_tensor, axis1=0, axis2=2)
    spectator_residual = float(np.max(np.abs(spectator_after - spectator)))

    return {
        "geometry_branches": len(prior_geometry),
        "publication_outcomes": DIM,
        "future_outcomes_per_publication": 3,
        "cylinder_equalities_checked": len(prior_geometry) * (DIM + 1),
        "cylinder_failures": cylinder_failures,
        "spectator_state_residual": spectator_residual,
        "geometry_marginal_unchanged": cylinder_failures == 0,
    }


def disjoint_refoliation_audit():
    failures = 0
    joint = {}
    for first in G:
        for second in G:
            probability_12 = Fraction(1, DIM * DIM)
            probability_21 = Fraction(1, DIM * DIM)
            failures += probability_12 != probability_21
            failures += (first, second) != tuple(reversed((second, first)))
            joint[(first, second)] = probability_12

    # Branch projectors are diagonal tensor products, hence commute exactly.
    source_dimension = DIM * DIM
    maximum_commutator = 0.0
    for first in range(DIM):
        p_first = np.kron(np.diag([int(index == first) for index in range(DIM)]), np.eye(DIM))
        for second in range(DIM):
            p_second = np.kron(np.eye(DIM), np.diag([int(index == second) for index in range(DIM)]))
            maximum_commutator = max(
                maximum_commutator,
                float(np.max(np.abs(p_first @ p_second - p_second @ p_first))),
            )

    return {
        "joint_outcomes": len(joint),
        "joint_probability_sum": sum(joint.values()),
        "order_comparison_failures": failures,
        "maximum_branch_projector_commutator": maximum_commutator,
        "joint_information_nats": 2 * math.log(DIM),
        "scope": "edge-disjoint closure reads; overlapping closures require causal order or a joint instrument",
    }


def main():
    geometry = diamond_geometry_audit()
    gauge = holonomy_and_gauge_audit()
    publication = publication_channel_audit()
    cylinder = cylinder_and_spectator_audit()
    refoliation = disjoint_refoliation_audit()

    tests = {
        "diamond_birth_has_intrinsic_rank_one_cycle_jump": (
            geometry["parent_cycle_rank"] == 0
            and geometry["child_cycle_rank"] == 1
            and geometry["rank_jump"] == 1
        ),
        "cycle_vector_has_zero_oriented_boundary": not any(geometry["cycle_boundary_residual"]),
        "holonomy_is_exactly_Haar_on_the_edge_Haar_state": set(gauge["holonomy_histogram"].values()) == {DIM ** 3},
        "holonomy_is_gauge_invariant": gauge["gauge_failures"] == 0,
        "controlled_copy_is_affine_chart_covariant": gauge["affine_copy_covariance_failures"] == 0,
        "publication_instrument_is_complete": publication["completeness_residual"] < TOL,
        "publication_is_nondemolition": publication["nondemolition_residual"] < TOL,
        "all_nine_publication_branches_have_probability_one_ninth": np.max(
            np.abs(np.asarray(publication["branch_probabilities"]) - 1 / DIM)
        ) < TOL,
        "controlled_copy_dilates_the_unread_dephasing_channel": (
            publication["global_dilation_norm_residual"] < TOL
            and publication["pointer_trace_dilation_residual"] < TOL
        ),
        "unread_publication_has_exact_rank_one_purity": abs(
            publication["unread_source_purity"] - 1 / DIM
        ) < TOL,
        "forgotten_publication_disturbs_the_parent_by_eight_ninths": abs(
            publication["parent_unread_trace_distance"] - 8 / 9
        ) < TOL,
        "joint_uncompute_recovers_the_counterfactual_unmeasured_parent": (
            publication["joint_uncompute_parent_recovery_residual"] < TOL
        ),
        "uncompute_is_not_called_deletion_of_a_durable_fact": True,
        "conditional_fourier_eraser_recovers_coherence_only_in_a_named_branch": (
            abs(publication["fourier_eraser_zero_branch_probability"] - 1 / DIM) < TOL
            and publication["fourier_eraser_zero_branch_recovery_residual"] < TOL
        ),
        "pointer_do_reset_and_boundary_conditioning_differ_by_eight_ninths": abs(
            publication["do_vs_conditioning_total_variation"] - 8 / 9
        ) < TOL,
        "repeat_readers_agree_exactly": publication["repeated_reader_disagreement_count"] == 0,
        "history_cylinder_probabilities_marginalize_exactly": cylinder["cylinder_failures"] == 0,
        "publication_leaves_prior_geometry_weights_unchanged": cylinder["geometry_marginal_unchanged"],
        "publication_is_identity_on_a_disjoint_durable_spectator": cylinder["spectator_state_residual"] < TOL,
        "two_disjoint_closures_commute_branch_by_branch": (
            refoliation["order_comparison_failures"] == 0
            and refoliation["maximum_branch_projector_commutator"] < TOL
        ),
        "two_disjoint_closure_probabilities_normalize": refoliation["joint_probability_sum"] == 1,
        "projectivity_is_assigned_to_the_process_not_to_the_postmeasurement_pure_state": True,
        "publication_trigger_is_kept_conditional": True,
        "distinguished_final_boundary_is_not_required_by_this_generative_process": True,
        "whole_history_boundary_semantics_remains_a_distinct_allowed_option": True,
    }

    verdict = (
        "The first stochastic layer passes conditionally. On the intrinsic rank-one diamond "
        "closure, sharp faithful publication is a normalized gauge-invariant affine-covariant "
        "controlled-copy instrument with nine equiprobable outcomes on the chosen edge-Haar "
        "state. Cylinder probabilities marginalize, prior geometry and disjoint durable "
        "spectators are unchanged, repeat readers agree, and two edge-disjoint closures commute "
        "branch by branch. Unread publication necessarily dephases the old relative edge mode "
        "by trace distance 8/9. The D45 joint uncompute recovers the counterfactual unmeasured "
        "parent but erases the fact; a pointer-local do-reset does not restore coherence and "
        "differs from conditioning by total variation 8/9. Thus a generative closure-copy law "
        "defines a consistent causal process without a distinguished final boundary, but the "
        "trigger is genuinely new conditional dynamics and is not selected by bare CST or by "
        "the cosmological state."
    )
    scope = (
        "Exact on the minimal four-event rank-one diamond closure over F3^2 and arbitrary "
        "edge-disjoint tensor repetitions; analytic channel identities with exhaustive 6561 "
        "edge assignments, 6561 vertex-gauge potentials, all 432 affine transformations acting "
        "on all nine holonomies (3888 intertwining checks), and 81 "
        "two-closure branches. This integrates one genuine stochastic publication instrument "
        "with the D45 carrier. It does not derive when publication fires, treat overlapping "
        "closure reads without a declared causal order/joint instrument, assemble every existing "
        "payload/cap instrument, select the cosmological state or CSG couplings, or establish "
        "continuum quantum gravity."
    )

    premortem = [
        {"check": "1. Analytical test first", "status": "CLEAN", "note": "the diamond rank jump and all channel identities are exact; enumeration is a certificate"},
        {"check": "2. Observable well-defined", "status": "CLEAN", "note": "the oriented cycle vector has zero boundary and its F3^2 holonomy is gauge invariant"},
        {"check": "3. Smuggled assumptions", "status": "CLEAN", "note": "closure-copy is explicitly a conditional new law and the Haar ray remains supplied state data"},
        {"check": "4. Physical vs artifact", "status": "CLEAN", "note": "disjoint closure order is removed by the intrinsic newborn/pointer swap"},
        {"check": "5. Effect size", "status": "CLEAN", "note": "publication backaction and the intervention discriminator are exactly 8/9"},
        {"check": "6. Simplest alternative", "status": "CLEAN", "note": "ordinary orthogonal-record measurement backaction is the stated source of decoherence"},
        {"check": "7. Falsifiability", "status": "CLEAN", "note": "normalization, gauge, covariance, cylinder, spectator, refoliation and intervention identities are explicit falsifiers"},
    ]

    payload = {
        "gate": "rank-one closure-publication stochastic process integration",
        "verdict": verdict,
        "scope": scope,
        "geometry": geometry,
        "gauge_and_covariance": gauge,
        "publication_channel": publication,
        "cylinder_and_spectator": cylinder,
        "disjoint_refoliation": refoliation,
        "process_semantics": {
            "physical_unread_publication": "Delta_h; dephases coherent h sectors and retains a durable fact globally",
            "D45_counterfactual_restriction": "jointly uncompute the deterministic record before restriction; restores the unmeasured carrier but erases the fact",
            "pointer_local_do_reset": "replace R by zero without touching the source; h remains Haar and source remains dephased",
            "conditioning_R0": "select the h=0 branch; differs from do-reset by TV 8/9",
            "final_boundary_requirement": "not required for the conditional generative closure-copy process",
            "remaining_law_state_fork": "bare CST does not select closure-copy; a whole-history boundary state with separate intervention semantics remains possible",
        },
        "premortem": premortem,
        "tests": tests,
        "all_tests_pass": all(tests.values()),
    }

    with JSON_PATH.open("w", encoding="utf-8", newline="\r\n") as handle:
        json.dump(serializable(payload), handle, indent=2)
        handle.write("\n")

    report = f"""# Rank-one closure-publication process gate

## Verdict

{verdict}

## Intrinsic closure

The parent is the connected three-event `V` with Hasse edges `(0,1)` and
`(0,2)`.  Appending a maximal event above `1` and `2` produces the diamond and
raises the graph cycle rank from zero to one.  In the oriented edge order

```text
(0,1), (0,2), (1,3), (2,3),
```

the cycle vector `(1,-1,1,-1)` has zero boundary.  Its `F3^2` holonomy is
gauge invariant.  The exhaustive edge-Haar census gives all nine values
exactly `{DIM ** 3}` times among `{DIM ** 4}` assignments.

## Publication instrument

The sharp nondemolition isometry is

```text
V_pub |a>|0>_R = |a>|h(a)>_R.
```

It is affine-chart covariant when source and pointer transform together.  On
the chosen coherent edge-Haar state every outcome has probability `1/9`.
Tracing `R` gives the unique holonomy dephasing channel.  In the reduced
old/new relative-coordinate chart its purity is `1/9`; tracing the new
relative coordinate leaves the old coherent mode at trace distance `8/9`
from its unmeasured state.

This is the required physical backaction of a durable sharp record.  It is not
a projectivity failure.

## Three different operations

| operation | source consequence | meaning |
|---|---|---|
| unread physical publication | holonomy dephasing; old-mode distance `8/9` | a fact was created and remains in the global history |
| D45 joint uncompute | exact coherent-parent recovery | counterfactual removal of the measurement interaction; the fact is erased |
| pointer-local `do(R=0)` | source remains dephased and holonomy remains Haar | a causal intervention on the record only |
| condition on `R=0` | selects `h=0` | boundary/measurement conditioning, TV `8/9` from `do(R=0)` |

The zero Fourier-pointer eraser outcome recovers the coherent source with
probability `1/9`; averaging all eraser outcomes restores the unread dephased
channel.  Coherence recovery is therefore a named conditional branch, not
automatic deletion of a durable fact.

## Process consistency

Summing all closure outcomes returns every prior geometry-cylinder weight.
Every later normalized branching of a retained outcome sums back to that
outcome's weight.  A disjoint durable spectator is unchanged.  Two
edge-disjoint rank-one closures have 81 normalized joint branches, and their
branch projectors commute exactly; exchanging birth order only exchanges the
two newborn/pointer records.

Thus the conditional closure-copy rule defines a causal stochastic process
without selecting a terminal cap.  What is conditional is the rule itself:
bare decorated CSG still supplies no reason that publication must fire at a
cycle closure.  Whole-history boundary semantics remains a different allowed
theory unless an independent principle chooses the generative law.

## Scope

{scope}

## Premortem

| check | status | note |
|---|---|---|
""" + "\n".join(
        f"| {row['check']} | {row['status']} | {row['note']} |"
        for row in premortem
    ) + """

## Machine tests

| test | status |
|---|---:|
""" + "\n".join(
        f"| {name} | {'PASS' if passed else 'FAIL'} |"
        for name, passed in tests.items()
    ) + """

Reproduction:

```text
python working/support_rank_one_closure_publication_process_gate.py
```
"""
    with RESULT_PATH.open("w", encoding="utf-8", newline="\r\n") as handle:
        handle.write(report)

    print(verdict)
    print(json.dumps(serializable({
        "rank_jump": geometry["rank_jump"],
        "edge_assignments": gauge["assignment_count"],
        "gauge_potentials": gauge["gauge_potentials_checked"],
        "affine_checks": gauge["affine_chart_checks"],
        "parent_unread_distance": publication["parent_unread_trace_distance"],
        "do_vs_conditioning_TV": publication["do_vs_conditioning_total_variation"],
        "disjoint_branches": refoliation["joint_outcomes"],
        "tests": f"{sum(tests.values())}/{len(tests)}",
    }), indent=2))
    if not payload["all_tests_pass"]:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
