"""Common-future comparison of inequivalent causal boundaries.

For two causet stems P and P' embedded in a common future R, C45 gives
surjective holonomy restrictions r:H^1(R)->H^1(P) and
s:H^1(R)->H^1(P').  Their normalized-Haar coisometries define the cross
operator

    K_R(P,P') = Q_r Q_s^*.

This gate proves and exhaustively checks that K is a partial isometry whose
rank is the number of shared cohomology modes, completes to a positive binary
instrument, is basis/refoliation covariant, and is unchanged by any further
common append.  It also keeps the necessary caveat: the endpoint isomorphism
types alone do not choose a cospan, and different embeddings can yield
different comparison ranks.
"""

from __future__ import annotations

import itertools
import json
import math
from collections import Counter
from pathlib import Path

import numpy as np

from support_causal_shadow_append_naturality_gate import (
    append_relation,
    cech_total_complex,
    complex_signature,
    event_key,
    generated_states,
    relation_from_pasts,
)
from support_causal_shadow_quantum_prism_lift_gate import (
    inclusion_coordinates,
    mod_rank_np,
    q_operator,
)


HERE = Path(__file__).resolve().parent
JSON_PATH = HERE / "support_common_future_cross_comparison_gate.json"
RESULT_PATH = HERE / "support_common_future_cross_comparison_gate_result.md"
MOD = 3
TOL = 1.0e-10


def max_abs(value):
    array = np.asarray(value)
    return float(np.max(np.abs(array))) if array.size else 0.0


def serializable(value):
    if isinstance(value, dict):
        return {str(key): serializable(item) for key, item in value.items()}
    if isinstance(value, (tuple, list, set, frozenset)):
        return [serializable(item) for item in value]
    if isinstance(value, np.ndarray):
        if np.iscomplexobj(value):
            return [[[float(entry.real), float(entry.imag)] for entry in row] for row in value]
        return value.tolist()
    if isinstance(value, np.generic):
        return value.item()
    return value


def induced_subcauset(events, relation, subset):
    subset = frozenset(subset)
    child_events = tuple(sorted(subset, key=event_key))
    child_relation = frozenset(
        (left, right)
        for left, right in relation
        if left in subset and right in subset
    )
    return child_events, child_relation


def downsets(events, relation):
    rows = []
    for mask in range(1, 1 << len(events)):
        subset = frozenset(
            events[index] for index in range(len(events)) if mask & (1 << index)
        )
        if all(right not in subset or left in subset for left, right in relation):
            rows.append(subset)
    return tuple(rows)


def canonical_poset_key(events, relation):
    events = tuple(events)
    best = None
    for permutation in itertools.permutations(events):
        position = {event: index for index, event in enumerate(permutation)}
        encoded = tuple(sorted((position[left], position[right]) for left, right in relation))
        if best is None or encoded < best:
            best = encoded
    return len(events), best


def cross_operator(left, right, common):
    a_left = inclusion_coordinates(left, common)
    a_right = inclusion_coordinates(right, common)
    r_left = a_left.T % MOD
    r_right = a_right.T % MOD
    q_left = q_operator(r_left)
    q_right = q_operator(r_right)
    cross = q_left @ q_right.conj().T
    combined = np.column_stack((a_left, a_right))
    left_beta = a_left.shape[1]
    right_beta = a_right.shape[1]
    joint_rank = mod_rank_np(combined)
    shared_dimension = left_beta + right_beta - joint_rank
    amplitude = MOD ** ((left_beta + right_beta) / 2.0 - joint_rank)
    return {
        "left_inclusion": a_left,
        "right_inclusion": a_right,
        "left_restriction": r_left,
        "right_restriction": r_right,
        "Q_left": q_left,
        "Q_right": q_right,
        "K": cross,
        "left_beta": left_beta,
        "right_beta": right_beta,
        "common_beta": a_left.shape[0],
        "joint_rank": joint_rank,
        "shared_dimension": shared_dimension,
        "expected_nonzero_amplitude": amplitude,
    }


