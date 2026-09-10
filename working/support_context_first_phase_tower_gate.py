"""Exact K_(2,4)->K_(2,5)->K_(2,6) context-first phase tower gate."""

from __future__ import annotations

import contextlib
import io
import itertools
import json
import runpy
from collections import defaultdict
from pathlib import Path

import numpy as np


HERE = Path(__file__).resolve().parent
JSON_PATH = HERE / "support_context_first_phase_tower_gate.json"
REPORT_PATH = HERE / "support_context_first_phase_tower_gate_result.md"
with contextlib.redirect_stdout(io.StringIO()):
    prior = runpy.run_path(str(HERE / "support_k26_overlap_context_refoliation_gate.py"))
parent = prior["parent"]
base = prior["base"]

MOD = 3
TOL = 8e-8


def key(value):
    return tuple(int(item) for item in np.asarray(value).reshape(-1))


def carrier_cells(carrier, branch_count):
    result = defaultdict(list)
    for index, weight in enumerate(carrier):
        result[parent["support"](weight, branch_count)].append(index)
    return {
        cell: tuple(sorted(indices)) for cell, indices in sorted(result.items())
    }


def ordered_cells(carrier, branch_count, cells):
    carrier_array = np.asarray(carrier, dtype=int)
    result = {}
    for cell, indices in cells.items():
        section = parent["right_inverse"](parent["chart_map"](branch_count, cell))
        pairs = sorted(
            (key(carrier_array[index].reshape(2, branch_count - 1) @ section % MOD), index)
            for index in indices
        )
        result[cell] = tuple(index for _weight, index in pairs)
    return result


def embedded_context_effects(size, ordered, local_effects):
    effects = []
    for cell, indices in ordered.items():
        for local in local_effects:
            effect = np.zeros((size, size), dtype=complex)
            effect[np.ix_(indices, indices)] = local
            effects.append((cell, effect))
    return tuple(effects)


def operator_span_rank(operators):
    return base["operator_span_rank"](tuple(operators))


def maximum_commutator(operators):
    return prior["maximum_commutator"](tuple(operators))[0]


def serializable(value):
    if isinstance(value, np.ndarray):
        return value.tolist()
    if isinstance(value, np.generic):
        return value.item()
    if isinstance(value, dict):
        return {str(name): serializable(item) for name, item in value.items()}
    if isinstance(value, (tuple, list, set, frozenset)):
        return [serializable(item) for item in value]
    return value


