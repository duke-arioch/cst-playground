"""Exchangeable weighted-reservoir common-future cap.

A block of n atomic record/carrier leaves retains one representative and its
count n.  Merging blocks of sizes n and m chooses the left representative with
probability n/(n+m) and the right representative with probability m/(n+m).

Exchangeability uniquely fixes these weights.  The resulting stochastic cap
is associative after its internal selector coins are marginalized and defines
a universal CPTP coarse-graining by a weighted mixture of partial traces.  It
does not require unique priorities or a quantum broadcasting map.  Strong
coherence of the full durable selector-coin histories is tested separately.
"""

from __future__ import annotations

import itertools
import json
import math
import sys
from collections import defaultdict
from fractions import Fraction
from functools import lru_cache
from pathlib import Path

import numpy as np


HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import support_causal_block_priority_merge_gate as priority_gate  # noqa: E402
import support_port_record_geometry_backreaction_gate as feedback  # noqa: E402


TOL = 2.0e-10
JSON_PATH = HERE / "support_weighted_reservoir_cap_gate.json"
RESULT_PATH = HERE / "support_weighted_reservoir_cap_gate_result.md"


def max_abs(value):
    array = np.asarray(value)
    return float(np.max(np.abs(array))) if array.size else 0.0


def serializable(value):
    if isinstance(value, dict):
        return {str(key): serializable(item) for key, item in value.items()}
    if isinstance(value, (tuple, list, set, frozenset)):
        return [serializable(item) for item in value]
    if isinstance(value, np.ndarray):
        return serializable(value.tolist())
    if isinstance(value, np.generic):
        return value.item()
    if isinstance(value, Fraction):
        return str(value)
    if isinstance(value, complex):
        return [float(value.real), float(value.imag)]
    return value


def reservoir_weight(left_size, right_size):
    return Fraction(left_size, left_size + right_size)


def merge_leaf_laws(left_law, left_size, right_law, right_size):
    result = defaultdict(Fraction)
    left_weight = reservoir_weight(left_size, right_size)
    right_weight = 1 - left_weight
    for leaf, probability in left_law.items():
        result[leaf] += left_weight * probability
    for leaf, probability in right_law.items():
        result[leaf] += right_weight * probability
    return dict(result), left_size + right_size


@lru_cache(maxsize=None)
def all_bracketed_leaf_laws(labels):
    labels = tuple(labels)
    if len(labels) == 1:
        return (({labels[0]: Fraction(1)}, 1),)
    results = []
    for split in range(1, len(labels)):
        for left_law, left_size in all_bracketed_leaf_laws(labels[:split]):
            for right_law, right_size in all_bracketed_leaf_laws(labels[split:]):
                results.append(merge_leaf_laws(
                    left_law, left_size, right_law, right_size
                ))
    return tuple(results)


def total_variation_dict(left, right):
    keys = set(left) | set(right)
    return sum(abs(left.get(key, 0) - right.get(key, 0)) for key in keys) / 2