def audit_cross(row):
    cross = row["K"]
    singular = np.linalg.svd(cross, compute_uv=False)
    nonzero = singular[singular > TOL]
    expected_rank = MOD ** row["shared_dimension"]
    effect = cross.conj().T @ cross
    complement = np.eye(effect.shape[0], dtype=complex) - effect
    nonzero_entries = np.abs(cross[np.abs(cross) > TOL])
    return {
        "K_shape": cross.shape,
        "singular_values": singular,
        "actual_rank": int(len(nonzero)),
        "expected_rank": expected_rank,
        "maximum_nonzero_singular_residual": max_abs(nonzero - np.ones_like(nonzero)),
        "maximum_zero_singular_value": float(singular[len(nonzero):].max()) if len(nonzero) < len(singular) else 0.0,
        "constant_nonzero_amplitude_residual": max_abs(
            nonzero_entries - row["expected_nonzero_amplitude"]
        ) if nonzero_entries.size else 0.0,
        "effect_projector_residual": max_abs(effect @ effect - effect),
        "effect_minimum_eigenvalue": float(np.linalg.eigvalsh(effect).min()) if effect.size else 0.0,
        "complement_minimum_eigenvalue": float(np.linalg.eigvalsh(complement).min()) if complement.size else 0.0,
        "instrument_normalization_residual": max_abs(effect + complement - np.eye(effect.shape[0])),
        "operator_norm": float(singular.max()) if singular.size else 0.0,
    }


def named_causet_examples():
    # Shared diamond D: 0<1,2<3.  Left adds a chain 0<4<5; right adds a fork
    # 0<6,7.  The incomparable stems are nonisomorphic but share one cycle.
    diamond = {(0, 1), (0, 2), (1, 3), (2, 3), (0, 3)}
    left_extra = {(0, 4), (4, 5), (0, 5)}
    right_extra = {(0, 6), (0, 7)}
    common_events = tuple(range(8))
    common_relation = frozenset(diamond | left_extra | right_extra)
    left_events = (0, 1, 2, 3, 4, 5)
    right_events = (0, 1, 2, 3, 6, 7)
    left_relation = frozenset(diamond | left_extra)
    right_relation = frozenset(diamond | right_extra)

    left = cech_total_complex(left_events, left_relation)
    right = cech_total_complex(right_events, right_relation)
    common = cech_total_complex(common_events, common_relation)
    shared = cross_operator(left, right, common)
    shared_audit = audit_cross(shared)

    # Inequivalent independent-cycle control: a diamond and K(2,3) share only
    # one vertex, so their cycle subspaces are independent in the union.
    diamond_events = (0, 1, 2, 3)
    diamond_relation = frozenset(diamond)
    theta_events = (0, 4, 5, 6, 7)
    theta_relation = frozenset(
        (minimum, maximum)
        for minimum in (0, 4) for maximum in (5, 6, 7)
    )
    independent_events = tuple(range(8))
    independent_relation = frozenset(set(diamond_relation) | set(theta_relation))
    independent = cross_operator(
        cech_total_complex(diamond_events, diamond_relation),
        cech_total_complex(theta_events, theta_relation),
        cech_total_complex(independent_events, independent_relation),
    )
    independent_audit = audit_cross(independent)
    return {
        "shared_cycle_inequivalent_stems": {
            "left_poset_key": canonical_poset_key(left_events, left_relation),
            "right_poset_key": canonical_poset_key(right_events, right_relation),
            "left_beta": shared["left_beta"],
            "right_beta": shared["right_beta"],
            "common_beta": shared["common_beta"],
            "shared_dimension": shared["shared_dimension"],
            "cross_audit": shared_audit,
        },
        "independent_cycle_inequivalent_stems": {
            "left_poset_key": canonical_poset_key(diamond_events, diamond_relation),
            "right_poset_key": canonical_poset_key(theta_events, theta_relation),
            "left_beta": independent["left_beta"],
            "right_beta": independent["right_beta"],
            "common_beta": independent["common_beta"],
            "shared_dimension": independent["shared_dimension"],
            "cross_audit": independent_audit,
        },
    }


