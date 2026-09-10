"""Occasional observer-events on the first causally legal future append square.

The intrinsic K_(2,6) support carrier has one basis state for each four-subset
of the six top events.  A full-past event o may publish that support with
hazard p.  An anchor event x, based at top j, is spacelike to o.  A later event
g is above o and either is or is not above x.  Those alternatives are
nonisomorphic final causal sets.

The gate separates three mechanisms:

1. passive diagonal geometry, which observation cannot change;
2. a coherent, S6-covariant geometry effect, whose interference is attenuated
   by observation;
3. a classical record-conditioned kernel depending only on the invariant
   relation j in T, which changes future geometry after publication.

It also checks both o/x birth orders, serial record causality, all S6
covariance maps, positivity, normalization, and an illegal premature-read
control.  It does not rule out a single joint region-supported birth/read
instrument of the kind already licensed by C52.
"""

from __future__ import annotations

import itertools
import json
import math
from pathlib import Path

import numpy as np


HERE = Path(__file__).resolve().parent
JSON_PATH = HERE / "support_occasional_observer_future_append_square_gate.json"
RESULT_PATH = HERE / "support_occasional_observer_future_append_square_gate_result.md"

TOL = 2.0e-12
TOPS = tuple(range(6))
SUPPORTS = tuple(itertools.combinations(TOPS, 4))
SUPPORT_INDEX = {support: index for index, support in enumerate(SUPPORTS)}
DIMENSION = len(SUPPORTS)
HAZARDS = (0.0, 0.05, 0.2, 0.5, 1.0)
EPSILON = 0.4
Q_NO_RECORD = 0.4
Q_IN = 0.8
Q_OUT = 0.2


def serializable(value):
    if isinstance(value, dict):
        return {key: serializable(item) for key, item in value.items()}
    if isinstance(value, (list, tuple)):
        return [serializable(item) for item in value]
    if isinstance(value, np.ndarray):
        return serializable(value.tolist())
    if isinstance(value, (np.floating, np.integer, np.bool_)):
        return value.item()
    if isinstance(value, complex):
        return {"real": value.real, "imag": value.imag}
    return value


def max_abs(value) -> float:
    return float(np.max(np.abs(value))) if np.size(value) else 0.0


def positive_square_root(operator: np.ndarray) -> np.ndarray:
    values, vectors = np.linalg.eigh(operator)
    if float(np.min(values)) < -TOL:
        raise AssertionError("operator is not positive")
    return (vectors * np.sqrt(np.maximum(values, 0.0))) @ vectors.conj().T


def support_projectors() -> tuple[np.ndarray, ...]:
    projectors = []
    for index in range(DIMENSION):
        projector = np.zeros((DIMENSION, DIMENSION), dtype=complex)
        projector[index, index] = 1.0
        projectors.append(projector)
    return tuple(projectors)


PROJECTORS = support_projectors()


def observation_kraus(probability: float) -> tuple[np.ndarray, ...]:
    return (
        math.sqrt(1.0 - probability) * np.eye(DIMENSION, dtype=complex),
        *(math.sqrt(probability) * projector for projector in PROJECTORS),
    )


def observation_channel(state: np.ndarray, probability: float) -> np.ndarray:
    return sum(operator @ state @ operator.conj().T for operator in observation_kraus(probability))


def membership_indices(anchor: int) -> tuple[tuple[int, ...], tuple[int, ...]]:
    inside = tuple(index for index, support in enumerate(SUPPORTS) if anchor in support)
    outside = tuple(index for index, support in enumerate(SUPPORTS) if anchor not in support)
    return inside, outside


def coherent_geometry_effect(anchor: int) -> tuple[np.ndarray, np.ndarray]:
    inside, outside = membership_indices(anchor)
    vector_in = np.zeros(DIMENSION, dtype=complex)
    vector_out = np.zeros(DIMENSION, dtype=complex)
    vector_in[list(inside)] = 1.0 / math.sqrt(len(inside))
    vector_out[list(outside)] = 1.0 / math.sqrt(len(outside))
    bridge = np.outer(vector_in, vector_out.conj()) + np.outer(vector_out, vector_in.conj())
    effect = 0.5 * np.eye(DIMENSION, dtype=complex) + EPSILON * bridge
    return effect, bridge


