"""Curvature heat kernel as a qutrit CP instrument and Stinespring process.

Conditional on using the existing Z3 cycle character to act by the qutrit
clock Z, the certified heat probabilities define

    I_phi,t(rho) = q_t(phi) Z^phi rho Z^-phi,
    Phi_t = sum_phi I_phi,t.

This gate checks exact CPTP composition, the retained flux-record dilation,
reflection and spectator covariance, and the reciprocal effect on coherent
geometry records.  It also performs the essential hard control: replace q_t
by the flux marginal induced by the recent factorized complete-history weights.
That control decides whether the channel is already integrated with the event
kernel or only a compatible conditional construction.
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

import curvature_weight_consistency as curvature  # noqa: E402
import local_kernel_group_scan as growth  # noqa: E402
import support_missing_bulk_diamond_action_reconciliation_gate as action  # noqa: E402


MOD = 3
DIMENSION = 3
TOL = 1.0e-10
OMEGA = np.exp(2j * np.pi / MOD)
AREAS = (0.0, 0.1, 0.5, 1.0, 2.0, 5.0)
JSON_PATH = HERE / "support_curvature_heat_channel_instrument_gate.json"
REPORT_PATH = HERE / "support_curvature_heat_channel_instrument_gate_result.md"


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


def max_abs(value):
    array = np.asarray(value)
    return float(np.max(np.abs(array))) if array.size else 0.0


def clock():
    return np.diag((1.0, OMEGA, OMEGA ** 2)).astype(complex)


def parity():
    matrix = np.zeros((DIMENSION, DIMENSION), dtype=complex)
    for column in range(DIMENSION):
        matrix[(-column) % MOD, column] = 1.0
    return matrix


Z = clock()
J = parity()
IDENTITY = np.eye(DIMENSION, dtype=complex)


def powers():
    return tuple(np.linalg.matrix_power(Z, value) for value in range(MOD))


Z_POWERS = powers()


def kraus(probability):
    return tuple(
        math.sqrt(max(float(probability[value]), 0.0)) * Z_POWERS[value]
        for value in range(MOD)
    )


def apply_channel(operator, operators):
    return sum(item @ operator @ item.conj().T for item in operators)


def superoperator(operators):
    return sum(np.kron(item.conj(), item) for item in operators)


def choi(operators):
    vectors = [item.reshape(-1, order="F") for item in operators]
    return sum(np.outer(vector, vector.conj()) for vector in vectors)


def convolution(first, second):
    result = np.zeros(MOD)
    for left in range(MOD):
        for right in range(MOD):
            result[(left + right) % MOD] += first[left] * second[right]
    return result


def stinespring(probability):
    return np.vstack(kraus(probability))


def controlled_clock():
    result = np.zeros((MOD * DIMENSION, MOD * DIMENSION), dtype=complex)
    for value, operator in enumerate(Z_POWERS):
        start = value * DIMENSION
        result[start:start + DIMENSION, start:start + DIMENSION] = operator
    return result


CONTROLLED_CLOCK = controlled_clock()


def prepared_stinespring(probability):
    amplitude = np.sqrt(np.maximum(np.asarray(probability, dtype=float), 0.0))
    preparation = np.kron(amplitude[:, None], IDENTITY)
    return CONTROLLED_CLOCK @ preparation


def partial_trace_system(joint):
    tensor = np.asarray(joint).reshape(MOD, DIMENSION, MOD, DIMENSION)
    return np.trace(tensor, axis1=1, axis2=3)


def partial_trace_environment(joint):
    tensor = np.asarray(joint).reshape(MOD, DIMENSION, MOD, DIMENSION)
    return np.trace(tensor, axis1=0, axis2=2)


def complementary_output(probability, state):
    dilation = stinespring(probability)
    joint = dilation @ state @ dilation.conj().T
    return partial_trace_system(joint)


def trace_distance(first, second):
    difference = (np.asarray(first) - np.asarray(second))
    difference = (difference + difference.conj().T) / 2.0
    return 0.5 * float(np.sum(np.abs(np.linalg.eigvalsh(difference))))


def entropy(state):
    eigenvalues = np.maximum(
        np.linalg.eigvalsh((state + state.conj().T) / 2.0).real, 0.0
    )
    return float(-sum(value * math.log(value, 2)
                      for value in eigenvalues if value > 1.0e-15))


def archive_coisometry(first, second):
    combined = convolution(first, second)
    result = np.zeros((MOD, MOD * MOD), dtype=complex)
    for left in range(MOD):
        for right in range(MOD):
            target = (left + right) % MOD
            if combined[target] > 1.0e-15:
                result[target, MOD * left + right] = math.sqrt(
                    first[left] * second[right] / combined[target]
                )
    return combined, result


def composed_stinespring(first, second):
    result = np.zeros((MOD * MOD * DIMENSION, DIMENSION), dtype=complex)
    for left in range(MOD):
        for right in range(MOD):
            block = MOD * left + right
            result[block * DIMENSION:(block + 1) * DIMENSION] = (
                math.sqrt(first[left] * second[right])
                * Z_POWERS[right] @ Z_POWERS[left]
            )
    return result


def channel_audit(probability, area):
    operators = kraus(probability)
    completeness = sum(item.conj().T @ item for item in operators)
    channel = superoperator(operators)
    choi_matrix = choi(operators)
    retention = math.exp(-area)

    basis_residual = 0.0
    dephasing_residual = 0.0
    for row in range(DIMENSION):
        for column in range(DIMENSION):
            unit = np.zeros((DIMENSION, DIMENSION), dtype=complex)
            unit[row, column] = 1.0
            mapped = apply_channel(unit, operators)
            expected_factor = 1.0 if row == column else retention
            basis_residual = max(
                basis_residual, max_abs(mapped - expected_factor * unit)
            )
            dephased = retention * unit + (1.0 - retention) * np.diag(
                np.diag(unit)
            )
            dephasing_residual = max(
                dephasing_residual, max_abs(mapped - dephased)
            )

    dilation = stinespring(probability)
    prepared = prepared_stinespring(probability)
    environment_reflection = J.copy()
    reflection_residual = max_abs(
        np.kron(environment_reflection, J) @ dilation - dilation @ J
    )

    return {
        "area": area,
        "probability": probability,
        "retention_exp_minus_t": retention,
        "kraus_completeness_residual": max_abs(completeness - IDENTITY),
        "minimum_choi_eigenvalue": float(
            np.min(np.linalg.eigvalsh((choi_matrix + choi_matrix.conj().T) / 2.0))
        ),
        "trace_preservation_superoperator_residual": max_abs(
            apply_channel(IDENTITY, operators) - IDENTITY
        ),
        "matrix_unit_damping_residual": basis_residual,
        "ordinary_dephasing_formula_residual": dephasing_residual,
        "stinespring_isometry_residual": max_abs(
            dilation.conj().T @ dilation - IDENTITY
        ),
        "controlled_preparation_residual": max_abs(dilation - prepared),
        "reflection_stinespring_residual": reflection_residual,
        "superoperator": channel,
    }


def spectator_audit(probability):
    vector = np.zeros(DIMENSION * DIMENSION, dtype=complex)
    for value in range(DIMENSION):
        vector[DIMENSION * value + value] = 1.0 / math.sqrt(DIMENSION)
    state = np.outer(vector, vector.conj())
    operators = [np.kron(item, IDENTITY) for item in kraus(probability)]
    output = apply_channel(state, operators)
    tensor = output.reshape(DIMENSION, DIMENSION, DIMENSION, DIMENSION)
    spectator = np.trace(tensor, axis1=0, axis2=2)
    return max_abs(spectator - IDENTITY / DIMENSION)


def main():
    # ----------------------------------------------------------- canonical law
    rows = []
    for area in AREAS:
        rows.append(channel_audit(curvature.heat_kernel(area), area))

    composition_rows = []
    maximum_composition_residual = 0.0
    maximum_archive_residual = 0.0
    maximum_coisometry_residual = 0.0
    maximum_order_residual = 0.0
    for first_area, second_area in (
        (0.1, 0.2), (0.3, 0.7), (0.5, 1.0), (1.0, 2.0), (2.0, 5.0)
    ):
        first = curvature.heat_kernel(first_area)
        second = curvature.heat_kernel(second_area)
        target = curvature.heat_kernel(first_area + second_area)
        first_super = superoperator(kraus(first))
        second_super = superoperator(kraus(second))
        target_super = superoperator(kraus(target))
        composition_residual = max_abs(
            second_super @ first_super - target_super
        )

        combined, coisometry = archive_coisometry(first, second)
        fine_dilation = composed_stinespring(first, second)
        coarse_dilation = np.kron(coisometry, IDENTITY) @ fine_dilation
        archive_residual = max_abs(coarse_dilation - stinespring(target))
        coisometry_residual = max_abs(
            coisometry @ coisometry.conj().T - np.eye(MOD)
        )

        reverse_combined, reverse_coisometry = archive_coisometry(second, first)
        reverse_fine = composed_stinespring(second, first)
        reverse_coarse = np.kron(reverse_coisometry, IDENTITY) @ reverse_fine
        order_residual = max(
            max_abs(combined - target),
            max_abs(reverse_combined - target),
            max_abs(reverse_coarse - coarse_dilation),
        )
        maximum_composition_residual = max(
            maximum_composition_residual, composition_residual
        )
        maximum_archive_residual = max(maximum_archive_residual, archive_residual)
        maximum_coisometry_residual = max(
            maximum_coisometry_residual, coisometry_residual
        )
        maximum_order_residual = max(maximum_order_residual, order_residual)
        composition_rows.append({
            "first_area": first_area,
            "second_area": second_area,
            "channel_composition_residual": composition_residual,
            "probability_convolution_residual": max_abs(combined - target),
            "archive_coisometry_residual": coisometry_residual,
            "coarsened_Stinespring_residual": archive_residual,
            "forward_reverse_order_residual": order_residual,
        })

    # ---------------------------------------------------------- state response
    area = 1.0
    probability = curvature.heat_kernel(area)
    ket_zero = np.asarray((1.0, 0.0, 0.0), dtype=complex)
    ket_plus = np.ones(DIMENSION, dtype=complex) / math.sqrt(DIMENSION)
    rho_zero = np.outer(ket_zero, ket_zero.conj())
    rho_plus = np.outer(ket_plus, ket_plus.conj())
    output_zero = apply_channel(rho_zero, kraus(probability))
    output_plus = apply_channel(rho_plus, kraus(probability))
    environment_zero = complementary_output(probability, rho_zero)
    environment_plus = complementary_output(probability, rho_plus)
    diagonal_record_residual = max(
        max_abs(np.diag(environment_zero).real - probability),
        max_abs(np.diag(environment_plus).real - probability),
    )
    coherent_geometry_response = trace_distance(environment_zero, environment_plus)
    state_response = {
        "area": area,
        "heat_probability": probability,
        "basis_state_output_residual": max_abs(output_zero - rho_zero),
        "plus_state_output_purity": float(np.trace(output_plus @ output_plus).real),
        "plus_state_output_entropy_bits": entropy(output_plus),
        "plus_state_expected_entropy_H_heat_bits": float(
            -sum(value * math.log(value, 2) for value in probability if value > 0)
        ),
        "geometry_record_diagonal_input_independence_residual": diagonal_record_residual,
        "geometry_record_trace_distance_between_qutrit_inputs": coherent_geometry_response,
        "geometry_zero_input_purity": float(
            np.trace(environment_zero @ environment_zero).real
        ),
        "geometry_plus_input_purity": float(
            np.trace(environment_plus @ environment_plus).real
        ),
        "interpretation": (
            "the qutrit changes coherent geometry-record off-diagonals but not "
            "the flux probabilities; this is coherence backreaction, not a "
            "change of the classical growth law"
        ),
    }

    maximum_state_independent_flux_residual = 0.0
    test_kets = (
        ket_zero,
        ket_plus,
        np.asarray((1.0, 1.0j, -0.4), dtype=complex),
    )
    for ket in test_kets:
        ket = ket / np.linalg.norm(ket)
        state = np.outer(ket, ket.conj())
        environment = complementary_output(probability, state)
        maximum_state_independent_flux_residual = max(
            maximum_state_independent_flux_residual,
            max_abs(np.diag(environment).real - probability),
        )

    # ------------------------------------------- factorized event-law control
    scalar_group = growth.cyclic_group(MOD)
    edge_configurations = tuple(itertools.product(range(MOD), repeat=4))
    base_flux_weight = np.zeros(MOD)
    for edges in edge_configurations:
        history_weight = abs(action.history_amplitudes(scalar_group, edges)[0]) ** 2
        base_flux_weight[action.diamond_flux(edges)] += history_weight

    def induced_probability(test_area):
        weighted = base_flux_weight * curvature.heat_kernel(test_area)
        return weighted / np.sum(weighted)

    induced_rows = []
    for test_area in AREAS:
        induced = induced_probability(test_area)
        retention = (3.0 * induced[0] - 1.0) / 2.0
        induced_rows.append({
            "area": test_area,
            "induced_flux_probability": induced,
            "effective_dephasing_retention": retention,
            "canonical_retention_exp_minus_t": math.exp(-test_area),
            "retention_defect": abs(retention - math.exp(-test_area)),
        })

    induced_composition_rows = []
    maximum_induced_semigroup_residual = 0.0
    maximum_induced_channel_residual = 0.0
    for first_area, second_area in (
        (0.1, 0.2), (0.3, 0.7), (0.5, 1.0), (1.0, 2.0), (2.0, 5.0)
    ):
        first = induced_probability(first_area)
        second = induced_probability(second_area)
        target = induced_probability(first_area + second_area)
        probability_residual = max_abs(convolution(first, second) - target)
        channel_residual = max_abs(
            superoperator(kraus(second)) @ superoperator(kraus(first))
            - superoperator(kraus(target))
        )
        maximum_induced_semigroup_residual = max(
            maximum_induced_semigroup_residual, probability_residual
        )
        maximum_induced_channel_residual = max(
            maximum_induced_channel_residual, channel_residual
        )
        induced_composition_rows.append({
            "first_area": first_area,
            "second_area": second_area,
            "probability_semigroup_residual": probability_residual,
            "channel_semigroup_residual": channel_residual,
        })

    limiting_probability = base_flux_weight / np.sum(base_flux_weight)
    limiting_idempotence_residual = max_abs(
        convolution(limiting_probability, limiting_probability)
        - limiting_probability
    )
    limiting_uniform_residual = max_abs(
        limiting_probability - np.ones(MOD) / MOD
    )

    maximum_canonical_residual = max(
        max(
            row["kraus_completeness_residual"],
            max(0.0, -row["minimum_choi_eigenvalue"]),
            row["trace_preservation_superoperator_residual"],
            row["matrix_unit_damping_residual"],
            row["ordinary_dephasing_formula_residual"],
            row["stinespring_isometry_residual"],
            row["controlled_preparation_residual"],
            row["reflection_stinespring_residual"],
        )
        for row in rows
    )
    maximum_canonical_residual = max(
        maximum_canonical_residual,
        maximum_composition_residual,
        maximum_archive_residual,
        maximum_coisometry_residual,
        maximum_order_residual,
        spectator_audit(probability),
        maximum_state_independent_flux_residual,
    )

    decision = {
        "canonical_heat_instrument_is_CPTP_semigroup": (
            maximum_canonical_residual < TOL
        ),
        "canonical_instrument_has_retained_flux_Stinespring_composition": (
            maximum_archive_residual < TOL
            and maximum_coisometry_residual < TOL
        ),
        "curvature_heat_channel_equals_ordinary_qutrit_dephasing": all(
            row["ordinary_dephasing_formula_residual"] < TOL for row in rows
        ),
        "qutrit_changes_geometry_flux_probabilities": (
            maximum_state_independent_flux_residual > TOL
        ),
        "qutrit_changes_coherent_geometry_record": (
            coherent_geometry_response > 1.0e-3
        ),
        "factorized_event_weight_flux_channel_is_semigroup": (
            maximum_induced_semigroup_residual < TOL
            and maximum_induced_channel_residual < TOL
        ),
        "programme_adoption": False,
        "maximum_canonical_gate_residual": maximum_canonical_residual,
        "maximum_factorized_control_probability_semigroup_residual": (
            maximum_induced_semigroup_residual
        ),
        "maximum_factorized_control_channel_semigroup_residual": (
            maximum_induced_channel_residual
        ),
    }

    result = {
        "experiment": "curvature heat-kernel qutrit CP instrument",
        "construction": {
            "instrument": "I_phi,t(rho)=q_t(phi) Z^phi rho Z^-phi",
            "unread_channel": "Phi_t=sum_phi I_phi,t",
            "closed_form": (
                "Phi_t(rho)=exp(-t) rho + (1-exp(-t)) Diag(rho)"
            ),
            "Stinespring": (
                "V_t|psi>=sum_phi sqrt(q_t(phi)) |phi> tensor Z^phi|psi>"
            ),
            "selected_character": (
                "the certified scalar cycle character; unused Z3 holonomy "
                "coordinate is a spectator"
            ),
            "rate": "unit rate in the audit; kappa remains unselected",
        },
        "canonical_rows": rows,
        "composition_rows": composition_rows,
        "state_response": state_response,
        "spectator_residual": spectator_audit(probability),
        "maximum_state_independent_flux_residual": (
            maximum_state_independent_flux_residual
        ),
        "factorized_event_weight_control": {
            "status": (
                "diagnostic only; scalar factorized history weights multiplied "
                "by the heat face factor and globally normalized"
            ),
            "base_flux_weight": base_flux_weight,
            "rows": induced_rows,
            "composition_rows": induced_composition_rows,
            "limiting_flux_probability": limiting_probability,
            "limiting_uniform_residual": limiting_uniform_residual,
            "limiting_convolution_idempotence_residual": (
                limiting_idempotence_residual
            ),
        },
        "decision": decision,
        "premortem": {
            "analytic_first": (
                "CLEAN: group convolution and the Fourier mode give the channel "
                "and semigroup identities exactly"
            ),
            "observable": (
                "CLEAN: the instrument record is the supported selected cycle "
                "flux, not an arbitrary edge or birth-order label"
            ),
            "smuggled_assumption": (
                "FLAG: identifying the existing qutrit clock as the carrier on "
                "which curvature acts is a coupling choice; no adoption follows"
            ),
            "physical_vs_algorithmic": (
                "CLEAN: both middle-birth order and face subdivision reduce to "
                "commutative group addition"
            ),
            "effect_size": (
                "CLEAN: purity, entropy and coherent-record trace distance are "
                "reported at unit area"
            ),
            "simplest_alternative": (
                "CLEAN: the channel is explicitly identified as ordinary "
                "dephasing noise, not automatically quantum gravity"
            ),
            "falsifier": (
                "CLEAN: failure of CPTP completeness, convolution composition, "
                "reflection, spectator pullback, or the raw-weight control"
            ),
        },
    }

    JSON_PATH.write_text(json.dumps(serializable(result), indent=2), encoding="utf-8")

    induced_table = "\n".join(
        "| {area:.1f} | {p0:.6f} | {eta:.6f} | {target:.6f} |".format(
            area=row["area"],
            p0=row["induced_flux_probability"][0],
            eta=row["effective_dephasing_retention"],
            target=row["canonical_retention_exp_minus_t"],
        )
        for row in induced_rows
    )
    report = f"""# Curvature heat-kernel qutrit instrument