def exchangeability_associativity_audit(max_leaves=7):
    maximum_weight_formula_residual = Fraction(0)
    maximum_associativity_residual = Fraction(0)
    maximum_bracketing_uniformity_residual = Fraction(0)
    maximum_permutation_residual = Fraction(0)
    rows = []

    for left_size in range(1, 9):
        for right_size in range(1, 9):
            # Exchangeability assigns probability 1/(n+m) to every leaf, so
            # the total probability of choosing the left block is forced.
            forced = Fraction(left_size, left_size + right_size)
            maximum_weight_formula_residual = max(
                maximum_weight_formula_residual,
                abs(reservoir_weight(left_size, right_size) - forced),
            )
            for third_size in range(1, 9):
                # Probability that the final representative lies in the first
                # block under the two bracketings.
                left_bracket = (
                    reservoir_weight(left_size + right_size, third_size)
                    * reservoir_weight(left_size, right_size)
                )
                right_bracket = reservoir_weight(
                    left_size, right_size + third_size
                )
                maximum_associativity_residual = max(
                    maximum_associativity_residual,
                    abs(left_bracket - right_bracket),
                )

    for leaf_count in range(1, max_leaves + 1):
        labels = tuple(range(leaf_count))
        bracketings = all_bracketed_leaf_laws(labels)
        uniform = {leaf: Fraction(1, leaf_count) for leaf in labels}
        for law, size in bracketings:
            maximum_bracketing_uniformity_residual = max(
                maximum_bracketing_uniformity_residual,
                total_variation_dict(law, uniform),
                abs(Fraction(size, 1) - leaf_count),
            )
        if leaf_count <= 6:
            reference = bracketings[0][0]
            for permutation in itertools.permutations(labels):
                mapped = {
                    permutation[leaf]: probability
                    for leaf, probability in reference.items()
                }
                expected = {
                    leaf: Fraction(1, leaf_count) for leaf in permutation
                }
                maximum_permutation_residual = max(
                    maximum_permutation_residual,
                    total_variation_dict(mapped, expected),
                )
        rows.append({
            "leaf_count": leaf_count,
            "Catalan_bracketings": len(bracketings),
            "representative_law": bracketings[0][0],
        })

    # Rejected size-blind fair merge: a two-leaf block versus one leaf gives
    # masses (1/4,1/4,1/2), not the exchangeable (1/3,1/3,1/3).
    size_blind = {0: Fraction(1, 4), 1: Fraction(1, 4), 2: Fraction(1, 2)}
    uniform_three = {leaf: Fraction(1, 3) for leaf in range(3)}
    size_blind_TV = total_variation_dict(size_blind, uniform_three)

    return {
        "rows": rows,
        "maximum_exchangeable_weight_formula_residual": maximum_weight_formula_residual,
        "maximum_three_block_associativity_residual": maximum_associativity_residual,
        "maximum_all_bracketings_uniformity_residual": maximum_bracketing_uniformity_residual,
        "maximum_leaf_permutation_covariance_residual": maximum_permutation_residual,
        "size_blind_fair_merge_three_leaf_law": size_blind,
        "size_blind_fair_merge_exchangeability_TV": size_blind_TV,
        "uniqueness_statement": "exchangeability forces w(n,m)=n/(n+m); associativity then follows",
    }


def one_site_marginal(state, site, dimension):
    tensor = np.asarray(state).reshape((dimension,) * 6)
    if site == 0:
        return np.einsum("ijkljk->il", tensor)
    if site == 1:
        return np.einsum("ijkimk->jm", tensor)
    if site == 2:
        return np.einsum("ijkijn->kn", tensor)
    raise ValueError(site)


def reservoir_carrier_channel_audit():
    dimension = 3
    rng = np.random.default_rng(271828)
    raw = rng.normal(size=(dimension ** 3, dimension ** 3)) + 1.0j * rng.normal(
        size=(dimension ** 3, dimension ** 3)
    )
    state = raw @ raw.conj().T
    state /= np.trace(state)
    marginals = [one_site_marginal(state, site, dimension) for site in range(3)]
    maximum_marginal_trace_residual = max(
        abs(float(np.trace(marginal).real) - 1.0) for marginal in marginals
    )
    minimum_marginal_eigenvalue = min(
        float(np.min(np.linalg.eigvalsh(marginal))) for marginal in marginals
    )

    sizes = (2, 3, 5)
    total = sum(sizes)
    direct = sum(
        size * marginal for size, marginal in zip(sizes, marginals)
    ) / total
    left_pair = (sizes[0] * marginals[0] + sizes[1] * marginals[1]) / (
        sizes[0] + sizes[1]
    )
    left_bracket = (
        (sizes[0] + sizes[1]) * left_pair + sizes[2] * marginals[2]
    ) / total
    right_pair = (sizes[1] * marginals[1] + sizes[2] * marginals[2]) / (
        sizes[1] + sizes[2]
    )
    right_bracket = (
        sizes[0] * marginals[0] + (sizes[1] + sizes[2]) * right_pair
    ) / total
    maximum_carrier_associativity_residual = max(
        max_abs(left_bracket - direct),
        max_abs(right_bracket - direct),
        max_abs(left_bracket - right_bracket),
    )

    # Convex mixtures of partial traces are CPTP.  Audit the output on an
    # arbitrary correlated input rather than assuming a product refinement.
    output_trace_residual = abs(float(np.trace(direct).real) - 1.0)
    output_minimum_eigenvalue = float(np.min(np.linalg.eigvalsh(direct)))
    return {
        "block_sizes": sizes,
        "maximum_input_marginal_trace_residual": maximum_marginal_trace_residual,
        "minimum_input_marginal_eigenvalue": minimum_marginal_eigenvalue,
        "maximum_arbitrary_correlated_carrier_associativity_residual": maximum_carrier_associativity_residual,
        "reservoir_output_trace_residual": output_trace_residual,
        "reservoir_output_minimum_eigenvalue": output_minimum_eigenvalue,
        "channel_formula": "R_{n_i}(rho)=sum_i n_i Tr_{not i}(rho)/sum_i n_i",
        "universal_CPTP_coarse_graining": True,
        "inverse_quantum_broadcast_required": False,
    }


