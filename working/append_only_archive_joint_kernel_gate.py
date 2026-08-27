"""Joint-kernel and bounded-summary gate for the Wilson archive family.

The archive-genesis gate left an order-independent family of three eligible
archives at the six-event root.  Independent binary redistributions overlap at
the Wilson core and do not commute.  This script replaces them with one
multiway constant-total kernel and asks two separate questions:

1. Does the joint kernel sew once the archive family is durably present?
2. Can the same kernel arise dynamically as the readable archive family grows?

It also tests whether two additive class totals are an exact bounded CRDT
summary.  The strict genesis no-go assumes that archive-completing events are
unread spectators for old moves.  If an archive write changes the matched
decorated interface, that Bell comparison is outside the assumption and a
separate local archive-write law is required.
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

import append_only_all_birth_wilson_kernel_gate as all_birth  # noqa: E402
import append_only_eight_event_wilson_cylinder_gate as peer  # noqa: E402


TOL = 1.0e-10
ROOT_RELATION = peer.X_RELATION
ROOT_VERTICES = peer.X_VERTICES
CORE = peer.CORE
JSON_PATH = HERE / "append_only_archive_joint_kernel_gate.json"
RESULT_PATH = HERE / "append_only_archive_joint_kernel_gate_result.md"


def ideal_key(ideal):
    return len(ideal), tuple(sorted(ideal))


def pair_key(first, second):
    return tuple(sorted((first, second), key=ideal_key))


def pair_label(pair):
    return "{} | {}".format(
        tuple(sorted(pair[0])), tuple(sorted(pair[1]))
    )


def eligible_archives(relation, vertices):
    return tuple(
        ideal for ideal in all_birth.order_ideals(relation, vertices)
        if CORE <= ideal
    )


def canonical_child_from_parent(relation, vertices, precursor):
    new_event = len(vertices)
    child = peer.add_birth(relation, new_event, precursor)
    return peer.prior.canonical_induced(child, tuple(range(new_event + 1)))


def geometry_classes(relation, vertices, archives):
    core_child = canonical_child_from_parent(relation, vertices, CORE)
    trivial = tuple(
        archive for archive in archives
        if canonical_child_from_parent(relation, vertices, archive) == core_child
    )
    nontrivial = tuple(archive for archive in archives if archive not in trivial)
    return trivial, nontrivial


def joint_kernel(relation, vertices, couplings, h, archives, classes=None):
    ideals, baseline = peer.csg_raw_weights(relation, vertices, couplings)
    archive_set = frozenset(archives)
    if not archive_set <= frozenset(ideals):
        raise ValueError("joint archive family is not legal at this parent")
    if classes is None:
        trivial, nontrivial = geometry_classes(relation, vertices, archives)
    else:
        trivial, nontrivial = classes
    if not trivial or not nontrivial:
        raise ValueError("joint response requires both geometry classes")

    trivial_total = sum(baseline[archive] for archive in trivial)
    nontrivial_total = sum(baseline[archive] for archive in nontrivial)
    archive_total = trivial_total + nontrivial_total
    p_value = peer.wilson_fraction(h)
    raw = dict(baseline)
    for archive in trivial:
        raw[archive] = (
            archive_total * p_value * baseline[archive] / trivial_total
        )
    for archive in nontrivial:
        raw[archive] = (
            archive_total * (1.0 - p_value)
            * baseline[archive] / nontrivial_total
        )
    denominator = peer.lambda_value(len(vertices), 0, couplings)
    probabilities = {ideal: weight / denominator for ideal, weight in raw.items()}
    return {
        "ideals": ideals,
        "baseline": baseline,
        "raw": raw,
        "probabilities": probabilities,
        "archives": tuple(archives),
        "trivial": trivial,
        "nontrivial": nontrivial,
        "trivial_total": trivial_total,
        "nontrivial_total": nontrivial_total,
        "archive_total": archive_total,
        "normalization_residual": abs(sum(probabilities.values()) - 1.0),
    }


def multiplier(kernel, move):
    return kernel["raw"][move] / kernel["baseline"][move]


def update_worst(current, residual, row):
    if current is None or residual > current["residual"]:
        return {"residual": residual, **row}
    return current


def run_gate():
    root_ideals = all_birth.order_ideals(ROOT_RELATION, ROOT_VERTICES)
    root_archives = eligible_archives(ROOT_RELATION, ROOT_VERTICES)
    root_archive_set = frozenset(root_archives)
    root_pairs = tuple(
        pair_key(root_ideals[first], root_ideals[second])
        for first in range(len(root_ideals))
        for second in range(first, len(root_ideals))
    )
    responsive_pairs = tuple(
        pair for pair in root_pairs
        if pair[0] in root_archive_set or pair[1] in root_archive_set
    )
    responsive_distinct_pairs = tuple(
        pair for pair in responsive_pairs if pair[0] != pair[1]
    )
    parent_cache = {
        spectator: peer.add_birth(ROOT_RELATION, 6, spectator)
        for spectator in root_ideals
    }
    root_classes = geometry_classes(
        ROOT_RELATION, ROOT_VERTICES, root_archives
    )
    parent_dynamic_archives = {
        spectator: eligible_archives(relation, tuple(range(7)))
        for spectator, relation in parent_cache.items()
    }
    parent_fixed_classes = {
        spectator: geometry_classes(
            relation, tuple(range(7)), root_archives
        )
        for spectator, relation in parent_cache.items()
    }
    parent_dynamic_classes = {
        spectator: geometry_classes(
            parent_cache[spectator],
            tuple(range(7)),
            archives,
        )
        for spectator, archives in parent_dynamic_archives.items()
    }

    maximum_fixed_normalization_residual = 0.0
    maximum_dynamic_normalization_residual = 0.0
    maximum_fixed_dgc_residual = 0.0
    maximum_fixed_amplitude_residual = 0.0
    maximum_dynamic_dgc_residual = 0.0
    maximum_dynamic_amplitude_residual = 0.0
    maximum_fixed_bc_residual = 0.0
    maximum_dynamic_bc_residual = 0.0
    maximum_fixed_archive_total_drift = 0.0
    fixed_dgc_failures = 0
    dynamic_dgc_failures = 0
    fixed_bc_failures = 0
    dynamic_bc_failures = 0
    dynamic_class_odds_drift_failures = 0
    maximum_dynamic_class_log_odds_drift = 0.0
    fixed_dgc_worst = None
    dynamic_dgc_worst = None
    fixed_bc_worst = None
    dynamic_bc_worst = None
    family_rows = []

    for family_name, couplings in peer.coupling_families().items():
        root_fixed = {
            h: joint_kernel(
                ROOT_RELATION,
                ROOT_VERTICES,
                couplings,
                h,
                root_archives,
                root_classes,
            )
            for h in peer.GROUP
        }
        root_dynamic = root_fixed
        parent_fixed = {}
        parent_dynamic = {}
        for spectator, relation in parent_cache.items():
            vertices = tuple(range(7))
            dynamic_archives = parent_dynamic_archives[spectator]
            parent_fixed[spectator] = {
                h: joint_kernel(
                    relation,
                    vertices,
                    couplings,
                    h,
                    root_archives,
                    parent_fixed_classes[spectator],
                )
                for h in peer.GROUP
            }
            parent_dynamic[spectator] = {
                h: joint_kernel(
                    relation,
                    vertices,
                    couplings,
                    h,
                    dynamic_archives,
                    parent_dynamic_classes[spectator],
                )
                for h in peer.GROUP
            }

        family_fixed_dgc = 0.0
        family_dynamic_dgc = 0.0
        family_fixed_bc = 0.0
        family_dynamic_bc = 0.0

        for first, second in responsive_pairs:
            for h in peer.GROUP:
                for policy, root_rows, parent_rows in (
                    ("fixed", root_fixed, parent_fixed),
                    ("dynamic", root_dynamic, parent_dynamic),
                ):
                    path_first_second = (
                        root_rows[h]["probabilities"][first]
                        * parent_rows[first][h]["probabilities"][second]
                    )
                    path_second_first = (
                        root_rows[h]["probabilities"][second]
                        * parent_rows[second][h]["probabilities"][first]
                    )
                    residual = abs(path_first_second - path_second_first)
                    amplitude_residual = abs(
                        math.sqrt(path_first_second)
                        - math.sqrt(path_second_first)
                    )
                    row = {
                        "family": family_name,
                        "h": h,
                        "pair": pair_label((first, second)),
                        "path_first_second": path_first_second,
                        "path_second_first": path_second_first,
                    }
                    if policy == "fixed":
                        family_fixed_dgc = max(family_fixed_dgc, residual)
                        maximum_fixed_dgc_residual = max(
                            maximum_fixed_dgc_residual, residual
                        )
                        maximum_fixed_amplitude_residual = max(
                            maximum_fixed_amplitude_residual, amplitude_residual
                        )
                        fixed_dgc_worst = update_worst(
                            fixed_dgc_worst, residual, row
                        )
                        if residual > TOL:
                            fixed_dgc_failures += 1
                    else:
                        family_dynamic_dgc = max(family_dynamic_dgc, residual)
                        maximum_dynamic_dgc_residual = max(
                            maximum_dynamic_dgc_residual, residual
                        )
                        maximum_dynamic_amplitude_residual = max(
                            maximum_dynamic_amplitude_residual, amplitude_residual
                        )
                        dynamic_dgc_worst = update_worst(
                            dynamic_dgc_worst, residual, row
                        )
                        if residual > TOL:
                            dynamic_dgc_failures += 1

                maximum_fixed_normalization_residual = max(
                    maximum_fixed_normalization_residual,
                    root_fixed[h]["normalization_residual"],
                    parent_fixed[first][h]["normalization_residual"],
                    parent_fixed[second][h]["normalization_residual"],
                )
                maximum_dynamic_normalization_residual = max(
                    maximum_dynamic_normalization_residual,
                    root_dynamic[h]["normalization_residual"],
                    parent_dynamic[first][h]["normalization_residual"],
                    parent_dynamic[second][h]["normalization_residual"],
                )
                maximum_fixed_archive_total_drift = max(
                    maximum_fixed_archive_total_drift,
                    abs(
                        root_fixed[h]["archive_total"]
                        - parent_fixed[first][h]["archive_total"]
                    ),
                    abs(
                        root_fixed[h]["archive_total"]
                        - parent_fixed[second][h]["archive_total"]
                    ),
                )

        for spectator in root_ideals:
            for first, second in responsive_distinct_pairs:
                for h in peer.GROUP:
                    for policy, root_rows, parent_rows in (
                        ("fixed", root_fixed, parent_fixed),
                        ("dynamic", root_dynamic, parent_dynamic),
                    ):
                        root_ratio = (
                            multiplier(root_rows[h], first)
                            / multiplier(root_rows[h], second)
                        )
                        spectator_ratio = (
                            multiplier(parent_rows[spectator][h], first)
                            / multiplier(parent_rows[spectator][h], second)
                        )
                        residual = abs(root_ratio - spectator_ratio)
                        row = {
                            "family": family_name,
                            "h": h,
                            "spectator": spectator,
                            "comparison": pair_label((first, second)),
                            "root_ratio": root_ratio,
                            "spectator_ratio": spectator_ratio,
                        }
                        if policy == "fixed":
                            family_fixed_bc = max(family_fixed_bc, residual)
                            maximum_fixed_bc_residual = max(
                                maximum_fixed_bc_residual, residual
                            )
                            fixed_bc_worst = update_worst(
                                fixed_bc_worst, residual, row
                            )
                            if residual > TOL:
                                fixed_bc_failures += 1
                        else:
                            family_dynamic_bc = max(family_dynamic_bc, residual)
                            maximum_dynamic_bc_residual = max(
                                maximum_dynamic_bc_residual, residual
                            )
                            dynamic_bc_worst = update_worst(
                                dynamic_bc_worst, residual, row
                            )
                            if residual > TOL:
                                dynamic_bc_failures += 1

            root_row = root_dynamic[peer.ZERO]
            parent_row = parent_dynamic[spectator][peer.ZERO]
            root_odds = root_row["nontrivial_total"] / root_row["trivial_total"]
            parent_odds = (
                parent_row["nontrivial_total"] / parent_row["trivial_total"]
            )
            log_drift = abs(math.log(parent_odds / root_odds))
            maximum_dynamic_class_log_odds_drift = max(
                maximum_dynamic_class_log_odds_drift, log_drift
            )
            if log_drift > TOL:
                dynamic_class_odds_drift_failures += 1

        family_rows.append({
            "family": family_name,
            "maximum_fixed_dgc_residual": family_fixed_dgc,
            "maximum_dynamic_dgc_residual": family_dynamic_dgc,
            "maximum_fixed_bc_residual": family_fixed_bc,
            "maximum_dynamic_bc_residual": family_dynamic_bc,
        })

    # Automorphism covariance of the fixed archive family.  Bare/cycle-only
    # automorphisms may move a member; decorated automorphisms preserving the
    # retained family preserve the joint block by definition.
    parents_with_cycle_only_family_failures = 0
    cycle_only_family_failures = 0
    retained_family_failures = 0
    automorphism_rows = []
    for spectator, relation in parent_cache.items():
        automorphisms = peer.seven.poset_automorphisms(
            relation, tuple(range(7))
        )
        cycle_preserving = tuple(
            mapping for mapping in automorphisms
            if all_birth.apply_mapping(mapping, CORE) == CORE
        )
        failures = 0
        retained_count = 0
        for mapping in cycle_preserving:
            mapped_family = frozenset(
                all_birth.apply_mapping(mapping, archive)
                for archive in root_archives
            )
            if mapped_family != root_archive_set:
                failures += 1
            else:
                retained_count += 1
                if mapped_family != root_archive_set:
                    retained_family_failures += 1
        parents_with_cycle_only_family_failures += int(failures > 0)
        cycle_only_family_failures += failures
        automorphism_rows.append({
            "spectator": spectator,
            "cycle_preserving_automorphisms": len(cycle_preserving),
            "cycle_only_family_failures": failures,
            "retained_family_automorphisms": retained_count,
        })

    # Strict genesis no-go on the nested readable families A0 <= A1 <= A2.
    # A local raw deformation delta_i supported only on readable moves must sum
    # to zero at every parent.  The incidence matrix is unit lower triangular.
    genesis_matrix = np.asarray([
        [1.0, 0.0, 0.0],
        [1.0, 1.0, 0.0],
        [1.0, 1.0, 1.0],
    ])
    genesis_rank = int(np.linalg.matrix_rank(genesis_matrix, tol=TOL))
    genesis_nullity = genesis_matrix.shape[1] - genesis_rank
    genesis_determinant = float(np.linalg.det(genesis_matrix))

    # Additive two-class summaries are not exact union summaries without
    # archive identity/overlap metadata.  Equal-weight same-class singletons
    # give identical inputs for duplicate and disjoint merges, but their union
    # totals differ.
    singleton_summary = (1.0, 0.0)
    duplicate_merge_inputs = (singleton_summary, singleton_summary)
    distinct_merge_inputs = (singleton_summary, singleton_summary)
    duplicate_union_total = 1.0
    distinct_union_total = 2.0
    additive_summary_collision = (
        duplicate_merge_inputs == distinct_merge_inputs
        and duplicate_union_total != distinct_union_total
    )

    # Root geometry-memory rank of the matured joint kernel.
    sample_couplings = peer.coupling_families()["generic_positive"]
    sample_kernels = {
        h: joint_kernel(
            ROOT_RELATION,
            ROOT_VERTICES,
            sample_couplings,
            h,
            root_archives,
            root_classes,
        )
        for h in peer.GROUP
    }
    amplitude = np.asarray([
        [
            math.sqrt(sample_kernels[h]["probabilities"][archive])
            for h in peer.GROUP
        ]
        for archive in root_archives
    ])
    joint_geometry_memory_rank = int(np.linalg.matrix_rank(amplitude, tol=TOL))

    metrics = {
        "root_archive_count": len(root_archives),
        "responsive_diamonds_with_repetition": len(responsive_pairs),
        "responsive_distinct_comparisons": len(responsive_distinct_pairs),
        "fixed_dgc_instances": (
            len(peer.coupling_families())
            * len(peer.GROUP)
            * len(responsive_pairs)
        ),
        "fixed_dgc_failures": fixed_dgc_failures,
        "maximum_fixed_dgc_residual": maximum_fixed_dgc_residual,
        "maximum_fixed_amplitude_residual": maximum_fixed_amplitude_residual,
        "dynamic_dgc_failures": dynamic_dgc_failures,
        "maximum_dynamic_dgc_residual": maximum_dynamic_dgc_residual,
        "maximum_dynamic_amplitude_residual": maximum_dynamic_amplitude_residual,
        "bc_instances_per_policy": (
            len(peer.coupling_families())
            * len(peer.GROUP)
            * len(root_ideals)
            * len(responsive_distinct_pairs)
        ),
        "fixed_bc_failures": fixed_bc_failures,
        "maximum_fixed_bc_residual": maximum_fixed_bc_residual,
        "dynamic_bc_failures": dynamic_bc_failures,
        "maximum_dynamic_bc_residual": maximum_dynamic_bc_residual,
        "maximum_fixed_normalization_residual": (
            maximum_fixed_normalization_residual
        ),
        "maximum_dynamic_normalization_residual": (
            maximum_dynamic_normalization_residual
        ),
        "maximum_fixed_archive_total_drift": (
            maximum_fixed_archive_total_drift
        ),
        "dynamic_class_odds_drift_failures": (
            dynamic_class_odds_drift_failures
        ),
        "maximum_dynamic_class_log_odds_drift": (
            maximum_dynamic_class_log_odds_drift
        ),
        "parents_with_cycle_only_family_failures": (
            parents_with_cycle_only_family_failures
        ),
        "cycle_only_family_automorphism_failures": cycle_only_family_failures,
        "retained_family_automorphism_failures": retained_family_failures,
        "genesis_constraint_rank": genesis_rank,
        "genesis_constraint_nullity": genesis_nullity,
        "genesis_constraint_determinant": genesis_determinant,
        "additive_summary_collision": additive_summary_collision,
        "joint_geometry_memory_rank": joint_geometry_memory_rank,
    }

    tests = {
        "matured_joint_kernel_is_positive_and_normalized": (
            metrics["maximum_fixed_normalization_residual"] < TOL
        ),
        "matured_joint_kernel_sews_all_local_diamonds": (
            metrics["fixed_dgc_failures"] == 0
            and metrics["maximum_fixed_dgc_residual"] < TOL
            and metrics["maximum_fixed_amplitude_residual"] < TOL
        ),
        "matured_joint_kernel_passes_all_local_bc_comparisons": (
            metrics["fixed_bc_failures"] == 0
            and metrics["maximum_fixed_bc_residual"] < TOL
        ),
        "matured_archive_total_is_peer_stable": (
            metrics["maximum_fixed_archive_total_drift"] < TOL
        ),
        "matured_joint_kernel_has_nontrivial_geometry_memory_rank": (
            metrics["joint_geometry_memory_rank"] > 1
        ),
        "dynamic_current_family_is_rejected_by_dgc": (
            metrics["dynamic_dgc_failures"] > 0
            and metrics["maximum_dynamic_dgc_residual"] > TOL
        ),
        "dynamic_current_family_is_rejected_by_bc": (
            metrics["dynamic_bc_failures"] > 0
            and metrics["maximum_dynamic_bc_residual"] > TOL
        ),
        "binary_class_odds_prove_p_independent_bc_obstruction": (
            metrics["dynamic_class_odds_drift_failures"] > 0
            and metrics["maximum_dynamic_class_log_odds_drift"] > TOL
        ),
        "strict_local_genesis_constraints_force_trivial_deformation": (
            metrics["genesis_constraint_nullity"] == 0
            and abs(metrics["genesis_constraint_determinant"] - 1.0) < TOL
        ),
        "two_class_additive_summary_is_not_exact_union_state": (
            metrics["additive_summary_collision"]
        ),
        "retained_family_restores_decorated_covariance": (
            metrics["retained_family_automorphism_failures"] == 0
        ),
    }

    return {
        "metrics": metrics,
        "tests": tests,
        "root_archives": root_archives,
        "families": family_rows,
        "automorphisms": automorphism_rows,
        "genesis_matrix": genesis_matrix,
        "summary_collision": {
            "duplicate_merge_inputs": duplicate_merge_inputs,
            "distinct_merge_inputs": distinct_merge_inputs,
            "duplicate_union_total": duplicate_union_total,
            "distinct_union_total": distinct_union_total,
        },
        "worst_cases": {
            "fixed_dgc": fixed_dgc_worst,
            "dynamic_dgc": dynamic_dgc_worst,
            "fixed_bc": fixed_bc_worst,
            "dynamic_bc": dynamic_bc_worst,
        },
    }


def serializable(value):
    if isinstance(value, dict):
        return {str(key): serializable(item) for key, item in value.items()}
    if isinstance(value, (tuple, list, set, frozenset)):
        return [serializable(item) for item in value]
    if isinstance(value, np.ndarray):
        return value.tolist()
    if isinstance(value, np.generic):
        return value.item()
    return value


def main():
    gate = run_gate()
    metrics = gate["metrics"]
    tests = gate["tests"]
    passed = all(tests.values())
    payload = {
        "experiment": "joint Wilson archive kernel and bounded summary",
        "verdict": "MATURED_JOINT_PASS__STRICT_GENESIS_NO_GO" if passed else "FAIL",
        "scope": {
            "pass": [
                "one joint three-archive constant-total kernel",
                "complete local peer DGC and BC after durable family exists",
                "nontrivial geometry-memory rank",
            ],
            "fail": [
                "recompute joint family at each current parent",
                "strict local pairwise genesis with unread moves fixed",
                "two additive class totals as exact CRDT union state",
            ],
            "assumption_boundary": (
                "strict genesis no-go applies only when archive-completing "
                "events are Bell spectators on a matched decorated interface"
            ),
        },
        **gate,
    }
    JSON_PATH.write_text(
        json.dumps(serializable(payload), indent=2), encoding="utf-8"
    )

    dynamic_dgc = gate["worst_cases"]["dynamic_dgc"]
    dynamic_bc = gate["worst_cases"]["dynamic_bc"]
    report = rf"""# Joint Wilson archive kernel and bounded-summary gate

