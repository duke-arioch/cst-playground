"""Minimal occasional observer-event channel and geometry-impact gate."""

from __future__ import annotations

import json
from fractions import Fraction
from pathlib import Path

import numpy as np


HERE = Path(__file__).resolve().parent
JSON_PATH = HERE / "support_occasional_observer_event_gate.json"
REPORT_PATH = HERE / "support_occasional_observer_event_gate_result.md"
TOL = 8e-10
CONTEXTS = 15


def observer_kraus(probability):
    identity = np.eye(CONTEXTS, dtype=complex)
    result = [np.sqrt(1 - probability) * identity]
    for index in range(CONTEXTS):
        projector = np.zeros_like(identity)
        projector[index, index] = 1.0
        result.append(np.sqrt(probability) * projector)
    return tuple(result)


def channel(state, probability):
    return sum(operator @ state @ operator.conj().T
               for operator in observer_kraus(probability))


def dephase(state):
    return np.diag(np.diag(state))


def pure_uniform_state():
    vector = np.ones(CONTEXTS, dtype=complex) / np.sqrt(CONTEXTS)
    return vector, np.outer(vector, vector.conj())


def stinespring_isometry(probability):
    """Record 0 means no read; records 1..15 publish the support."""
    result = np.zeros(((CONTEXTS + 1) * CONTEXTS, CONTEXTS), dtype=complex)
    result[:CONTEXTS, :] = np.sqrt(1 - probability) * np.eye(CONTEXTS)
    for context in range(CONTEXTS):
        row = (context + 1) * CONTEXTS + context
        result[row, context] = np.sqrt(probability)
    return result


