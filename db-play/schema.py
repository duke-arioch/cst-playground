"""Load a SQLite database into a row graph.

Data shape
----------
Table   : name, columns, pk, fks [(col, ref_table, ref_col)], ts_col, rows
RowGraph: one node per row of every non-junction table; undirected edges for
          every foreign-key reference; junction tables (>=2 FKs, no timestamp)
          collapse into direct edges between the rows they join.
          node_ts[i] is the row's timestamp (nan for static rows).
"""
import math
import re
import sqlite3
from dataclasses import dataclass, field
from datetime import datetime

import numpy as np

TS_NAME = re.compile(r"(^|_)(ts|time|timestamp|created|created_at|updated_at|date|at|when)$", re.I)


@dataclass
class Table:
    name: str
    columns: list
    types: list
    pk: str | None
    fks: list
    ts_col: str | None
    rows: list

    def col(self, name):
        return self.columns.index(name)


@dataclass
class RowGraph:
    n: int
    adj: list
    node_table: list
    node_key: list
    node_ts: np.ndarray
    tables: dict
    collapsed: list = field(default_factory=list)

    @property
    def static(self):
        return np.isnan(self.node_ts)

    def edges(self):
        return [(u, v) for u in range(self.n) for v in self.adj[u] if u < v]

    def n_edges(self):
        return sum(len(a) for a in self.adj) // 2


def parse_ts(v):
    if v is None:
        return math.nan
    if isinstance(v, (int, float)):
        return float(v)
    s = str(v).strip()
    try:
        return float(s)
    except ValueError:
        pass
    try:
        return datetime.fromisoformat(s.replace("Z", "+00:00")).timestamp()
    except ValueError:
        return math.nan


def _guess_fks(name, columns, table_names):
    """Fallback when the schema declares no foreign keys: <thing>_id -> thing(s).id."""
    out = []
    for c in columns:
        m = re.match(r"(.+)_id$", c)
        if not m:
            continue
        base = m.group(1)
        for cand in (base, base + "s", base + "es", base[:-1] + "ies" if base.endswith("y") else None):
            if cand and cand in table_names and cand != name:
                out.append((c, cand, "id"))
                break
    return out


def load_db(path):
    con = sqlite3.connect(path)
    names = [r[0] for r in con.execute(
        "select name from sqlite_master where type='table' and name not like 'sqlite_%'")]
    tables = {}
    for name in names:
        info = con.execute(f'pragma table_info("{name}")').fetchall()
        columns = [r[1] for r in info]
        types = [(r[2] or "").upper() for r in info]
        pks = [r[1] for r in info if r[5]]
        pk = pks[0] if len(pks) == 1 else None
        fks = [(r[3], r[2], r[4] or "id") for r in con.execute(f'pragma foreign_key_list("{name}")')]
        if not fks:
            fks = _guess_fks(name, columns, set(names))
        fk_cols = {c for c, _, _ in fks}
        ts_col = None
        for c, t in zip(columns, types):
            if c in fk_cols or c == pk:
                continue
            if TS_NAME.search(c) or "DATE" in t or "TIME" in t:
                ts_col = c
                break
        rows = con.execute(f'select rowid, * from "{name}"').fetchall()
        tables[name] = Table(name, ["rowid"] + columns, ["INTEGER"] + types, pk, fks, ts_col, rows)
    con.close()
    return tables


def is_junction(t: Table):
    return len(t.fks) >= 2 and t.ts_col is None


def build_row_graph(tables, collapse_junctions=True):
    node_table, node_key, node_ts = [], [], []
    index = {}
    collapsed = [n for n, t in tables.items() if collapse_junctions and is_junction(t)]
    for name, t in tables.items():
        if name in collapsed:
            continue
        keycol = t.col(t.pk) if t.pk else 0
        tscol = t.col(t.ts_col) if t.ts_col else None
        for r in t.rows:
            i = len(node_table)
            index[(name, r[keycol])] = i
            index[(name, "rowid", r[0])] = i
            node_table.append(name)
            node_key.append(r[keycol])
            node_ts.append(parse_ts(r[tscol]) if tscol is not None else math.nan)
    n = len(node_table)
    adj = [set() for _ in range(n)]

    def resolve(ref_table, ref_col, val):
        if val is None:
            return None
        t = tables.get(ref_table)
        if t is None:
            return None
        if ref_col == t.pk or ref_col == "rowid":
            return index.get((ref_table, val))
        return index.get((ref_table, val))

    for name, t in tables.items():
        fk_idx = [(t.col(c), rt, rc) for c, rt, rc in t.fks]
        if name in collapsed:
            for r in t.rows:
                targets = [resolve(rt, rc, r[ci]) for ci, rt, rc in fk_idx]
                targets = [x for x in targets if x is not None]
                for a in targets:
                    for b in targets:
                        if a != b:
                            adj[a].add(b)
            continue
        keycol = t.col(t.pk) if t.pk else 0
        for r in t.rows:
            src = index[(name, r[keycol])]
            for ci, rt, rc in fk_idx:
                dst = resolve(rt, rc, r[ci])
                if dst is not None and dst != src:
                    adj[src].add(dst)
                    adj[dst].add(src)
    return RowGraph(n, adj, node_table, node_key, np.array(node_ts, dtype=float), tables, collapsed)


def describe(tables):
    lines = []
    for name, t in tables.items():
        tag = " [junction]" if is_junction(t) else ""
        ts = f" ts={t.ts_col}" if t.ts_col else ""
        fk = ", ".join(f"{c}->{rt}.{rc}" for c, rt, rc in t.fks)
        lines.append(f"{name}({len(t.rows)} rows){tag}{ts} fks: {fk or '-'}")
    return "\n".join(lines)