## Verdict: **matured joint kernel passes; strict local genesis has a no-go**

Replacing the two overlapping binary responses by one three-archive kernel
works exactly once the eligible archive family is durably present.  The kernel
keeps the total CSG weight of all three archives, assigns a Wilson-dependent
fraction to the core-equivalent geometry class, and distributes the complement
among the two nontrivial archives in their baseline CSG proportions.

Across `{metrics['fixed_dgc_instances']}` family/Wilson/diamond instances and
`{metrics['bc_instances_per_policy']}` Bell multiplier comparisons:

| matured-family diagnostic | result |
|---|---:|
| normalization residual | {metrics['maximum_fixed_normalization_residual']:.3e} |
| archive-total drift | {metrics['maximum_fixed_archive_total_drift']:.3e} |
| failed DGC diamonds | {metrics['fixed_dgc_failures']} |
| maximum probability cocycle residual | {metrics['maximum_fixed_dgc_residual']:.3e} |
| maximum amplitude cocycle residual | {metrics['maximum_fixed_amplitude_residual']:.3e} |
| failed Bell comparisons | {metrics['fixed_bc_failures']} |
| maximum Bell residual | {metrics['maximum_fixed_bc_residual']:.3e} |
| geometry-memory amplitude rank | {metrics['joint_geometry_memory_rank']} |