## Verdict

**The channel construction passes exactly; integration with the recent event
kernel fails.**  Conditional on the already available qutrit clock action, the
`Z3` curvature heat law defines a CPTP random-unitary instrument

```text
I_phi,t(rho) = q_t(phi) Z^phi rho Z^-phi.
```

Its unread channel is

```text
Phi_t(rho) = exp(-t) rho + (1-exp(-t)) Diag(rho),
```

with worst canonical residual `{maximum_canonical_residual:.3e}`.  Thus the
curvature heat semigroup is exactly Fourier-dual to the ordinary qutrit
dephasing/visibility semigroup already encountered in the Hesse arm.

This is a real cross-connection, but not a derivation of the coupling or its
rate.  It says that **if** the selected cycle character acts by the existing
clock, the curvature diffusion exponent and quantum visibility exponent are
the same parameter.

## Channel and retained record

The minimal dilation is

```text
V_t|psi> = sum_phi sqrt(q_t(phi)) |phi> tensor Z^phi|psi>.
```

It is an isometry, not collapse.  Keeping `|phi>` retains a coherent flux
archive; dephasing or reading that archive is the separately classified
publication operation.

For every tested pair of face areas:

| Gate | Worst residual |
|---|---:|
| channel composition | `{maximum_composition_residual:.3e}` |
| heat probability convolution | `{max(row['probability_convolution_residual'] for row in composition_rows):.3e}` |
| archive coisometry | `{maximum_coisometry_residual:.3e}` |
| coarsened Stinespring map | `{maximum_archive_residual:.3e}` |
| forward/reverse face order | `{maximum_order_residual:.3e}` |

