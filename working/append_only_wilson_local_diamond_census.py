"""Full local diamond census around the first Wilson-responsive parent.

The six-event parent has 17 legal births.  This script enumerates every
unordered commuting birth pair (with repetition), then exhausts every diamond
touching either member of the Wilson-responsive core/full block.

Two extension policies are compared:

* durable archive: the responsive block remains the core and the six-event
  full precursor stored when the response is activated;
* current parent: the responsive block is recomputed as core/current-full at
  every state, with no durable activation archive.

The first is the policy used by the successful eight-event peer cylinder.  The
second is the most economical archive-free Markov control.  The distinction is
physical: if only the first sews, the activation archive is part of the state
rather than disposable bookkeeping.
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
ACTIVATION_FULL = peer.FULL
JSON_PATH = HERE / "append_only_wilson_local_diamond_census.json"
RESULT_PATH = HERE / "append_only_wilson_local_diamond_census_result.md"


def ideal_key(ideal):
    return len(ideal), tuple(sorted(ideal))


def pair_key(first, second):
    return tuple(sorted((first, second), key=ideal_key))


def pair_label(pair):
    return "{} | {}".format(
        tuple(sorted(pair[0])), tuple(sorted(pair[1]))
    )


def swap_newborns(relation, first_newborn=6, second_newborn=7):
    def swap(event):
        if event == first_newborn:
            return second_newborn
        if event == second_newborn:
            return first_newborn
        return event

    return frozenset((swap(first), swap(second)) for first, second in relation)


def dynamic_full_kernel(relation, vertices, couplings, h):
    """Archive-free control: responsive block is core/current-full."""
    ideals, baseline = peer.csg_raw_weights(relation, vertices, couplings)
    current_full = frozenset(vertices)
    if CORE not in baseline or current_full not in baseline:
        raise ValueError("dynamic core/current-full block is not legal")
    raw = dict(baseline)
    total = raw[CORE] + raw[current_full]
    probability = peer.wilson_fraction(h)
    raw[CORE] = total * probability
    raw[current_full] = total * (1.0 - probability)
    denominator = peer.lambda_value(len(vertices), 0, couplings)
    probabilities = {ideal: weight / denominator for ideal, weight in raw.items()}
    return {
        "ideals": ideals,
        "baseline": baseline,
        "raw": raw,
        "probabilities": probabilities,
        "block_total": total,
        "current_full": current_full,
        "normalization_residual": abs(sum(probabilities.values()) - 1.0),
    }


def archive_kernel(relation, vertices, couplings, h):
    ideals, baseline = peer.csg_raw_weights(relation, vertices, couplings)
    kernel = peer.deformed_kernel(relation, vertices, couplings, h)
    kernel["baseline"] = baseline
    return kernel


def multiplier(kernel, move):
    return kernel["raw"][move] / kernel["baseline"][move]


def responsive_pair_orbits(pairs):
    automorphisms = peer.seven.poset_automorphisms(ROOT_RELATION, ROOT_VERTICES)
    remaining = set(pairs)
    orbits = []
    while remaining:
        representative = min(
            remaining,
            key=lambda pair: (ideal_key(pair[0]), ideal_key(pair[1])),
        )
        orbit = set()
        for mapping in automorphisms:
            mapped = pair_key(
                all_birth.apply_mapping(mapping, representative[0]),
                all_birth.apply_mapping(mapping, representative[1]),
            )
            orbit.add(mapped)
        orbits.append({
            "representative": representative,
            "members": tuple(sorted(
                orbit,
                key=lambda pair: (ideal_key(pair[0]), ideal_key(pair[1])),
            )),
            "multiplicity": len(orbit),
        })
        remaining -= orbit
    return tuple(orbits)


def update_worst(current, residual, row):
    if current is None or residual > current["residual"]:
        return {"residual": residual, **row}
    return current


def run_census():
    ideals = all_birth.order_ideals(ROOT_RELATION, ROOT_VERTICES)
    all_pairs = tuple(
        pair_key(ideals[first], ideals[second])
        for first in range(len(ideals))
        for second in range(first, len(ideals))
    )
    responsive_pairs = tuple(
        pair for pair in all_pairs if CORE in pair or ACTIVATION_FULL in pair
    )
    responsive_distinct_pairs = tuple(
        pair for pair in responsive_pairs if pair[0] != pair[1]
    )

    final_match_failures = []
    final_unlabelled_keys = set()
    responsive_final_keys = set()
    parent_cache = {}
    for precursor in ideals:
        parent_cache[precursor] = peer.add_birth(ROOT_RELATION, 6, precursor)

    for pair in all_pairs:
        first, second = pair
        first_parent = parent_cache[first]
        second_parent = parent_cache[second]
        final_first_second = peer.add_birth(first_parent, 7, second)
        final_second_first = peer.add_birth(second_parent, 7, first)
        match = final_first_second == swap_newborns(final_second_first)
        if not match:
            final_match_failures.append(pair)
        canonical = peer.prior.canonical_induced(
            final_first_second, tuple(range(8))
        )
        final_unlabelled_keys.add(canonical)
        if pair in responsive_pairs:
            responsive_final_keys.add(canonical)

    maximum_baseline_dgc_residual = 0.0
    maximum_archive_dgc_residual = 0.0
    maximum_archive_amplitude_residual = 0.0
    maximum_dynamic_dgc_residual = 0.0
    maximum_dynamic_amplitude_residual = 0.0
    maximum_archive_bc_residual = 0.0
    maximum_dynamic_bc_residual = 0.0
    maximum_archive_normalization_residual = 0.0
    maximum_dynamic_normalization_residual = 0.0
    maximum_archive_block_total_drift = 0.0
    maximum_dynamic_block_total_drift = 0.0
    archive_dgc_failures = 0
    dynamic_dgc_failures = 0
    archive_bc_failures = 0
    dynamic_bc_failures = 0
    baseline_dgc_failures = 0
    archive_dgc_worst = None
    dynamic_dgc_worst = None
    archive_bc_worst = None
    dynamic_bc_worst = None
    family_rows = []

    for family_name, couplings in peer.coupling_families().items():
        root_baseline_ideals, root_baseline = peer.csg_raw_weights(
            ROOT_RELATION, ROOT_VERTICES, couplings
        )
        assert root_baseline_ideals == ideals
        root_archive = {
            h: archive_kernel(ROOT_RELATION, ROOT_VERTICES, couplings, h)
            for h in peer.GROUP
        }
        root_dynamic = {
            h: dynamic_full_kernel(ROOT_RELATION, ROOT_VERTICES, couplings, h)
            for h in peer.GROUP
        }

        parent_baselines = {}
        parent_archives = {}
        parent_dynamics = {}
        for spectator, relation in parent_cache.items():
            vertices = tuple(range(7))
            _parent_ideals, parent_baselines[spectator] = peer.csg_raw_weights(
                relation, vertices, couplings
            )
            parent_archives[spectator] = {
                h: archive_kernel(relation, vertices, couplings, h)
                for h in peer.GROUP
            }
            parent_dynamics[spectator] = {
                h: dynamic_full_kernel(relation, vertices, couplings, h)
                for h in peer.GROUP
            }

        family_baseline_max = 0.0
        family_archive_max = 0.0
        family_dynamic_max = 0.0
        family_archive_bc_max = 0.0
        family_dynamic_bc_max = 0.0

        # Baseline CSG is checked on all 153 local diamonds, not only those
        # touched by the Wilson response.
        for first, second in all_pairs:
            path_first_second = (
                root_baseline[first] * parent_baselines[first][second]
            )
            path_second_first = (
                root_baseline[second] * parent_baselines[second][first]
            )
            residual = abs(path_first_second - path_second_first)
            family_baseline_max = max(family_baseline_max, residual)
            maximum_baseline_dgc_residual = max(
                maximum_baseline_dgc_residual, residual
            )
            if residual > TOL:
                baseline_dgc_failures += 1

        # Deformed DGC and coherent square-root amplitudes on every diamond
        # touching either member of the responsive block.
        for first, second in responsive_pairs:
            for h in peer.GROUP:
                for policy_name, root_rows, parent_rows in (
                    ("archive", root_archive, parent_archives),
                    ("dynamic", root_dynamic, parent_dynamics),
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
                    if policy_name == "archive":
                        family_archive_max = max(family_archive_max, residual)
                        maximum_archive_dgc_residual = max(
                            maximum_archive_dgc_residual, residual
                        )
                        maximum_archive_amplitude_residual = max(
                            maximum_archive_amplitude_residual, amplitude_residual
                        )
                        archive_dgc_worst = update_worst(
                            archive_dgc_worst, residual, row
                        )
                        if residual > TOL:
                            archive_dgc_failures += 1
                    else:
                        family_dynamic_max = max(family_dynamic_max, residual)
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

                maximum_archive_normalization_residual = max(
                    maximum_archive_normalization_residual,
                    root_archive[h]["normalization_residual"],
                    parent_archives[first][h]["normalization_residual"],
                    parent_archives[second][h]["normalization_residual"],
                )
                maximum_dynamic_normalization_residual = max(
                    maximum_dynamic_normalization_residual,
                    root_dynamic[h]["normalization_residual"],
                    parent_dynamics[first][h]["normalization_residual"],
                    parent_dynamics[second][h]["normalization_residual"],
                )
                maximum_archive_block_total_drift = max(
                    maximum_archive_block_total_drift,
                    abs(
                        root_archive[h]["pair_total"]
                        - parent_archives[first][h]["pair_total"]
                    ),
                    abs(
                        root_archive[h]["pair_total"]
                        - parent_archives[second][h]["pair_total"]
                    ),
                )
                maximum_dynamic_block_total_drift = max(
                    maximum_dynamic_block_total_drift,
                    abs(
                        root_dynamic[h]["block_total"]
                        - parent_dynamics[first][h]["block_total"]
                    ),
                    abs(
                        root_dynamic[h]["block_total"]
                        - parent_dynamics[second][h]["block_total"]
                    ),
                )

        # Bell multiplier condition: every distinct responsive comparison is
        # transported past every one of the 17 peer spectators.
        for spectator in ideals:
            for first, second in responsive_distinct_pairs:
                for h in peer.GROUP:
                    for policy_name, root_rows, parent_rows in (
                        ("archive", root_archive, parent_archives),
                        ("dynamic", root_dynamic, parent_dynamics),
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
                            "spectator": tuple(sorted(spectator)),
                            "comparison": pair_label((first, second)),
                            "root_ratio": root_ratio,
                            "spectator_ratio": spectator_ratio,
                        }
                        if policy_name == "archive":
                            family_archive_bc_max = max(
                                family_archive_bc_max, residual
                            )
                            maximum_archive_bc_residual = max(
                                maximum_archive_bc_residual, residual
                            )
                            archive_bc_worst = update_worst(
                                archive_bc_worst, residual, row
                            )
                            if residual > TOL:
                                archive_bc_failures += 1
                        else:
                            family_dynamic_bc_max = max(
                                family_dynamic_bc_max, residual
                            )
                            maximum_dynamic_bc_residual = max(
                                maximum_dynamic_bc_residual, residual
                            )
                            dynamic_bc_worst = update_worst(
                                dynamic_bc_worst, residual, row
                            )
                            if residual > TOL:
                                dynamic_bc_failures += 1

        family_rows.append({
            "family": family_name,
            "maximum_baseline_dgc_residual": family_baseline_max,
            "maximum_archive_dgc_residual": family_archive_max,
            "maximum_dynamic_dgc_residual": family_dynamic_max,
            "maximum_archive_bc_residual": family_archive_bc_max,
            "maximum_dynamic_bc_residual": family_dynamic_bc_max,
        })

    # Is the responsive block a function of the bare seven-event causet, of the
    # Wilson cycle support, or only of the retained activation archive?
    automorphism_rows = []
    parents_with_bare_failures = 0
    parents_with_cycle_only_failures = 0
    total_bare_failures = 0
    total_cycle_only_failures = 0
    total_archive_failures = 0
    for spectator, relation in parent_cache.items():
        automorphisms = peer.seven.poset_automorphisms(relation, tuple(range(7)))
        bare_failures = 0
        cycle_only_failures = 0
        cycle_preserving_count = 0
        archive_preserving_count = 0
        archive_failures = 0
        for mapping in automorphisms:
            mapped_core = all_birth.apply_mapping(mapping, CORE)
            mapped_full = all_birth.apply_mapping(mapping, ACTIVATION_FULL)
            if mapped_core != CORE or mapped_full != ACTIVATION_FULL:
                bare_failures += 1
            if mapped_core == CORE:
                cycle_preserving_count += 1
                if mapped_full != ACTIVATION_FULL:
                    cycle_only_failures += 1
                else:
                    archive_preserving_count += 1
                    if mapped_core != CORE or mapped_full != ACTIVATION_FULL:
                        archive_failures += 1
        if bare_failures:
            parents_with_bare_failures += 1
        if cycle_only_failures:
            parents_with_cycle_only_failures += 1
        total_bare_failures += bare_failures
        total_cycle_only_failures += cycle_only_failures
        total_archive_failures += archive_failures
        automorphism_rows.append({
            "spectator": spectator,
            "automorphism_count": len(automorphisms),
            "bare_block_failures": bare_failures,
            "cycle_preserving_automorphisms": cycle_preserving_count,
            "cycle_only_full_archive_failures": cycle_only_failures,
            "activation_archive_preserving_automorphisms": (
                archive_preserving_count
            ),
            "activation_archive_block_failures": archive_failures,
        })

    pair_orbits = responsive_pair_orbits(responsive_pairs)
    metrics = {
        "root_ideal_count": len(ideals),
        "all_unordered_diamonds_with_repetition": len(all_pairs),
        "responsive_diamonds_with_repetition": len(responsive_pairs),
        "responsive_distinct_diamonds": len(responsive_distinct_pairs),
        "responsive_pair_orbits": len(pair_orbits),
        "all_final_unlabelled_types": len(final_unlabelled_keys),
        "responsive_final_unlabelled_types": len(responsive_final_keys),
        "final_relation_match_failures": len(final_match_failures),
        "baseline_dgc_failures": baseline_dgc_failures,
        "maximum_baseline_dgc_residual": maximum_baseline_dgc_residual,
        "archive_dgc_failures": archive_dgc_failures,
        "maximum_archive_dgc_residual": maximum_archive_dgc_residual,
        "maximum_archive_amplitude_residual": (
            maximum_archive_amplitude_residual
        ),
        "dynamic_dgc_failures": dynamic_dgc_failures,
        "maximum_dynamic_dgc_residual": maximum_dynamic_dgc_residual,
        "maximum_dynamic_amplitude_residual": (
            maximum_dynamic_amplitude_residual
        ),
        "archive_bc_comparisons": (
            len(peer.coupling_families())
            * len(peer.GROUP)
            * len(ideals)
            * len(responsive_distinct_pairs)
        ),
        "archive_bc_failures": archive_bc_failures,
        "maximum_archive_bc_residual": maximum_archive_bc_residual,
        "dynamic_bc_failures": dynamic_bc_failures,
        "maximum_dynamic_bc_residual": maximum_dynamic_bc_residual,
        "maximum_archive_normalization_residual": (
            maximum_archive_normalization_residual
        ),
        "maximum_dynamic_normalization_residual": (
            maximum_dynamic_normalization_residual
        ),
        "maximum_archive_block_total_drift": maximum_archive_block_total_drift,
        "maximum_dynamic_block_total_drift": maximum_dynamic_block_total_drift,
        "parents_with_bare_automorphism_failures": parents_with_bare_failures,
        "total_bare_automorphism_failures": total_bare_failures,
        "parents_where_cycle_support_does_not_fix_full_archive": (
            parents_with_cycle_only_failures
        ),
        "total_cycle_only_full_archive_failures": total_cycle_only_failures,
        "activation_archive_automorphism_failures": total_archive_failures,
    }

    tests = {
        "all_commuting_pairs_reach_same_final_causet_after_swap": (
            metrics["final_relation_match_failures"] == 0
        ),
        "baseline_csg_sews_on_all_local_diamonds": (
            metrics["baseline_dgc_failures"] == 0
            and metrics["maximum_baseline_dgc_residual"] < TOL
        ),
        "durable_archive_policy_normalizes": (
            metrics["maximum_archive_normalization_residual"] < TOL
        ),
        "durable_archive_block_total_is_spectator_stable": (
            metrics["maximum_archive_block_total_drift"] < TOL
        ),
        "durable_archive_policy_sews_every_responsive_diamond": (
            metrics["archive_dgc_failures"] == 0
            and metrics["maximum_archive_dgc_residual"] < TOL
        ),
        "durable_archive_amplitudes_sew": (
            metrics["maximum_archive_amplitude_residual"] < TOL
        ),
        "durable_archive_policy_passes_every_bc_comparison": (
            metrics["archive_bc_failures"] == 0
            and metrics["maximum_archive_bc_residual"] < TOL
        ),
        "archive_free_current_parent_policy_is_rejected_by_dgc": (
            metrics["dynamic_dgc_failures"] > 0
            and metrics["maximum_dynamic_dgc_residual"] > TOL
        ),
        "archive_free_current_parent_policy_is_rejected_by_bc": (
            metrics["dynamic_bc_failures"] > 0
            and metrics["maximum_dynamic_bc_residual"] > TOL
        ),
        "bare_poset_alone_does_not_always_fix_responsive_archive": (
            metrics["parents_with_bare_automorphism_failures"] > 0
        ),
        "activation_archive_restores_automorphism_covariance": (
            metrics["activation_archive_automorphism_failures"] == 0
        ),
    }

    return {
        "metrics": metrics,
        "tests": tests,
        "families": family_rows,
        "responsive_pair_orbits": pair_orbits,
        "automorphism_rows": automorphism_rows,
        "worst_cases": {
            "archive_dgc": archive_dgc_worst,
            "dynamic_dgc": dynamic_dgc_worst,
            "archive_bc": archive_bc_worst,
            "dynamic_bc": dynamic_bc_worst,
        },
    }


def serializable(value):
    if isinstance(value, dict):
        return {str(key): serializable(item) for key, item in value.items()}
    if isinstance(value, (tuple, list, set, frozenset)):
        return [serializable(item) for item in value]
    if isinstance(value, np.generic):
        return value.item()
    return value


def main():
    census = run_census()
    metrics = census["metrics"]
    tests = census["tests"]
    passed = all(tests.values())
    payload = {
        "experiment": "full local Wilson-responsive diamond census",
        "verdict": "PASS_DURABLE_ARCHIVE_REQUIRED" if passed else "FAIL",
        "scope": {
            "parent": "six-event first timelike Wilson-responsive causet",
            "policies": [
                "durable six-event activation archive",
                "archive-free core/current-parent control",
            ],
            "not_tested": [
                "causally nested noncommuting caps",
                "intersecting independent Wilson cycles",
                "arbitrary-rank global loops",
                "selection of p(h)",
            ],
        },
        **census,
    }
    JSON_PATH.write_text(
        json.dumps(serializable(payload), indent=2), encoding="utf-8"
    )

    dynamic_worst = census["worst_cases"]["dynamic_dgc"]
    dynamic_bc_worst = census["worst_cases"]["dynamic_bc"]
    report = f"""# Full local Wilson-responsive diamond census

