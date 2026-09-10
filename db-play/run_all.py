"""Generate the databases, analyze each, sweep the signal latency tau, write results/.

    python run_all.py
"""
import json
import os
import sys
import time

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

import make_dbs
from analyze import analyze, strip_curves
from geometries import influence_causet
from measures_causet import causet_measures
from schema import build_row_graph, load_db

HERE = os.path.dirname(os.path.abspath(__file__))
RES = os.path.join(HERE, "results")

EXPECTED = {
    "sensor_mesh": "sensors: 2-manifold with boundary; readings causet: 2+1 = 3",
    "sprinkle2d": "causet: 2 (Minkowski diamond)",
    "sprinkle3d": "causet: 3 (Minkowski diamond)",
    "shop": "unknown (no planted geometry)",
    "commits": "unknown; 8 braided branches suggest 1 < d < 2 at small scale",
    "random_refs": "no manifold; expander-like, dimension diverges",
}

TAU_SWEEP = {"sensor_mesh": [0.0, 0.02, 0.05, 0.1, 0.2, 0.4], "shop": [0.0, 1, 3, 10, 30, 60]}


def fmt(x, nd=2):
    if x is None:
        return "-"
    if isinstance(x, float):
        return f"{x:.{nd}f}"
    return str(x)


def dominant_link(m):
    """Best sphere class across scales if any reaches half the vertices, else the overall dominant class."""
    best, sphere = ("-", 0, "-"), ("-", 0, "-")
    for scale, prof in m.get("link_profile", {}).items():
        for cls, frac in prof.items():
            if frac > best[1]:
                best = (cls, frac, scale)
            if cls in ("S0", "S1", "S2") and frac > sphere[1]:
                sphere = (cls, frac, scale)
    pick = sphere if sphere[1] >= 0.5 else best
    return f"{pick[0]} {pick[1]:.0%} @{pick[2]}" if pick[1] else "-"


def main():
    os.makedirs(RES, exist_ok=True)
    print("generating databases")
    make_dbs.make_sprinkle("sprinkle2d", 700, 2, 10)
    make_dbs.make_sprinkle("sprinkle3d", 700, 3, 11)
    make_dbs.make_sensor_mesh()
    make_dbs.make_shop()
    make_dbs.make_commits()
    make_dbs.make_random_refs()

    default_tau = {"sensor_mesh": 0.05}
    results = {}
    for name in EXPECTED:
        t0 = time.time()
        path = os.path.join(make_dbs.DATA, name + ".db")
        res = analyze(path, tau=default_tau.get(name, 0.0))
        results[name] = res
        with open(os.path.join(RES, name + ".json"), "w") as f:
            json.dump(strip_curves(res), f, indent=1)
        print(f"{name}: {time.time() - t0:.1f}s")
        for key in ("reference_graph", "static_skeleton", "influence_causet", "hasse_graph"):
            if key in res:
                print(f"   {key}: {res[key]['verdict']}")

    print("tau sweep")
    sweep = {}
    for name, taus in TAU_SWEEP.items():
        tables = load_db(os.path.join(make_dbs.DATA, name + ".db"))
        rg = build_row_graph(tables)
        rows = []
        for tau in taus:
            c = influence_causet(rg, tau=tau)
            m = causet_measures(c) if c.relations() else {"n": c.n}
            rows.append({"tau": tau, "relations": m.get("relations", 0), "d_mm": m.get("d_mm"),
                         "d_midpoint": m.get("d_midpoint"), "height": m.get("height"),
                         "ordering_fraction": m.get("ordering_fraction")})
            print(f"   {name} tau={tau}: d_mm={fmt(m.get('d_mm'))} d_mid={fmt(m.get('d_midpoint'))} "
                  f"height={m.get('height')} f={fmt(m.get('ordering_fraction'), 3)}")
        sweep[name] = rows
    with open(os.path.join(RES, "tau_sweep.json"), "w") as f:
        json.dump(sweep, f, indent=1)

    print("sensor cone experiment")
    sys.path.insert(0, os.path.join(HERE, "experiments"))
    import sensor_cone
    cone = sensor_cone.main()
    with open(os.path.join(RES, "sensor_cone.json"), "w") as f:
        json.dump(strip_curves(cone), f, indent=1)

    plots(results, sweep)
    write_report(results, sweep, cone)