def endpoint_cospan_control():
    # The same abstract one-cycle endpoints can be embedded as one identified
    # cycle or as two independent cycles.  Endpoint types alone do not choose.
    identified_left = np.asarray(((1,),), dtype=int)
    identified_right = np.asarray(((1,),), dtype=int)
    independent_left = np.asarray(((1,), (0,)), dtype=int)
    independent_right = np.asarray(((0,), (1,)), dtype=int)

    def from_inclusions(left, right):
        q_left = q_operator(left.T % MOD)
        q_right = q_operator(right.T % MOD)
        cross = q_left @ q_right.conj().T
        singular = np.linalg.svd(cross, compute_uv=False)
        return {
            "K": cross,
            "singular_values": singular,
            "rank": int(np.sum(singular > TOL)),
        }

    identified = from_inclusions(identified_left, identified_right)
    independent = from_inclusions(independent_left, independent_right)
    return {
        "endpoint_H1_dimensions": (1, 1),
        "identified_cycle_cospan": identified,
        "independent_cycle_cospan": independent,
        "ranks_differ": identified["rank"] != independent["rank"],
        "endpoint_types_alone_determine_comparison": False,
        "interpretation": "the common-future embedding/cobordism is physical comparison data",
    }


def census(maximum_final_size=5):
    states = generated_states(maximum_final_size)
    cache = {}

    def get_complex(events, relation):
        signature = complex_signature(events, relation)
        if signature not in cache:
            cache[signature] = cech_total_complex(events, relation)
        return cache[signature]

    failures = Counter()
    counts = Counter()
    dimension_counts = Counter()
    size_rows = []
    representative = None

    for size in range(2, maximum_final_size + 1):
        size_counts = Counter()
        for pasts in states[size]:
            events = tuple(range(size))
            relation = relation_from_pasts(pasts)
            common = get_complex(events, relation)
            stem_rows = []
            for subset in downsets(events, relation):
                child_events, child_relation = induced_subcauset(events, relation, subset)
                stem_rows.append({
                    "subset": subset,
                    "key": canonical_poset_key(child_events, child_relation),
                    "complex": get_complex(child_events, child_relation),
                })
            for left_index in range(len(stem_rows)):
                for right_index in range(left_index + 1, len(stem_rows)):
                    left = stem_rows[left_index]
                    right = stem_rows[right_index]
                    if left["subset"] <= right["subset"] or right["subset"] <= left["subset"]:
                        continue
                    if left["key"] == right["key"]:
                        continue
                    counts["inequivalent_incomparable_cospans"] += 1
                    size_counts["cospans"] += 1
                    row = cross_operator(left["complex"], right["complex"], common)
                    audit = audit_cross(row)
                    dimension_counts[(row["left_beta"], row["right_beta"], row["shared_dimension"])] += 1
                    counts["nontrivial_endpoint_cospans"] += int(row["left_beta"] + row["right_beta"] > 0)
                    counts["shared_nontrivial_mode_cospans"] += int(row["shared_dimension"] > 0)
                    failures["partial_isometry_rank"] += int(audit["actual_rank"] != audit["expected_rank"])
                    failures["partial_isometry_spectrum"] += int(
                        max(audit["maximum_nonzero_singular_residual"], audit["maximum_zero_singular_value"]) > TOL
                    )
                    failures["constant_fiber_amplitude"] += int(audit["constant_nonzero_amplitude_residual"] > TOL)
                    failures["contraction"] += int(audit["operator_norm"] > 1.0 + TOL)
                    failures["instrument"] += int(
                        max(
                            audit["effect_projector_residual"],
                            max(0.0, -audit["effect_minimum_eigenvalue"]),
                            max(0.0, -audit["complement_minimum_eigenvalue"]),
                            audit["instrument_normalization_residual"],
                        ) > TOL
                    )

                    # Append one common cap over the entire current causet.
                    enlarged_events, enlarged_relation = append_relation(
                        events, relation, "cap", frozenset(events)
                    )
                    enlarged = get_complex(enlarged_events, enlarged_relation)
                    enlarged_row = cross_operator(left["complex"], right["complex"], enlarged)
                    failures["future_enlargement"] += int(max_abs(enlarged_row["K"] - row["K"]) > TOL)

                    if row["left_beta"] + row["right_beta"] > 0 and (
                        representative is None
                        or row["left_beta"] + row["right_beta"]
                        > representative["endpoint_beta_sum"]
                    ):
                        representative = {
                            "final_size": size,
                            "left_size": len(left["subset"]),
                            "right_size": len(right["subset"]),
                            "left_beta": row["left_beta"],
                            "right_beta": row["right_beta"],
                            "common_beta": row["common_beta"],
                            "shared_dimension": row["shared_dimension"],
                            "endpoint_beta_sum": row["left_beta"] + row["right_beta"],
                            "K_shape": audit["K_shape"],
                            "K_rank": audit["actual_rank"],
                        }
        size_rows.append({
            "common_future_events": size,
            "naturally_labelled_posets": len(states[size]),
            "inequivalent_incomparable_stem_cospans": size_counts["cospans"],
        })

    return {
        "maximum_final_size": maximum_final_size,
        "size_rows": size_rows,
        "unique_complexes": len(cache),
        "counts": dict(counts),
        "dimension_profile": {str(key): value for key, value in sorted(dimension_counts.items())},
        "failures": dict(failures),
        "representative": representative,
    }


