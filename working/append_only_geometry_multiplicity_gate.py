"""Geometry-multiplicity gate for the append-only Hesse boundary architecture.

Two nonisomorphic three-event fillings carry the same closed three-top boundary
ledger.  The gate asks whether the already-derived closure and terminal Hesse
operators produce an operational off-diagonal between the fillings, and whether
that conclusion survives one neutral append.

The comparison with a coherent geometry eraser is a control, not an adopted
mechanism.  It exposes the unselected U(2) multiplicity freedom explicitly.
"""

from __future__ import annotations

import itertools
import json
import sys
from pathlib import Path

import numpy as np


HERE = Path(__file__).resolve().parent
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))

from append_only_hesse_cech_descent_gate import (  # noqa: E402
    closed_histories,
    hesse_frame,
    quotient_fold,
    top_action,
)


TOL = 1.0e-10
JSON_PATH = HERE / "append_only_geometry_multiplicity_gate.json"
RESULT_PATH = HERE / "append_only_geometry_multiplicity_gate_result.md"


def transitive_closure(size: int, covers: set[tuple[int, int]]):
    relation = set(covers)
    changed = True
    while changed:
        changed = False
        for first, middle in tuple(relation):
            for left, last in tuple(relation):
                if middle == left and (first, last) not in relation:
                    relation.add((first, last))
                    changed = True
    return frozenset(relation)


def rank_profile(size: int, relation):
    ranks = []
    for event in range(size):
        predecessors = [a for a, b in relation if b == event]
        rank = 0
        frontier = set(predecessors)
        while frontier:
            rank += 1
            frontier = {
                a for a, b in relation if b in frontier
            }
        ranks.append(rank)
    return tuple(sorted(ranks))


def isomorphic(size: int, first, second) -> bool:
    for permutation in itertools.permutations(range(size)):
        mapped = {(permutation[a], permutation[b]) for a, b in first}
        if mapped == set(second):
            return True
    return False


def canonical_induced(relation, vertices):
    best = None
    for ordering in itertools.permutations(vertices):
        new_index = {old: new for new, old in enumerate(ordering)}
        key = tuple(sorted(
            (new_index[first], new_index[second])
            for first, second in relation
            if first in new_index and second in new_index
        ))
        if best is None or key < best:
            best = key
    return best


def maximal_elements(relation, vertices):
    return tuple(
        event for event in vertices
        if not any(
            first == event and second in vertices
            for first, second in relation
        )
    )


def deletion_stem_keys(relation, vertices, depth):
    if depth == 0:
        return {canonical_induced(relation, vertices)}
    out = set()
    for maximal in maximal_elements(relation, vertices):
        reduced = tuple(event for event in vertices if event != maximal)
        out.update(deletion_stem_keys(relation, reduced, depth - 1))
    return out


def deletion_stem_paths(relation, vertices, depth, removed=()):
    if depth == 0:
        return {canonical_induced(relation, vertices): removed}
    out = {}
    for maximal in maximal_elements(relation, vertices):
        reduced = tuple(event for event in vertices if event != maximal)
        for key, path in deletion_stem_paths(
            relation, reduced, depth - 1, removed + (maximal,)
        ).items():
            out.setdefault(key, path)
    return out


def naturally_labelled_posets(size):
    pairs = tuple(itertools.combinations(range(size), 2))
    for mask in range(1 << len(pairs)):
        candidate = {
            pair for index, pair in enumerate(pairs) if mask & (1 << index)
        }
        closed = transitive_closure(size, candidate)
        if closed == frozenset(candidate):
            yield closed


def common_future_census(chain, vee):
    chain_key = canonical_induced(chain, tuple(range(3)))
    vee_key = canonical_induced(vee, tuple(range(3)))
    rows = []
    witnesses = []
    for size in (4, 5):
        depth = size - 3
        labelled = 0
        common_canonical = set()
        first_witness = None
        for relation in naturally_labelled_posets(size):
            labelled += 1
            keys = deletion_stem_keys(
                relation, tuple(range(size)), depth
            )
            if chain_key in keys and vee_key in keys:
                common_canonical.add(
                    canonical_induced(relation, tuple(range(size)))
                )
                if first_witness is None:
                    paths = deletion_stem_paths(
                        relation, tuple(range(size)), depth
                    )
                    first_witness = {
                        "relations": tuple(sorted(relation)),
                        "chain_deletion_path": paths[chain_key],
                        "vee_deletion_path": paths[vee_key],
                    }
        rows.append({
            "size": size,
            "append_depth": depth,
            "naturally_labelled_posets": labelled,
            "unlabelled_common_futures": len(common_canonical),
        })
        witnesses.append(first_witness)
    return {
        "rows": rows,
        "first_five_event_witness": witnesses[1],
    }


