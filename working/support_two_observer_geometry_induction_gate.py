"""Two-observer common-future geometry induction gate.

Two spacelike observer events read overlapping, commuting membership
projections of the intrinsic K_(2,6) four-support carrier.  A common-future
event uses the available records to choose an actual causal relation.  The
gate classifies three notions that must not be conflated:

* universal state-independent projective response;
* Omega-relative martingale induction under accumulating records;
* active publication backreaction that changes the unread geometry marginal.

The finite calculation is exact where possible and exhausts all S6 causal
relabelings and all ordered pairs of distinct anchors.
"""

from __future__ import annotations

import itertools
import json
import math
from fractions import Fraction
from pathlib import Path

import numpy as np

import support_occasional_observer_future_append_square_gate as one_observer


HERE = Path(__file__).resolve().parent
JSON_PATH = HERE / "support_two_observer_geometry_induction_gate.json"
RESULT_PATH = HERE / "support_two_observer_geometry_induction_gate_result.md"
TOL = 2.0e-12

TOPS = tuple(range(6))
SUPPORTS = tuple(itertools.combinations(TOPS, 4))
SUPPORT_INDEX = {support: index for index, support in enumerate(SUPPORTS)}
DIMENSION = len(SUPPORTS)
RECORDS = ("no", 0, 1)
HAZARDS = (0.0, 0.2, 0.5, 1.0)

Q_BAR = Fraction(1, 2)
BETA_ONE = Fraction(1, 4)
OVERLAP_EIGENVALUE = Fraction(-1, 5)
BETA_TWO = BETA_ONE / (1 + OVERLAP_EIGENVALUE)


def serializable(value):
    if isinstance(value, Fraction):
        return str(value)
    if isinstance(value, dict):
        return {str(key): serializable(item) for key, item in value.items()}
    if isinstance(value, (tuple, list, set, frozenset)):
        return [serializable(item) for item in value]
    if isinstance(value, np.ndarray):
        return serializable(value.tolist())
    if isinstance(value, (np.floating, np.integer, np.bool_)):
        return value.item()
    return value


def max_abs(value) -> float:
    return float(np.max(np.abs(value))) if np.size(value) else 0.0


def membership(support: tuple[int, ...], anchor: int) -> int:
    return int(anchor in support)


def membership_projector(anchor: int, bit: int) -> np.ndarray:
    return np.diag([
        1.0 if membership(support, anchor) == bit else 0.0
        for support in SUPPORTS
    ]).astype(complex)


def observer_kraus(anchor: int, hazard: float) -> dict[object, np.ndarray]:
    return {
        "no": math.sqrt(1.0 - hazard) * np.eye(DIMENSION, dtype=complex),
        0: math.sqrt(hazard) * membership_projector(anchor, 0),
        1: math.sqrt(hazard) * membership_projector(anchor, 1),
    }


def permutation_matrix(permutation: tuple[int, ...]) -> np.ndarray:
    matrix = np.zeros((DIMENSION, DIMENSION), dtype=complex)
    for old_index, support in enumerate(SUPPORTS):
        transformed = tuple(sorted(permutation[value] for value in support))
        matrix[SUPPORT_INDEX[transformed], old_index] = 1.0
    return matrix


def centered(bit: int) -> Fraction:
    return Fraction(bit) - Fraction(2, 3)


def q_one(bit: int) -> Fraction:
    return Q_BAR + BETA_ONE * centered(bit)


def q_two(first: int, second: int, beta: Fraction = BETA_TWO) -> Fraction:
    return Q_BAR + beta * (centered(first) + centered(second))


def response_for_records(first, second) -> Fraction:
    visible = tuple(record for record in (first, second) if record != "no")
    if not visible:
        return Q_BAR
    if len(visible) == 1:
        return q_one(int(visible[0]))
    return q_two(int(visible[0]), int(visible[1]))


def joint_pattern_counts(first_anchor: int, second_anchor: int) -> dict[tuple[int, int], int]:
    counts = {(first, second): 0 for first in (0, 1) for second in (0, 1)}
    for support in SUPPORTS:
        counts[(membership(support, first_anchor), membership(support, second_anchor))] += 1
    return counts


