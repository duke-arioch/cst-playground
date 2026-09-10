"""Analyze one SQLite database: build its geometries and measure them.

    python analyze.py data/shop.db [--tau 0.0] [--hops 3] [--no-orc] [--json out.json]
"""
import argparse
import json
import os

import numpy as np

from geometries import influence_causet, reference_graph, static_skeleton, value_cloud
from measures_causet import causet_measures
from measures_cloud import cloud_measures
from measures_graph import graph_measures
from schema import build_row_graph, describe, load_db


def graph_verdict(m):
    if m.get("giant", 0) < 8:
        return "too small or disconnected to measure"
    bits = []
    if m.get("d_growth") is not None and m.get("growth_radii", 0) >= 4:
        bits.append(f"d_growth={m['d_growth']:.2f} (iqr {m['d_growth_iqr']:.2f}, {m['growth_radii']} radii)")
    else:
        bits.append(f"no growth regime (diameter {m.get('diameter')}, small-world)")
    if m.get("d_spectral") is not None and m.get("spectral_plateau_decades", 0) >= 0.7:
        bits.append(f"d_spectral={m['d_spectral']:.2f} (plateau {m['spectral_plateau_decades']:.1f} decades)")
    else:
        bits.append(f"no spectral plateau (peak {m.get('d_spectral_peak', 0):.1f}, expander-like)")
    if m.get("orc_mean") is not None:
        bits.append(f"Ollivier-Ricci={m['orc_mean']:+.2f}")
    best = None
    for scale, prof in m.get("link_profile", {}).items():
        for cls, frac in prof.items():
            if cls in ("S0", "S1", "S2") and frac >= 0.5 and (best is None or frac > best[2]):
                best = (scale, cls, frac)
    if best:
        dim = {"S0": 1, "S1": 2, "S2": 3}[best[1]]
        bits.append(f"vertex links {best[2]:.0%} {best[1]} at scale {best[0]} -> locally a {dim}-manifold")
    else:
        bits.append("vertex links do not look like spheres -> not locally manifold")
    return "; ".join(bits)


def causet_verdict(m):
    if m.get("d_mm") is None:
        return "no relations"
    bits = [f"d_MM={m['d_mm']:.2f} (iqr {m['d_mm_iqr']:.2f})"]
    ests = [m["d_mm"]]
    for key, label in (("d_midpoint", "d_midpoint"), ("d_chain", "d_chain")):
        if m.get(key) is not None:
            bits.append(f"{label}={m[key]:.2f}")
            ests.append(m[key])
        else:
            bits.append(f"{label}=n/a")
    bits.append(f"height={m['height']}, links/relations={m['link_fraction']:.3f}")
    flow = m.get("dimension_flow", [])
    flow_txt = " ".join(f"{b['size']}:{b['d_mm']:.2f}" for b in flow)
    plateau = m.get("d_mm_plateau")
    spread = max(ests) - min(ests)
    if plateau is None:
        top = flow[-1]["d_mm"] if flow else m["d_mm"]
        bits.append(f"d_MM by interval size [{flow_txt}] never plateaus (still {top:.2f} at the largest, "
                    f"height {m['height']}) -> too shallow or too random to have a dimension")
    elif spread < 0.6:
        bits.append(f"d_MM plateaus at {plateau:.2f} [{flow_txt}] and midpoint/chain agree -> "
                    f"consistent with a {plateau:.1f}-dim manifold-like order")
    else:
        bits.append(f"d_MM plateaus at {plateau:.2f} [{flow_txt}] but chain scaling disagrees -> "
                    f"ordered with a stable dimension, not Minkowski-like")
    return "; ".join(bits)


def analyze(path, tau=0.0, max_hops=3, with_orc=True, clouds=True):
    tables = load_db(path)
    rg = build_row_graph(tables)
    res = {"db": os.path.basename(path), "schema": describe(tables), "tau": tau, "max_hops": max_hops,
           "nodes": rg.n, "edges": rg.n_edges(), "collapsed_junctions": rg.collapsed,
           "events": int((~rg.static).sum())}
    ref = reference_graph(rg)
    res["reference_graph"] = graph_measures(ref, with_orc=with_orc)
    res["reference_graph"]["verdict"] = graph_verdict(res["reference_graph"])
    sk = static_skeleton(rg)
    if sk.n_edges() > 0:
        res["static_skeleton"] = graph_measures(sk, with_orc=with_orc)
        res["static_skeleton"]["verdict"] = graph_verdict(res["static_skeleton"])
    c = influence_causet(rg, tau=tau, max_hops=max_hops)
    if c.n >= 4 and c.relations() > 0:
        res["influence_causet"] = causet_measures(c)
        res["influence_causet"]["verdict"] = causet_verdict(res["influence_causet"])
        res["hasse_graph"] = graph_measures(c.hasse_graph(), with_orc=False)
        res["hasse_graph"]["verdict"] = graph_verdict(res["hasse_graph"])
    if clouds:
        res["clouds"] = {}
        for name in tables:
            cl = value_cloud(tables, name)
            if cl is not None and cl.X.shape[0] >= 50:
                res["clouds"][name] = cloud_measures(cl)
    return res


def strip_curves(res):
    def walk(x):
        if isinstance(x, dict):
            return {k: walk(v) for k, v in x.items() if not k.endswith("_curve")}
        return x
    return walk(res)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("db")
    ap.add_argument("--tau", type=float, default=0.0)
    ap.add_argument("--hops", type=int, default=3)
    ap.add_argument("--no-orc", action="store_true")
    ap.add_argument("--json")
    a = ap.parse_args()
    res = analyze(a.db, a.tau, a.hops, not a.no_orc)
    if a.json:
        with open(a.json, "w") as f:
            json.dump(res, f, indent=1)
    print(res["schema"])
    for key in ("reference_graph", "static_skeleton", "influence_causet", "hasse_graph"):
        if key in res:
            print(f"{key}: {res[key]['verdict']}")
    for name, m in res.get("clouds", {}).items():
        print(f"cloud {name}: d_corr={m['d_correlation']}, d_pca={m['d_local_pca']}, d_growth(knn)={m.get('d_growth')}")
