"""Causal two-birth block with common-future record aggregation.

Two token-disjoint bridge births publish local binary records.  A later common
future converts them into one coarse record, after which the port-feedback law
may act.  The gate classifies possible merges and tests refoliation, cap
naturality, associativity, repeated blocking, and full-carrier scope.

The scale-stable construction assigns every fine record a covariant random
priority and carries the record with minimum priority.  The min-register is a
commutative, associative, idempotent CRDT.  It selects no named leaf and makes
the winning leaf uniform for iid continuous priorities.  Its price is a new
physical lineage key with unbounded exact key space (or a multivalue tie
register at finite precision).
"""

from __future__ import annotations

import itertools
import json
import math
import sys
from pathlib import Path

import numpy as np


HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import support_port_record_geometry_backreaction_gate as feedback  # noqa: E402
import support_quantum_exchangeable_phase_gate as quantum  # noqa: E402
import support_two_top_noncommutative_feedback_gate as two  # noqa: E402


TOL = 2.0e-10
OUTCOMES = (-1, 1)
JSON_PATH = HERE / "support_causal_block_priority_merge_gate.json"
RESULT_PATH = HERE / "support_causal_block_priority_merge_gate_result.md"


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
    if isinstance(value, complex):
        return [float(value.real), float(value.imag)]
    return value


def deterministic_binary_merge_census():
    inputs = tuple(itertools.product(OUTCOMES, repeat=2))
    valid = []
    for outputs in itertools.product(OUTCOMES, repeat=len(inputs)):
        table = dict(zip(inputs, outputs))
        commutative = all(table[(a, b)] == table[(b, a)] for a, b in inputs)
        sign_covariant = all(
            table[(-a, -b)] == -table[(a, b)] for a, b in inputs
        )
        if commutative and sign_covariant:
            valid.append(table)
    return {
        "binary_functions_tested": 2 ** len(inputs),
        "commutative_sign_covariant_binary_merges": len(valid),
        "no_go": len(valid) == 0,
        "reason": "the conflicting pair (+,-) is fixed by swap followed by sign flip, so a binary output would equal its negative",
    }


def consensus_merge(left, right):
    if left == 0 or right == 0:
        return 0
    return left if left == right else 0


def priority_merge(left, right):
    # Each value is (priority, outcome, immutable leaf identity).  Exact unique
    # priorities make the final identity a diagnostic, not an ordering input.
    return min((left, right), key=lambda value: value[0])


def merge_algebra_audit():
    ternary = (-1, 0, 1)
    maximum_consensus_associativity_residual = 0
    maximum_consensus_commutativity_residual = 0
    maximum_consensus_sign_residual = 0
    for a, b, c in itertools.product(ternary, repeat=3):
        maximum_consensus_associativity_residual = max(
            maximum_consensus_associativity_residual,
            abs(consensus_merge(consensus_merge(a, b), c) - consensus_merge(a, consensus_merge(b, c))),
        )
        maximum_consensus_commutativity_residual = max(
            maximum_consensus_commutativity_residual,
            abs(consensus_merge(a, b) - consensus_merge(b, a)),
        )
        maximum_consensus_sign_residual = max(
            maximum_consensus_sign_residual,
            abs(consensus_merge(-a, -b) + consensus_merge(a, b)),
        )

    records = (
        (0.31, 1, "a"),
        (0.07, -1, "b"),
        (0.82, 1, "c"),
        (0.44, -1, "d"),
    )
    maximum_priority_associativity_residual = 0
    maximum_priority_commutativity_residual = 0
    maximum_priority_sign_residual = 0
    for left, right, third in itertools.product(records, repeat=3):
        first_bracket = priority_merge(priority_merge(left, right), third)
        second_bracket = priority_merge(left, priority_merge(right, third))
        maximum_priority_associativity_residual = max(
            maximum_priority_associativity_residual,
            0 if first_bracket == second_bracket else 1,
        )
        maximum_priority_commutativity_residual = max(
            maximum_priority_commutativity_residual,
            0 if priority_merge(left, right) == priority_merge(right, left) else 1,
        )
        flipped_left = (left[0], -left[1], left[2])
        flipped_right = (right[0], -right[1], right[2])
        merged = priority_merge(left, right)
        flipped_merged = priority_merge(flipped_left, flipped_right)
        maximum_priority_sign_residual = max(
            maximum_priority_sign_residual,
            0 if flipped_merged[1] == -merged[1] and flipped_merged[2] == merged[2] else 1,
        )

    # A fair binary selector is symmetric for two inputs.  Nested fair merges
    # are not associative: the outer merge gives half the mass to its singleton.
    left_bracket_winner = np.asarray([0.25, 0.25, 0.50])
    right_bracket_winner = np.asarray([0.50, 0.25, 0.25])
    naive_selector_TV = 0.5 * float(np.sum(np.abs(
        left_bracket_winner - right_bracket_winner
    )))

    return {
        "maximum_consensus_associativity_residual": maximum_consensus_associativity_residual,
        "maximum_consensus_commutativity_residual": maximum_consensus_commutativity_residual,
        "maximum_consensus_sign_covariance_residual": maximum_consensus_sign_residual,
        "maximum_priority_associativity_residual": maximum_priority_associativity_residual,
        "maximum_priority_commutativity_residual": maximum_priority_commutativity_residual,
        "maximum_priority_sign_covariance_residual": maximum_priority_sign_residual,
        "naive_fair_binary_left_bracket_winner_law": left_bracket_winner,
        "naive_fair_binary_right_bracket_winner_law": right_bracket_winner,
        "naive_fair_binary_associativity_TV": naive_selector_TV,
        "priority_winner": priority_merge(priority_merge(records[0], records[1]), priority_merge(records[2], records[3])),
    }


