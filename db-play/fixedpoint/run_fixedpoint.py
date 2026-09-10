"""Thinning fixed-point calibration.

For each law: R fine causets at N_FINE, each thinned once to N_COARSE; R native causets at
N_COARSE. Compare thin(fine) with native on non-pairwise observables. The noise floor is
native-vs-native on split replicates.

    python fixedpoint/run_fixedpoint.py
"""
import json
import os
import sys
import time
import zlib

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.dirname(HERE))

import laws  # noqa: E402
from observables import distance, mean_obs, observe  # noqa: E402

N_FINE, N_COARSE, R = 1600, 400, 10
SEED = 20260903
RES = os.path.join(HERE, "results")


def law_table():
    """name -> (generator(n, rng), expectation)."""
    out = {}
    out["sprinkle2d"] = (lambda n, rng: laws.sprinkle(n, 2, rng), "fixed point by identity (noise floor)")
    out["sprinkle3d"] = (lambda n, rng: laws.sprinkle(n, 3, rng), "fixed point by identity (noise floor)")
    out["tp_fixed_p0.05"] = (lambda n, rng: laws.tp(n, 0.05, rng), "drifts (analytic bound on ordering fraction)")
    tuned = {}
    for d in (2, 4):
        target = laws.flat_ordering_fraction(d)
        for n in (N_FINE, N_COARSE):
            t0 = time.time()
            p = laws.tune(lambda n_, x, rng: laws.tp(n_, x, rng), n, target, 1e-4, 0.5, SEED + d * 11 + n, log=True)
            tuned[(d, n)] = p
            print(f"  tuned TP d={d} n={n}: p={p:.5f} ({time.time() - t0:.0f}s)")
        out[f"tp_tuned_d{d}"] = ((lambda d_: lambda n, rng: laws.tp(n, tuned[(d_, n)], rng))(d),
                                 "ordering fraction matched by construction; drift shows elsewhere")
    u2, u3 = 0.4, 0.03
    target = laws.flat_ordering_fraction(4)
    for n in (N_FINE, N_COARSE):
        t0 = time.time()
        s = laws.tune(lambda n_, x, rng: laws.csg(n_, x, u2, u3, rng), n, target, 1e-4, 1.0, SEED + 5 + n, log=True)
        tuned[("csg", n)] = s
        print(f"  tuned CSG(u2={u2},u3={u3}) n={n}: s={s:.5f} ({time.time() - t0:.0f}s)")
    out["csg_u2_0.4_d4"] = (lambda n, rng: laws.csg(n, tuned[("csg", n)], u2, u3, rng),
                            "Bell-causal deformation; ordering fraction matched")
    return out, {f"{k[0]}_{k[1]}": v for k, v in tuned.items()}


def main():
    os.makedirs(RES, exist_ok=True)
    print("tuning laws")
    table, tuned = law_table()
    results = {"N_FINE": N_FINE, "N_COARSE": N_COARSE, "R": R, "tuned": tuned, "laws": {}}
    for name, (gen, expect) in table.items():
        t0 = time.time()
        thinned, native = [], []
        for r in range(R):
            rng = np.random.default_rng(SEED + 1000 * r + zlib.crc32(name.encode()) % 997)
            fine = gen(N_FINE, rng)
            thinned.append(observe(laws.to_causet(laws.random_thin(fine, N_COARSE, rng))))
            native.append(observe(laws.to_causet(gen(N_COARSE, rng))))
        th, na = mean_obs(thinned), mean_obs(native)
        half = R // 2
        floor = distance(mean_obs(native[:half]), mean_obs(native[half:]))
        floor_t = distance(mean_obs(thinned[:half]), mean_obs(thinned[half:]))
        dist = distance(th, na)
        results["laws"][name] = {"expect": expect, "thinned": th, "native": na, "distance": dist,
                                "floor_native": floor, "floor_thinned": floor_t}
        print(f"{name} ({time.time() - t0:.0f}s): {expect}")
        for k in ("size_hist_tv", "abundance_tv", "flow_pop_tv", "flow_mean_abs", "height_diff", "ordering_diff"):
            print(f"   {k:14s} thin-vs-native={dist[k]:+.4f}   floor={floor[k]:+.4f}")
        print("   flow thinned:", " ".join(f"{b}:{v:.2f}" for b, v in th["flow"].items()))
        print("   flow native: ", " ".join(f"{b}:{v:.2f}" for b, v in na["flow"].items()))
    with open(os.path.join(RES, "fixedpoint.json"), "w") as f:
        json.dump(results, f, indent=1)
    write_report(results)


def write_report(results):
    L = ["# Thinning fixed-point calibration", "",
         f"Fine N={results['N_FINE']}, thinned to N={results['N_COARSE']}, R={results['R']} replicates per condition. "
         "Each law is compared against itself run natively at the coarse size. "
         "Floor = the same distance between two halves of the native replicates.", "",
         "Tuned parameters: " + ", ".join(f"{k}={v:.5f}" for k, v in results["tuned"].items()), "",
         "| law | expectation | size-hist TV (floor) | abundance TV (floor) | flow-pop TV (floor) | flow mean abs diff (floor) | height/N diff (floor) | ordering diff (floor) |",
         "|---|---|---|---|---|---|---|---|"]
    for name, r in results["laws"].items():
        d, f = r["distance"], r["floor_native"]
        cells = [f"{d[k]:+.4f} ({f[k]:+.4f})" for k in
                 ("size_hist_tv", "abundance_tv", "flow_pop_tv", "flow_mean_abs", "height_diff", "ordering_diff")]
        L.append(f"| {name} | {r['expect']} | " + " | ".join(cells) + " |")
    L += ["", "## Dimension flow (d_MM by interval size), thinned vs native", ""]
    for name, r in results["laws"].items():
        L += [f"### {name}", "", "| bucket | thinned d_MM (sd) | native d_MM (sd) | thinned pop | native pop |", "|---|---|---|---|---|"]
        for b in r["native"]["flow"]:
            t, n = r["thinned"], r["native"]
            L.append(f"| {b} | {t['flow'].get(b, float('nan')):.2f} ({t['flow_sd'].get(b, 0):.2f}) | "
                     f"{n['flow'][b]:.2f} ({n['flow_sd'][b]:.2f}) | {t['flow_pop'].get(b, 0):.3f} | {n['flow_pop'][b]:.3f} |")
        L.append("")
    with open(os.path.join(RES, "REPORT.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(L))
    print("wrote", os.path.join(RES, "REPORT.md"))


if __name__ == "__main__":
    main()
