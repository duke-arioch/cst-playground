"""
klein_engine.py -- generalization of fastdp.Engine from the Z4-decorated
Rideout-Sorkin instance to a pluggable-group decorated growth engine, used to
push the Klein (Z2xZ2) FLAVOR instance to deep horizons.

Generalizations vs fastdp.Engine (all verified against qsgc_flavor_qubit.py):
  (a) group addition is a pluggable 4x4 table ADD (XOR for Klein);
  (b) per-link face factor AF and per-element cost CF are pluggable 4-vectors
      (real, possibly SIGNED, for Klein: f=(1,b,b,b), c=(1,c,c,c));
  (c) optional MOVE-LOCAL extra factors, folded into the per-combo base weight:
        - birth-flux  UF[q_new]              (q_new = ADD-reduce of the combo)
        - pairwise    prod_{i<j} GF[phi_i ADD phi_j]  over the combo's links;
  (d) an `originary` flag restricting growth to NONEMPTY ideals (deletes the
      gregarious channel), applied at every stage including the seed stage;
  (e) kernel(N, base) exactly as in fastdp: grow to base, reseed identity over
      the base sectors, grow to N, return the trace-normalized Hermitian kernel.

Preserved from fastdp: canonical poset machinery (imported canon_poset,
ideals_and_maxelts), the MINIMAL PACKED-KEY charge canonicalization convention
(key = sum ch[k] << 2k, highest index dominates), per-child-class merge
batching with COMPACT_ROWS, trace-normalized Hermitian kernel + basis labels.
"""
import itertools
import importlib.util
from collections import defaultdict
import numpy as np

# Load the REPO LIBRARY fastdp.py explicitly by absolute path. (A stray,
# unguarded campaign-artifact fastdp.py can live in the scratchpad and would
# otherwise shadow the library depending on sys.path order, running a 10-minute
# Z4 campaign on import.) The library is __main__-guarded, so this is inert.
_REPO_FASTDP = r"C:\Users\matth\workspaces\aio\cst-playground\fastdp.py"
_spec = importlib.util.spec_from_file_location("_repo_fastdp", _REPO_FASTDP)
_fastdp = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_fastdp)
canon_poset = _fastdp.canon_poset
ideals_and_maxelts = _fastdp.ideals_and_maxelts
COMPACT_ROWS = _fastdp.COMPACT_ROWS


def xor_table():
    return np.array([[a ^ b for b in range(4)] for a in range(4)], dtype=np.int64)


