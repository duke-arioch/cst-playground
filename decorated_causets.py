"""
decorated_causets.py -- Z4-decorated causal sets as a library, with the
decorated-Hasse renderer and causal-matrix interop. [library + self-checking]

The Tier-0 adapter between this program and the community toolchains
(e.g. C. Minz's python-causets, whose lingua franca is the causal matrix):

    from decorated_causets import DecoratedCauset
    dc = DecoratedCauset.from_links(4, {(0,1),(0,2),(1,3),(2,3),(0,3)},
                                    {(0,1): 1, (0,2): 0, (1,3): 2, (2,3): 3})
    dc.charges           # derived vertex charges q_x (sum of incident links)
    dc.weight()          # covariant closed-form amplitude W = prod a * prod c
    dc.sigma()           # canonical interface key (poset, charges)
    dc2, w = dc.grow(P={0,1,2}, phis={1: 3, 2: 1})   # one RS growth step
    dc.J()               # charge conjugation (negate decorations)
    C = dc.causal_matrix()                            # interop out
    DecoratedCauset.from_causal_matrix(C, links=...)  # interop in
    dc.plot()            # decorated Hasse diagram (matplotlib, lazy import)

Conventions (see working/decorated_hasse.tex): links phi = 0 plain / 1
arrowhead / 2 dashed / 3 reversed arrowhead; charges q = 0 open / 1 blue /
2 filled / 3 red; J reverses arrowheads and swaps blue/red -- a mirror of the
diagram. Decorations live on LINKS (covering relations), as in the decorated
Rideout-Sorkin instance of Paper III.

Self-checks (python decorated_causets.py): weights cross-validated against
dsg_rideout_sorkin.W_closed over every stage-3 history; the Check-B diamond
pair (equal sigma, all 33 continuations agree) reproduced through the class
API; J-Hermiticity W(Jc) = conj(W(c)); causal-matrix round-trip; link/cover
validation; growth cross-validated against dsg_rideout_sorkin.grow; renderer
smoke test.
"""
import io
import contextlib
import itertools
import numpy as np
from z4core import face_amp, charge_cost, Checks
from fastdp import canon_poset

BETA, GAMMA = 1.1, 0.7   # the decorated RS couplings of Paper III

def _transitive_closure(rel, n):
    rel = set(rel)
    changed = True
    while changed:
        changed = False
        for (i, j) in list(rel):
            for (k, l) in list(rel):
                if j == k and (i, l) not in rel:
                    rel.add((i, l))
                    changed = True
    return frozenset(rel)

def _covers(rel, n):
    """covering pairs of a (transitively closed) relation."""
    return frozenset((i, j) for (i, j) in rel
                     if not any((i, k) in rel and (k, j) in rel for k in range(n)))

