"""Generate the synthetic SQLite databases under data/.

Each database is an ordinary schema with primary keys, foreign keys and (where it
makes sense) timestamps. Ground truth is planted where we know it:

  sensor_mesh   sensors on a Delaunay mesh of the unit square (2-manifold with
                boundary) plus Poisson-timed readings -> (2+1)-dim influence causet
  sprinkle2d    events + cause->effect links from a sprinkling into a 2d diamond
  sprinkle3d    same, 3d diamond
  shop          customers / products / orders / order_items, no planted geometry
  commits       git-like DAG: 8 branches, occasional merges, authors
  random_refs   things referencing random other things; the anti-manifold
"""
import os
import sqlite3

import numpy as np
from scipy.spatial import Delaunay

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "data")


def fresh(name):
    os.makedirs(DATA, exist_ok=True)
    path = os.path.join(DATA, name + ".db")
    if os.path.exists(path):
        os.remove(path)
    con = sqlite3.connect(path)
    con.execute("pragma foreign_keys=on")
    return con


def sprinkle_diamond(n, d, rng):
    """Uniform points in the causal diamond between (t=-1, x=0) and (t=1, x=0)."""
    pts = []
    while len(pts) < n:
        t = rng.uniform(-1, 1, 4 * n)
        x = rng.uniform(-1, 1, (4 * n, d - 1))
        ok = np.linalg.norm(x, axis=1) <= 1 - np.abs(t)
        pts.extend(np.column_stack([t[ok], x[ok]]))
    pts = np.array(pts[:n])
    order = np.argsort(pts[:, 0])
    return pts[order]


def causal_matrix(pts):
    t = pts[:, 0]
    x = pts[:, 1:]
    dt = t[None, :] - t[:, None]
    dx = np.linalg.norm(x[None, :, :] - x[:, None, :], axis=2)
    return (dt > 0) & (dx <= dt)


def hasse_links(C):
    """Transitive reduction of a boolean precedence matrix (rows sorted by time)."""
    n = C.shape[0]
    Ci = C.astype(np.int64)
    two_step = (Ci @ Ci) > 0
    return [(i, j) for i in range(n) for j in range(n) if C[i, j] and not two_step[i, j]]


def make_sprinkle(name, n, d, seed):
    rng = np.random.default_rng(seed)
    pts = sprinkle_diamond(n, d, rng)
    C = causal_matrix(pts)
    con = fresh(name)
    con.execute("create table events(id integer primary key, ts real, payload text)")
    con.execute("create table links(cause_id integer references events(id), effect_id integer references events(id))")
    con.executemany("insert into events values(?,?,?)",
                    [(i + 1, float(pts[i, 0]), f"ev{i}") for i in range(n)])
    con.executemany("insert into links values(?,?)", [(i + 1, j + 1) for i, j in hasse_links(C)])
    con.commit()
    con.close()
    return {"n": n, "links": int(np.sum(C))}


def make_sensor_mesh(n_sensors=350, readings_per_sensor=3, tau=0.05, seed=1):
    rng = np.random.default_rng(seed)
    P = rng.uniform(0, 1, (n_sensors, 2))
    tri = Delaunay(P)
    edges = set()
    for s in tri.simplices:
        for a in range(3):
            for b in range(a + 1, 3):
                u, v = sorted((int(s[a]), int(s[b])))
                edges.add((u, v))
    con = fresh("sensor_mesh")
    con.execute("create table sensors(id integer primary key, x real, y real, kind text)")
    con.execute("create table neighbors(a integer references sensors(id), b integer references sensors(id))")
    con.execute("create table readings(id integer primary key, sensor_id integer references sensors(id), ts real, value real)")
    kinds = ["temp", "humidity", "pressure"]
    con.executemany("insert into sensors values(?,?,?,?)",
                    [(i + 1, float(P[i, 0]), float(P[i, 1]), kinds[i % 3]) for i in range(n_sensors)])
    con.executemany("insert into neighbors values(?,?)", [(u + 1, v + 1) for u, v in edges])
    rows = []
    T = readings_per_sensor * tau * 3
    for s in range(n_sensors):
        for t in np.sort(rng.uniform(0, T, readings_per_sensor)):
            rows.append((len(rows) + 1, s + 1, float(t), float(rng.normal())))
    con.executemany("insert into readings values(?,?,?,?)", rows)
    con.commit()
    con.close()
    return {"sensors": n_sensors, "edges": len(edges), "readings": len(rows), "tau_hint": tau}


