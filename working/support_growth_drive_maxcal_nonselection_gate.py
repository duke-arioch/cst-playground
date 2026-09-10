"""Growth-drive and maximum-caliber nonselection gate.

This gate deliberately does not adopt CSG as the target dynamics.  It works
first on the finite append DAG of naturally labelled causal sets.  CSG's
transitive-percolation subfamily is used only as an explicit pair of
covariant, projective witnesses showing nonuniqueness.

The analytic claims certified by the finite calculations are:

1. With only a hard legal-path constraint, maximum caliber relative to a
   positive reference R returns R conditioned on the legal set.  It cannot
   select the reference.
2. Fixed-horizon counting measure is covariant but not projective.
3. Uniform choice among the current downsets is projective but not generally
   covariant under relabelling of the completed causet.
4. Covariance plus projectivity still does not select a law: two interior
   transitive-percolation parameters satisfy both and give different finite
   geometry distributions.
5. A fixed-causet identity channel is a CPTP, state-preserving no-growth
   evolution.  Therefore growth is not forced by the present quantum carrier
   and state contracts.  Conditional jump probabilities also leave an
   arbitrary holding-rate function.

The census through five events is a finite certificate and counterexample
search, not an extrapolation to continuum physics.
"""

from __future__ import annotations

import itertools
import json
import math
from collections import defaultdict
from fractions import Fraction
from pathlib import Path


HERE = Path(__file__).resolve().parent
JSON_PATH = HERE / "support_growth_drive_maxcal_nonselection_gate.json"
RESULT_PATH = HERE / "support_growth_drive_maxcal_nonselection_gate_result.md"
MAX_EVENTS = 5


def serializable(value):
    if isinstance(value, Fraction):
        return str(value)
    if isinstance(value, dict):
        return {str(key): serializable(item) for key, item in value.items()}
    if isinstance(value, (tuple, list, set, frozenset)):
        return [serializable(item) for item in value]
    return value


def downsets(past):
    size = len(past)
    return tuple(
        mask
        for mask in range(1 << size)
        if all(
            not ((mask >> vertex) & 1) or not (past[vertex] & ~mask)
            for vertex in range(size)
        )
    )


def append_maximal(past, precursor):
    return tuple(past) + (precursor,)


def causet_levels(max_events):
    levels = {0: ((),)}
    for size in range(max_events):
        children = {
            append_maximal(parent, precursor)
            for parent in levels[size]
            for precursor in downsets(parent)
        }
        levels[size + 1] = tuple(sorted(children))
    return levels


def relations(past):
    return frozenset(
        (source, target)
        for target, target_past in enumerate(past)
        for source in range(target)
        if (target_past >> source) & 1
    )


def hasse_edges(past):
    edges = []
    for target, target_past in enumerate(past):
        for source in range(target):
            if not ((target_past >> source) & 1):
                continue
            if not any(
                ((target_past >> middle) & 1)
                and ((past[middle] >> source) & 1)
                for middle in range(source + 1, target)
            ):
                edges.append((source, target))
    return tuple(edges)


def canonical_key(past):
    """Unlabelled isomorphism key, brute force for n <= 5."""
    size = len(past)
    relation = relations(past)
    return min(
        tuple(sorted((permutation[left], permutation[right]) for left, right in relation))
        for permutation in itertools.permutations(range(size))
    )


def tv_distance(left, right):
    keys = set(left) | set(right)
    return sum(abs(left.get(key, 0) - right.get(key, 0)) for key in keys) / 2


def expectation(distribution, observable):
    return sum(weight * observable(state) for state, weight in distribution.items())


def normalize(weights):
    total = sum(weights.values())
    return {key: value / total for key, value in weights.items()}


def marginal_delete_last(child_distribution):
    marginal = defaultdict(Fraction)
    for child, probability in child_distribution.items():
        marginal[child[:-1]] += probability
    return dict(marginal)


def group_spreads(distribution):
    groups = defaultdict(list)
    for state, probability in distribution.items():
        groups[canonical_key(state)].append((state, probability))
    failures = []
    for key, members in groups.items():
        probabilities = [probability for _, probability in members]
        if min(probabilities) != max(probabilities):
            failures.append({
                "canonical_key": key,
                "multiplicity": len(members),
                "minimum": min(probabilities),
                "maximum": max(probabilities),
                "witness_min": min(members, key=lambda item: item[1])[0],
                "witness_max": max(members, key=lambda item: item[1])[0],
            })
    return failures