class KleinEngine:
    """Poset-class-factored sector DP for a pluggable-group decorated RS
    instance.  Layers are dicts {canonical poset mask:
    (charges uint8 (n_s, n), amplitudes complex (n_s, d))}.

    Parameters
    ----------
    AF : length-4 real/complex per-link face factor
    CF : length-4 real per-element charge cost (must be nonzero)
    add : 4x4 int group addition table (default XOR)
    UF : length-4 birth-flux factor on the new element's charge (default ones)
    GF : length-4 pairwise down-link factor on XOR of link pairs (default ones)
    originary : if True, forbid empty ideals (no gregarious moves)
    """

    def __init__(self, AF, CF, add=None, UF=None, GF=None, originary=False):
        self.AF = np.asarray(AF, complex)
        self.CF = np.asarray(CF, float)
        self.ADD = xor_table() if add is None else np.asarray(add, dtype=np.int64)
        self.UF = np.ones(4, complex) if UF is None else np.asarray(UF, complex)
        self.GF = np.ones(4, complex) if GF is None else np.asarray(GF, complex)
        self.originary = originary
        # cost ratio for adding p at an element currently holding charge q:
        # CF[ q ADD p ] / CF[q]
        self.CRATIO = np.array(
            [[self.CF[self.ADD[p, q]] / self.CF[q] for q in range(4)]
             for p in range(4)], float)
        self._combos = {}

    # ---- combo table: all length-k link decorations for one move ----
    def combos(self, k):
        hit = self._combos.get(k)
        if hit is not None:
            return hit
        if k == 0:
            C = np.zeros((1, 0), dtype=np.uint8)
            qn = np.zeros(1, np.int64)
            ap = np.ones(1, complex)
            pw = np.ones(1, complex)
        else:
            C = np.array(list(itertools.product(range(4), repeat=k)),
                         dtype=np.uint8).reshape(-1, k)
            # ADD-reduce across the k link decorations -> new element charge
            qn = C[:, 0].astype(np.int64)
            for t in range(1, k):
                qn = self.ADD[qn, C[:, t].astype(np.int64)]
            ap = np.prod(self.AF[C], axis=1)
            # pairwise down-link factor over unordered pairs within the combo
            pw = np.ones(C.shape[0], complex)
            for i in range(k):
                for j in range(i + 1, k):
                    pw = pw * self.GF[self.ADD[C[:, i].astype(np.int64),
                                               C[:, j].astype(np.int64)]]
        # per-combo base weight: link faces * new-element cost * birth-flux * pairwise
        wb = ap * self.CF[qn] * self.UF[qn] * pw
        out = (C, qn, wb)
        self._combos[k] = out
        return out

    @staticmethod
    def _merge(bufk, bufa):
        keys = np.concatenate(bufk)
        amps = np.concatenate(bufa)
        uk, inv = np.unique(keys, return_inverse=True)
        out = np.zeros((len(uk), amps.shape[1]), complex)
        np.add.at(out, inv, amps)
        return uk, out

    def step(self, layer, n, on_child=None):
        """evolve a stage-n layer to stage n+1 (amplitudes carried along).

        If `on_child` is given it is called with (cmask, chn, ua) for each child
        class as it is produced and the child is NOT retained -- this streams the
        final layer so peak memory is bounded by the parent layer plus the single
        largest child class (needed for the ~1e8-sector deep runs)."""
        n1 = n + 1
        templates = defaultdict(list)
        for pmask in layer:
            for S, M in ideals_and_maxelts(pmask, n):
                if self.originary and S == 0:
                    continue                      # no gregarious / empty-ideal moves
                cm = 0
                for i in range(n):
                    for j in range(n):
                        if (pmask >> (i * n + j)) & 1:
                            cm |= 1 << (i * n1 + j)
                s = S
                while s:
                    x = (s & -s).bit_length() - 1
                    cm |= 1 << (x * n1 + n)
                    s &= s - 1
                cmask, perm, auts = canon_poset(cm, n1)
                templates[cmask].append((pmask, M, perm, auts))
        pow4 = 4 ** np.arange(n1, dtype=np.int64)
        newlayer = {}
        for cmask, tlist in sorted(templates.items()):
            bufk, bufa, rows = [], [], 0
            for (pmask, M, perm, auts) in tlist:
                ch, amp = layer[pmask]
                ns = ch.shape[0]
                k = len(M)
                C, qn, wb = self.combos(k)
                # updated maxelt charges: ch[:,m] ADD p, for each p and each m in M
                CH4 = [np.stack([self.ADD[ch[:, m].astype(np.int64), p]
                                 for p in range(4)]) for m in M]
                WR = [self.CRATIO[:, ch[:, m].astype(np.int64)] for m in M]
                pvs = [np.array([pow4[a[perm[i]]] for i in range(n1)], dtype=np.int64)
                       for a in auts]
                others = [i for i in range(n) if i not in M]
                stat = [(ch[:, others].astype(np.int64) @ pv[others]) if others
                        else np.zeros(ns, np.int64) for pv in pvs]
                for ci in range(C.shape[0]):
                    w = np.full(ns, wb[ci], complex)
                    for t in range(k):
                        w = w * WR[t][C[ci, t]]
                    keymin = None
                    for ai, pv in enumerate(pvs):
                        kk = stat[ai] + qn[ci] * pv[n]
                        for t, m in enumerate(M):
                            kk = kk + CH4[t][C[ci, t]] * pv[m]
                        keymin = kk if keymin is None else np.minimum(keymin, kk)
                    bufk.append(keymin)
                    bufa.append(amp * w[:, None])
                    rows += ns
                    if rows >= COMPACT_ROWS:
                        uk, ua = self._merge(bufk, bufa)
                        bufk, bufa, rows = [uk], [ua], len(uk)
            uk, ua = self._merge(bufk, bufa)
            chn = ((uk[:, None] >> (2 * np.arange(n1))) & 3).astype(np.uint8)
            if on_child is not None:
                on_child(cmask, chn, ua)
            else:
                newlayer[cmask] = (chn, ua)
        return None if on_child is not None else newlayer

    @staticmethod
    def layer_count(layer):
        return sum(v[0].shape[0] for v in layer.values())

    @staticmethod
    def reseed_identity(layer):
        """replace amplitudes by the identity over this layer's sectors, in the
        canonical (mask, charge-key) order; returns (layer, basis list)."""
        basis = []
        for mask in sorted(layer):
            ch = layer[mask][0]
            for row in ch:
                basis.append((mask, tuple(int(x) for x in row)))
        d = len(basis)
        idx = {b: i for i, b in enumerate(basis)}
        out = {}
        for mask in sorted(layer):
            ch = layer[mask][0]
            amp = np.zeros((ch.shape[0], d), complex)
            for r, row in enumerate(ch):
                amp[r, idx[(mask, tuple(int(x) for x in row))]] = 1.0
            out[mask] = (ch, amp)
        return out, basis

    def seed_layer(self):
        """grow the empty seed to the single-element stage-1 layer."""
        return {0: (np.zeros((1, 1), np.uint8), np.ones((1, 1), complex))}

    def grow_counts(self, N):
        """sector count at each stage 2..N (diagnostic; no reseed)."""
        layer = self.seed_layer()
        counts = []
        for n in range(1, N):
            layer = self.step(layer, n)
            counts.append(self.layer_count(layer))
        return counts

    def kernel(self, N, base=2, return_layer_count=True):
        """effective kernel rho_base^(N): grow to `base`, reseed identity over
        the base sectors, grow to N, return (rho, stage-N sector count, basis)."""
        layer = self.seed_layer()
        for n in range(1, base):
            layer = self.step(layer, n)
        layer, basis = self.reseed_identity(layer)
        cnt = self.layer_count(layer)
        for n in range(base, N):
            layer = self.step(layer, n)
            cnt = self.layer_count(layer)
        rho = np.zeros((len(basis), len(basis)), complex)
        for (_, ua) in layer.values():
            rho += ua.conj().T @ ua
        rho = rho / np.trace(rho).real
        return (rho + rho.conj().T) / 2, cnt, basis

    def kernel_stream(self, N, base=2):
        """memory-streamed kernel: identical result to kernel(N, base) but the
        FINAL growth step is streamed (never materializes the whole stage-N
        layer). Use for the deep (~1e8-sector) horizons."""
        layer = self.seed_layer()
        for n in range(1, base):
            layer = self.step(layer, n)
        layer, basis = self.reseed_identity(layer)
        for n in range(base, N - 1):
            layer = self.step(layer, n)
        d = len(basis)
        rho = np.zeros((d, d), complex)
        cnt = [0]
        def acc(cmask, chn, ua):
            rho[:] += ua.conj().T @ ua
            cnt[0] += chn.shape[0]
        self.step(layer, N - 1, on_child=acc)
        rho = rho / np.trace(rho).real
        return (rho + rho.conj().T) / 2, cnt[0], basis