class DecoratedCauset:
    """A causal set with Z4 decorations on its links (covering relations).
    Charges are derived: q_x = sum of decorations on links incident to x."""

    def __init__(self, n, rel, links, beta=BETA, gamma=GAMMA):
        self.n = n
        self.rel = _transitive_closure(rel, n)
        for (i, j) in self.rel:
            if not (0 <= i < n and 0 <= j < n and i != j):
                raise ValueError(f"bad relation pair {(i, j)}")
            if (j, i) in self.rel:
                raise ValueError(f"cycle through {(i, j)}")
        cov = _covers(self.rel, n)
        for e in links:
            if tuple(e) not in cov:
                raise ValueError(f"decoration on non-link pair {e}: "
                                 "decorations live on covering relations")
        self.links = {tuple(e): p % 4 for e, p in links.items()}
        self.beta, self.gamma = beta, gamma

    # ---------------- derived data ----------------
    @property
    def charges(self):
        ch = [0] * self.n
        for (i, j), p in self.links.items():
            ch[i] = (ch[i] + p) % 4
            ch[j] = (ch[j] + p) % 4
        return tuple(ch)

    def weight(self):
        """covariant closed-form amplitude: prod_links a(phi) * prod_x c(q_x)."""
        w = 1 + 0j
        for p in self.links.values():
            w *= face_amp(p, self.beta)
        for q in self.charges:
            w *= charge_cost(q, self.gamma)
        return w

    def poset_mask(self):
        m = 0
        for (i, j) in self.rel:
            m |= 1 << (i * self.n + j)
        return m

    def sigma(self):
        """canonical interface key: the (poset, charges) isomorphism class."""
        cmask, perm, auts = canon_poset(self.poset_mask(), self.n)
        ch = self.charges
        ch_c = [0] * self.n
        for i in range(self.n):
            ch_c[perm[i]] = ch[i]
        def packed(t):
            return sum(v << (2 * k) for k, v in enumerate(t))
        best = min((tuple(ch_c[a.index(k)] for k in range(self.n)) for a in auts),
                   key=packed)
        return (cmask, best)

    def maximal(self):
        return [x for x in range(self.n)
                if not any((x, y) in self.rel for y in range(self.n))]

    def J(self):
        """charge conjugation: negate every decoration."""
        return DecoratedCauset(self.n, self.rel,
                               {e: (-p) % 4 for e, p in self.links.items()},
                               self.beta, self.gamma)

    # ---------------- growth ----------------
    def down_sets(self):
        out = []
        for r in range(self.n + 1):
            for S in itertools.combinations(range(self.n), r):
                S = set(S)
                if all(not ((i, j) in self.rel and j in S and i not in S)
                       for i in range(self.n) for j in range(self.n)):
                    out.append(frozenset(S))
        return out

    def grow(self, P, phis):
        """add element n over the down-set P with link decorations phis on
        max(P); returns (child DecoratedCauset, incremental step weight)."""
        P = frozenset(P)
        if P not in set(self.down_sets()):
            raise ValueError("P is not a down-set")
        M = [x for x in P if not any((x, y) in self.rel for y in P)]
        if set(phis) != set(M):
            raise ValueError(f"phis must decorate exactly max(P) = {sorted(M)}")
        ch = self.charges
        rel2 = set(self.rel) | {(x, self.n) for x in P}
        links2 = dict(self.links)
        w = 1 + 0j
        qn = 0
        for m in M:
            p = phis[m] % 4
            links2[(m, self.n)] = p
            w *= face_amp(p, self.beta)
            w *= charge_cost((ch[m] + p) % 4, self.gamma) / charge_cost(ch[m], self.gamma)
            qn = (qn + p) % 4
        w *= charge_cost(qn, self.gamma)
        return DecoratedCauset(self.n + 1, rel2, links2, self.beta, self.gamma), w

    # ---------------- interop (causal-matrix lingua franca) ----------------
    def causal_matrix(self):
        """C[i, j] = True iff i precedes j (transitively closed) -- the format
        of python-causets and most community tools."""
        C = np.zeros((self.n, self.n), dtype=bool)
        for (i, j) in self.rel:
            C[i, j] = True
        return C

    def link_matrix(self):
        L = np.zeros((self.n, self.n), dtype=bool)
        for (i, j) in _covers(self.rel, self.n):
            L[i, j] = True
        return L

    @classmethod
    def from_causal_matrix(cls, C, links=None, beta=BETA, gamma=GAMMA):
        C = np.asarray(C, dtype=bool)
        n = C.shape[0]
        rel = frozenset((i, j) for i in range(n) for j in range(n) if C[i, j])
        return cls(n, rel, links or {}, beta, gamma)

    def to_minz(self):
        """best-effort handoff to C. Minz's python-causets (if installed)."""
        try:
            import causets  # type: ignore
        except ImportError as e:
            raise ImportError("python-causets not installed; use "
                              "causal_matrix() for manual interop") from e
        C = self.causal_matrix()
        for ctor in ("FromCausalMatrix", "from_causal_matrix"):
            f = getattr(causets.Causet, ctor, None)
            if f is not None:
                return f(C)
        return causets.Causet(C)

    # ---------------- the decorated Hasse renderer ----------------
    def layout(self):
        """layered Hasse layout: y = longest-path rank, x = parent barycenter."""
        rank = [0] * self.n
        for _ in range(self.n):
            for (i, j) in self.rel:
                rank[j] = max(rank[j], rank[i] + 1)
        pos = {}
        for r in sorted(set(rank)):
            row = [x for x in range(self.n) if rank[x] == r]
            keyed = []
            for x in row:
                par = [pos[p][0] for (p, y) in _covers(self.rel, self.n)
                       if y == x and p in pos]
                keyed.append((np.mean(par) if par else 0.0, x))
            keyed.sort()
            k = len(keyed)
            for idx, (_, x) in enumerate(keyed):
                pos[x] = (idx - (k - 1) / 2.0, float(r))
        return pos

    def plot(self, ax=None, charge_labels=True, phi_labels=True,
             highlight_frontier=False, node_size=90):
        """decorated Hasse diagram in the program's convention. Returns the axes."""
        import matplotlib.pyplot as plt
        from matplotlib.patches import FancyArrowPatch
        if ax is None:
            _, ax = plt.subplots(figsize=(1.2 + 0.9 * self.n ** 0.5 * 2,
                                          1.2 + 1.1 * (max(self.layout().values(),
                                                           key=lambda t: t[1])[1] + 1)))
        pos = self.layout()
        QCOL = ["white", "tab:blue", "black", "tab:red"]
        for (i, j) in sorted(_covers(self.rel, self.n)):
            p = self.links.get((i, j), 0)
            (x0, y0), (x1, y1) = pos[i], pos[j]
            ls = (0, (4, 2.2)) if p == 2 else "solid"
            ax.plot([x0, x1], [y0, y1], color="0.15", lw=1.1, ls=ls, zorder=1)
            if p in (1, 3):
                t = 0.58
                xm, ym = x0 + t * (x1 - x0), y0 + t * (y1 - y0)
                d = 0.032 if p == 1 else -0.032
                arr = FancyArrowPatch((xm - d * (x1 - x0), ym - d * (y1 - y0)),
                                      (xm + d * (x1 - x0), ym + d * (y1 - y0)),
                                      arrowstyle="-|>", mutation_scale=13,
                                      color="0.15", zorder=2)
                ax.add_patch(arr)
            if phi_labels and (i, j) in self.links:
                xm, ym = (x0 + x1) / 2, (y0 + y1) / 2
                ax.text(xm, ym, str(p), fontsize=8, ha="center", va="center",
                        bbox=dict(fc="white", ec="none", pad=0.5), zorder=3)
        ch = self.charges
        frontier = set(self.maximal()) if highlight_frontier else set()
        for x in range(self.n):
            xx, yy = pos[x]
            ax.scatter([xx], [yy], s=node_size, facecolor=QCOL[ch[x]],
                       edgecolor="black", linewidths=1.4 if x in frontier else 0.8,
                       zorder=4)
            if charge_labels:
                ax.text(xx + 0.16, yy - 0.02, f"$q={ch[x]}$", fontsize=8,
                        ha="left", va="center", zorder=4)
        ax.set_aspect("equal")
        ax.axis("off")
        return ax