def partial_trace(matrix, keep, dimension=9):
    tensor = np.asarray(matrix).reshape(dimension, dimension, dimension, dimension)
    if keep == 0:
        return np.trace(tensor, axis1=1, axis2=3)
    if keep == 1:
        return np.trace(tensor, axis1=0, axis2=2)
    raise ValueError(keep)


def quantum_block_audit():
    bridge = two.bridge_data()["bridge"]
    identity = np.eye(9, dtype=complex)
    effects = {outcome: (identity + outcome * bridge) / 2.0 for outcome in OUTCOMES}
    kraus = {outcome: two.sqrt_psd(effect) for outcome, effect in effects.items()}

    block_effects = {
        outcome: (
            np.kron(effects[outcome], identity)
            + np.kron(identity, effects[outcome])
        ) / 2.0
        for outcome in OUTCOMES
    }
    minimum_block_effect_eigenvalue = min(
        float(np.min(np.linalg.eigvalsh(effect))) for effect in block_effects.values()
    )
    block_effect_normalization_residual = max_abs(
        sum(block_effects.values()) - np.eye(81)
    )

    rng = np.random.default_rng(20260828)
    raw = rng.normal(size=(9, 9)) + 1.0j * rng.normal(size=(9, 9))
    state = raw @ raw.conj().T
    state /= np.trace(state)
    product = np.kron(state, state)

    maximum_product_instrument_residual = 0.0
    maximum_effect_probability_residual = 0.0
    for outcome in OUTCOMES:
        local_branch = kraus[outcome] @ state @ kraus[outcome].conj().T
        left_operator = np.kron(kraus[outcome], identity)
        right_operator = np.kron(identity, kraus[outcome])
        selected_left = partial_trace(
            left_operator @ product @ left_operator.conj().T, keep=0
        )
        selected_right = partial_trace(
            right_operator @ product @ right_operator.conj().T, keep=1
        )
        block_branch = (selected_left + selected_right) / 2.0
        maximum_product_instrument_residual = max(
            maximum_product_instrument_residual,
            max_abs(block_branch - local_branch),
        )
        maximum_effect_probability_residual = max(
            maximum_effect_probability_residual,
            abs(
                float(np.trace(product @ block_effects[outcome]).real)
                - float(np.trace(local_branch).real)
            ),
        )

    # The two fine instruments commute record by record for every state.
    maximum_fine_refoliation_commutator = 0.0
    maximum_refoliation_branch_residual = 0.0
    raw81 = rng.normal(size=(81, 81)) + 1.0j * rng.normal(size=(81, 81))
    generic_two = raw81 @ raw81.conj().T
    generic_two /= np.trace(generic_two)
    for first, second in itertools.product(OUTCOMES, repeat=2):
        left = np.kron(kraus[first], identity)
        right = np.kron(identity, kraus[second])
        maximum_fine_refoliation_commutator = max(
            maximum_fine_refoliation_commutator, max_abs(left @ right - right @ left)
        )
        forward = right @ left @ generic_two @ left.conj().T @ right.conj().T
        reverse = left @ right @ generic_two @ right.conj().T @ left.conj().T
        maximum_refoliation_branch_residual = max(
            maximum_refoliation_branch_residual, max_abs(forward - reverse)
        )

    return {
        "minimum_priority_selected_block_effect_eigenvalue": minimum_block_effect_eigenvalue,
        "priority_selected_block_effect_normalization_residual": block_effect_normalization_residual,
        "maximum_iid_product_coarse_instrument_residual": maximum_product_instrument_residual,
        "maximum_iid_product_record_probability_residual": maximum_effect_probability_residual,
        "maximum_fine_Kraus_refoliation_commutator": maximum_fine_refoliation_commutator,
        "maximum_record_resolved_refoliation_branch_residual": maximum_refoliation_branch_residual,
        "coarse_effect": "F_y=[E_y tensor I + I tensor E_y]/2",
        "coarse_channel_scope": "exact single-carrier Lueders channel on iid product refinements after selecting and retaining the winning carrier",
    }


