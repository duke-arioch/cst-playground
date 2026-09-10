"""Stationary-lumpability gate for the actual one-edge decorated-CST mark law.

The abstract D41 theorem requires one fixed full-support newborn type state
mu, independent of the parent context.  This gate asks whether the existing
nine charge-conditioned one-edge mark laws P(phi|q) admit such a state after
any fixed coarse-graining of the mark phi.

The primary test is linear and includes every finite stochastic read at once.
If R(a|phi) is a fixed read channel, context independence requires

    P_q R = mu       for every q.

Thus every column of R must lie in the nullspace of the row-difference matrix
D_q = P_q-P_0.  If that nullspace is only span{1}, R is necessarily constant
in phi and erases the mark.  Exhaustive deterministic partition censuses are
included as transparent controls, including the stronger allowance of a
different partition in every charge context.

This is an internal obstruction test.  It does not modify the mark kernel,
install a D41 bridge, or enter the programme passport.
"""

from __future__ import annotations

import json
import math
from pathlib import Path

import numpy as np


HERE = Path(__file__).resolve().parent
TOLERANCE = 1.0e-10


def restricted_growth_strings(n, blocks):
    """Canonical encodings of all set partitions of n items into blocks."""
    if n <= 0 or blocks <= 0:
        return

    def recurse(prefix, maximum):
        if len(prefix) == n:
            if maximum + 1 == blocks:
                yield tuple(prefix)
            return
        largest = min(maximum + 1, blocks - 1)
        for value in range(largest + 1):
            yield from recurse(prefix + [value], max(maximum, value))

    yield from recurse([0], 0)


def pushforward(profile, partition):
    output = np.zeros(max(partition) + 1, dtype=float)
    for probability, block in zip(profile, partition):
        output[block] += probability
    return output


def total_variation(first, second):
    return 0.5 * float(np.sum(np.abs(np.asarray(first) - np.asarray(second))))


def fixed_partition_census(profiles):
    result = {}
    for blocks in range(2, 10):
        tested = 0
        stationary = []
        best_score = math.inf
        best_partition = None
        best_outputs = None
        for partition in restricted_growth_strings(9, blocks):
            tested += 1
            outputs = [pushforward(profile, partition) for profile in profiles]
            score = max(
                total_variation(outputs[left], outputs[right])
                for left in range(len(outputs))
                for right in range(left)
            )
            if score < best_score:
                best_score = score
                best_partition = partition
                best_outputs = outputs
            if score <= TOLERANCE:
                stationary.append(partition)
        result[str(blocks)] = {
            "partitions_tested": tested,
            "stationary_partitions": len(stationary),
            "minimum_worst_context_TV": best_score,
            "best_partition": list(best_partition),
            "best_output_q0": best_outputs[0].tolist(),
            "best_output_q1": best_outputs[1].tolist(),
        }
    return result


def unique_sorted_laws(profile, blocks):
    """All output laws up to relabeling, for context-specific partitions."""
    laws = {}
    for partition in restricted_growth_strings(9, blocks):
        output = tuple(sorted(float(value) for value in pushforward(profile, partition)))
        key = tuple(round(value, 14) for value in output)
        laws.setdefault(key, output)
    return laws


def moving_partition_control(profiles):
    """Allow a separate deterministic partition and output relabeling per q."""
    result = {}
    for blocks in range(2, 10):
        law_sets = [unique_sorted_laws(profile, blocks) for profile in profiles]
        common_keys = set(law_sets[0])
        for laws in law_sets[1:]:
            common_keys &= set(laws)

        # The eight nonzero contexts have the same probability multiset.  The
        # q=0 versus q=1 separation is therefore the sharp pairwise obstruction.
        closest = (math.inf, None, None)
        for first in law_sets[0].values():
            for second in law_sets[1].values():
                distance = total_variation(first, second)
                if distance < closest[0]:
                    closest = (distance, first, second)
        result[str(blocks)] = {
            "unique_laws_by_context": [len(laws) for laws in law_sets],
            "common_stationary_laws": len(common_keys),
            "minimum_q0_q1_TV_allowing_separate_partitions": closest[0],
            "closest_q0_law": list(closest[1]),
            "closest_q1_law": list(closest[2]),
        }
    return result


def linear_stochastic_read_test(profiles):
    profiles = np.asarray(profiles, dtype=float)
    differences = profiles[1:] - profiles[0]
    singular_values = np.linalg.svd(differences, compute_uv=False)
    rank = int(np.linalg.matrix_rank(differences, tol=TOLERANCE))
    nullity = differences.shape[1] - rank
    constant = np.ones(differences.shape[1], dtype=float)
    constant_residual = float(np.max(np.abs(differences @ constant)))
    return {
        "difference_matrix_shape": list(differences.shape),
        "rank": rank,
        "nullity": nullity,
        "singular_values": singular_values.tolist(),
        "smallest_nonzero_singular_value": float(singular_values[rank - 1]),
        "constant_vector_residual": constant_residual,
        "nullspace_is_constants_only": (
            rank == differences.shape[1] - 1
            and constant_residual <= TOLERANCE
        ),
        "consequence": (
            "For every fixed finite stochastic read R with P_q R independent "
            "of q, each output column is constant in phi. Hence R(a|phi)=mu(a) "
            "and the read erases all mark information."
        ),
    }


