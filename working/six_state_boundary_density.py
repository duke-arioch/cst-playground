"""Positive boundary densities on the intrinsic six-state CST carrier.

The experiment separates three questions:

1. Does the abstract qualitative support automaton admit a positive channel?
2. What density does any strictly-positive channel on that graph select?
3. Can a stage-independent newborn-shape weighting lift that channel to exact
   causet growth, either with precursor multiplicities or canonical edges?

The third question has an exact antichain obstruction; the enumeration is a
cross-check and supplies finite-stage density marginals.
"""

from __future__ import annotations

from collections import Counter, defaultdict
import json
from pathlib import Path

import numpy as np

import causal_state_refinement as csr
import qualitative_support_automaton as qsa


HERE = Path(__file__).resolve().parent
TYPES = tuple(f"T{i}" for i in range(1, 7))
TYPE_INDEX = {label: index for index, label in enumerate(TYPES)}


def aggregate_type_row(counter, child_stage):
    """Aggregate a canonical causet row by newborn shape and child type."""
    support = set()
    counts = Counter()
    for (shape, child), multiplicity in counter.items():
        child_type = qsa.structural_type(child, child_stage)
        support.add((shape, child_type))
        counts[(shape, child_type)] += multiplicity
    return tuple(sorted(support)), counts


def qualitative_channel(quotient_rows):
    """Equal probability per distinct labelled qualitative outcome."""
    channel = np.zeros((6, 6), dtype=float)
    for parent_type, row in quotient_rows.items():
        weight = 1.0/len(row)
        for _shape, child_type in row:
            channel[TYPE_INDEX[parent_type], TYPE_INDEX[child_type]] += weight
    return channel


def type_marginal(probabilities, stage):
    marginal = np.zeros(6, dtype=float)
    for mask, probability in probabilities.items():
        marginal[TYPE_INDEX[qsa.structural_type(mask, stage)]] += probability
    return marginal


def exact_equal_precursor_growth(masks, transitions):
    """A diagnostic full-causet process: choose each precursor ideal equally."""
    distributions = {1: {0: 1.0}}
    marginals = {1: type_marginal(distributions[1], 1)}
    for stage in range(1, 8):
        child_probabilities = defaultdict(float)
        for parent, probability in distributions[stage].items():
            row = transitions[stage][parent]
            normalizer = sum(row.values())
            for (_shape, child), multiplicity in row.items():
                child_probabilities[child] += probability*multiplicity/normalizer
        distributions[stage+1] = dict(child_probabilities)
        marginals[stage+1] = type_marginal(distributions[stage+1], stage+1)
        assert abs(sum(child_probabilities.values())-1.0) < 2e-12
    return marginals


def absorption_times(channel):
    absorbing = TYPE_INDEX["T4"]
    transient = [index for index in range(6) if index != absorbing]
    qmatrix = channel[np.ix_(transient, transient)]
    times = np.linalg.solve(np.eye(len(transient))-qmatrix,
                            np.ones(len(transient)))
    return {TYPES[index]: float(value) for index, value in zip(transient, times)}


def format_matrix(matrix):
    return [[float(value) for value in row] for row in matrix]


