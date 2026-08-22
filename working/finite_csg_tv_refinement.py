"""Direct-TV refinement of the finite exact positive-CSG histogram fit."""

from __future__ import annotations

import importlib.util
import json
from pathlib import Path

import numpy as np
from scipy.optimize import minimize


HERE = Path(__file__).resolve().parent
STARTS = 8
SEED = 161803398


def load(name, filename):
    spec = importlib.util.spec_from_file_location(name, HERE / filename)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def main():
    finite = load("finite_region", "finite_csg_interval_region.py")
    joint = load("joint_hist", "finite_csg_joint_histogram.py")
    previous = json.loads(
        (HERE / "finite_csg_joint_histogram.json").read_text(encoding="utf-8")
    )
    states, relations, links, events = finite.build_natural_growth(joint.N)
    moment_map = finite.ExactMomentMap(relations, links, events)
    histogram_map = joint.HistogramMap(finite, moment_map, relations, links)

    target = np.zeros(joint.BIN_COUNT, dtype=float)
    for row in previous["Minkowski_target"]["support"]:
        target[row["relations"] * (joint.PAIR_COUNT + 1) + row["links"]] = row["probability"]
    omitted_mass = 1.0 - float(np.sum(target))
    target /= np.sum(target)

    hellinger_x = np.asarray(
        previous["best_positive_CSG"]["log_couplings"], dtype=float
    )
    tp_x = np.asarray(previous["TP_control"]["log_couplings"], dtype=float)
    rng = np.random.default_rng(SEED)

    def smooth_tv(x):
        histogram, _ = histogram_map.evaluate_x(x)
        difference = histogram - target
        return float(0.5 * np.sum(np.sqrt(difference * difference + 1e-12)))

    starts = [hellinger_x, tp_x]
    while len(starts) < STARTS:
        starts.append(np.clip(
            hellinger_x + rng.normal(0, 2.0, joint.N - 1), -18, 12
        ))
    fits = []
    for index, start in enumerate(starts):
        fit = minimize(
            smooth_tv, start, method="L-BFGS-B",
            bounds=[(-18, 12)] * (joint.N - 1),
            options={"maxiter": 1200, "ftol": 1e-14, "maxls": 40},
        )
        fits.append(fit)
        print(f"TV fit {index+1}/{STARTS}: {fit.fun:.6f}", flush=True)
    best = min(fits, key=lambda fit: fit.fun)
    histogram, moments = histogram_map.evaluate_x(best.x)
    exact_tv = joint.total_variation(histogram, target)
    hellinger = joint.hellinger_squared(histogram, target)
    noise = previous["Minkowski_target"]["split_sample_TV"]
    result = {
        "experiment": "direct-TV refinement of finite positive-CSG fit",
        "target_omitted_rare_bin_mass": omitted_mass,
        "starts": STARTS,
        "successful_fits": sum(bool(fit.success) for fit in fits),
        "best": {
            "success": bool(best.success),
            "message": str(best.message),
            "log_couplings": best.x.tolist(),
            "couplings_t0_to_t6": np.concatenate(([1.0], np.exp(best.x))).tolist(),
            "exact_TV_to_renormalized_target": exact_tv,
            "Hellinger_squared_to_renormalized_target": hellinger,
            "moments": moments,
        },
        "comparison": {
            "prior_Hellinger_fit_TV": previous["best_positive_CSG"]["total_variation"],
            "Minkowski_split_sample_TV": noise,
            "direct_TV_fit_exceeds_noise": exact_tv > noise,
            "ratio_to_noise": exact_tv / noise,
            "global_optimum_proved": False,
        },
    }
    if moment_map.last_normalization_residual > 2e-10:
        raise AssertionError("exact CSG normalization failed")
    (HERE / "finite_csg_tv_refinement.json").write_text(
        json.dumps(result, indent=2), encoding="utf-8"
    )
    print("=== direct TV refinement ===")
    print("omitted target mass:", omitted_mass)
    print("prior TV:", result["comparison"]["prior_Hellinger_fit_TV"])
    print("refined TV:", exact_tv)
    print("noise / ratio:", noise, result["comparison"]["ratio_to_noise"])
    print("FINITE CSG TV REFINEMENT COMPLETE")


if __name__ == "__main__":
    main()