def append_universal_top(size: int, relation):
    new = size
    covers = set(relation) | {(old, new) for old in range(size)}
    return transitive_closure(size + 1, covers)


def block_history_kernel(effect, state, geometry_probabilities):
    diagonal_state = np.diag(state)
    boundary_kernel = diagonal_state.conj() @ effect @ diagonal_state
    return np.kron(np.diag(geometry_probabilities), boundary_kernel)


def coarse_geometry(kernel, boundary_dimension):
    geometry_dimension = kernel.shape[0] // boundary_dimension
    out = np.zeros((geometry_dimension, geometry_dimension), dtype=complex)
    for first in range(geometry_dimension):
        for second in range(geometry_dimension):
            block = kernel[
                first * boundary_dimension:(first + 1) * boundary_dimension,
                second * boundary_dimension:(second + 1) * boundary_dimension,
            ]
            out[first, second] = np.sum(block)
    return out


def probability(kernel):
    return float(np.real_if_close(np.sum(kernel)))


def minimum_eigenvalue(matrix):
    return float(np.linalg.eigvalsh((matrix + matrix.conj().T) / 2.0).min())


def cylinder_coarse_matrix(history_dimension: int, spectator_dimension: int):
    matrix = np.zeros(
        (history_dimension, history_dimension * spectator_dimension),
        dtype=complex,
    )
    for history in range(history_dimension):
        for spectator in range(spectator_dimension):
            matrix[history, history * spectator_dimension + spectator] = 1.0
    return matrix


