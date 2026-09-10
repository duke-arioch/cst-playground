"""Experimental single-owner completion of C64; no adopted growth law.

Read c64_pending_context_process_specification.md for the conditional inputs.
One located boundary mark, one prepared arm, retry until join, then carry.
"""
from __future__ import annotations

from dataclasses import dataclass, replace
from functools import lru_cache
import hashlib
import itertools
import json
from pathlib import Path

import numpy as np

import support_occasional_observer_future_append_square_gate as c64

HERE = Path(__file__).resolve().parent
ID = np.eye(c64.DIMENSION, dtype=complex)
BASE = ("a", "b", *(f"t{i}" for i in c64.TOPS))
DEPTH = 4
TOL = 3e-12


@dataclass(frozen=True)
class Branch:
    elements: tuple[str, ...]
    relations: frozenset[tuple[str, str]]
    anchor_mark: int
    owner: str
    settled: bool
    record: int
    history: tuple[str, ...]
    operator: np.ndarray  # initial memory -> sole live memory at owner


def prepare(anchor, record, hazard, order=("o", "x")):
    elements = BASE
    relations = {(bottom, top) for bottom in ("a", "b") for top in BASE[2:]}
    for event in order:
        precursor = set(BASE) if event == "o" else {"a", "b", f"t{anchor}"}
        elements, relations = c64.append_event(elements, relations, event, precursor)
    return Branch(elements, frozenset(relations), anchor, "o", False, record, (),
                  c64.observation_kraus(hazard)[record])


def inclusive_past(branch, event):
    return {event} | {lower for lower, upper in branch.relations if upper == event}


@lru_cache(maxsize=None)
def roots(mechanism, anchor, record):
    if mechanism == "coherent":
        effect, _ = c64.coherent_geometry_effect(anchor)
        return c64.positive_square_root(ID - effect), c64.positive_square_root(effect)
    if mechanism != "feedback":
        raise ValueError("unknown mechanism")
    q = c64.Q_NO_RECORD if record == 0 else (
        c64.Q_IN if anchor in c64.SUPPORTS[record - 1] else c64.Q_OUT
    )
    return np.sqrt(1 - q) * ID, np.sqrt(q) * ID


def advance(branch, mechanism):
    if branch.anchor_mark not in c64.TOPS:
        raise AssertionError("missing located boundary mark")
    past = inclusive_past(branch, branch.owner)
    if not set(BASE).issubset(past) or "o" not in past:
        raise AssertionError("unavailable old support or observer record")
    if branch.settled != ("x" in past):
        raise AssertionError("question flag disagrees with causal relation")
    a, b = roots(mechanism, branch.anchor_mark, branch.record)
    options = (("carry", ID, True),) if branch.settled else (
        ("defer", a, False), ("join", b, True)
    )
    children = []
    for outcome, operator, settled in options:
        precursor = past | (inclusive_past(branch, "x") if outcome == "join" else set())
        event = f"v{len(branch.history) + 1}"
        elements, relations = c64.append_event(branch.elements, set(branch.relations), event, precursor)
        children.append(Branch(elements, frozenset(relations), branch.anchor_mark,
                               event, settled, branch.record, branch.history + (outcome,),
                               operator @ branch.operator))
    return children


def spectator(branch):
    elements, relations = c64.append_event(branch.elements, set(branch.relations), "z", {"a", "b"})
    # A separate one-dimensional inert system; does not consume live memory.
    return replace(branch, elements=elements, relations=frozenset(relations))


def evolve(branches, mechanism, depth):
    for _ in range(depth):
        branches = [child for branch in branches for child in advance(branch, mechanism)]
    return branches


def first_join(history):
    return history.index("join") + 1 if "join" in history else 0