def make_shop(n_customers=250, n_products=400, n_orders=900, seed=2):
    rng = np.random.default_rng(seed)
    con = fresh("shop")
    con.execute("create table customers(id integer primary key, name text, age integer, lat real, lon real, segment text)")
    con.execute("create table products(id integer primary key, sku text, price real, weight real, category text)")
    con.execute("create table orders(id integer primary key, customer_id integer references customers(id), created_at real, total real)")
    con.execute("create table order_items(order_id integer references orders(id), product_id integer references products(id), qty integer)")
    segs = ["retail", "wholesale", "vip"]
    con.executemany("insert into customers values(?,?,?,?,?,?)",
                    [(i + 1, f"c{i}", int(rng.integers(18, 80)), float(rng.normal(40, 5)), float(rng.normal(-100, 15)),
                      segs[int(rng.integers(3))]) for i in range(n_customers)])
    cats = ["tools", "food", "toys", "books", "garden"]
    con.executemany("insert into products values(?,?,?,?,?)",
                    [(i + 1, f"sku{i}", float(np.exp(rng.normal(3, 1))), float(np.exp(rng.normal(0, 1))),
                      cats[int(rng.integers(5))]) for i in range(n_products)])
    pop = rng.pareto(1.2, n_products) + 1
    pop /= pop.sum()
    items = []
    orders = []
    for o in range(n_orders):
        cust = int(rng.integers(n_customers)) + 1
        t = float(rng.uniform(0, 365))
        k = int(rng.integers(1, 4))
        prods = rng.choice(n_products, k, replace=False, p=pop)
        total = 0.0
        for p in prods:
            q = int(rng.integers(1, 5))
            items.append((o + 1, int(p) + 1, q))
            total += q
        orders.append((o + 1, cust, t, total))
    con.executemany("insert into orders values(?,?,?,?)", orders)
    con.executemany("insert into order_items values(?,?,?)", items)
    con.commit()
    con.close()
    return {"customers": n_customers, "products": n_products, "orders": n_orders, "items": len(items)}


def make_commits(n_branches=8, n_commits=900, merge_every=9, seed=3):
    rng = np.random.default_rng(seed)
    con = fresh("commits")
    con.execute("create table authors(id integer primary key, name text)")
    con.execute("create table commits(id integer primary key, author_id integer references authors(id), ts real, msg text)")
    con.execute("create table commit_parents(child_id integer references commits(id), parent_id integer references commits(id))")
    con.executemany("insert into authors values(?,?)", [(i + 1, f"dev{i}") for i in range(12)])
    heads = [None] * n_branches
    commits, parents = [], []
    t = 0.0
    for c in range(1, n_commits + 1):
        b = int(rng.integers(n_branches))
        t += float(rng.exponential(1.0))
        commits.append((c, int(rng.integers(12)) + 1, t, f"commit {c} on b{b}"))
        if heads[b] is not None:
            parents.append((c, heads[b]))
        if c % merge_every == 0:
            other = int(rng.integers(n_branches))
            if other != b and heads[other] is not None:
                parents.append((c, heads[other]))
        heads[b] = c
    con.executemany("insert into commits values(?,?,?,?)", commits)
    con.executemany("insert into commit_parents values(?,?)", parents)
    con.commit()
    con.close()
    return {"commits": n_commits, "parent_links": len(parents)}


def make_random_refs(n=800, refs_per=3, seed=4):
    rng = np.random.default_rng(seed)
    con = fresh("random_refs")
    con.execute("create table things(id integer primary key, ts real, weight real, colour text)")
    con.execute("create table refs(src_id integer references things(id), dst_id integer references things(id))")
    cols = ["red", "green", "blue"]
    con.executemany("insert into things values(?,?,?,?)",
                    [(i + 1, float(rng.uniform(0, 100)), float(rng.normal()), cols[int(rng.integers(3))]) for i in range(n)])
    refs = [(i + 1, int(j) + 1) for i in range(n) for j in rng.choice(n, refs_per, replace=False) if j != i]
    con.executemany("insert into refs values(?,?)", refs)
    con.commit()
    con.close()
    return {"things": n, "refs": len(refs)}


if __name__ == "__main__":
    print("sprinkle2d", make_sprinkle("sprinkle2d", 700, 2, 10))
    print("sprinkle3d", make_sprinkle("sprinkle3d", 700, 3, 11))
    print("sensor_mesh", make_sensor_mesh())
    print("shop", make_shop())
    print("commits", make_commits())
    print("random_refs", make_random_refs())
