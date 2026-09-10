"""Classify the factorized flux tilt as bulk Doob law or boundary conditioning.

The curvature-channel gate exposed the one-face family

    r_t(phi) = b(phi) q_t(phi) / <b,q_t>,

where q_t is the Z3 heat kernel and b is the flux marginal of the recent
factorized complete-history weight.  This script tests three distinct claims:

* time-homogeneous Doob law: b must be a positive eigenfunction of the heat
  generator;
* fixed-horizon boundary bridge: the backward potential Q_(T-s)b gives an
  exact time-inhomogeneous Markov family ending in the displayed r_T;
* microscopic origin: ablate the independent-edge and terminal-charge factors
  before interpreting the aggregate tilt as state rather than law.

The test is only on the supported scalar cycle marginal.  It does not classify
the full charge-resolved decorated growth process.
"""

from __future__ import annotations

import itertools
import json
import math
from pathlib import Path
import sys

import numpy as np
from scipy.linalg import expm


HERE = Path(__file__).resolve().parent
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))

import curvature_weight_consistency as curvature  # noqa: E402
import local_kernel_group_scan as growth  # noqa: E402
import support_missing_bulk_diamond_action_reconciliation_gate as action  # noqa: E402


MOD = 3
TOL = 1.0e-10
JSON_PATH = HERE / "support_flux_tilt_doob_boundary_classification_gate.json"
REPORT_PATH = HERE / "support_flux_tilt_doob_boundary_classification_gate_result.md"


def serializable(value):
    if isinstance(value, dict):
        return {str(key): serializable(item) for key, item in value.items()}
    if isinstance(value, (tuple, list)):
        return [serializable(item) for item in value]
    if isinstance(value, np.ndarray):
        return serializable(value.tolist())
    if isinstance(value, np.generic):
        return value.item()
    return value


def max_abs(value):
    array = np.asarray(value)
    return float(np.max(np.abs(array))) if array.size else 0.0


def total_variation(first, second):
    return 0.5 * float(np.sum(np.abs(np.asarray(first) - np.asarray(second))))


def heat_matrix(time):
    probability = curvature.heat_kernel(time)
    return np.asarray([
        [probability[(target - source) % MOD] for target in range(MOD)]
        for source in range(MOD)
    ])


def convolution(first, second):
    result = np.zeros(MOD)
    for left in range(MOD):
        for right in range(MOD):
            result[(left + right) % MOD] += first[left] * second[right]
    return result


GENERATOR = np.asarray((
    (-2.0 / 3.0, 1.0 / 3.0, 1.0 / 3.0),
    (1.0 / 3.0, -2.0 / 3.0, 1.0 / 3.0),
    (1.0 / 3.0, 1.0 / 3.0, -2.0 / 3.0),
))
REFLECTION = np.asarray(((1, 0, 0), (0, 0, 1), (0, 1, 0)), dtype=float)


def tilted_endpoint(base, time, source=0):
    row = heat_matrix(time)[source]
    weighted = row * base
    return weighted / np.sum(weighted)


def homogeneous_doob_kernel(base, time):
    heat = heat_matrix(time)
    backward = heat @ base
    return heat * base[None, :] / backward[:, None]


def bridge_kernel(base, horizon, start, stop):
    if not (0.0 <= start <= stop <= horizon + 1.0e-14):
        raise ValueError("invalid bridge interval")
    transition = heat_matrix(stop - start)
    backward_start = heat_matrix(horizon - start) @ base
    backward_stop = heat_matrix(horizon - stop) @ base
    return transition * backward_stop[None, :] / backward_start[:, None]


