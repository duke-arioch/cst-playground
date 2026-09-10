"""Exact overlapping-precursor audit; no new dynamics are adopted.

Distinguishes ambient Hasse-cycle increments from precursor-local increments,
raw weights from normalized transitions, and clocks from jump probabilities.
Only standard-library arithmetic is used; the nonzero witnesses are exact.
"""
from __future__ import annotations

import itertools
import json
from fractions import Fraction as F
from functools import lru_cache
from pathlib import Path

HERE = Path(__file__).resolve().parent


@lru_cache(None)
def ideals(n, rel):
    return tuple(frozenset(i for i in range(n) if mask >> i & 1)
                 for mask in range(1 << n)
                 if all(not (mask >> b & 1) or (mask >> a & 1) for a, b in rel))


def maximal(n, rel, subset=None):
    subset = frozenset(range(n)) if subset is None else subset
    return subset - frozenset(a for a, b in rel if a in subset and b in subset)


@lru_cache(None)
def covers(n, rel):
    return frozenset((a, b) for a, b in rel
                     if not any((a, c) in rel and (c, b) in rel for c in range(n)))


def components(vertices, edges):
    unseen = set(vertices)
    count = 0
    while unseen:
        count += 1
        todo = [unseen.pop()]
        while todo:
            a = todo.pop()
            adjacent = {b if a == c else c for c, b in edges if a in (c, b)} & unseen
            unseen -= adjacent
            todo.extend(adjacent)
    return count


@lru_cache(None)
def beta(n, rel):
    edges = covers(n, rel)
    return len(edges) - n + components(range(n), edges)


def append(n, rel, past):
    assert past in ideals(n, rel)
    return n + 1, rel | frozenset((a, n) for a in past)


def restrict(n, rel, subset):
    names = {a: i for i, a in enumerate(sorted(subset))}
    return len(names), frozenset((names[a], names[b]) for a, b in rel
                                 if a in names and b in names), names


def increment(n, rel, past, local=False):
    if local:
        pn, pr, names = restrict(n, rel, past)
        return beta(*append(pn, pr, frozenset(names.values()))) - beta(pn, pr)
    return beta(*append(n, rel, past)) - beta(n, rel)


def natural_posets(n):
    pairs = tuple(itertools.combinations(range(n), 2))
    found = set()
    for mask in range(1 << len(pairs)):
        rel = {pair for j, pair in enumerate(pairs) if mask >> j & 1}
        for c in range(n):
            rel |= {(a, b) for a in range(n) for b in range(n)
                    if (a, c) in rel and (c, b) in rel}
        found.add(frozenset(rel))
    return sorted(found, key=lambda r: tuple(sorted(r)))


def response(k, mode):
    return F(2 ** k if mode == "geometric" else 1 + k * k)


@lru_cache(None)
def partition(n, rel, local, mode):
    return sum((response(increment(n, rel, p, local), mode)
                for p in ideals(n, rel)), F(0))


def square(n, rel, p, q, local=False):
    na, ra = append(n, rel, p)
    nb, rb = append(n, rel, q)
    nab, rab = append(na, ra, q)
    nba, rba = append(nb, rb, p)
    swap = {**{i: i for i in range(n)}, n: n + 1, n + 1: n}
    same = nab == nba and rab == frozenset((swap[a], swap[b]) for a, b in rba)
    return (increment(n, rel, p, local), increment(na, ra, q, local),
            increment(n, rel, q, local), increment(nb, rb, p, local)), same


def frontier_legal(n, rel, p):
    return bool(p) and maximal(n, rel, p) <= maximal(n, rel)


def encode(x):
    if isinstance(x, F):
        return str(x)
    if isinstance(x, dict):
        return {str(k): encode(v) for k, v in x.items()}
    if isinstance(x, (list, tuple, set, frozenset)):
        return [encode(v) for v in x]
    return x


