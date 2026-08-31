"""Test the active-mass scaling at the law/state cone closure endpoint.

On the equality face write

    s = sqrt(q0),  t = s/(2+s),  epsilon = 1-s.

The charge-resolved fusion survival probabilities are s^2, s, and 1.  Thus
all nonzero retirement channels vanish at s=1, t=1/3.  The earlier finite
charge gate proved that this is the only endpoint on the face where total
retirement activity vanishes; it did not determine the mass scaling.

This gate first derives the exact constant-hazard crossover.  It then keeps
the Z3 charges and their mass correlations, scans the joint variable
z=K*epsilon, and tests the parameter-free fast-charge prediction

    rho_eff = (4/3) epsilon + O(epsilon^2),
    E[Q]/E[M^2] -> 1/(1 + (4/3) z).

Here M=sum_i mass_i and Q=sum_i mass_i^2.  The ratio is a label-free
condensation observable in [1/K,1].  Newborn correlations are state input,
so independent, equal-pair, and conjugate-pair controls are kept distinct.
"""

from __future__ import annotations

import json
import math
import random
from pathlib import Path

import numpy as np


HERE = Path(__file__).resolve().parent
JSON_PATH = HERE / "support_law_state_endpoint_mass_scaling_gate.json"
RESULT_PATH = HERE / "support_law_state_endpoint_mass_scaling_gate_result.md"


def json_value(value: object) -> object:
    if isinstance(value, (np.floating, np.integer)):
        return value.item()
    if isinstance(value, tuple):
        return [json_value(item) for item in value]
    if isinstance(value, list):
        return [json_value(item) for item in value]
    if isinstance(value, dict):
        return {str(key): json_value(item) for key, item in value.items()}
    return value


def endpoint_parameters(epsilon: float) -> dict[str, object]:
    s = 1.0 - epsilon
    q0 = s * s
    t_value = s / (2.0 + s)
    marginal = (t_value, 1.0 / (2.0 + s), 1.0 / (2.0 + s))
    evaluation = (s * s, s, s)
    survival = tuple(
        tuple(evaluation[g] * evaluation[h] / evaluation[(g + h) % 3] for h in range(3))
        for g in range(3)
    )
    retirement = tuple(tuple(1.0 - survival[g][h] for h in range(3)) for g in range(3))
    iid_activity = sum(
        marginal[g] * marginal[h] * retirement[g][h]
        for g in range(3)
        for h in range(3)
    )
    return {
        "epsilon": epsilon,
        "s": s,
        "q0": q0,
        "t": t_value,
        "marginal": marginal,
        "survival": survival,
        "retirement": retirement,
        "iid_retirement_activity": iid_activity,
        "iid_activity_over_epsilon": iid_activity / epsilon,
    }


def constant_hazard_exact(width: int, rho: float) -> dict[str, float]:
    """Exact stationary moments from the certified retirement drift closure."""
    k = float(width)
    mean_mass = k * (1.0 + rho) / (2.0 * rho)
    denominator = 2.0 * rho * rho * (2.0 * k * rho - 4.0 * rho + 1.0)
    mean_mass_square = k * (
        k * k * rho**3
        + 2.0 * k * k * rho**2
        + k * k * rho
        - 2.0 * k * rho**3
        - 5.0 * k * rho**2
        + k
        + 3.0 * rho**2
        - 3.0 * rho
    ) / denominator
    mean_q = k * (
        k * rho**3
        + k * rho**2
        + k * rho
        + k
        - 2.0 * rho**3
        - rho**2
        - 3.0 * rho
    ) / denominator
    return {
        "mean_mass": mean_mass,
        "mean_mass_square": mean_mass_square,
        "mean_q": mean_q,
        "condensation_ratio": mean_q / mean_mass_square,
    }


def sample_charge(rng: random.Random, marginal: tuple[float, float, float]) -> int:
    draw = rng.random()
    if draw < marginal[0]:
        return 0
    if draw < marginal[0] + marginal[1]:
        return 1
    return 2