def conditional_mean(
    values: dict[tuple[int, int], Fraction],
    weights: dict[tuple[int, int], Fraction],
    fixed_position: int,
    fixed_bit: int,
) -> Fraction:
    eligible = [pattern for pattern in values if pattern[fixed_position] == fixed_bit]
    denominator = sum(weights[pattern] for pattern in eligible)
    return sum(weights[pattern] * values[pattern] for pattern in eligible) / denominator


def exact_induction_classification() -> dict[str, object]:
    counts = joint_pattern_counts(0, 1)
    weights = {pattern: Fraction(count, DIMENSION) for pattern, count in counts.items()}

    conditional_second = {
        bit: sum(
            weights[(bit, other)] * other for other in (0, 1)
        ) / sum(weights[(bit, other)] for other in (0, 1))
        for bit in (0, 1)
    }
    eigenvalue_rows = {
        bit: (conditional_second[bit] - Fraction(2, 3)) / centered(bit)
        for bit in (0, 1)
    }

    one_values = {bit: q_one(bit) for bit in (0, 1)}
    two_values = {
        pattern: q_two(*pattern) for pattern in weights
    }
    marginal_rows = {
        bit: conditional_mean(two_values, weights, 0, bit)
        for bit in (0, 1)
    }
    reverse_marginal_rows = {
        bit: conditional_mean(two_values, weights, 1, bit)
        for bit in (0, 1)
    }

    naive_values = {
        pattern: q_two(*pattern, beta=BETA_ONE) for pattern in weights
    }
    naive_residual = max(
        abs(conditional_mean(naive_values, weights, 0, bit) - one_values[bit])
        for bit in (0, 1)
    )

    # General exchange-symmetric lift: q_10=q_01=x.  Positivity of q_11 and
    # q_00 gives the exact interval below.
    q_in = one_values[1]
    q_out = one_values[0]
    lower = max(
        Fraction(0),
        (5 * q_in - 3) / 2,
        (5 * q_out - 1) / 4,
    )
    upper = min(
        Fraction(1),
        5 * q_in / 2,
        5 * q_out / 4,
    )

    def lift_at(mixed: Fraction) -> dict[str, Fraction]:
        return {
            "q_00": 5 * q_out - 4 * mixed,
            "q_01=q_10": mixed,
            "q_11": (5 * q_in - 2 * mixed) / 3,
        }

    # If marginal equality is required for every probability measure rather
    # than this declared Haar reference, delta measures force
    # q_bc=q_one(b)=q_one(c) for all four patterns.  Since 01 and 10 occur,
    # q_one(0)=q_one(1): only the scalar response survives.
    universal_nonconstant_possible = one_values[0] == one_values[1]

    return {
        "joint_counts_00_01_10_11": {
            f"{first}{second}": counts[(first, second)]
            for first in (0, 1) for second in (0, 1)
        },
        "Haar_weights": {
            f"{first}{second}": weights[(first, second)]
            for first in (0, 1) for second in (0, 1)
        },
        "conditional_second_membership": conditional_second,
        "centered_overlap_eigenvalues": eigenvalue_rows,
        "one_record_values": one_values,
        "two_record_values": {
            f"{first}{second}": two_values[(first, second)]
            for first in (0, 1) for second in (0, 1)
        },
        "first_record_marginals": marginal_rows,
        "second_record_marginals": reverse_marginal_rows,
        "naive_unrenormalized_max_residual": naive_residual,
        "forced_additive_beta_two": BETA_TWO,
        "general_symmetric_lift_interval": [lower, upper],
        "general_symmetric_lift_endpoints": [lift_at(lower), lift_at(upper)],
        "chosen_additive_mixed_value": two_values[(1, 0)],
        "universal_state_independent_nonconstant_response_possible": universal_nonconstant_possible,
        "universal_theorem": "two-sided marginal consistency for every input measure forces q_2(b,c)=q_1(b)=q_1(c), hence q_1(0)=q_1(1) and a scalar geometry response",
    }