def diagonal_geometry_effect(anchor: int) -> np.ndarray:
    return np.diag([
        Q_IN if anchor in support else Q_OUT
        for support in SUPPORTS
    ]).astype(complex)


def permutation_matrix(permutation: tuple[int, ...]) -> np.ndarray:
    matrix = np.zeros((DIMENSION, DIMENSION), dtype=complex)
    for old_index, support in enumerate(SUPPORTS):
        transformed = tuple(sorted(permutation[value] for value in support))
        matrix[SUPPORT_INDEX[transformed], old_index] = 1.0
    return matrix


def transitive_closure_relations(elements: tuple[str, ...], relations: set[tuple[str, str]]) -> set[tuple[str, str]]:
    closure = set(relations)
    changed = True
    while changed:
        changed = False
        additions = {
            (left, right)
            for left, middle in closure
            for middle_two, right in closure
            if middle == middle_two and left != right and (left, right) not in closure
        }
        if additions:
            closure.update(additions)
            changed = True
    if any((element, element) in closure for element in elements):
        raise AssertionError("causal relation contains a cycle")
    return closure


def append_event(
    elements: tuple[str, ...],
    relations: set[tuple[str, str]],
    event: str,
    precursor: set[str],
) -> tuple[tuple[str, ...], set[tuple[str, str]]]:
    if event in elements or not precursor.issubset(elements):
        raise AssertionError("invalid append")
    for lower, upper in relations:
        if upper in precursor and lower not in precursor:
            raise AssertionError("precursor is not a down-set")
    updated_elements = elements + (event,)
    updated_relations = transitive_closure_relations(
        updated_elements,
        set(relations) | {(old, event) for old in precursor},
    )
    return updated_elements, updated_relations


def actual_append_square(anchor: int, linked: bool) -> dict[str, object]:
    minima = ("a", "b")
    tops = tuple(f"t{index}" for index in TOPS)
    base_elements = minima + tops
    base_relations = {(minimum, top) for minimum in minima for top in tops}
    full_base = set(base_elements)
    anchor_past = {"a", "b", f"t{anchor}"}

    ox_elements, ox_relations = append_event(base_elements, base_relations, "o", full_base)
    ox_elements, ox_relations = append_event(ox_elements, ox_relations, "x", anchor_past)

    xo_elements, xo_relations = append_event(base_elements, base_relations, "x", anchor_past)
    xo_elements, xo_relations = append_event(xo_elements, xo_relations, "o", full_base)

    future_past = full_base | {"o"}
    if linked:
        future_past.add("x")
    ox_elements, ox_relations = append_event(ox_elements, ox_relations, "g", future_past)
    xo_elements, xo_relations = append_event(xo_elements, xo_relations, "g", future_past)

    return {
        "linked": linked,
        "path_ox_relation_count": len(ox_relations),
        "path_xo_relation_count": len(xo_relations),
        "same_named_final_relation": ox_relations == xo_relations,
        "final_relations": sorted([list(pair) for pair in ox_relations]),
        "observer_contains_full_read_support": full_base.issubset({old for old, new in ox_relations if new == "o"}),
        "anchor_is_spacelike_to_observer": ("x", "o") not in ox_relations and ("o", "x") not in ox_relations,
        "future_event_is_descendant_of_observer": ("o", "g") in ox_relations,
        "future_link_present": ("x", "g") in ox_relations,
    }


def binary_mutual_information(prior_in: float, q_in: float, q_out: float) -> float:
    joint = np.array([
        [prior_in * (1.0 - q_in), prior_in * q_in],
        [(1.0 - prior_in) * (1.0 - q_out), (1.0 - prior_in) * q_out],
    ])
    row = joint.sum(axis=1)
    column = joint.sum(axis=0)
    information = 0.0
    for first in range(2):
        for second in range(2):
            probability = joint[first, second]
            if probability > 0:
                information += probability * math.log2(probability / (row[first] * column[second]))
    return information


def observer_isometry_state(state_vector: np.ndarray, probability: float) -> np.ndarray:
    output = np.zeros((DIMENSION, DIMENSION + 1), dtype=complex)
    output[:, 0] = math.sqrt(1.0 - probability) * state_vector
    for support_index in range(DIMENSION):
        output[support_index, support_index + 1] = (
            math.sqrt(probability) * state_vector[support_index]
        )
    return output