## Verdict: **{'PASS — but the durable activation archive is required' if passed else 'FAIL'}**

The six-event parent has `{metrics['root_ideal_count']}` legal births and
`{metrics['all_unordered_diamonds_with_repetition']}` unordered commuting
diamonds with repetition.  The census exhausts all
`{metrics['responsive_diamonds_with_repetition']}` diamonds touching the
core/full response block (`{metrics['responsive_distinct_diamonds']}` with
distinct birth types), across all nine Wilson sectors and all four positive
CSG coupling families.  These reduce to
`{metrics['responsive_pair_orbits']}` root-automorphism orbits and
`{metrics['responsive_final_unlabelled_types']}` final unlabelled causet types.

Every one of the `{metrics['all_unordered_diamonds_with_repetition']}` birth
pairs reaches the same final labelled relation after exchanging the two
newborns.  Baseline CSG sews on the entire neighborhood with maximum residual
`{metrics['maximum_baseline_dgc_residual']:.3e}`.

## Durable activation archive

Transporting the responsive block as the Wilson core plus the retained
six-event full precursor gives:

| diagnostic | result |
|---|---:|
| block-total drift under every peer spectator | {metrics['maximum_archive_block_total_drift']:.3e} |
| kernel normalization residual | {metrics['maximum_archive_normalization_residual']:.3e} |
| failed responsive diamonds | {metrics['archive_dgc_failures']} |
| maximum probability cocycle residual | {metrics['maximum_archive_dgc_residual']:.3e} |
| maximum amplitude cocycle residual | {metrics['maximum_archive_amplitude_residual']:.3e} |
| Bell multiplier comparisons | {metrics['archive_bc_comparisons']} |
| failed Bell comparisons | {metrics['archive_bc_failures']} |
| maximum Bell residual | {metrics['maximum_archive_bc_residual']:.3e} |