def main() -> None:
    # Two nonisomorphic fillings with the same one-point future boundary.
    chain = transitive_closure(3, {(0, 1), (1, 2)})
    vee = transitive_closure(3, {(0, 2), (1, 2)})
    chain_extended = append_universal_top(3, chain)
    vee_extended = append_universal_top(3, vee)
    geometry = {
        "chain": {
            "relations": len(chain),
            "rank_profile": rank_profile(3, chain),
        },
        "vee": {
            "relations": len(vee),
            "rank_profile": rank_profile(3, vee),
        },
        "isomorphic": isomorphic(3, chain, vee),
        "one_append_isomorphic": isomorphic(4, chain_extended, vee_extended),
    }
    common_futures = common_future_census(chain, vee)

    # Already-derived closed ledger and terminal Hesse quotient.
    labels, _hesse_states, comparison, _parity = hesse_frame()
    histories = closed_histories(labels)
    fold, quotient_labels = quotient_fold(histories, labels)
    terminal_map = comparison @ fold
    hesse_effect = terminal_map.conj().T @ terminal_map
    complement_effect = np.eye(len(histories), dtype=complex) - hesse_effect
    effect_completeness = float(np.max(np.abs(
        hesse_effect + complement_effect - np.eye(len(histories))
    )))

    # The aggregate-controlled append construction prepares this state in every
    # birth order.  It is deliberately not changed for the two fillings.
    boundary_state = np.ones(len(histories), dtype=complex) / 9.0
    geometry_probabilities = np.asarray((0.5, 0.5), dtype=float)
    effects = {
        "Hesse": hesse_effect,
        "complement": complement_effect,
    }

    retained = {}
    retained_kernels = {}
    for name, effect in effects.items():
        kernel = block_history_kernel(
            effect, boundary_state, geometry_probabilities
        )
        retained_kernels[name] = kernel
        coarse = coarse_geometry(kernel, len(histories))
        coherent_probability = probability(kernel)
        diagonal_baseline = float(np.real(np.sum(
            np.diag(effect) * np.abs(boundary_state) ** 2
        )))
        retained[name] = {
            "probability": coherent_probability,
            "minimum_eigenvalue": minimum_eigenvalue(kernel),
            "geometry_coarse_matrix_real": np.real(coarse).tolist(),
            "geometry_coarse_matrix_imag": np.imag(coarse).tolist(),
            "maximum_geometry_off_diagonal": float(np.max(np.abs(
                coarse - np.diag(np.diag(coarse))
            ))),
            "boundary_diagonal_baseline": diagonal_baseline,
            "within_geometry_boundary_interference": (
                coherent_probability - diagonal_baseline
            ),
        }

    total_probability = sum(row["probability"] for row in retained.values())
    minimum_strong_positivity = min(
        row["minimum_eigenvalue"] for row in retained.values()
    )

    # The boundary algebra acts identically on both fillings.  Check that its
    # commutant contains all four matrix units on the geometry multiplicity.
    geometry_matrix_units = []
    for row in range(2):
        for column in range(2):
            unit = np.zeros((2, 2), dtype=complex)
            unit[row, column] = 1.0
            geometry_matrix_units.append(unit)
    multiplicity_commutator = 0.0
    for effect in effects.values():
        physical = np.kron(np.eye(2), effect)
        for unit in geometry_matrix_units:
            multiplicity = np.kron(unit, np.eye(len(histories)))
            multiplicity_commutator = max(
                multiplicity_commutator,
                float(np.max(np.abs(
                    physical @ multiplicity - multiplicity @ physical
                ))),
            )

    # Top covariance remains purely on the boundary factor and hence cannot
    # break the geometry multiplicity.
    top_covariance_residual = 0.0
    for permutation in itertools.permutations(range(3)):
        action = top_action(histories, permutation)
        for effect in effects.values():
            top_covariance_residual = max(
                top_covariance_residual,
                float(np.max(np.abs(action.conj().T @ effect @ action - effect))),
            )

    # One boundary-neutral append: retain its three-valued orthogonal record.
    spectator_probabilities = np.asarray((0.2, 0.3, 0.5), dtype=float)
    spectator_kernel = np.diag(spectator_probabilities)
    cylinder_residual = 0.0
    cylinder_minimum_eigenvalue = float("inf")
    cylinder_probability_residual = 0.0
    for name, kernel in retained_kernels.items():
        extended = np.kron(kernel, spectator_kernel)
        coarse = cylinder_coarse_matrix(kernel.shape[0], 3)
        pulled = coarse @ extended @ coarse.conj().T
        cylinder_residual = max(
            cylinder_residual, float(np.max(np.abs(pulled - kernel)))
        )
        cylinder_minimum_eigenvalue = min(
            cylinder_minimum_eigenvalue, minimum_eigenvalue(extended)
        )
        cylinder_probability_residual = max(
            cylinder_probability_residual,
            abs(probability(extended) - retained[name]["probability"]),
        )

    # Control: coherently measure the geometry multiplicity.  All cube-root
    # phases are equally positive, complete, boundary-covariant choices, yet
    # they give different probabilities.  This is the unselected eraser.
    geometry_state = np.ones(2, dtype=complex) / np.sqrt(2.0)
    phase_rows = []
    comparison_minimum_eigenvalue = float("inf")
    comparison_completeness_residual = 0.0
    for index in range(3):
        phase = np.exp(2j * np.pi * index / 3.0)
        ray = np.asarray((1.0, phase), dtype=complex) / np.sqrt(2.0)
        geometry_effect = np.outer(ray, ray.conj())
        geometry_complement = np.eye(2) - geometry_effect
        comparison_completeness_residual = max(
            comparison_completeness_residual,
            float(np.max(np.abs(
                geometry_effect + geometry_complement - np.eye(2)
            ))),
        )
        comparison_minimum_eigenvalue = min(
            comparison_minimum_eigenvalue,
            minimum_eigenvalue(geometry_effect),
            minimum_eigenvalue(geometry_complement),
        )
        # The chosen boundary state is in the complement-Hesse outcome with
        # probability one, so this isolates geometry comparison cleanly.
        boundary_probability = float(np.real_if_close(
            boundary_state.conj() @ complement_effect @ boundary_state
        ))
        selected_probability = float(np.real_if_close(
            geometry_state.conj() @ geometry_effect @ geometry_state
        )) * boundary_probability

        # Its induced history kernel has a nonzero, phase-dependent geometry
        # block while remaining strongly positive.
        amplitude = np.kron(geometry_state, boundary_state)
        full_effect = np.kron(geometry_effect, complement_effect)
        amplitude_diagonal = np.diag(amplitude)
        kernel = amplitude_diagonal.conj() @ full_effect @ amplitude_diagonal
        coarse = coarse_geometry(kernel, len(histories))
        phase_rows.append({
            "phase_index": index,
            "phase_radians": float(2.0 * np.pi * index / 3.0),
            "selected_probability": selected_probability,
            "geometry_off_diagonal_real": float(np.real(coarse[0, 1])),
            "geometry_off_diagonal_imag": float(np.imag(coarse[0, 1])),
            "minimum_history_kernel_eigenvalue": minimum_eigenvalue(kernel),
        })

    eraser_probability_range = max(
        row["selected_probability"] for row in phase_rows
    ) - min(row["selected_probability"] for row in phase_rows)

    checks = {
        "fillings_are_nonisomorphic": not geometry["isomorphic"],
        "one_common_append_does_not_identify_fillings": (
            not geometry["one_append_isomorphic"]
        ),
        "no_one_append_common_child_exists": (
            common_futures["rows"][0]["unlabelled_common_futures"] == 0
        ),
        "two_append_common_future_exists": (
            common_futures["rows"][1]["unlabelled_common_futures"] > 0
        ),
        "terminal_effects_form_complete_binary_instrument": (
            effect_completeness < TOL
        ),
        "retained_history_kernels_are_strongly_positive": (
            minimum_strong_positivity > -TOL
        ),
        "retained_process_is_normalized": abs(total_probability - 1.0) < TOL,
        "derived_boundary_read_has_zero_geometry_off_diagonal": all(
            row["maximum_geometry_off_diagonal"] < TOL
            for row in retained.values()
        ),
        "quantum_boundary_interference_remains_nonzero": abs(
            retained["Hesse"]["within_geometry_boundary_interference"]
        ) > 1.0e-3,
        "full_geometry_multiplicity_algebra_commutes_with_boundary_reads": (
            multiplicity_commutator < TOL
        ),
        "top_covariance_does_not_break_multiplicity": (
            top_covariance_residual < TOL
        ),
        "one_append_cylinder_pullback_is_exact": cylinder_residual < TOL,
        "one_append_preserves_strong_positivity": (
            cylinder_minimum_eigenvalue > -TOL
        ),
        "one_append_preserves_probabilities": (
            cylinder_probability_residual < TOL
        ),
        "coherent_geometry_comparisons_are_positive_and_complete": (
            comparison_minimum_eigenvalue > -TOL
            and comparison_completeness_residual < TOL
        ),
        "coherent_geometry_comparison_phase_is_unselected": (
            eraser_probability_range > 0.7
        ),
    }

    payload = {
        "experiment": "append-only geometry multiplicity and boundary interference",
        "geometry": geometry,
        "common_future_census": common_futures,
        "boundary": {
            "closed_history_dimension": len(histories),
            "quotient_dimension": terminal_map.shape[0],
            "fold_coisometry_residual": float(np.max(np.abs(
                fold @ fold.conj().T - np.eye(len(labels))
            ))),
            "terminal_coisometry_residual": float(np.max(np.abs(
                terminal_map @ terminal_map.conj().T
                - np.eye(terminal_map.shape[0])
            ))),
            "top_covariance_residual": top_covariance_residual,
        },
        "retained_geometry_process": {
            "outcomes": retained,
            "total_probability": total_probability,
            "minimum_eigenvalue": minimum_strong_positivity,
            "geometry_multiplicity_commutator": multiplicity_commutator,
        },
        "one_append_cylinder": {
            "pullback_residual": cylinder_residual,
            "probability_residual": cylinder_probability_residual,
            "minimum_eigenvalue": cylinder_minimum_eigenvalue,
        },
        "coherent_geometry_eraser_control": {
            "phase_rows": phase_rows,
            "probability_range": eraser_probability_range,
            "minimum_eigenvalue": comparison_minimum_eigenvalue,
            "completeness_residual": comparison_completeness_residual,
        },
        "checks": checks,
        "pass": all(checks.values()),
        "verdict": (
            "The append/Hesse architecture supplies strong positivity, exact "
            "cylinder consistency, and nonclassical boundary interference, but "
            "its derived operators act identically on the multiplicity of "
            "nonisomorphic fillings and therefore generate no physical geometry "
            "off-diagonal. Coherent filling comparisons exist but carry an "
            "unselected U(2) phase and are additional dynamics."
        ),
        "premortem": {
            "analytical_test_first": "clean: multiplicity commutant decides the gate",
            "observable": "clean: coarse geometry Gram entry after a fixed physical boundary instrument",
            "smuggled_assumption": "flagged and isolated: coherent geometry erasure is only a control",
            "algorithm_artifact": "clean: exact finite matrices and exhaustive permutations",
            "effect_size": "clean: retained cross term zero; eraser probability range 3/4",
            "simplest_alternative": "the coherent eraser fully explains any apparent geometry interference",
            "falsifiability": "a derived boundary operator with a nonidentity geometry block would reverse the verdict",
        },
    }

    JSON_PATH.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    RESULT_PATH.write_text(make_markdown(payload), encoding="utf-8")
    print(f"overall gate: {'PASS' if payload['pass'] else 'FAIL'}")
    print(f"retained geometry off-diagonal: {max(row['maximum_geometry_off_diagonal'] for row in retained.values()):.3g}")
    print(f"boundary Hesse interference: {retained['Hesse']['within_geometry_boundary_interference']:.12g}")
    print(f"one-append cylinder residual: {cylinder_residual:.3g}")
    print(f"eraser probability range: {eraser_probability_range:.12g}")
    print(f"result: {RESULT_PATH}")