def main():
    upstream = json.loads((HERE / "support_stratified_typed_growth_normalization_gate.json").read_text())
    prior_sources = {name: json.loads((HERE / name).read_text()) for name in (
        "support_global_holonomy_amplitude_extension_gate.json",
        "support_backreaction_origin_cycle_capacity_gate.json",
        "support_cycle_capacity_geometry_gate.json",
    )}
    counts = dict(parents=0, squares=0, endpoint_failures=0,
                  global_geometric_raw_failures=0, global_nonlinear_raw_failures=0,
                  connected_global_nonlinear_raw_failures=0,
                  local_nonlinear_raw_failures=0, global_geometric_normalized_failures=0,
                  local_nonlinear_normalized_failures=0,
                  Bell_pairs=0, global_geometric_Bell_failures=0,
                  local_nonlinear_Bell_failures=0, capacity_split_failures=0)
    parent_counts = {}
    for n in range(5):
        ps = natural_posets(n)
        parent_counts[n] = len(ps)
        for rel in ps:
            counts["parents"] += 1
            connected = components(range(n), covers(n, rel)) == 1
            for p in ideals(n, rel):
                # Ambient increment = local increment + number of precursor
                # components already connected through the outside archive.
                pn, pr, _ = restrict(n, rel, p)
                cp = components(range(pn), covers(pn, pr))
                # Obtain ambient component identifiers without using a chart.
                touched = 0
                remaining = set(range(n))
                while remaining:
                    comp = {remaining.pop()}
                    while True:
                        enlarged = comp | {b if a in comp else a for a, b in covers(n, rel)
                                           if a in comp or b in comp}
                        if enlarged == comp:
                            break
                        comp = enlarged
                    remaining -= comp
                    touched += bool(comp & p)
                if increment(n, rel, p) != increment(n, rel, p, True) + cp - touched:
                    counts["capacity_split_failures"] += 1
            for p, q in itertools.combinations_with_replacement(ideals(n, rel), 2):
                counts["squares"] += 1
                ks, same = square(n, rel, p, q)
                ls, _ = square(n, rel, p, q, True)
                counts["endpoint_failures"] += not same
                for local, mode, values, key in (
                    (False, "geometric", ks, "global_geometric_raw_failures"),
                    (False, "nonlinear", ks, "global_nonlinear_raw_failures"),
                    (True, "nonlinear", ls, "local_nonlinear_raw_failures"),
                ):
                    failed = response(values[0], mode) * response(values[1], mode) != response(values[2], mode) * response(values[3], mode)
                    counts[key] += failed
                    if connected and key == "global_nonlinear_raw_failures":
                        counts["connected_global_nonlinear_raw_failures"] += failed
                for local, mode, values, key in (
                    (False, "geometric", ks, "global_geometric_normalized_failures"),
                    (True, "nonlinear", ls, "local_nonlinear_normalized_failures"),
                ):
                    ab = response(values[0], mode) * response(values[1], mode) / partition(n, rel, local, mode) / partition(*append(n, rel, p), local, mode)
                    ba = response(values[2], mode) * response(values[3], mode) / partition(n, rel, local, mode) / partition(*append(n, rel, q), local, mode)
                    counts[key] += ab != ba
                if p == q:
                    continue
                counts["Bell_pairs"] += 1
                rn, rr, names = restrict(n, rel, p | q)
                rp, rq = frozenset(names[a] for a in p), frozenset(names[a] for a in q)
                for local, mode, key in (
                    (False, "geometric", "global_geometric_Bell_failures"),
                    (True, "nonlinear", "local_nonlinear_Bell_failures"),
                ):
                    full = response(increment(n, rel, p, local), mode) / response(increment(n, rel, q, local), mode)
                    reduced = response(increment(rn, rr, rp, local), mode) / response(increment(rn, rr, rq, local), mode)
                    counts[key] += full != reduced

    # Overlap recurrence witness: a rooted r-leaf component and one isolated
    # event. A uses every leaf and the isolated event; B uses one leaf and it.
    recurrence = []
    for r in range(2, 9):
        n = r + 2
        rel = frozenset((0, i) for i in range(1, r + 1))
        p = frozenset(range(n))
        q = frozenset((0, 1, r + 1))
        ks, same = square(n, rel, p, q)
        ls, _ = square(n, rel, p, q, True)
        recurrence.append(dict(r=r, global_increments=ks, local_increments=ls, same_endpoint=same))

    # Bell witness: m unrelated minimal events already share a spectator top.
    # A new parallel top cannot read the old one; deleting it changes ambient
    # beta increment, but changes neither precursor nor its local capacity.
    spectator = []
    for m in range(2, 9):
        n = m + 1
        rel = frozenset((i, m) for i in range(m))
        p, q = frozenset(range(m)), frozenset((0,))
        spectator.append(dict(m=m,
            global_full=(increment(n, rel, p), increment(n, rel, q)),
            global_reduced=(increment(m, frozenset(), p), increment(m, frozenset(), q)),
            local_full=(increment(n, rel, p, True), increment(n, rel, q, True)),
            rho_two_odds_full=F(2 ** (m - 1)), rho_two_odds_reduced=F(1)))

    # Literal current-maxima eligibility excludes shared-parent incomparable
    # births. This is loss of support, NOT a one-sided DGC violation.
    n = 4
    rel = frozenset((0, i) for i in (1, 2, 3))
    p, q = frozenset((0, 1, 2)), frozenset((0, 2, 3))
    frontier = dict(A_initial=frontier_legal(n, rel, p), B_initial=frontier_legal(n, rel, q),
                    B_after_A=frontier_legal(*append(n, rel, p), q),
                    A_after_B=frontier_legal(*append(n, rel, q), p),
                    ordinary_causet_endpoint_equal=square(n, rel, p, q)[1])
    chain_counts = []
    reachable = {(1, frozenset())}
    for _ in range(6):
        reachable = {append(n, rel, p) for n, rel in reachable for p in ideals(n, rel)
                     if frontier_legal(n, rel, p)}
        chain_counts.append(dict(states=len(reachable), widths=sorted({len(maximal(n, rel)) for n, rel in reachable}),
                                 all_chains=all(len(rel) == n * (n - 1) // 2 for n, rel in reachable)))

    # Flat raw rates on the full ideal domain already give a normalized-square
    # defect. Multiplying all outgoing rates by a state clock changes none of
    # the jump probabilities. Equal raw path products are therefore insufficient.
    root = (2, frozenset())
    root_partition = F(len(ideals(*root)))
    after_empty = F(len(ideals(*append(*root, frozenset()))))
    after_full = F(len(ideals(*append(*root, frozenset((0, 1))))))
    clock_scales = ((F(1), F(1), F(1)), (F(1, 7), F(13), F(3)),
                    (F(11), F(2, 5), F(19)))
    clock = dict(path_empty_then_full=1 / root_partition / after_empty,
                 path_full_then_empty=1 / root_partition / after_full,
                 raw_path_products=(F(1), F(1)),
                 rate_rescalings=clock_scales,
                 jump_probabilities=tuple(tuple(s / (s * z) for s, z in zip(scales, (root_partition, after_empty, after_full))) for scales in clock_scales))

    tests = {
        "D70_certificate_passes": upstream["all_tests_pass"],
        "earlier_Doob_local_capacity_and_geometry_insufficiency_certificates_pass": all(source["all_tests_pass"] for source in prior_sources.values()),
        "natural_poset_parent_census_is_1_1_2_7_40": list(parent_counts.values()) == [1, 1, 2, 7, 40],
        "all_fixed_precursor_squares_reach_identical_named_endpoints": counts["endpoint_failures"] == 0,
        "ambient_capacity_splits_into_precursor_capacity_and_outside_connectivity": counts["capacity_split_failures"] == 0,
        "geometric_global_rank_weights_are_raw_coboundaries": counts["global_geometric_raw_failures"] == 0,
        "nonlinear_global_rank_weights_fail_some_overlap_squares": counts["global_nonlinear_raw_failures"] > 0,
        "connected_parent_only_scan_misses_that_raw_obstruction": counts["connected_global_nonlinear_raw_failures"] == 0,
        "actual_disconnected_overlap_family_gives_f_r_f_0_equals_f_r_minus_1_f_1": all(row["global_increments"] == (row["r"] - 1, 1, 0, row["r"]) and row["same_endpoint"] for row in recurrence),
        "precursor_local_nonlinear_response_passes_raw_overlap_squares": counts["local_nonlinear_raw_failures"] == 0,
        "global_rank_response_has_exact_Bell_spectator_defects": counts["global_geometric_Bell_failures"] > 0,
        "spectator_family_forces_every_positive_global_rank_weight_to_equal_f_0": all(row["global_full"] == (row["m"] - 1, 0) and row["global_reduced"] == (0, 0) for row in spectator),
        "precursor_local_nonlinear_response_has_zero_Bell_ratio_defects": counts["local_nonlinear_Bell_failures"] == 0,
        "locality_does_not_make_local_raw_weights_a_normalized_growth_law": counts["local_nonlinear_normalized_failures"] > 0,
        "global_geometric_raw_flatness_does_not_survive_generic_row_normalization": counts["global_geometric_normalized_failures"] > 0,
        "maxima_only_overlap_loses_both_paths_not_one": frontier == dict(A_initial=True, B_initial=True, B_after_A=False, A_after_B=False, ordinary_causet_endpoint_equal=True),
        "nonempty_current_maxima_rule_grown_from_one_seed_remains_a_chain": all(row["states"] == 1 and row["widths"] == [1] and row["all_chains"] for row in chain_counts),
        "flat_all_ideal_normalized_paths_are_exactly_one_32_and_one_20": clock["path_empty_then_full"] == F(1, 32) and clock["path_full_then_empty"] == F(1, 20),
        "state_dependent_clock_rescaling_leaves_embedded_jump_probabilities_unchanged": len(set(clock["jump_probabilities"])) == 1,
    }
    data = dict(title="Overlapping capacity, locality and clock audit",
                verdict="NO PURE AMBIENT-CYCLE-RANK ROW KERNEL SATISFIES BOTH PRECURSOR BELL LOCALITY AND REFOLIATION ON THE FULL IDEAL DOMAIN: BELL FORCES CONSTANT WEIGHTS, AND THEIR NORMALIZED KERNEL FAILS. PRECURSOR-LOCAL RAW RESPONSES SURVIVE BUT NORMALIZED GROWTH REMAINS UNRESOLVED.",
                scope="Scalar positive weights on all finite down-set appends; Bell deletes old events outside the union of the compared precursors. No quantum-channel locality theorem or new dynamics is claimed.",
                census=counts, parent_counts=parent_counts, overlap_recurrence=recurrence,
                spectator_witnesses=spectator, maximal_front_control=frontier,
                singleton_seed_control=chain_counts, clock_control=clock,
                inherited_results={
                    "D48": "raw-weight normalization and Doob repair were already classified",
                    "C53": "the surviving precursor-local cost is the existing ell(I)=maxima(I)-components(I)",
                    "D52": "a finite budget of that local cost leaves chain and antichain extremes; not a new geometry selector",
                },
                classification="D71: exact scalar ambient-rank-only locality obstruction and support/clock audit; no new conditional law is adopted",
                tests=tests, all_tests_pass=all(tests.values()))
    (HERE / "support_overlap_capacity_locality_gate.json").write_text(json.dumps(encode(data), indent=2), encoding="utf-8")
    table = "\n".join(f"| {key} | {value} |" for key, value in counts.items())
    checks = "\n".join(f"| {key} | {'PASS' if val else 'FAIL'} |" for key, val in tests.items())
    report = f"""# Overlapping capacity, locality and clock audit

## Result

{data['verdict']}

This is a diagnostic, not an adopted law. The census exhausts all naturally
labelled parents with zero through four events and all unordered pairs of
their precursor ideals (including equal ideals for distinct twin births).

| census | count |
|---|---:|
{table}

## Exact witnesses

* A rooted two-leaf component plus an isolated event gives global cycle
  increments `(1,1)` versus `(0,2)` around the same append square. Hence raw
  weights must satisfy `f(1)^2=f(0)f(2)`. The r-leaf version proves
  `f(r)f(0)=f(r-1)f(1)`, selecting `f(k)=f(0)rho^k` within this ansatz.
* That selection fails the next check: two minimal events with an existing
  common top have a new parallel-top increment of one. Delete the old top,
  which is outside both compared precursors, and the increment becomes zero.
  Relative to a singleton-parent append, `rho=2` gives odds `2` versus `1`.
  The m-parent version forces `f(m-1)=f(0)` for every m: Bell permits only a
  constant *ambient-rank-only* positive response on this domain.
* Computing capacity inside the precursor avoids that outside-connectivity
  read. Even the nonlinear response `f(k)=1+k^2` passes every raw square and
  Bell-ratio check in the census. It does **not** pass normalized growth.
* Literal nonempty current-maxima-only eligibility removes both paths through
  overlapping parents; from one seed it generates only chains. This is an
  eligibility restriction, not a one-sided refoliation defect.
* With unit raw rates on all ideals of a two-event antichain, appending an
  empty-past event and a full-past event in opposite orders gives normalized
  path probabilities `1/32` and `1/20`. A state-dependent rescaling of the
  continuous-time clock cancels in every embedded jump probability and cannot
  repair this defect.

Together the Bell and flat-rate witnesses exclude every normalized kernel
`p(C,I)=f(k_global(C,I))/Z(C)` on the stated full domain. This does not exclude
a separately supplied covariant baseline kernel with a constant multiplier,
or general state-dependent operator effects.

## Premortem

| check | status | note |
|---|---|---|
| 1. Analytical test first | CLEAN | Small actual causets suffice; no simulation. |
| 2. Observable well-defined | FLAG | Ambient cycle increment is invariant but need not be available in the newborn's past. |
| 3. Smuggled assumptions | FLAG | Iterating current-maxima eligibility and treating raw rates as probabilities were not established. |
| 4. Physical vs algorithm | FLAG | A continuous-time clock does not remove embedded scheduler bias. |
| 5. Scale | CLEAN | The smallest Bell odds defect is 2 versus 1. |
| 6. Simplest alternative | CLEAN | Outside connectivity and row normalization explain the apparent effects. |
| 7. Falsifiability | CLEAN | Actual endpoints, raw squares, precursor deletion and normalized probabilities are compared exactly. |

The flags pause adoption of the proposed mechanism. This audit certifies the
failure and a narrower raw candidate; it does not select a replacement law.

## Prior-result audit

The surviving precursor-local capacity is **already C53**, not a new candidate.
D52 already proves that a budget of this resource leaves both chains and
antichains at every size. The normalized-kernel issue is already D48's
Doob/harmonic problem. The new contribution is the explicit ambient-rank Bell
obstruction and the overlap/eligibility audit, not a reopened scalar-capacity
programme or a newly derived clock.

## Checks

| check | result |
|---|---|
{checks}

Reproduce with `python working/support_overlap_capacity_locality_gate.py`.
"""
    (HERE / "support_overlap_capacity_locality_gate_result.md").write_text(report, encoding="utf-8")
    print(data["verdict"])
    print(json.dumps(encode(counts), indent=2))
    print(f"tests={sum(tests.values())}/{len(tests)}")
    if not all(tests.values()):
        raise SystemExit("overlap capacity/locality audit failed")


if __name__ == "__main__":
    main()
