"""Finite joint endpoint-weight feasibility, not an adopted infinite law."""
from collections import defaultdict
from fractions import Fraction as F
from functools import lru_cache
import itertools
import hashlib
import json
from pathlib import Path

import sympy as sp

import support_fresh_record_growth_update_audit as old

HERE = Path(__file__).resolve().parent
ROOT = old.PUBLISHED


@lru_cache(None)
def key(P):
    n = len(P)
    rel = old.shapes.relations(P)
    return n, min(sum(1 << (perm[u] * n + perm[v]) for u, v in rel)
                  for tail in itertools.permutations(range(3, n))
                  for perm in [tuple(range(3)) + tail])


class Union:
    def __init__(self, n):
        self.parent = list(range(n))

    def find(self, i):
        while self.parent[i] != i:
            self.parent[i] = self.parent[self.parent[i]]
            i = self.parent[i]
        return i

    def join(self, i, j):
        i, j = self.find(i), self.find(j)
        if i != j:
            self.parent[j] = i


def solve(depth):
    levels = {0: {ROOT}}
    reps = {key(ROOT): ROOT}
    edges = []
    for d in range(depth):
        children = {}
        for P in sorted(levels[d]):
            for J in old.a.downsets(P):
                C = P + (J,)
                children.setdefault(key(C), C)
                edges.append((key(P), key(C), J, old.kernel(P, J, old.P_OLD)))
        reps.update(children)
        levels[d + 1] = set(children.values())
    keys = list(reps)
    index = {k: i for i, k in enumerate(keys)}
    union = Union(len(keys))
    for parent, child, J, _ in edges:
        if not old.accessible(J):
            union.join(index[parent], index[child])
    components = sorted({union.find(i) for i in range(len(keys))})
    root_component = union.find(index[key(ROOT)])
    free_components = [c for c in components if c != root_component]
    column = {c: i for i, c in enumerate(free_components)}
    groups = {k: union.find(i) for k, i in index.items()}
    outgoing = defaultdict(list)
    for parent, child, J, weight in edges:
        outgoing[parent].append((child, J, weight))
    rows = []
    for parent, children in outgoing.items():
        row = [F(0)] * len(column)
        if groups[parent] in column:
            row[column[groups[parent]]] += 1
        for child, _, weight in children:
            if groups[child] in column:
                row[column[groups[child]]] -= weight
        if any(row):
            rows.append([sp.Rational(x.numerator, x.denominator) for x in row])
    matrix = sp.Matrix(rows) if rows else sp.zeros(0, len(column))
    null = matrix.nullspace()
    target = key(ROOT + (7, 7)) if depth >= 2 else None
    target_col = column.get(groups.get(target))
    moving = next((v for v in null if target_col is not None and v[target_col] != 0), None)
    witness = None
    if moving is not None:
        moving = moving / moving[target_col]
        maxabs = max(abs(v) for v in moving)
        epsilon = sp.Rational(1, 2) / maxabs
        def deviation(k):
            return moving[column[groups[k]]] if groups[k] in column else sp.Rational(0)
        witness = {k: F(1 + epsilon * deviation(k)) for k in keys}
    return {"depth": depth, "reps": reps, "levels": levels, "edges": edges,
            "outgoing": outgoing, "groups": groups, "columns": column,
            "matrix": matrix, "nullspace": null, "target_col": target_col,
            "witness": witness, "target_movable": moving is not None,
            "summary": {"depth_after_publication": depth,
                        "relative_endpoint_states": len(keys), "outside_identification_classes": len(components),
                        "harmonic_equations": matrix.rows, "free_deformation_dimension": len(null),
                        "first_internal_fork_deformation_exists": moving is not None}}