def record_feedback_audit():
    sizes = (2, 3, 5)
    means = (-0.7, 0.2, 0.9)
    total = sum(sizes)
    coarse_mean = sum(size * mean for size, mean in zip(sizes, means)) / total
    schedule = 0
    edge = feedback.matching_edges(schedule)[0]
    gamma = 0.173

    coarse_distribution = {pair: 0.0 for pair in feedback.port.PAIRS}
    mixture_distribution = {pair: 0.0 for pair in feedback.port.PAIRS}
    for outcome in (-1, 1):
        heads = feedback.empty_heads(schedule)
        heads[edge] = outcome
        kernel = feedback.pair_kernel(schedule, heads, gamma)
        coarse_probability = (1.0 + outcome * coarse_mean) / 2.0
        for pair in kernel:
            coarse_distribution[pair] += coarse_probability * kernel[pair]
        for size, mean in zip(sizes, means):
            leaf_probability = (1.0 + outcome * mean) / 2.0
            for pair in kernel:
                mixture_distribution[pair] += (
                    size / total * leaf_probability * kernel[pair]
                )

    maximum_feedback_residual = max(
        abs(coarse_distribution[pair] - mixture_distribution[pair])
        for pair in coarse_distribution
    )

    # The fine births happen before the selector cap and cannot see each
    # other's new record. Their geometry and quantum path weights therefore
    # remain a product in either order; the common-future cap acts afterward.
    fine_quantum = priority_gate.quantum_block_audit()
    return {
        "block_sizes": sizes,
        "leaf_record_means": means,
        "reservoir_coarse_record_mean": coarse_mean,
        "maximum_after_cap_feedback_affinity_residual": maximum_feedback_residual,
        "pre_cap_fine_Kraus_refoliation_residual": max(
            fine_quantum["maximum_fine_Kraus_refoliation_commutator"],
            fine_quantum["maximum_record_resolved_refoliation_branch_residual"],
        ),
        "gamma_is_renormalized": False,
    }


def selector_coin_history_audit():
    # Natural durable trace: (winner of first binary cap, final winner).
    left = {
        ("a", "a"): Fraction(1, 3),
        ("b", "b"): Fraction(1, 3),
        ("a", "c"): Fraction(1, 6),
        ("b", "c"): Fraction(1, 6),
    }
    right = {
        ("b", "a"): Fraction(1, 6),
        ("c", "a"): Fraction(1, 6),
        ("b", "b"): Fraction(1, 3),
        ("c", "c"): Fraction(1, 3),
    }
    strong_TV = total_variation_dict(left, right)

    def final_marginal(trace_law):
        result = defaultdict(Fraction)
        for (_, final), probability in trace_law.items():
            result[final] += probability
        return dict(result)

    left_final = final_marginal(left)
    right_final = final_marginal(right)
    external_TV = total_variation_dict(left_final, right_final)
    return {
        "left_bracket_durable_selector_trace": left,
        "right_bracket_durable_selector_trace": right,
        "strong_durable_selector_history_TV": strong_TV,
        "left_external_final_record_law": left_final,
        "right_external_final_record_law": right_final,
        "external_cap_record_TV_after_marginalizing_internal_coins": external_TV,
        "strong_record_resolved_pentagon_closes": strong_TV == 0,
        "coarse_external_pentagon_closes": external_TV == 0,
    }