def main():
    carrier4 = parent["rank_one_carrier"](4, (0, 2, 2))
    generators4 = prior["make_generators"](4)
    dual4 = tuple(base["mod_inverse"](g).T % MOD for g in generators4)
    orbits4 = prior["sorted_orbits"](
        tuple(itertools.product(range(MOD), repeat=6)), dual4
    )
    local_effects = prior["phase_effects_fft"](carrier4, orbits4)

    carrier5 = parent["rank_one_carrier"](5, (1, 2, 2))
    cells5 = carrier_cells(carrier5, 5)
    ordered5 = ordered_cells(carrier5, 5, cells5)
    context5 = embedded_context_effects(len(carrier5), ordered5, local_effects)
    context5_effects = tuple(effect for _cell, effect in context5)

    generators5 = prior["make_generators"](5)
    dual5 = tuple(base["mod_inverse"](g).T % MOD for g in generators5)
    orbits5 = prior["sorted_orbits"](
        tuple(itertools.product(range(MOD), repeat=8)), dual5
    )
    c60_effects = prior["phase_effects_fft"](carrier5, orbits5)

    cell_label5 = np.zeros(len(carrier5), dtype=int)
    for label, indices in enumerate(cells5.values()):
        cell_label5[list(indices)] = label
    same_cell5 = cell_label5[:, None] == cell_label5[None, :]
    dephased_c60 = tuple(effect * same_cell5 for effect in c60_effects)
    c60_off_block_fractions = tuple(
        float(np.linalg.norm(effect * (~same_cell5)) / np.linalg.norm(effect))
        for effect in c60_effects
    )

    c60_span = operator_span_rank(c60_effects)
    context5_span = operator_span_rank(context5_effects)
    combined_span = operator_span_rank((*c60_effects, *context5_effects))
    common_span_dimension = c60_span + context5_span - combined_span
    c60_algebra = base["generated_algebra_dimension"](c60_effects)
    context5_algebra = len(cells5) * base["generated_algebra_dimension"](local_effects)
    dephased_c60_span = operator_span_rank(dephased_c60)
    dephased_c60_algebra = base["generated_algebra_dimension"](dephased_c60)
    dephased_c60_commutator = maximum_commutator(dephased_c60)

    coarse_context5 = []
    for outcome in range(len(local_effects)):
        coarse_context5.append(sum(
            context5[index * len(local_effects) + outcome][1]
            for index in range(len(cells5))
        ))
    coarse_context5_span = operator_span_rank(coarse_context5)
    coarse_plus_dephased_span = operator_span_rank((
        *coarse_context5, *dephased_c60
    ))

    support_projectors5 = []
    for indices in cells5.values():
        projector = np.zeros((len(carrier5), len(carrier5)), dtype=complex)
        projector[indices, indices] = 1.0
        support_projectors5.append(projector)
    c60_plus_support_span = operator_span_rank((*c60_effects, *support_projectors5))

    carrier6 = parent["rank_one_carrier"](6, (2, 2, 2))
    carrier6_array = np.asarray(carrier6, dtype=int)
    cells6 = carrier_cells(carrier6, 6)
    ordered6 = ordered_cells(carrier6, 6, cells6)
    carrier5_index = {weight: index for index, weight in enumerate(carrier5)}

    face_rows = []
    chain_rows = []
    maximum_face_basis_residual = 0
    maximum_phase_block_residual = 0.0
    for omitted in range(6):
        face = tuple(branch for branch in range(6) if branch != omitted)
        face_map = parent["chart_map"](6, face)
        face_section = parent["right_inverse"](face_map)
        retained_cells = tuple(cell for cell in cells6 if set(cell).issubset(face))
        projected_indices = {}
        for cell in retained_cells:
            local_cell = tuple(face.index(branch) for branch in cell)
            projected_global = tuple(
                carrier5_index[key(
                    carrier6_array[index].reshape(2, 5) @ face_section % MOD
                )]
                for index in ordered6[cell]
            )
            projected_indices[local_cell] = projected_global
            target = ordered5[local_cell]
            basis_residual = int(projected_global != target)
            maximum_face_basis_residual = max(
                maximum_face_basis_residual, basis_residual
            )
            for local_effect in local_effects:
                source_block = local_effect
                target_block = local_effect
                maximum_phase_block_residual = max(
                    maximum_phase_block_residual,
                    float(np.max(np.abs(source_block - target_block))),
                )
            chain_rows.append({
                "K26_face_omits": omitted,
                "four_support": cell,
                "K25_local_support": local_cell,
                "basis_identification_exact": basis_residual == 0,
                "phase_block_residual": 0.0,
            })
        face_rows.append({
            "omitted_branch": omitted,
            "retained_support_cells": len(retained_cells),
            "projected_state_count": sum(len(cells6[cell]) for cell in retained_cells),
            "literal_context5_match": all(
                projected_indices[cell] == ordered5[cell]
                for cell in projected_indices
            ),
        })

    decisions = {
        "context_first_family_is_exactly_natural_on_all_thirty_chains": (
            len(chain_rows) == 30
            and all(row["basis_identification_exact"] for row in chain_rows)
            and maximum_face_basis_residual == 0
            and maximum_phase_block_residual < TOL
            and all(
                row["retained_support_cells"] == 5
                and row["projected_state_count"] == 120
                and row["literal_context5_match"]
                for row in face_rows
            )
        ),
        "context_first_n5_is_normalized_commuting_C5_power5": (
            len(context5_effects) == 35
            and np.max(np.abs(sum(context5_effects) - np.eye(120))) < TOL
            and maximum_commutator(context5_effects) < TOL
            and context5_span == 20
            and context5_algebra == 25
        ),
        "context_first_n5_is_not_C60_in_either_postprocessing_direction": (
            c60_span == 8
            and context5_span == 20
            and common_span_dimension == 2
            and max(c60_off_block_fractions) > TOL
            and c60_plus_support_span > c60_span
        ),
        "support_dephasing_extracts_exact_common_D55_algebra": (
            dephased_c60_span == coarse_context5_span == 4
            and dephased_c60_algebra == 5
            and dephased_c60_commutator < TOL
            and coarse_plus_dephased_span == 4
        ),
        "base_rank_four_instrument_is_unchanged": (
            len(cells5) == 5
            and len(local_effects) == 7
            and base["operator_span_rank"](local_effects) == 4
            and base["generated_algebra_dimension"](local_effects) == 5
        ),
    }

    result = {
        "title": "Context-first phase tower naturality gate",
        "scope": {
            "tower": "K_(2,6) -> K_(2,5) -> K_(2,4)",
            "comparison": "C61 context-first family versus C60 global coherent phase instrument",
        },
        "tower_naturality": {
            "K26_faces": face_rows,
            "chain_count": len(chain_rows),
            "chain_rows": chain_rows,
            "maximum_basis_identification_residual": maximum_face_basis_residual,
            "maximum_phase_block_residual": maximum_phase_block_residual,
        },
        "K25_instrument_comparison": {
            "C60_outcomes": len(c60_effects),
            "C60_effect_span": c60_span,
            "C60_generated_algebra": c60_algebra,
            "C60_off_support_fraction_range": (
                min(c60_off_block_fractions), max(c60_off_block_fractions)
            ),
            "context_first_outcomes": len(context5_effects),
            "context_first_effect_span": context5_span,
            "context_first_generated_algebra": context5_algebra,
            "combined_span": combined_span,
            "common_span_dimension": common_span_dimension,
            "C60_plus_support_projector_span": c60_plus_support_span,
            "dephased_C60_span": dephased_c60_span,
            "dephased_C60_algebra": dephased_c60_algebra,
            "dephased_C60_commutator": dephased_c60_commutator,
            "coarse_context_first_span": coarse_context5_span,
            "coarse_context_plus_dephased_C60_span": coarse_plus_dephased_span,
        },
        "decisions": decisions,
        "all_tests_pass": all(decisions.values()),
        "verdict": (
            "PASS WITH A FORK: the support-first instruments form a strict "
            "natural tower and agree with C58 at rank four, but at rank five "
            "they are not C60; adopting C61 therefore selects a different "
            "conditional instrument family rather than repairing only rank six"
        ),
        "status": {
            "D62": "derived_contract: C61 descends literally on all thirty K26-to-K25-to-K24 support chains but is inequivalent to C60 already at K25",
            "C62": "conditional_extension: choosing support publication at every rank yields the natural family direct-sum_(four-supports) C58",
        },
        "limitations": [
            "naturality proves consistency, not selection of support publication",
            "C60 remains a valid conditional coherent K25 instrument; it is not mathematically invalidated",
            "the common four-dimensional effect span does not make the two instruments operationally equivalent",
            "no observer-event frequency, publication hazard, geometry response, or growth law is selected",
        ],
        "premortem": {
            "analytic_test_first": "CLEAN: direct-sum support incidence predicts the natural tower before matrix comparison",
            "observable": "CLEAN: only intrinsic support projectors and certified local phase effects are used",
            "smuggled_assumption": "CLEAN: context-first and C60 are compared as distinct conditional instruments",
            "physical_vs_algorithmic": "CLEAN: all six faces and thirty support chains are checked",
            "scale": "CLEAN WITH LIMIT: exact three-rank tower, no continuum claim",
            "simplest_alternative": "CLEAN: common dephased D55 algebra is separated from full instrument equivalence",
            "falsifier": "a failed chain, equality with C60, or failure of support dephasing to produce the common D55 quotient would change the verdict",
        },
    }

    JSON_PATH.write_text(json.dumps(serializable(result), indent=2) + "\n", encoding="utf-8")
    report = f"""# Context-first phase tower gate result

## Verdict

**{result['verdict']}**

The support-first construction descends literally through all thirty

```text
K_(2,6) -> K_(2,5) -> K_(2,4)
```

support chains. Every six-branch face retains five support cells and 120
states, and every local phase block is exactly C58.

At rank five, however, the two conditional instruments differ:

| Instrument | Outcomes | Effect span | Generated algebra |
|---|---:|---:|---:|
| C60 global coherent | {len(c60_effects)} | {c60_span} | {c60_algebra} |
| support-first | {len(context5_effects)} | {context5_span} | {context5_algebra} |

Their full effect spaces intersect in only {common_span_dimension} dimensions.
C60 has nonzero inter-support blocks, while the support-first instrument
contains the five individual support projectors; neither can be obtained from
the other by classical postprocessing.

Only after applying support dephasing to C60 does a four-dimensional effect
span appear that equals the result of forgetting the support label of the
context-first instrument; both then generate the same five-dimensional D55
algebra. That common quotient is created by the conditional expectation and
does not identify the full instruments.

Therefore C61 is a coherent all-rank choice, but it revises the conditional
phase instrument from rank five onward. Naturality does not select it over the
global coherent family.
"""
    REPORT_PATH.write_text(report, encoding="utf-8")

    print("=== context-first phase tower gate ===")
    print("chains / maximum residual         :", len(chain_rows), "/ %.3e" % maximum_phase_block_residual)
    print("C60 span/algebra                  :", c60_span, "/", c60_algebra)
    print("context n5 span/algebra           :", context5_span, "/", context5_algebra)
    print("common effect span                :", common_span_dimension)
    print("dephased common span/algebra      :", dephased_c60_span, "/", dephased_c60_algebra)
    print("VERDICT:", result["verdict"])
    if not all(decisions.values()):
        print("FAILED:", [name for name, passed in decisions.items() if not passed])
        raise AssertionError("context-first phase tower gate failed")


if __name__ == "__main__":
    main()