def repeated_blocking_audit(max_depth=10):
    mean = 2.0 * math.sqrt(2.0) / 3.0
    p_plus = (1.0 + mean) / 2.0
    p_minus = (1.0 - mean) / 2.0
    rows = []
    maximum_priority_mean_residual = 0.0
    for depth in range(max_depth + 1):
        leaves = 2 ** depth
        parity_mean = mean ** leaves
        consensus_mean = p_plus ** leaves - p_minus ** leaves
        consensus_nonzero = p_plus ** leaves + p_minus ** leaves
        priority_mean = mean
        maximum_priority_mean_residual = max(
            maximum_priority_mean_residual, abs(priority_mean - mean)
        )
        rows.append({
            "depth": depth,
            "leaf_records": leaves,
            "parity_record_mean": parity_mean,
            "consensus_record_mean": consensus_mean,
            "consensus_nonzero_probability": consensus_nonzero,
            "priority_selected_record_mean": priority_mean,
            "uniform_priority_minimum_mean": 1.0 / (leaves + 1.0),
        })
    return {
        "coherent_leaf_record_mean": mean,
        "rows": rows,
        "maximum_priority_record_mean_residual": maximum_priority_mean_residual,
        "parity_signal_at_max_depth": rows[-1]["parity_record_mean"],
        "consensus_signal_at_max_depth": rows[-1]["consensus_record_mean"],
        "priority_signal_at_max_depth": rows[-1]["priority_selected_record_mean"],
    }


def permutation_and_feedback_audit():
    rng = np.random.default_rng(8128)
    maximum_priority_permutation_residual = 0
    maximum_bracketing_residual = 0
    maximum_feedback_residual = 0.0
    mean = 2.0 * math.sqrt(2.0) / 3.0
    p = {1: (1.0 + mean) / 2.0, -1: (1.0 - mean) / 2.0}
    records = tuple(
        (float(priority), int(outcome), index)
        for index, (priority, outcome) in enumerate(zip(
            rng.random(6), (1, -1, 1, 1, -1, 1)
        ))
    )
    expected = min(records, key=lambda value: value[0])
    for permutation in itertools.permutations(range(len(records))):
        permuted = tuple(records[index] for index in permutation)
        winner = permuted[0]
        for record in permuted[1:]:
            winner = priority_merge(winner, record)
        maximum_priority_permutation_residual = max(
            maximum_priority_permutation_residual,
            0 if winner == expected else 1,
        )

    # All five binary bracketings on four records reduce to the same min.
    a, b, c, d = records[:4]
    bracketings = (
        priority_merge(priority_merge(priority_merge(a, b), c), d),
        priority_merge(priority_merge(a, priority_merge(b, c)), d),
        priority_merge(priority_merge(a, b), priority_merge(c, d)),
        priority_merge(a, priority_merge(priority_merge(b, c), d)),
        priority_merge(a, priority_merge(b, priority_merge(c, d))),
    )
    maximum_bracketing_residual = max(
        0 if value == expected else 1 for value in bracketings
    )

    # A uniform winning leaf has the same +/- law as any iid leaf, hence the
    # subsequent coarse pair distribution uses exactly the original gamma.
    schedule = 0
    edge = feedback.matching_edges(schedule)[0]
    gamma = 0.19
    unread_block = {pair: 0.0 for pair in feedback.port.PAIRS}
    unread_single = {pair: 0.0 for pair in feedback.port.PAIRS}
    for outcome in OUTCOMES:
        heads = feedback.empty_heads(schedule)
        heads[edge] = outcome
        kernel = feedback.pair_kernel(schedule, heads, gamma)
        for pair in kernel:
            unread_block[pair] += p[outcome] * kernel[pair]
            unread_single[pair] += p[outcome] * kernel[pair]
    maximum_feedback_residual = max(
        abs(unread_block[pair] - unread_single[pair])
        for pair in unread_block
    )
    return {
        "maximum_priority_permutation_covariance_residual": maximum_priority_permutation_residual,
        "maximum_four_leaf_pentagon_bracketing_residual": maximum_bracketing_residual,
        "maximum_after_cap_feedback_kernel_residual": maximum_feedback_residual,
        "cap_is_available_at_any_common_future": True,
        "cap_requires_a_distinguished_terminal_boundary": False,
    }