def plots(results, sweep):
    fig, axes = plt.subplots(1, 2, figsize=(11, 4))
    for name, res in results.items():
        for key, ls in (("reference_graph", "-"), ("hasse_graph", "--")):
            m = res.get(key, {})
            gc = m.get("growth_curve")
            if gc:
                axes[0].loglog(gc["r"], gc["V"], ls, label=f"{name}/{key.split('_')[0]}")
            sc = m.get("spectral_curve")
            if sc:
                axes[1].semilogx(sc["t"], sc["d_s"], ls, label=f"{name}/{key.split('_')[0]}")
    axes[0].set(xlabel="graph radius r", ylabel="mean ball volume V(r)", title="growth (slope = dimension)")
    axes[1].set(xlabel="diffusion time t", ylabel="spectral dimension d_s(t)", title="spectral dimension", ylim=(0, 8))
    axes[0].legend(fontsize=6)
    fig.tight_layout()
    fig.savefig(os.path.join(RES, "graph_dimensions.png"), dpi=130)

    fig, axes = plt.subplots(1, len(sweep), figsize=(5.5 * len(sweep), 4))
    for ax, (name, rows) in zip(np.atleast_1d(axes), sweep.items()):
        xs = [r["tau"] for r in rows]
        nan = lambda v: float("nan") if v is None else v
        ax.plot(range(len(xs)), [nan(r["d_mm"]) for r in rows], "o-", label="d_MM")
        ax.plot(range(len(xs)), [nan(r["d_midpoint"]) for r in rows], "s--", label="d_midpoint")
        ax2 = ax.twinx()
        ax2.plot(range(len(xs)), [r["height"] for r in rows], "k:", label="height")
        ax2.set_ylabel("causet height (dotted)")
        ax.set_xticks(range(len(xs)))
        ax.set_xticklabels([str(x) for x in xs])
        ax.set(xlabel="tau", ylabel="dimension", title=f"{name}: dimension vs signal latency")
        ax.legend(fontsize=7, loc="upper left")
    fig.tight_layout()
    fig.savefig(os.path.join(RES, "tau_sweep.png"), dpi=130)


def flow_txt(m):
    return " ".join(f"{b['size']}:{b['d_mm']:.2f}" for b in m.get("dimension_flow", [])) or "-"