def flux_ablation():
    group = growth.cyclic_group(MOD)
    edge_factor = np.exp(-growth.BETA * group.distance)
    charge_factor = np.exp(-2.0 * growth.GAMMA * group.distance)
    totals = {
        "uniform_counting": np.zeros(MOD),
        "edge_only": np.zeros(MOD),
        "terminal_charge_only": np.zeros(MOD),
        "full_factorized": np.zeros(MOD),
        "direct_history_amplitude": np.zeros(MOD),
    }
    factorization_residual = 0.0
    for edges in itertools.product(range(MOD), repeat=4):
        flux = action.diamond_flux(edges)
        charges = action.diamond_charges(edges)
        edge_weight = float(np.prod(edge_factor[np.asarray(edges, dtype=int)]))
        charge_weight = float(np.prod(charge_factor[np.asarray(charges, dtype=int)]))
        direct = abs(action.history_amplitudes(group, edges)[0]) ** 2
        totals["uniform_counting"][flux] += 1.0
        totals["edge_only"][flux] += edge_weight
        totals["terminal_charge_only"][flux] += charge_weight
        totals["full_factorized"][flux] += edge_weight * charge_weight
        totals["direct_history_amplitude"][flux] += direct
        factorization_residual = max(
            factorization_residual, abs(direct - edge_weight * charge_weight)
        )

    rows = {}
    uniform = np.ones(MOD) / MOD
    for name, values in totals.items():
        normalized = values / np.sum(values)
        rows[name] = {
            "unnormalized_flux_weight": values,
            "normalized_flux_weight": normalized,
            "flat_to_each_curved_ratio": float(values[0] / values[1]),
            "uniform_total_variation": total_variation(normalized, uniform),
            "generator_harmonic_residual": max_abs(GENERATOR @ values),
        }
    return rows, factorization_residual