# ---------------------------------------------------------------- self-checks
if __name__ == "__main__":
    chk = Checks("decorated_causets: DecoratedCauset library self-checks")

    with contextlib.redirect_stdout(io.StringIO()):
        import dsg_rideout_sorkin as dsg

    # weights cross-validated against the verified implementation, all stage-3 histories
    with contextlib.redirect_stdout(io.StringIO()):
        H3 = dsg.all_histories(3)
    worst = 0.0
    for rel, links, ch, W in H3:
        dc = DecoratedCauset(3, rel, links)
        worst = max(worst, abs(dc.weight() - dsg.W_closed(3, links)))
        assert dc.charges == ch
    chk.zero("W matches dsg.W_closed over all 61 stage-3 histories", worst, tol=1e-12)

    # the Check-B diamond pair through the class API
    relD = {(0, 1), (0, 2), (1, 3), (2, 3), (0, 3)}
    A = DecoratedCauset(4, relD, {(0, 1): 1, (0, 2): 0, (1, 3): 2, (2, 3): 3})
    B = DecoratedCauset(4, relD, {(0, 1): 2, (0, 2): 3, (1, 3): 1, (2, 3): 0})
    chk.is_true("diamond pair: equal charges (1,3,3,1)",
                A.charges == B.charges == (1, 3, 3, 1), str(A.charges))
    chk.is_true("diamond pair: equal interface sigma", A.sigma() == B.sigma(), "")
    chk.is_true("diamond pair: distinct as decorated configurations",
                A.links != B.links and A.J().links != B.links, "")
    worst, ncont = 0.0, 0
    for P in A.down_sets():
        M = [x for x in P if not any((x, y) in A.rel for y in P)]
        for combo in itertools.product(range(4), repeat=len(M)):
            _, wA = A.grow(P, dict(zip(M, combo)))
            _, wB = B.grow(P, dict(zip(M, combo)))
            worst = max(worst, abs(wA - wB))
            ncont += 1
    chk.near("diamond pair: 33 continuations", ncont, 33, tol=0.5)
    chk.zero("diamond pair: all continuation weights agree", worst, tol=1e-12)

    # growth cross-validated against dsg.grow (weights and charges)
    rng_worst = 0.0
    for rel, links, ch, W in H3[:20]:
        dc = DecoratedCauset(3, rel, links)
        for P in dc.down_sets():
            M = [x for x in P if not any((x, y) in rel for y in P)]
            combo = tuple((7 * i + len(P)) % 4 for i in range(len(M)))
            _, _, _, w_ref = dsg.grow(3, rel, links, ch, P, dict(zip(M, combo)))
            _, w = dc.grow(P, dict(zip(M, combo)))
            rng_worst = max(rng_worst, abs(w - w_ref))
    chk.zero("grow() matches dsg.grow over stage-3 histories x down-sets",
             rng_worst, tol=1e-12)

    # J-Hermiticity and causal-matrix round-trip
    chk.zero("J-Hermiticity: W(Jc) = conj(W(c)) on the diamond",
             abs(A.J().weight() - np.conj(A.weight())), tol=1e-15)
    C = A.causal_matrix()
    A2 = DecoratedCauset.from_causal_matrix(C, links=A.links)
    chk.is_true("causal-matrix round-trip preserves (rel, links, sigma)",
                A2.rel == A.rel and A2.links == A.links and A2.sigma() == A.sigma(), "")
    chk.near("link matrix has 4 links on the diamond",
             int(A.link_matrix().sum()), 4, tol=0.5)

    # decoration-on-non-link rejected
    try:
        DecoratedCauset(3, {(0, 1), (1, 2), (0, 2)}, {(0, 2): 1})
        bad = False
    except ValueError:
        bad = True
    chk.is_true("decorating a non-link (relation, not cover) is rejected", bad, "")

    # renderer smoke test (lazy matplotlib; skipped cleanly if absent)
    try:
        import matplotlib
        matplotlib.use("Agg")
        ax = A.plot(highlight_frontier=True)
        chk.is_true("renderer produces axes with artists",
                    len(ax.collections) + len(ax.lines) > 0, "")
    except ImportError:
        print("  (matplotlib not installed; renderer check skipped)")

    chk.finish()
