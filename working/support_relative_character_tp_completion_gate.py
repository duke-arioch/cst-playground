"""Natural trace-preserving completion of the coherent F3^2 sum-fibre fold.

For two append labels x,y, use s=x+y and q=x-y.  The successful coherent
fold is the zero Fourier outcome of q.  All nine relative characters give

    K_r |x,y> = |G|^(-1/2) chi_r(x-y) |x+y>,

and together form a trace-preserving instrument.  We test whether nonzero
outcomes are natural symmetry byproducts and whether the unconditioned channel
flows to coherent Haar or to a mixed fixed point.  Arbitrary state-dependent
unitaries are excluded because they trivially re-prepare any desired state.
Nothing in this exploratory gate is adopted into the programme.
"""

from __future__ import annotations

import itertools
import json
import math
from pathlib import Path
import sys

import numpy as np


HERE = Path(__file__).resolve().parent
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))

import local_kernel_group_scan as growth  # noqa: E402
from append_only_hesse_cech_descent_gate import (  # noqa: E402
    MOD,
    add,
    closed_histories,
    hesse_frame,
    negate,
    quotient_fold,
)
from append_only_triple_growth_state_gate import state_metrics  # noqa: E402


TOL = 1.0e-10
JSON_PATH = HERE / "support_relative_character_tp_completion_gate.json"
REPORT_PATH = HERE / "support_relative_character_tp_completion_gate_result.md"


def serializable(value):
    if isinstance(value, dict):
        return {str(key): serializable(item) for key, item in value.items()}
    if isinstance(value, (tuple, list)):
        return [serializable(item) for item in value]
    if isinstance(value, np.ndarray):
        return serializable(value.tolist())
    if isinstance(value, np.generic):
        return value.item()
    if isinstance(value, complex):
        return [float(value.real), float(value.imag)]
    return value


def subtract(left, right):
    return tuple((a - b) % MOD for a, b in zip(left, right))


def scale(scalar, value):
    return tuple((scalar * entry) % MOD for entry in value)


def character(label, value):
    omega = np.exp(2j * np.pi / MOD)
    return omega ** (sum(a * b for a, b in zip(label, value)) % MOD)


def matrix_vector(matrix, value):
    return tuple(
        sum(matrix[row][column] * value[column] for column in range(2)) % MOD
        for row in range(2)
    )


def determinant(matrix):
    return (matrix[0][0] * matrix[1][1]
            - matrix[0][1] * matrix[1][0]) % MOD


def affine_character_action(state, matrix, translation, phase_label,
                            labels, label_index):
    output = np.zeros_like(state)
    for index, value in enumerate(labels):
        target = add(matrix_vector(matrix, value), translation)
        output[label_index[target]] = character(phase_label, value) * state[index]
    return output


def density_trace_distance(first, second):
    difference = (first - second + (first - second).conj().T) / 2.0
    return 0.5 * float(np.sum(np.abs(np.linalg.eigvalsh(difference))))


def density_purity(density):
    return float(np.real_if_close(np.trace(density @ density)))


def relative_character_kraus(labels, label_index):
    dimension = len(labels)
    words = tuple(itertools.product(labels, repeat=2))
    kraus = []
    for outcome in labels:
        operator = np.zeros((dimension, dimension ** 2), dtype=complex)
        for column, (first, second) in enumerate(words):
            total = add(first, second)
            relative = subtract(first, second)
            operator[label_index[total], column] = (
                character(outcome, relative) / math.sqrt(dimension)
            )
        kraus.append(operator)
    return words, kraus


def block_channel(density, labels, label_index):
    """Trace out q after the reversible (x,y)->(s=x+y,q=x-y) map."""
    dimension = len(labels)
    output = np.zeros((dimension, dimension), dtype=complex)
    inverse_two = 2  # 2*2 = 1 mod 3
    for s_index, s in enumerate(labels):
        for t_index, t in enumerate(labels):
            for relative in labels:
                first_s = scale(inverse_two, add(s, relative))
                second_s = scale(inverse_two, subtract(s, relative))
                first_t = scale(inverse_two, add(t, relative))
                second_t = scale(inverse_two, subtract(t, relative))
                output[s_index, t_index] += (
                    density[label_index[first_s], label_index[first_t]]
                    * density[label_index[second_s], label_index[second_t]]
                )
    return output


