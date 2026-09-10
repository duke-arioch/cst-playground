"""Dimension and manifold-likeness measures on an undirected graph."""
import numpy as np
from scipy.linalg import eigh
from scipy.optimize import linear_sum_assignment, linprog

from geometries import Graph
from topology import vertex_link_profile


def growth_dimension(graph: Graph, D=None, max_nodes=1500, seed=0):
    """Ball-volume scaling V(r) ~ r^d, fitted per node over the radii where
    V(r) <= n/4. Biased low by 0.2-0.4 on samples under ~1000 nodes (see selfcheck.py).
    Returns median, IQR, and the mean V(r) curve."""
    n = graph.n
    if n < 8:
        return {"d_growth": None}
    if D is None:
        D = graph.distances()
    rng = np.random.default_rng(seed)
    src = np.arange(n) if n <= max_nodes else rng.choice(n, max_nodes, replace=False)
    Dm = D[src]
    rmax_all = int(np.max(Dm[np.isfinite(Dm)]))
    rs = np.arange(1, max(rmax_all, 1) + 1)
    V = np.stack([(Dm <= r).sum(1) for r in rs], 1).astype(float)
    ds, npts = [], []
    for row in V:
        ok = np.where(row <= n / 4)[0]
        if len(ok) < 3:
            continue
        top = ok[-1] + 1
        x, y = np.log(rs[:top]), np.log(row[:top])
        if len(x) < 2 or y[-1] == y[0]:
            continue
        ds.append(np.polyfit(x, y, 1)[0])
        npts.append(top)
    if not ds:
        return {"d_growth": None, "growth_radii": 0}
    ds = np.array(ds)
    q1, q3 = np.percentile(ds, [25, 75])
    return {"d_growth": float(np.median(ds)), "d_growth_iqr": float(q3 - q1),
            "growth_radii": int(np.median(npts)),
            "growth_curve": {"r": rs.tolist(), "V": V.mean(0).tolist()}}


def spectral_dimension(graph: Graph, max_n=2500):
    """Heat-kernel return probability P(t) = mean exp(-lambda t) on the normalized
    Laplacian; d_s(t) = -2 dlnP/dlnt. The curve rises to a lattice-scale peak, then on a
    manifold-like graph sits on a plateau before finite size kills it. We report the
    flattest post-peak window and how many decades of t it holds; expanders have none."""
    n = graph.n
    if n < 8:
        return {"d_spectral": None}
    if n > max_n:
        return {"d_spectral": None, "note": f"n={n} > {max_n}"}
    A = graph.csr().toarray()
    deg = A.sum(1)
    keep = deg > 0
    A, deg = A[keep][:, keep], deg[keep]
    Dm = 1 / np.sqrt(deg)
    L = np.eye(len(deg)) - Dm[:, None] * A * Dm[None, :]
    lam = np.clip(eigh(L, eigvals_only=True), 0, None)
    ts = np.logspace(-1, np.log10(max(n, 10) * 4), 80)
    P = np.array([np.mean(np.exp(-lam * t)) for t in ts])
    ds = np.nan_to_num(-2 * np.gradient(np.log(P), np.log(ts)))
    i_peak = int(np.argmax(ds))
    w = 8
    best = None
    for j in range(i_peak, len(ds) - w):
        seg = ds[j:j + w]
        if seg.mean() < 0.5:
            continue
        spread = (seg.max() - seg.min()) / seg.mean()
        if best is None or spread < best[0]:
            best = (spread, j)
    out = {"d_spectral_peak": float(ds[i_peak]), "d_spectral": None, "spectral_plateau_decades": 0.0,
           "spectral_curve": {"t": ts.tolist(), "d_s": ds.tolist()}}
    if best is not None:
        j = best[1]
        val = float(ds[j:j + w].mean())
        within = np.abs(ds - val) < 0.15 * val
        a, b = j, j + w
        while a > i_peak and within[a - 1]:
            a -= 1
        while b < len(ds) and within[b]:
            b += 1
        out["d_spectral"] = val
        out["spectral_plateau_decades"] = float(np.log10(ts[b - 1] / ts[a]))
    return out