The archive coisometry groups two retained increments by
`phi_total=phi_1+phi_2`; no character label is resampled or discarded.

## What backreacts?

At unit area, a clock-basis state is fixed.  A uniform coherent qutrit becomes
mixed with

```text
purity       = {state_response['plus_state_output_purity']:.6f}
entropy      = {state_response['plus_state_output_entropy_bits']:.6f} bits.
```

The complementary geometry record changes by trace distance
`{coherent_geometry_response:.6f}` between those two qutrit inputs.  Hence the
interaction is reciprocal at the level of **geometry coherence**.  But every
input gives the same flux probabilities, to residual
`{maximum_state_independent_flux_residual:.3e}`.  The qutrit does not change
which curvature outcome occurs.  This is coherent-record backreaction, not a
modified classical growth law and not yet an escape from the S&S probability
obstruction.

## Hard control: actual factorized history weights

Multiplying the recent scalar complete-history weights by the heat face factor
does not leave the bare heat marginal.  It induces:

| area | induced `P(Phi=0)` | effective visibility | `exp(-t)` |
|---:|---:|---:|---:|
{induced_table}

The induced channel fails composition:

```text
maximum probability-semigroup residual = {maximum_induced_semigroup_residual:.6f}
maximum channel-semigroup residual     = {maximum_induced_channel_residual:.6f}
```