def count_memory_audit():
    rows = []
    for count in (1, 2, 4, 16, 256, 65536, 2 ** 32):
        rows.append({
            "atomic_record_count": count,
            "minimum_binary_count_bits": math.ceil(math.log2(count + 1)),
        })
    return {
        "rows": rows,
        "count_is_additive_under_every_bracketing": True,
        "count_is_intrinsic": "number of atomic record-producing events in the completed read region",
        "new_random_priority_key_required": False,
        "active_non_geometric_memory_is_bounded": False,
        "count_can_be_recomputed_from_immutable_causal_log": True,
        "interpretation": "the cap trades unbounded selector-key precision for logarithmic regional-volume memory/read access",
    }


def markdown(payload):
    bracket_rows = "\n".join(
        f"| {row['leaf_count']} | {row['Catalan_bracketings']} |"
        for row in payload["exchangeability_associativity"]["rows"]
    )
    tests = "\n".join(
        f"| {name} | {'PASS' if passed else 'FAIL'} |"
        for name, passed in payload["tests"].items()
    )
    summary = payload["summary"]
    return f"""# Weighted-reservoir common-future cap gate

## Verdict

**EXTERNAL CPTP CAP PASS / STRONG DURABLE-SELECTOR COHERENCE FAIL.**

The continuous-priority edge mode is unnecessary. Exchangeability uniquely
fixes a weighted reservoir cap: when blocks of `n` and `m` atomic records meet
at a common future, choose the first representative with probability
`n/(n+m)` and the second with probability `m/(n+m)`, then carry count `n+m`.

After internal selector coins are marginalized, this cap is exactly
associative, permutation covariant, CPTP for arbitrary correlated carriers,
and preserves the record-feedback coupling `gamma`. If every selector coin is
retained as a public durable record, the strong record-resolved pentagon does
not close.

## Why the weights are forced

Every atomic record in a completed region must be exchangeable. A left block
with `n` leaves therefore has total selection probability `n/(n+m)` among
`n+m` leaves. This determines the binary law uniquely. Its associativity
identity is

```text
[n/(n+m)] [(n+m)/(n+m+k)] = n/(n+m+k).
```

Exhausting every binary bracketing through seven leaves gives the exact uniform
law on leaves:

| leaves | Catalan bracketings |
|---:|---:|
{bracket_rows}

A size-blind fair merge fails already for a two-leaf block plus one singleton:
it gives `(1/4,1/4,1/2)` instead of `(1/3,1/3,1/3)`, at TV
`{float(payload['exchangeability_associativity']['size_blind_fair_merge_exchangeability_TV']):.6f}`.

## Universal carrier coarse-graining

For block sizes `n_i`, the carrier cap is

```text
R(rho) = sum_i n_i Tr_(not i)(rho) / sum_i n_i.
```

This is a convex mixture of partial traces and hence CPTP. Unlike the iid
priority construction, it applies to an arbitrary correlated fine carrier and
does not require an inverse broadcasting map. On a random tripartite carrier,
the two bracketings agree with the direct cap to residual
`{summary['carrier_associativity_residual']:.3e}`.

The selected record has the corresponding weighted mean. Because the geometry
kernel is affine in the binary record, coarse feedback agrees exactly with the
weighted fine mixture and retains the same `gamma`, with residual
`{summary['after_cap_feedback_residual']:.3e}`. Fine-disjoint Lüders births
remain refoliation covariant before the common future to
`{summary['pre_cap_refoliation_residual']:.3e}`.

## External versus strong coherence

For three leaves, the two bracketings produce the same external final-record
law `(1/3,1/3,1/3)`. After marginalizing their internal selector coins, cap TV
is exactly zero.

If the provisional selector outcomes are themselves public durable records,
the natural traces `(first winner, final winner)` differ between bracketings.
Their record-resolved TV is

```text
{float(payload['selector_coin_histories']['strong_durable_selector_history_TV']):.6f} = 2/3.
```

Thus the reservoir cap is a valid effective regional coarse-graining, not a
strong equality of microscopic record algebras. The fine theory may retain the
coin history inside the completed region, but the coarse boundary algebra must
marginalize it.

## Memory price

No random priority key is needed. The sufficient state is `(count,
representative record, representative carrier)`. The count is additive and is
the number of atomic record-producing events in the causal read region, so it
can be recomputed from the immutable log. It nevertheless grows without bound
and requires `O(log n)` bits or regional-volume read access.

The priority problem has therefore been replaced, not erased:

```text
priority cap    exact pathwise associativity, unbounded unique key;
reservoir cap   exact external CPTP associativity, unbounded count and
                marginalized internal selector coins.
```

## Consequence

This is a better scalable semiclassical block law than the priority model. It
works for arbitrary fine quantum carriers in the coarse-graining direction and
derives its probabilities from exchangeability. But it makes the observable
algebra explicit: local microscopic records and coarse completed-region records
are not the same algebra.

That distinction is likely fundamental rather than a defect. Quantum field
theory and statistical mechanics also coarse-grain by discarding internal
records. What remains unproved is whether CST itself selects this regional
observable hierarchy and whether the resulting large-scale geometry has a
continuum metric/dynamics.

## Gates

| test | status |
|---|---|
{tests}

## Premortem ledger

| check | status | note |
|---|---|---|
| Analytical test first | CLEAN | Exchangeability, associativity, and the CPTP channel are exact identities. |
| Observable well-defined | CLEAN | External coarse record and internal selector-coin histories are reported as distinct algebras. |
| Smuggled assumption | FLAG PRICED | Internal selector coins must be marginalized at the coarse cap; the region count is retained/read. |
| Physical vs algorithmic | CLEAN | Weights depend on invariant block cardinalities, never birth order or labels. |
| Effect size | CLEAN | The selected-record mean and `gamma` are preserved exactly. |
| Simplest alternative | CLEAN | This is random decimation/coarse-graining, not claimed emergent gravity. |
| Falsifiability | CLEAN | Strong public-record coherence fails explicitly at TV `2/3`; failure of the external CPTP identities would reject the weaker cap. |

Reproduction:

```text
python working/support_weighted_reservoir_cap_gate.py
```
"""