def analytical_shape_control(profiles):
    profiles = np.asarray(profiles, dtype=float)
    q0 = profiles[0]
    nonzero = profiles[1:]
    q0_large_index = int(np.argmax(q0))
    nonzero_large_indices = [
        np.flatnonzero(
            row > np.partition(row, -2)[-3]
        ).tolist()
        for row in nonzero
    ]
    sorted_nonzero = np.sort(nonzero, axis=1)
    return {
        "q0_has_one_large_and_eight_equal_small_probabilities": bool(
            len(set(np.round(np.delete(q0, q0_large_index), 12))) == 1
        ),
        "nonzero_contexts_share_one_probability_multiset": bool(
            np.max(np.abs(sorted_nonzero - sorted_nonzero[0])) <= TOLERANCE
        ),
        "nonzero_context_special_mark_indices": nonzero_large_indices,
        "q0_peak_probability": float(np.max(q0)),
        "q0_small_probability": float(np.min(q0)),
        "nonzero_zero_mark_probability": float(nonzero[0, 0]),
        "nonzero_special_probability": float(np.max(nonzero[0, 1:])),
        "nonzero_ordinary_probability": float(np.min(nonzero[0, 1:])),
    }


def premortem():
    return [
        ["1. Analytical test first", "CLEAN", "Rank/nullspace decides every fixed stochastic read before the partition census."],
        ["2. Observable well-defined", "CLEAN", "The observable is the complete normalized conditional mark law P(phi|q), not a selected moment or gauge-dependent amplitude."],
        ["3. Smuggled assumptions", "CLEAN", "A fixed read is exactly the stationary-alphabet hypothesis; charge-dependent partitions are reported separately as a stronger control, not accepted physics."],
        ["4. Physical vs artifact", "CLEAN", "The source kernel and all finite partitions are evaluated deterministically; no sampler or optimization is used."],
        ["5. Effect size", "CLEAN", "The smallest moving-partition gap and smallest nonzero singular value are reported against a 1e-10 tolerance."],
        ["6. Simplest alternative", "CLEAN", "The trivial constant stochastic channel is isolated explicitly: it achieves stationarity only by erasing the mark."],
        ["7. Falsifiability", "CLEAN", "A nonconstant null vector or any common nontrivial partition law would falsify the obstruction."],
    ]


def write_report(result):
    linear = result["linear_stochastic_read_test"]
    fixed = result["fixed_partition_census"]
    moving = result["moving_partition_control"]
    lines = [
        "# Actual-chain stationary lumpability gate",
        "",
        "## Verdict",
        "",
        result["verdict"],
        "",
        "This gate changes no law and adds no type. It asks only whether the",
        "existing one-edge decorated-CST mark kernel can supply the fixed",
        "context-independent newborn state required by D41.",
        "",
        "## All stochastic reads at once",
        "",
        "Let `P` be the `9 x 9` matrix `P(phi|q)` and let `R(a|phi)` be",
        "any fixed finite stochastic read. A stationary output state requires",
        "",
        "```text",
        "P_q R = mu   for all q.",
        "```",
        "",
        "The eight row differences have rank",
        f"`{linear['rank']}` and nullity `{linear['nullity']}`. Their smallest",
        "nonzero singular value is",
        f"`{linear['smallest_nonzero_singular_value']:.6f}`, while the constant",
        f"vector residual is `{linear['constant_vector_residual']:.3e}`.",
        "Therefore every column of `R` is constant in `phi`: the only fixed",
        "stationary stochastic reads discard the mark completely and prepare",
        "an externally chosen output distribution `mu`.",
        "",
        "## Fixed deterministic partitions",
        "",
        "Every set partition of the nine marks was tested. `min TV` is the",
        "smallest possible worst-context distance for one global partition.",
        "",
        "| output types | partitions | exact stationary | min TV |",
        "|---:|---:|---:|---:|",
    ]
    for blocks, row in fixed.items():
        lines.append(
            f"| {blocks} | {row['partitions_tested']} | "
            f"{row['stationary_partitions']} | {row['minimum_worst_context_TV']:.6f} |"
        )
    lines.extend(
        [
            "",
            "## Moving-partition control",
            "",
            "As an intentionally overpermissive control, every charge context",
            "may choose a different deterministic partition and may relabel its",
            "outputs. Even then, no common nontrivial output law exists.",
            "",
            "| output types | common laws | closest q0/q1 TV |",
            "|---:|---:|---:|",
        ]
    )
    for blocks, row in moving.items():
        lines.append(
            f"| {blocks} | {row['common_stationary_laws']} | "
            f"{row['minimum_q0_q1_TV_allowing_separate_partitions']:.6f} |"
        )
    lines.extend(
        [
            "",
            "The closest case is binary and still has TV",
            f"`{moving['2']['minimum_q0_q1_TV_allowing_separate_partitions']:.6f}`,",
            "more than seven orders of magnitude above the audit tolerance.",
            "",
            "## Programme consequence",
            "",
            "The nine-state birth flux from the previous bridge classification",
            "cannot acquire D41's fixed iid state through any fixed informative",
            "postprocessing of the actual one-edge mark. This one-edge obstruction",
            "is sufficient to block an all-context stationary type law.",
            "",
            "The remaining logical choices are now explicit and none is adopted:",
            "",
            "1. retain D41's type state as independent cosmological input;",
            "2. change the decorated mark kernel; or",
            "3. replace fixed-alphabet D41 by a context/archive-dependent",
            "   backreaction theorem and rederive normalization, Bell causality",
            "   and DGC from the joint transition law.",
            "",
            "The third option is the only route that uses the existing conserved",
            "kernel without erasing its information, but it is new theorem work,",
            "not an automatic continuation of D41.",
            "",
            "## Premortem",
            "",
            "| check | status | note |",
            "|---|---|---|",
        ]
    )
    for check, status, note in result["premortem"]:
        lines.append(f"| {check} | `{status}` | {note} |")
    lines.extend(
        [
            "",
            "## Reproduction",
            "",
            "```text",
            "python working/support_chain_mark_stationary_lumpability_gate.py",
            "```",
        ]
    )
    (HERE / "support_chain_mark_stationary_lumpability_gate_result.md").write_text(
        "\n".join(lines) + "\n", encoding="utf-8"
    )


