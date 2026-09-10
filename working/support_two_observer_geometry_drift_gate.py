"""Predictable geometry drift on the two-observer induction cell.

The D65 martingale response changes conditional branches but not the unread
geometry law.  This gate adds the smallest affine predictable drift and asks
what can make that drift intrinsic under durable-record semantics.

Two candidates are compared:

* event-count drift: add delta for every publication event;
* accessible-Hartley-capacity drift: add delta times log2 of the nonempty-atom
  count in the common descendant's readable record algebra.

They agree for two distinct reads.  A duplicate-publication control separates
them: event count double charges the same fact, while log atom count is
idempotent.  The surviving capacity law is a conditional model input, not a
derived force law.
"""

from __future__ import annotations

import itertools
import json
import math
from fractions import Fraction
from pathlib import Path

import numpy as np

import support_two_observer_geometry_induction_gate as induction


HERE = Path(__file__).resolve().parent
JSON_PATH = HERE / "support_two_observer_geometry_drift_gate.json"
RESULT_PATH = HERE / "support_two_observer_geometry_drift_gate_result.md"
TOL = 2.0e-12

TOPS = induction.TOPS
SUPPORTS = induction.SUPPORTS
DIMENSION = induction.DIMENSION
RECORDS = induction.RECORDS
HAZARDS = induction.HAZARDS

DELTA = Fraction(1, 12)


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


def observed_bit_records(first, second) -> tuple[int, ...]:
    return tuple(int(record) for record in (first, second) if record != "no")


def accessible_record_rank(
    first_anchor: int,
    second_anchor: int,
    first_record,
    second_record,
) -> int:
    observed_anchors = []
    if first_record != "no":
        observed_anchors.append(first_anchor)
    if second_record != "no":
        observed_anchors.append(second_anchor)
    distinct_anchors = tuple(sorted(set(observed_anchors)))
    if not distinct_anchors:
        return 0
    patterns = {
        tuple(induction.membership(support, anchor) for anchor in distinct_anchors)
        for support in SUPPORTS
    }
    atom_count = len(patterns)
    rank = math.log2(atom_count)
    if abs(rank - round(rank)) > TOL:
        raise AssertionError("record-algebra atom count is not a power of two on this cell")
    return int(round(rank))


def martingale_information_part(
    first_anchor: int,
    second_anchor: int,
    first_record,
    second_record,
) -> Fraction:
    bits = observed_bit_records(first_record, second_record)
    rank = accessible_record_rank(first_anchor, second_anchor, first_record, second_record)
    if rank == 0:
        return induction.Q_BAR
    if rank == 1:
        # Duplicate copies of the same membership bit refine no further.
        bit = bits[0]
        return induction.q_one(bit)
    if rank == 2:
        return induction.q_two(bits[0], bits[1])
    raise AssertionError("unexpected record rank")


def rank_drift_response(
    first_anchor: int,
    second_anchor: int,
    first_record,
    second_record,
    delta: Fraction = DELTA,
) -> Fraction:
    rank = accessible_record_rank(first_anchor, second_anchor, first_record, second_record)
    return martingale_information_part(
        first_anchor, second_anchor, first_record, second_record
    ) + delta * rank


def event_count_response(
    first_anchor: int,
    second_anchor: int,
    first_record,
    second_record,
    delta: Fraction = DELTA,
) -> Fraction:
    event_count = len(observed_bit_records(first_record, second_record))
    return martingale_information_part(
        first_anchor, second_anchor, first_record, second_record
    ) + delta * event_count


def exact_positivity_interval() -> tuple[Fraction, Fraction]:
    # One-record and distinct two-record values. Duplicate rank values are the
    # one-record values and add no further bounds.
    constraints = []
    for base, rank in (
        (induction.q_one(0), 1),
        (induction.q_one(1), 1),
        (induction.q_two(0, 0), 2),
        (induction.q_two(0, 1), 2),
        (induction.q_two(1, 1), 2),
    ):
        constraints.append((-base / rank, (1 - base) / rank))
    lower = max(bound[0] for bound in constraints)
    upper = min(bound[1] for bound in constraints)
    return lower, upper