def main():
    ablation, factorization_residual = flux_ablation()
    base = np.asarray(ablation["full_factorized"]["unnormalized_flux_weight"])
    normalized_base = base / np.sum(base)
    edge_base = np.asarray(ablation["edge_only"]["unnormalized_flux_weight"])
    normalized_edge_base = edge_base / np.sum(edge_base)

    # The squared one-edge amplitude is a reflection-symmetric Z3 law.  Such a
    # law is exactly a heat kernel whenever its nontrivial Fourier mode is in
    # [0,1].  Four signed independent edges convolve that mode four times.
    scalar_group = growth.cyclic_group(MOD)
    one_edge_weight = np.exp(-growth.BETA * scalar_group.distance)
    one_edge_probability = one_edge_weight / np.sum(one_edge_weight)
    one_edge_retention = float(one_edge_probability[0] - one_edge_probability[1])
    one_edge_area = -math.log(one_edge_retention)
    predicted_edge_flux = np.asarray((1.0, 0.0, 0.0))
    for _ in range(4):
        predicted_edge_flux = convolution(predicted_edge_flux, one_edge_probability)
    diamond_edge_area = 4.0 * one_edge_area
    edge_heat_residual = max(
        max_abs(predicted_edge_flux - normalized_edge_base),
        max_abs(curvature.heat_kernel(diamond_edge_area) - normalized_edge_base),
    )
    convolution_integration_residual = 0.0
    pointwise_vs_convolution_TV = 0.0
    for time in (0.1, 0.5, 1.0, 2.0, 5.0):
        convolved = convolution(normalized_edge_base, curvature.heat_kernel(time))
        target = curvature.heat_kernel(diamond_edge_area + time)
        convolution_integration_residual = max(
            convolution_integration_residual, max_abs(convolved - target)
        )
        pointwise = tilted_endpoint(edge_base, time)
        pointwise_vs_convolution_TV = max(
            pointwise_vs_convolution_TV, total_variation(pointwise, convolved)
        )

    marginal_heat_identity = {
        "normalized_one_edge_law": one_edge_probability,
        "one_edge_Fourier_retention": one_edge_retention,
        "one_edge_effective_area": one_edge_area,
        "four_edge_diamond_effective_area": diamond_edge_area,
        "predicted_fourfold_convolution": predicted_edge_flux,
        "measured_edge_only_flux_marginal": normalized_edge_base,
        "edge_flux_is_exact_heat_kernel_residual": edge_heat_residual,
        "convolving_additional_heat_increment_residual": (
            convolution_integration_residual
        ),
        "maximum_pointwise_product_vs_convolution_TV": pointwise_vs_convolution_TV,
        "interpretation": (
            "after the charge coboundary is removed, the isolated-diamond flux "
            "marginal of four independent edge marks lies exactly on the same "
            "Z3 heat semigroup.  Multiplication by a second heat weight is "
            "Bayesian/end-point fusion, whereas an independent additive heat "
            "increment composes by convolution.  Marginal equality does not "
            "turn an edge-factorized law into a non-coboundary face interaction."
        ),
    }

    charge_amplification = {
        "full_vs_edge_only_flux_TV": total_variation(
            normalized_base, normalized_edge_base
        ),
        "edge_only_log_flat_curved_ratio": math.log(
            ablation["edge_only"]["flat_to_each_curved_ratio"]
        ),
        "full_log_flat_curved_ratio": math.log(
            ablation["full_factorized"]["flat_to_each_curved_ratio"]
        ),
    }
    charge_amplification["excess_log_bias_from_edge_charge_correlation"] = (
        charge_amplification["full_log_flat_curved_ratio"]
        - charge_amplification["edge_only_log_flat_curved_ratio"]
    )

    # ------------------------------------------------ homogeneous Doob test
    generated = GENERATOR @ base
    best_eigenvalue = float(np.dot(base, generated) / np.dot(base, base))
    eigen_residual = max_abs(generated - best_eigenvalue * base)
    relative_eigen_residual = eigen_residual / max_abs(generated)
    positive_nonconstant = bool(np.min(base) > 0 and np.ptp(base) > TOL)
    generator_eigenvalues = np.linalg.eigvalsh(GENERATOR)

    homogeneous_rows = []
    homogeneous_semigroup_residual = 0.0
    endpoint_row_residual = 0.0
    for first, second in ((0.1, 0.2), (0.3, 0.7), (0.5, 1.0), (1.0, 2.0)):
        first_kernel = homogeneous_doob_kernel(base, first)
        second_kernel = homogeneous_doob_kernel(base, second)
        target_kernel = homogeneous_doob_kernel(base, first + second)
        residual = max_abs(first_kernel @ second_kernel - target_kernel)
        homogeneous_semigroup_residual = max(
            homogeneous_semigroup_residual, residual
        )
        endpoint_row_residual = max(
            endpoint_row_residual,
            max_abs(first_kernel[0] - tilted_endpoint(base, first)),
        )
        homogeneous_rows.append({
            "first_time": first,
            "second_time": second,
            "Chapman_Kolmogorov_residual": residual,
            "row_stochastic_residual": max(
                max_abs(np.sum(first_kernel, axis=1) - 1.0),
                max_abs(np.sum(second_kernel, axis=1) - 1.0),
            ),
        })

    # ------------------------------------------------ fixed-horizon bridges
    bridge_rows = []
    maximum_bridge_composition_residual = 0.0
    maximum_bridge_stochastic_residual = 0.0
    maximum_bridge_endpoint_residual = 0.0
    maximum_bridge_reflection_residual = 0.0
    for horizon, first_cut, second_cut in (
        (1.0, 0.25, 0.65),
        (2.0, 0.4, 1.3),
        (5.0, 1.0, 3.0),
        (10.0, 2.0, 7.0),
    ):
        direct = bridge_kernel(base, horizon, 0.0, second_cut)
        staged = (
            bridge_kernel(base, horizon, 0.0, first_cut)
            @ bridge_kernel(base, horizon, first_cut, second_cut)
        )
        composition_residual = max_abs(direct - staged)
        endpoint = bridge_kernel(base, horizon, 0.0, horizon)[0]
        expected_endpoint = tilted_endpoint(base, horizon)
        endpoint_residual = max_abs(endpoint - expected_endpoint)
        kernels = (
            bridge_kernel(base, horizon, 0.0, first_cut),
            bridge_kernel(base, horizon, first_cut, second_cut),
            bridge_kernel(base, horizon, second_cut, horizon),
        )
        stochastic_residual = max(
            max_abs(np.sum(kernel, axis=1) - 1.0) for kernel in kernels
        )
        reflection_residual = max(
            max_abs(REFLECTION @ kernel @ REFLECTION - kernel)
            for kernel in kernels
        )
        maximum_bridge_composition_residual = max(
            maximum_bridge_composition_residual, composition_residual
        )
        maximum_bridge_stochastic_residual = max(
            maximum_bridge_stochastic_residual, stochastic_residual
        )
        maximum_bridge_endpoint_residual = max(
            maximum_bridge_endpoint_residual, endpoint_residual
        )
        maximum_bridge_reflection_residual = max(
            maximum_bridge_reflection_residual, reflection_residual
        )
        bridge_rows.append({
            "horizon": horizon,
            "first_cut": first_cut,
            "second_cut": second_cut,
            "composition_residual": composition_residual,
            "row_stochastic_residual": stochastic_residual,
            "endpoint_tilt_residual": endpoint_residual,
            "reflection_residual": reflection_residual,
        })

    # Same early interval, different terminal horizon: explicit future-state
    # dependence rather than a time-homogeneous bulk law.
    local_stop = 0.1
    horizons = (0.5, 1.0, 2.0, 5.0, 10.0)
    local_rows = []
    for horizon in horizons:
        kernel = bridge_kernel(base, horizon, 0.0, local_stop)
        local_rows.append({
            "terminal_horizon": horizon,
            "early_transition_from_flat": kernel[0],
            "TV_from_bare_heat_step": total_variation(
                kernel[0], heat_matrix(local_stop)[0]
            ),
        })
    horizon_dependence_diameter = max(
        total_variation(first["early_transition_from_flat"],
                        second["early_transition_from_flat"])
        for first in local_rows for second in local_rows
    )

    # ------------------------------------------------------- initial-state test
    initial_state_rows = []
    for time in (0.1, 0.5, 1.0, 2.0, 5.0):
        evolved_initial = normalized_base @ heat_matrix(time)
        endpoint_conditioned = tilted_endpoint(base, time)
        initial_state_rows.append({
            "time": time,
            "heat_evolved_initial_b": evolved_initial,
            "endpoint_conditioned_b": endpoint_conditioned,
            "total_variation": total_variation(
                evolved_initial, endpoint_conditioned
            ),
        })
    minimum_initial_state_separation = min(
        row["total_variation"] for row in initial_state_rows
    )
    maximum_initial_state_separation = max(
        row["total_variation"] for row in initial_state_rows
    )

    # -------------------------------------- minimal new bulk-potential control
    # A diagonal Feynman-Kac potential can make b a zero mode of L+V.  This is
    # always constructible, hence is reported as the price of a new law rather
    # than a derivation.
    repair_potential = -(GENERATOR @ base) / base
    schrodinger_generator = GENERATOR + np.diag(repair_potential)
    repair_harmonic_residual = max_abs(schrodinger_generator @ base)
    transformed_generator = np.zeros_like(GENERATOR)
    for source in range(MOD):
        for target in range(MOD):
            if source != target:
                transformed_generator[source, target] = (
                    GENERATOR[source, target] * base[target] / base[source]
                )
        transformed_generator[source, source] = -np.sum(
            transformed_generator[source]
        )
    transformed_rowsum_residual = max_abs(np.sum(transformed_generator, axis=1))
    transformed_offdiagonal_floor = float(np.min(
        transformed_generator[~np.eye(MOD, dtype=bool)]
    ))
    transformed_endpoint_difference = total_variation(
        expm(transformed_generator)[0], tilted_endpoint(base, 1.0)
    )

    decision = {
        "base_flux_tilt_is_positive_nonconstant": positive_nonconstant,
        "base_flux_tilt_is_heat_generator_eigenfunction": eigen_residual < TOL,
        "time_homogeneous_bare_heat_Doob_transform_exists": (
            eigen_residual < TOL and homogeneous_semigroup_residual < TOL
        ),
        "fixed_horizon_boundary_bridge_exists": max(
            maximum_bridge_composition_residual,
            maximum_bridge_stochastic_residual,
            maximum_bridge_endpoint_residual,
            maximum_bridge_reflection_residual,
        ) < TOL,
        "tilt_is_merely_an_initial_distribution": (
            maximum_initial_state_separation < TOL
        ),
        "edge_only_bulk_factor_already_biases_flux": (
            ablation["edge_only"]["uniform_total_variation"] > 1.0e-3
        ),
        "charge_terminal_factor_already_biases_flux": (
            ablation["terminal_charge_only"]["uniform_total_variation"] > 1.0e-3
        ),
        "minimal_new_Feynman_Kac_potential_can_make_b_harmonic": (
            repair_harmonic_residual < TOL
        ),
        "Doob_gauged_edge_flux_marginal_is_exact_heat_kernel": (
            edge_heat_residual < TOL
        ),
        "additional_independent_heat_increment_composes_by_convolution": (
            convolution_integration_residual < TOL
        ),
        "programme_adoption": False,
    }

    result = {
        "experiment": "Z3 flux-tilt Doob versus boundary-state classification",
        "scope": (
            "selected scalar cycle marginal only; full charge-resolved growth "
            "and a global all-causet bridge are not classified"
        ),
        "base_flux_ablation": ablation,
        "charge_coboundary_amplification": charge_amplification,
        "edge_flux_heat_identity": marginal_heat_identity,
        "direct_factorization_residual": factorization_residual,
        "bare_heat_generator": GENERATOR,
        "generator_eigenvalues": generator_eigenvalues,
        "homogeneous_Doob_test": {
            "base_b": base,
            "normalized_b": normalized_base,
            "flat_to_curved_ratio": float(base[0] / base[1]),
            "best_eigenvalue": best_eigenvalue,
            "eigen_residual": eigen_residual,
            "relative_eigen_residual": relative_eigen_residual,
            "strict_positive_eigenfunction_theorem": (
                "Q_t is strictly positive for t>0; Perron-Frobenius makes the "
                "constant vector the unique strictly positive eigenfunction. "
                "The measured b is positive and nonconstant."
            ),
            "rows": homogeneous_rows,
            "maximum_Chapman_Kolmogorov_residual": homogeneous_semigroup_residual,
            "endpoint_row_formula_residual": endpoint_row_residual,
        },
        "fixed_horizon_bridge": {
            "formula": (
                "h_s=Q_(T-s)b; K_(s,t)(x,y)=Q_(t-s)(x,y)h_t(y)/h_s(x)"
            ),
            "rows": bridge_rows,
            "maximum_composition_residual": maximum_bridge_composition_residual,
            "maximum_stochastic_residual": maximum_bridge_stochastic_residual,
            "maximum_endpoint_residual": maximum_bridge_endpoint_residual,
            "maximum_reflection_residual": maximum_bridge_reflection_residual,
            "local_horizon_dependence_rows": local_rows,
            "same_early_step_horizon_TV_diameter": horizon_dependence_diameter,
        },
        "initial_state_control": {
            "rows": initial_state_rows,
            "minimum_TV_separation": minimum_initial_state_separation,
            "maximum_TV_separation": maximum_initial_state_separation,
        },
        "new_bulk_potential_control": {
            "potential_V_equals_minus_Lb_over_b": repair_potential,
            "potential_spread": float(np.ptp(repair_potential)),
            "Schrodinger_harmonic_residual": repair_harmonic_residual,
            "Doob_generator": transformed_generator,
            "Doob_generator_rowsum_residual": transformed_rowsum_residual,
            "Doob_generator_offdiagonal_floor": transformed_offdiagonal_floor,
            "unit_time_endpoint_TV_from_conditioned_family": (
                transformed_endpoint_difference
            ),
            "interpretation": (
                "a genuine homogeneous repair exists only after adding a new "
                "flatness-dependent Feynman-Kac potential; it is a different "
                "bulk law and does not reproduce the endpoint-conditioned family"
            ),
        },
        "decision": decision,
        "premortem": {
            "analytic_first": (
                "CLEAN: eigenfunction necessity and bridge composition are exact"
            ),
            "observable": "CLEAN: supported reflection-invariant scalar cycle flux",
            "smuggled_assumption": (
                "FLAG: charge and edge data are aggregated into one flux marginal; "
                "no conclusion about the full event kernel is promoted"
            ),
            "physical_vs_algorithmic": "CLEAN: no simulation or birth-order clock",
            "effect_size": (
                "CLEAN: eigen, Chapman-Kolmogorov and horizon-TV defects reported"
            ),
            "simplest_alternative": (
                "CLEAN: exact terminal bridge and initial-state controls are built"
            ),
            "falsifier": (
                "CLEAN: a positive eigenfunction, homogeneous CK pass, or failed "
                "bridge identity would overturn the classification"
            ),
        },
    }

    JSON_PATH.write_text(json.dumps(serializable(result), indent=2), encoding="utf-8")

    ablation_table = "\n".join(
        "| {name} | {ratio:.6f} | {tv:.6f} |".format(
            name=name,
            ratio=row["flat_to_each_curved_ratio"],
            tv=row["uniform_total_variation"],
        )
        for name, row in ablation.items()
    )
    local_table = "\n".join(
        "| {horizon:.1f} | {flat:.6f} | {tv:.6f} |".format(
            horizon=row["terminal_horizon"],
            flat=row["early_transition_from_flat"][0],
            tv=row["TV_from_bare_heat_step"],
        )
        for row in local_rows
    )
    report = f"""# Flux tilt: homogeneous Doob law or boundary state?

## Verdict

**The homogeneous Doob interpretation fails; the fixed-horizon boundary
interpretation passes exactly.**  The measured flux tilt is

```text
b = {np.round(base, 12).tolist()},
b(0)/b(+-1) = {base[0] / base[1]:.6f}.
```

It is strictly positive and nonconstant.  For the irreducible `Z3` heat
semigroup, Perron--Frobenius makes the constant vector the unique strictly
positive eigenfunction.  Directly,

```text
best Lb=lambda b residual          = {eigen_residual:.6f}
relative eigen residual            = {relative_eigen_residual:.6f}
homogeneous Chapman-Kolmogorov max  = {homogeneous_semigroup_residual:.6f}.
```

Therefore `b` is not a harmonic function of the bare heat generator and does
not define a time-homogeneous Doob transform.

## What does work: a terminal bridge

For any fixed horizon `T`, define

```text
h_s = Q_(T-s)b,
K_(s,t)(x,y) = Q_(t-s)(x,y) h_t(y)/h_s(x).
```

This is an exact time-inhomogeneous Markov bridge.  It composes at arbitrary
intermediate cuts and its endpoint from flat flux is precisely

```text
r_T(phi) = q_T(phi)b(phi)/sum_psi q_T(psi)b(psi).
```

Across four horizons:

| bridge audit | worst residual |
|---|---:|
| Chapman--Kolmogorov composition | `{maximum_bridge_composition_residual:.3e}` |
| row stochasticity | `{maximum_bridge_stochastic_residual:.3e}` |
| endpoint tilted law | `{maximum_bridge_endpoint_residual:.3e}` |
| reflection covariance | `{maximum_bridge_reflection_residual:.3e}` |

The same early `0.1` step depends on the terminal horizon:

| horizon | probability remain flat | TV from bare heat step |
|---:|---:|---:|
{local_table}

The diameter between those early-step laws is `{horizon_dependence_diameter:.6f}`.
That is future-boundary dependence, not a stationary local law.

## It is not merely an initial distribution

Starting the heat process in normalized `b` gives convolution `b* q_t`.
Endpoint conditioning gives the pointwise product `b q_t / Z_t`.  Their TV
separation ranges from `{minimum_initial_state_separation:.6f}` to
`{maximum_initial_state_separation:.6f}`.  Thus the correct reading is a
terminal likelihood/postselection, not an ordinary primordial probability
distribution.

## Microscopic ablation

The aggregate tilt should not be overinterpreted.  It combines two pieces of
the old complete-history weight:

| retained factor | flat/each-curved flux weight | TV from Haar |
|---|---:|---:|
{ablation_table}

The charge factor is the already-classified terminal coboundary.  But the
charge-only marginal is exactly Haar; its correlation with the edge factor
amplifies the edge-only flat/curved ratio from
`{ablation['edge_only']['flat_to_each_curved_ratio']:.6f}` to
`{ablation['full_factorized']['flat_to_each_curved_ratio']:.6f}`.  Removing the
known charge coboundary changes the flux law by TV
`{charge_amplification['full_vs_edge_only_flux_TV']:.6f}`.  Thus most of the
apparent flat preference is boundary-potential amplification, while a smaller
edge-only bias remains.

## Unexpected exact identity after the Doob gauge

The remaining edge-only bias is not an arbitrary competitor.  The normalized
one-edge squared amplitude is itself a `Z3` heat kernel with Fourier retention
`{one_edge_retention:.6f}` and effective area `{one_edge_area:.6f}`.  The
alternating sum of four independent edge marks therefore has area

```text
t_edge,diamond = 4 t_edge = {diamond_edge_area:.6f}.
```

Its measured flux marginal agrees with the fourfold convolution and with
`q_(t_edge,diamond)` to residual `{edge_heat_residual:.3e}`.

This explains why adding another heat factor by **pointwise multiplication**
caused trouble.  Two independent heat increments compose by convolution:

```text
q_(t_edge) * q_t = q_(t_edge+t),
```

verified here to `{convolution_integration_residual:.3e}`.  The pointwise
product used in the recent face insertion differs from that convolution by as
much as TV `{pointwise_vs_convolution_TV:.6f}`.

This is an exact marginal identity, not yet a microscopic equivalence.  The
edge law is factorized over links; the restored face term was proven
non-coboundary at fixed boundary data.  Treating the extra heat factor as an
independent additive increment would require a new retained variable or layer.
Nevertheless, we were combining the two heat-shaped objects with the wrong
composition law if we intended them to represent successive diffusion.

Consequently the exact bridge representation of the **full marginal** does not
make the entire old event kernel boundary data.  It separates the architecture:

```text
charge potential                      terminal/boundary coboundary
independent-edge flux marginal        existing heat-semigroup member
genuine fixed-boundary face action    additional interaction, not yet integrated
```

## Price of a homogeneous repair

One can always add a diagonal Feynman--Kac potential

```text
V(phi)=-(Lb)(phi)/b(phi)
```

so that `(L+V)b=0`.  Here its spread is
`{np.ptp(repair_potential):.6f}` and the harmonic residual is
`{repair_harmonic_residual:.3e}`.  Its Doob transform is a valid Markov
generator, but its unit-time endpoint differs from the conditioned family by
TV `{transformed_endpoint_difference:.6f}`.  This is a genuinely new
flatness-dependent bulk law, not a reinterpretation of the existing one.

## Consequence for the programme

The earlier intuition was close, but the ablation changes the next move:

- the factorized flux family has an exact boundary-state/bridge presentation;
- the large nonstationarity is produced by the charge coboundary amplifying the
  edge law under marginalization;
- after the correct Doob gauge, the edge-only flux marginal is already exactly
  on the curvature heat semigroup.

The next gate should therefore return to fixed charge fibres and ask whether
the edge-derived heat marginal and the genuine non-coboundary face action can
be related by a lawful coarse-graining map.  If they can, the old edge fugacity
may be the microscopic diffusion whose coarse face description is the heat
action.  If they cannot, they are distinct couplings and one must be selected
or assigned to different scales.  No programme adoption is made here.

## Premortem scope

This theorem concerns the scalar cycle marginal only.  Aggregation discards
the fixed-charge fibre information, so it cannot by itself reclassify the full
decorated event kernel.  The ablation prevents that overclaim.

Reproduce with:

```text
python working/support_flux_tilt_doob_boundary_classification_gate.py
```
"""
    REPORT_PATH.write_text(report, encoding="utf-8")

    print("=== flux-tilt Doob/boundary classification ===")
    print(json.dumps(decision, indent=2))
    if decision["time_homogeneous_bare_heat_Doob_transform_exists"]:
        raise AssertionError("nonconstant flux tilt unexpectedly harmonic")
    if not decision["fixed_horizon_boundary_bridge_exists"]:
        raise AssertionError("fixed-horizon bridge identity failed")
    if factorization_residual > TOL:
        raise AssertionError("history-weight ablation failed")
    print("FLUX-TILT DOOB/BOUNDARY CLASSIFICATION COMPLETE")


if __name__ == "__main__":
    main()