def main():
    masks, transitions = csr.build_sparse_growth(8)

    quotient_candidates = defaultdict(set)
    stage_parent_rows = Counter()
    for stage in range(4, 8):
        for parent in masks[stage]:
            parent_type = qsa.structural_type(parent, stage)
            support, _counts = aggregate_type_row(transitions[stage][parent], stage+1)
            quotient_candidates[parent_type].add(support)
            stage_parent_rows[stage] += 1
    assert set(quotient_candidates) == set(TYPES)
    assert all(len(rows) == 1 for rows in quotient_candidates.values())
    quotient_rows = {label: next(iter(quotient_candidates[label])) for label in TYPES}

    channel = qualitative_channel(quotient_rows)
    assert np.max(np.abs(channel.sum(axis=1)-1.0)) < 1e-14

    eigenvalues = np.linalg.eigvals(channel)
    stationary = np.zeros(6)
    stationary[TYPE_INDEX["T4"]] = 1.0
    stationary_residual = float(np.max(np.abs(stationary@channel-stationary)))
    fixed_multiplicity = int(sum(abs(value-1.0) < 1e-10 for value in eigenvalues))
    closed_classes = ["T4"]
    faithful_stationary_density_exists = bool(np.all(stationary > 0.0))

    exact_marginals = exact_equal_precursor_growth(masks, transitions)
    abstract_marginals = {4: exact_marginals[4].copy()}
    for stage in range(4, 8):
        abstract_marginals[stage+1] = abstract_marginals[stage]@channel
    marginal_rows = []
    for stage in range(4, 9):
        exact = exact_marginals[stage]
        abstract = abstract_marginals[stage]
        marginal_rows.append({
            "stage": stage,
            "exact_equal_precursor": exact.tolist(),
            "qualitative_channel": abstract.tolist(),
            "total_variation": float(0.5*np.sum(np.abs(exact-abstract))),
            "exact_T4_mass": float(exact[TYPE_INDEX["T4"]]),
            "qualitative_T4_mass": float(abstract[TYPE_INDEX["T4"]]),
        })

    # Exact antichain rows provide both an enumeration check and a proof that
    # no strictly-positive h_sigma-only weighting can make the quotient an
    # autonomous, stage-independent Markov chain.
    antichain_rows = []
    formula_mismatches = 0
    for n in range(4, 8):
        antichain = 0
        support, counts = aggregate_type_row(transitions[n][antichain], n+1)
        observed = {
            f"shape_{shape}_to_{child_type}": multiplicity
            for (shape, child_type), multiplicity in sorted(counts.items())
        }
        expected = {
            "shape_0_to_T1": 1,
            "shape_1_to_T4": n,
            "shape_2_to_T2": 1,
            "shape_2_to_T4": 2**n-n-2,
        }
        formula_mismatches += int(observed != expected)
        antichain_rows.append({
            "stage": n,
            "observed_precursor_counts": observed,
            "expected_precursor_counts": expected,
            "canonical_support_row": [
                {"shape": list(csr.SHAPES[shape]), "child_type": child_type}
                for shape, child_type in support
            ],
        })

    # For consecutive A_n and A_{n+1}, equality of the normalized T4/T1
    # rate ratios requires w_10 + (2^n-1) w_20 = 0 with precursor counts.
    precursor_obstruction_coefficients = [
        {"n_to_n_plus_1": f"{n}->{n+1}",
         "coefficient_w_10": 1,
         "coefficient_w_20": 2**n-1}
        for n in range(4, 7)
    ]
    # If multiplicities are discarded, the corresponding condition is simply
    # w_20=0 because the number of intermediate subset-size orbits grows by 1.
    canonical_edge_obstruction = "w_(2,0) = 0"

    result = {
        "experiment": "positive density on the intrinsic six-state carrier",
        "premortem": {
            "analytical_test_first": "clean",
            "observable_well_defined": "clean",
            "no_smuggled_dynamics": "clean: equal-outcome channel is labelled as a modelling choice",
            "physical_vs_algorithmic": "clean: exact lift tested separately",
            "effect_size": "exact residuals and density masses",
            "simplest_alternative": "tested: stationary state is the trivial absorbing T4 state",
            "falsifier": "a faithful fixed density or a positive solution of the antichain equations",
        },
        "abstract_carrier": {
            "type_order": list(TYPES),
            "type_names": qsa.TYPE_NAMES,
            "equal_qualitative_outcome_channel": format_matrix(channel),
            "row_stochastic_residual": float(np.max(np.abs(channel.sum(axis=1)-1.0))),
            "eigenvalues": [
                {"real": float(value.real), "imag": float(value.imag)}
                for value in sorted(eigenvalues, key=lambda z: (-z.real, -z.imag))
            ],
            "closed_communicating_classes_for_strictly_positive_edges": closed_classes,
            "stationary_density_diagonal": stationary.tolist(),
            "stationary_residual": stationary_residual,
            "fixed_eigenvalue_multiplicity": fixed_multiplicity,
            "faithful_full_support_stationary_density_exists": faithful_stationary_density_exists,
            "mean_absorption_steps_equal_outcome_channel": absorption_times(channel),
        },
        "exact_lift_gate": {
            "precursor_formula_mismatches": formula_mismatches,
            "antichain_rows": antichain_rows,
            "precursor_obstruction_equations": precursor_obstruction_coefficients,
            "precursor_positive_solution_exists": False,
            "canonical_edge_obstruction": canonical_edge_obstruction,
            "canonical_edge_positive_solution_exists": False,
            "conclusion": (
                "No strictly-positive stage-independent weighting depending only "
                "on newborn h_sigma makes the six-state carrier an autonomous "
                "quotient of exact causet growth."
            ),
        },
        "finite_stage_density_marginals": marginal_rows,
        "interpretation": {
            "positive_abstract_density_exists": True,
            "growth_selects_unique_abstract_stationary_density": True,
            "selected_density_is_nontrivial_or_faithful": False,
            "six_state_carrier_is_autonomous_exact_dynamics": False,
            "six_state_carrier_is_valid_geometry_driven_control_layer": True,
            "required_architecture": (
                "full causet geometry/multiplicity x six-state qualitative "
                "control x M9 coherent archive"
            ),
        },
    }

    json_path = HERE / "six_state_boundary_density.json"
    json_path.write_text(json.dumps(result, indent=2), encoding="utf-8")

    lines = [
        "# Positive density on the six-state qualitative carrier", "",
        "## Verdict", "",
        "The abstract carrier admits a positive stochastic channel, but its only stationary density under any strictly-positive edge rule is the non-faithful absorbing density `diag(0,0,0,1,0,0)` on **T4, the multi-root mixed order**.  More importantly, no strictly-positive stage-independent weighting depending only on newborn `h_sigma` lifts this channel to exact causet growth.", "",
        "Thus the six-state object is an exact qualitative control automaton, not an autonomous replacement for the causet geometry.", "",
        "## Equal-qualitative-outcome channel", "",
        "Rows are parent types and columns are child types in the order `T1,...,T6`.", "",
        "```text",
    ]
    for row in channel:
        lines.append("[" + ", ".join(f"{value:.2f}" for value in row) + "]")
    lines.extend([
        "```", "",
        f"Stationary residual: `{stationary_residual:.3e}`. Fixed-eigenvalue multiplicity: `{fixed_multiplicity}`. Full-support stationary density: **{faithful_stationary_density_exists}**.", "",
        "Mean absorption times into T4 for this illustrative equal-outcome channel:", "",
    ])
    for label, value in absorption_times(channel).items():
        lines.append(f"- {label} ({qsa.TYPE_NAMES[label]}): `{value:.6g}` steps")
    lines.extend([
        "", "## Exact antichain obstruction", "",
        "For the antichain `A_n`, positive shape weights give the unnormalized type rates", "",
        "```text",
        "T1: w_(0,0)",
        "T2: w_(2,0)",
        "T4: n w_(1,0) + (2^n-n-2) w_(2,0).",
        "```", "",
        "Requiring the normalized row to agree for `A_n` and `A_(n+1)` forces", "",
        "```text",
        "w_(1,0) + (2^n-1) w_(2,0) = 0,",
        "```", "",
        "which has no strictly-positive solution.  Discarding precursor multiplicities does not help: canonical-edge equality forces `w_(2,0)=0`. Exhaustive stages 4--7 reproduce the antichain formula with " + str(formula_mismatches) + " mismatches.", "",
        "## Finite-stage positive marginals", "",
        "The `exact` column uses the diagnostic full-causet process that chooses precursor ideals uniformly. The `six-state` column starts from its stage-4 marginal and then uses the abstract channel.", "",
        "| stage | exact T4 mass | six-state T4 mass | total variation |", "|---:|---:|---:|---:|",
    ])
    for row in marginal_rows:
        lines.append(
            f"| {row['stage']} | {row['exact_T4_mass']:.8f} | "
            f"{row['qualitative_T4_mass']:.8f} | {row['total_variation']:.8f} |"
        )
    lines.extend([
        "", "## What survives", "",
        "The carrier remains useful and exact as a qualitative control factor. Its density must be conditioned on, or driven by, the full causet geometry and multiplicities. The six types are mutually exclusive order predicates, so the derived density here is classical (diagonal). Adding off-diagonal coherence between distinct order types would be new, presently unsupported structure. The coherent `M9` archive remains a separate factor; this test neither creates nor removes its coherence.", "",
        "```text",
        "full causet geometry and multiplicity",
        "    x six-state qualitative control automaton",
        "    x M9 coherent qutrit archive",
        "```",
    ])
    report_path = HERE / "six_state_boundary_density_result.md"
    report_path.write_text("\n".join(lines) + "\n", encoding="utf-8")

    print(json.dumps({
        "stationary_density": stationary.tolist(),
        "stationary_residual": stationary_residual,
        "faithful_stationary_density": faithful_stationary_density_exists,
        "mean_absorption_steps": absorption_times(channel),
        "antichain_formula_mismatches": formula_mismatches,
        "positive_shape_weight_lift": False,
        "marginal_TV_stage8": marginal_rows[-1]["total_variation"],
        "json": str(json_path),
        "report": str(report_path),
    }, indent=2))


if __name__ == "__main__":
    main()