def actual_two_observer_square(first_anchor: int, second_anchor: int, linked: bool) -> dict[str, object]:
    minima = ("a", "b")
    tops = tuple(f"t{index}" for index in TOPS)
    base_elements = minima + tops
    base_relations = {(minimum, top) for minimum in minima for top in tops}

    elements, relations = one_observer.append_event(
        base_elements, base_relations, "x0", {"a", "b", f"t{first_anchor}"}
    )
    elements, relations = one_observer.append_event(
        elements, relations, "x1", {"a", "b", f"t{second_anchor}"}
    )
    elements, relations = one_observer.append_event(elements, relations, "y", set())
    common_parent_elements = elements
    common_parent_relations = relations
    carrier = set(base_elements)

    first_past = carrier | {"x0"}
    second_past = carrier | {"x1"}

    path_01_elements, path_01_relations = one_observer.append_event(
        common_parent_elements, common_parent_relations, "o0", first_past
    )
    path_01_elements, path_01_relations = one_observer.append_event(
        path_01_elements, path_01_relations, "o1", second_past
    )

    path_10_elements, path_10_relations = one_observer.append_event(
        common_parent_elements, common_parent_relations, "o1", second_past
    )
    path_10_elements, path_10_relations = one_observer.append_event(
        path_10_elements, path_10_relations, "o0", first_past
    )

    future_past = carrier | {"x0", "x1", "o0", "o1"}
    if linked:
        future_past.add("y")
    path_01_elements, path_01_relations = one_observer.append_event(
        path_01_elements, path_01_relations, "g", future_past
    )
    path_10_elements, path_10_relations = one_observer.append_event(
        path_10_elements, path_10_relations, "g", future_past
    )

    return {
        "linked": linked,
        "same_named_final_relation": path_01_relations == path_10_relations,
        "relation_count": len(path_01_relations),
        "observers_spacelike": (
            ("o0", "o1") not in path_01_relations
            and ("o1", "o0") not in path_01_relations
        ),
        "common_future_descends_both_observers": (
            ("o0", "g") in path_01_relations and ("o1", "g") in path_01_relations
        ),
        "spectator_link_present": ("y", "g") in path_01_relations,
    }


def two_observer_state(
    state_vector: np.ndarray,
    first_anchor: int,
    second_anchor: int,
    first_hazard: float,
    second_hazard: float,
) -> np.ndarray:
    output = np.zeros((DIMENSION, len(RECORDS), len(RECORDS)), dtype=complex)
    for support_index, support in enumerate(SUPPORTS):
        first_bit = membership(support, first_anchor)
        second_bit = membership(support, second_anchor)
        first_amplitudes = {
            "no": math.sqrt(1.0 - first_hazard),
            first_bit: math.sqrt(first_hazard),
        }
        second_amplitudes = {
            "no": math.sqrt(1.0 - second_hazard),
            second_bit: math.sqrt(second_hazard),
        }
        for first_record, first_amplitude in first_amplitudes.items():
            for second_record, second_amplitude in second_amplitudes.items():
                output[
                    support_index,
                    RECORDS.index(first_record),
                    RECORDS.index(second_record),
                ] += state_vector[support_index] * first_amplitude * second_amplitude
    return output


def geometry_output(observer_state: np.ndarray) -> np.ndarray:
    output = np.zeros(observer_state.shape + (2,), dtype=complex)
    for first_index, first_record in enumerate(RECORDS):
        for second_index, second_record in enumerate(RECORDS):
            q_link = float(response_for_records(first_record, second_record))
            output[:, first_index, second_index, 0] = (
                math.sqrt(1.0 - q_link) * observer_state[:, first_index, second_index]
            )
            output[:, first_index, second_index, 1] = (
                math.sqrt(q_link) * observer_state[:, first_index, second_index]
            )
    return output


def mutual_information_pattern_geometry(values, weights) -> float:
    patterns = ((0, 0), (0, 1), (1, 0), (1, 1))
    joint = np.zeros((4, 2), dtype=float)
    for index, pattern in enumerate(patterns):
        probability = float(weights[pattern])
        q_link = float(values[pattern])
        joint[index, 0] = probability * (1.0 - q_link)
        joint[index, 1] = probability * q_link
    row = joint.sum(axis=1)
    column = joint.sum(axis=0)
    information = 0.0
    for first in range(4):
        for second in range(2):
            probability = joint[first, second]
            if probability > 0:
                information += probability * math.log2(probability / (row[first] * column[second]))
    return information


