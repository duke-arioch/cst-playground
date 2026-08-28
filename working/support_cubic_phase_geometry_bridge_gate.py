"""Cubic boundary phase to coarse geometry bridge gate.

The three-top qutrit commutant has a locally complete cubic response, while
the frozen future geometry is an ordinary Markov CSG distribution on 17
intrinsic precursor orbits.  This gate tests whether honest coarse-graining
can couple the two without adding a phase-dependent birth law.
"""

from __future__ import annotations

import json
import math
from pathlib import Path

import numpy as np

import support_phase_response_ledger as phase
import support_quantum_exchangeable_phase_gate as quantum


HERE = Path(__file__).resolve().parent
JSON_PATH = HERE / "support_cubic_phase_geometry_bridge_gate.json"
MD_PATH = HERE / "support_cubic_phase_geometry_bridge_gate_result.md"
TOL = 1.0e-9


def max_abs(value):
    array = np.asarray(value)
    return float(np.max(np.abs(array))) if array.size else 0.0


def channel_output(state, effects):
    output = np.asarray([np.trace(state @ effect) for effect in effects])
    assert max_abs(output.imag) < 100 * TOL
    return output.real


def total_variation(left, right):
    return 0.5 * float(np.sum(np.abs(np.asarray(left) - np.asarray(right))))


def generic_sigma():
    seed = np.asarray([
        [1.0, 0.20 + 0.10j, -0.10],
        [0.30, 0.80, 0.15 - 0.20j],
        [0.10j, -0.25, 0.65],
    ], dtype=complex)
    sigma = seed @ seed.conj().T
    return sigma / np.trace(sigma)


def serializable(value):
    if isinstance(value, dict):
        return {key: serializable(item) for key, item in value.items()}
    if isinstance(value, (list, tuple)):
        return [serializable(item) for item in value]
    if isinstance(value, np.ndarray):
        return serializable(value.tolist())
    if isinstance(value, np.generic):
        return value.item()
    if isinstance(value, complex):
        return [float(value.real), float(value.imag)]
    return value