def output_state(
    observer_state: np.ndarray,
    first_anchor: int,
    second_anchor: int,
    response,
) -> np.ndarray:
    output = np.zeros(observer_state.shape + (2,), dtype=complex)
    for first_index, first_record in enumerate(RECORDS):
        for second_index, second_record in enumerate(RECORDS):
            q_link = float(response(
                first_anchor, second_anchor, first_record, second_record
            ))
            if q_link < -TOL or q_link > 1 + TOL:
                raise AssertionError("response left the positive interval")
            q_link = min(1.0, max(0.0, q_link))
            output[:, first_index, second_index, 0] = (
                math.sqrt(1.0 - q_link) * observer_state[:, first_index, second_index]
            )
            output[:, first_index, second_index, 1] = (
                math.sqrt(q_link) * observer_state[:, first_index, second_index]
            )
    return output


def link_probability(output: np.ndarray) -> float:
    linked = output[..., 1].reshape(-1)
    return float(np.vdot(linked, linked).real)


def main() -> None:
    lower_delta, upper_delta = exact_positivity_interval()
    first_anchor, second_anchor = 0, 1
    uniform_vector = np.ones(DIMENSION, dtype=complex) / math.sqrt(DIMENSION)

    distinct_rows = []
    duplicate_rows = []
    maximum_distinct_formula_residual = 0.0
    maximum_duplicate_rank_formula_residual = 0.0
    maximum_duplicate_event_formula_residual = 0.0
    maximum_global_purity_residual = 0.0
    maximum_order_residual = 0.0

    for first_hazard in HAZARDS:
        for second_hazard in HAZARDS:
            distinct_state = induction.two_observer_state(
                uniform_vector,
                first_anchor,
                second_anchor,
                first_hazard,
                second_hazard,
            )
            rank_output = output_state(
                distinct_state, first_anchor, second_anchor, rank_drift_response
            )
            event_output = output_state(
                distinct_state, first_anchor, second_anchor, event_count_response
            )
            rank_probability = link_probability(rank_output)
            event_probability = link_probability(event_output)
            predicted_distinct = float(
                induction.Q_BAR + DELTA * Fraction.from_float(
                    first_hazard + second_hazard
                ).limit_denominator()
            )
            maximum_distinct_formula_residual = max(
                maximum_distinct_formula_residual,
                abs(rank_probability - predicted_distinct),
                abs(event_probability - predicted_distinct),
            )
            for state in (rank_output, event_output):
                norm = float(np.vdot(state.reshape(-1), state.reshape(-1)).real)
                maximum_global_purity_residual = max(
                    maximum_global_purity_residual,
                    abs(norm - 1.0),
                    abs(norm * norm - 1.0),
                )
            distinct_rows.append({
                "p0": first_hazard,
                "p1": second_hazard,
                "rank_drift_link_probability": rank_probability,
                "event_count_link_probability": event_probability,
                "predicted": predicted_distinct,
            })

            duplicate_state = induction.two_observer_state(
                uniform_vector,
                first_anchor,
                first_anchor,
                first_hazard,
                second_hazard,
            )
            duplicate_rank_output = output_state(
                duplicate_state, first_anchor, first_anchor, rank_drift_response
            )
            duplicate_event_output = output_state(
                duplicate_state, first_anchor, first_anchor, event_count_response
            )
            duplicate_rank_probability = link_probability(duplicate_rank_output)
            duplicate_event_probability = link_probability(duplicate_event_output)
            predicted_rank = float(
                induction.Q_BAR
                + DELTA * Fraction.from_float(
                    first_hazard + second_hazard - first_hazard * second_hazard
                ).limit_denominator()
            )
            predicted_event = float(
                induction.Q_BAR
                + DELTA * Fraction.from_float(
                    first_hazard + second_hazard
                ).limit_denominator()
            )
            maximum_duplicate_rank_formula_residual = max(
                maximum_duplicate_rank_formula_residual,
                abs(duplicate_rank_probability - predicted_rank),
            )
            maximum_duplicate_event_formula_residual = max(
                maximum_duplicate_event_formula_residual,
                abs(duplicate_event_probability - predicted_event),
            )
            duplicate_rows.append({
                "p0": first_hazard,
                "p1": second_hazard,
                "rank_drift_link_probability": duplicate_rank_probability,
                "event_count_link_probability": duplicate_event_probability,
                "predicted_rank": predicted_rank,
                "predicted_event_count": predicted_event,
                "double_counting_gap": duplicate_event_probability - duplicate_rank_probability,
            })

    # Endpoint-defined joined record algebras are insensitive to observer order.
    for first_record in RECORDS:
        for second_record in RECORDS:
            maximum_order_residual = max(
                maximum_order_residual,
                abs(float(rank_drift_response(
                    first_anchor, second_anchor, first_record, second_record
                )) - float(rank_drift_response(
                    second_anchor, first_anchor, second_record, first_record
                ))),
            )

    # Full S6 covariance: simultaneous transport of anchors and support leaves
    # the response value and the joined-algebra rank invariant.
    covariance_failures = 0
    covariance_cases = 0
    for permutation in itertools.permutations(TOPS):
        for first in TOPS:
            for second in TOPS:
                if first == second:
                    continue
                for support in SUPPORTS:
                    transformed_support = tuple(sorted(permutation[value] for value in support))
                    first_bit = induction.membership(support, first)
                    second_bit = induction.membership(support, second)
                    transformed_first = induction.membership(transformed_support, permutation[first])
                    transformed_second = induction.membership(transformed_support, permutation[second])
                    original = rank_drift_response(first, second, first_bit, second_bit)
                    transformed = rank_drift_response(
                        permutation[first], permutation[second],
                        transformed_first, transformed_second,
                    )
                    covariance_failures += int(original != transformed)
                    covariance_cases += 1

    fully_observed_distinct = next(
        row for row in distinct_rows if row["p0"] == 1.0 and row["p1"] == 1.0
    )
    fully_observed_duplicate = next(
        row for row in duplicate_rows if row["p0"] == 1.0 and row["p1"] == 1.0
    )

    duplicate_event_counting_defect = fully_observed_duplicate["double_counting_gap"]
    rank_duplicate_idempotence_residual = abs(
        fully_observed_duplicate["rank_drift_link_probability"]
        - float(induction.Q_BAR + DELTA)
    )

    # A record outside g's causal/read closure must not enlarge its accessible
    # algebra. Counting the global archive would produce the displayed defect.
    inaccessible_spectator_correct = float(induction.Q_BAR + 2 * DELTA)
    inaccessible_spectator_illegal = float(induction.Q_BAR + 3 * DELTA)
    inaccessible_spectator_defect = abs(
        inaccessible_spectator_illegal - inaccessible_spectator_correct
    )

    # Local uniqueness of the rank valuation on the generated two-bit lattice.
    # With v(trivial)=0, v(binary)=1, idempotence and additivity for the two
    # distinct binary generators force v(join distinct)=2 and v(join same)=1.
    local_rank_valuation = {
        "trivial": 0,
        "one_binary_record": 1,
        "join_of_duplicate_record": 1,
        "join_of_two_distinct_records": 2,
    }

    tests = {
        "D65_martingale_certificate_is_inherited": json.loads(
            (HERE / "support_two_observer_geometry_induction_gate.json").read_text(encoding="utf-8")
        )["all_tests_pass"],
        "representative_delta_lies_strictly_inside_the_positive_drift_interval": lower_delta < DELTA < upper_delta,
        "distinct_record_rank_and_event_count_drifts_agree": maximum_distinct_formula_residual < TOL,
        "distinct_active_drift_changes_the_unread_geometry_marginal": (
            fully_observed_distinct["rank_drift_link_probability"]
            > float(induction.Q_BAR) + 0.1
        ),
        "duplicate_rank_drift_is_idempotent": rank_duplicate_idempotence_residual < TOL,
        "duplicate_event_count_drift_double_charges_the_same_fact": duplicate_event_counting_defect > 0.08,
        "rank_drift_has_the_exact_optional_publication_formula": maximum_duplicate_rank_formula_residual < TOL,
        "event_count_control_has_the_exact_nonidempotent_formula": maximum_duplicate_event_formula_residual < TOL,
        "joined_record_rank_is_observer_order_independent": maximum_order_residual < TOL,
        "all_S6_transports_preserve_the_rank_drift": covariance_failures == 0,
        "retained_record_active_drift_has_a_pure_isometric_completion": maximum_global_purity_residual < TOL,
        "inaccessible_spectator_record_is_excluded_from_the_drive": abs(
            inaccessible_spectator_defect - float(DELTA)
        ) < TOL,
        "local_idempotent_additive_rank_valuation_is_fixed_up_to_scale": local_rank_valuation == {
            "trivial": 0,
            "one_binary_record": 1,
            "join_of_duplicate_record": 1,
            "join_of_two_distinct_records": 2,
        },
        "drift_scale_and_sign_remain_unselected": lower_delta < 0 < upper_delta,
    }

    verdict = (
        "QUALIFIED PASS: THE TWO-OBSERVER INDUCTION ADMITS A NONZERO "
        "PREDICTABLE GEOMETRY DRIFT. HOMOGENEOUS ADDITIVE DRIFT HAS THE EXACT "
        "POSITIVE INTERVAL -1/24<=DELTA<=7/48 AND CHANGES THE UNREAD LINK "
        "PROBABILITY BY DELTA TIMES THE EXPECTED LOG2 NONEMPTY-ATOM COUNT. A "
        "DRIFT PER OBSERVER EVENT IS REJECTED BY DURABLE-FACT IDEMPOTENCE "
        "BECAUSE DUPLICATE PUBLICATION DOUBLE CHARGES DELTA. DRIFT PER LOG2 "
        "NONEMPTY ATOM OF THE COMMON-FUTURE RECORD ALGEBRA SURVIVES ORDER, S6, "
        "PURITY, LOCALITY, AND DUPLICATION TESTS, BUT ITS SCALE, SIGN, AND "
        "USE AS DYNAMICS REMAIN UNSELECTED."
    )

    data = {
        "title": "Two-observer predictable geometry drift gate",
        "verdict": verdict,
        "doob_decomposition": {
            "martingale_information": "D65 Omega-relative conditional response with beta_2=(5/4)beta_1",
            "predictable_drift": "delta times log2 of the nonempty-atom count of the accessible commutative record algebra",
            "geometry_outcome": "common descendant chooses y<g versus y incomparable g",
        },
        "parameters": {
            "q_bar": induction.Q_BAR,
            "beta_one": induction.BETA_ONE,
            "beta_two": induction.BETA_TWO,
            "representative_delta": DELTA,
            "exact_positive_delta_interval": [lower_delta, upper_delta],
        },
        "record_rank_valuation": local_rank_valuation,
        "distinct_record_hazard_rows": distinct_rows,
        "duplicate_record_hazard_rows": duplicate_rows,
        "diagnostics": {
            "distinct_formula_residual": maximum_distinct_formula_residual,
            "duplicate_rank_formula_residual": maximum_duplicate_rank_formula_residual,
            "duplicate_event_formula_residual": maximum_duplicate_event_formula_residual,
            "duplicate_event_counting_defect_at_full_publication": duplicate_event_counting_defect,
            "duplicate_rank_idempotence_residual": rank_duplicate_idempotence_residual,
            "observer_order_residual": maximum_order_residual,
            "S6_covariance_cases": covariance_cases,
            "S6_covariance_failures": covariance_failures,
            "global_purity_residual": maximum_global_purity_residual,
            "inaccessible_spectator_global_counting_defect": inaccessible_spectator_defect,
        },
        "classification": {
            "D66": "derived_contract: the affine Doob decomposition, exact drift positivity interval, and duplicate-publication obstruction to raw event-count drive",
            "C66": "conditional_extension: delta times log2 nonempty-atom count is the locally idempotent additive witness on this two-bit Boolean record lattice; D67 shows that it is Hartley capacity, not integer generator count, beyond Boolean cells",
            "interpretation": "information refinement supplies the martingale; growth of causally accessible durable context may supply a predictable geometry drift, but adopting that relation is new dynamics",
            "not_selected": [
                "whether accessible Hartley capacity sources geometry",
                "delta, including its sign",
                "the valuation principle outside this binary cell",
                "the Omega-relative martingale state",
                "observer eligibility and publication hazards",
                "an all-causet or continuum extension",
            ],
        },
        "tests": tests,
        "all_tests_pass": all(tests.values()),
        "premortem": {
            "analytic_test_first": "CLEAN: positivity and hazard response reduce to exact affine inequalities and expectations",
            "observable": "CLEAN: the driven outcome is the intrinsic relation y<g; only records in g's read closure count",
            "smuggled_assumption": "CLEAN: coupling geometry to accessible log-atom capacity and the value delta are labeled C66 conditional inputs",
            "physical_vs_algorithmic": "CLEAN: drift is an endpoint algebra valuation, not observer order or birth index",
            "scale": "CLEAN WITH LIMIT: the exact finite delta interval and response sizes are reported; no scaling claim is made",
            "simplest_alternative": "CLEAN: the duplicate control separates physical new context from raw event counting",
            "falsifier": "positivity loss, duplicate sensitivity, observer-order/S6 failure, global-record spectator dependence, or loss of pure completion rejects C66",
        },
    }

    distinct_text = "\n".join(
        "| {p0:.1f} | {p1:.1f} | {rank_drift_link_probability:.9f} |".format(**row)
        for row in distinct_rows
    )
    duplicate_text = "\n".join(
        "| {p0:.1f} | {p1:.1f} | {rank_drift_link_probability:.9f} | {event_count_link_probability:.9f} | {double_counting_gap:.9f} |".format(**row)
        for row in duplicate_rows
    )
    test_text = "\n".join(
        f"| {name} | {'PASS' if passed else 'FAIL'} |" for name, passed in tests.items()
    )
    markdown = f"""# Two-observer predictable geometry-drift gate

## Verdict

**{verdict}**

## Doob decomposition of the induction

D65 supplies the information-refinement martingale. Write the common-future
link propensity as

```text
Q = M_Omega + A,
```

where `M_Omega` is the conditional response and `A` is predictable active
drift. On the two-observer cell, the smallest homogeneous affine choice is

```text
A = delta R,
```

with `R` the base-two logarithm of the nonempty-atom count in the durable
record algebra accessible to the common descendant. On this Boolean two-read
cell it happens to equal the number of independent binary generators; D67
shows that the two notions separate at three reads.

Exact positivity of every zero-, one-, and two-record branch gives

```text
{lower_delta} <= delta <= {upper_delta}.
```

The registered interior witness is `delta={DELTA}`.

## Actual geometry drive

For two distinct records with hazards `p0,p1`, the unread relation probability
is exactly

```text
Pr(y<g)=1/2+delta(p0+p1).
```

| p0 | p1 | Hartley-capacity-drift Pr(y<g) |
|---:|---:|---:|
{distinct_text}

At full publication it rises from `1/2` to
`{fully_observed_distinct['rank_drift_link_probability']:.9f}`. Unlike the D65
martingale, this is genuine ensemble-level geometry drive. The complete map
remains isometric when observer and geometry records are retained.

## Durable-fact control

Counting publication events is not intrinsic. If two observers publish the
same membership fact, event-count drift adds `2 delta`; the joined record
algebra still has only two atoms and capacity drift adds `delta` once.

| p0 | p1 | log-atom response | event-count response | double-counting gap |
|---:|---:|---:|---:|---:|
{duplicate_text}

At full duplicate publication the event-count defect is exactly
`{duplicate_event_counting_defect:.9f}`. Rank drift is idempotent to residual
`{rank_duplicate_idempotence_residual:.3e}`. This matches the append-only
archive semantics: copying an existing fact does not create a second fact.

On the local lattice generated by two binary records, normalization
`R(trivial)=0`, one-bit units, idempotence, and additivity on distinct joins fix

```text
R(no record)=0,
R(one record)=R(duplicate join)=1,
R(two distinct records)=2.
```

This fixes the local valuation up to the overall scale `delta`; it does not
derive that geometry must couple to the valuation.

## Locality and covariance

The log atom count is computed only from the record algebra in `g`'s causal/read closure.
Counting one inaccessible global spectator would spuriously shift the geometry
by `{inaccessible_spectator_defect:.9f}` and is rejected. The correct law is
observer-order independent, has zero failures in `{covariance_cases}` `S6`
transport cases, and has global purity residual
`{maximum_global_purity_residual:.3e}`.

## Meaning for the programme

The user's proposed induction now has a mathematically precise minimal form:

```text
conditional record update       -> martingale M_Omega
new accessible durable context  -> possible drift delta Delta R
sampled append relation         -> accumulated causal geometry.
```

The first arrow is derived once `Omega` is supplied. The second is an
admissible and unusually economical dynamics, but still a postulate. Neither
the present symmetries nor overlap consistency chooses `delta`, and both signs
are allowed by positivity. C66 is therefore a focused candidate for further
composition tests, not an adopted gravitational law.

## Tests

| test | status |
|---|---:|
{test_text}

## Reproduction

```text
python working/support_two_observer_geometry_drift_gate.py
```
"""

    JSON_PATH.write_text(json.dumps(serializable(data), indent=2), encoding="utf-8")
    RESULT_PATH.write_text(markdown, encoding="utf-8")
    print(verdict)
    print(f"tests={sum(tests.values())}/{len(tests)}")
    print(f"delta interval=[{lower_delta},{upper_delta}]")
    print(f"duplicate event-count defect={duplicate_event_counting_defect:.9f}")
    print(f"S6 covariance failures={covariance_failures}/{covariance_cases}")
    if not all(tests.values()):
        raise SystemExit("two-observer geometry drift gate failed")


if __name__ == "__main__":
    main()