# ---------------------------------------------------------------- S3 machinery
S3 = list(itertools.permutations([1, 2, 3]))


def valmap_of(q):
    """S3 element q=(q1,q2,q3) as a value map on {0,1,2,3}: fixes 0."""
    return {0: 0, 1: q[0], 2: q[1], 3: q[2]}


def sperm_of(basis, valmap):
    """permutation on a kernel basis induced by applying `valmap` to every
    charge value and re-canonicalizing within the poset automorphisms, using
    the SAME minimal packed-key convention as fastdp (key = sum v<<2k)."""
    idx = {b: i for i, b in enumerate(basis)}

    def packed(t):
        return sum(v << (2 * k) for k, v in enumerate(t))

    out = []
    for (mask, ch) in basis:
        nlen = len(ch)
        _, _, auts = canon_poset(mask, nlen)
        mapped = tuple(valmap[q] for q in ch)
        best = min((tuple(mapped[a.index(k)] for k in range(nlen)) for a in auts),
                   key=packed)
        out.append(idx[(mask, best)])
    return np.array(out)


def s3_perm_matrices(basis):
    """the six S3 permutation matrices on the kernel basis."""
    mats = {}
    for q in S3:
        p = sperm_of(basis, valmap_of(q))
        P = np.zeros((len(basis), len(basis)))
        P[p, np.arange(len(basis))] = 1.0
        mats[q] = P
    return mats