def statistics(mechanism, hazard):
    vector = np.ones(c64.DIMENSION, dtype=complex) / np.sqrt(c64.DIMENSION)
    if mechanism == "coherent":
        effect, _ = c64.coherent_geometry_effect(0)
        rates, basis = np.linalg.eigh(effect)
        observed = c64.observation_channel(np.outer(vector, vector.conj()), hazard)
        mixture_weights = np.real(np.diag(basis.conj().T @ observed @ basis))
    else:
        rates = np.array([float((b.conj().T @ b)[0, 0].real)
                          for _, b in (roots(mechanism, 0, r) for r in range(16))])
        mixture_weights = np.array([float(np.linalg.norm(k @ vector) ** 2)
                                    for k in c64.observation_kraus(hazard)])
    geometric_mixture_residual = 0.0
    branches = [prepare(0, r, hazard) for r in range(c64.DIMENSION + 1)]
    rows = []
    completeness_residual = analytic_map_residual = source_match_residual = 0.0
    retention_ok = locality_ok = flag_ok = carry_ok = first_geometry_ok = True
    parent_completeness_residual = 0.0
    relation_counts = set()
    spectator_map_residual = 0.0
    spectator_square_ok = True
    for depth in range(1, DEPTH + 1):
        children = []
        for branch in branches:
            a, b = roots(mechanism, branch.anchor_mark, branch.record)
            parent_effect = ID if branch.settled else a.conj().T @ a + b.conj().T @ b
            parent_completeness_residual = max(parent_completeness_residual,
                c64.max_abs(parent_effect - ID))
            direct = advance(branch, mechanism)
            with_spectator = advance(spectator(branch), mechanism)
            for child, opposite in zip(direct, with_spectator):
                after_spectator = spectator(child)
                spectator_square_ok &= after_spectator.relations == opposite.relations
                spectator_square_ok &= after_spectator.history == opposite.history
                spectator_map_residual = max(spectator_map_residual,
                    c64.max_abs(after_spectator.operator - opposite.operator))
                retention_ok &= child.record == branch.record and child.anchor_mark == branch.anchor_mark
                retention_ok &= child.history[:-1] == branch.history and child.owner != branch.owner
                past = inclusive_past(child, child.owner) - {child.owner}
                locality_ok &= {branch.owner, "o", f"t{branch.anchor_mark}"}.issubset(past)
                flag_ok &= child.settled == (("x", child.owner) in child.relations)
                if branch.settled:
                    carry_ok &= len(direct) == 1 and child.history[-1] == "carry"
                    carry_ok &= c64.max_abs(child.operator - branch.operator) < TOL
                children.append(child)
        branches = children
        total_effect = sum((b.operator.conj().T @ b.operator for b in branches), np.zeros_like(ID))
        completeness_residual = max(completeness_residual, c64.max_abs(total_effect - ID))
        weights = {k: 0.0 for k in range(depth + 1)}
        for branch in branches:
            k = first_join(branch.history)
            weights[k] += float(np.linalg.norm(branch.operator @ vector) ** 2)
            a, b = roots(mechanism, branch.anchor_mark, branch.record)
            expected = (b @ np.linalg.matrix_power(a, k - 1) if k else np.linalg.matrix_power(a, depth))
            expected = expected @ c64.observation_kraus(hazard)[branch.record]
            analytic_map_residual = max(analytic_map_residual, c64.max_abs(branch.operator - expected))
            if depth == 1:
                reference = c64.actual_append_square(branch.anchor_mark, bool(k))
                rename = lambda event: "g" if event == "v1" else event
                first_geometry_ok &= {(rename(a), rename(b)) for a, b in branch.relations} == {
                    tuple(pair) for pair in reference["final_relations"]}
                output = (c64.coherent_global_output(vector, hazard, 0) if mechanism == "coherent"
                          else c64.feedback_global_output(vector, hazard, 0))
                source_match_residual = max(source_match_residual,
                    c64.max_abs(branch.operator @ vector - output[:, branch.record, int(k == 1)]))
        bound = (0.9 if mechanism == "coherent" else 0.8) ** depth
        for k, weight in weights.items():
            spectral = float(np.sum(mixture_weights * (
                rates * (1 - rates) ** (k - 1) if k else (1 - rates) ** depth)))
            geometric_mixture_residual = max(geometric_mixture_residual, abs(weight - spectral))
        rows.append({"depth": depth, "retained_branches": len(branches),
                     "first_join_weights_zero_means_pending": weights,
                     "pending_bound": bound, "pending_probability": weights[0]})
    relation_counts = sorted({len(branch.relations) for branch in branches})
    return {
        "mechanism": mechanism, "hazard": hazard, "rows": rows,
        "completeness_residual": completeness_residual,
        "parent_completeness_residual": parent_completeness_residual,
        "first_geometry_matches_C64": first_geometry_ok,
        "analytic_path_map_residual": analytic_map_residual,
        "geometry_only_geometric_mixture_residual": geometric_mixture_residual,
        "first_step_source_match_residual": source_match_residual,
        "record_context_and_unique_owner_retained": retention_ok,
        "controls_in_every_successor_precursor": locality_ok,
        "flags_match_geometry": flag_ok, "settled_channel_is_identity": carry_ok,
        "spectator_squares_close": spectator_square_ok,
        "spectator_map_residual": spectator_map_residual,
        "final_relation_counts": relation_counts,
    }