def main():
    source = json.loads(
        (HERE / "chain_cp_archive_bridge_gate.json").read_text(encoding="utf-8")
    )
    profiles = np.asarray(
        source["mark_law"]["chain_growth_probability_profiles"], dtype=float
    )
    if profiles.shape != (9, 9):
        raise AssertionError(profiles.shape)
    normalization_residual = float(np.max(np.abs(np.sum(profiles, axis=1) - 1)))
    if normalization_residual > TOLERANCE:
        raise AssertionError(normalization_residual)

    linear = linear_stochastic_read_test(profiles)
    fixed = fixed_partition_census(profiles)
    moving = moving_partition_control(profiles)
    shape = analytical_shape_control(profiles)
    checks = {
        "source_profiles_normalize": normalization_residual <= TOLERANCE,
        "source_has_nine_context_classes": (
            source["mark_law"]["chain_profile_class_count"] == 9
        ),
        "fixed_stochastic_stationarity_implies_mark_erasure": linear[
            "nullspace_is_constants_only"
        ],
        "no_nontrivial_fixed_deterministic_partition": all(
            row["stationary_partitions"] == 0 for row in fixed.values()
        ),
        "no_common_law_even_with_context_specific_deterministic_partitions": all(
            row["common_stationary_laws"] == 0 for row in moving.values()
        ),
        "moving_partition_gap_clears_tolerance": min(
            row["minimum_q0_q1_TV_allowing_separate_partitions"]
            for row in moving.values()
        ) > 1000 * TOLERANCE,
        "profile_shape_control_passes": (
            shape["q0_has_one_large_and_eight_equal_small_probabilities"]
            and shape["nonzero_contexts_share_one_probability_multiset"]
        ),
    }
    if not all(checks.values()):
        raise AssertionError(checks)

    result = {
        "experiment": "stationary lumpability of actual one-edge decorated-CST mark law",
        "status": "internal obstruction gate outside programme passport",
        "configuration": {"tolerance": TOLERANCE},
        "source": "chain_cp_archive_bridge_gate.json",
        "source_normalization_residual": normalization_residual,
        "profile_shape_control": shape,
        "linear_stochastic_read_test": linear,
        "fixed_partition_census": fixed,
        "moving_partition_control": moving,
        "checks": checks,
        "premortem": premortem(),
        "verdict": (
            "STATIONARY INFORMATIVE LUMPABILITY FAILS. THE NINE ACTUAL CHAIN "
            "MARK LAWS HAVE ROW-DIFFERENCE RANK EIGHT, SO EVERY FIXED STOCHASTIC "
            "READ WITH A CONTEXT-INDEPENDENT OUTPUT LAW IS CONSTANT IN THE MARK "
            "AND ERASES IT. NO NONTRIVIAL DETERMINISTIC PARTITION WORKS, EVEN "
            "WHEN A DIFFERENT PARTITION AND OUTPUT RELABELING ARE ALLOWED IN "
            "EVERY CHARGE CONTEXT."
        ),
    }
    (HERE / "support_chain_mark_stationary_lumpability_gate.json").write_text(
        json.dumps(result, indent=2), encoding="utf-8"
    )
    write_report(result)
    print("=== actual-chain stationary lumpability gate ===")
    print(result["verdict"])
    print(json.dumps(checks, indent=2))
    print(
        "rank/nullity:", linear["rank"], linear["nullity"],
        "closest moving binary TV:",
        moving["2"]["minimum_q0_q1_TV_allowing_separate_partitions"],
    )


if __name__ == "__main__":
    main()