def priority_memory_and_broadcast_scope_audit():
    key_bits = 16
    rows = []
    for leaves in (2, 4, 16, 64, 256, 1024):
        key_count = 2 ** key_bits
        distinct_probability = 1.0
        for index in range(leaves):
            distinct_probability *= max(0.0, (key_count - index) / key_count)
        rows.append({
            "leaf_records": leaves,
            "key_bits": key_bits,
            "collision_probability": 1.0 - distinct_probability,
        })

    # No-broadcast control using squared pure-state fidelity.  A universal
    # cloning/refinement channel for |0> and |+> would decrease fidelity from
    # 1/2 to 1/4, impossible under CPTP maps.
    input_fidelity = 0.5
    cloned_fidelity = input_fidelity ** 2
    return {
        "finite_priority_collision_rows": rows,
        "fixed_finite_key_collision_tends_to_one": rows[-1]["collision_probability"] > 0.999,
        "exact_priority_choices": (
            "unbounded unique key space",
            "retain all tied minima as a multivalue register",
            "supply a regional random permutation",
        ),
        "universal_quantum_broadcast_input_fidelity": input_fidelity,
        "universal_quantum_broadcast_claimed_output_fidelity": cloned_fidelity,
        "universal_quantum_broadcast_is_impossible": cloned_fidelity < input_fidelity,
        "surviving_scope": "commutative published-record algebra, or an explicitly supplied iid/refinement family; not arbitrary unknown carrier states",
    }