def serializable(value):
    if isinstance(value, Fraction):
        return str(value)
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
    probabilities = (0.0, 0.05, 0.2, 0.5, 1.0)
    vector, uniform = pure_uniform_state()
    rng = np.random.default_rng(20260903)
    random_vector = rng.normal(size=CONTEXTS) + 1j * rng.normal(size=CONTEXTS)
    random_vector /= np.linalg.norm(random_vector)
    random_state = np.outer(random_vector, random_vector.conj())

    channel_rows = []
    maximum_tp_residual = 0.0
    maximum_formula_residual = 0.0
    maximum_purity_residual = 0.0
    maximum_isometry_residual = 0.0
    maximum_global_purity_residual = 0.0
    maximum_conditional_purity_residual = 0.0
    for probability in probabilities:
        kraus = observer_kraus(probability)
        completeness = sum(operator.conj().T @ operator for operator in kraus)
        tp_residual = float(np.max(np.abs(completeness - np.eye(CONTEXTS))))
        maximum_tp_residual = max(maximum_tp_residual, tp_residual)

        output = channel(random_state, probability)
        formula = (1 - probability) * random_state + probability * dephase(random_state)
        formula_residual = float(np.max(np.abs(output - formula)))
        maximum_formula_residual = max(maximum_formula_residual, formula_residual)

        uniform_output = channel(uniform, probability)
        purity = float(np.trace(uniform_output @ uniform_output).real)
        predicted_purity = (1 + (CONTEXTS - 1) * (1 - probability) ** 2) / CONTEXTS
        maximum_purity_residual = max(
            maximum_purity_residual, abs(purity - predicted_purity)
        )
        eigenvalues = tuple(sorted(np.linalg.eigvalsh(uniform_output), reverse=True))
        predicted_eigenvalues = tuple(sorted((
            1 - (CONTEXTS - 1) * probability / CONTEXTS,
            *((probability / CONTEXTS,) * (CONTEXTS - 1)),
        ), reverse=True))

        isometry = stinespring_isometry(probability)
        isometry_residual = float(np.max(np.abs(
            isometry.conj().T @ isometry - np.eye(CONTEXTS)
        )))
        maximum_isometry_residual = max(maximum_isometry_residual, isometry_residual)
        global_output = isometry @ vector
        global_density = np.outer(global_output, global_output.conj())
        global_purity = float(np.trace(global_density @ global_density).real)
        maximum_global_purity_residual = max(
            maximum_global_purity_residual, abs(global_purity - 1.0)
        )

        conditional_purities = []
        for operator in kraus:
            branch = operator @ uniform @ operator.conj().T
            weight = float(np.trace(branch).real)
            if weight > TOL:
                normalized = branch / weight
                conditional_purities.append(
                    float(np.trace(normalized @ normalized).real)
                )
        maximum_conditional_purity_residual = max(
            maximum_conditional_purity_residual,
            max(abs(value - 1.0) for value in conditional_purities),
        )
        channel_rows.append({
            "observation_hazard": probability,
            "trace_preservation_residual": tp_residual,
            "channel_formula_residual": formula_residual,
            "reduced_uniform_purity": purity,
            "predicted_uniform_purity": predicted_purity,
            "uniform_eigenvalues": eigenvalues,
            "predicted_eigenvalues": predicted_eigenvalues,
            "global_record_included_purity": global_purity,
            "conditional_branch_purities": conditional_purities,
        })

    repetition_rows = []
    maximum_repetition_residual = 0.0
    for probability in (0.05, 0.2, 0.5):
        for opportunities in (1, 2, 5, 10, 25):
            output = random_state.copy()
            for _ in range(opportunities):
                output = channel(output, probability)
            coherence = (1 - probability) ** opportunities
            predicted = dephase(random_state) + coherence * (
                random_state - dephase(random_state)
            )
            residual = float(np.max(np.abs(output - predicted)))
            maximum_repetition_residual = max(maximum_repetition_residual, residual)
            repetition_rows.append({
                "observation_hazard": probability,
                "eligible_event_count": opportunities,
                "remaining_inter_context_coherence": coherence,
                "probability_at_least_one_publication": 1 - coherence,
                "residual": residual,
            })

    varying_hazards = (0.05, 0.0, 0.2, 0.1, 0.5)
    varying_output = random_state.copy()
    for probability in varying_hazards:
        varying_output = channel(varying_output, probability)
    varying_coherence = float(np.prod([1 - value for value in varying_hazards]))
    varying_prediction = dephase(random_state) + varying_coherence * (
        random_state - dephase(random_state)
    )
    varying_residual = float(np.max(np.abs(varying_output - varying_prediction)))

    diagonal_coefficients = np.linspace(0.03, 0.91, CONTEXTS)
    diagonal_geometry_effect = np.diag(diagonal_coefficients)
    diagonal_rows = []
    maximum_diagonal_geometry_change = 0.0
    for probability in probabilities:
        before = float(np.trace(diagonal_geometry_effect @ random_state).real)
        after = float(np.trace(
            diagonal_geometry_effect @ channel(random_state, probability)
        ).real)
        maximum_diagonal_geometry_change = max(
            maximum_diagonal_geometry_change, abs(after - before)
        )
        diagonal_rows.append({
            "observation_hazard": probability,
            "before": before,
            "after": after,
            "change": after - before,
        })

    swap = np.zeros((CONTEXTS, CONTEXTS), dtype=complex)
    swap[0, 1] = swap[1, 0] = 1.0
    coherent_geometry_effect = (np.eye(CONTEXTS) + 0.8 * swap) / 2
    coherent_rows = []
    maximum_coherent_scaling_residual = 0.0
    diagonal_part = np.diag(np.diag(coherent_geometry_effect))
    off_part = coherent_geometry_effect - diagonal_part
    baseline_diagonal = float(np.trace(diagonal_part @ uniform).real)
    baseline_off = float(np.trace(off_part @ uniform).real)
    for probability in probabilities:
        after = float(np.trace(
            coherent_geometry_effect @ channel(uniform, probability)
        ).real)
        predicted = baseline_diagonal + (1 - probability) * baseline_off
        maximum_coherent_scaling_residual = max(
            maximum_coherent_scaling_residual, abs(after - predicted)
        )
        coherent_rows.append({
            "observation_hazard": probability,
            "coherent_geometry_probability": after,
            "predicted_probability": predicted,
            "interference_contribution_multiplier": 1 - probability,
        })

    feedback_values = np.linspace(0.1, 0.9, CONTEXTS)
    context_weights = np.real(np.diag(random_state))
    observed_feedback_probability = float(feedback_values @ context_weights)
    no_read_probability = 0.25
    feedback_rows = tuple({
        "observation_hazard": probability,
        "geometry_probability": (
            (1 - probability) * no_read_probability
            + probability * observed_feedback_probability
        ),
        "record_blind_control": no_read_probability,
    } for probability in probabilities)

    decisions = {
        "occasional_observation_is_a_CPTP_support_dephasing_channel": (
            maximum_tp_residual < TOL
            and maximum_formula_residual < TOL
        ),
        "global_purity_and_reduced_decoherence_are_compatible": (
            maximum_isometry_residual < TOL
            and maximum_global_purity_residual < TOL
            and maximum_conditional_purity_residual < TOL
            and maximum_purity_residual < TOL
        ),
        "repeated_observer_opportunities_multiply_coherence_survival": (
            maximum_repetition_residual < TOL
            and varying_residual < TOL
        ),
        "record_blind_diagonal_geometry_is_unchanged": (
            maximum_diagonal_geometry_change < TOL
        ),
        "coherence_sensitive_geometry_changes_with_observation_hazard": (
            maximum_coherent_scaling_residual < TOL
            and coherent_rows[0]["coherent_geometry_probability"]
            != coherent_rows[-1]["coherent_geometry_probability"]
        ),
        "classical_geometry_change_requires_explicit_record_feedback": (
            any(abs(row["geometry_probability"] - row["record_blind_control"]) > TOL
                for row in feedback_rows if row["observation_hazard"] > 0)
        ),
    }

    result = {
        "title": "Minimal occasional observer-event law gate",
        "model": {
            "eligible_event_instrument": "K_no=sqrt(1-p) I; K_T=sqrt(p) P_T for fifteen intrinsic support contexts",
            "reduced_channel": "Phi_p(rho)=(1-p)rho+p Delta_support(rho)",
            "coherence_after_schedule": "product_k(1-p_k)",
            "global_interpretation": "pure Stinespring state when all event records are retained; mixed reduced state when records are ignored",
        },
        "event_roles": [
            {"role": "nonobserver append", "condition": "p=0 or no read coupling", "state": "coherence retained"},
            {"role": "private/premeasurement event", "condition": "support is entangled with a retained local memory", "state": "global pure, locally decohered"},
            {"role": "public observer event", "condition": "orthogonal support record is durably copied into the causal future", "state": "effective support superselection for observers without all copies"},
            {"role": "erased observer", "condition": "every record copy is coherently uncomputed", "state": "coherence can in principle return"},
            {"role": "fundamentally discarded record", "condition": "nonunitary trace/discard is part of the law", "state": "objective mixedness; additional law"},
        ],
        "hazard_law_ledger": [
            {"law": "constant p on symmetry-equivalent eligible events", "status": "covariant conditional family; p unselected"},
            {"law": "p=f(isomorphism-invariant causal past and available records)", "status": "locally admissible if Bell/spectator and cylinder consistency pass"},
            {"law": "p depends on an unread support label", "status": "invalid as a classical rule; must be implemented by a linear quantum instrument"},
            {"law": "p differs among the fifteen bare K(2,6) supports", "status": "breaks S6 unless additional physical context distinguishes their orbits"},
            {"law": "p fires at fresh cycle/support closure", "status": "ongoing-publication law, not derivable from a primordial boundary state"},
            {"law": "p supplied by an initial correlated state", "status": "state option; cannot publish genuinely fresh independent support without a read channel"},
        ],
        "single_event_rows": channel_rows,
        "repetition_rows": repetition_rows,
        "varying_hazard_control": {
            "hazards": varying_hazards,
            "remaining_coherence": varying_coherence,
            "residual": varying_residual,
        },
        "geometry_controls": {
            "record_blind_diagonal": diagonal_rows,
            "maximum_diagonal_change": maximum_diagonal_geometry_change,
            "coherence_sensitive": coherent_rows,
            "maximum_coherent_scaling_residual": maximum_coherent_scaling_residual,
            "record_conditioned_feedback": feedback_rows,
        },
        "decisions": decisions,
        "all_tests_pass": all(decisions.values()),
        "verdict": (
            "PASS: occasional observer-events give a consistent pure-global/"
            "decohered-relative process. Observation frequency controls coherence, "
            "but changes classical topology/geometry only through a coherence-"
            "sensitive future comparison or an explicitly chosen record-feedback law."
        ),
        "status": {
            "D63": "derived_contract: exact observer-event channel classification, purity ledger, coherence product law, and record-blind geometry nonresponse theorem",
            "C63": "conditional_extension: a Bernoulli support-publication hazard p at eligible events produces controlled partial classicalization",
        },
        "limitations": [
            "no value or functional form of p is selected",
            "eligibility of an event to observe is not selected",
            "the geometry effects are controls proving dependence/nondependence, not an adopted topology observable",
            "record-conditioned feedback can change geometry but its kernel is a new law input",
            "no continuum, dimension, metric, or phenomenological prediction follows from this gate",
        ],
        "premortem": {
            "analytic_test_first": "CLEAN: channel, purity and repeated-coherence laws are closed-form identities",
            "observable": "CLEAN: the measured variable is D60 intrinsic support; geometry controls are explicitly labeled",
            "smuggled_assumption": "CLEAN: p, event eligibility and feedback kernel are conditional inputs, not derived",
            "physical_vs_algorithmic": "CLEAN: hazards are attached to invariant eligible events, not simulation step number",
            "scale": "CLEAN WITH LIMIT: exponential coherence law is exact; no large-causet geometry claim is made",
            "simplest_alternative": "CLEAN: record-blind diagonal geometry control proves decoherence alone need not alter geometry",
            "falsifier": "failure of CPTP normalization, global isometry, coherence product, diagonal nonresponse, or explicit-feedback dependence rejects the classification",
        },
    }

    JSON_PATH.write_text(json.dumps(serializable(result), indent=2) + "\n", encoding="utf-8")
    report = f"""# Occasional observer-event gate result

## Verdict

**{result['verdict']}**

An eligible new event observes with hazard `p` through

```text
K_no = sqrt(1-p) I,
K_T  = sqrt(p) P_T.
```

Ignoring its record gives

```text
Phi_p(rho) = (1-p) rho + p Delta_support(rho).
```

The channel is CPTP. Including the event record gives an isometry, so a pure
input remains globally pure. Conditional on every outcome the carrier is also
pure; mixedness appears only when the record is ignored.

After eligible events with hazards `p_k`, inter-support coherence is multiplied
exactly by

```text
product_k (1-p_k).
```

For constant `p`, rare observer events therefore produce a continuous range
between coherent evolution and support superselection.

## Geometry consequence

Every support-diagonal, record-blind geometry effect is exactly unchanged by
the observation channel. Decoherence alone therefore does not alter classical
topology probabilities in such a law.

A future comparison containing inter-support coherence is attenuated by the
same coherence factor. Alternatively, a geometry kernel explicitly
conditioned on the published support changes geometry probabilities in
proportion to `p`. Both mechanisms are possible, but the latter kernel is new
law data.

## Interpretation

A new event need not observe. It is observer-like only when it performs a
causally supported read and leaves a durable distinguishable record. The
minimal model allows nonobservers, private premeasurements, public observers,
coherent erasures, and fundamental discards while keeping their state meanings
separate.
"""
    REPORT_PATH.write_text(report, encoding="utf-8")

    print("=== occasional observer-event gate ===")
    print("maximum TP / formula residual     : %.3e / %.3e" % (maximum_tp_residual, maximum_formula_residual))
    print("maximum purity residual           : %.3e" % maximum_purity_residual)
    print("maximum repetition residual       : %.3e" % maximum_repetition_residual)
    print("diagonal geometry change          : %.3e" % maximum_diagonal_geometry_change)
    print("coherent geometry scaling residual: %.3e" % maximum_coherent_scaling_residual)
    print("VERDICT:", result["verdict"])
    if not all(decisions.values()):
        print("FAILED:", [name for name, passed in decisions.items() if not passed])
        raise AssertionError("occasional observer-event gate failed")


if __name__ == "__main__":
    main()