def ollivier_ricci(graph: Graph, D=None, max_edges=150, max_lp=400, max_deg=30, seed=0):
    """kappa(x,y) = 1 - W1(m_x, m_y)/d(x,y), m_x uniform on neighbours of x.
    Exact LP when |N_x||N_y| <= max_lp. Larger neighbourhoods are subsampled to equal
    size (<= max_deg) where uniform-to-uniform W1 is an assignment problem."""
    edges = graph.edges()
    if not edges:
        return {"orc_mean": None}
    rng = np.random.default_rng(seed)
    if len(edges) > max_edges:
        edges = [edges[i] for i in rng.choice(len(edges), max_edges, replace=False)]
    if D is None:
        D = graph.distances()
    ks = []
    for x, y in edges:
        Nx, Ny = sorted(graph.adj[x]), sorted(graph.adj[y])
        if len(Nx) * len(Ny) > max_lp:
            m = min(len(Nx), len(Ny), max_deg)
            Nx = sorted(rng.choice(Nx, m, replace=False).tolist())
            Ny = sorted(rng.choice(Ny, m, replace=False).tolist())
            C = D[np.ix_(Nx, Ny)]
            if not np.all(np.isfinite(C)):
                continue
            r, cidx = linear_sum_assignment(C)
            ks.append(1 - C[r, cidx].mean() / D[x, y])
            continue
        C = D[np.ix_(Nx, Ny)]
        if not np.all(np.isfinite(C)):
            continue
        a, b = len(Nx), len(Ny)
        A_eq = np.zeros((a + b, a * b))
        for i in range(a):
            A_eq[i, i * b:(i + 1) * b] = 1
        for j in range(b):
            A_eq[a + j, j::b] = 1
        b_eq = np.concatenate([np.full(a, 1 / a), np.full(b, 1 / b)])
        res = linprog(C.ravel(), A_eq=A_eq, b_eq=b_eq, bounds=(0, None), method="highs")
        if res.success:
            ks.append(1 - res.fun / D[x, y])
    if not ks:
        return {"orc_mean": None}
    ks = np.array(ks)
    return {"orc_mean": float(ks.mean()), "orc_std": float(ks.std()),
            "orc_hist": np.histogram(ks, bins=[-2, -1, -0.5, -0.25, 0, 0.25, 0.5, 1.01])[0].tolist()}


def forman_ricci(graph: Graph):
    deg = [len(a) for a in graph.adj]
    vals = [4 - deg[u] - deg[v] for u, v in graph.edges()]
    return {"forman_mean": float(np.mean(vals)) if vals else None}


def degree_stats(graph: Graph):
    deg = np.array([len(a) for a in graph.adj])
    return {"deg_mean": float(deg.mean()) if len(deg) else None,
            "deg_cv": float(deg.std() / deg.mean()) if len(deg) and deg.mean() > 0 else None}


def graph_measures(graph: Graph, link_scales=(1, 2), with_orc=True):
    out = {"n": graph.n, "edges": graph.n_edges(), "components": graph.n_components()}
    comp = graph.largest_component()
    g = graph.induced(comp)
    out["giant"] = g.n
    if g.n < 8:
        return out
    D = g.distances()
    out["diameter"] = int(np.max(D[np.isfinite(D)]))
    out["mean_distance"] = float(np.mean(D[np.isfinite(D) & (D > 0)]))
    out.update(degree_stats(g))
    out.update(growth_dimension(g, D))
    out.update(spectral_dimension(g))
    if with_orc:
        out.update(ollivier_ricci(g, D))
    out.update(forman_ricci(g))
    out["link_profile"] = {str(k): vertex_link_profile(g.scale(k), sample=300) for k in link_scales}
    return out
