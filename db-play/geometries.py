"""Three ways to turn a RowGraph into a geometric object.

Graph   : plain undirected graph (adjacency sets) with helpers for distances,
          induced subgraphs, and the scale-k graph (connect nodes at distance <= k).
Causet  : the *influence causet*. Events are timestamped rows. Two events are
          adjacent if a path of length <= max_hops joins them through static rows
          only. Event e precedes f if a chain of adjacent events runs from e to f
          with each hop taking at least tau time. past/future are int bitsets over
          events in time order.
Cloud   : rows of one table as points, Gower-style distance on non-key columns.
"""
import math
from collections import deque
from dataclasses import dataclass

import numpy as np
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import shortest_path

from schema import RowGraph


@dataclass
class Graph:
    n: int
    adj: list
    labels: list = None

    @classmethod
    def from_edges(cls, n, edges, labels=None):
        adj = [set() for _ in range(n)]
        for u, v in edges:
            if u != v:
                adj[u].add(v)
                adj[v].add(u)
        return cls(n, adj, labels)

    def n_edges(self):
        return sum(len(a) for a in self.adj) // 2

    def edges(self):
        return [(u, v) for u in range(self.n) for v in self.adj[u] if u < v]

    def csr(self):
        rows, cols = [], []
        for u in range(self.n):
            for v in self.adj[u]:
                rows.append(u)
                cols.append(v)
        return csr_matrix((np.ones(len(rows)), (rows, cols)), shape=(self.n, self.n))

    def distances(self):
        if self.n == 0:
            return np.zeros((0, 0))
        return shortest_path(self.csr(), unweighted=True, directed=False)

    def induced(self, nodes):
        nodes = list(nodes)
        pos = {v: i for i, v in enumerate(nodes)}
        adj = [set() for _ in nodes]
        for v in nodes:
            for w in self.adj[v]:
                if w in pos:
                    adj[pos[v]].add(pos[w])
        return Graph(len(nodes), adj, [self.labels[v] for v in nodes] if self.labels else None)

    def scale(self, k):
        if k <= 1:
            return self
        adj = [set() for _ in range(self.n)]
        for s in range(self.n):
            dist = {s: 0}
            dq = deque([s])
            while dq:
                u = dq.popleft()
                if dist[u] >= k:
                    continue
                for w in self.adj[u]:
                    if w not in dist:
                        dist[w] = dist[u] + 1
                        dq.append(w)
            adj[s] = set(dist) - {s}
        return Graph(self.n, adj, self.labels)

    def _components(self):
        seen = [False] * self.n
        comps = []
        for s in range(self.n):
            if seen[s]:
                continue
            comp, dq = [s], deque([s])
            seen[s] = True
            while dq:
                u = dq.popleft()
                for w in self.adj[u]:
                    if not seen[w]:
                        seen[w] = True
                        comp.append(w)
                        dq.append(w)
            comps.append(comp)
        return comps

    def largest_component(self):
        comps = self._components()
        return sorted(max(comps, key=len)) if comps else []

    def n_components(self):
        return len(self._components())


def reference_graph(rg: RowGraph) -> Graph:
    labels = [f"{t}:{k}" for t, k in zip(rg.node_table, rg.node_key)]
    return Graph(rg.n, [set(a) for a in rg.adj], labels)


def static_skeleton(rg: RowGraph) -> Graph:
    nodes = [i for i in range(rg.n) if math.isnan(rg.node_ts[i])]
    return reference_graph(rg).induced(nodes)


@dataclass
class Causet:
    n: int
    past: list
    future: list
    ts: np.ndarray
    labels: list
    links: list

    def relations(self):
        return sum(p.bit_count() for p in self.past)

    def hasse_graph(self):
        return Graph.from_edges(self.n, self.links, self.labels)

    def interval(self, p, q):
        return self.future[p] & self.past[q]


def influence_causet(rg: RowGraph, tau=0.0, max_hops=3) -> Causet:
    static = rg.static
    ev = [i for i in range(rg.n) if not static[i]]
    ev.sort(key=lambda i: rg.node_ts[i])
    pos = {v: k for k, v in enumerate(ev)}
    n = len(ev)
    ts = rg.node_ts[ev]

    def event_neighbours(v):
        found = set()
        dist = {v: 0}
        dq = deque([v])
        while dq:
            u = dq.popleft()
            if dist[u] >= max_hops:
                continue
            for w in rg.adj[u]:
                if w in dist:
                    continue
                dist[w] = dist[u] + 1
                if static[w]:
                    dq.append(w)
                else:
                    found.add(pos[w])
        found.discard(pos[v])
        return found

    adj = [event_neighbours(v) for v in ev]
    past = [0] * n
    for f in range(n):
        acc = 0
        for e in adj[f]:
            if ts[e] < ts[f] and ts[f] - ts[e] >= tau:
                acc |= past[e] | (1 << e)
        past[f] = acc
    labels = [f"{rg.node_table[v]}:{rg.node_key[v]}" for v in ev]
    return causet_from_pasts(past, ts, labels)


def causet_from_pasts(past, ts, labels):
    """Finish a causet from its past bitsets (indices in time order): futures and Hasse links."""
    n = len(past)
    future = [0] * n
    for f in range(n):
        p = past[f]
        while p:
            low = p & -p
            e = low.bit_length() - 1
            future[e] |= 1 << f
            p ^= low
    links = []
    for f in range(n):
        p = past[f]
        while p:
            low = p & -p
            e = low.bit_length() - 1
            if (future[e] & past[f]) == 0:
                links.append((e, f))
            p ^= low
    return Causet(n, past, future, np.asarray(ts, dtype=float), labels, links)


@dataclass
class Cloud:
    X: np.ndarray
    D: np.ndarray
    columns: list
    table: str


def value_cloud(tables, name, max_rows=1200, seed=0):
    t = tables[name]
    skip = {"rowid", t.pk, t.ts_col} | {c for c, _, _ in t.fks}
    num_cols, cat_cols = [], []
    for c, ty in zip(t.columns, t.types):
        if c in skip:
            continue
        vals = [r[t.col(c)] for r in t.rows]
        if all(v is None or isinstance(v, (int, float)) for v in vals):
            num_cols.append(c)
        else:
            cat_cols.append(c)
    if len(num_cols) + len(cat_cols) < 2:
        return None
    rows = t.rows
    if len(rows) > max_rows:
        rng = np.random.default_rng(seed)
        rows = [rows[i] for i in rng.choice(len(rows), max_rows, replace=False)]
    m = len(rows)
    X = np.zeros((m, 0))
    Dn = np.zeros((m, m))
    if num_cols:
        X = np.array([[r[t.col(c)] if r[t.col(c)] is not None else np.nan for c in num_cols] for r in rows], float)
        X = np.where(np.isnan(X), np.nanmean(X, 0), X)
        sd = X.std(0)
        sd[sd == 0] = 1
        X = (X - X.mean(0)) / sd
        Dn = np.sqrt(((X[:, None, :] - X[None, :, :]) ** 2).sum(-1))
    Dc = np.zeros((m, m))
    for c in cat_cols:
        col = np.array([str(r[t.col(c)]) for r in rows])
        Dc += (col[:, None] != col[None, :]).astype(float)
    D = np.sqrt(Dn ** 2 + Dc)
    return Cloud(X, D, num_cols + cat_cols, name)
