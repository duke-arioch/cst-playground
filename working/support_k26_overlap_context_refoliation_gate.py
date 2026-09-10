"""Does intrinsic four-support context resolve the K_(2,6) phase obstruction?"""

from __future__ import annotations

import contextlib
import io
import itertools
import json
import runpy
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np


HERE = Path(__file__).resolve().parent
JSON_PATH = HERE / "support_k26_overlap_context_refoliation_gate.json"
REPORT_PATH = HERE / "support_k26_overlap_context_refoliation_gate_result.md"
with contextlib.redirect_stdout(io.StringIO()):
    parent = runpy.run_path(str(HERE / "support_k26_four_support_carrier_gate.py"))
base = parent["base"]

MOD = 3
TOL = 8e-8


def key(value):
    return tuple(int(item) for item in np.asarray(value).reshape(-1))


def make_generators(branch_count):
    causal_dimension = branch_count - 1
    component_generators = (
        np.asarray(((1, 1), (0, 1)), dtype=int),
        np.asarray(((0, 1), (1, 0)), dtype=int),
    )
    causal_permutations = (
        tuple((1, 0, *range(2, branch_count))),
        tuple((*range(1, branch_count), 0)),
    )
    generators = tuple(
        parent["action_matrix"](component, np.eye(causal_dimension, dtype=int))
        for component in component_generators
    ) + tuple(
        parent["action_matrix"](
            np.eye(2, dtype=int),
            parent["causal_action"](branch_count, permutation),
        )
        for permutation in causal_permutations
    )
    return generators


def phase_effects_fft(carrier, holonomy_orbits):
    carrier_array = np.asarray(carrier, dtype=int)
    dimension = carrier_array.shape[1]
    differences = (
        carrier_array[:, None, :] - carrier_array[None, :, :]
    ) % MOD
    index = tuple(differences[:, :, coordinate] for coordinate in range(dimension))
    normalization = MOD ** dimension
    effects = []
    for current in holonomy_orbits:
        indicator = np.zeros((MOD,) * dimension, dtype=float)
        for holonomy in current:
            indicator[holonomy] = 1.0
        positive_fourier = np.fft.ifftn(indicator) * normalization
        effects.append(positive_fourier[index] / normalization)
    return tuple(effects)


def sorted_orbits(vectors, generators):
    return tuple(sorted(
        parent["all_orbits"](vectors, generators),
        key=lambda current: (len(current), min(current)),
    ))


def psd_sqrt(operator):
    hermitian = (operator + operator.conj().T) / 2
    eigenvalues, eigenvectors = np.linalg.eigh(hermitian)
    negative_residual = max(0.0, float(-np.min(eigenvalues)))
    eigenvalues = np.maximum(eigenvalues, 0.0)
    root = (eigenvectors * np.sqrt(eigenvalues)) @ eigenvectors.conj().T
    return root, negative_residual


def maximum_commutator(operators):
    maximum = 0.0
    pair = None
    for first in range(len(operators)):
        for second in range(first + 1, len(operators)):
            value = float(np.max(np.abs(
                operators[first] @ operators[second]
                - operators[second] @ operators[first]
            )))
            if value > maximum:
                maximum = value
                pair = (first, second)
    return maximum, pair