def symmetry_tests():
    anchor = 0
    base = evolve([prepare(anchor, 1, 0.5)], "coherent", 2)
    covariance_residual = 0.0
    geometry_ok = True
    for permutation in itertools.permutations(c64.TOPS):
        p = c64.permutation_matrix(permutation)
        transformed_support = tuple(sorted(permutation[j] for j in c64.SUPPORTS[0]))
        transformed_record = c64.SUPPORT_INDEX[transformed_support] + 1
        for record in range(c64.DIMENSION + 1):
            new_record = 0 if record == 0 else c64.SUPPORT_INDEX[
                tuple(sorted(permutation[j] for j in c64.SUPPORTS[record - 1]))] + 1
            for mechanism in ("coherent", "feedback"):
                old_roots = roots(mechanism, 0, record)
                new_roots = roots(mechanism, permutation[0], new_record)
                for old, new in zip(old_roots, new_roots):
                    covariance_residual = max(covariance_residual, c64.max_abs(p @ old @ p.T - new))
        mapped = evolve([prepare(permutation[0], transformed_record, 0.5)], "coherent", 2)
        def rename(event):
            return f"t{permutation[int(event[1:])]}" if event.startswith("t") else event
        for old, new in zip(base, mapped):
            geometry_ok &= {(rename(a), rename(b)) for a, b in old.relations} == set(new.relations)
            covariance_residual = max(covariance_residual, c64.max_abs(p @ old.operator @ p.T - new.operator))
    prep_ok = True
    for mechanism in ("coherent", "feedback"):
        for anchor in c64.TOPS:
            left = evolve([prepare(anchor, 0, 0.5, ("o", "x"))], mechanism, DEPTH)
            right = evolve([prepare(anchor, 0, 0.5, ("x", "o"))], mechanism, DEPTH)
            prep_ok &= all(a.relations == b.relations and a.history == b.history and
                           c64.max_abs(a.operator - b.operator) < TOL for a, b in zip(left, right))
    return {"permutations": 720, "branch_covariance_residual": covariance_residual,
            "marked_geometry_covariant": geometry_ok, "preparation_orders_agree": prep_ok}


def negative_controls():
    initial = prepare(0, 0, 0.5)
    linked = advance(initial, "coherent")[1]
    rejected = []
    for malformed in (replace(linked, settled=False), replace(initial, anchor_mark=-1)):
        try:
            advance(malformed, "coherent")
        except AssertionError:
            rejected.append(True)
        else:
            rejected.append(False)
    # Endpoint of C64's admitted epsilon interval: a true dark subspace.
    _, bridge = c64.coherent_geometry_effect(0)
    endpoint_effect = 0.5 * ID + 0.5 * bridge
    values, vectors = np.linalg.eigh(endpoint_effect)
    dark = vectors[:, 0]
    a = c64.positive_square_root(ID - endpoint_effect)
    dark_survival = float(np.linalg.norm(np.linalg.matrix_power(a, 16) @ dark) ** 2)
    return {"settled_question_reset_rejected": rejected[0], "missing_pointer_rejected": rejected[1],
            "endpoint_dark_effect_eigenvalue": float(values[0]),
            "endpoint_dark_survival_after_16": dark_survival}


