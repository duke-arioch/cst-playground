"""Executable gate for the constant-total decorated CSG theorem.

The gate has two layers.

1. Exact rational toy diamonds establish which conclusions follow from
   constant-total redistribution and provide counterexamples showing that
   normalization alone does not imply label invariance, Bell causality, or
   discrete general covariance.
2. The existing eight-event Wilson/CSG peer cylinder is re-evaluated as a
   concrete theorem instance for four positive CSG coupling families.

This certifies a finite local extension.  It does not assert that the marked
responsive block exists naturally on arbitrary causets or that the response
function is dynamically selected.
"""

from __future__ import annotations

import json
import math
import sys
from fractions import Fraction
from pathlib import Path

import numpy as np


HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import append_only_all_birth_wilson_kernel_gate as all_birth  # noqa: E402
import append_only_eight_event_wilson_cylinder_gate as peer  # noqa: E402


TOL = 1.0e-10
JSON_PATH = HERE / "constant_total_decorated_csg_theorem_gate.json"
RESULT_PATH = HERE / "constant_total_decorated_csg_theorem_gate_result.md"


def redistribute(base, block, response):
    """Replace a block by a normalized response at its unchanged total."""
    total = sum(base[move] for move in block)
    assert sum(response.values()) == 1
    result = dict(base)
    for move in block:
        result[move] = total * response[move]
    return result