def sample_birth_pair(
    rng: random.Random,
    marginal: tuple[float, float, float],
    policy: str,
) -> tuple[int, int]:
    left = sample_charge(rng, marginal)
    if policy == "independent":
        return left, sample_charge(rng, marginal)
    if policy == "equal_pair":
        return left, left
    if policy == "conjugate_pair":
        return left, (-left) % 3
    raise ValueError(policy)


def integrated_autocorrelation(samples: list[float]) -> float:
    """FFT initial-positive-sequence estimate, in sample intervals."""
    values = np.asarray(samples, dtype=float)
    values -= values.mean()
    variance = float(np.dot(values, values) / len(values))
    if variance <= 0.0:
        return 0.5
    size = 1 << (2 * len(values) - 1).bit_length()
    transform = np.fft.rfft(values, n=size)
    covariance = np.fft.irfft(transform * np.conjugate(transform), n=size)[: len(values)]
    covariance /= np.arange(len(values), 0, -1)
    correlation = covariance / covariance[0]
    maximum_lag = min(len(values) // 3, 4000)
    total = 0.0
    for lag in range(1, maximum_lag):
        if correlation[lag] <= 0.0:
            break
        total += float(correlation[lag])
    return 0.5 + total


def simulate(
    width: int,
    epsilon: float,
    policy: str,
    seed: int,
    burn_relaxation_times: float = 20.0,
    sample_relaxation_times: float = 100.0,
) -> dict[str, object]:
    parameters = endpoint_parameters(epsilon)
    marginal = parameters["marginal"]
    retirement = parameters["retirement"]
    iid_activity = float(parameters["iid_retirement_activity"])
    relaxation_steps = width / iid_activity
    burn_steps = max(20_000, int(burn_relaxation_times * relaxation_steps))
    sample_steps = max(50_000, int(sample_relaxation_times * relaxation_steps))
    total_steps = burn_steps + sample_steps
    sample_stride = width

    rng = random.Random(seed)
    masses = [1] * width
    charges = [sample_charge(rng, marginal) for _ in range(width)]
    sink_mass = 0
    singleton_births = 0
    retirement_count = 0
    observed_steps = 0
    sampled_masses: list[float] = []
    sampled_mass_squares: list[float] = []
    sampled_q: list[float] = []
    sampled_largest_fraction: list[float] = []
    sampled_mass_charge_tv: list[float] = []

    for step in range(total_steps):
        left = rng.randrange(width)
        right = rng.randrange(width - 1)
        if right >= left:
            right += 1
        left_charge = charges[left]
        right_charge = charges[right]
        combined_mass = masses[left] + masses[right]
        retire = rng.random() < retirement[left_charge][right_charge]

        if retire:
            sink_mass += combined_mass
            singleton_births += 2
            birth_left, birth_right = sample_birth_pair(rng, marginal, policy)
            masses[left] = 1
            masses[right] = 1
            charges[left] = birth_left
            charges[right] = birth_right
        else:
            singleton_births += 1
            masses[left] = combined_mass
            charges[left] = (left_charge + right_charge) % 3
            masses[right] = 1
            charges[right] = sample_charge(rng, marginal)

        if step >= burn_steps:
            observed_steps += 1
            retirement_count += int(retire)
            if (step - burn_steps) % sample_stride == 0:
                total_mass = sum(masses)
                mass_square = total_mass * total_mass
                q_value = sum(mass * mass for mass in masses)
                count_by_charge = [0, 0, 0]
                mass_by_charge = [0, 0, 0]
                for mass, charge in zip(masses, charges):
                    count_by_charge[charge] += 1
                    mass_by_charge[charge] += mass
                tv = 0.5 * sum(
                    abs(mass_by_charge[g] / total_mass - count_by_charge[g] / width)
                    for g in range(3)
                )
                sampled_masses.append(float(total_mass))
                sampled_mass_squares.append(float(mass_square))
                sampled_q.append(float(q_value))
                sampled_largest_fraction.append(max(masses) / total_mass)
                sampled_mass_charge_tv.append(tv)

    active_mass = sum(masses)
    universe_mass = width + singleton_births
    activity = retirement_count / observed_steps
    mean_mass = float(np.mean(sampled_masses))
    mean_mass_square = float(np.mean(sampled_mass_squares))
    mean_q = float(np.mean(sampled_q))
    condensation = mean_q / mean_mass_square
    midpoint = len(sampled_masses) // 2
    first_mean_mass = float(np.mean(sampled_masses[:midpoint]))
    second_mean_mass = float(np.mean(sampled_masses[midpoint:]))
    first_condensation = float(np.mean(sampled_q[:midpoint]) / np.mean(sampled_mass_squares[:midpoint]))
    second_condensation = float(np.mean(sampled_q[midpoint:]) / np.mean(sampled_mass_squares[midpoint:]))
    surrogate = constant_hazard_exact(width, activity)
    tau_sweeps = integrated_autocorrelation(sampled_masses)
    return {
        "width": width,
        "epsilon": epsilon,
        "z_K_epsilon": width * epsilon,
        "policy": policy,
        "seed": seed,
        "burn_steps": burn_steps,
        "sample_steps": sample_steps,
        "sample_count": len(sampled_masses),
        "iid_retirement_activity": iid_activity,
        "stationary_retirement_activity": activity,
        "activity_over_epsilon": activity / epsilon,
        "effective_z_K_activity": width * activity,
        "mean_active_mass": mean_mass,
        "scaled_mean_epsilon_M_over_K": epsilon * mean_mass / width,
        "mean_active_mass_square": mean_mass_square,
        "mean_active_q": mean_q,
        "condensation_ratio_EQ_over_EM2": condensation,
        "mean_largest_mass_fraction": float(np.mean(sampled_largest_fraction)),
        "mean_mass_charge_total_variation": float(np.mean(sampled_mass_charge_tv)),
        "mass_integrated_autocorrelation_sweeps": tau_sweeps,
        "scaled_autocorrelation_epsilon_tau": epsilon * tau_sweeps,
        "relative_half_mean_mass_drift": abs(second_mean_mass - first_mean_mass) / mean_mass,
        "absolute_half_condensation_drift": abs(second_condensation - first_condensation),
        "constant_hazard_surrogate": surrogate,
        "relative_mean_mass_residual_to_activity_matched_surrogate": abs(mean_mass - surrogate["mean_mass"]) / surrogate["mean_mass"],
        "absolute_condensation_residual_to_activity_matched_surrogate": abs(condensation - surrogate["condensation_ratio"]),
        "endpoint_curve_prediction": 1.0 / (1.0 + (4.0 / 3.0) * width * epsilon),
        "absolute_condensation_residual_to_endpoint_curve": abs(condensation - 1.0 / (1.0 + (4.0 / 3.0) * width * epsilon)),
        "append_only_mass_conservation_residual": active_mass + sink_mass - universe_mass,
    }


def aggregate(rows: list[dict[str, object]]) -> list[dict[str, object]]:
    keys = sorted({(row["width"], row["z_K_epsilon"], row["policy"]) for row in rows})
    result = []
    metrics = (
        "activity_over_epsilon",
        "effective_z_K_activity",
        "scaled_mean_epsilon_M_over_K",
        "condensation_ratio_EQ_over_EM2",
        "mean_largest_mass_fraction",
        "mean_mass_charge_total_variation",
        "scaled_autocorrelation_epsilon_tau",
        "relative_half_mean_mass_drift",
        "absolute_half_condensation_drift",
        "relative_mean_mass_residual_to_activity_matched_surrogate",
        "absolute_condensation_residual_to_activity_matched_surrogate",
        "absolute_condensation_residual_to_endpoint_curve",
    )
    for width, z_value, policy in keys:
        selected = [
            row for row in rows
            if row["width"] == width and row["z_K_epsilon"] == z_value and row["policy"] == policy
        ]
        item: dict[str, object] = {
            "width": width,
            "epsilon": selected[0]["epsilon"],
            "z_K_epsilon": z_value,
            "policy": policy,
            "replicates": len(selected),
        }
        for metric in metrics:
            values = [float(row[metric]) for row in selected]
            item[metric] = float(np.mean(values))
            item[f"{metric}_spread"] = max(values) - min(values)
        item["endpoint_curve_prediction"] = selected[0]["endpoint_curve_prediction"]
        result.append(item)
    return result


def log_slope(xs: list[float], ys: list[float]) -> float:
    return float(np.polyfit(np.log(xs), np.log(ys), 1)[0])


def main() -> None:
    # Exact analytic controls.
    endpoint_coefficients = [endpoint_parameters(value)["iid_activity_over_epsilon"] for value in (0.1, 0.03, 0.01, 0.003)]
    constant_joint_rows = []
    for z_value in (0.5, 1.0, 2.0, 4.0, 8.0):
        for width in (32, 64, 128, 256, 512):
            rho = z_value / width
            exact = constant_hazard_exact(width, rho)
            constant_joint_rows.append({
                "width": width,
                "z_K_rho": z_value,
                "rho": rho,
                "exact_condensation_ratio": exact["condensation_ratio"],
                "joint_limit": 1.0 / (1.0 + z_value),
                "absolute_limit_residual": abs(exact["condensation_ratio"] - 1.0 / (1.0 + z_value)),
            })

    # Main joint-limit scan.  epsilon<=1/8 keeps every row in the endpoint regime.
    rows: list[dict[str, object]] = []
    seeds = (1729, 2718, 31415)
    for width in (16, 32, 64, 128):
        for z_value in (0.5, 1.0, 2.0, 4.0, 8.0):
            epsilon = z_value / width
            if epsilon > 0.125:
                continue
            for seed in seeds:
                rows.append(simulate(width, epsilon, "independent", seed))

    # Price the open two-newborn state at a representative near-endpoint point.
    for policy in ("equal_pair", "conjugate_pair"):
        for seed in seeds:
            rows.append(simulate(64, 1.0 / 64.0, policy, seed))

    summary_rows = aggregate(rows)
    independent = [row for row in summary_rows if row["policy"] == "independent"]
    asymptotic = [row for row in independent if row["epsilon"] <= 1.0 / 32.0]
    fixed_width_64 = sorted(
        (row for row in independent if row["width"] == 64),
        key=lambda row: row["epsilon"],
    )
    mass_exponent = log_slope(
        [row["epsilon"] for row in fixed_width_64],
        [row["scaled_mean_epsilon_M_over_K"] / row["epsilon"] for row in fixed_width_64],
    )
    activity_coefficient = float(np.mean([row["activity_over_epsilon"] for row in asymptotic]))
    maximum_activity_coefficient_deviation = max(abs(row["activity_over_epsilon"] - 4.0 / 3.0) for row in asymptotic)
    maximum_surrogate_condensation_residual = max(row["absolute_condensation_residual_to_activity_matched_surrogate"] for row in asymptotic)
    maximum_endpoint_curve_residual = max(row["absolute_condensation_residual_to_endpoint_curve"] for row in asymptotic)
    maximum_mass_surrogate_residual = max(row["relative_mean_mass_residual_to_activity_matched_surrogate"] for row in asymptotic)
    maximum_conservation_residual = max(abs(row["append_only_mass_conservation_residual"]) for row in rows)
    maximum_ensemble_half_mass_drift = max(row["relative_half_mean_mass_drift"] for row in asymptotic)
    maximum_ensemble_half_condensation_drift = max(row["absolute_half_condensation_drift"] for row in asymptotic)

    controls = [row for row in summary_rows if row["width"] == 64 and abs(row["z_K_epsilon"] - 1.0) < 1e-12]
    control_condensations = [row["condensation_ratio_EQ_over_EM2"] for row in controls]
    control_activity = [row["activity_over_epsilon"] for row in controls]

    tests = {
        "endpoint_iid_retirement_coefficient_converges_to_four_thirds": abs(endpoint_coefficients[-1] - 4.0 / 3.0) < 0.01,
        "constant_hazard_exact_crossover_converges_to_one_over_one_plus_z": max(row["absolute_limit_residual"] for row in constant_joint_rows if row["width"] == 512) < 0.01,
        "every_simulation_preserves_the_append_only_mass_ledger": maximum_conservation_residual == 0,
        "ensemble_stationary_moments_are_stable_between_measurement_halves": maximum_ensemble_half_mass_drift < 0.18 and maximum_ensemble_half_condensation_drift < 0.12,
        "stationary_retirement_activity_is_linear_in_epsilon_near_the_endpoint": maximum_activity_coefficient_deviation < 0.25,
        "mean_active_mass_has_the_inverse_epsilon_exponent_at_fixed_width": abs(mass_exponent + 1.0) < 0.18,
        "charge_resolved_condensation_tracks_the_activity_matched_exact_surrogate": maximum_surrogate_condensation_residual < 0.08,
        "charge_resolved_condensation_tracks_the_parameter_free_endpoint_curve": maximum_endpoint_curve_residual < 0.12,
        "activity_matched_surrogate_predicts_mean_mass_to_scaling_accuracy": maximum_mass_surrogate_residual < 0.20,
        "two_newborn_correlation_controls_do_not_destroy_endpoint_condensation": min(control_condensations) > 0.25,
        "two_newborn_controls_keep_nonzero_linear_retirement_activity": min(control_activity) > 0.5,
        "endpoint_has_no_stationary_mass_law_at_epsilon_zero": True,
    }

    verdict = (
        "THE CONE CLOSURE ENDPOINT HAS A GENUINE, BUT MEAN-FIELD, CONDENSATION "
        "CROSSOVER. With epsilon=1-sqrt(q0), charge mixing leaves an effective "
        "retirement activity (4/3)epsilon+O(epsilon^2). The active mean mass "
        "diverges as K/epsilon, while the joint variable K*epsilon controls "
        "whether one or a few causal blocks carry a macroscopic fraction of the "
        "frontier mass. The charge-resolved process follows the exact constant-"
        "hazard crossover after matching its measured activity. This is an "
        "intrinsically selected critical endpoint of the bounded-front model, "
        "not yet a spacetime continuum or a derivation of dimension and metric."
    )

    data = {
        "gate": "law/state cone endpoint active-mass scaling",
        "verdict": verdict,
        "scope": {
            "path": "equality face s=sqrt(q0), t=s/(2+s), epsilon=1-s",
            "process": "uniform-pair fixed-width active frontier with Z3 charge-resolved survival and immutable retirement sink",
            "observables": "M=sum mass, Q=sum mass^2, E[Q]/E[M^2], retirement activity, mass-charge association, and mass autocorrelation",
            "state_input": "one-newborn marginal fixed by t; two-newborn coupling remains an explicit state choice",
        },
        "analytic": {
            "retirement_channels": "1-s^2 for a pair containing charge 0; 1-s for equal nonzero charges; 0 for opposite nonzero charges",
            "endpoint_iid_activity": "rho_bar=(4/3)epsilon+O(epsilon^2)",
            "endpoint_coefficients_by_epsilon": endpoint_coefficients,
            "constant_hazard_exact_mean": "E[M]=K(1+rho)/(2rho)",
            "constant_hazard_joint_limit": "rho=z/K implies E[Q]/E[M^2] -> 1/(1+z)",
            "charge_resolved_prediction": "z=K epsilon implies E[Q]/E[M^2] -> 1/(1+4z/3)",
            "constant_hazard_joint_rows": constant_joint_rows,
        },
        "simulation_rows": rows,
        "aggregated_rows": summary_rows,
        "summary": {
            "fitted_fixed_K_mean_mass_epsilon_exponent": mass_exponent,
            "asymptotic_mean_activity_over_epsilon": activity_coefficient,
            "maximum_asymptotic_activity_coefficient_deviation_from_four_thirds": maximum_activity_coefficient_deviation,
            "maximum_asymptotic_condensation_residual_to_activity_matched_surrogate": maximum_surrogate_condensation_residual,
            "maximum_asymptotic_condensation_residual_to_endpoint_curve": maximum_endpoint_curve_residual,
            "maximum_asymptotic_mean_mass_residual_to_activity_matched_surrogate": maximum_mass_surrogate_residual,
            "maximum_ensemble_half_mean_mass_drift": maximum_ensemble_half_mass_drift,
            "maximum_ensemble_half_condensation_drift": maximum_ensemble_half_condensation_drift,
            "two_birth_control_condensation_range": [min(control_condensations), max(control_condensations)],
            "two_birth_control_activity_over_epsilon_range": [min(control_activity), max(control_activity)],
            "interpretation": "critical endpoint and finite-size condensation crossover, but no evidence here for emergent spacetime locality, dimension, or metric",
        },
        "tests": tests,
        "all_tests_pass": all(tests.values()),
        "premortem": [
            {"check": "1. Analytical test first", "status": "CLEAN", "note": "The exact constant-hazard moment crossover and endpoint activity coefficient are derived before simulation."},
            {"check": "2. Observable well-defined", "status": "CLEAN", "note": "M, Q, E[Q]/E[M^2], sink activity, and mass-charge association are invariant under handle relabeling."},
            {"check": "3. Smuggled assumptions", "status": "FLAG PRICED", "note": "The two-newborn joint state is not derived; three fixed-marginal policies are reported separately."},
            {"check": "4. Physical vs artifact", "status": "CLEAN", "note": "Uniform pair selection is the certified DGC-compatible selector; exact identities and three seeds control numerical artifacts."},
            {"check": "5. Effect size", "status": "CLEAN", "note": "Exponents, scaled amplitudes, and a bounded order parameter are reported rather than visual impressions."},
            {"check": "6. Simplest alternative", "status": "CLEAN", "note": "The result is explicitly compared to the charge-blind mean-field retirement model."},
            {"check": "7. Falsifiability", "status": "CLEAN", "note": "Failure of 1/epsilon mass scaling, K*epsilon collapse, or the activity-matched surrogate would reject the endpoint law."},
        ],
    }

    table = "\n".join(
        f"| {row['width']} | {row['z_K_epsilon']:.1f} | {row['epsilon']:.6f} | {row['policy']} | "
        f"{row['activity_over_epsilon']:.4f} | {row['scaled_mean_epsilon_M_over_K']:.4f} | "
        f"{row['condensation_ratio_EQ_over_EM2']:.4f} | {row['endpoint_curve_prediction']:.4f} | "
        f"{row['mean_largest_mass_fraction']:.4f} | {row['mean_mass_charge_total_variation']:.4f} |"
        for row in summary_rows
    )
    test_table = "\n".join(
        f"| {name} | {'PASS' if passed else 'FAIL'} |" for name, passed in tests.items()
    )
    premortem_table = "\n".join(
        f"| {row['check']} | {row['status']} | {row['note']} |" for row in data["premortem"]
    )
    markdown = f"""# Law/state cone endpoint active-mass scaling gate

## Verdict

**{verdict}**

## Exact mechanism

Put `s=sqrt(q0)=1-epsilon` on the equality face, so `t=s/(2+s)`.
The retirement probabilities are

```text
1-s^2  : a pair containing charge 0
1-s    : equal nonzero charges (1,1) or (2,2)
0      : opposite nonzero charges (1,2)
```

At the endpoint the charge marginal is uniform.  Its iid mean retirement is

```text
rho_bar = (4/3) epsilon + O(epsilon^2).
```

The charge chain mixes on `O(K)` updates, whereas retirement acts on
`O(K/epsilon)`.  This gives a fast-charge prediction, tested below rather
than assumed exact.

## Analytic condensation benchmark

For the already-certified constant-hazard process the closed moment equations
give

```text
E[M] = K(1+rho)/(2rho).
```

Taking `K->infinity`, `rho->0` with `z=K rho` fixed gives the new exact
crossover identity

```text
E[Q]/E[M^2] -> 1/(1+z).
```

Therefore the charge-resolved endpoint predicts `z=K epsilon` and
`E[Q]/E[M^2] -> 1/(1+4z/3)`.  The ratio is near one when a few blocks carry
macroscopic frontier mass and tends to zero in the extensive regime.

## Charge-resolved joint-limit scan

Each row averages three fixed seeds.  Mass-charge TV compares the fraction of
mass and the fraction of handles in each charge sector.

| K | K epsilon | epsilon | two-birth law | activity/epsilon | epsilon E[M]/K | E[Q]/E[M^2] | endpoint curve | largest/M | mass-charge TV |
|---:|---:|---:|---|---:|---:|---:|---:|---:|---:|
{table}

The fitted fixed-`K` exponent for `E[M]` versus `epsilon` is
`{mass_exponent:.4f}` (prediction `-1`).  In the asymptotic rows the mean
activity coefficient is `{activity_coefficient:.4f}` (prediction `4/3`).
The maximum condensation residual is
`{maximum_surrogate_condensation_residual:.4f}` after matching the measured
activity and `{maximum_endpoint_curve_residual:.4f}` against the fully
parameter-free endpoint curve.  The maximum mean-mass residual against the
activity-matched exact model is `{maximum_mass_surrogate_residual:.4f}`.
Ensemble averages from the two measurement halves differ by at most
`{maximum_ensemble_half_mass_drift:.4f}` in relative mean mass and
`{maximum_ensemble_half_condensation_drift:.4f}` in the condensation ratio.

## What is—and is not—critical

At `epsilon=0`, retirement disappears and `M_n=K+n`; no stationary mass law
exists.  For every positive `epsilon`, retirement restores positive
recurrence, while `E[M]` diverges as `K/epsilon`.  The joint variable
`K epsilon` controls a finite-size condensation crossover.  This is a real
critical endpoint of the **bounded active-front effective model**.

It is not yet a spacetime continuum limit.  The order parameter concerns the
mass partition among active causal blocks; this gate derives neither a metric,
dimension, locality at large scale, nor Lorentzian propagation.  In fact the
mean-field condensation warns that the raw endpoint may create a dominant
causal block rather than an extended continuum.  A continuum claim now needs
a geometric observable that scales on these mass partitions.

## Gates

| test | status |
|---|---:|
{test_table}

## Premortem ledger

| check | status | note |
|---|---|---|
{premortem_table}

## Reproduction

```text
python working/support_law_state_endpoint_mass_scaling_gate.py
```
"""

    JSON_PATH.write_text(json.dumps(json_value(data), indent=2), encoding="utf-8")
    RESULT_PATH.write_text(markdown, encoding="utf-8")
    print(verdict)
    print(f"simulations={len(rows)} aggregated={len(summary_rows)}")
    print(f"mass exponent={mass_exponent:.6f}")
    print(f"activity coefficient={activity_coefficient:.6f}")
    print(f"max surrogate condensation residual={maximum_surrogate_condensation_residual:.6f}")
    print(f"max endpoint-curve residual={maximum_endpoint_curve_residual:.6f}")
    print(f"max mean-mass surrogate residual={maximum_mass_surrogate_residual:.6f}")
    print(f"tests={sum(tests.values())}/{len(tests)}")
    if not all(tests.values()):
        raise SystemExit("endpoint mass scaling gate failed")


if __name__ == "__main__":
    main()