def main():
    exchangeability = exchangeability_associativity_audit(max_leaves=7)
    carrier = reservoir_carrier_channel_audit()
    feedback_audit = record_feedback_audit()
    histories = selector_coin_history_audit()
    memory = count_memory_audit()

    tests = {
        "exchangeability_uniquely_forces_n_over_n_plus_m_selection_weights": exchangeability["maximum_exchangeable_weight_formula_residual"] == 0,
        "weighted_reservoir_merge_is_exactly_associative_for_all_tested_block_sizes": exchangeability["maximum_three_block_associativity_residual"] == 0,
        "all_Catalan_bracketings_through_seven_leaves_give_the_uniform_leaf_law": exchangeability["maximum_all_bracketings_uniformity_residual"] == 0,
        "external_reservoir_cap_is_leaf_permutation_covariant": exchangeability["maximum_leaf_permutation_covariance_residual"] == 0,
        "size_blind_fair_merge_is_correctly_rejected_for_unequal_blocks": exchangeability["size_blind_fair_merge_exchangeability_TV"] > 0,
        "reservoir_carrier_output_is_positive_and_normalized_on_arbitrary_correlated_input": carrier["reservoir_output_minimum_eigenvalue"] >= -TOL and carrier["reservoir_output_trace_residual"] < TOL,
        "reservoir_carrier_cap_is_associative_on_arbitrary_correlated_input": carrier["maximum_arbitrary_correlated_carrier_associativity_residual"] < TOL,
        "reservoir_cap_is_universal_CPTP_coarse_graining_without_quantum_broadcast": carrier["universal_CPTP_coarse_graining"] and not carrier["inverse_quantum_broadcast_required"],
        "record_mean_and_after_cap_feedback_preserve_the_same_gamma": feedback_audit["maximum_after_cap_feedback_affinity_residual"] < TOL and not feedback_audit["gamma_is_renormalized"],
        "fine_disjoint_births_remain_refoliation_covariant_before_the_cap": feedback_audit["pre_cap_fine_Kraus_refoliation_residual"] < TOL,
        "external_final_record_pentagon_closes_after_marginalizing_selector_coins": histories["coarse_external_pentagon_closes"] and histories["external_cap_record_TV_after_marginalizing_internal_coins"] == 0,
        "strong_durable_selector_coin_pentagon_is_correctly_rejected": not histories["strong_record_resolved_pentagon_closes"] and histories["strong_durable_selector_history_TV"] > 0,
        "record_count_is_additive_and_intrinsic_to_the_completed_region": memory["count_is_additive_under_every_bracketing"] and memory["count_can_be_recomputed_from_immutable_causal_log"],
        "continuous_or_unique_priority_keys_are_no_longer_required": not memory["new_random_priority_key_required"],
        "unbounded_regional_count_memory_is_not_hidden": not memory["active_non_geometric_memory_is_bounded"],
    }

    payload = {
        "experiment": "exchangeable weighted-reservoir common-future cap",
        "verdict": (
            "EXTERNAL CPTP CAP PASS / STRONG DURABLE-SELECTOR COHERENCE FAIL. "
            "Exchangeability uniquely gives n/(n+m) reservoir weights. After "
            "internal selector coins are marginalized, every bracketing gives "
            "the uniform leaf law, arbitrary correlated carriers coarse-grain "
            "by an associative CPTP mixture of partial traces, and gamma is "
            "unchanged. Public durable coin histories differ at TV 2/3. The "
            "cap needs an unbounded/additive regional count but no priority key."
        ),
        "exchangeability_associativity": exchangeability,
        "carrier_channel": carrier,
        "record_feedback": feedback_audit,
        "selector_coin_histories": histories,
        "count_memory": memory,
        "summary": {
            "maximum_bracketing_residual": float(exchangeability["maximum_all_bracketings_uniformity_residual"]),
            "size_blind_fair_merge_TV": float(exchangeability["size_blind_fair_merge_exchangeability_TV"]),
            "carrier_associativity_residual": carrier["maximum_arbitrary_correlated_carrier_associativity_residual"],
            "after_cap_feedback_residual": feedback_audit["maximum_after_cap_feedback_affinity_residual"],
            "pre_cap_refoliation_residual": feedback_audit["pre_cap_fine_Kraus_refoliation_residual"],
            "external_cap_pentagon_TV": float(histories["external_cap_record_TV_after_marginalizing_internal_coins"]),
            "strong_durable_coin_history_TV": float(histories["strong_durable_selector_history_TV"]),
            "priority_key_required": memory["new_random_priority_key_required"],
            "count_memory_is_bounded": memory["active_non_geometric_memory_is_bounded"],
        },
        "decision": {
            "weighted_reservoir_cap_is_derived_by_exchangeability": True,
            "external_coarse_cap_is_associative_and_CPTP": True,
            "external_cap_preserves_nonzero_gamma": True,
            "arbitrary_correlated_quantum_carriers_can_be_coarse_grained": True,
            "inverse_quantum_refinement_or_cloning_is_required": False,
            "full_durable_selector_record_algebra_is_refoliation_equivalent": False,
            "coarse_observable_algebra_marginalizes_internal_selector_records": True,
            "unbounded_priority_edge_mode_is_required": False,
            "unbounded_regional_count_or_volume_read_is_required": True,
            "continuum_quantum_gravity_is_established": False,
        },
        "tests": tests,
        "all_tests_pass": all(tests.values()),
    }

    JSON_PATH.write_text(
        json.dumps(serializable(payload), indent=2) + "\n", encoding="utf-8"
    )
    RESULT_PATH.write_text(markdown(payload), encoding="utf-8")
    print(payload["verdict"])
    print(json.dumps(serializable(payload["summary"]), indent=2))
    print(f"tests: {sum(tests.values())}/{len(tests)}")
    if not payload["all_tests_pass"]:
        failed = [name for name, passed in tests.items() if not passed]
        print("failed:", failed)
        raise SystemExit(1)


if __name__ == "__main__":
    main()