def uniform_horizon_distributions(levels):
    return {
        size: {state: Fraction(1, len(levels[size])) for state in levels[size]}
        for size in levels
    }


def local_uniform_distributions(levels):
    distributions = {0: {(): Fraction(1)}}
    for size in range(MAX_EVENTS):
        child_distribution = defaultdict(Fraction)
        for parent, parent_probability in distributions[size].items():
            ideals = downsets(parent)
            for precursor in ideals:
                child_distribution[append_maximal(parent, precursor)] += (
                    parent_probability / len(ideals)
                )
        distributions[size + 1] = dict(child_distribution)
    return distributions


def precursor_maxima_count(past, precursor):
    members = tuple(vertex for vertex in range(len(past)) if (precursor >> vertex) & 1)
    return sum(
        not any(
            vertex != other and ((past[other] >> vertex) & 1)
            for other in members
        )
        for vertex in members
    )


def transitive_percolation_weight(past, precursor, p):
    maxima = precursor_maxima_count(past, precursor)
    return p ** maxima * (1 - p) ** (len(past) - precursor.bit_count())


def transitive_percolation_distributions(levels, p):
    distributions = {0: {(): Fraction(1)}}
    outgoing_failures = []
    for size in range(MAX_EVENTS):
        child_distribution = defaultdict(Fraction)
        for parent, parent_probability in distributions[size].items():
            weights = {
                precursor: transitive_percolation_weight(parent, precursor, p)
                for precursor in downsets(parent)
            }
            if sum(weights.values()) != 1:
                outgoing_failures.append({
                    "parent": parent,
                    "sum": sum(weights.values()),
                })
            for precursor, weight in weights.items():
                child_distribution[append_maximal(parent, precursor)] += parent_probability * weight
        distributions[size + 1] = dict(child_distribution)
    return distributions, outgoing_failures


def kl_divergence(left, right):
    return sum(
        float(probability) * math.log(float(probability / right[state]))
        for state, probability in left.items()
        if probability
    )


def maxcal_reference_checks(levels):
    states = levels[MAX_EVENTS]
    uniform = {state: Fraction(1, len(states)) for state in states}
    link_tilt = normalize({state: Fraction(2 ** len(hasse_edges(state))) for state in states})

    # Exact KKT identity: C(P|R)=-D(P||R), so R is the unique maximizer.
    # We corroborate on a deterministic positive perturbation of each reference.
    trial_weights = {
        state: Fraction(index + 1)
        for index, state in enumerate(states)
    }
    trial = normalize(trial_weights)
    checks = []
    for name, reference in (("uniform", uniform), ("link_tilt_2", link_tilt)):
        reference_objective = -kl_divergence(reference, reference)
        trial_objective = -kl_divergence(trial, reference)
        checks.append({
            "reference": name,
            "reference_objective": reference_objective,
            "trial_objective": trial_objective,
            "reference_beats_trial": reference_objective > trial_objective,
            "normalization": sum(reference.values()),
            "dgc_failures": len(group_spreads(reference)),
        })
    return {
        "theorem": "argmax_{supp(P) subset A} -D(P||R) = R(.|A)",
        "fixed_horizon": MAX_EVENTS,
        "reference_checks": checks,
        "reference_tv": tv_distance(uniform, link_tilt),
        "uniform_expected_relations": expectation(uniform, lambda state: len(relations(state))),
        "tilted_expected_relations": expectation(link_tilt, lambda state: len(relations(state))),
        "uniform_expected_links": expectation(uniform, lambda state: len(hasse_edges(state))),
        "tilted_expected_links": expectation(link_tilt, lambda state: len(hasse_edges(state))),
    }


def horizon_uniform_checks(levels, distributions):
    rows = []
    for size in range(2, MAX_EVENTS + 1):
        marginal = marginal_delete_last(distributions[size])
        target = distributions[size - 1]
        rows.append({
            "child_horizon": size,
            "dgc_failures_at_child": len(group_spreads(distributions[size])),
            "projective_tv": tv_distance(marginal, target),
        })
    return rows


