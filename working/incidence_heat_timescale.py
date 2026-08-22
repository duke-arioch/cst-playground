"""How nonstationary must free incidence heat be to match exact coherence?"""

import json
from pathlib import Path

import numpy as np

import factorized_d4_carrier as d4
import incidence_flow_heat_kernel as heat
import joint_geometry_charge_cp as joint
import local_kernel_group_scan as growth


def same_fraction(states, plan, tau, ap, ag):
    kernel, _ = heat.stage_kernel(states, plan, 1.0, 0.0, tau, ap, ag)
    return d4.coherence_profile(
        kernel, states)["same_geometry_offdiagonal_fraction"]


def solve_time(states, plan, target, ap, ag):
    low, high = 0.0, 1.0
    while same_fraction(states, plan, high, ap, ag) < target and high < 256:
        high *= 2
    if same_fraction(states, plan, high, ap, ag) < target:
        return None
    for _ in range(60):
        middle = 0.5 * (low + high)
        if same_fraction(states, plan, middle, ap, ag) < target:
            low = middle
        else:
            high = middle
    return 0.5 * (low + high)


def audit(label, states, transfers, plans, ap, ag):
    exact = {n: d4.coherence_profile(
        transfers[n].conj().T @ transfers[n], states[n])[
            "same_geometry_offdiagonal_fraction"]
             for n in (2, 3)}
    times = {n: solve_time(states[n], plans[n], exact[n], ap, ag)
             for n in (2, 3)}
    ratio = times[3] / times[2]
    return dict(
        label=label, past_rate=ap, grandparent_rate=ag,
        exact_same_geometry=exact, fitted_heat_times=times,
        required_time_ratio_stage3_to_stage2=ratio,
        stage3_fraction_at_stationary_time=same_fraction(
            states[3], plans[3], times[2], ap, ag),
        stage3_fraction_at_linear_accumulated_time=same_fraction(
            states[3], plans[3], 2 * times[2], ap, ag))


def main():
    root = Path(__file__).parent
    result = json.loads((root / "incidence_flow_heat_kernel.json").read_text(
        encoding="utf-8"))
    states, transfers, _ = growth.build_growth(joint.GROUP, 4)
    plans = {n: heat.prepare_stage(states[n]) for n in (2, 3)}
    fitted = result["accumulated_incidence_flow"]
    rows = [audit("uniform rates", states, transfers, plans, 0.0, 0.0),
            audit("optimized accumulated-flow rates", states, transfers, plans,
                  fitted["past_rate"], fitted["grandparent_rate"])]
    for row in rows:
        print("%s: t2 %.5f, t3 %.5f, ratio %.2f; linear stage3 %.4f" %
              (row["label"], row["fitted_heat_times"][2],
               row["fitted_heat_times"][3],
               row["required_time_ratio_stage3_to_stage2"],
               row["stage3_fraction_at_linear_accumulated_time"]))
    output = dict(
        experiment="free-incidence heat coherence timescale",
        interpretation=(
            "Times are independently chosen so the pure within-geometry heat "
            "kernel matches the exact same-geometry coherence at each stage. "
            "A stationary semigroup predicts ratio 1; one heat step per growth "
            "step predicts ratio 2."),
        variants=rows)
    path = root / "incidence_heat_timescale.json"
    path.write_text(json.dumps(output, indent=2), encoding="utf-8")
    print("saved", path)


if __name__ == "__main__":
    main()
