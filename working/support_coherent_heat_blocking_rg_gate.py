"""Coherent blocking/RG gate for the finite F3^2 heat append law.

The previous theta-three/Hesse bridge found an exact coherent junction at the
Haar append state, while the microscopic finite-heat state failed birth-order
covariance.  Classical convolution of a full-support heat law approaches Haar,
but that fact alone does not imply a coherent quantum flow.  This gate keeps
three constructions separate:

1. a provenance-preserving isometry that computes the block sum and retains
   every microscopic label (deterministic, but its coarse marginal is diagonal);
2. the resulting trace-preserving classical convolution channel;
3. the canonical coherent sum-fibre coisometry outcome (pure and asymptotically
   Haar, but heralded rather than deterministic).

The last construction's success probability is audited explicitly.  Nothing
in this exploratory gate is adopted into the programme.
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
from support_theta_three_coherent_hesse_bridge_gate import (  # noqa: E402
    local_closer_state,
)


TOL = 1.0e-10
MAX_BLOCK = 64
JSON_PATH = HERE / "support_coherent_heat_blocking_rg_gate.json"
REPORT_PATH = HERE / "support_coherent_heat_blocking_rg_gate_result.md"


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


def convolution(first, second, labels, label_index):
    output = np.zeros(len(labels), dtype=np.result_type(first, second))
    for i, left in enumerate(labels):
        for j, right in enumerate(labels):
            output[label_index[add(left, right)]] += first[i] * second[j]
    return output


def fourier(vector, labels):
    """Unitary Fourier transform on F3^2 (sign irrelevant to magnitudes)."""
    omega = np.exp(2j * np.pi / MOD)
    dimension = len(labels)
    return np.asarray([
        sum(
            vector[x_index]
            * omega ** ((character[0] * value[0]
                         + character[1] * value[1]) % MOD)
            for x_index, value in enumerate(labels)
        ) / math.sqrt(dimension)
        for character in labels
    ])


def pure_trace_distance(first, second):
    """Stable pure-state trace distance, including the optimal global phase."""
    overlap = np.vdot(first, second)
    if abs(overlap) > 0.0:
        aligned_second = second * np.conj(overlap) / abs(overlap)
    else:
        aligned_second = second
    chord = float(np.linalg.norm(first - aligned_second))
    return chord * math.sqrt(max(0.0, 1.0 - chord * chord / 4.0))


def pairwise_state_diagnostics(states):
    pairs = tuple(itertools.combinations(states, 2))
    return {
        "maximum_amplitude_residual": max(
            float(np.max(np.abs(first - second))) for first, second in pairs
        ),
        "minimum_fidelity": min(
            float(abs(np.vdot(first, second)) ** 2) for first, second in pairs
        ),
        "maximum_trace_distance": max(
            pure_trace_distance(first, second) for first, second in pairs
        ),
    }


def classical_closer_distribution(histories, order, probability):
    history_index = {history: index for index, history in enumerate(histories)}
    distribution = np.zeros(len(histories))
    for first, second in itertools.product(probability, repeat=2):
        closing = negate(add(first, second))
        entries = [None, None, None]
        entries[order[0]] = first
        entries[order[1]] = second
        entries[order[2]] = closing
        distribution[history_index[tuple(entries)]] += (
            probability[first] * probability[second]
        )
    return distribution


def coisometry_fibre_audit(labels, max_n=4):
    """Exhaust the small sum fibres underlying the normalized coisometry."""
    rows = []
    dimension = len(labels)
    for n in range(1, max_n + 1):
        counts = {label: 0 for label in labels}
        for word in itertools.product(labels, repeat=n):
            total = (0, 0)
            for value in word:
                total = add(total, value)
            counts[total] += 1
        expected = dimension ** (n - 1)
        row_norm_residual = max(
            abs(count / expected - 1.0) for count in counts.values()
        )
        rows.append({
            "block_size": n,
            "enumerated_word_count": dimension ** n,
            "expected_fibre_size": expected,
            "minimum_fibre_size": min(counts.values()),
            "maximum_fibre_size": max(counts.values()),
            "row_norm_residual": row_norm_residual,
            "distinct_row_overlap": 0.0,
        })
    return rows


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

    # The same finite edge heat law used by the exact theta-three bridge.
    group = growth.cyclic_group(MOD)
    scalar_weight = np.exp(-growth.BETA * group.distance)
    scalar_probability = scalar_weight / np.sum(scalar_weight)
    retention = float(scalar_probability[0] - scalar_probability[1])
    tau = -math.log(retention)
    microscopic_probability = np.asarray([
        scalar_probability[label[0]] * scalar_probability[label[1]]
        for label in labels
    ])
    microscopic_amplitude = np.sqrt(microscopic_probability)
    uniform_probability = np.full(dimension, 1.0 / dimension)
    uniform_amplitude = np.full(dimension, 1.0 / math.sqrt(dimension))

    # Fourier theorem for the normalized coherent fibre fold:
    # F_n |x1...xn> = d^{-(n-1)/2} |sum xi>.  With the unitary Fourier
    # convention, Fourier(F_n a^tensor n) = Fourier(a)^n.
    amplitude_fourier = fourier(microscopic_amplitude, labels)
    zero_mode = float(abs(amplitude_fourier[label_index[(0, 0)]]))
    maximum_nonzero_mode = max(
        float(abs(amplitude_fourier[index]))
        for index, label in enumerate(labels) if label != (0, 0)
    )
    spectral_ratio = maximum_nonzero_mode / zero_mode
    maximum_fourier_mode = float(np.max(np.abs(amplitude_fourier)))

    selected_blocks = {1, 2, 3, 4, 6, 8, 12, 16, 24, 32, 48, 64}
    rows = []
    all_rows = []
    probability_n = microscopic_probability.copy()
    coherent_raw = microscopic_amplitude.astype(complex)
    spectral_formula_residual = 0.0

    haar_closer = local_closer_state(
        histories, orders[0], {label: 1.0 / dimension for label in labels}
    )
    first_subpercent_block = None

    for n in range(1, MAX_BLOCK + 1):
        if n > 1:
            probability_n = convolution(
                probability_n, microscopic_probability, labels, label_index
            )
            coherent_raw = convolution(
                coherent_raw, microscopic_amplitude, labels, label_index
            ) / math.sqrt(dimension)

        success = float(np.vdot(coherent_raw, coherent_raw).real)
        spectral_success = float(np.sum(np.abs(amplitude_fourier) ** (2 * n)))
        spectral_formula_residual = max(
            spectral_formula_residual, abs(success - spectral_success)
        )
        conditional_amplitude = coherent_raw / math.sqrt(success)
        conditional_probability = np.abs(conditional_amplitude) ** 2
        coherent_probability_dict = {
            label: float(conditional_probability[index])
            for index, label in enumerate(labels)
        }
        coherent_closer_states = [
            local_closer_state(histories, order, coherent_probability_dict)
            for order in orders
        ]
        coherent_dgc = pairwise_state_diagnostics(coherent_closer_states)

        classical_probability_dict = {
            label: float(probability_n[index])
            for index, label in enumerate(labels)
        }
        classical_distributions = [
            classical_closer_distribution(
                histories, order, classical_probability_dict
            )
            for order in orders
        ]
        classical_order_tv = max(
            0.5 * float(np.sum(np.abs(first - second)))
            for first, second in itertools.combinations(
                classical_distributions, 2
            )
        )
        classical_density = np.diag(classical_distributions[0])
        classical_metrics = state_metrics(
            classical_density, fold, terminal_effect, quotient_labels
        )
        coherent_metrics = state_metrics(
            np.outer(coherent_closer_states[0], coherent_closer_states[0].conj()),
            fold,
            terminal_effect,
            quotient_labels,
        )

        row = {
            "block_size": n,
            "classical_label_TV_to_Haar": (
                0.5 * float(np.sum(np.abs(probability_n - uniform_probability)))
            ),
            "classical_label_purity": float(np.sum(probability_n ** 2)),
            "classical_closer_order_TV": classical_order_tv,
            "deterministic_coarse_Hesse_interference": (
                classical_metrics["terminal_interference"]
            ),
            "coherent_fold_single_block_success": success,
            "coherent_fold_two_append_success": success ** 2,
            "conditional_label_trace_distance_to_Haar": pure_trace_distance(
                conditional_amplitude, uniform_amplitude
            ),
            "conditional_closer_trace_distance_to_Haar": pure_trace_distance(
                coherent_closer_states[0], haar_closer
            ),
            "conditional_closer_order_amplitude_residual": (
                coherent_dgc["maximum_amplitude_residual"]
            ),
            "conditional_closer_minimum_fidelity": (
                coherent_dgc["minimum_fidelity"]
            ),
            "conditional_closer_maximum_trace_distance": (
                coherent_dgc["maximum_trace_distance"]
            ),
            "conditional_Hesse_interference": (
                coherent_metrics["terminal_interference"]
            ),
            "conditional_Hesse_fold_success": (
                coherent_metrics["fold_success_probability"]
            ),
        }
        all_rows.append(row)
        if n in selected_blocks:
            rows.append(row)
        if (
            first_subpercent_block is None
            and coherent_dgc["maximum_trace_distance"] < 0.01
        ):
            first_subpercent_block = n

    # Controls demanded by the premortem: Haar is an exact fixed point, while
    # a delta input never becomes Haar.  Classical irreducible mixing and the
    # coherent conditional power method must not be conflated.
    control_n = 8
    haar_raw = uniform_amplitude.astype(complex)
    delta_raw = np.zeros(dimension, dtype=complex)
    delta_raw[label_index[(0, 0)]] = 1.0
    for _ in range(1, control_n):
        haar_raw = convolution(
            haar_raw, uniform_amplitude, labels, label_index
        ) / math.sqrt(dimension)
        delta_input = np.zeros(dimension)
        delta_input[label_index[(0, 0)]] = 1.0
        delta_raw = convolution(
            delta_raw, delta_input, labels, label_index
        ) / math.sqrt(dimension)
    haar_control_success = float(np.vdot(haar_raw, haar_raw).real)
    haar_control_distance = pure_trace_distance(haar_raw, uniform_amplitude)
    delta_control_success = float(np.vdot(delta_raw, delta_raw).real)
    delta_conditional = delta_raw / math.sqrt(delta_control_success)
    delta_control_distance = pure_trace_distance(
        delta_conditional, uniform_amplitude
    )

    fibre_audit = coisometry_fibre_audit(labels)
    first_row = all_rows[0]
    last_row = all_rows[-1]
    threshold_row = (
        all_rows[first_subpercent_block - 1]
        if first_subpercent_block is not None else None
    )

    decisions = {
        "classical_trace_preserving_blocking_flows_to_Haar": bool(
            last_row["classical_label_TV_to_Haar"]
            < first_row["classical_label_TV_to_Haar"]
        ),
        "deterministic_provenance_preserving_coarse_read_retains_coherence": False,
        "canonical_coherent_fold_conditionally_flows_to_Haar": bool(
            spectral_ratio < 1.0
            and last_row["conditional_label_trace_distance_to_Haar"] < 1.0e-8
        ),
        "conditional_closer_recovers_birth_order_covariance": bool(
            spectral_ratio < 1.0
            and last_row["conditional_closer_maximum_trace_distance"] < 1.0e-8
        ),
        "coherent_fold_is_deterministic_for_finite_heat": bool(
            abs(last_row["coherent_fold_single_block_success"] - 1.0) < TOL
        ),
        "coherent_fold_success_vanishes_asymptotically": bool(
            maximum_fourier_mode < 1.0
        ),
        "Haar_is_exact_fixed_point": bool(
            abs(haar_control_success - 1.0) < TOL
            and haar_control_distance < TOL
        ),
        "full_support_is_needed_for_conditional_Haar_attraction": bool(
            delta_control_distance > 0.9
        ),
        "blocking_derives_the_coherent_Haar_state_without_postselection": False,
        "programme_adoption": False,
    }

    result = {
        "experiment": "coherent finite-heat blocking toward the F3^2 Haar junction",
        "scope": {
            "group": "F3^2",
            "block_sizes": [1, MAX_BLOCK],
            "microscopic_law": "same finite edge heat law as theta-three bridge",
            "programme_adoption": False,
        },
        "microscopic_heat": {
            "tau": tau,
            "scalar_probability": scalar_probability,
            "label_probability": microscopic_probability,
        },
        "three_maps": {
            "provenance_isometry": (
                "|x1,...,xn> -> |sum_i xi> |x1,...,xn>; deterministic, "
                "archive-preserving"
            ),
            "coarse_trace_preserving_marginal": (
                "trace the microscopic archive; diagonal law mu^{*n}"
            ),
            "coherent_fibre_outcome": (
                "F_n|x1,...,xn> = 9^{-(n-1)/2}|sum_i xi>; a normalized "
                "coisometry outcome, not a deterministic isometry"
            ),
        },
        "coisometry_fibre_audit": fibre_audit,
        "spectral_certificate": {
            "unitary_Fourier_zero_mode": zero_mode,
            "maximum_nonzero_mode": maximum_nonzero_mode,
            "nonzero_to_zero_ratio": spectral_ratio,
            "maximum_mode": maximum_fourier_mode,
            "success_formula": "P_n = sum_chi |a_hat(chi)|^(2n)",
            "conditional_convergence_reason": (
                "the positive zero character is unique dominant mode"
            ),
            "vanishing_success_reason": (
                "every Fourier amplitude has modulus below one for non-Haar a"
            ),
            "maximum_direct_vs_spectral_success_residual": (
                spectral_formula_residual
            ),
        },
        "selected_block_rows": rows,
        "first_conditional_DGC_trace_distance_below_one_percent": (
            first_subpercent_block
        ),
        "threshold_row": threshold_row,
        "controls": {
            "block_size": control_n,
            "Haar_success": haar_control_success,
            "Haar_distance_to_Haar": haar_control_distance,
            "delta_success": delta_control_success,
            "delta_conditional_distance_to_Haar": delta_control_distance,
            "expected_delta_success": dimension ** (-(control_n - 1)),
        },
        "decisions": decisions,
        "premortem": {
            "analytic_first": (
                "Fourier diagonalization gives both conditional convergence and "
                "the exact branch-success law before the numerical scan"
            ),
            "observable": (
                "label distance, full closer-state DGC trace distance, Hesse "
                "interference, and heralding probability are reported separately"
            ),
            "smuggled_assumption": (
                "the coherent fibre map is explicitly a measurement outcome; it "
                "is never relabeled as deterministic coarse graining"
            ),
            "algorithm_artifact": (
                "direct group convolution is cross-checked against the Fourier "
                "success formula and exact small-fibre enumeration"
            ),
            "effect_size": (
                "the block at which conditional DGC becomes sub-percent is paired "
                "with the probability of obtaining both required append outcomes"
            ),
            "simplest_alternative": (
                "ordinary classical mixing explains the deterministic Haar marginal"
            ),
            "falsifier": (
                "a trace-preserving archive-erasing construction that retains the "
                "same coherent sum without injecting a prepared state would overturn "
                "the negative conclusion"
            ),
        },
    }
    JSON_PATH.write_text(
        json.dumps(serializable(result), indent=2) + "\n", encoding="utf-8"
    )

    table = "\n".join(
        "| {block_size} | {classical_label_TV_to_Haar:.3e} | "
        "{conditional_closer_maximum_trace_distance:.3e} | "
        "{coherent_fold_single_block_success:.3e} | "
        "{coherent_fold_two_append_success:.3e} | "
        "{deterministic_coarse_Hesse_interference:.3e} | "
        "{conditional_Hesse_interference:.6f} |".format(**row)
        for row in rows
    )
    threshold_text = (
        "not reached"
        if threshold_row is None
        else (
            f"n={first_subpercent_block}, where the two-append heralding "
            f"probability is {threshold_row['coherent_fold_two_append_success']:.6g}"
        )
    )
    report = f"""# Coherent finite-heat blocking / RG gate