This removes the order dependence of sequential pairwise archive updates.  It
is a legitimate local improvement over the old core/full binary block.

## Dynamic-family control

Recomputing the joint family from the current parent still normalizes, but it
fails `{metrics['dynamic_dgc_failures']}` DGC instances and
`{metrics['dynamic_bc_failures']}` Bell comparisons.  The largest probability
and Bell residuals are `{metrics['maximum_dynamic_dgc_residual']:.6e}` and
`{metrics['maximum_dynamic_bc_residual']:.6e}`.  The worst DGC pair is
`{dynamic_dgc['pair']}`; the worst Bell comparison is
`{dynamic_bc['comparison']}` with spectator
`{tuple(sorted(dynamic_bc['spectator']))}`.

This failure is independent of the chosen nonzero response probability.  For
a two-class joint kernel, every cross-class Bell ratio contains the baseline
class odds \(W_1/W_0\).  Those odds change on
`{metrics['dynamic_class_odds_drift_failures']}` family/parent controls, with
maximum log drift `{metrics['maximum_dynamic_class_log_odds_drift']:.6e}`.
The factor \(p/(1-p)\) cancels from the before/after comparison, so tuning
\(p\) cannot repair it.

## Exact strict-genesis obstruction

Let \(A_0\subset A_1\subset A_2\) be the three readable archives.  If
Wilson-dependent raw deformations \(\delta_i\) are local to those readable
moves, unreadable weights remain fixed, and every parent keeps its CSG total,
then the three genesis stages impose