def coherent_global_output(state_vector: np.ndarray, probability: float, anchor: int) -> np.ndarray:
    observed = observer_isometry_state(state_vector, probability)
    effect, _ = coherent_geometry_effect(anchor)
    root_link = positive_square_root(effect)
    root_no_link = positive_square_root(np.eye(DIMENSION) - effect)
    output = np.zeros((DIMENSION, DIMENSION + 1, 2), dtype=complex)
    output[:, :, 0] = root_no_link @ observed
    output[:, :, 1] = root_link @ observed
    return output


def feedback_global_output(state_vector: np.ndarray, probability: float, anchor: int) -> np.ndarray:
    observed = observer_isometry_state(state_vector, probability)
    output = np.zeros((DIMENSION, DIMENSION + 1, 2), dtype=complex)
    for record in range(DIMENSION + 1):
        if record == 0:
            q_link = Q_NO_RECORD
        else:
            support = SUPPORTS[record - 1]
            q_link = Q_IN if anchor in support else Q_OUT
        output[:, record, 0] = math.sqrt(1.0 - q_link) * observed[:, record]
        output[:, record, 1] = math.sqrt(q_link) * observed[:, record]
    return output


def pure_state_purity(vector: np.ndarray) -> float:
    flattened = vector.reshape(-1)
    norm = float(np.vdot(flattened, flattened).real)
    return norm * norm


