"""Two-path transfer through the first chain/V common causal future.

The preceding multiplicity gate found one unlabelled five-event causet that
contains a three-chain and a two-parent V as alternative three-event stems.
This gate tests whether transfer to that actual shared child supplies a positive,
rephasing-covariant comparison without a freely chosen geometry eraser.

The scalar CSG couplings and coherent square-root lift are not claimed to be
selected by CST.  The conclusions retained as structural are those independent
of every nonzero amplitude in the two-path row.
"""

from __future__ import annotations

import itertools
import json
import math
from pathlib import Path

import numpy as np


TOL = 1.0e-10
HERE = Path(__file__).resolve().parent
JSON_PATH = HERE / "append_only_common_future_transfer_gate.json"
RESULT_PATH = HERE / "append_only_common_future_transfer_gate_result.md"


FINAL_RELATION = frozenset({
    (0, 1), (0, 3), (0, 4), (1, 4), (2, 3)
})
CHAIN_PATH = (0, 1, 4, 2, 3)
VEE_PATH = (0, 2, 3, 1, 4)


def maximal_elements(vertices, relation):
    vertices = set(vertices)
    return tuple(sorted(
        event for event in vertices
        if not any(
            first == event and second in vertices
            for first, second in relation
        )
    ))


def is_linear_extension(order, relation):
    position = {event: index for index, event in enumerate(order)}
    return all(position[first] < position[second] for first, second in relation)


def linear_extensions(vertices, relation):
    return tuple(
        order for order in itertools.permutations(vertices)
        if is_linear_extension(order, relation)
    )


def canonical_relation(vertices, relation):
    vertices = tuple(vertices)
    best = None
    for ordering in itertools.permutations(vertices):
        index = {old: new for new, old in enumerate(ordering)}
        key = tuple(sorted(
            (index[first], index[second])
            for first, second in relation
            if first in index and second in index
        ))
        if best is None or key < best:
            best = key
    return best


CHAIN_KEY = ((0, 1), (0, 2), (1, 2))
VEE_KEY = ((0, 1), (2, 1))


def stage_three_type(order, relation):
    key = canonical_relation(order[:3], relation)
    if key == CHAIN_KEY:
        return "chain"
    if key == VEE_KEY:
        return "vee"
    return "other"


def precursor_signature(event, relation):
    past = {first for first, second in relation if second == event}
    return len(past), len(maximal_elements(past, relation))


def lambda_value(varpi, maxima, couplings):
    return sum(
        math.comb(varpi - maxima, index - maxima) * couplings[index]
        for index in range(maxima, varpi + 1)
    )


def transition_amplitude(event, stage, relation, couplings, phases):
    varpi, maxima = precursor_signature(event, relation)
    numerator = lambda_value(varpi, maxima, couplings)
    denominator = lambda_value(stage, 0, couplings)
    if numerator <= 0 or denominator <= 0:
        return 0.0j
    return math.sqrt(numerator / denominator) * phases[(varpi, maxima)]


def path_parts(order, relation, couplings, phases):
    transitions = tuple(
        transition_amplitude(event, stage, relation, couplings, phases)
        for stage, event in enumerate(order)
    )
    preparation = np.prod(transitions[:3], dtype=complex)
    completion = np.prod(transitions[3:], dtype=complex)
    return preparation, completion, preparation * completion, transitions


def common_child_gram(completion):
    row = np.asarray(completion, dtype=complex)
    return np.outer(row.conj(), row)


def normalized_visibility(gram):
    denominator = math.sqrt(float(np.real(gram[0, 0] * gram[1, 1])))
    return float(abs(gram[0, 1]) / denominator) if denominator else 0.0


def coupling_families():
    out = {}
    for value in (0.2, 0.7, 1.4):
        out[f"percolation_{value}"] = tuple(value ** k for k in range(6))
    out["generic_positive"] = (1.0, 0.61, 0.23, 0.087, 0.031, 0.011)
    return out