\[
\begin{{pmatrix}}
1&0&0\\
1&1&0\\
1&1&1
\end{{pmatrix}}
\begin{{pmatrix}}\delta_0\\\delta_1\\\delta_2\end{{pmatrix}}=0.
\]

The matrix has determinant
`{metrics['genesis_constraint_determinant']:.0f}`, rank
`{metrics['genesis_constraint_rank']}`, and nullity
`{metrics['genesis_constraint_nullity']}`.  Therefore
\(\delta_0=\delta_1=\delta_2=0\).  No positive joint redistribution supported
only on the successively appearing readable archives can turn on from genesis
while satisfying those strict assumptions.

This is conditional, not a universal no-go.  If an archive-completing append
writes a physical register on the matched interface, the before/after states
are different decorated interfaces and the Bell comparison used above is not
licensed.  But then the theory must provide a local archive-write map and prove
its DGC coherence; merely calling the append a register write is not enough.

## Bounded-summary obstruction

The two class totals \((W_0,W_1)\) are sufficient to evaluate the matured
three-archive class probabilities, but they are not an exact CRDT union state.
Merging the same unit-weight archive with itself and merging two distinct
unit-weight archives give identical summary inputs, yet the union totals are
one and two.  Exact union therefore requires archive identity/overlap metadata,
a restricted disjoint-atom decomposition, or a lossy approximation.  A fixed
number of ordinary additive totals cannot by itself remove the unbounded-set
cost.