# S3 conjugacy structure for isotypic projectors
#   classes: identity (1), transpositions (3), 3-cycles (2)
def _cls(q):
    # q is a permutation of (1,2,3); count fixed points
    fp = sum(1 for i, v in enumerate((1, 2, 3)) if q[i] == v)
    if fp == 3:
        return "e"
    if fp == 1:
        return "t"          # transposition
    return "c"              # 3-cycle


CHAR = {  # irrep characters by class
    "triv": {"e": 1, "t": 1, "c": 1},
    "sign": {"e": 1, "t": -1, "c": 1},
    "std":  {"e": 2, "t": 0, "c": -1},
}
DIMIRR = {"triv": 1, "sign": 1, "std": 2}


def isotypic_projectors(mats):
    """trivial/sign/standard isotypic projectors from the S3 rep `mats`."""
    d = next(iter(mats.values())).shape[0]
    proj = {}
    for irr, ch in CHAR.items():
        P = np.zeros((d, d))
        for q, M in mats.items():
            P = P + ch[_cls(q)] * M
        proj[irr] = (DIMIRR[irr] / 6.0) * P
    return proj


def analyze_kernel(rho, basis):
    """isotypic analysis of a real-symmetric kernel under the S3 value action.
    Returns dict with commutator, eigenvalues, isotypic assignment of each
    eigenvector, the standard-doublet eigenvalue and its degeneracy split, the
    top trivial eigenvalue, the relative margin (doublet - trivial_top), and
    top-2 mass."""
    mats = s3_perm_matrices(basis)
    comm = max(np.abs(rho @ M - M @ rho).max() for M in mats.values())
    proj = isotypic_projectors(mats)
    rr = np.asarray(rho)
    if np.abs(rr.imag).max() < 1e-12:      # Klein weights are real -> real spectrum/vectors
        rr = rr.real
    evals, vecs = np.linalg.eigh(rr)
    order = np.argsort(-evals)
    evals, vecs = evals[order], vecs[:, order]
    # isotypic weight of each eigenvector
    assign = []
    for j in range(len(evals)):
        v = vecs[:, j]
        w = {irr: float((v.conj() @ proj[irr] @ v).real) for irr in CHAR}
        assign.append(max(w, key=w.get))
    # standard-isotypic eigenvalues (should come in exactly degenerate pairs)
    std_vals = sorted((evals[j] for j in range(len(evals)) if assign[j] == "std"),
                      reverse=True)
    triv_vals = sorted((evals[j] for j in range(len(evals)) if assign[j] == "triv"),
                       reverse=True)
    sign_vals = sorted((evals[j] for j in range(len(evals)) if assign[j] == "sign"),
                       reverse=True)
    lam_d = std_vals[0] if std_vals else float("nan")
    lam_t = triv_vals[0] if triv_vals else float("nan")
    # degeneracy split of the leading standard doublet
    doublet_split = abs(std_vals[0] - std_vals[1]) if len(std_vals) >= 2 else float("nan")
    denom = max(lam_d, lam_t)
    margin = (lam_d - lam_t) / denom if denom > 0 else float("nan")
    top2 = float(evals[0] + evals[1])
    return dict(comm=comm, evals=evals, assign=assign, lam_doublet=lam_d,
                lam_triv=lam_t, doublet_split=doublet_split, margin=margin,
                top2_mass=top2, std_vals=std_vals, triv_vals=triv_vals,
                sign_vals=sign_vals, dim=len(evals))


# ---------------------------------------------------------------- config factory
def klein_config(name):
    """the three verified qsgc_flavor_qubit configurations."""
    if name == "C":     # covariant Klein-RS, S3-invariant positive weights
        import math
        BK, CK = math.exp(-1.1 / 2), math.exp(-0.7)
        return KleinEngine(AF=[1, BK, BK, BK], CF=[1, CK, CK, CK], originary=False)
    if name == "F":     # birth-flux + pairwise reads, signed
        b, c, s, p = -0.3, -0.2, 7.0, -1.5
        return KleinEngine(AF=[1, b, b, b], CF=[1, c, c, c],
                           UF=[1, s, s, s], GF=[1, p, p, p], originary=False)
    if name == "H":     # originary, optimized knobs
        b, c, s, p = -0.15, -0.1, 14.5, -1.5
        return KleinEngine(AF=[1, b, b, b], CF=[1, c, c, c],
                           UF=[1, s, s, s], GF=[1, p, p, p], originary=True)
    raise ValueError(name)