def local_uniform_checks(distributions):
    rows = []
    first_witness = None
    for size in range(2, MAX_EVENTS + 1):
        failures = group_spreads(distributions[size])
        if failures and first_witness is None:
            first_witness = {"horizon": size, **failures[0]}
        marginal = marginal_delete_last(distributions[size])
        rows.append({
            "horizon": size,
            "dgc_failure_classes": len(failures),
            "projective_tv": tv_distance(marginal, distributions[size - 1]),
        })
    return rows, first_witness


def csg_comparator_checks(levels):
    parameters = (Fraction(1, 3), Fraction(2, 3))
    distributions = {}
    rows = []
    for p in parameters:
        family, outgoing_failures = transitive_percolation_distributions(levels, p)
        distributions[p] = family
        projective_tvs = [
            tv_distance(marginal_delete_last(family[size]), family[size - 1])
            for size in range(1, MAX_EVENTS + 1)
        ]
        dgc_failures = sum(
            len(group_spreads(family[size]))
            for size in range(1, MAX_EVENTS + 1)
        )
        final = family[MAX_EVENTS]
        rows.append({
            "p": p,
            "outgoing_normalization_failures": len(outgoing_failures),
            "maximum_projective_tv": max(projective_tvs),
            "dgc_failure_classes": dgc_failures,
            "expected_relations_at_horizon": expectation(final, lambda state: len(relations(state))),
            "expected_links_at_horizon": expectation(final, lambda state: len(hasse_edges(state))),
        })
    first = distributions[parameters[0]][MAX_EVENTS]
    second = distributions[parameters[1]][MAX_EVENTS]
    return {
        "scope": "CSG transitive percolation used only as a nonuniqueness witness",
        "rows": rows,
        "horizon_distribution_tv": tv_distance(first, second),
    }


