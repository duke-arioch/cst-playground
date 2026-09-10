"""Non-pairwise order observables for the fixed-point comparison.

Random thinning preserves every pairwise statistic in expectation, so the ordering
fraction and the global Myrheim-Meyer value cannot detect drift. These can:
  interval-size histogram over related pairs (interior element count, log bins)
  abundance profile N_0..N_3 normalized by relations
  height / N
  dimension flow (d_MM by interval-size bucket) together with bucket populations
"""
import math

import numpy as np

from measures_causet import dimension_flow, height, related_pairs

SIZE_BINS = [(0, 1), (1, 2), (2, 4), (4, 8), (8, 16), (16, 32), (32, 64), (64, 128), (128, 10 ** 9)]


def size_key(k):
    for lo, hi in SIZE_BINS:
        if lo <= k < hi:
            return f"{lo}-{hi - 1}" if hi < 10 ** 8 else f"{lo}+"
    return "?"


def observe(c):
    pairs, sizes = related_pairs(c)
    R = len(pairs)
    interior = sizes - 2
    hist = {}
    for lo, hi in SIZE_BINS:
        key = f"{lo}-{hi - 1}" if hi < 10 ** 8 else f"{lo}+"
        hist[key] = float(np.sum((interior >= lo) & (interior < hi)) / R) if R else 0.0
    Nk = [int(np.sum(interior == k)) for k in range(4)]
    flow = dimension_flow(c, pairs, sizes)
    return {"n": c.n, "relations": R, "ordering_fraction": R / (c.n * (c.n - 1) / 2),
            "height_over_n": height(c) / c.n, "size_hist": hist,
            "abundance": [x / R if R else 0.0 for x in Nk],
            "flow": {b["size"]: b["d_mm"] for b in flow["dimension_flow"]},
            "flow_pop": {b["size"]: b["count"] / R if R else 0.0 for b in flow["dimension_flow"]}}


def mean_obs(obs_list):
    """Average a list of observe() outputs; flow values averaged over the runs that have the bucket."""
    out = {"n": obs_list[0]["n"], "runs": len(obs_list)}
    for key in ("ordering_fraction", "height_over_n"):
        out[key] = float(np.mean([o[key] for o in obs_list]))
        out[key + "_sd"] = float(np.std([o[key] for o in obs_list]))
    out["size_hist"] = {k: float(np.mean([o["size_hist"][k] for o in obs_list])) for k in obs_list[0]["size_hist"]}
    out["abundance"] = [float(np.mean([o["abundance"][i] for o in obs_list])) for i in range(4)]
    buckets = sorted({b for o in obs_list for b in o["flow"]}, key=lambda s: int(s.split("-")[0]))
    out["flow"] = {b: float(np.mean([o["flow"][b] for o in obs_list if b in o["flow"]])) for b in buckets}
    out["flow_sd"] = {b: float(np.std([o["flow"][b] for o in obs_list if b in o["flow"]])) for b in buckets}
    out["flow_pop"] = {b: float(np.mean([o["flow_pop"].get(b, 0.0) for o in obs_list])) for b in buckets}
    return out


def tv(p, q):
    keys = set(p) | set(q)
    return 0.5 * sum(abs(p.get(k, 0.0) - q.get(k, 0.0)) for k in keys)


def distance(a, b):
    """Distances between two mean_obs() summaries."""
    common = [k for k in a["flow"] if k in b["flow"]]
    return {"size_hist_tv": tv(a["size_hist"], b["size_hist"]),
            "abundance_tv": 0.5 * sum(abs(x - y) for x, y in zip(a["abundance"], b["abundance"])),
            "flow_pop_tv": tv(a["flow_pop"], b["flow_pop"]),
            "flow_mean_abs": float(np.mean([abs(a["flow"][k] - b["flow"][k]) for k in common])) if common else math.nan,
            "height_diff": a["height_over_n"] - b["height_over_n"],
            "ordering_diff": a["ordering_fraction"] - b["ordering_fraction"]}