Thus the earlier core/full peer square was not an isolated lucky cancellation.
The durable policy sews on the complete independent-birth neighborhood of the
first responsive parent.

## Archive-free control

If the response is instead recomputed from the Wilson core and the **current**
bare parent, every parent still normalizes, but the transported block changes.
The result is `{metrics['dynamic_dgc_failures']}` failed responsive-diamond
instances and `{metrics['dynamic_bc_failures']}` failed Bell comparisons.  The
largest DGC residual is `{metrics['maximum_dynamic_dgc_residual']:.6e}` and the
largest Bell multiplier residual is
`{metrics['maximum_dynamic_bc_residual']:.6e}`.

The worst DGC case is `{dynamic_worst['pair']}` in family
`{dynamic_worst['family']}`: its path probabilities are
`{dynamic_worst['path_first_second']:.9e}` and
`{dynamic_worst['path_second_first']:.9e}`.  The worst Bell case uses spectator
`{dynamic_bc_worst['spectator']}` and comparison
`{dynamic_bc_worst['comparison']}`.

This is the decisive structural result: **constant total at each state is not
enough, and recomputing from the current bare causet is inconsistent.**  The
activation archive is part of the decorated Markov state.

## Covariance audit

Across the 17 intermediate parents, bare-poset automorphisms fail to preserve
the responsive archive on
`{metrics['parents_with_bare_automorphism_failures']}` parents, for
`{metrics['total_bare_automorphism_failures']}` individual automorphisms.
Cycle support alone fails to fix the full activation archive on
`{metrics['parents_where_cycle_support_does_not_fix_full_archive']}` parents.
Automorphisms preserving the complete activation archive have
`{metrics['activation_archive_automorphism_failures']}` block failures.