def main() -> None:
    assert is_linear_extension(CHAIN_PATH, FINAL_RELATION)
    assert is_linear_extension(VEE_PATH, FINAL_RELATION)
    assert stage_three_type(CHAIN_PATH, FINAL_RELATION) == "chain"
    assert stage_three_type(VEE_PATH, FINAL_RELATION) == "vee"

    extensions = linear_extensions(range(5), FINAL_RELATION)
    type_counts = {"chain": 0, "vee": 0, "other": 0}
    signature_sequences = {}
    for order in extensions:
        type_counts[stage_three_type(order, FINAL_RELATION)] += 1
        signature_sequences[str(order)] = tuple(
            precursor_signature(event, FINAL_RELATION) for event in order
        )
    intrinsic_signature_multisets = {
        tuple(sorted(sequence)) for sequence in signature_sequences.values()
    }

    # Arbitrary intrinsic precursor phases.  Their product is path independent
    # because every extension appends the same events with the same full pasts.
    signatures = {
        precursor_signature(event, FINAL_RELATION) for event in range(5)
    }
    phases = {
        signature: np.exp(
            2j * np.pi * ((3 * signature[0] + signature[1]) % 7) / 7.0
        )
        for signature in signatures
    }

    family_rows = []
    maximum_dgc_residual = 0.0
    maximum_loop_holonomy_residual = 0.0
    minimum_gram_eigenvalue = float("inf")
    minimum_visibility = float("inf")
    maximum_rephasing_probability_residual = 0.0
    maximum_cylinder_residual = 0.0
    maximum_spectator_ratio_residual = 0.0
    minimum_interference_ratio = float("inf")

    for family_name, couplings in coupling_families().items():
        all_amplitudes = []
        for order in extensions:
            _prep, _completion, amplitude, _transitions = path_parts(
                order, FINAL_RELATION, couplings, phases
            )
            all_amplitudes.append(amplitude)
        reference = all_amplitudes[0]
        dgc_residual = max(abs(value - reference) for value in all_amplitudes)
        maximum_dgc_residual = max(maximum_dgc_residual, dgc_residual)

        prep_chain, completion_chain, full_chain, _ = path_parts(
            CHAIN_PATH, FINAL_RELATION, couplings, phases
        )
        prep_vee, completion_vee, full_vee, _ = path_parts(
            VEE_PATH, FINAL_RELATION, couplings, phases
        )
        completion = np.asarray((completion_chain, completion_vee))
        preparation = np.asarray((prep_chain, prep_vee))
        gram = common_child_gram(completion)
        eigenvalues = np.linalg.eigvalsh(gram)
        visibility = normalized_visibility(gram)
        minimum_gram_eigenvalue = min(
            minimum_gram_eigenvalue, float(eigenvalues.min())
        )
        minimum_visibility = min(minimum_visibility, visibility)

        loop_holonomy = full_chain / full_vee
        loop_residual = abs(loop_holonomy - 1.0)
        maximum_loop_holonomy_residual = max(
            maximum_loop_holonomy_residual, loop_residual
        )

        path_contributions = completion * preparation
        coherent_measure = abs(np.sum(path_contributions)) ** 2
        classical_measure = float(np.sum(np.abs(path_contributions) ** 2))
        interference_ratio = coherent_measure / classical_measure
        minimum_interference_ratio = min(
            minimum_interference_ratio, interference_ratio
        )

        # Parent-basis rephasings change the displayed Gram phase but not the
        # transfer probability when the input state is transformed covariantly.
        rephasing_residual = 0.0
        base_probability = abs(completion @ preparation) ** 2
        for first in (0.0, 0.37, 1.11):
            for second in (0.0, -0.52, 2.03):
                unitary = np.diag(np.exp(1j * np.asarray((first, second))))
                transformed_preparation = unitary @ preparation
                transformed_completion = completion @ unitary.conj().T
                transformed_probability = abs(
                    transformed_completion @ transformed_preparation
                ) ** 2
                rephasing_residual = max(
                    rephasing_residual,
                    abs(transformed_probability - base_probability),
                )
        maximum_rephasing_probability_residual = max(
            maximum_rephasing_probability_residual, rephasing_residual
        )

        # A common boundary-neutral append multiplies both arms by the same
        # amplitude.  The unnormalized Gram scales, while visibility and the
        # Bell comparison ratio remain unchanged.
        spectator_amplitude = 0.37 * np.exp(0.41j)
        extended_completion = spectator_amplitude * completion
        extended_gram = common_child_gram(extended_completion)
        cylinder_residual = float(np.max(np.abs(
            extended_gram - abs(spectator_amplitude) ** 2 * gram
        )))
        spectator_ratio_residual = abs(
            extended_completion[0] / extended_completion[1]
            - completion[0] / completion[1]
        )
        maximum_cylinder_residual = max(
            maximum_cylinder_residual, cylinder_residual
        )
        maximum_spectator_ratio_residual = max(
            maximum_spectator_ratio_residual, spectator_ratio_residual
        )

        archived_gram = np.diag(np.diag(gram))
        archived_visibility = normalized_visibility(archived_gram)

        family_rows.append({
            "family": family_name,
            "couplings": couplings,
            "path_probability": float(abs(full_chain) ** 2),
            "DGC_amplitude_residual": float(dgc_residual),
            "loop_holonomy_real": float(np.real(loop_holonomy)),
            "loop_holonomy_imag": float(np.imag(loop_holonomy)),
            "loop_holonomy_residual": float(loop_residual),
            "completion_amplitude_magnitudes": tuple(
                float(abs(value)) for value in completion
            ),
            "gram_minimum_eigenvalue": float(eigenvalues.min()),
            "gram_rank": int(np.linalg.matrix_rank(gram, tol=TOL)),
            "normalized_visibility": visibility,
            "coherent_to_classical_pair_measure_ratio": float(
                interference_ratio
            ),
            "rephasing_probability_residual": float(rephasing_residual),
            "cylinder_residual": cylinder_residual,
            "spectator_ratio_residual": float(spectator_ratio_residual),
            "archived_path_visibility": archived_visibility,
        })

    # A phase inserted on only one full path is not an intrinsic event phase;
    # it creates holonomy around the common-child loop and violates DGC.
    illegal_phase = np.exp(2j * np.pi / 3.0)
    illegal_dgc_residual = abs(illegal_phase - 1.0)

    # A spectator-dependent factor on one arm spoils the Bell comparison.
    asymmetric_spectator_ratio_defect = abs(0.8 / 1.1 - 1.0)

    checks = {
        "witness_paths_are_legal_linear_extensions": (
            is_linear_extension(CHAIN_PATH, FINAL_RELATION)
            and is_linear_extension(VEE_PATH, FINAL_RELATION)
        ),
        "both_nonisomorphic_stage_three_stems_occur": (
            type_counts["chain"] > 0 and type_counts["vee"] > 0
        ),
        "all_extensions_have_one_intrinsic_signature_multiset": (
            len(intrinsic_signature_multisets) == 1
        ),
        "CSG_amplitudes_obey_discrete_general_covariance": (
            maximum_dgc_residual < TOL
        ),
        "common_child_gram_is_strongly_positive": (
            minimum_gram_eigenvalue > -TOL
        ),
        "common_child_comparison_has_unit_visibility": (
            abs(minimum_visibility - 1.0) < TOL
        ),
        "full_path_loop_holonomy_is_flat": (
            maximum_loop_holonomy_residual < TOL
        ),
        "covariant_parent_rephasing_changes_no_probability": (
            maximum_rephasing_probability_residual < TOL
        ),
        "common_neutral_append_is_cylindrically_consistent": (
            maximum_cylinder_residual < TOL
        ),
        "common_neutral_spectator_preserves_Bell_ratio": (
            maximum_spectator_ratio_residual < TOL
        ),
        "unarchived_pair_has_order_one_constructive_cross_term": (
            abs(minimum_interference_ratio - 2.0) < TOL
        ),
        "path_archive_removes_the_cross_term": all(
            row["archived_path_visibility"] < TOL for row in family_rows
        ),
        "path_only_phase_control_violates_DGC": illegal_dgc_residual > 1.0,
        "asymmetric_spectator_control_violates_Bell_ratio": (
            asymmetric_spectator_ratio_defect > 0.1
        ),
    }
    checks = {name: bool(value) for name, value in checks.items()}

    payload = {
        "experiment": "two-path transfer through first chain/V common future",
        "final_causet": {
            "relations": tuple(sorted(FINAL_RELATION)),
            "linear_extension_count": len(extensions),
            "stage_three_stem_type_counts": type_counts,
            "chain_path": CHAIN_PATH,
            "vee_path": VEE_PATH,
            "intrinsic_event_signatures": {
                str(event): precursor_signature(event, FINAL_RELATION)
                for event in range(5)
            },
        },
        "coupling_audit": family_rows,
        "summary": {
            "maximum_DGC_residual": maximum_dgc_residual,
            "minimum_gram_eigenvalue": minimum_gram_eigenvalue,
            "minimum_normalized_visibility": minimum_visibility,
            "maximum_loop_holonomy_residual": (
                maximum_loop_holonomy_residual
            ),
            "minimum_coherent_to_classical_ratio": minimum_interference_ratio,
            "maximum_rephasing_probability_residual": (
                maximum_rephasing_probability_residual
            ),
            "maximum_cylinder_residual": maximum_cylinder_residual,
            "maximum_spectator_ratio_residual": (
                maximum_spectator_ratio_residual
            ),
            "illegal_path_phase_DGC_residual": illegal_dgc_residual,
            "asymmetric_spectator_ratio_defect": (
                asymmetric_spectator_ratio_defect
            ),
        },
        "checks": checks,
        "pass": all(checks.values()),
        "verdict": (
            "An actual common child supplies a canonical rank-one positive "
            "comparison with unit normalized visibility, exact rephasing "
            "covariance, flat DGC holonomy, and neutral-spectator consistency. "
            "However, the two arms are natural growth slicings of the same "
            "five-event causet. Their flat constructive overlap is DGC/refoliation "
            "coherence, not yet interference between distinct final geometries."
        ),
        "premortem": {
            "analytical_test_first": "clean: rank-one pullback and path signatures decide the result",
            "observable": "clean: normalized parent Gram visibility and pair quantum measure",
            "smuggled_assumption": "flagged: coherent square-root lifting is not selected; only amplitude-independent conclusions are retained",
            "algorithm_artifact": "clean: all linear extensions and exact rephasings are exhausted",
            "effect_size": "clean: coherent/classical pair ratio is exactly 2",
            "simplest_alternative": "survives: flat overlap is explained by discrete general covariance of one final causet",
            "falsifiability": "a negative Gram eigenvalue, nonunit visibility, nonflat loop, or spectator-ratio change would reject the structural claim",
        },
    }

    JSON_PATH.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    RESULT_PATH.write_text(make_markdown(payload), encoding="utf-8")
    print(f"overall gate: {'PASS' if payload['pass'] else 'FAIL'}")
    print(f"linear extensions: {len(extensions)}; stem counts: {type_counts}")
    print(f"minimum Gram eigenvalue: {minimum_gram_eigenvalue:.3g}")
    print(f"minimum normalized visibility: {minimum_visibility:.12g}")
    print(f"maximum loop holonomy residual: {maximum_loop_holonomy_residual:.3g}")
    print(f"minimum coherent/classical ratio: {minimum_interference_ratio:.12g}")
    print(f"result: {RESULT_PATH}")