def closer_density(density, histories, order, labels):
    history_index = {history: index for index, history in enumerate(histories)}
    output = np.zeros((len(histories), len(histories)), dtype=complex)
    pairs = tuple(itertools.product(labels, repeat=2))
    pair_to_history = []
    for first, second in pairs:
        entries = [None, None, None]
        entries[order[0]] = first
        entries[order[1]] = second
        entries[order[2]] = negate(add(first, second))
        pair_to_history.append(history_index[tuple(entries)])
    two_copy = np.kron(density, density)
    for row, history_row in enumerate(pair_to_history):
        for column, history_column in enumerate(pair_to_history):
            output[history_row, history_column] = two_copy[row, column]
    return output


def fourier_matrix(labels):
    dimension = len(labels)
    return np.asarray([
        [character(momentum, value) / math.sqrt(dimension) for value in labels]
        for momentum in labels
    ])


def main():
    labels, _hesse_states, comparison, _parity = hesse_frame()
    labels = tuple(labels)
    label_index = {label: index for index, label in enumerate(labels)}
    dimension = len(labels)
    histories = closed_histories(labels)
    orders = tuple(itertools.permutations(range(3)))
    fold, quotient_labels = quotient_fold(histories, labels)
    terminal = comparison @ fold
    terminal_effect = terminal.conj().T @ terminal

    group = growth.cyclic_group(MOD)
    scalar_weight = np.exp(-growth.BETA * group.distance)
    scalar_probability = scalar_weight / np.sum(scalar_weight)
    microscopic_probability = np.asarray([
        scalar_probability[label[0]] * scalar_probability[label[1]]
        for label in labels
    ])
    amplitude = np.sqrt(microscopic_probability).astype(complex)
    initial_density = np.outer(amplitude, amplitude.conj())
    haar = np.full(dimension, 1.0 / math.sqrt(dimension), dtype=complex)
    haar_density = np.outer(haar, haar.conj())
    maximally_mixed = np.eye(dimension) / dimension

    # Exact Kraus completeness and instrument outcome states.
    _words, kraus = relative_character_kraus(labels, label_index)
    completeness = sum(operator.conj().T @ operator for operator in kraus)
    completeness_residual = float(np.max(np.abs(
        completeness - np.eye(dimension ** 2)
    )))
    input_state = np.kron(amplitude, amplitude)
    raw_outcomes = [operator @ input_state for operator in kraus]
    outcome_probabilities = np.asarray([
        float(np.vdot(state, state).real) for state in raw_outcomes
    ])
    probability_sum_residual = abs(float(np.sum(outcome_probabilities)) - 1.0)
    conditional_states = [
        state / math.sqrt(probability)
        for state, probability in zip(raw_outcomes, outcome_probabilities)
    ]
    target = conditional_states[label_index[(0, 0)]]
    independent_zero_fold = np.zeros(dimension, dtype=complex)
    for first_index, first in enumerate(labels):
        for second_index, second in enumerate(labels):
            independent_zero_fold[label_index[add(first, second)]] += (
                amplitude[first_index] * amplitude[second_index]
                / math.sqrt(dimension)
            )
    zero_fold_state_residual = float(np.max(np.abs(
        raw_outcomes[label_index[(0, 0)]] - independent_zero_fold
    )))

    # Exhaust a deliberately generous natural correction family:
    # |s> -> chi_c(s)|A s+b>, A in GL(2,3), b,c in F3^2.
    gl_matrices = tuple(
        matrix
        for entries in itertools.product(range(MOD), repeat=4)
        for matrix in (((entries[0], entries[1]),
                        (entries[2], entries[3])),)
        if determinant(matrix) != 0
    )
    correction_rows = []
    corrected_states = []
    exact_nonzero_corrections = 0
    for outcome_index, outcome in enumerate(labels):
        state = conditional_states[outcome_index]
        # Rearrangement inequality: this is the best possible fidelity under
        # every monomial unitary (all 9! basis permutations and arbitrary
        # diagonal phases), so it is an upper bound on the natural subgroup.
        monomial_amplitude_overlap = float(np.dot(
            np.sort(np.abs(target)), np.sort(np.abs(state))
        ))
        arbitrary_monomial_fidelity_bound = monomial_amplitude_overlap ** 2
        best_fidelity = -1.0
        best_state = None
        best_parameters = None
        for matrix in gl_matrices:
            for translation in labels:
                for phase_label in labels:
                    candidate = affine_character_action(
                        state, matrix, translation, phase_label,
                        labels, label_index
                    )
                    fidelity = float(abs(np.vdot(target, candidate)) ** 2)
                    if fidelity > best_fidelity:
                        best_fidelity = fidelity
                        best_state = candidate
                        best_parameters = {
                            "matrix": matrix,
                            "translation": translation,
                            "phase_label": phase_label,
                        }
        exact = best_fidelity > 1.0 - TOL
        if outcome != (0, 0):
            exact_nonzero_corrections += int(exact)
        correction_rows.append({
            "outcome": outcome,
            "probability": outcome_probabilities[outcome_index],
            "best_affine_character_fidelity": best_fidelity,
            "best_arbitrary_monomial_fidelity_bound": (
                arbitrary_monomial_fidelity_bound
            ),
            "exactly_correctable": exact,
            "best_parameters": best_parameters,
        })
        corrected_states.append(best_state)

    optimistically_corrected_density = sum(
        probability * np.outer(state, state.conj())
        for probability, state in zip(outcome_probabilities, corrected_states)
    )
    corrected_fidelity = float(np.real(
        np.vdot(target, optimistically_corrected_density @ target)
    ))
    corrected_purity = density_purity(optimistically_corrected_density)

    # Ignoring the outcome gives a natural TP channel. Cross-check its two forms.
    kraus_unconditioned = sum(
        np.outer(state, state.conj()) for state in raw_outcomes
    )
    coordinate_unconditioned = block_channel(
        initial_density, labels, label_index
    )
    channel_representation_residual = float(np.max(np.abs(
        kraus_unconditioned - coordinate_unconditioned
    )))

    fourier = fourier_matrix(labels)
    initial_fourier_population = np.real(np.diag(
        fourier @ initial_density @ fourier.conj().T
    ))
    selected_layers = {0, 1, 2, 3, 4, 5, 6, 8, 10}
    layer_rows = []
    current = initial_density.copy()
    for layer in range(11):
        if layer in selected_layers:
            closer_states = [
                closer_density(current, histories, order, labels)
                for order in orders
            ]
            dgc_trace_distance = max(
                density_trace_distance(first, second)
                for first, second in itertools.combinations(closer_states, 2)
            )
            metrics = state_metrics(
                closer_states[0], fold, terminal_effect, quotient_labels
            )
            fourier_population = np.real(np.diag(
                fourier @ current @ fourier.conj().T
            ))
            layer_rows.append({
                "layer": layer,
                "microscopic_labels_per_block": 2 ** layer,
                "trace_residual": abs(float(np.trace(current).real) - 1.0),
                "purity": density_purity(current),
                "trace_distance_to_coherent_Haar": density_trace_distance(
                    current, haar_density
                ),
                "trace_distance_to_maximally_mixed": density_trace_distance(
                    current, maximally_mixed
                ),
                "computational_diagonal_TV_to_Haar": 0.5 * float(np.sum(
                    np.abs(np.real(np.diag(current)) - 1.0 / dimension)
                )),
                "Fourier_diagonal_TV_to_Haar": 0.5 * float(np.sum(
                    np.abs(fourier_population - 1.0 / dimension)
                )),
                "closer_DGC_trace_distance": dgc_trace_distance,
                "Hesse_interference": metrics["terminal_interference"],
                "Hesse_probability": metrics["terminal_Hesse_probability"],
                "Hesse_fold_success": metrics["fold_success_probability"],
            })
        if layer < 10:
            current = block_channel(current, labels, label_index)
            current = (current + current.conj().T) / 2.0

    # Boundary controls: coherent Haar and maximally mixed are both exact fixed points.
    haar_fixed_residual = float(np.max(np.abs(
        block_channel(haar_density, labels, label_index) - haar_density
    )))
    mixed_fixed_residual = float(np.max(np.abs(
        block_channel(maximally_mixed, labels, label_index) - maximally_mixed
    )))
    positivity_floor = min(
        float(np.min(np.linalg.eigvalsh(
            block_channel(initial_density, labels, label_index)
        ))),
        float(np.min(np.linalg.eigvalsh(current))),
    )

    last = layer_rows[-1]
    decisions = {
        "relative_character_Kraus_family_is_trace_preserving": bool(
            completeness_residual < TOL and probability_sum_residual < TOL
        ),
        "zero_outcome_is_previous_coherent_fold": bool(
            zero_fold_state_residual < TOL
        ),
        "all_nonzero_outcomes_have_natural_byproduct_corrections": bool(
            exact_nonzero_corrections == dimension - 1
        ),
        "any_nonzero_outcome_is_correctable_by_arbitrary_monomial_unitary": bool(
            any(
                row["best_arbitrary_monomial_fidelity_bound"] > 1.0 - TOL
                for row in correction_rows if tuple(row["outcome"]) != (0, 0)
            )
        ),
        "outcome_ignored_channel_retains_some_finite_scale_coherence": bool(
            abs(layer_rows[1]["Hesse_interference"]) > 1.0e-6
        ),
        "outcome_ignored_channel_flows_to_coherent_Haar": bool(
            last["trace_distance_to_coherent_Haar"] < 1.0e-6
        ),
        "outcome_ignored_channel_flows_to_maximally_mixed": bool(
            last["trace_distance_to_maximally_mixed"] < 1.0e-6
        ),
        "DGC_is_restored_by_decoherence_rather_than_coherent_Haar": bool(
            last["closer_DGC_trace_distance"] < 1.0e-6
            and last["trace_distance_to_maximally_mixed"] < 1.0e-6
            and abs(last["Hesse_interference"]) < 1.0e-6
        ),
        "natural_TP_completion_derives_coherent_Haar_state": False,
        "programme_adoption": False,
    }

    result = {
        "experiment": "relative-character TP completion of coherent F3^2 blocking",
        "scope": {
            "group": "F3^2",
            "block": "two labels -> sum label, relative coordinate discarded",
            "programme_adoption": False,
        },
        "instrument": {
            "kraus_formula": "K_r|x,y> = 9^(-1/2) chi_r(x-y)|x+y>",
            "outcome_count": dimension,
            "completeness_residual": completeness_residual,
            "probability_sum_residual": probability_sum_residual,
            "zero_outcome_probability": outcome_probabilities[
                label_index[(0, 0)]
            ],
            "zero_fold_state_residual": zero_fold_state_residual,
            "nonzero_total_probability": 1.0 - outcome_probabilities[
                label_index[(0, 0)]
            ],
            "coordinate_vs_Kraus_channel_residual": channel_representation_residual,
        },
        "natural_correction_search": {
            "family": "chi_c(s)|A s+b>, A in GL(2,3), b,c in F3^2",
            "family_size_per_outcome": len(gl_matrices) * dimension ** 2,
            "GL_matrix_count": len(gl_matrices),
            "exactly_correctable_nonzero_outcomes": exact_nonzero_corrections,
            "outcomes": correction_rows,
            "optimistically_corrected_mixture_fidelity_to_zero_outcome": corrected_fidelity,
            "optimistically_corrected_mixture_purity": corrected_purity,
            "scope_warning": (
                "arbitrary state-dependent U(d) corrections are excluded because "
                "they trivially prepare the target and encode the heat state"
            ),
        },
        "unconditioned_iteration": {
            "layers": layer_rows,
            "initial_Fourier_population": initial_fourier_population,
            "Haar_fixed_residual": haar_fixed_residual,
            "maximally_mixed_fixed_residual": mixed_fixed_residual,
            "minimum_positivity_eigenvalue": positivity_floor,
            "analytic_diagonal_mechanism": (
                "both computational and Fourier populations undergo full-support "
                "finite-group mixing under the sum/relative-coordinate transform"
            ),
        },
        "decisions": decisions,
        "premortem": {
            "analytic_first": (
                "Kraus completeness and the (x,y)<->(s,q) bijection are exact"
            ),
            "observable": (
                "density trace distance distinguishes coherent Haar from I/9"
            ),
            "smuggled_assumption": (
                "corrections are limited to declared affine/character symmetries"
            ),
            "algorithm_artifact": (
                "Kraus summation and coordinate partial trace must agree"
            ),
            "effect_size": (
                "branch probabilities, correction fidelities, purity, DGC and "
                "Hesse interference are all reported"
            ),
            "simplest_alternative": (
                "complementary-basis mixing explains restored covariance"
            ),
            "falsifier": (
                "exact natural correction of every branch or unconditioned pure-Haar flow"
            ),
        },
    }
    JSON_PATH.write_text(
        json.dumps(serializable(result), indent=2) + "\n", encoding="utf-8"
    )

    correction_table = "\n".join(
        "| {outcome} | {probability:.6f} | "
        "{best_affine_character_fidelity:.9f} | "
        "{best_arbitrary_monomial_fidelity_bound:.9f} | "
        "{exactly_correctable} |".format(**row)
        for row in correction_rows
    )
    layer_table = "\n".join(
        "| {layer} | {microscopic_labels_per_block} | {purity:.6f} | "
        "{trace_distance_to_coherent_Haar:.6f} | "
        "{trace_distance_to_maximally_mixed:.3e} | "
        "{closer_DGC_trace_distance:.3e} | {Hesse_interference:.6f} |".format(**row)
        for row in layer_rows
    )
    report = f"""# Relative-character trace-preserving completion gate

## Verdict

**The natural trace-preserving completion exists exactly, but it does not turn
the heralded coherent-Haar attraction into deterministic coherent RG.**  None
of the eight nonzero outcomes is exactly correctable to the zero outcome by
the full affine/character symmetry family.  Ignoring the outcome restores DGC
only by driving the effective label to the maximally mixed state and erasing
Hesse interference.

Nothing is adopted into the programme.

## Exact completion

Using `s=x+y` and `q=x-y`, the nine Kraus maps are

```text
K_r |x,y> = 9^(-1/2) chi_r(q) |s>.
```

Their completeness residual is `{completeness_residual:.3e}`; summing outcome
probabilities misses one by `{probability_sum_residual:.3e}`.  The zero outcome
is exactly the earlier coherent fold and occurs with probability
`{outcome_probabilities[label_index[(0, 0)]]:.6f}`.  The other outcomes carry
the remaining `{1.0 - outcome_probabilities[label_index[(0, 0)]]:.6f}`.
The Kraus sum and an independent coordinate partial trace agree to
`{channel_representation_residual:.3e}`.

## Byproduct-correction census

For each outcome we exhausted all `{len(gl_matrices) * dimension ** 2}` maps

```text
|s> -> chi_c(s) |A s+b>,   A in GL(2,3), b,c in F3^2.
```

| relative outcome | probability | best affine/character fidelity | arbitrary monomial upper bound | exact? |
|---|---:|---:|---:|:---:|
{correction_table}

Exactly correctable nonzero outcomes: `{exact_nonzero_corrections}/8`.  Even
choosing the best correction for each branch gives mixture fidelity
`{corrected_fidelity:.9f}` and purity `{corrected_purity:.9f}`, not a single
pure target.  Arbitrary heat-dependent unitaries would make this trivial but
would themselves encode the missing state-selection law.

The monomial upper bound uses all `9!` basis permutations and arbitrary
per-label phases through the rearrangement inequality.  Its strict failure for
every nonzero outcome shows that enlarging the affine search to any
basis-preserving correction cannot help: the branches have different amplitude
multisets, not merely different labels or phases.

## Unconditioned RG

| layer | microscopic labels | purity | distance to coherent Haar | distance to I/9 | closer DGC distance | Hesse interference |
|---:|---:|---:|---:|---:|---:|---:|
{layer_table}

Coherent Haar and `I/9` are exact boundary fixed points, with residuals
`{haar_fixed_residual:.3e}` and `{mixed_fixed_residual:.3e}`.  The finite-heat
state lies in the generic full-support basin: both complementary populations
mix, and the flow approaches `I/9`.  The closer becomes order covariant, but
its Hesse interference tends to zero.  This is decoherence, not emergence of
the coherent Haar state.

## Meaning

The previous heralded result survives, but the most natural deterministic
completion fails structurally.  Relative-character outcomes contain more than
removable gauge byproducts; they have inequivalent amplitude profiles.
Forgetting them converts that inequivalence into entropy:

```text
select r=0       coherent Haar attraction, non-unit success probability
retain all r     trace preserving, generic flow to maximally mixed
```

There is no symmetry-derived third route in this completion.  The coherent
Haar junction remains state/conditioning data unless a new physical record-
selection principle is supplied.  The useful next move is a short theorem:
classify covariant TP sum channels by their environment record and prove the
purity obstruction, rather than scanning more ad hoc corrections.

Reproduce with:

```text
python working/support_relative_character_tp_completion_gate.py
```
"""
    REPORT_PATH.write_text(report, encoding="utf-8")

    print("=== relative-character TP completion gate ===")
    print(json.dumps(decisions, indent=2))
    print(
        "zero/nonzero outcome probability: "
        f"{outcome_probabilities[0]:.12f} / "
        f"{1.0 - outcome_probabilities[0]:.12f}"
    )
    if completeness_residual > TOL:
        raise AssertionError("relative-character Kraus family is not complete")
    if channel_representation_residual > TOL:
        raise AssertionError("Kraus and coordinate TP channels disagree")
    print("RELATIVE-CHARACTER TP COMPLETION GATE COMPLETE")


if __name__ == "__main__":
    main()
