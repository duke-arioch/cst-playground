"""Why does the sensor-mesh causet read d~2 when 2+1 was planted?

Compare, on the same readings:
  recorded  : the influence causet (a signal needs an actual reading at every hop)
  ideal cone: f > e iff t_f - t_e >= tau * hops(sensor_e, sensor_f)  (continuum light cone
              sampled at the sensor sites; no intermediate reading needed)
  sprinkle  : a Poisson sprinkling of the same number of points into the same
              slab [0,1]^2 x [0,T] with light speed = mesh spacing / tau

    python experiments/sensor_cone.py
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import make_dbs
from geometries import causet_from_pasts, influence_causet, static_skeleton
from measures_causet import causet_measures
from schema import build_row_graph, load_db


def report(tag, c):
    m = causet_measures(c)
    flow = " ".join(f"{b['size']}:{b['d_mm']:.2f}" for b in m["dimension_flow"])
    print(f"{tag:10s} N={c.n} R={m['relations']} f={m['ordering_fraction']:.3f} d_glob={m['d_mm_global']:.2f} "
          f"d_mm={m['d_mm']:.2f} d_mid={m['d_midpoint']:.2f} d_chain={m['d_chain'] or float('nan'):.2f} "
          f"h={m['height']} imed={m['interval_size_median']:.0f}  flow [{flow}]")
    m["tag"] = tag
    return m


def main(sensors=200, per=8, tau=0.05):
    make_dbs.make_sensor_mesh(sensors, per, tau, seed=1)
    tables = load_db(os.path.join(make_dbs.DATA, "sensor_mesh.db"))
    rg = build_row_graph(tables)

    rec = influence_causet(rg, tau=tau)
    out = [report("recorded", rec)]

    sk = static_skeleton(rg)
    hops = sk.distances()
    static_ids = [i for i in range(rg.n) if rg.static[i]]
    sensor_pos = {v: k for k, v in enumerate(static_ids)}
    ev = [i for i in range(rg.n) if not rg.static[i]]
    ev.sort(key=lambda i: rg.node_ts[i])
    ts = rg.node_ts[ev]
    site = np.array([sensor_pos[next(iter(rg.adj[v]))] for v in ev])
    past = [0] * len(ev)
    for f in range(len(ev)):
        acc = 0
        for e in range(f):
            if ts[f] - ts[e] >= tau * hops[site[e], site[f]] and ts[f] > ts[e]:
                acc |= 1 << e
        past[f] = acc
    ideal = causet_from_pasts(past, ts, [f"ev{i}" for i in range(len(ev))])
    out.append(report("ideal", ideal))
    recovered = sum((rec.past[i] & ideal.past[i]).bit_count() for i in range(rec.n)) / max(ideal.relations(), 1)
    print(f"recorded relations / ideal relations = {rec.relations() / ideal.relations():.3f}; "
          f"recorded subset of ideal: {recovered:.3f}")
    out[0]["fraction_of_ideal"] = rec.relations() / ideal.relations()

    rng = np.random.default_rng(5)
    T = ts.max()
    P = rg.tables["sensors"].rows
    spacing = np.median([hops[i, j] for i in range(sk.n) for j in sk.adj[i] if i < j])
    xy = np.array([[r[2], r[3]] for r in P])
    nn = np.sort(np.sqrt(((xy[:, None] - xy[None]) ** 2).sum(-1)), 1)[:, 1].mean()
    speed = nn / (tau * spacing)
    n = len(ev)
    pts = np.column_stack([np.sort(rng.uniform(0, T, n)), rng.uniform(0, 1, (n, 2))])
    past = [0] * n
    for f in range(n):
        dt = pts[f, 0] - pts[:f, 0]
        dx = np.sqrt(((pts[:f, 1:] - pts[f, 1:]) ** 2).sum(1))
        rel = np.where(dx <= speed * dt)[0]
        acc = 0
        for e in rel:
            acc |= 1 << int(e)
        past[f] = acc
    spr = causet_from_pasts(past, pts[:, 0], [f"s{i}" for i in range(n)])
    print(f"sprinkle: light speed {speed:.2f} (mesh spacing {nn:.3f} per tau {tau}), slab T={T:.2f}")
    out.append(report("sprinkle", spr))
    make_dbs.make_sensor_mesh()
    return {"sensors": sensors, "readings_per_sensor": per, "tau": tau, "light_speed": speed, "T": float(T),
            "causets": out}


if __name__ == "__main__":
    main()