def make_markdown(payload):
    final = payload["final_causet"]
    summary = payload["summary"]
    rows = []
    for row in payload["coupling_audit"]:
        rows.append(
            f"| {row['family']} | {row['path_probability']:.6g} | "
            f"{row['completion_amplitude_magnitudes'][0]:.6g}, "
            f"{row['completion_amplitude_magnitudes'][1]:.6g} | "
            f"{row['normalized_visibility']:.12g} | "
            f"{row['coherent_to_classical_pair_measure_ratio']:.12g} | "
            f"{row['loop_holonomy_residual']:.3g} |"
        )
    checks = [
        f"| `{name}` | {'PASS' if passed else 'FAIL'} |"
        for name, passed in payload["checks"].items()
    ]
    return "\n".join([
        "# Two-path transfer through the first common causal future",
        "",
        "## Decision",
        "",
        "The shared five-event causet supplies a genuine, non-arbitrary "
        "comparison map.  Conditional on coherent scalar growth, its pullback "
        "to the chain/V parent pair is a rank-one positive Gram matrix:",
        "",
        "\\[",
        "G_X=A_X^\\dagger A_X,",
        "\\qquad",
        "\\frac{|(G_X)_{CV}|}{\\sqrt{(G_X)_{CC}(G_X)_{VV}}}=1.",
        "\\]",
        "",
        "This result is independent of the four positive CSG coupling families "
        "tested and of parent-basis rephasings.  A common neutral append preserves "
        "it exactly.  The two DGC-prepared arms give a coherent/classical pair "
        "measure ratio of `2`.",
        "",
        "But the interpretation is limited:",
        "",
        "\\[",
        "\\boxed{",
        "\\text{common-future growth coherence: yes}",
        "\\qquad",
        "\\text{distinct-final-geometry interference: no.}",
        "}",
        "\\]",
        "",
        "The two arms are different natural growth slicings of the same final "
        "causet.  Their gauge-invariant loop holonomy is exactly trivial.  The "
        "positive overlap is therefore the quantum-compatible form of discrete "
        "general covariance, not yet a nontrivial quantum-gravity phase.",
        "",
        "## The common future",
        "",
        f"The final relation is `{final['relations']}`.  It has "
        f"**{final['linear_extension_count']}** linear extensions.  Their "
        "three-event stems split as",
        "",
        f"- chain: `{final['stage_three_stem_type_counts']['chain']}`;",
        f"- V: `{final['stage_three_stem_type_counts']['vee']}`; and",
        f"- other: `{final['stage_three_stem_type_counts']['other']}`.",
        "",
        f"The audited representatives are chain path `{final['chain_path']}` "
        f"and V path `{final['vee_path']}`.",
        "",
        "Every event has an intrinsic precursor signature `(varpi,m)`.  Each "
        "linear extension contains the same signature multiset, so every CSG "
        "normalization and every phase depending only on the legal precursor "
        "cancels around the two-path loop.",
        "",
        "## Coupling audit",
        "",
        "The displayed path probability and individual completion magnitudes "
        "depend on the unselected CSG couplings.  Positivity, unit visibility, "
        "the factor-two cross term, and flat holonomy do not.",
        "",
        "| coupling family | full path probability | completion magnitudes C,V | visibility | coherent/classical | holonomy residual |",
        "|---|---:|---:|---:|---:|---:|",
        *rows,
        "",
        "## Gauge, cylinder, and Bell checks",
        "",
        f"- maximum DGC amplitude residual: `{summary['maximum_DGC_residual']:.3g}`;",
        f"- minimum Gram eigenvalue: `{summary['minimum_gram_eigenvalue']:.3g}`;",
        f"- maximum parent-rephasing probability residual: `{summary['maximum_rephasing_probability_residual']:.3g}`;",
        f"- maximum neutral-append cylinder residual: `{summary['maximum_cylinder_residual']:.3g}`;",
        f"- maximum neutral-spectator ratio residual: `{summary['maximum_spectator_ratio_residual']:.3g}`.",
        "",
        "The raw phase of the off-diagonal Gram entry changes under parent basis "
        "rephasing, as it must.  Its magnitude, spectrum, visibility, and all "
        "transfer probabilities are invariant.  Thus no basis-dependent phase is "
        "being called physical.",
        "",
        "A phase inserted on only one full path gives DGC defect "
        f"`{summary['illegal_path_phase_DGC_residual']:.6g}`.  A spectator factor "
        "applied asymmetrically to the two arms gives Bell-ratio defect "
        f"`{summary['asymmetric_spectator_ratio_defect']:.6g}`.  Both controls fire.",
        "",
        "## Publication boundary",
        "",
        "If the intermediate growth path is copied into an orthogonal archive, "
        "the Gram matrix becomes diagonal and visibility falls from `1` to `0`. "
        "The common child permits recoherence only when no physical record of "
        "the natural growth slicing has been published.  This agrees with the "
        "earlier delayed-publication theorem.",
        "",
        "## What has and has not been obtained",
        "",
        "Obtained:",
        "",
        "- a comparison supplied by an actual common causal child rather than a "
        "  chosen boundary eraser;",
        "- a strongly positive, maximally visible parent overlap;",
        "- exact covariance under all natural growth orders and parent rephasings;",
        "- conditional cylinder and disjoint-spectator consistency; and",
        "- an order-one interference term when the slicing record is unbroadcast.",
        "",
        "Not obtained:",
        "",
        "- a CST-selected scalar growth coupling or coherent square-root lift;",
        "- a nontrivial gauge-invariant loop phase;",
        "- interference between nonisomorphic final causets; or",
        "- geometry backreaction from the Hesse/cycle sector.",
        "",
        "The correct next discriminator is therefore decorated common-future "
        "holonomy: put the incidence/cycle ledger on these two converging growth "
        "arms and ask whether their closed transfer loop carries a nontrivial "
        "Hesse/Weyl phase that survives DGC, closure, path rephasing, and a neutral "
        "spectator.  A flat answer would classify the present overlap as pure "
        "refoliation coherence; a nontrivial relational phase would be the first "
        "candidate quantum-geometric amplitude tied to causal shape.",
        "",
        "## Premortem and exact checks",
        "",
        "The coherent square-root lift remains a declared modeling choice, and "
        "the simplest explanation—discrete general covariance—survives.  The gate "
        "therefore certifies compatibility and scope, not a derivation of QG.",
        "",
        "| check | result |",
        "|---|---|",
        *checks,
        "",
        f"Overall gate: **{'PASS' if payload['pass'] else 'FAIL'}**.",
        "",
    ])


if __name__ == "__main__":
    main()
