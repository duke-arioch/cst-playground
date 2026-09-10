"""Intrinsic dimension of a point cloud given its distance matrix."""
import numpy as np

from geometries import Cloud, Graph
from measures_graph import growth_dimension, spectral_dimension


def correlation_dimension(D):
    """Grassberger-Procaccia: C(r) ~ r^d, fitted between the 5th and 40th percentile of distances."""
    iu = np.triu_indices(D.shape[0], 1)
    d = D[iu]
    d = d[d > 0]
    if len(d) < 50:
        return None
    lo, hi = np.percentile(d, [5, 40])
    if lo <= 0 or hi <= lo:
        return None
    rs = np.logspace(np.log10(lo), np.log10(hi), 12)
    C = np.array([(d <= r).mean() for r in rs])
    ok = C > 0
    if ok.sum() < 3:
        return None
    return float(np.polyfit(np.log(rs[ok]), np.log(C[ok]), 1)[0])


def local_pca_dimension(X, k=15, var=0.9):
    if X.shape[1] == 0 or X.shape[0] <= k:
        return None
    D = np.sqrt(((X[:, None, :] - X[None, :, :]) ** 2).sum(-1))
    dims = []
    for i in range(X.shape[0]):
        nb = np.argsort(D[i])[1:k + 1]
        P = X[nb] - X[nb].mean(0)
        s = np.linalg.svd(P, compute_uv=False) ** 2
        if s.sum() == 0:
            continue
        cum = np.cumsum(s) / s.sum()
        dims.append(int(np.searchsorted(cum, var) + 1))
    return float(np.median(dims)) if dims else None


def knn_graph(D, k=8):
    n = D.shape[0]
    edges = []
    for i in range(n):
        for j in np.argsort(D[i])[1:k + 1]:
            edges.append((i, int(j)))
    return Graph.from_edges(n, edges)


def cloud_measures(cloud: Cloud, k=8):
    out = {"table": cloud.table, "n": cloud.X.shape[0], "columns": cloud.columns}
    out["d_correlation"] = correlation_dimension(cloud.D)
    out["d_local_pca"] = local_pca_dimension(cloud.X)
    g = knn_graph(cloud.D, k)
    g = g.induced(g.largest_component())
    if g.n >= 8:
        out["knn_giant"] = g.n
        out.update({k_: v for k_, v in growth_dimension(g).items() if k_ != "growth_curve"})
        out.update({k_: v for k_, v in spectral_dimension(g).items() if k_ != "spectral_curve"})
    return out