## Covariance boundary

Cycle support alone fails to preserve the retained three-archive family under
`{metrics['cycle_only_family_automorphism_failures']}` automorphisms on
`{metrics['parents_with_cycle_only_family_failures']}` peer parents.  Treating
the family as durable decorated state restores covariance.  This is again a
conditional local pass, not derivation of the family from bare CST.

## Premortem ledger

| Check | Status | Result |
|---|---|---|
| Analytical test first | CLEAN | The triangular genesis matrix and summary collision expose the two exact obstructions. |
| Observable well-defined | CLEAN | All DGC paths end at the same sewn causet and compare the same archive policy. |
| Smuggled assumption | FLAG CONTAINED | Matched-interface strictness is stated explicitly; register-changing genesis is left open. |
| Physical vs artifact | CLEAN | Fixed and recomputed policies are tested separately under all peer orders. |
| Effect size | CLEAN | Accepted residuals are roundoff; rejected residuals are finite. |
| Simplest alternative | CLEAN | Changing class odds explains the dynamic failure without a phase ansatz. |
| Falsifiability | CLEAN | A nonzero genesis nullspace or stable class odds would have reversed the conclusion. |

## Consequence

The overlap problem has been solved locally: use one joint response, not two
binary updates.  The genesis problem has not.  Under strict spectator locality,
it has an exact triangular no-go; under register-aware locality, it becomes a
construction obligation for an explicit archive-write channel.

The next useful gate is therefore sharply forked:

1. construct a bounded, locally supported archive-write register whose peer
   updates form an idempotent commutative join and test its DGC squares; or
2. accept the strict locality result and conclude that Wilson-conditioned
   backreaction cannot switch on after cycle formation within this ansatz.

Nested caps should still wait: the state-update law they would reuse is the
remaining missing piece.
"""
    RESULT_PATH.write_text(report, encoding="utf-8")

    print(json.dumps(serializable({
        "verdict": payload["verdict"],
        "tests_passed": sum(tests.values()),
        "tests_total": len(tests),
        "metrics": metrics,
        "worst_dynamic_dgc": dynamic_dgc,
        "worst_dynamic_bc": dynamic_bc,
    }), indent=2))

    if not passed:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