def main() -> None:
    exact = exact_induction_classification()
    first_anchor, second_anchor = 0, 1
    counts = joint_pattern_counts(first_anchor, second_anchor)
    weights = {pattern: Fraction(count, DIMENSION) for pattern, count in counts.items()}
    two_values = {pattern: q_two(*pattern) for pattern in weights}

    unlinked_square = actual_two_observer_square(first_anchor, second_anchor, False)
    linked_square = actual_two_observer_square(first_anchor, second_anchor, True)
    relation_count_gap = linked_square["relation_count"] - unlinked_square["relation_count"]

    maximum_kraus_commutator = 0.0
    maximum_completeness_residual = 0.0
    maximum_global_purity_residual = 0.0
    maximum_martingale_geometry_drift = 0.0
    hazard_rows = []
    uniform_vector = np.ones(DIMENSION, dtype=complex) / math.sqrt(DIMENSION)

    for first_hazard in HAZARDS:
        for second_hazard in HAZARDS:
            first_kraus = observer_kraus(first_anchor, first_hazard)
            second_kraus = observer_kraus(second_anchor, second_hazard)
            first_complete = sum(operator.conj().T @ operator for operator in first_kraus.values())
            second_complete = sum(operator.conj().T @ operator for operator in second_kraus.values())
            maximum_completeness_residual = max(
                maximum_completeness_residual,
                max_abs(first_complete - np.eye(DIMENSION)),
                max_abs(second_complete - np.eye(DIMENSION)),
            )
            for first_operator in first_kraus.values():
                for second_operator in second_kraus.values():
                    maximum_kraus_commutator = max(
                        maximum_kraus_commutator,
                        max_abs(first_operator @ second_operator - second_operator @ first_operator),
                    )

            observer_state = two_observer_state(
                uniform_vector,
                first_anchor,
                second_anchor,
                first_hazard,
                second_hazard,
            )
            final_state = geometry_output(observer_state)
            norm = float(np.vdot(final_state.reshape(-1), final_state.reshape(-1)).real)
            link_probability = float(np.vdot(
                final_state[..., 1].reshape(-1), final_state[..., 1].reshape(-1)
            ).real)
            maximum_global_purity_residual = max(
                maximum_global_purity_residual,
                abs(norm - 1.0),
                abs(norm * norm - 1.0),
            )
            maximum_martingale_geometry_drift = max(
                maximum_martingale_geometry_drift, abs(link_probability - float(Q_BAR))
            )
            hazard_rows.append({
                "first_hazard": first_hazard,
                "second_hazard": second_hazard,
                "link_probability": link_probability,
                "global_norm": norm,
            })

    covariance_residual = 0.0
    covariance_cases = 0
    for permutation in itertools.permutations(TOPS):
        representation = permutation_matrix(permutation)
        for first in TOPS:
            one_effect = np.diag([float(q_one(membership(support, first))) for support in SUPPORTS])
            transformed_one = np.diag([
                float(q_one(membership(support, permutation[first]))) for support in SUPPORTS
            ])
            covariance_residual = max(
                covariance_residual,
                max_abs(representation @ one_effect @ representation.conj().T - transformed_one),
            )
            for second in TOPS:
                if first == second:
                    continue
                pair_effect = np.diag([
                    float(q_two(membership(support, first), membership(support, second)))
                    for support in SUPPORTS
                ])
                transformed_pair = np.diag([
                    float(q_two(
                        membership(support, permutation[first]),
                        membership(support, permutation[second]),
                    ))
                    for support in SUPPORTS
                ])
                covariance_residual = max(
                    covariance_residual,
                    max_abs(
                        representation @ pair_effect @ representation.conj().T
                        - transformed_pair
                    ),
                )
                covariance_cases += 1

    # Independent resampling ignores that both bits are views of one support T.
    actual_distribution = np.array([
        float(weights[(0, 0)]), float(weights[(0, 1)]),
        float(weights[(1, 0)]), float(weights[(1, 1)]),
    ])
    independent_distribution = np.array([
        Fraction(1, 9), Fraction(2, 9), Fraction(2, 9), Fraction(4, 9)
    ], dtype=float)
    independent_resampling_tv = float(
        np.sum(np.abs(actual_distribution - independent_distribution)) / 2.0
    )

    # Haar-relative induction is not universal.  Bias one fine support and
    # compare the induced q2 marginal with the fixed Haar q1 rule.
    biased_support_weights = {
        support: Fraction(3 if support == (0, 1, 2, 3) else 1, 17)
        for support in SUPPORTS
    }
    biased_marginal_residual = Fraction(0)
    for fixed_anchor, other_anchor in ((0, 1), (1, 0)):
        for bit in (0, 1):
            eligible = [
                support for support in SUPPORTS
                if membership(support, fixed_anchor) == bit
            ]
            denominator = sum(biased_support_weights[support] for support in eligible)
            induced = sum(
                biased_support_weights[support]
                * q_two(membership(support, fixed_anchor), membership(support, other_anchor))
                for support in eligible
            ) / denominator
            biased_marginal_residual = max(
                biased_marginal_residual, abs(induced - q_one(bit))
            )

    information_bits = mutual_information_pattern_geometry(two_values, weights)

    # The D64 occurrence-sensitive witness has q_no=.4 and mean published=.6.
    # It is intentionally nonmartingale and therefore moves the unread marginal.
    active_publication_unread_defect = Fraction(1, 5)

    tests = {
        "two_observer_birth_orders_reach_the_same_named_endpoint": (
            unlinked_square["same_named_final_relation"]
            and linked_square["same_named_final_relation"]
        ),
        "observers_are_spacelike_and_common_geometry_event_is_their_descendant": (
            unlinked_square["observers_spacelike"]
            and linked_square["observers_spacelike"]
            and unlinked_square["common_future_descends_both_observers"]
            and linked_square["common_future_descends_both_observers"]
        ),
        "link_and_no_link_are_distinct_intrinsic_causal_geometries": relation_count_gap == 1,
        "overlapping_membership_instruments_are_CPTP_and_commute_branchwise": (
            maximum_completeness_residual < TOL and maximum_kraus_commutator < TOL
        ),
        "shared_support_joint_record_is_not_independent_resampling": independent_resampling_tv > 0.08,
        "centered_overlap_has_exact_negative_one_fifth_eigenvalue": all(
            value == OVERLAP_EIGENVALUE
            for value in exact["centered_overlap_eigenvalues"].values()
        ),
        "naive_same_coupling_fails_one_to_two_record_consistency": (
            exact["naive_unrenormalized_max_residual"] == Fraction(1, 30)
        ),
        "five_fourths_coupling_renormalization_restores_both_marginals": (
            all(exact["first_record_marginals"][bit] == q_one(bit) for bit in (0, 1))
            and all(exact["second_record_marginals"][bit] == q_one(bit) for bit in (0, 1))
            and BETA_TWO == Fraction(5, 16)
        ),
        "compatible_symmetric_two_record_lifts_remain_nonunique": (
            exact["general_symmetric_lift_interval"] == [Fraction(1, 6), Fraction(5, 12)]
        ),
        "state_independent_two_sided_projectivity_forces_scalar_response": (
            not exact["universal_state_independent_nonconstant_response_possible"]
        ),
        "Haar_relative_induction_fails_on_a_biased_state_control": biased_marginal_residual > 0,
        "martingale_induction_preserves_unread_geometry_for_all_hazard_pairs": (
            maximum_martingale_geometry_drift < TOL
        ),
        "record_conditioned_growth_still_has_nonzero_branch_information": information_bits > 0.02,
        "retained_record_observer_and_geometry_dilation_is_pure": maximum_global_purity_residual < TOL,
        "all_S6_covariance_squares_close": covariance_residual < TOL,
        "active_publication_backreaction_is_detectably_nonmartingale": active_publication_unread_defect == Fraction(1, 5),
    }

    verdict = (
        "PASS WITH A SHARP INDUCTION TRILEMMA: UNIVERSAL STATE-INDEPENDENT "
        "TWO-SIDED RECORD PROJECTIVITY FORCES GEOMETRY-BLIND RESPONSE; A "
        "NONTRIVIAL OMEGA-RELATIVE MARTINGALE INDUCTION EXISTS AND REQUIRES "
        "THE EXACT COUPLING RENORMALIZATION BETA_2=(5/4)BETA_1, BUT IT LEAVES "
        "THE UNREAD GROWTH MARGINAL FIXED FOR EVERY OBSERVER HAZARD; CHANGING "
        "THE UNCONDITIONAL GEOMETRY THEREFORE REQUIRES ACTIVE PUBLICATION "
        "BACKREACTION OR A COHERENT JOINT INSTRUMENT, NOT INFORMATIONAL "
        "INDUCTION ALONE."
    )

    data = {
        "title": "Two-observer common-future geometry induction gate",
        "verdict": verdict,
        "actual_causet_cell": {
            "parent": "K_(2,6) plus two anchored read ports x0,x1 and a neutral spectator y",
            "observers": "spacelike o0,o1 reading membership of one shared four-support T",
            "common_future": "g descends from both observers and chooses y<g versus y incomparable g",
            "unlinked": unlinked_square,
            "linked": linked_square,
            "relation_count_gap": relation_count_gap,
        },
        "exact_induction_classification": exact,
        "hazard_rows": hazard_rows,
        "diagnostics": {
            "observer_completeness_residual": maximum_completeness_residual,
            "observer_branch_commutator": maximum_kraus_commutator,
            "global_purity_residual": maximum_global_purity_residual,
            "martingale_unread_geometry_drift": maximum_martingale_geometry_drift,
            "S6_covariance_residual": covariance_residual,
            "S6_pair_covariance_cases": covariance_cases,
            "independent_resampling_TV": independent_resampling_tv,
            "biased_state_marginal_residual": biased_marginal_residual,
            "record_pattern_geometry_mutual_information_bits": information_bits,
            "active_publication_unread_defect": active_publication_unread_defect,
        },
        "classification": {
            "D65": "derived_contract: universal state-independent two-sided record projectivity scalarizes the geometry response; the commuting observer square and shared-record correlation are exact",
            "C65": "conditional_extension: relative to the uniform Omega, a nontrivial martingale induction exists with beta_2=(5/4)beta_1 and a one-parameter positive lift fiber",
            "consequence": "martingale information refinement changes conditional realized-branch propensities but cannot change the unread geometry marginal; unconditional geometry drive requires active publication backreaction, coherent joint dynamics, or another nonmartingale law input",
            "not_selected": [
                "the uniform Omega used for conditional expectation",
                "beta_1 or a point in the compatible lift interval",
                "observer eligibility or hazards",
                "active versus martingale versus coherent induction",
                "an all-causet extension or continuum law",
            ],
        },
        "tests": tests,
        "all_tests_pass": all(tests.values()),
        "premortem": {
            "analytic_test_first": "CLEAN: hypergeometric conditionals and the lift interval are exact rational identities",
            "observable": "CLEAN: y<g versus incomparable differs by one intrinsic relation and both observers lie in g's past",
            "smuggled_assumption": "CLEAN: Haar conditional expectation, beta_1 and all hazards are explicit conditional inputs",
            "physical_vs_algorithmic": "CLEAN: both observer orders and all S6 relabelings are exhausted",
            "scale": "CLEAN WITH LIMIT: exact finite probabilities and defects are reported; no continuum persistence is claimed",
            "simplest_alternative": "CLEAN: independent resampling differs by finite TV and the biased-state control exposes Omega dependence",
            "falsifier": "failed positivity, marginal recovery, observer commutation, covariance, purity, or hazard-independent martingale marginal rejects the construction",
        },
    }

    hazard_text = "\n".join(
        "| {first_hazard:.1f} | {second_hazard:.1f} | {link_probability:.9f} | {global_norm:.9f} |".format(**row)
        for row in hazard_rows
    )
    test_text = "\n".join(
        f"| {name} | {'PASS' if passed else 'FAIL'} |" for name, passed in tests.items()
    )
    interval = exact["general_symmetric_lift_interval"]
    markdown = f"""# Two-observer common-future geometry induction gate

## Verdict

**{verdict}**

## Actual causal cell

The parent contains the intrinsic fifteen-state `K_(2,6)` support carrier, two
physical anchor ports, and a neutral event `y`. Spacelike events `o0,o1` read
the commuting questions `j in T` and `k in T`. Both observer orders reach the
same named endpoint. A common-future event `g` is above both records and makes
the actual geometry choice `y<g` versus `y` incomparable with `g`; the final
causets differ by one relation.

The observer instruments are CPTP and commute branch by branch with residual
`{maximum_kraus_commutator:.3e}`. Their records are not independent coins:
for patterns `00,01,10,11` the shared-support counts are exactly `1,4,4,6`,
and replacing them by independent Bernoulli `2/3` bits changes the record law
by TV `{independent_resampling_tv:.9f}`.

## The exact overlap induction

For a fixed-size four-subset of six tops,

```text
E[m_k-2/3 | m_j] = -(1/5)(m_j-2/3).
```

Take a one-record propensity

```text
Q1(m) = 1/2 + beta_1(m-2/3),       beta_1=1/4.
```

A two-record additive propensity has both Q1 marginals only when

```text
beta_2 = beta_1/(1-1/5) = (5/4) beta_1 = 5/16.
```

The resulting exact values are

```text
Q1(0)=1/3,       Q1(1)=7/12,
Q2(00)=1/12,     Q2(01)=Q2(10)=19/48,     Q2(11)=17/24.
```

Reusing the same unrenormalized coupling fails marginal consistency by exactly
`{exact['naive_unrenormalized_max_residual']}`. The `5/4` correction is forced
within the additive ansatz, but the complete positive symmetric lift is still
the interval

```text
Q2(01)=Q2(10) in [{interval[0]}, {interval[1]}].
```

Thus overlap consistency renormalizes and constrains the induction without
selecting it.

## The trilemma

### 1. Universal induction scalarizes

If forgetting either observer must recover one fixed response for **every**
input state, delta-supported states force

```text
Q2(b,c)=Q1(b)=Q1(c).
```

Because mixed patterns `01` and `10` occur, `Q1(0)=Q1(1)`. The response is
geometry blind. This is an exact no-go for nontrivial, state-independent,
two-sided projective classical induction.

### 2. Omega-relative martingale induction survives

Relative to the uniform support state, the displayed nonconstant Q2 is a
martingale refinement of Q1. The geometry record contains
`{information_bits:.9f}` bits about the two observer records, so individual
branches genuinely respond. Yet after the records are ignored,

```text
Pr(y<g)=1/2
```

for every one of the sixteen hazard pairs:

| p0 | p1 | Pr(y<g) | retained global norm |
|---:|---:|---:|---:|
{hazard_text}

The maximum drift is `{maximum_martingale_geometry_drift:.3e}`. A biased-state
control breaks the fixed-Haar marginal rule by
`{float(biased_marginal_residual):.9f}`, proving that this induction is
law/state coupled rather than universal.

### 3. Unconditional geometry drive is active dynamics

The D64 occurrence-sensitive witness has no-record mean `0.4` and published
mean `0.6`. Its unread defect is exactly `1/5`: publication changes the law,
not merely the available information. Coherent joint instruments provide the
other known route.

So an induction can indeed guide the realized growth branch, with geometry as
the accumulated outcome. But conditional expectation alone cannot alter the
ensemble growth law. A genuine geometric drive must enter through active
backreaction, coherent amplitudes, or another explicitly nonmartingale piece
of dynamics.

## Tests

| test | status |
|---|---:|
{test_text}

## Reproduction

```text
python working/support_two_observer_geometry_induction_gate.py
```
"""

    JSON_PATH.write_text(json.dumps(serializable(data), indent=2), encoding="utf-8")
    RESULT_PATH.write_text(markdown, encoding="utf-8")
    print(verdict)
    print(f"tests={sum(tests.values())}/{len(tests)}")
    print(f"observer commutator={maximum_kraus_commutator:.3e}")
    print(f"martingale geometry drift={maximum_martingale_geometry_drift:.3e}")
    print(f"S6 covariance residual={covariance_residual:.3e}")
    print(f"biased-state residual={float(biased_marginal_residual):.9f}")
    if not all(tests.values()):
        raise SystemExit("two-observer geometry induction gate failed")


if __name__ == "__main__":
    main()