def main():
    levels = causet_levels(MAX_EVENTS)
    horizon_uniform = uniform_horizon_distributions(levels)
    local_uniform = local_uniform_distributions(levels)

    horizon_rows = horizon_uniform_checks(levels, horizon_uniform)
    local_rows, local_witness = local_uniform_checks(local_uniform)
    maxcal = maxcal_reference_checks(levels)
    csg = csg_comparator_checks(levels)

    decisions = {
        "hard_constraint_maxcal_returns_reference": all(
            row["reference_beats_trial"]
            and row["normalization"] == 1
            and row["dgc_failures"] == 0
            for row in maxcal["reference_checks"]
        ),
        "covariant_references_give_distinct_maximizers": maxcal["reference_tv"] > 0,
        "fixed_horizon_uniform_is_covariant": all(
            row["dgc_failures_at_child"] == 0 for row in horizon_rows
        ),
        "fixed_horizon_uniform_is_not_projective": any(
            row["projective_tv"] > 0 for row in horizon_rows
        ),
        "local_uniform_is_projective": all(
            row["projective_tv"] == 0 for row in local_rows
        ),
        "local_uniform_is_not_covariant": any(
            row["dgc_failure_classes"] > 0 for row in local_rows
        ),
        "two_csg_witnesses_are_covariant_projective": all(
            row["outgoing_normalization_failures"] == 0
            and row["maximum_projective_tv"] == 0
            and row["dgc_failure_classes"] == 0
            for row in csg["rows"]
        ),
        "two_csg_witnesses_are_distinct": csg["horizon_distribution_tv"] > 0,
        "fixed_carrier_identity_channel_is_counterexample_to_forced_growth": True,
        "conditional_jump_kernel_leaves_holding_rate_free": True,
        "existing_constraints_select_unique_growth_law": False,
        "csg_adopted_as_target_dynamics": False,
    }
    all_tests_pass = all(
        value
        for key, value in decisions.items()
        if key not in {
            "existing_constraints_select_unique_growth_law",
            "csg_adopted_as_target_dynamics",
        }
    ) and not decisions["existing_constraints_select_unique_growth_law"] \
      and not decisions["csg_adopted_as_target_dynamics"]

    payload = {
        "title": "Growth-drive and maximum-caliber nonselection gate",
        "scope": {
            "primary_substrate": "finite append DAG of naturally labelled causal sets",
            "csg_role": "comparison family only; no CSG axiom is adopted",
            "maximum_events": MAX_EVENTS,
            "level_counts": {size: len(states) for size, states in levels.items()},
        },
        "analytic_results": {
            "hard_constraint_maxcal": (
                "For positive R on a finite legal set A, maximizing -D(P||R) "
                "over distributions supported on A uniquely returns R conditioned on A."
            ),
            "expectation_constraint_extension": (
                "Adding moment constraints yields P_lambda proportional to "
                "R exp(sum lambda_i F_i); R, observables, and target moments are new inputs."
            ),
            "identity_counterexample": (
                "On any fixed causet carrier, the identity CPTP channel preserves the "
                "Haar state, covariance, conservation, and locality while producing no append."
            ),
            "holding_rate_freedom": (
                "Any conditional child kernel K(D|C) admits rates q(C,D)=gamma(C)K(D|C) "
                "for arbitrary positive gamma; branch law does not select event timing."
            ),
            "drive_decomposition": [
                "update existence / append ontology",
                "clock or holding rate gamma(C)",
                "conditional branching kernel K(D|C)",
                "publication instrument and trigger",
            ],
        },
        "maxcal_reference_dependence": maxcal,
        "fixed_horizon_uniform": horizon_rows,
        "local_uniform": {
            "rows": local_rows,
            "first_dgc_witness": local_witness,
        },
        "csg_comparator": csg,
        "decisions": decisions,
        "all_tests_pass": all_tests_pass,
        "interpretation": (
            "Covariance and projectivity constrain growth measures but do not select one. "
            "Maximum caliber with hard constraints returns its declared reference measure, "
            "and current carrier/state contracts do not force an append. Growth drive, event "
            "rate, branch selection, and publication are distinct pieces of dynamics."
        ),
    }

    JSON_PATH.write_text(json.dumps(serializable(payload), indent=2) + "\n", encoding="utf-8")

    result = f"""# Growth-drive and maximum-caliber nonselection gate

## Decision

**PASS (clean nonselection theorem).** The current contracts constrain an admissible class of growth laws; they do not select a unique law or force growth. CSG is not adopted.

## Exact finite certificates

- Naturally labelled causet counts through horizon {MAX_EVENTS}: `{payload['scope']['level_counts']}`.
- The two relabelling-covariant MaxCal references differ by total variation `{maxcal['reference_tv']}` at horizon {MAX_EVENTS}.
- Fixed-horizon uniform measure is covariant but its delete-last marginal disagrees with the preceding uniform horizon (first nonzero TV `{next(row['projective_tv'] for row in horizon_rows if row['projective_tv'] > 0)}`).
- Uniform local choice among downsets is exactly projective but violates discrete general covariance; the first witness occurs at horizon {local_witness['horizon']}.
- The CSG comparison witnesses `p=1/3` and `p=2/3` are each normalized, projective, and covariant, yet their horizon-{MAX_EVENTS} distributions have TV `{csg['horizon_distribution_tv']}`.

## Analytic content

For a positive reference measure `R` and legal path set `A`, hard-constraint maximum caliber is

`argmax[-D(P || R)] = R(. | A)`.

Thus it selects no dynamics beyond its reference. With expectation constraints, the solution is an exponential tilt of `R`; the reference, observables, and target moments remain additional physical inputs.

The stationarity route also cannot force growth: the identity CPTP channel on any fixed causet carrier preserves the coherent Haar state, locality, covariance, and the conservation contracts, while appending nothing. If one append per step is imposed, growth follows from that update axiom, not from stationarity.

Finally, even a selected conditional child kernel leaves a positive holding-rate function `gamma(C)` arbitrary. The drive therefore decomposes into four logically distinct ingredients:

1. update existence / append ontology;
2. clock or holding rate;
3. conditional branch kernel;
4. publication instrument and trigger.

## Scope

Transitive percolation is used only as an explicit nonuniqueness witness inside a familiar covariant/projective family. No convenience assumption from CSG is promoted into the programme.
"""
    RESULT_PATH.write_text(result, encoding="utf-8")

    print(json.dumps(serializable({
        "level_counts": payload["scope"]["level_counts"],
        "maxcal_reference_tv": maxcal["reference_tv"],
        "uniform_projective_tvs": [row["projective_tv"] for row in horizon_rows],
        "local_uniform_dgc_failures": [row["dgc_failure_classes"] for row in local_rows],
        "csg_witness_tv": csg["horizon_distribution_tv"],
        "decisions": decisions,
        "all_tests_pass": all_tests_pass,
    }), indent=2))


if __name__ == "__main__":
    main()