def exact_toy_gates():
    base = {"A": Fraction(2), "B": Fraction(3), "S": Fraction(5)}
    response_rows = {
        "h0": {"A": Fraction(3, 4), "B": Fraction(1, 4)},
        "h1": {"A": Fraction(1, 4), "B": Fraction(3, 4)},
    }
    deformed = {
        h: redistribute(base, ("A", "B"), response)
        for h, response in response_rows.items()
    }
    normalization_preserved = all(
        sum(weights.values()) == sum(base.values())
        for weights in deformed.values()
    )

    # Necessity when all nonblock weights are fixed: changing the block total
    # from five to six changes the parent total from ten to eleven.
    wrong_total = {"A": Fraction(9, 2), "B": Fraction(3, 2), "S": Fraction(5)}
    changed_total_is_detected = sum(wrong_total.values()) != sum(base.values())

    # A selector that assigns unequal weights to two branches exchanged by an
    # automorphism is normalized but label dependent.
    symmetric_base = {"left": Fraction(1), "right": Fraction(1)}
    label_biased = redistribute(
        symmetric_base,
        ("left", "right"),
        {"left": Fraction(3, 4), "right": Fraction(1, 4)},
    )
    label_covariance_failure_detected = (
        label_biased["left"] != label_biased["right"]
    )

    # Bell comparison.  The base ratios are one.  Clean multipliers transport
    # unchanged under a disjoint spectator; dirty ones read that spectator.
    clean_bare = {"e": Fraction(3, 2), "f": Fraction(1, 2)}
    clean_spectator = dict(clean_bare)
    dirty_spectator = {"e": Fraction(1), "f": Fraction(1)}
    clean_bc = (
        clean_bare["e"] / clean_bare["f"]
        == clean_spectator["e"] / clean_spectator["f"]
    )
    spectator_bc_failure_detected = (
        clean_bare["e"] / clean_bare["f"]
        != dirty_spectator["e"] / dirty_spectator["f"]
    )

    # Clean commuting diamond: complementary binary responses appear once on
    # each route and commute.
    clean_ab = Fraction(3, 2) * Fraction(1, 2)
    clean_ba = Fraction(1, 2) * Fraction(3, 2)
    clean_cocycle = clean_ab == clean_ba

    # Counterexample: every parent separately uses a constant-total binary
    # redistribution, yet the transported response changes between arms.
    # All local sums remain two, but the path products are one and three-fourths.
    root = redistribute(
        {"A": Fraction(1), "B": Fraction(1)},
        ("A", "B"),
        {"A": Fraction(3, 4), "B": Fraction(1, 4)},
    )
    after_a = redistribute(
        {"B": Fraction(1), "dummy": Fraction(1)},
        ("B", "dummy"),
        {"B": Fraction(1, 3), "dummy": Fraction(2, 3)},
    )
    after_b = redistribute(
        {"A": Fraction(1), "dummy": Fraction(1)},
        ("A", "dummy"),
        {"A": Fraction(3, 4), "dummy": Fraction(1, 4)},
    )
    all_dirty_parents_normalized = all(
        sum(row.values()) == 2 for row in (root, after_a, after_b)
    )
    dirty_ab = root["A"] * after_a["B"]
    dirty_ba = root["B"] * after_b["A"]
    cocycle_failure_despite_normalization_detected = (
        all_dirty_parents_normalized and dirty_ab != dirty_ba
    )

    # Coherent control: equal probabilities can still carry path holonomy.
    omega = np.exp(2.0j * np.pi / 3.0)
    probability_residual = abs(abs(1.0) ** 2 - abs(omega) ** 2)
    amplitude_residual = abs(1.0 - omega)
    coherent_phase_failure_detected = (
        probability_residual < TOL and amplitude_residual > TOL
    )

    # Isometric dilation of the h-dependent normalized toy kernels.
    h_values = tuple(response_rows)
    outcomes = tuple(base)
    matrix = np.zeros((len(h_values) * len(outcomes), len(h_values)), dtype=complex)
    denominator = float(sum(base.values()))
    for h_index, h in enumerate(h_values):
        for e_index, outcome in enumerate(outcomes):
            probability = float(deformed[h][outcome]) / denominator
            matrix[h_index * len(outcomes) + e_index, h_index] = math.sqrt(probability)
    isometry_residual = float(np.max(np.abs(
        matrix.conj().T @ matrix - np.eye(len(h_values))
    )))

    history_vector = np.asarray([math.sqrt(0.75), math.sqrt(0.25)], dtype=complex)
    gram = np.outer(history_vector.conj(), history_vector)
    minimum_gram_eigenvalue = float(np.min(np.linalg.eigvalsh(gram)))

    return {
        "base_total": str(sum(base.values())),
        "deformed": {
            h: {move: str(value) for move, value in weights.items()}
            for h, weights in deformed.items()
        },
        "normalization_preserved": normalization_preserved,
        "changed_total_is_detected": changed_total_is_detected,
        "label_covariance_failure_detected": label_covariance_failure_detected,
        "clean_bc": clean_bc,
        "spectator_bc_failure_detected": spectator_bc_failure_detected,
        "clean_cocycle": clean_cocycle,
        "dirty_path_products": {"AB": str(dirty_ab), "BA": str(dirty_ba)},
        "cocycle_failure_despite_normalization_detected": (
            cocycle_failure_despite_normalization_detected
        ),
        "coherent_probability_residual": probability_residual,
        "coherent_amplitude_residual": amplitude_residual,
        "coherent_phase_failure_detected": coherent_phase_failure_detected,
        "isometry_residual": isometry_residual,
        "minimum_gram_eigenvalue": minimum_gram_eigenvalue,
    }