def write_report(results, sweep, cone):
    L = ["# db-play results", "",
         "Every database was loaded from its SQLite file with no knowledge of how it was generated.",
         "Junction tables collapse into edges. Timestamped rows become events of the influence causet.", "",
         "## Graph geometries", "",
         "d_growth is biased low by 0.2-0.4 at these sizes (selfcheck.py). d_spectral is the post-peak plateau; "
         "'-' means no plateau held for 0.7 decades, the expander signature. Vertex link S1 means locally a 2-manifold.", "",
         "| db | graph | nodes | edges | diameter | d_growth (iqr, radii) | d_spectral (decades) | Ollivier-Ricci | dominant vertex link | expected |",
         "|---|---|---|---|---|---|---|---|---|---|"]
    for name, res in results.items():
        for key in ("reference_graph", "static_skeleton", "hasse_graph"):
            m = res.get(key)
            if not m:
                continue
            spec = f"{fmt(m['d_spectral'])} ({m['spectral_plateau_decades']:.1f})" \
                if m.get("d_spectral") is not None and m.get("spectral_plateau_decades", 0) >= 0.7 else "-"
            L.append(f"| {name} | {key} | {m['giant']}/{m['n']} | {m['edges']} | {m.get('diameter', '-')} | "
                     f"{fmt(m.get('d_growth'))} ({fmt(m.get('d_growth_iqr'))}, {m.get('growth_radii', 0)}) | {spec} | "
                     f"{fmt(m.get('orc_mean'))} | {dominant_link(m)} | {EXPECTED[name]} |")
    L += ["", "## Influence causets", "",
          "d_MM is the Myrheim-Meyer estimate over sampled intervals (>= 16 elements), d_midpoint the midpoint-scaling "
          "estimate, d_chain from longest-chain scaling h ~ N^(1/d). The flow column is d_MM by interval size; "
          "a plateau is the manifold signal, and small intervals always read low.", "",
          "| db | events | relations | ordering fraction | d_MM (iqr) | d_midpoint | d_chain | plateau | flow by interval size | height | links/relations | N_0..N_3 | S_BD2/N | S_BD4/N |",
          "|---|---|---|---|---|---|---|---|---|---|---|---|---|---|"]
    for name, res in results.items():
        m = res.get("influence_causet")
        if not m:
            L.append(f"| {name} | {res['events']} | 0 | - | - | - | - | - | - | - | - | - | - | - |")
            continue
        L.append(f"| {name} | {m['n']} | {m['relations']} | {fmt(m['ordering_fraction'], 3)} | "
                 f"{fmt(m.get('d_mm'))} ({fmt(m.get('d_mm_iqr'))}) | {fmt(m.get('d_midpoint'))} | {fmt(m.get('d_chain'))} | "
                 f"{fmt(m.get('d_mm_plateau'))} | {flow_txt(m)} | {m['height']} | "
                 f"{fmt(m['link_fraction'], 3)} | {m['N_k']} | {fmt(m['S_BD_2d_per_N'])} | {fmt(m['S_BD_4d_per_N'])} |")
    L += ["", "## Sensor mesh: recorded chain vs ideal light cone vs sprinkling", "",
          f"Same mesh ({cone['sensors']} sensors, {cone['readings_per_sensor']} readings each, tau={cone['tau']}, "
          f"light speed {cone['light_speed']:.2f}, slab height T={cone['T']:.2f}). "
          "The recorded causet only relates two readings when a chain of *actual* readings carries the signal; "
          "the ideal cone relates them whenever the signal *could* have arrived.", "",
          "| causet | relations | ordering fraction | d_MM | d_midpoint | d_chain | plateau | flow | height |",
          "|---|---|---|---|---|---|---|---|---|"]
    for m in cone["causets"]:
        L.append(f"| {m['tag']} | {m['relations']} | {fmt(m['ordering_fraction'], 3)} | {fmt(m['d_mm'])} | "
                 f"{fmt(m['d_midpoint'])} | {fmt(m['d_chain'])} | {fmt(m.get('d_mm_plateau'))} | {flow_txt(m)} | {m['height']} |")
    L.append(f"\nThe recorded causet keeps {cone['causets'][0]['fraction_of_ideal']:.0%} of the ideal relations.")
    L += ["", "## Value clouds (rows of one table as points)", "",
          "| db | table | rows | columns | d_correlation | d_local_pca | d_growth (kNN graph) | d_spectral (kNN graph) |",
          "|---|---|---|---|---|---|---|---|"]
    for name, res in results.items():
        for tname, m in res.get("clouds", {}).items():
            L.append(f"| {name} | {tname} | {m['n']} | {', '.join(m['columns'])} | {fmt(m['d_correlation'])} | "
                     f"{fmt(m['d_local_pca'])} | {fmt(m.get('d_growth'))} | {fmt(m.get('d_spectral'))} |")
    L += ["", "## Signal latency sweep", "",
          "The influence causet needs a hop to take at least tau. Larger tau thins the order.", ""]
    for name, rows in sweep.items():
        L += [f"### {name}", "", "| tau | relations | ordering fraction | d_MM | d_midpoint | height |", "|---|---|---|---|---|---|"]
        for r in rows:
            L.append(f"| {r['tau']} | {r['relations']} | {fmt(r['ordering_fraction'], 3)} | {fmt(r['d_mm'])} | {fmt(r['d_midpoint'])} | {r['height']} |")
        L.append("")
    L += ["## Verdicts", ""]
    for name, res in results.items():
        L.append(f"### {name}")
        L.append("")
        L.append("```")
        L.append(res["schema"])
        L.append("```")
        for key in ("reference_graph", "static_skeleton", "influence_causet", "hasse_graph"):
            if key in res:
                L.append(f"- **{key}**: {res[key]['verdict']}")
        L.append("")
    L += ["![graph dimensions](graph_dimensions.png)", "", "![tau sweep](tau_sweep.png)", ""]
    with open(os.path.join(RES, "REPORT.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(L))
    print("wrote", os.path.join(RES, "REPORT.md"))


if __name__ == "__main__":
    main()
