"""Sanity checks on planted geometries. Run: python selfcheck.py"""
import numpy as np
from scipy.spatial import Delaunay

from geometries import Graph
from make_dbs import causal_matrix, sprinkle_diamond
from measures_causet import myrheim_meyer, ordering_fraction_flat
from measures_graph import growth_dimension, ollivier_ricci, spectral_dimension
from topology import betti, vertex_link_profile


def check(name, cond, detail=""):
    print(f"[{'ok' if cond else 'FAIL'}] {name} {detail}")
    return cond


def grid_graph(w, h):
    idx = lambda i, j: i * w + j
    edges = []
    for i in range(h):
        for j in range(w):
            if j + 1 < w:
                edges.append((idx(i, j), idx(i, j + 1)))
            if i + 1 < h:
                edges.append((idx(i, j), idx(i + 1, j)))
    return Graph.from_edges(w * h, edges)


def delaunay_graph(n, rng):
    P = rng.uniform(0, 1, (n, 2))
    tri = Delaunay(P)
    edges = set()
    for s in tri.simplices:
        for a in range(3):
            for b in range(a + 1, 3):
                edges.add(tuple(sorted((int(s[a]), int(s[b])))))
    return Graph.from_edges(n, list(edges))


def main():
    ok = True
    rng = np.random.default_rng(0)
    for d in (2, 3, 4):
        pts = sprinkle_diamond(1500, d, rng)
        f = causal_matrix(pts).sum() / (1500 * 1499 / 2)
        ok &= check(f"ordering fraction formula d={d}", abs(f - ordering_fraction_flat(d)) < 0.02,
                    f"mc={f:.4f} formula={ordering_fraction_flat(d):.4f} -> d_MM={myrheim_meyer(f):.2f}")

    g = grid_graph(30, 30)
    gd = growth_dimension(g)["d_growth"]
    ok &= check("30x30 grid growth dimension ~2 (finite-size bias)", abs(gd - 2) < 0.45, f"{gd:.2f}")
    sd = spectral_dimension(g)["d_spectral"]
    ok &= check("30x30 grid spectral dimension ~2", abs(sd - 2) < 0.4, f"{sd:.2f}")
    orc = ollivier_ricci(g)["orc_mean"]
    ok &= check("grid Ollivier-Ricci ~0", abs(orc) < 0.15, f"{orc:.3f}")

    cyc = Graph.from_edges(6, [(i, (i + 1) % 6) for i in range(6)])
    ok &= check("cycle betti = (1,1,0)", betti(cyc.adj) == [1, 1, 0], str(betti(cyc.adj)))
    octa = Graph.from_edges(6, [(a, b) for a in range(6) for b in range(a + 1, 6) if {a, b} not in ({0, 1}, {2, 3}, {4, 5})])
    ok &= check("octahedron betti = (1,0,1)", betti(octa.adj) == [1, 0, 1], str(betti(octa.adj)))

    dg = delaunay_graph(400, rng)
    prof = vertex_link_profile(dg)
    ok &= check("Delaunay mesh vertex links mostly S1", prof.get("S1", 0) > 0.8, str(prof))
    gd = growth_dimension(dg)["d_growth"]
    ok &= check("Delaunay mesh growth dimension ~2", abs(gd - 2) < 0.35, f"{gd:.2f}")

    tree_edges = [(i, (i - 1) // 3) for i in range(1, 400)]
    tree = Graph.from_edges(400, tree_edges)
    orc = ollivier_ricci(tree)["orc_mean"]
    ok &= check("3-ary tree Ollivier-Ricci negative", orc < -0.2, f"{orc:.3f}")

    print("ALL OK" if ok else "SOME CHECKS FAILED")


if __name__ == "__main__":
    main()