def main():
    samples = [statistics(mechanism, hazard) for mechanism in ("coherent", "feedback")
               for hazard in c64.HAZARDS]
    symmetry = symmetry_tests()
    controls = negative_controls()
    source_path = HERE / "support_occasional_observer_future_append_square_gate.json"
    checks = {
        "source_certificate_passes": json.loads(source_path.read_text(encoding="utf-8"))["all_tests_pass"],
        "every_reachable_finite_cylinder_is_complete": all(s["completeness_residual"] < TOL for s in samples),
        "each_tested_parent_map_is_complete_on_full_live_memory": all(s["parent_completeness_residual"] < TOL for s in samples),
        "actual_path_maps_and_geometry_statistics_match_closed_form": all(s["analytic_path_map_residual"] < TOL and s["geometry_only_geometric_mixture_residual"] < TOL for s in samples),
        "first_response_matches_C64": all(s["first_step_source_match_residual"] < TOL for s in samples),
        "first_response_actual_causets_match_C64": all(s["first_geometry_matches_C64"] for s in samples),
        "records_context_and_single_memory_owner_are_retained": all(s["record_context_and_unique_owner_retained"] for s in samples),
        "every_response_has_causal_access_to_controls": all(s["controls_in_every_successor_precursor"] for s in samples),
        "question_state_matches_actual_causal_geometry": all(s["flags_match_geometry"] for s in samples),
        "settled_successors_carry_without_new_measurement": all(s["settled_channel_is_identity"] for s in samples),
        "all_record_outcomes_including_zero_weight_ones_are_retained": all(row["retained_branches"] == 16 * (row["depth"] + 1) for s in samples for row in s["rows"]),
        "first_join_histories_give_distinct_unlabeled_relation_counts": all(len(s["final_relation_counts"]) == DEPTH + 1 for s in samples),
        "declared_inert_spectator_squares_close_as_maps": all(s["spectator_squares_close"] and s["spectator_map_residual"] < TOL for s in samples),
        "marked_relabelings_are_covariant": symmetry["marked_geometry_covariant"] and symmetry["branch_covariance_residual"] < TOL,
        "preparation_refoliation_survives_successor_composition": symmetry["preparation_orders_agree"],
        "positive_witness_survival_obeys_operator_bound": all(row["pending_probability"] <= row["pending_bound"] + TOL for s in samples for row in s["rows"]),
        "reset_and_missing_pointer_controls_are_rejected": controls["settled_question_reset_rejected"] and controls["missing_pointer_rejected"],
        "dark_endpoint_blocks_universal_eventual_join_claim": abs(controls["endpoint_dark_effect_eigenvalue"]) < TOL and abs(controls["endpoint_dark_survival_after_16"] - 1) < TOL,
    }
    payload = {"status": "experimental conditional protocol, not adopted and not a new prediction ID",
               "specification": "c64_pending_context_process_specification.md",
               "source_certificate_sha256": hashlib.sha256(source_path.read_bytes()).hexdigest(),
               "implementation_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
               "depth": DEPTH, "samples": samples, "symmetry": symmetry,
               "negative_controls": controls, "checks": checks, "all_checks_pass": all(checks.values())}
    (HERE / "support_c64_pending_context_process.json").write_text(json.dumps(payload, indent=2), encoding="utf-8")
    print(f"Conditional process checks: {sum(checks.values())}/{len(checks)}")
    print(f"Worst completeness residual: {max(s['completeness_residual'] for s in samples):.3e}")
    for sample in samples:
        if sample["hazard"] == 0.5:
            print(sample["mechanism"], sample["rows"][-1])
    print(symmetry)
    print(controls)
    if not all(checks.values()):
        raise SystemExit("conditional process failed")


if __name__ == "__main__":
    main()