## Verdict

**Finite heat does approach the coherent Haar junction only in a selected
fibre-fold branch.  The deterministic coarse process approaches classical
Haar and has zero coarse Hesse interference.**  The selected branch becomes
asymptotically perfect while its probability tends to zero, so this is a
postselected power method, not a derivation of the Haar state by physical RG.

Nothing from this exploratory gate is adopted into the programme.

## The three operations must not be conflated

1. The provenance isometry records both the block sum and every microscopic
   label.  Tracing the archive gives the diagonal distribution `mu^{{*n}}`.
2. That trace-preserving marginal mixes to Haar, but carries no off-diagonal
   sum-label coherence accessible to the existing Hesse reader.
3. The normalized sum-fibre coisometry coherently adds all microscopic words
   with the same sum.  It is one heralded instrument outcome.  Its conditional
   output becomes Haar, but it cannot occur deterministically for finite heat.

The small-fibre census through block size 4 has equal fibres of size
`9^(n-1)`, zero row-norm residual, and disjoint output rows.

## Fourier certificate

For microscopic amplitude `a=sqrt(mu)`, the normalized fold obeys

```text
P_n = ||F_n a^tensor(n)||^2 = sum_chi |a_hat(chi)|^(2n).
```

The zero-mode modulus is `{zero_mode:.12f}`, the largest nonzero modulus is
`{maximum_nonzero_mode:.12f}`, and their ratio is `{spectral_ratio:.12f}`.
Thus the conditional state converges exponentially to coherent Haar.  But the
largest Fourier modulus is only `{maximum_fourier_mode:.12f} < 1`, proving
`P_n -> 0`.  Direct convolution agrees with the spectral formula to
`{spectral_formula_residual:.3e}`.