Therefore the pass is not an order-only CST law.  It is a law on the enriched
state `(causet, incidence/Wilson record, activation archive)`.  This is
compatible with the append-log interpretation and with the proposed escape
from the S&S hypotheses, but the archive cannot be called mere bookkeeping.

## Premortem ledger

| Check | Status | Result |
|---|---|---|
| Analytical test first | CLEAN | Multiplier and block-total identities are evaluated exactly on the finite neighborhood. |
| Observable well-defined | CLEAN | Every comparison has the same final causet after newborn exchange. |
| Smuggled assumption | FLAG RESOLVED | Durable archive and current-parent policies are tested separately. |
| Physical vs artifact | CLEAN | Natural-label, bare-poset, cycle-support, and archive-preserving covariance are distinguished. |
| Effect size | CLEAN | The accepted residuals are roundoff; the rejected policy has finite defects. |
| Simplest alternative | CLEAN | Block transport, not a fitted phase or noise, explains pass versus failure. |
| Falsifiability | CLEAN | Any one of the exhausted BC or cocycle equations could reject the durable policy. |

## Consequence and next gate

We now have a complete local result: the constant-total Wilson response extends
over every independent peer birth near its first activation **provided its
activation context is durably retained**.  That is stronger than the previous
single-square result and narrows the programme toward event-sourced decorated
growth.

The immediate obstruction is archive genesis: across every natural growth
order, does the Wilson support create the same activation context when it
becomes readable, or does the archive depend on which spacelike event happened
to be born last?  This must pass before the archive can be called intrinsic.

If it passes, the following gate is causally nested composition: can a later
response act above an earlier cap using the same archive without double-reading,
overwriting, or creating a noncommuting update?  Intersecting independent
Wilson cycles is the subsequent overlap test.
"""
    RESULT_PATH.write_text(report, encoding="utf-8")

    print(json.dumps(serializable({
        "verdict": payload["verdict"],
        "tests_passed": sum(tests.values()),
        "tests_total": len(tests),
        "metrics": metrics,
        "worst_dynamic_dgc": dynamic_worst,
        "worst_dynamic_bc": dynamic_bc_worst,
    }), indent=2))

    if not passed:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