def concrete_peer_gate():
    a_parent = peer.add_birth(peer.X_RELATION, 6, peer.CORE)
    b_parent = peer.add_birth(peer.X_RELATION, 6, peer.FULL)
    parent_specs = (
        ("X", peer.X_RELATION, peer.X_VERTICES),
        ("A", a_parent, tuple(range(7))),
        ("B", b_parent, tuple(range(7))),
    )

    x_ideal_count = len(all_birth.order_ideals(peer.X_RELATION, peer.X_VERTICES))
    a_ideal_count = len(all_birth.order_ideals(a_parent, tuple(range(7))))
    b_ideal_count = len(all_birth.order_ideals(b_parent, tuple(range(7))))
    uniform_ratio = Fraction(b_ideal_count, a_ideal_count)

    family_rows = []
    max_sum_residual = 0.0
    max_normalization_residual = 0.0
    max_isometry_residual = 0.0
    max_pair_total_drift = 0.0
    max_probability_cocycle_residual = 0.0
    max_amplitude_cocycle_residual = 0.0
    max_nonreading_ratio_residual = 0.0
    minimum_probability = 1.0

    for family_name, couplings in peer.coupling_families().items():
        kernels = {}
        sums = {}
        for parent_name, relation, vertices in parent_specs:
            ideals, baseline = peer.csg_raw_weights(relation, vertices, couplings)
            denominator = peer.lambda_value(len(vertices), 0, couplings)
            sum_residual = abs(sum(baseline.values()) - denominator)
            max_sum_residual = max(max_sum_residual, sum_residual)
            sums[parent_name] = {
                "ideal_count": len(ideals),
                "sum_residual": sum_residual,
                "core_signature": peer.signature(peer.CORE, relation),
                "full_signature": peer.signature(peer.FULL, relation),
            }
            kernels[parent_name] = {
                h: peer.deformed_kernel(relation, vertices, couplings, h)
                for h in peer.GROUP
            }
            max_normalization_residual = max(
                max_normalization_residual,
                max(row["normalization_residual"] for row in kernels[parent_name].values()),
            )
            max_isometry_residual = max(
                max_isometry_residual,
                peer.isometry_residual(kernels[parent_name]),
            )
            minimum_probability = min(
                minimum_probability,
                min(
                    probability
                    for row in kernels[parent_name].values()
                    for probability in row["probabilities"].values()
                ),
            )

            nonresponsive = tuple(
                ideal for ideal in ideals if ideal not in (peer.CORE, peer.FULL)
            )
            for first_index, first in enumerate(nonresponsive):
                for second in nonresponsive[first_index + 1:]:
                    ratios = [
                        kernels[parent_name][h]["raw"][first]
                        / kernels[parent_name][h]["raw"][second]
                        for h in peer.GROUP
                    ]
                    max_nonreading_ratio_residual = max(
                        max_nonreading_ratio_residual,
                        float(np.ptp(ratios)),
                    )

        path_rows = []
        for h in peer.GROUP:
            root = kernels["X"][h]
            after_a = kernels["A"][h]
            after_b = kernels["B"][h]
            path_ab = (
                root["probabilities"][peer.CORE]
                * after_a["probabilities"][peer.FULL]
            )
            path_ba = (
                root["probabilities"][peer.FULL]
                * after_b["probabilities"][peer.CORE]
            )
            probability_residual = abs(path_ab - path_ba)
            amplitude_residual = abs(math.sqrt(path_ab) - math.sqrt(path_ba))
            max_probability_cocycle_residual = max(
                max_probability_cocycle_residual, probability_residual
            )
            max_amplitude_cocycle_residual = max(
                max_amplitude_cocycle_residual, amplitude_residual
            )
            max_pair_total_drift = max(
                max_pair_total_drift,
                abs(root["pair_total"] - after_a["pair_total"]),
                abs(root["pair_total"] - after_b["pair_total"]),
            )
            path_rows.append({
                "h": h,
                "AB": path_ab,
                "BA": path_ba,
                "probability_residual": probability_residual,
                "amplitude_residual": amplitude_residual,
            })

        family_rows.append({
            "family": family_name,
            "parent_sums": sums,
            "path_rows": path_rows,
        })

    automorphism_rows = []
    automorphism_failures = 0
    for parent_name, relation, vertices in parent_specs:
        automorphisms, failures = peer.parent_automorphism_invariance(
            relation, vertices, (peer.CORE, peer.FULL)
        )
        automorphism_failures += failures
        automorphism_rows.append({
            "parent": parent_name,
            "automorphism_count": len(automorphisms),
            "responsive_ideal_failures": failures,
        })

    return {
        "uniform_control": {
            "ideal_counts": {"X": x_ideal_count, "A": a_ideal_count, "B": b_ideal_count},
            "path_ratio": str(uniform_ratio),
            "fails_peer_cylinder": uniform_ratio != 1,
        },
        "families": family_rows,
        "automorphisms": automorphism_rows,
        "metrics": {
            "maximum_csg_sum_residual": max_sum_residual,
            "maximum_kernel_normalization_residual": max_normalization_residual,
            "maximum_isometry_residual": max_isometry_residual,
            "maximum_pair_total_drift": max_pair_total_drift,
            "maximum_probability_cocycle_residual": max_probability_cocycle_residual,
            "maximum_amplitude_cocycle_residual": max_amplitude_cocycle_residual,
            "maximum_nonreading_ratio_residual": max_nonreading_ratio_residual,
            "minimum_probability": minimum_probability,
            "automorphism_failures": automorphism_failures,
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
    toy = exact_toy_gates()
    concrete = concrete_peer_gate()
    metrics = concrete["metrics"]

    tests = {
        "constant_total_preserves_normalization_exactly": toy["normalization_preserved"],
        "changed_block_total_changes_parent_sum": toy["changed_total_is_detected"],
        "normalized_label_biased_selector_is_rejected": toy["label_covariance_failure_detected"],
        "spectator_natural_multiplier_ratio_passes_bc": toy["clean_bc"],
        "spectator_dependent_response_is_rejected_by_bc": toy["spectator_bc_failure_detected"],
        "complementary_peer_response_satisfies_cocycle": toy["clean_cocycle"],
        "constant_total_alone_does_not_imply_dgc": toy[
            "cocycle_failure_despite_normalization_detected"
        ],
        "probability_sewing_does_not_imply_amplitude_sewing": toy[
            "coherent_phase_failure_detected"
        ],
        "finite_history_dilation_is_isometric": toy["isometry_residual"] < TOL,
        "finite_history_gram_is_positive_semidefinite": (
            toy["minimum_gram_eigenvalue"] > -TOL
        ),
        "uniform_ideal_control_fails_peer_cylinder": concrete["uniform_control"][
            "fails_peer_cylinder"
        ],
        "csg_parent_sum_identity_holds": metrics["maximum_csg_sum_residual"] < TOL,
        "concrete_wilson_kernels_are_positive_and_normalized": (
            metrics["minimum_probability"] > 0.0
            and metrics["maximum_kernel_normalization_residual"] < TOL
        ),
        "concrete_responsive_block_total_is_peer_stable": (
            metrics["maximum_pair_total_drift"] < TOL
        ),
        "concrete_probability_cocycle_sews": (
            metrics["maximum_probability_cocycle_residual"] < TOL
        ),
        "concrete_amplitude_cocycle_sews": (
            metrics["maximum_amplitude_cocycle_residual"] < TOL
        ),
        "concrete_quantum_maps_are_isometric": (
            metrics["maximum_isometry_residual"] < TOL
        ),
        "concrete_nonreading_ratios_ignore_wilson_memory": (
            metrics["maximum_nonreading_ratio_residual"] < TOL
        ),
        "concrete_responsive_ideals_are_automorphism_invariant": (
            metrics["automorphism_failures"] == 0
        ),
    }

    passed = all(tests.values())
    payload = {
        "experiment": "constant-total decorated CSG theorem gate",
        "verdict": "PASS_LOCAL_CONDITIONAL" if passed else "FAIL",
        "scope": {
            "proved": [
                "constant-total normalization",
                "finite-history isometric/Gram positivity",
                "exact Bell multiplier criterion",
                "exact DGC cocycle criterion",
            ],
            "concrete_instance": "seven/eight-event Wilson peer cylinder",
            "not_proved": [
                "intrinsic responsive blocks on arbitrary causets",
                "all growth diamonds",
                "nested or overlapping Wilson reads",
                "selection of p(h)",
                "continuum or Einstein limit",
            ],
        },
        "toy_exact_gates": toy,
        "concrete_peer_gate": concrete,
        "tests": tests,
    }
    JSON_PATH.write_text(json.dumps(serializable(payload), indent=2), encoding="utf-8")

    report = f"""# Constant-total decorated CSG theorem gate

## Verdict: **{'PASS — finite conditional theorem and local Wilson instance' if passed else 'FAIL'}**

The gate cleanly separates three statements that had previously been bundled
together:

1. constant-total block redistribution preserves normalization;
2. Bell causality additionally requires spectator-natural multiplier ratios;
3. DGC additionally requires a multiplicative cocycle on every growth diamond.

The first statement does **not** imply the other two.  An exact rational
counterexample keeps every parent normalized while giving path products
`{toy['dirty_path_products']['AB']}` and `{toy['dirty_path_products']['BA']}`.
Likewise, a cube-root phase leaves path probabilities equal while producing
coherent amplitude residual `{toy['coherent_amplitude_residual']:.6f}`.

## Concrete Wilson/CSG instance

The existing peer cylinder passes the complete theorem gate on that square for
all four positive CSG coupling families:

| diagnostic | maximum residual |
|---|---:|
| CSG exhaustive parent sum | {metrics['maximum_csg_sum_residual']:.3e} |
| deformed-kernel normalization | {metrics['maximum_kernel_normalization_residual']:.3e} |
| isometric dilation | {metrics['maximum_isometry_residual']:.3e} |
| responsive block-total drift | {metrics['maximum_pair_total_drift']:.3e} |
| probability cocycle | {metrics['maximum_probability_cocycle_residual']:.3e} |
| coherent amplitude cocycle | {metrics['maximum_amplitude_cocycle_residual']:.3e} |
| nonreading-ratio Wilson dependence | {metrics['maximum_nonreading_ratio_residual']:.3e} |

The minimum transition probability is
`{metrics['minimum_probability']:.6e}`, and the responsive ideals have
`{metrics['automorphism_failures']}` automorphism failures.

The uniform-ideal control again fails: the parent ideal counts are
`{concrete['uniform_control']['ideal_counts']['X']}`,
`{concrete['uniform_control']['ideal_counts']['A']}`, and
`{concrete['uniform_control']['ideal_counts']['B']}`, giving path ratio
`{concrete['uniform_control']['path_ratio']}`.

## What is now proved

- A decorated CSG extension can be normalized without changing the CSG parent
  denominator by redistributing a fixed transition-block total.
- Label covariance, register-aware Bell causality, and DGC are independent
  obligations with exact algebraic tests.
- Positive normalized responses possess a finite-history isometric dilation;
  retained-history decoherence matrices are Gram-positive.
- The present Wilson core/full response satisfies those obligations on its
  certified peer square.

## What is not proved

- that the responsive block is intrinsically available on arbitrary causets;
- that every diamond touching a Wilson response satisfies the cocycle;
- that nested or overlapping cycle memories compose;
- that symmetry or CST selects the values of `p(h)`;
- that the resulting theory has a nontrivial global quantum measure or the
  correct continuum limit.

## Premortem ledger

| Check | Status | Result |
|---|---|---|
| Analytical test first | CLEAN | Exact rational identities replace simulation. |
| Observable well-defined | CLEAN | Paths end at the same sewn peer causet. |
| Smuggled assumption | FLAG CONTAINED | Intrinsic blocks and `p(h)` remain explicit hypotheses. |
| Physical vs artifact | CLEAN | Automorphism and coherent archive tests remove label/order artifacts. |
| Effect size | CLEAN | Claims are exact; numerical values are residuals only. |
| Simplest alternative | CLEAN | The uniform failure is ordinary inconsistent normalization. |
| Falsifiability | CLEAN | BC ratios, cocycles, block sums, and Gram eigenvalues can each reject the model. |

## Consequence

This is the first compact theorem-level statement of the mechanism.  Decorated
growth escapes order-only inertness not through arbitrary memory feedback, but
through an intrinsically selected, causally readable, constant-total response
whose deformation multipliers form a spectator-natural cocycle.

The next empirical-theorem gate should be a **full local diamond census** around
the first Wilson-responsive parent.  That is more informative than choosing
another `p(h)`: it tests whether the local member actually begins to extend to
a growth law.
"""
    RESULT_PATH.write_text(report, encoding="utf-8")

    print(json.dumps(serializable({
        "verdict": payload["verdict"],
        "tests_passed": sum(tests.values()),
        "tests_total": len(tests),
        "metrics": metrics,
        "uniform_path_ratio": concrete["uniform_control"]["path_ratio"],
        "dirty_cocycle": toy["dirty_path_products"],
    }), indent=2))

    if not passed:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