def parent_selection_count(permutations):
    """Exhaust all choices of one parent from every unordered parent pair."""
    pairs = tuple(itertools.combinations(range(6), 2))
    pair_index = {pair: index for index, pair in enumerate(pairs)}
    equivariant = 0
    for bits in itertools.product(range(2), repeat=len(pairs)):
        selected = {
            pair: pair[bits[index]] for index, pair in enumerate(pairs)
        }
        valid = True
        for permutation in permutations:
            for pair in pairs:
                image_pair = tuple(sorted(permutation[index] for index in pair))
                if selected[image_pair] != permutation[selected[pair]]:
                    valid = False
                    break
            if not valid:
                break
        equivariant += int(valid)
    return equivariant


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
    carrier = parent["rank_one_carrier"](6, (2, 2, 2))
    carrier_array = np.asarray(carrier, dtype=int)
    carrier_index = {weight: index for index, weight in enumerate(carrier)}
    generators6 = make_generators(6)
    dual_generators6 = tuple(
        base["mod_inverse"](generator).T % MOD for generator in generators6
    )
    vectors10 = tuple(itertools.product(range(MOD), repeat=10))
    holonomy_orbits6 = sorted_orbits(vectors10, dual_generators6)
    phase_effects = phase_effects_fft(carrier, holonomy_orbits6)

    cells = defaultdict(list)
    for index, weight in enumerate(carrier):
        cells[parent["support"](weight, 6)].append(index)
    cells = {
        cell: tuple(sorted(indices)) for cell, indices in sorted(cells.items())
    }
    cell_label = np.zeros(len(carrier), dtype=int)
    for label, indices in enumerate(cells.values()):
        cell_label[list(indices)] = label
    same_cell = cell_label[:, None] == cell_label[None, :]

    conditioned_effects = tuple(effect * same_cell for effect in phase_effects)
    conditioned_normalization_residual = float(np.max(np.abs(
        sum(conditioned_effects) - np.eye(len(carrier))
    )))
    conditioned_span = base["operator_span_rank"](conditioned_effects)
    conditioned_commutator, conditioned_commutator_pair = maximum_commutator(
        conditioned_effects
    )
    conditioned_algebra_dimension = base["generated_algebra_dimension"](
        conditioned_effects
    )

    raw_commutator, raw_pair = maximum_commutator(phase_effects)
    off_block_fractions = []
    for effect in phase_effects:
        denominator = np.linalg.norm(effect)
        off_block_fractions.append(
            float(np.linalg.norm(effect * (~same_cell)) / denominator)
            if denominator else 0.0
        )

    first_root, first_negative = psd_sqrt(phase_effects[raw_pair[0]])
    second_root, second_negative = psd_sqrt(phase_effects[raw_pair[1]])
    root_off_block_fractions = tuple(
        float(np.linalg.norm(root * (~same_cell)) / np.linalg.norm(root))
        for root in (first_root, second_root)
    )
    compressed_raw_roots = (first_root * same_cell, second_root * same_cell)
    compressed_raw_root_commutator = float(np.max(np.abs(
        compressed_raw_roots[0] @ compressed_raw_roots[1]
        - compressed_raw_roots[1] @ compressed_raw_roots[0]
    )))
    conditioned_first_root, conditioned_first_negative = psd_sqrt(
        conditioned_effects[raw_pair[0]]
    )
    conditioned_second_root, conditioned_second_negative = psd_sqrt(
        conditioned_effects[raw_pair[1]]
    )
    context_first_root_commutator = float(np.max(np.abs(
        conditioned_first_root @ conditioned_second_root
        - conditioned_second_root @ conditioned_first_root
    )))

    compressed_root_completeness = np.zeros(
        (len(carrier), len(carrier)), dtype=complex
    )
    all_root_negative_residual = 0.0
    for effect in phase_effects:
        root, negative = psd_sqrt(effect)
        all_root_negative_residual = max(all_root_negative_residual, negative)
        compressed = root * same_cell
        compressed_root_completeness += compressed.conj().T @ compressed
    compressed_root_completeness_residual = float(np.max(np.abs(
        compressed_root_completeness - np.eye(len(carrier))
    )))
    compressed_root_survival_fraction = float(
        np.trace(compressed_root_completeness).real / len(carrier)
    )

    local_carrier = parent["rank_one_carrier"](4, (0, 2, 2))
    generators4 = make_generators(4)
    dual_generators4 = tuple(
        base["mod_inverse"](generator).T % MOD for generator in generators4
    )
    vectors6 = tuple(itertools.product(range(MOD), repeat=6))
    holonomy_orbits4 = sorted_orbits(vectors6, dual_generators4)
    local_effects = phase_effects_fft(local_carrier, holonomy_orbits4)
    local_normalization_residual = float(np.max(np.abs(
        sum(local_effects) - np.eye(len(local_carrier))
    )))
    local_span = base["operator_span_rank"](local_effects)
    local_algebra_dimension = base["generated_algebra_dimension"](local_effects)
    local_commutator, _ = maximum_commutator(local_effects)

    cell_ordered_indices = {}
    cell_projection_failures = 0
    for cell, indices in cells.items():
        map_matrix = parent["chart_map"](6, cell)
        section = parent["right_inverse"](map_matrix)
        projected_pairs = sorted(
            (key(carrier_array[index].reshape(2, 5) @ section % MOD), index)
            for index in indices
        )
        projected = tuple(pair[0] for pair in projected_pairs)
        cell_projection_failures += int(projected != local_carrier)
        cell_ordered_indices[cell] = tuple(pair[1] for pair in projected_pairs)

    conditioned_representative_blocks = []
    conditioned_block_uniformity_residual = 0.0
    ordered_cell_names = tuple(cell_ordered_indices)
    for effect in conditioned_effects:
        blocks = tuple(
            effect[np.ix_(cell_ordered_indices[cell], cell_ordered_indices[cell])]
            for cell in ordered_cell_names
        )
        conditioned_representative_blocks.append(blocks[0])
        conditioned_block_uniformity_residual = max(
            conditioned_block_uniformity_residual,
            max(float(np.max(np.abs(block - blocks[0]))) for block in blocks),
        )
    conditioned_plus_local_span = base["operator_span_rank"]((
        *local_effects,
        *conditioned_representative_blocks,
    ))

    context_instrument_normalization_residual = local_normalization_residual
    context_instrument_commutator = local_commutator
    context_instrument_algebra_dimension = len(cells) * local_algebra_dimension
    context_outcome_count = len(cells) * len(local_effects)

    permutations = tuple(itertools.permutations(range(6)))
    equivariant_parent_selections = parent_selection_count(permutations)
    permutation_maps = parent["permutation_maps"](carrier, 6)
    permutation_map_by_name = dict(permutation_maps)
    contextual_covariance_failures = 0
    for permutation in permutations:
        mapping = permutation_map_by_name[permutation]
        for cell, source_indices in cell_ordered_indices.items():
            target_cell = tuple(sorted(permutation[index] for index in cell))
            target_indices = cell_ordered_indices[target_cell]
            target_position = {
                global_index: position
                for position, global_index in enumerate(target_indices)
            }
            positions = tuple(
                target_position[mapping[index]] for index in source_indices
            )
            for effect in local_effects:
                transformed = np.zeros_like(effect)
                transformed[np.ix_(positions, positions)] = effect
                contextual_covariance_failures += int(
                    np.max(np.abs(transformed - effect)) > TOL
                )

    component_covariance_failures = 0
    for generator in generators6[:2]:
        mapping = tuple(
            carrier_index[key(generator @ weight % MOD)] for weight in carrier_array
        )
        for cell, source_indices in cell_ordered_indices.items():
            target_indices = cell_ordered_indices[cell]
            target_position = {
                global_index: position
                for position, global_index in enumerate(target_indices)
            }
            positions = tuple(
                target_position[mapping[index]] for index in source_indices
            )
            for effect in local_effects:
                transformed = np.zeros_like(effect)
                transformed[np.ix_(positions, positions)] = effect
                component_covariance_failures += int(
                    np.max(np.abs(transformed - effect)) > TOL
                )

    incidence_signatures = Counter(
        tuple(int(branch not in cell) for branch in range(6))
        for cell in cells
    )
    signature_is_bijective = len(incidence_signatures) == len(cells) and all(
        count == 1 for count in incidence_signatures.values()
    )

    decisions = {
        "unordered_parent_pair_is_the_unique_intrinsic_context_type": (
            len(cells) == 15
            and signature_is_bijective
            and equivariant_parent_selections == 0
        ),
        "raw_phase_instrument_crosses_support_contexts": (
            raw_commutator > TOL
            and max(off_block_fractions) > TOL
            and min(root_off_block_fractions) > TOL
            and compressed_root_completeness_residual > TOL
            and compressed_root_survival_fraction < 1 - TOL
        ),
        "support_conditional_expectation_selects_a_commuting_algebra": (
            conditioned_normalization_residual < TOL
            and conditioned_commutator < TOL
            and conditioned_algebra_dimension >= conditioned_span
            and conditioned_block_uniformity_residual < TOL
            and conditioned_plus_local_span == local_span == 4
        ),
        "context_first_roots_refoliate_but_are_not_the_old_roots": (
            context_first_root_commutator < TOL
            and max(
                first_negative,
                second_negative,
                conditioned_first_negative,
                conditioned_second_negative,
            ) < TOL
            and min(root_off_block_fractions) > TOL
        ),
        "context_first_instrument_is_fifteen_literal_C58_blocks": (
            cell_projection_failures == 0
            and len(holonomy_orbits4) == 7
            and local_normalization_residual < TOL
            and local_span == 4
            and local_algebra_dimension == 5
            and local_commutator < TOL
            and context_outcome_count == 105
            and context_instrument_algebra_dimension == 75
        ),
        "context_first_instrument_is_fully_covariant": (
            contextual_covariance_failures == 0
            and component_covariance_failures == 0
        ),
    }

    if conditioned_algebra_dimension == 17:
        resolution = (
            "MAXIMAL ABELIAN RESOLUTION: support context selects one diagonal "
            "axis in each of the two M2 multiplicity qubits"
        )
    elif conditioned_algebra_dimension == 15:
        resolution = (
            "CENTER ERASURE: support conditioning removes both multiplicity "
            "qubits rather than resolving them"
        )
    elif conditioned_algebra_dimension == 5:
        resolution = (
            "LOCAL-ALGEBRA COLLAPSE: support conditioning removes coherent "
            "inter-support recoupling and leaves one symmetry-diagonal copy "
            "of D55's five-dimensional Abelian algebra"
        )
    else:
        resolution = (
            f"PARTIAL/OTHER RESOLUTION: conditioned algebra dimension "
            f"{conditioned_algebra_dimension} requires separate classification"
        )

    result = {
        "title": "K_(2,6) overlap-context conditional-refoliation gate",
        "scope": {
            "carrier": "D58 360-state four-support K_(2,6) carrier",
            "raw_instrument": "D59 uniform global holonomy-orbit phase read",
            "candidate_context": "intrinsic minimal four-branch support, equivalently the unordered pair of containing K_(2,5) faces",
        },
        "analytic_context": {
            "support_cell_count": len(cells),
            "parent_incidence_signature_count": len(incidence_signatures),
            "equivariant_deterministic_single_parent_selections": equivariant_parent_selections,
            "theorem": "a transposition in the stabilizer of an unordered parent pair exchanges its two members, so no S6-equivariant distinguished parent exists",
        },
        "raw_global_phase": {
            "orbit_effect_count": len(phase_effects),
            "maximum_commutator": raw_commutator,
            "maximum_commutator_pair": raw_pair,
            "off_support_block_fraction_range": (min(off_block_fractions), max(off_block_fractions)),
            "selected_root_off_support_fractions": root_off_block_fractions,
            "commutator_after_simply_compressing_old_roots": compressed_raw_root_commutator,
            "compressed_old_root_completeness_residual": compressed_root_completeness_residual,
            "compressed_old_root_survival_fraction": compressed_root_survival_fraction,
            "all_root_negative_eigenvalue_residual": all_root_negative_residual,
        },
        "support_conditioned_global_phase": {
            "effect_span": conditioned_span,
            "generated_algebra_dimension": conditioned_algebra_dimension,
            "normalization_residual": conditioned_normalization_residual,
            "maximum_effect_commutator": conditioned_commutator,
            "maximum_effect_commutator_pair": conditioned_commutator_pair,
            "context_first_root_commutator_for_raw_worst_pair": context_first_root_commutator,
            "multiplicity_resolution": resolution,
            "maximum_cross_context_block_residual": conditioned_block_uniformity_residual,
            "representative_blocks_plus_D55_effect_span": conditioned_plus_local_span,
        },
        "context_first_local_instrument": {
            "context_outcomes": len(cells),
            "phase_orbits_per_context": len(local_effects),
            "total_outcomes": context_outcome_count,
            "local_effect_span": local_span,
            "local_generated_algebra_dimension": local_algebra_dimension,
            "global_direct_sum_algebra_dimension": context_instrument_algebra_dimension,
            "normalization_residual": context_instrument_normalization_residual,
            "maximum_effect_commutator": context_instrument_commutator,
            "cell_projection_failures": cell_projection_failures,
            "S6_covariance_failures": contextual_covariance_failures,
            "GL2_generator_covariance_failures": component_covariance_failures,
        },
        "decisions": decisions,
        "all_tests_pass": all(decisions.values()),
        "verdict": (
            "PASS: intrinsic support context restores conditional refoliation, "
            "but only through a new context-first instrument; the old global "
            "phase branches do not secretly refoliate conditionally"
            if all(decisions.values()) else
            "FAIL: intrinsic support context does not supply the registered conditional repair"
        ),
        "status": {
            "D60": "derived_contract: the unordered two-parent incidence record is equivalent to minimal four-support and no covariant single-parent pointer exists",
            "D61": "derived_contract: support conditional expectation classifies how the two D59 multiplicity qubits are resolved",
            "C61": "conditional_extension: publishing support first and applying the literal C58 phase instrument in that cell gives a normalized 105-outcome covariant commuting instrument",
        },
        "limitations": [
            "C61 is a new context-first instrument, not a proof that D59's old branches conditionally commute",
            "publishing or otherwise superselecting minimal support is not selected by the kinematics",
            "the test establishes local phase refoliation, not append/growth refoliation on arbitrary causets",
            "no geometry response, publication trigger, cosmological state, or continuum limit is selected",
        ],
        "premortem": {
            "analytic_test_first": "CLEAN: the no-parent-pointer theorem and support PVM precede numerical algebra closure",
            "observable": "CLEAN: context is the intrinsic character-support vanishing locus and its complete parent-incidence signature",
            "smuggled_assumption": "CLEAN WITH STATUS: support publication is explicitly C61 conditional, not a derived law",
            "physical_vs_algorithmic": "CLEAN: all 720 S6 permutations and GL2 generators are tested",
            "scale": "CLEAN WITH LIMIT: exact finite algebra result only",
            "simplest_alternative": "CLEAN: old-root compression is tested separately from rebuilding context-first roots",
            "falsifier": "noncommuting conditioned effects, a nonliteral C58 cell, failed covariance, or an equivariant single-parent selector rejects the construction",
        },
    }

    JSON_PATH.write_text(json.dumps(serializable(result), indent=2) + "\n", encoding="utf-8")
    report = f"""# K_(2,6) overlap-context refoliation gate result

## Verdict

**{result['verdict']}**

## Intrinsic context

Each D58 basis character has one minimal four-branch support, equivalently an
unordered pair of containing five-branch parent faces.  All fifteen incidence
signatures are distinct.  Exhaustion finds

```text
S6-equivariant deterministic choices of one parent from each pair: {equivariant_parent_selections}.
```

The obstruction is elementary: the pair stabilizer contains its swap.  A
single-parent pointer would break covariance; the unordered pair is the
minimal intrinsic context.

## Does the old instrument already work conditionally?

No.  Its effect off-context Frobenius fractions range from
`{min(off_block_fractions):.6f}` to `{max(off_block_fractions):.6f}`.  The
positive roots of its worst noncommuting pair leak across support cells by
fractions `{root_off_block_fractions[0]:.6f}` and
`{root_off_block_fractions[1]:.6f}`.  Merely block-compressing the old roots
does make them commute, but the complete compressed family has survival
fraction only `{compressed_root_survival_fraction:.6f}` and completeness
residual `{compressed_root_completeness_residual:.3e}`.  It is therefore a
heralded no-context-change branch, not a normalized instrument.

Thus "condition on context" cannot be used as a reinterpretation of D59's
existing branches.

## Canonical support conditional expectation

Apply the intrinsic block expectation

```text
Delta_T(E) = sum_T P_T E P_T.
```

The 23 conditioned effects normalize to residual
`{conditioned_normalization_residual:.3e}`, span dimension
{conditioned_span}, generate dimension {conditioned_algebra_dimension}, and
commute to residual `{conditioned_commutator:.3e}`.

**{resolution}.**  Rebuilding the positive roots after this expectation makes
the old worst pair commute to `{context_first_root_commutator:.3e}`.

## Constructive context-first instrument

Every one of the fifteen support cells projects literally to D55's 24-state
carrier.  On each cell, use C58's seven phase-orbit effects.  This gives

```text
15 support contexts x 7 local phase outcomes = 105 outcomes,
observable algebra = direct-sum_(15 cells) C^5,
dimension = 75.
```

It normalizes, its effects commute, all 720 `S6` covariance checks pass, and
the internal `GL(2,3)` generator checks pass.

This is a valid conditional construction, not a selected law.  It requires
support to be published or superselected before the phase read.  The D59
global coherent instrument and this context-first instrument are physically
different.
"""
    REPORT_PATH.write_text(report, encoding="utf-8")

    print("=== K_(2,6) overlap-context refoliation gate ===")
    print("equivariant single-parent choices :", equivariant_parent_selections)
    print("raw / conditioned commutator      : %.3e / %.3e" % (raw_commutator, conditioned_commutator))
    print("conditioned span / algebra        :", conditioned_span, "/", conditioned_algebra_dimension)
    print("old-root compressed commutator    : %.3e" % compressed_raw_root_commutator)
    print("old-root compressed survival      : %.6f" % compressed_root_survival_fraction)
    print("context-first root commutator     : %.3e" % context_first_root_commutator)
    print("context instrument outcomes/algebra:", context_outcome_count, "/", context_instrument_algebra_dimension)
    print("S6 / GL2 covariance failures      :", contextual_covariance_failures, "/", component_covariance_failures)
    print("RESOLUTION:", resolution)
    print("VERDICT:", result["verdict"])
    if not all(decisions.values()):
        print("FAILED:", [name for name, passed in decisions.items() if not passed])
        raise AssertionError("overlap-context refoliation gate failed")


if __name__ == "__main__":
    main()