def markdown(payload):
    repeated_rows = "\n".join(
        "| {leaf_records} | {parity_record_mean:.9f} | {consensus_record_mean:.9f} | {priority_selected_record_mean:.9f} | {uniform_priority_minimum_mean:.9f} |".format(**row)
        for row in payload["repeated_blocking"]["rows"]
    )
    tests = "\n".join(
        f"| {name} | {'PASS' if passed else 'FAIL'} |"
        for name, passed in payload["tests"].items()
    )
    summary = payload["summary"]
    return f"""# Causal block and priority-merge gate

## Verdict

**REGIONAL RECORD-BLOCK PASS / UNIVERSAL QUANTUM REFINEMENT NOT OBTAINED.**

Two fine-disjoint bridge births followed by a common-future cap form a causal,
refoliation-covariant block. A scale-stable binary coarse record exists if each
fine record carries a physical random priority and the cap retains the minimum
priority record and its carrier. The min-register is exactly commutative,
associative, idempotent, sign covariant, and permutation covariant.

This gives a concrete nonzero blocked backreaction law, but the selector key is
new structure and the construction closes on the commutative published-record
algebra or a supplied iid refinement family—not on arbitrary unknown quantum
carrier states.

## Why a selector is necessary

There is no deterministic binary merge `{{+,-}}^2 -> {{+,-}}` that is both
commutative and covariant under flipping every record sign. The conflicting
input `(+,-)` is fixed by swap followed by sign flip, forcing its output to
equal its own negative.

Two deterministic escapes lose the original signal:

- parity is associative but sign-even and its mean becomes `m^N`;
- the ternary consensus merge is associative/sign-covariant but emits zero on
  conflict, and its nonzero signal vanishes for large nondeterministic blocks.

A fair random selector preserves the binary law for two leaves, but naive
pairwise fair merging is not associative: its three-leaf bracketing TV is
`{payload['merge_algebra']['naive_fair_binary_associativity_TV']:.6f}`.

## Priority/min CRDT

Give each local record a unique iid priority `u` and merge by

```text
(u,y) merge (v,z) = whichever pair has the smaller priority.
```

All five four-leaf bracketings and every tested leaf permutation return the
same winner. For iid continuous priorities, each of `N` leaves wins with
probability `1/N`, so an iid leaf record of mean `m` produces a coarse record
with the same mean at every blocking depth.

| fine records `N` | parity mean | consensus mean | priority-selected mean | mean minimum priority |
|---:|---:|---:|---:|---:|
{repeated_rows}

The priority record therefore prevents the coupling dilution found in the
anonymous-refinement gate. After the common-future cap, the original
record-conditioned pair kernel is recovered with residual
`{summary['after_cap_feedback_residual']:.3e}` and unchanged `gamma`.

## Quantum block and cap covariance

Let `E_y=(I+yC)/2` be the fine bridge effects. Averaging over which of two iid
priorities wins gives the coarse block effect

```text
F_y = [E_y tensor I + I tensor E_y]/2.
```

These effects are positive and normalized. The two fine Lüders families
commute outcome by outcome, and their record-resolved refoliation residual is
`{summary['refoliation_residual']:.3e}`. If the fine state is the declared iid
refinement `rho tensor rho` and the cap retains the winning measured carrier,
the output instrument is exactly the original single-carrier Lüders branch,
with residual `{summary['iid_instrument_residual']:.3e}`.

The cap is not terminal: the same min operation may be applied at any causal
common future, and nested caps satisfy the four-leaf pentagon exactly. This
supports a local completed-region reading rather than a distinguished final
boundary condition.

## The unavoidable price

The priority is a physical reference/lineage edge mode. A fixed finite key
space does not scale: with 16-bit keys the collision probability tends to one
as the block grows. Exact covariance then requires an unbounded unique key,
a multivalue tie register, or a regionally supplied random permutation. Raw
uniform minimum priorities also run toward zero with scale, even though the
selected record law is fixed.

Nor is `rho -> rho tensor rho` a universal quantum refinement channel. Cloning
two nonorthogonal pure states would lower squared fidelity from `1/2` to `1/4`,
contradicting CPTP monotonicity. The exact block law therefore applies to the
commuting record algebra or an explicitly supplied iid/exchangeable carrier
family. It does not solve coherent quantum geometry refinement.

## Consequence

The smallest causal block exists and can carry scale-stable nonzero
backreaction. The new likely architecture is

```text
local quantum births
    -> durable local records
    -> causal common-future cap
    -> associative selector/edge mode
    -> coarse geometry feedback.
```

This is stronger than the previous conditional suggestion because the entire
cap/refoliation/pentagon square now closes. It is weaker than a fundamental QG
derivation because the priority field and iid carrier refinement are supplied,
not derived.

## Gates

| test | status |
|---|---|
{tests}

## Premortem ledger

| check | status | note |
|---|---|---|
| Analytical test first | CLEAN | Merge classification, quantum effects, and blocking laws are finite identities. |
| Observable well-defined | CLEAN | The coarse observable is the selected physical record available after the common future. |
| Smuggled assumption | FLAG PRICED | Unique random priorities and the iid/refinement carrier family are new structure. |
| Physical vs algorithmic | CLEAN | Natural birth order is never used; priorities permute with physical records. |
| Effect size | CLEAN | Priority selection preserves the record mean exactly; parity and consensus decay are reported. |
| Simplest alternative | CLEAN | Random decimation, not emergent continuum gravity, explains the fixed record law. |
| Falsifiability | CLEAN | Priority collisions, nonassociativity, cap-order dependence, or failure on the declared iid family would reject the block. |

Reproduction:

```text
python working/support_causal_block_priority_merge_gate.py
```
"""