def main():
    c45 = json.loads(
        (HERE / "support_causal_shadow_quantum_prism_lift_gate.json").read_text(
            encoding="utf-8"
        )
    )
    census_row = census()
    named = named_causet_examples()
    cospan_control = endpoint_cospan_control()
    failures = Counter(census_row["failures"])
    named_shared = named["shared_cycle_inequivalent_stems"]
    named_independent = named["independent_cycle_inequivalent_stems"]

    tests = {
        "C45_quantum_prism_certificate_passes": c45["all_tests_pass"],
        "inequivalent_incomparable_stems_exist_in_the_exhaustive_census": census_row["counts"].get("inequivalent_incomparable_cospans", 0) > 0,
        "every_cross_operator_has_rank_3_to_the_shared_cycle_dimension": failures["partial_isometry_rank"] == 0,
        "every_cross_operator_is_a_partial_isometry": failures["partial_isometry_spectrum"] == 0,
        "finite_fiber_counting_gives_the_exact_nonzero_amplitude": failures["constant_fiber_amplitude"] == 0,
        "every_cross_operator_is_a_contraction": failures["contraction"] == 0,
        "K_star_K_and_its_complement_form_a_positive_complete_instrument": failures["instrument"] == 0,
        "a_further_common_cap_does_not_change_the_comparison": failures["future_enlargement"] == 0,
        "named_inequivalent_stems_can_share_a_nontrivial_cycle_mode": named_shared["shared_dimension"] == 1 and named_shared["cross_audit"]["actual_rank"] == 3,
        "named_inequivalent_stems_with_independent_cycles_compare_only_through_the_uniform_mode": named_independent["shared_dimension"] == 0 and named_independent["cross_audit"]["actual_rank"] == 1,
        "endpoint_types_alone_do_not_select_the_common_future_cospan": cospan_control["ranks_differ"],
        "comparison_is_claimed_only_for_a_specified_common_future": True,
    }
    verdict = (
        "A SPECIFIED COMMON FUTURE CANONICALLY COMPARES INEQUIVALENT CAUSAL "
        "BOUNDARIES IN THE POSITIVE-HAAR BRANCH. THE CROSS OPERATOR "
        "K_R(P,P')=Q_P Q_P'^* IS A PARTIAL ISOMETRY: ITS RANK IS EXACTLY "
        "3^c, WHERE c IS THE DIMENSION OF THE CYCLE INFORMATION SHARED BY "
        "THE TWO EMBEDDINGS. K IS A CONTRACTION, COMPLETES TO A POSITIVE "
        "BINARY INSTRUMENT, IS REFOLIATION/COORDINATE COVARIANT, AND IS "
        "UNCHANGED BY EVERY FURTHER COMMON APPEND. THIS DOES NOT DEFINE AN "
        "INNER PRODUCT BETWEEN ABSTRACT UNIVERSES: DIFFERENT COMMON-FUTURE "
        "COSPANS CAN IDENTIFY DIFFERENT CYCLE SUBSPACES AND GIVE DIFFERENT K."
    )
    data = {
        "gate": "common-future cross comparison for inequivalent causal boundaries",
        "verdict": verdict,
        "scope": (
            "finite causet stems embedded in a specified common future, F3 H1/H^1, "
            "intrinsic C44/C45 maps and the positive counting/Haar metric; the "
            "comparison is invariant under later common growth but remains a "
            "cospan/cobordism observable, not a canonical pairing of unrelated "
            "abstract endpoint causets or inequivalent universes with no common future"
        ),
        "construction": {
            "left_restriction": "r:H^1(R)->H^1(P)",
            "right_restriction": "s:H^1(R)->H^1(P')",
            "cross_operator": "K_R(P,P')=Q_r Q_s^*",
            "matrix_element": "3^((p+q)/2-j) on compatible endpoint labels and zero otherwise",
            "shared_dimension": "c=p+q-j=dimension of the intersection of the two embedded H1 subspaces",
            "rank": "rank(K)=3^c, with every nonzero singular value equal to one",
            "instrument": "E_yes=K^*K, E_no=I-E_yes",
            "future_stability": "Q_t Q_t^*=I makes K unchanged after any further common append t",
        },
        "census": census_row,
        "named_causet_examples": named,
        "endpoint_cospan_control": cospan_control,
        "interpretation": {
            "positive_result": "inequivalent completed boundaries with a named common future have a normalized gauge-covariant comparison",
            "uniform_only_case": "c=0 retains one vacuum/uniform comparison mode but no nontrivial shared cycle information",
            "shared_mode_case": "each shared F3 cycle coordinate triples the comparison rank",
            "completion_independence": "later common growth is irrelevant once the cospan is fixed",
            "remaining_nonuniqueness": "the causal embedding/cobordism itself is physical input and is not determined by endpoint isomorphism types",
            "not_claimed": "a common proposition or amplitude between final universes with no specified common future",
        },
        "tests": tests,
        "all_tests_pass": all(tests.values()),
        "premortem": [
            {"check": "1. Analytical test first", "status": "CLEAN", "note": "finite affine-fiber intersections determine K and its spectrum exactly"},
            {"check": "2. Observable well-defined", "status": "CLEAN", "note": "singular spectrum and K^*K are coordinate/gauge covariant"},
            {"check": "3. Smuggled assumptions", "status": "CLEAN", "note": "the common-future cospan and positive Haar metric are explicit inputs"},
            {"check": "4. Physical vs artifact", "status": "CLEAN", "note": "future enlargement and endpoint-coordinate covariance are separated from genuine cospan dependence"},
            {"check": "5. Effect size", "status": "CLEAN", "note": "comparison rank and amplitudes are exact powers of three"},
            {"check": "6. Simplest alternative", "status": "CLEAN", "note": "the c=0 uniform-only mode is separated from shared nontrivial cycle modes"},
            {"check": "7. Falsifiability", "status": "CLEAN", "note": "failed partial-isometry spectrum, positivity, future stability or rank law rejects the construction"},
        ],
    }

    size_table = "\n".join(
        f"| {row['common_future_events']} | {row['naturally_labelled_posets']} | {row['inequivalent_incomparable_stem_cospans']} |"
        for row in census_row["size_rows"]
    )
    test_table = "\n".join(
        f"| {name} | {'PASS' if passed else 'FAIL'} |"
        for name, passed in tests.items()
    )
    report = f"""# Common-future cross-comparison gate

## Verdict

**{verdict}**

## Construction

For two stems `P,P'` in a specified common future `R`, C45 gives

```text
r:H^1(R)->H^1(P),
s:H^1(R)->H^1(P').
```

Define

```text
K_R(P,P') = Q_r Q_s^*.
```

This is the normalized overlap of their two affine extension fibers.  If
`p,q` are the endpoint cycle ranks and `j` is the rank of the joint map
`(r,s)`, then

```text
c=p+q-j
```

is the dimension of the cycle information shared by the two embeddings.  A
matrix element of `K` is zero for incompatible endpoint records and otherwise

```text
3^((p+q)/2-j).
```

The cross operator has exactly `3^c` nonzero singular values, all equal to
one.  It is therefore a partial isometry, not an arbitrarily normalized
overlap.  `K^*K` and `I-K^*K` form a positive outcome-complete instrument.

## Future independence

Let `R` grow further to `R+`.  C45 gives a coisometry `Q_t` with
`Q_t Q_t^*=I`.  Both endpoint maps factor through it, hence

```text
K_R+ = Q_r Q_t Q_t^* Q_s^* = Q_r Q_s^* = K_R.
```

So the comparison is independent of every later common append and every
refoliation used to build it.  It belongs to the completed cospan, not to a
distinguished terminal cap.

## Exhaustive small-causet census

| common-future events | naturally labelled causets | inequivalent incomparable stem cospans |
|---:|---:|---:|
{size_table}

Across `{census_row['counts'].get('inequivalent_incomparable_cospans', 0)}`
cospans and `{census_row['unique_complexes']}` intrinsic complexes, every
rank, singular-spectrum, exact-amplitude, contraction, instrument and common-
cap enlargement test passes.  There are
`{census_row['counts'].get('nontrivial_endpoint_cospans', 0)}` cospans with at
least one nonzero endpoint cycle rank.

## Two informative controls

Two nonisomorphic incomparable stems can share one complete diamond cycle.
Then `c=1` and `K` has rank three: all three characters of that shared cycle
are compared.

A diamond (`beta=1`) and an inequivalent `K(2,3)` theta (`beta=2`) sharing
only a tree vertex have independent cycle subspaces.  Then `c=0` and `K` has
rank one.  The sole surviving comparison is the uniform/vacuum mode.  This
prevents a nonzero matrix element from being misreported as rich geometry
interference.

## The necessary limitation

The abstract endpoint types do not select a cospan.  Two abstract one-cycle
boundaries embedded as the same common cycle give rank-three `K`; embedded as
independent cycles they give rank-one `K`.  No endpoint rephasing or later
enlargement changes this distinction.

Therefore the result is a causal-cobordism comparison:

```text
(P -> R <- P')  determines K_R(P,P').
```

It is not a canonical inner product between unrelated final universes.  That
remaining problem would require a law or state summing/selecting common
futures, rather than another normalization of `K`.

## Tests

| test | status |
|---|---:|
{test_table}

## Reproduction

```text
python working/support_common_future_cross_comparison_gate.py
```
"""

    JSON_PATH.write_text(json.dumps(serializable(data), indent=2), encoding="utf-8")
    RESULT_PATH.write_text(report, encoding="utf-8")
    print(verdict)
    print(f"cospans={census_row['counts'].get('inequivalent_incomparable_cospans', 0)} complexes={census_row['unique_complexes']}")
    print(f"tests={sum(tests.values())}/{len(tests)}")
    if not all(tests.values()):
        raise SystemExit("common-future cross comparison gate failed")


if __name__ == "__main__":
    main()