def make_markdown(payload: dict) -> str:
    retained = payload["retained_geometry_process"]
    cylinder = payload["one_append_cylinder"]
    controls = payload["coherent_geometry_eraser_control"]
    rows = []
    for name, result in retained["outcomes"].items():
        rows.append(
            f"| {name} | {result['probability']:.12g} | "
            f"{result['within_geometry_boundary_interference']:.12g} | "
            f"{result['maximum_geometry_off_diagonal']:.3g} | "
            f"{result['minimum_eigenvalue']:.3g} |"
        )
    phase_rows = []
    for result in controls["phase_rows"]:
        phase_rows.append(
            f"| {result['phase_index']} | {result['selected_probability']:.12g} | "
            f"{result['geometry_off_diagonal_real']:.6g} | "
            f"{result['geometry_off_diagonal_imag']:.6g} | "
            f"{result['minimum_history_kernel_eigenvalue']:.3g} |"
        )
    checks = []
    for name, passed in payload["checks"].items():
        checks.append(f"| `{name}` | {'PASS' if passed else 'FAIL'} |")
    future_rows = []
    for row in payload["common_future_census"]["rows"]:
        future_rows.append(
            f"| {row['size']} | {row['append_depth']} | "
            f"{row['naturally_labelled_posets']} | "
            f"{row['unlabelled_common_futures']} |"
        )

    return "\n".join([
        "# Geometry multiplicity under the append-only Hesse boundary read",
        "",
        "## Decision",
        "",
        "The decisive geometry-interference gate is negative for the present "
        "architecture, for a structural reason rather than a failed fit:",
        "",
        "\\[",
        "\\boxed{",
        "\\text{derived quantum boundary interference: yes}",
        "\\qquad",
        "\\text{derived cross-geometry interference: no.}",
        "}",
        "\\]",
        "",
        "The three-chain and two-parent V are nonisomorphic fillings with the "
        "same closed 81-state boundary ledger and the same terminal Hesse "
        "quotient.  The retained append construction gives a normalized, "
        "strongly positive two-outcome history process.  It reproduces the "
        "exact Hesse boundary interference `-1/27`, while every cross-filling "
        "entry is exactly zero.",
        "",
        "A common neutral append preserves this result with exact cylindrical "
        "pullback.  The new append-only ledger has therefore not supplied the "
        "missing filling comparison.",
        "",
        "## Exact results",
        "",
        "| terminal outcome | probability | within-geometry boundary interference | geometry off-diagonal | minimum eigenvalue |",
        "|---|---:|---:|---:|---:|",
        *rows,
        "",
        f"The two outcomes sum to `{retained['total_probability']:.12g}`.  "
        f"The full geometry-multiplicity commutator is "
        f"`{retained['geometry_multiplicity_commutator']:.3g}`.",
        "",
        "## Multiplicity theorem",
        "",
        "When two fillings induce the same physical boundary representation,",
        "",
        "\\[",
        "\\mathcal H_{\\rm retained}",
        "\\cong\\mathbb C^2_{\\rm geometry}\\otimes\\mathcal H_{\\rm boundary}.",
        "\\]",
        "",
        "Every already-derived closure, Čech, top-covariance, and Hesse operator "
        "has the form",
        "",
        "\\[",
        "I_{\\rm geometry}\\otimes A_{\\rm boundary}.",
        "\\]",
        "",
        "Its commutant therefore contains the full `M2` algebra on the geometry "
        "multiplicity.  No equation written only in the derived boundary algebra "
        "can choose a filling superposition or its relative phase.  Equal boundary "
        "data provide equivalent representations, not an identification of the "
        "interiors.",
        "",
        "This statement extends immediately to `r` fillings: the invisible "
        "multiplicity algebra is `M_r`.",
        "",
        "## One-append cylinder",
        "",
        "A three-valued boundary-neutral append was retained as an orthogonal "
        "record.  Coarse-graining that record gives",
        "",
        f"- history-kernel pullback residual: `{cylinder['pullback_residual']:.3g}`;",
        f"- probability residual: `{cylinder['probability_residual']:.3g}`; and",
        f"- minimum extended eigenvalue: `{cylinder['minimum_eigenvalue']:.3g}`.",
        "",
        "Appending a common future top also leaves the two causal fillings "
        "nonisomorphic.  Cylinder consistency transports the zero rather than "
        "creating a cross term.",
        "",
        "## The first genuine comparison opportunity",
        "",
        "The complete naturally labelled poset census separates an arbitrary "
        "boundary eraser from an actual causal convergence:",
        "",
        "| final events | appends from each three-event parent | naturally labelled posets exhausted | unlabelled common futures |",
        "|---:|---:|---:|---:|",
        *future_rows,
        "",
        "There is no shared one-birth child, but there is a shared five-event "
        "future after two births.  One explicit witness has relations",
        "",
        f"`{payload['common_future_census']['first_five_event_witness']['relations']}`.",
        "",
        "The chain deletion path is "
        f"`{payload['common_future_census']['first_five_event_witness']['chain_deletion_path']}`; "
        "the V deletion path is "
        f"`{payload['common_future_census']['first_five_event_witness']['vee_deletion_path']}`. "
        "Reversing those deletions "
        "gives two real growth paths into one final causet.  A transfer overlap "
        "through that common child can act on geometry multiplicity without "
        "postulating a boundary eraser.  It is dynamics, not boundary algebra.",
        "",
        "## Coherent filling-map control",
        "",
        "For comparison, project the two geometry flags onto",
        "",
        "\\[",
        "|r_j\\rangle=(|C\\rangle+\\omega^j|V\\rangle)/\\sqrt2.",
        "\\]",
        "",
        "Each choice is a positive effect, has a positive complementary outcome, "
        "and is equally compatible with every boundary symmetry.  Nevertheless:",
        "",
        "| phase index | selected probability | Re geometry cross term | Im geometry cross term | minimum eigenvalue |",
        "|---:|---:|---:|---:|---:|",
        *phase_rows,
        "",
        f"The selected probability range is `{controls['probability_range']:.12g}`. "
        "Thus a filling eraser can create an order-one geometry signal, but its "
        "phase is precisely the unselected `U(2)` datum.  This is additional "
        "boundary dynamics, not a consequence of CST, incidence conservation, "
        "closure, or the Hesse quotient.",
        "",
        "## Premortem and checks",
        "",
        "The potentially smuggled assumption was found and isolated before the "
        "calculation: identifying the two fillings is not implied by their equal "
        "boundary representation.  The eraser appears only as a negative control.",
        "",
        "| check | result |",
        "|---|---|",
        *checks,
        "",
        "## Consequence",
        "",
        "The current model should still be classified as classical stochastic "
        "causal geometry with a genuine quantum relational boundary/process "
        "sector.  The new closed-sector theorem explains the nonlocality of that "
        "sector, but it does not turn boundary equivalence into filling "
        "interference.",
        "",
        "The next missing principle is now exact:",
        "",
        "> A physical filling-comparison functor must act nontrivially on the geometry multiplicity space, fix its phase, and remain natural under append cylinders and register-aware spectators.",
        "",
        "Searching another boundary-only operator cannot solve this, because the "
        "multiplicity commutant theorem rules out selection by that entire algebra. "
        "The minimal next test is instead the two-step transfer through the "
        "five-event common future found above.",
        "",
        f"Overall gate: **{'PASS' if payload['pass'] else 'FAIL'}**.",
        "",
    ])


if __name__ == "__main__":
    main()