def main():
    results = []
    for depth in (1, 2, 3):
        result = solve(depth)
        results.append(result)
        print(result["summary"], flush=True)
        if result["witness"]:
            for P in (ROOT + (7,), ROOT + (7, 7), ROOT + (7, 15)):
                if key(P) in result["witness"]:
                    print(P, result["witness"][key(P)], flush=True)
    result = results[1]
    potential = result["witness"]
    assert potential is not None

    def updated(P, J):
        return old.kernel(P, J, old.P_OLD) * potential[key(P + (J,))] / potential[key(P)]

    normalization_failures = outside_failures = 0
    for parent, children in result["outgoing"].items():
        P = result["reps"][parent]
        normalization_failures += sum(updated(P, J) for _, J, _ in children) != 1
        for _, J, _ in children:
            if not old.accessible(J):
                outside_failures += updated(P, J) != old.kernel(P, J, old.P_OLD)
    squares = square_failures = native_failures = 0
    for I, J in itertools.product(old.a.downsets(ROOT), repeat=2):
        squares += 1
        left = updated(ROOT, I) * updated(ROOT + (I,), J)
        right = updated(ROOT, J) * updated(ROOT + (J,), I)
        square_failures += left != right
        C = old.shapes.lift(ROOT)
        X, Y = 63 | (I << 6), 63 | (J << 6)
        end1, end2 = C + (X, Y), C + (Y, X)
        N = len(C)
        perm = tuple(range(N)) + (N + 1, N)
        native_failures += old.shapes.relations(end1) != {(perm[u], perm[v]) for u, v in old.shapes.relations(end2)}
        d1 = len(old.a.hasse_edges(end1)) - len(old.a.hasse_edges(C))
        d2 = len(old.a.hasse_edges(end2)) - len(old.a.hasse_edges(C))
        native_failures += left / 9 ** d1 != right / 9 ** d2

    P = ROOT + (7,)
    full_odds = updated(P, 7) / updated(P, 0)
    reduced_odds = updated(ROOT, 7) / updated(ROOT, 0)
    baseline_pair = [old.kernel(P, J, old.P_OLD) for J in (7, 15)]
    feedback_pair = [updated(P, J) for J in (7, 15)]

    # Bell with the always-eligible outside base-only birth implies that the
    # multiplier for an inside precursor equals its full-precursor value on
    # the reduced parent. Normalization then determines those values
    # triangularly. Verify the induction on every represented state.
    forced = {}
    for k, P in sorted(results[2]["reps"].items()):
        full = (1 << len(P)) - 1
        subtotal = F(0)
        for J in old.a.downsets(P):
            if J == full:
                continue
            if old.accessible(J):
                Q, _ = old.prior.restrict(P, J)
                multiplier = forced[key(Q)]
            else:
                multiplier = F(1)
            subtotal += old.kernel(P, J, old.P_OLD) * multiplier
        forced[k] = (1 - subtotal) / old.kernel(P, full, old.P_OLD)

    # The exact finite harmonic witnesses have unchanged incoming publication
    # weights: F=1 before any descendant of the publisher has been born.
    publication_blind = all(potential[k] == 1 for k, P in result["reps"].items()
                            if not any(old.accessible(mask) for mask in P[3:]))
    publication = old.native_publication()
    positive_witnesses = []
    for r in results[1:]:
        weights = r["witness"]
        positive_witnesses.append(all(value > 0 for value in weights.values())
                                  and all(weights[k] == sum(prob * weights[child] for child, _, prob in children)
                                          for k, children in r["outgoing"].items()))
    source_path = HERE / "support_fresh_record_growth_update_audit.json"
    source = json.loads(source_path.read_text(encoding="utf-8"))
    checks = {
        "prior_splice_audit_certificate_passes": source["all_checks_pass"],
        "native_fresh_record_remains_a_complete_gauge_invariant_read": publication["copy_norm_residual"] < 3e-12 and publication["gauge_boundary_residual"] == 0,
        "one_step_has_no_nontrivial_joint_deformation": results[0]["summary"]["free_deformation_dimension"] == 0,
        "two_step_joint_harmonic_space_has_one_free_direction": result["summary"]["free_deformation_dimension"] == 1,
        "independent_two_and_three_step_witnesses_positive_and_harmonic": all(positive_witnesses),
        "chosen_joint_witness_normalizes_every_nonterminal_row": normalization_failures == 0,
        "every_outside_branch_probability_unchanged": outside_failures == 0,
        "all_25_independent_joint_squares_agree": square_failures == 0 and squares == 25,
        "actual_native_endpoint_and_positive_amplitude_squares_agree": native_failures == 0,
        "incoming_publication_likelihood_not_reweighted": publication_blind,
        "genuine_probability_transfer_between_internal_fork_and_chain": baseline_pair == [F(2, 9), F(1, 3)] and feedback_pair == [F(1, 3), F(2, 9)],
        "retained_record_Bell_condition_rejects_joint_witness": (full_odds, reduced_odds) == (F(27, 16), F(9, 8)),
        "Bell_and_blindness_induction_forces_all_multipliers_to_one": all(value == 1 for value in forced.values()),
    }
    payload = {"status": "finite joint feedback feasible without Bell; full previous contract fails; no adopted law",
               "source_certificate_sha256": hashlib.sha256(source_path.read_bytes()).hexdigest(),
               "horizon_summaries": [r["summary"] for r in results],
               "horizon_warning": "Two- and three-step witnesses are independently solved; no common all-depth process has been certified.",
               "two_step_weights": [{"future_past_masks": P, "F": str(potential[k])} for k, P in result["reps"].items()],
               "normalization_failures": normalization_failures, "outside_failures": outside_failures,
               "independent_squares": squares, "square_failures": square_failures,
               "native_square_failures": native_failures,
               "internal_fork_chain_probabilities": {"baseline": baseline_pair, "fresh_nonzero_record": feedback_pair},
               "retained_record_Bell_odds": {"with_omitted_descendant": full_odds, "after_deletion": reduced_odds},
               "triangular_induction_states": len(forced), "all_forced_multipliers_one": all(value == 1 for value in forced.values()),
               "checks": checks, "all_checks_pass": all(checks.values())}
    (HERE / "support_joint_record_geometry_feasibility_gate.json").write_text(json.dumps(payload, indent=2, default=old.prior.serialize), encoding="utf-8")
    print(f"Joint record/geometry diagnostic: {sum(checks.values())}/{len(checks)} checks")
    print("Mixed square failures:", square_failures, "Bell odds:", full_odds, reduced_odds)
    print("Induction states:", len(forced))
    for name, passed in checks.items():
        if not passed:
            print("FAILED:", name)
    if not all(checks.values()):
        raise SystemExit("joint feasibility diagnostic failed")


if __name__ == "__main__":
    main()