Its infinite-area limit is nonuniform by
`{limiting_uniform_residual:.6f}` and is not convolution-idempotent by
`{limiting_idempotence_residual:.6f}`.  Therefore this is not a harmless change
of rate or parameterization.  The factorized event kernel and the curvature
heat semigroup are different dynamics.

## Consequence

We have gained an exact bridge:

```text
Z3 curvature heat flow
    <Fourier duality>
qutrit dephasing / Hesse visibility flow.
```

But the bridge also exposes the outstanding architectural choice.  The heat
semigroup works with the canonical independent cycle law; the recent
factorized event weights destroy it.  We cannot keep both unchanged.

The next foundational gate should therefore stop adding quantum machinery and
classify the smallest replacement of the scalar event weight whose induced
cycle marginal is the heat semigroup while preserving incidence conservation,
diamond birth-order covariance, reflection, and spectator Bell ratios.  If no
such local replacement exists, the heat action belongs at completed-history
level only and the underlying event process must remain different.

## Premortem status

The clock coupling is an explicit conditional bridge and is not adopted as a
new law.  The retained environment is not called a published fact.  The boring
explanation—ordinary dephasing noise—is the correct one until a reverse change
in growth probabilities is lawfully derived.

Reproduce with:

```text
python working/support_curvature_heat_channel_instrument_gate.py
```
"""
    REPORT_PATH.write_text(report, encoding="utf-8")

    print("=== curvature heat-channel instrument gate ===")
    print(json.dumps(decision, indent=2))
    if not decision["canonical_heat_instrument_is_CPTP_semigroup"]:
        raise AssertionError("canonical heat instrument failed")
    if decision["factorized_event_weight_flux_channel_is_semigroup"]:
        raise AssertionError("factorized control unexpectedly formed a semigroup")
    print("CURVATURE HEAT-CHANNEL INSTRUMENT GATE COMPLETE")


if __name__ == "__main__":
    main()