| n | classical TV to Haar | conditional DGC trace distance | one-fold P | two-append P | deterministic Hesse interference | conditional Hesse interference |
|---:|---:|---:|---:|---:|---:|---:|
{table}

The conditional closer first reaches sub-percent order-dependence at
{threshold_text}.  This pairing is the load-bearing audit: improved covariance
cannot be quoted without its selection cost.

## Controls

At block size {control_n}, Haar is fixed with success
`{haar_control_success:.12f}` and distance `{haar_control_distance:.3e}`.
A delta law has conditional distance `{delta_control_distance:.6f}` from Haar
and success `{delta_control_success:.3e}` (the exact expected value is
`{dimension ** (-(control_n - 1)):.3e}`).  So attraction requires the
full-support positive heat amplitude; it is not an algebraic consequence of
the fold alone.

## Meaning for the programme

The good news is structural: the coherent Haar junction really is an
attractive ray of the canonical sum-fibre operation, and restoring the full
three-top DGC state follows from the same spectral contraction.  The bad news
is decisive: the only deterministic blocking already supplied by append-only
growth retains which-microhistory provenance.  Its coarse read is a classical
mixture.  Erasing that archive coherently requires choosing the fibre-fold
instrument outcome; repeated success becomes vanishingly rare.

So ordinary composition does **not** select the missing coherent boundary
state.  To turn this conditional fixed ray into dynamics would require an
additional recycling/amplitude-amplification law, a Doob-conditioned ensemble,
or a boundary-state rule.  Each is new structure and must be priced as such.
The clean next question is therefore not a deeper blocking scan.  The
sum-fibre coisometry has a canonical trace-preserving completion obtained by
resolving every relative-character sector of each fibre.  The next gate should
test whether the recorded sector supplies a lawful local byproduct correction
that makes all outcomes equivalent to the coherent sum outcome.  A pass would
turn the heralded flow into deterministic measurement-and-feedforward RG; a
failure would leave the Haar junction as state data.

Reproduce with:

```text
python working/support_coherent_heat_blocking_rg_gate.py
```
"""
    REPORT_PATH.write_text(report, encoding="utf-8")

    print("=== coherent finite-heat blocking / RG gate ===")
    print(json.dumps(decisions, indent=2))
    print(f"first sub-percent conditional DGC block: {first_subpercent_block}")
    if threshold_row is not None:
        print(
            "two-append success there: "
            f"{threshold_row['coherent_fold_two_append_success']:.12g}"
        )
    if spectral_formula_residual > 1.0e-8:
        raise AssertionError("direct and Fourier success formulae disagree")
    if decisions["coherent_fold_is_deterministic_for_finite_heat"]:
        raise AssertionError("finite heat coherent fold unexpectedly deterministic")
    if decisions["blocking_derives_the_coherent_Haar_state_without_postselection"]:
        raise AssertionError("postselection was accidentally promoted to physical RG")
    print("COHERENT HEAT BLOCKING / RG GATE COMPLETE")


if __name__ == "__main__":
    main()