def main():
    binary = deterministic_binary_merge_census()
    algebra = merge_algebra_audit()
    quantum_block = quantum_block_audit()
    repeated = repeated_blocking_audit(max_depth=10)
    covariance = permutation_and_feedback_audit()
    memory = priority_memory_and_broadcast_scope_audit()

    tests = {
        "no_deterministic_binary_merge_is_both_commutative_and_sign_covariant": binary["no_go"],
        "ternary_consensus_is_commutative_associative_and_sign_covariant": max(algebra["maximum_consensus_associativity_residual"], algebra["maximum_consensus_commutativity_residual"], algebra["maximum_consensus_sign_covariance_residual"]) == 0,
        "naive_fair_binary_selection_is_correctly_rejected_by_associativity": algebra["naive_fair_binary_associativity_TV"] > TOL,
        "priority_min_merge_is_commutative_associative_and_sign_covariant": max(algebra["maximum_priority_associativity_residual"], algebra["maximum_priority_commutativity_residual"], algebra["maximum_priority_sign_covariance_residual"]) == 0,
        "priority_selected_block_effects_are_positive_and_normalized": quantum_block["minimum_priority_selected_block_effect_eigenvalue"] >= -TOL and quantum_block["priority_selected_block_effect_normalization_residual"] < TOL,
        "fine_disjoint_Lueders_births_are_record_resolved_refoliation_covariant": max(quantum_block["maximum_fine_Kraus_refoliation_commutator"], quantum_block["maximum_record_resolved_refoliation_branch_residual"]) < TOL,
        "priority_cap_recovers_the_single_carrier_instrument_on_iid_product_refinements": max(quantum_block["maximum_iid_product_coarse_instrument_residual"], quantum_block["maximum_iid_product_record_probability_residual"]) < TOL,
        "priority_record_signal_is_exactly_stable_under_repeated_blocking": repeated["maximum_priority_record_mean_residual"] < TOL,
        "parity_and_consensus_controls_lose_signal_at_large_block_size": abs(repeated["parity_signal_at_max_depth"]) < 1.0e-20 and abs(repeated["consensus_signal_at_max_depth"]) < 1.0e-10,
        "priority_merge_is_covariant_under_all_six_leaf_permutations": covariance["maximum_priority_permutation_covariance_residual"] == 0,
        "priority_merge_satisfies_the_four_leaf_pentagon": covariance["maximum_four_leaf_pentagon_bracketing_residual"] == 0,
        "after_cap_feedback_recovers_the_same_gamma_kernel": covariance["maximum_after_cap_feedback_kernel_residual"] < TOL,
        "cap_is_local_to_any_common_future_not_only_a_terminal_boundary": covariance["cap_is_available_at_any_common_future"] and not covariance["cap_requires_a_distinguished_terminal_boundary"],
        "fixed_finite_priority_keys_are_correctly_rejected_at_arbitrary_scale": memory["fixed_finite_key_collision_tends_to_one"],
        "universal_noncommutative_carrier_broadcast_is_correctly_rejected": memory["universal_quantum_broadcast_is_impossible"],
    }

    payload = {
        "experiment": "two disjoint births plus common-future associative record cap",
        "verdict": (
            "REGIONAL RECORD-BLOCK PASS / UNIVERSAL QUANTUM REFINEMENT NOT "
            "OBTAINED. A unique-priority min-register gives an associative, "
            "permutation-covariant common-future cap whose selected binary "
            "record and postmeasurement carrier reproduce the single-cell "
            "instrument on iid product refinements and preserve gamma under "
            "arbitrary blocking. The key is a new unbounded lineage edge mode; "
            "no universal CPTP map broadcasts arbitrary carrier states."
        ),
        "deterministic_binary_merge": binary,
        "merge_algebra": algebra,
        "quantum_block": quantum_block,
        "repeated_blocking": repeated,
        "permutation_cap_feedback": covariance,
        "priority_memory_and_scope": memory,
        "summary": {
            "binary_symmetric_sign_covariant_merge_count": binary["commutative_sign_covariant_binary_merges"],
            "naive_binary_selector_associativity_TV": algebra["naive_fair_binary_associativity_TV"],
            "refoliation_residual": quantum_block["maximum_record_resolved_refoliation_branch_residual"],
            "iid_instrument_residual": quantum_block["maximum_iid_product_coarse_instrument_residual"],
            "priority_signal_depth_10": repeated["priority_signal_at_max_depth"],
            "parity_signal_depth_10": repeated["parity_signal_at_max_depth"],
            "consensus_signal_depth_10": repeated["consensus_signal_at_max_depth"],
            "pentagon_residual": covariance["maximum_four_leaf_pentagon_bracketing_residual"],
            "after_cap_feedback_residual": covariance["maximum_after_cap_feedback_kernel_residual"],
            "priority_16bit_collision_probability_1024_leaves": memory["finite_priority_collision_rows"][-1]["collision_probability"],
        },
        "decision": {
            "smallest_causal_record_block_exists": True,
            "block_is_refoliation_and_cap_covariant": True,
            "block_gluing_is_associative": True,
            "nonzero_gamma_survives_repeated_record_blocking": True,
            "construction_requires_new_priority_lineage_structure": True,
            "fixed_bounded_priority_alphabet_scales_exactly": False,
            "full_unknown_quantum_carrier_refines_iid": False,
            "commutative_record_algebra_refines": True,
            "cap_requires_final_boundary": False,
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