def main():
    with (HERE / "support_cap_conditioned_future_geometry_gate.json").open() as handle:
        future = json.load(handle)
    with (HERE / "support_phase_response_ledger.json").open() as handle:
        phase_result = json.load(handle)

    family_probabilities = {}
    for family in future["inherited_markov_continuation"]["families"]:
        probabilities = np.asarray([
            value for _key, value in sorted(
                family["orbit_distribution"].items(),
                key=lambda item: int(item[0]),
            )
        ], dtype=float)
        assert len(probabilities) == 17
        assert abs(np.sum(probabilities) - 1.0) < TOL
        assert np.min(probabilities) > 0.0
        family_probabilities[family["family"]] = probabilities

    states = {
        "standard_sector": quantum.orbit_phase(quantum.family_state(0.0), 3),
        "maximally_mixed": quantum.orbit_phase(
            quantum.family_state(1.0 / 3.0), 3
        ),
        "coherent_uniform": quantum.orbit_phase(quantum.family_state(1.0), 3),
        "generic_phase": quantum.orbit_phase(generic_sigma(), 3),
    }
    dimension = 27
    identity = np.eye(dimension, dtype=complex)
    group = tuple(
        quantum.permutation_matrix(permutation)
        for permutation in quantum.canonical_group(3)
    )
    assert len(group) == 36

    # The inherited Markov geometry channel is the constant POVM E_g=p_g I.
    # It is invariant, normalized, and has exactly zero response to phase.
    inherited_rows = []
    maximum_inherited_tv = 0.0
    maximum_inherited_covariance_residual = 0.0
    maximum_inherited_normalization_residual = 0.0
    maximum_postprocessing_tv = 0.0
    rng = np.random.default_rng(20260828)
    for family, probabilities in family_probabilities.items():
        effects = tuple(probability * identity for probability in probabilities)
        normalization_residual = max_abs(sum(effects) - identity)
        covariance_residual = max(
            max_abs(operator @ effect - effect @ operator)
            for operator in group for effect in effects
        )
        outputs = {
            name: channel_output(state, effects) for name, state in states.items()
        }
        reference = outputs["maximally_mixed"]
        phase_tvs = {
            name: total_variation(output, reference)
            for name, output in outputs.items()
        }

        # Any honest geometry coarse-graining is a stochastic post-processing
        # C of this output.  Random controls supplement the exact identity
        # C G_0(rho)=C p, which is state independent for every C.
        postprocessing_tvs = []
        for coarse_outcomes in (2, 3, 5, 8):
            for _ in range(4):
                coarse = rng.random((coarse_outcomes, len(probabilities)))
                coarse /= np.sum(coarse, axis=0, keepdims=True)
                coarse_outputs = {
                    name: coarse @ output for name, output in outputs.items()
                }
                postprocessing_tvs.extend(
                    total_variation(output, coarse_outputs["maximally_mixed"])
                    for output in coarse_outputs.values()
                )

        inherited_rows.append({
            "family": family,
            "geometry_orbits": len(probabilities),
            "normalization_residual": normalization_residual,
            "covariance_residual": covariance_residual,
            "maximum_phase_output_TV": max(phase_tvs.values()),
            "maximum_random_coarse_graining_TV": max(postprocessing_tvs),
        })
        maximum_inherited_tv = max(maximum_inherited_tv, *phase_tvs.values())
        maximum_inherited_covariance_residual = max(
            maximum_inherited_covariance_residual, covariance_residual
        )
        maximum_inherited_normalization_residual = max(
            maximum_inherited_normalization_residual, normalization_residual
        )
        maximum_postprocessing_tv = max(
            maximum_postprocessing_tv, *postprocessing_tvs
        )

    assert maximum_inherited_tv < TOL
    assert maximum_postprocessing_tv < TOL

    # The simplest cubic physical read.
    cycle = phase.basis_permutation(3, (2, 0, 1))
    cubic = (cycle + cycle.conj().T) / 2.0
    cubic_covariance_residual = max(
        max_abs(operator @ cubic - cubic @ operator) for operator in group
    )
    assert cubic_covariance_residual < TOL

    # Positivity/covariance do not select a replacement channel.  Construct a
    # family of covariant POVMs which preserves the maximally-mixed CSG output
    # but gives other phases a geometry response.  This is a control only.
    reference_state = states["maximally_mixed"]
    reference_cubic = float(np.trace(reference_state @ cubic).real)
    centered_cubic = cubic - reference_cubic * identity
    assert abs(np.trace(reference_state @ centered_cubic)) < TOL
    centered_eigenvalues = np.linalg.eigvalsh(centered_cubic)
    centered_minimum = float(np.min(centered_eigenvalues))
    centered_maximum = float(np.max(centered_eigenvalues))
    assert centered_minimum < 0.0 and centered_maximum > 0.0

    control_rows = []
    for family, probabilities in family_probabilities.items():
        selected = np.argsort(probabilities)[-2:]
        plus_index, minus_index = int(selected[-1]), int(selected[-2])
        positive_limit = min(
            probabilities[plus_index] / (-centered_minimum),
            probabilities[minus_index] / centered_maximum,
        )
        epsilon = 0.25 * positive_limit
        effects = [probability * identity for probability in probabilities]
        effects[plus_index] = effects[plus_index] + epsilon * centered_cubic
        effects[minus_index] = effects[minus_index] - epsilon * centered_cubic
        minimum_effect_eigenvalue = float(min(
            np.min(np.linalg.eigvalsh(effect)) for effect in effects
        ))
        completeness_residual = max_abs(sum(effects) - identity)
        covariance_residual = max(
            max_abs(operator @ effect - effect @ operator)
            for operator in group for effect in effects
        )
        outputs = {
            name: channel_output(state, effects) for name, state in states.items()
        }
        reference_residual = max_abs(
            outputs["maximally_mixed"] - probabilities
        )
        phase_tvs = {
            name: total_variation(output, probabilities)
            for name, output in outputs.items()
        }
        assert minimum_effect_eigenvalue > -TOL
        assert completeness_residual < TOL
        assert covariance_residual < TOL
        assert reference_residual < TOL
        assert phase_tvs["coherent_uniform"] > 1.0e-4
        control_rows.append({
            "family": family,
            "status": "allowed but unselected new phase-to-geometry POVM",
            "perturbed_geometry_orbits": [plus_index, minus_index],
            "epsilon": epsilon,
            "minimum_effect_eigenvalue": minimum_effect_eigenvalue,
            "completeness_residual": completeness_residual,
            "covariance_residual": covariance_residual,
            "maximally_mixed_CSG_recovery_residual": reference_residual,
            "phase_output_TV_from_CSG": phase_tvs,
        })

    # Dimension count at an interior constant POVM.  The Hermitian invariant
    # algebra A3 has dimension 31.  Normalized m-outcome POVMs have
    # (m-1)*31 tangent directions; preserving one reference output removes
    # another m-1 scalar directions.
    geometry_outcomes = 17
    a3_hermitian_dimension = 31
    normalized_covariant_povm_tangent_dimension = (
        (geometry_outcomes - 1) * a3_hermitian_dimension
    )
    fixed_reference_marginal_tangent_dimension = (
        (geometry_outcomes - 1) * (a3_hermitian_dimension - 1)
    )
    assert normalized_covariant_povm_tangent_dimension == 496
    assert fixed_reference_marginal_tangent_dimension == 480

    cap_residual = future["inherited_markov_continuation"][
        "maximum_conditional_orbit_TV_from_CSG"
    ]
    assert cap_residual < TOL
    assert phase_result["decision"]["generic_three_top_response_locally_complete"]
    assert not phase_result["decision"]["current_growth_dynamics_responds_to_phase"]

    result = {
        "experiment": "cubic boundary phase to renormalized geometry bridge",
        "verdict": (
            "no bridge is generated by honest coarse-graining under the frozen "
            "architecture: the inherited 17-outcome geometry POVM is scalar on "
            "the three-top phase algebra, and all stochastic post-processings "
            "remain phase blind; covariant positive phase-sensitive replacements "
            "exist but form a 480-dimensional fixed-reference family and are new dynamics"
        ),
        "premortem": [
            {"check": "1. Analytical test first", "status": "CLEAN",
             "note": "the scalar-POVM factorization decides every geometry coarse-graining at once"},
            {"check": "2. Observable well-defined", "status": "CLEAN",
             "note": "geometry means the 17 intrinsic parent-automorphism orbits, not decoration equality renamed as shape"},
            {"check": "3. Smuggled assumptions", "status": "FLAG CAUGHT",
             "note": "the constructed cubic-response POVMs are underdetermination controls, not inherited laws"},
            {"check": "4. Physical vs artifact", "status": "CLEAN",
             "note": "the null result is an exact channel identity and not sampling dependent"},
            {"check": "5. Effect size", "status": "CLEAN",
             "note": "the inherited response is exactly zero while control responses have freely scalable size"},
            {"check": "6. Simplest alternative", "status": "CLEAN",
             "note": "ordinary Markov screening explains the zero without a hidden cancellation"},
            {"check": "7. Falsifiability", "status": "CLEAN",
             "note": "any non-scalar inherited geometry effect or nonzero postprocessed phase TV would reverse the theorem"},
        ],
        "inherited_geometry_channel": {
            "formula": "E_g=p_CSG(g) I_27",
            "future_geometry_orbits": geometry_outcomes,
            "phase_algebra_dimension": a3_hermitian_dimension,
            "family_rows": inherited_rows,
            "maximum_normalization_residual": maximum_inherited_normalization_residual,
            "maximum_covariance_residual": maximum_inherited_covariance_residual,
            "maximum_phase_output_TV": maximum_inherited_tv,
            "maximum_random_coarse_graining_phase_TV": maximum_postprocessing_tv,
            "all_stochastic_postprocessings_phase_blind": True,
        },
        "cubic_control": {
            "observable": "(Cycle_123+Cycle_132)/2",
            "invariance_residual": cubic_covariance_residual,
            "maximally_mixed_expectation": reference_cubic,
            "centered_minimum_eigenvalue": centered_minimum,
            "centered_maximum_eigenvalue": centered_maximum,
            "rows": control_rows,
            "interpretation": (
                "positive covariant response channels are easy to manufacture, "
                "but their effect direction, geometry outcome direction, and scale are unselected"
            ),
        },
        "underdetermination": {
            "normalized_covariant_17_outcome_POVM_tangent_dimension": (
                normalized_covariant_povm_tangent_dimension
            ),
            "dimension_after_fixing_one_reference_CSG_output": (
                fixed_reference_marginal_tangent_dimension
            ),
            "covariance_positivity_and_reference_marginal_select_unique_bridge": False,
        },
        "inherited_cross_checks": {
            "previous_maximum_cap_conditioned_future_TV": cap_residual,
            "generic_three_top_phase_response_locally_complete": True,
            "current_growth_phase_response_previously_zero": True,
        },
        "decision": {
            "honest_geometry_coarse_graining_creates_phase_response": False,
            "current_phase_to_geometry_response_rank": 0,
            "positive_covariant_phase_sensitive_geometry_channels_exist": True,
            "such_channels_are_selected_by_current_axioms": False,
            "renaming_decoration_response_as_geometry_allowed": False,
            "new_backreaction_or_non_markov_law_installed": False,
            "frozen_architecture_exhausted_for_phase_to_geometry_bridge": True,
        },
    }

    JSON_PATH.write_text(json.dumps(serializable(result), indent=2) + "\n")

    inherited_table = "\n".join(
        f"| {row['family']} | {row['normalization_residual']:.3e} | "
        f"{row['maximum_phase_output_TV']:.3e} | "
        f"{row['maximum_random_coarse_graining_TV']:.3e} |"
        for row in inherited_rows
    )
    control_table = "\n".join(
        f"| {row['family']} | {row['epsilon']:.6f} | "
        f"{row['phase_output_TV_from_CSG']['coherent_uniform']:.6f} | "
        f"{row['minimum_effect_eigenvalue']:.3e} |"
        for row in control_rows
    )

    md = fr"""# Cubic phase to renormalized-geometry bridge gate

## Verdict

**Honest coarse-graining cannot carry the cubic boundary response into causal
geometry under the frozen architecture.**

The current future-geometry channel has seventeen intrinsic outcomes and POVM

\[
 E_g=p_{{\rm CSG}}(g)I_{{27}}.
\]

It is scalar on the complete three-top phase algebra.  Consequently

\[
 \Pr(g\mid\sigma)=\operatorname{{Tr}}(\rho_3(\sigma)E_g)
 =p_{{\rm CSG}}(g)
\]

for every `[sigma] in D3/S3`.  Any honest geometry coarse-graining is a
stochastic post-processing `C`, and therefore `C G_0(rho)=C p_CSG` remains
state independent.  This is a theorem about the existing channel, not a
failed parameter fit.

| CSG family | normalization residual | phase-output TV | postprocessed TV |
|---|---:|---:|---:|
{inherited_table}

The earlier cap-conditioned census found the same screening directly, with
worst conditional future-geometry TV `{cap_residual:.3e}`.

## Why the cubic observable is not geometry

The symmetric three-cycle

\[
 O_3={{V_{{123}}+V_{{132}}\over2}},
 \qquad \langle O_3\rangle=\operatorname{{Tr}}(\sigma^3),
\]

is a lawful invariant boundary observable.  Its covariance residual is
`{cubic_covariance_residual:.3e}`.  But it acts in the decoration fibre over
one fixed causal order.  Calling its value curvature, volume, or shape would
not derive geometry; it would define a new interpretation map.

## Positive bridges exist but are radically nonunique

To ensure that the null result was not a positivity obstruction, a control
POVM was constructed by perturbing two geometry effects in opposite directions
with the centered cubic observable.  Every control is positive, normalized,
fully `S3_label x S3_top` covariant, and reproduces the original CSG output on
the maximally mixed phase:

| CSG family | perturbation scale | coherent-phase geometry TV | minimum effect eigenvalue |
|---|---:|---:|---:|
{control_table}

These are possible response laws, not predictions.  At an interior constant
POVM, normalized covariant seventeen-outcome channels have tangent dimension

```text
(17-1) x 31 = 496.
```

Even after fixing the complete CSG output on one reference phase, the freedom
is

```text
(17-1) x (31-1) = 480 dimensions.
```

Thus covariance, positivity, normalization, and one fixed unread marginal do
not come close to selecting a bridge.  Choosing the cubic direction, the two
geometry outcomes, and its scale would be a new backreaction law.

## Consequence

The architecture now separates cleanly:

```text
derived three-top phase response        -> nonzero and locally complete
ordinary causal-geometry coarse-grain   -> exactly phase blind
positive covariant response channels    -> plentiful but unselected
```

So the proposed bridge does not exist inside the frozen Markov theory.  The
remaining alternatives are conceptual rather than another finite parameter
scan:

1. keep causal order classical and treat the quantum phase as relational
   boundary physics;
2. add an explicitly retained measurement result followed by classical
   feedback; or
3. replace Markov factorization with a selected non-Markov whole-history law.

Only the third could make geometry intrinsically quantum without reducing the
effect to published classical feedback, and it requires a new foundational
principle.  No raw-label frame, geometry reinterpretation, feedback channel,
or non-Markov law was added here.
"""
    MD_PATH.write_text(md)
    print(json.dumps(serializable(result), indent=2))


if __name__ == "__main__":
    main()