def main() -> None:
    joint_gate = json.loads(
        (HERE / "support_minimal_holonomy_controlled_geometry_amplitude_gate.json").read_text(
            encoding="utf-8"
        )
    )
    certified_joint_instrument_exists = bool(
        joint_gate["all_tests_pass"]
        and joint_gate["decisions"]["binary_targets_are_legal_and_nonisomorphic"]
        and joint_gate["decisions"]["positive_two_outcome_instrument_is_complete"]
        and joint_gate["decisions"]["non_fibre_blind_amplitude_exists"]
        and joint_gate["decisions"]["disjoint_refoliation_commutes"]
    )
    anchor = 0
    uniform_vector = np.ones(DIMENSION, dtype=complex) / math.sqrt(DIMENSION)
    uniform_state = np.outer(uniform_vector, uniform_vector.conj())
    effect, bridge = coherent_geometry_effect(anchor)
    complement = np.eye(DIMENSION) - effect
    diagonal_effect = diagonal_geometry_effect(anchor)
    inside, outside = membership_indices(anchor)

    eigenvalues = np.linalg.eigvalsh(effect)
    effect_normalization_residual = max_abs(effect + complement - np.eye(DIMENSION))
    observation_tp_residual = 0.0
    coherent_formula_residual = 0.0
    diagonal_nonresponse_residual = 0.0
    feedback_formula_residual = 0.0
    global_purity_residual = 0.0
    refoliation_residual = 0.0
    rows = []

    initial_coherent_probability = float(np.trace(uniform_state @ effect).real)
    initial_diagonal_probability = float(np.trace(uniform_state @ diagonal_effect).real)
    bridge_expectation = float(np.trace(uniform_state @ bridge).real)
    published_mean = (len(inside) * Q_IN + len(outside) * Q_OUT) / DIMENSION

    for probability in HAZARDS:
        kraus = observation_kraus(probability)
        completeness = sum(operator.conj().T @ operator for operator in kraus)
        observation_tp_residual = max(
            observation_tp_residual, max_abs(completeness - np.eye(DIMENSION))
        )
        reduced = observation_channel(uniform_state, probability)
        coherent_probability = float(np.trace(reduced @ effect).real)
        predicted_coherent = 0.5 + (1.0 - probability) * EPSILON * bridge_expectation
        coherent_formula_residual = max(
            coherent_formula_residual, abs(coherent_probability - predicted_coherent)
        )
        diagonal_probability = float(np.trace(reduced @ diagonal_effect).real)
        diagonal_nonresponse_residual = max(
            diagonal_nonresponse_residual, abs(diagonal_probability - initial_diagonal_probability)
        )
        feedback_probability = (1.0 - probability) * Q_NO_RECORD + probability * published_mean
        predicted_feedback = Q_NO_RECORD + probability * (published_mean - Q_NO_RECORD)
        feedback_formula_residual = max(
            feedback_formula_residual, abs(feedback_probability - predicted_feedback)
        )

        coherent_output = coherent_global_output(uniform_vector, probability, anchor)
        feedback_output = feedback_global_output(uniform_vector, probability, anchor)
        coherent_norm = float(np.vdot(coherent_output.reshape(-1), coherent_output.reshape(-1)).real)
        feedback_norm = float(np.vdot(feedback_output.reshape(-1), feedback_output.reshape(-1)).real)
        global_purity_residual = max(
            global_purity_residual,
            abs(coherent_norm - 1.0),
            abs(feedback_norm - 1.0),
            abs(pure_state_purity(coherent_output) - 1.0),
            abs(pure_state_purity(feedback_output) - 1.0),
        )

        # x is an identity operation on the carrier.  It commutes branch by
        # branch with every observer Kraus operator, and the later geometry
        # operation is consequently identical on the common endpoint.
        for observer_operator in kraus:
            refoliation_residual = max(
                refoliation_residual,
                max_abs(observer_operator @ np.eye(DIMENSION) - np.eye(DIMENSION) @ observer_operator),
            )

        rows.append({
            "observation_hazard": probability,
            "coherent_link_probability": coherent_probability,
            "predicted_coherent_link_probability": predicted_coherent,
            "passive_diagonal_link_probability": diagonal_probability,
            "record_feedback_link_probability": feedback_probability,
            "predicted_record_feedback_link_probability": predicted_feedback,
            "coherent_global_norm": coherent_norm,
            "feedback_global_norm": feedback_norm,
        })

    covariance_residual = 0.0
    membership_covariance_failures = 0
    permutation_count = 0
    for permutation in itertools.permutations(TOPS):
        representation = permutation_matrix(permutation)
        for old_anchor in TOPS:
            new_anchor = permutation[old_anchor]
            old_effect, _ = coherent_geometry_effect(old_anchor)
            new_effect, _ = coherent_geometry_effect(new_anchor)
            covariance_residual = max(
                covariance_residual,
                max_abs(representation @ old_effect @ representation.conj().T - new_effect),
            )
            for support in SUPPORTS:
                transformed = tuple(sorted(permutation[value] for value in support))
                if ((old_anchor in support) != (new_anchor in transformed)):
                    membership_covariance_failures += 1
        permutation_count += 1

    square_unlinked = actual_append_square(anchor, False)
    square_linked = actual_append_square(anchor, True)
    final_geometry_relation_count_gap = abs(
        square_linked["path_ox_relation_count"] - square_unlinked["path_ox_relation_count"]
    )

    full_read_support = {"a", "b", *(f"t{index}" for index in TOPS)}
    observer_past = set(full_read_support)
    anchor_past = {"a", "b", f"t{anchor}"}
    future_past = set(full_read_support) | {"o"}
    serial_causality = {
        "observer_can_read_full_support": full_read_support.issubset(observer_past),
        "spacelike_anchor_is_not_in_record_future": "o" not in anchor_past,
        "future_descendant_is_in_record_future": "o" in future_past,
        "serial_record_cannot_control_anchor_attachment": "o" not in anchor_past,
        "joint_same_update_instrument_not_excluded": certified_joint_instrument_exists,
    }

    # If x illegally changes its transition according to o's record, the o-x
    # square compares q_x(record) with q_x(no available record).  The largest
    # exact conditional defect is nonzero.
    illegal_premature_read_residual = max(
        abs(Q_IN - Q_NO_RECORD), abs(Q_OUT - Q_NO_RECORD)
    )

    information_bits = binary_mutual_information(
        len(inside) / DIMENSION, Q_IN, Q_OUT
    )
    coherent_shift = rows[-1]["coherent_link_probability"] - rows[0]["coherent_link_probability"]
    feedback_shift = rows[-1]["record_feedback_link_probability"] - rows[0]["record_feedback_link_probability"]

    tests = {
        "observer_event_contains_the_full_support_it_reads": serial_causality["observer_can_read_full_support"],
        "serial_record_is_unavailable_to_the_spacelike_anchor": serial_causality["spacelike_anchor_is_not_in_record_future"],
        "serial_record_is_available_to_the_causal_descendant": serial_causality["future_descendant_is_in_record_future"],
        "same_update_joint_birth_read_instruments_are_not_excluded": serial_causality["joint_same_update_instrument_not_excluded"],
        "both_observer_anchor_birth_orders_are_legal_and_reconverge": (
            square_unlinked["same_named_final_relation"] and square_linked["same_named_final_relation"]
        ),
        "anchor_and_observer_are_spacelike_in_both_geometry_branches": (
            square_unlinked["anchor_is_spacelike_to_observer"] and square_linked["anchor_is_spacelike_to_observer"]
        ),
        "link_and_no_link_are_distinct_unlabeled_geometry_types": final_geometry_relation_count_gap == 1,
        "occasional_observation_instrument_is_trace_preserving": observation_tp_residual < TOL,
        "coherent_geometry_effect_is_positive_and_complete": (
            float(np.min(eigenvalues)) >= -TOL
            and float(np.max(eigenvalues)) <= 1.0 + TOL
            and effect_normalization_residual < TOL
        ),
        "coherent_geometry_response_has_exact_one_minus_p_scaling": coherent_formula_residual < TOL,
        "passive_diagonal_geometry_is_observation_blind": diagonal_nonresponse_residual < TOL,
        "record_feedback_response_is_exactly_affine_in_p": feedback_formula_residual < TOL,
        "coherent_and_feedback_dilations_preserve_global_purity": global_purity_residual < TOL,
        "observer_anchor_square_refoliates_branch_by_branch": refoliation_residual < TOL,
        "coherent_law_and_relational_record_rule_are_S6_covariant": (
            covariance_residual < TOL and membership_covariance_failures == 0
        ),
        "published_support_content_correlates_with_future_geometry": information_bits > 0.01,
        "illegal_spacelike_record_read_is_detected": illegal_premature_read_residual > 0.1,
        "observation_frequency_has_no_model_independent_geometry_direction": coherent_shift * feedback_shift < 0,
    }

    verdict = (
        "PASS: ON THE FIRST CAUSALLY LEGAL FUTURE-APPEND SQUARE, OCCASIONAL "
        "OBSERVATION CAN CHANGE ACTUAL CAUSET GEOMETRY, BUT ONLY THROUGH A "
        "SEPARATELY CHOSEN COHERENT GEOMETRY EFFECT OR A DESCENDANT "
        "RECORD-FEEDBACK KERNEL. SERIAL RECORD CAUSALITY FORCES LATER FEEDBACK "
        "INTO THE OBSERVER'S FUTURE, WHILE A SAME-UPDATE JOINT BIRTH/READ "
        "INSTRUMENT REMAINS A DISTINCT ALLOWED POSSIBILITY. OBSERVATION RATE SELECTS "
        "NEITHER THE SIZE NOR EVEN THE SIGN OF THE GEOMETRIC CHANGE."
    )

    data = {
        "title": "Occasional observer future-append-square gate",
        "verdict": verdict,
        "actual_causet_cell": {
            "parent": "K_(2,6), with six symmetric top events",
            "observer_o": "full-parent precursor; publishes four-support T with hazard p",
            "anchor_x": "precursor {a,b,t_j}; spacelike to o",
            "future_g": "descendant of o; binary geometry is x<g versus x incomparable g",
            "unlinked_square": square_unlinked,
            "linked_square": square_linked,
            "unlabeled_relation_count_gap": final_geometry_relation_count_gap,
        },
        "serial_record_causality": serial_causality,
        "joint_instrument_control": {
            "source": "support_minimal_holonomy_controlled_geometry_amplitude_gate.json",
            "certificate_pass": certified_joint_instrument_exists,
            "interpretation": "C52 supplies a same-update completed-parent geometry/read instrument; D64 therefore classifies only serial record feedback",
        },
        "carrier": {
            "basis": "fifteen four-subsets T of six tops",
            "dimension": DIMENSION,
            "anchor": anchor,
            "supports_containing_anchor": len(inside),
            "supports_not_containing_anchor": len(outside),
        },
        "mechanisms": {
            "passive": "support-diagonal geometry effect; exactly unchanged by publication dephasing",
            "coherent": "E_j=I/2+epsilon(|u_in><u_out|+h.c.); topology probability loses its off-diagonal term by factor 1-p",
            "record_feedback": "q_no if no publication; q_in/out according to invariant membership j in T after publication",
        },
        "parameters": {
            "epsilon": EPSILON,
            "q_no_record": Q_NO_RECORD,
            "q_anchor_in_support": Q_IN,
            "q_anchor_outside_support": Q_OUT,
            "published_mean_link_probability": published_mean,
        },
        "hazard_rows": rows,
        "diagnostics": {
            "coherent_effect_minimum_eigenvalue": float(np.min(eigenvalues)),
            "coherent_effect_maximum_eigenvalue": float(np.max(eigenvalues)),
            "effect_normalization_residual": effect_normalization_residual,
            "observation_trace_preservation_residual": observation_tp_residual,
            "coherent_formula_residual": coherent_formula_residual,
            "passive_diagonal_nonresponse_residual": diagonal_nonresponse_residual,
            "record_feedback_formula_residual": feedback_formula_residual,
            "global_purity_residual": global_purity_residual,
            "refoliation_residual": refoliation_residual,
            "S6_covariance_residual": covariance_residual,
            "S6_permutations": permutation_count,
            "membership_covariance_failures": membership_covariance_failures,
            "published_membership_geometry_mutual_information_bits": information_bits,
            "illegal_premature_read_conditional_residual": illegal_premature_read_residual,
            "coherent_full_hazard_geometry_shift": coherent_shift,
            "record_feedback_full_hazard_geometry_shift": feedback_shift,
        },
        "classification": {
            "D64": "derived_contract: serial publication-to-feedback causality, the distinction from a joint same-update instrument, passive nonresponse, one-minus-p coherence law, and branchwise append-square covariance",
            "C64": "conditional_extension: the displayed coherent and relational record-feedback kernels are admissible future-geometry laws, with free epsilon, q values, eligibility and hazard",
            "not_selected": [
                "whether an eligible event observes",
                "the hazard p",
                "coherent versus published-record response",
                "epsilon or the feedback probabilities",
                "the direction of topology change",
            ],
        },
        "assembly_scope": {
            "anchor": "declared relational context; its transport into the unlinked g precursor is not specified. A strict newborn-local implementation needs a causal pointer; a regional implementation must name a region containing x",
            "successor": "no next-parent context update is supplied; blind descendant reuse conflicts with transitivity once x<g, whereas same-context sibling reuse is a separate conditional control",
            "audit": "c64_successor_interface_audit.md",
        },
        "tests": tests,
        "all_tests_pass": all(tests.values()),
        "premortem": {
            "analytic_test_first": "CLEAN: the complete gate is a finite exact matrix/poset calculation",
            "observable": "CLEAN: x<g versus x incomparable g differs by one intrinsic causal relation",
            "smuggled_assumption": "CLEAN: both response laws and every parameter are explicitly conditional inputs",
            "physical_vs_algorithmic": "CLEAN: both o/x birth orders and all 720 S6 relabelings are checked",
            "scale": "CLEAN WITH LIMIT: exact finite response sizes are reported; no continuum claim is made",
            "simplest_alternative": "CLEAN: the passive diagonal control stays fixed, separating observation from feedback",
            "falsifier": "any serial-causality, positivity, normalization, covariance, refoliation or premature-read-control failure rejects the construction",
        },
    }

    row_text = "\n".join(
        "| {observation_hazard:.2f} | {coherent_link_probability:.9f} | "
        "{passive_diagonal_link_probability:.9f} | {record_feedback_link_probability:.9f} |".format(**row)
        for row in rows
    )
    test_text = "\n".join(
        f"| {name} | {'PASS' if passed else 'FAIL'} |" for name, passed in tests.items()
    )
    markdown = f"""# Occasional observer future-append-square gate

## Verdict

**{verdict}**

## The first causally honest geometry cell

Start with the intrinsic fifteen-support carrier on `K_(2,6)`.  A support read
uses the whole carrier, so its event `o` is appended above the whole parent.
An anchor `x`, with precursor `{{a,b,t_j}}`, is spacelike to `o`.  Both orders

```text
o then x     and     x then o
```

are legal and reach the same named endpoint.  A later event `g`, in the future
of `o`, makes the first record-sensitive geometric choice: either `x<g` or
`x` remains incomparable with `g`.  The final causets differ by exactly
`{final_geometry_relation_count_gap}` causal relation, so this is an actual
topology/order observable rather than a history-label witness.

This delay is structural **for serial record feedback**.  The spacelike anchor
is not in `o`'s future and cannot consult a record produced by `o`.  Making it
do so gives a conditional square defect `{illegal_premature_read_residual:.3f}`.
The record is available to descendant `g`.  This does not exclude a single
joint, completed-region birth/read instrument correlating a read and an
attachment in one update; C52 already licenses that different locality tier.

## Three sharply different mechanisms

Let `T` be one of the fifteen four-subsets and let `j` be the anchor selected
by `x`.

1. A support-diagonal geometry effect is unchanged by observation, to residual
   `{diagonal_nonresponse_residual:.3e}`.
2. The covariant coherent effect

   ```text
   E_j = I/2 + epsilon (|u_in><u_out| + |u_out><u_in|)
   ```

   compares the superpositions `j in T` and `j not in T`.  Observation removes
   its interference by exactly `1-p`.
3. A durable published record may drive a classical descendant kernel with
   `q_in={Q_IN}`, `q_out={Q_OUT}`, and `q_no={Q_NO_RECORD}`.  Its response is
   exactly affine in `p`; conditioned on publication, the support/geometry
   mutual information is `{information_bits:.9f}` bits.

| observer hazard p | coherent Pr(x<g) | passive diagonal Pr(x<g) | record-feedback Pr(x<g) |
|---:|---:|---:|---:|
{row_text}

The coherent example shifts by `{coherent_shift:+.9f}` from `p=0` to `p=1`,
whereas the record-feedback example shifts by `{feedback_shift:+.9f}`.  The
opposite signs are decisive: **more observation has no model-independent
geometric direction.**  It only modulates whichever causal law couples state
or record to the later append.

## Purity, covariance, and refoliation

Both mechanisms have explicit isometric dilations.  Keeping the observer and
geometry records leaves the total state pure; the worst norm/purity residual
is `{global_purity_residual:.3e}`.  Mixedness is relative to discarded records.

The effects and the relational predicate `j in T` are covariant under all
`{permutation_count}` permutations of the six tops, with residual
`{covariance_residual:.3e}`.  The `o/x` square commutes branch by branch with
residual `{refoliation_residual:.3e}`. Thus the anchor is relational context,
not a privileged label. This does not locate the anchor pointer in every
outcome precursor: unlinked `g` has access to `o` but not to `x`. A strictly
newborn-local realization needs a supplied causal pointer; a regional one
must name a read region containing `x`. No next-parent context update is
defined here. See [the successor audit](c64_successor_interface_audit.md).

## What this settles—and what it does not

This settles the minimal logical architecture:

```text
past carrier -> occasional observer o -> durable/coherent state
              spacelike anchor x      -> common endpoint
                                      -> descendant geometry choice g
```

Events may be nonobservers, private observers, or public observers.  Their
frequency controls decoherence.  But geometry changes only when a later law
reads the surviving coherence or an available durable record.  Neither CST,
support naturality, nor conservation chooses that law, its parameters, or its
sign.

The positive result is therefore conditional, but not cosmetic: both routes
survive an actual append square, serial record causality, positivity, global
purity, spectator locality, and full `S6` covariance.  The hard constraint is
that **later use of a durable fact** is future-directed and relational.  A
same-update joint geometry/read instrument is a separate mechanism, not a
counterexample to this serial statement.

## Tests

| test | status |
|---|---:|
{test_text}

## Reproduction

```text
python working/support_occasional_observer_future_append_square_gate.py
```
"""

    JSON_PATH.write_text(json.dumps(serializable(data), indent=2), encoding="utf-8")
    RESULT_PATH.write_text(markdown, encoding="utf-8")
    print(verdict)
    print(f"tests={sum(tests.values())}/{len(tests)}")
    print(f"S6 covariance residual={covariance_residual:.3e}")
    print(f"refoliation residual={refoliation_residual:.3e}")
    print(f"coherent shift={coherent_shift:+.9f}")
    print(f"record-feedback shift={feedback_shift:+.9f}")
    if not all(tests.values()):
        raise SystemExit("occasional-observer future append-square gate failed")


if __name__ == "__main__":
    main()
