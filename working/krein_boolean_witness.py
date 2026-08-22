"""Independent verification and Boolean coarse-graining tests for the
compatible terminal-metric witness in ``krein_metric_witness.npz``.

The elementary event test is deliberately separated from the optimizer.  It
recomputes the metric tower and all generalized Born Gram matrices with NumPy,
then probes the Boolean cylinder algebra stage by stage.
"""

import argparse
import contextlib
import io
from pathlib import Path
import sys

import numpy as np
from scipy.optimize import Bounds, LinearConstraint, milp
from scipy.sparse import coo_matrix


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
with contextlib.redirect_stdout(io.StringIO()):
    import working.krein_rs_actual as base


FAILS = []


def check(tag, ok, detail=""):
    print("%s %-72s %s" % ("PASS" if ok else "FAIL", tag, detail))
    if not ok:
        FAILS.append(tag)


def event_gram(Hs, ks, Ht, kt, matrices):
    Gs, Gt = Hs @ ks, Ht @ kt
    X = np.linalg.inv(Gs)
    events = [base.nambu(M) for M in matrices]
    n = len(events)
    Q = np.empty((n, n), dtype=complex)
    for i, A in enumerate(events):
        for j, B in enumerate(events):
            Q[i, j] = np.trace(X @ A.conj().T @ Gt @ B)
    return Q


def subset_value(R, indices):
    x = np.zeros(R.shape[0])
    x[list(indices)] = 1.0
    return float(x @ R @ x)


def best_pair(R):
    best = (np.inf, None)
    for i in range(len(R)):
        for j in range(i + 1, len(R)):
            q = R[i, i] + R[j, j] + 2 * R[i, j]
            if q < best[0]:
                best = (float(q), (i, j))
    return best


def local_binary_search(R, trials=4000, seed=20260815):
    """Multi-start one-bit descent for a negative Boolean witness."""
    rng = np.random.default_rng(seed)
    n = len(R)
    best_q, best_x = np.inf, None
    starts = [np.zeros(n, dtype=int), np.ones(n, dtype=int)]
    starts += [(rng.random(n) < p).astype(int)
               for p in (0.08, 0.2, 0.5, 0.8)
               for _ in range(trials // 4)]
    for x in starts:
        q = float(x @ R @ x)
        for _ in range(4 * n):
            field = R @ x
            # Exact change under x_i -> 1-x_i.
            sign = 1 - 2 * x
            delta = 2 * sign * field + R.diagonal()
            i = int(np.argmin(delta))
            if delta[i] >= -1e-13:
                break
            x[i] = 1 - x[i]
            q += float(delta[i])
        q = float(x @ R @ x)
        if q < best_q:
            best_q, best_x = q, x.copy()
    return best_q, tuple(np.flatnonzero(best_x).tolist())


def exhaustive(R):
    best = (np.inf, ())
    for mask in range(1 << len(R)):
        idx = tuple(i for i in range(len(R)) if mask & (1 << i))
        q = subset_value(R, idx)
        if q < best[0]:
            best = (q, idx)
    return best


def exact_boolean_milp(R, time_limit=180.0):
    """Globally minimize x^T R x over nonempty binary x by McCormick MILP."""
    n = len(R)
    pairs = [(i, j) for i in range(n) for j in range(i + 1, n)]
    nv = n + len(pairs)
    c = np.zeros(nv)
    c[:n] = np.diag(R)
    for k, (i, j) in enumerate(pairs):
        c[n + k] = 2 * R[i, j]

    rows, cols, vals, lower, upper = [], [], [], [], []

    def add(coeffs, lo, hi):
        row = len(lower)
        for col, val in coeffs:
            rows.append(row)
            cols.append(col)
            vals.append(val)
        lower.append(lo)
        upper.append(hi)

    for k, (i, j) in enumerate(pairs):
        y = n + k
        add(((y, 1.0), (i, -1.0)), -np.inf, 0.0)  # y <= x_i
        add(((y, 1.0), (j, -1.0)), -np.inf, 0.0)  # y <= x_j
        add(((i, 1.0), (j, 1.0), (y, -1.0)), -np.inf, 1.0)
    add(tuple((i, 1.0) for i in range(n)), 1.0, np.inf)  # nonempty

    A = coo_matrix((vals, (rows, cols)), shape=(len(lower), nv)).tocsr()
    integrality = np.zeros(nv)
    integrality[:n] = 1
    result = milp(c, integrality=integrality,
                  bounds=Bounds(np.zeros(nv), np.ones(nv)),
                  constraints=LinearConstraint(A, lower, upper),
                  options={"time_limit": time_limit, "mip_rel_gap": 1e-10})
    subset = () if result.x is None else tuple(np.flatnonzero(result.x[:n] > 0.5))
    return result, subset


def conjugate_partner_indices(matrices, kin, kout):
    events = [base.nambu(M) for M in matrices]
    partners = []
    for A in events:
        target = kout @ A @ kin
        distances = [np.max(np.abs(target - B)) for B in events]
        j = int(np.argmin(distances))
        if distances[j] > 2e-12:
            raise AssertionError("event set not closed under charge conjugation")
        partners.append(j)
    return partners


def paired_gram(Q, partners):
    orbits, seen = [], set()
    for i, j in enumerate(partners):
        if i not in seen:
            orbit = sorted({i, j})
            orbits.append(orbit)
            seen.update(orbit)
    C = np.zeros((len(Q), len(orbits)))
    for a, orbit in enumerate(orbits):
        C[orbit, a] = 1.0
    return C.T @ Q @ C, orbits


def describe23(i):
    M = base.dsg.Ms23[i]
    row, col = (int(x[0]) for x in np.nonzero(M))
    return ("#%d: %s -> %s, weight=%s" %
            (i, base.S2[col][1], base.S3[row][1],
             np.array2string(np.array(M[row, col]), precision=5)))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("witness", nargs="?", type=Path,
                        default=Path(__file__).with_name("krein_metric_witness.npz"))
    parser.add_argument("--milp", action="store_true",
                        help="globally certify the stage-23 Boolean minimum")
    args = parser.parse_args()
    witness_path = args.witness
    data = np.load(witness_path)
    H3 = data["H3"]
    H2 = base.TN23.conj().T @ H3 @ base.TN23
    H1 = base.TN12.conj().T @ H2 @ base.TN12

    herm = np.max(np.abs(H3 - H3.conj().T))
    parity = np.max(np.abs(H3 @ base.k3 - base.k3 @ H3))
    mineigs = [np.linalg.eigvalsh(H).min() for H in (H1, H2, H3)]
    conds = [np.linalg.cond(H) for H in (H1, H2, H3)]
    check("A1 witness is Hermitian and charge-conjugation compatible",
          max(herm, parity) < 2e-12,
          "residual %.3e" % max(herm, parity))
    check("A2 complete pullback metric tower is positive definite",
          min(mineigs) > 1e-9,
          "min eigs " + ", ".join("%.3e" % x for x in mineigs))

    Q12 = event_gram(H1, base.k1, H2, base.k2, base.Ms12)
    Q23 = event_gram(H2, base.k2, H3, base.k3, base.dsg.Ms23)
    herm_q = max(np.max(np.abs(Q12 - Q12.conj().T)),
                 np.max(np.abs(Q23 - Q23.conj().T)))
    q = np.concatenate((Q12.diagonal().real, Q23.diagonal().real))
    check("B1 independently recomputed event Gram matrices are Hermitian",
          herm_q < 2e-10, "residual %.3e" % herm_q)
    check("B2 all 66 elementary cylinder events are strictly positive",
          q.min() > 1e-8,
          "min %.6e; metric conds %s" %
          (q.min(), ", ".join("%.2e" % x for x in conds)))
    check("B3 saved optimizer values reproduce independently",
          np.max(np.abs(q - data["q"])) < 2e-9,
          "max residual %.3e" % np.max(np.abs(q - data["q"])))

    R12, R23 = Q12.real, Q23.real
    exact12 = exhaustive(R12)
    pair12, pair23 = best_pair(R12), best_pair(R23)
    search23 = local_binary_search(R23)
    print("\nBoolean coarse-graining diagnostics")
    print("  stage 12 exact minimum: %.8e on %s" % exact12)
    print("  stage 12 best pair:     %.8e on %s" % pair12)
    print("  stage 23 best pair:     %.8e on %s" % pair23)
    if pair23[1] is not None:
        print("    " + describe23(pair23[1][0]))
        print("    " + describe23(pair23[1][1]))
    print("  stage 23 local search:  %.8e on %s" % search23)

    # The paired subalgebra is positive for arbitrary complex coefficients iff
    # its Hermitian Gram matrix is PSD.  This is stronger than Boolean tests.
    p12 = conjugate_partner_indices(base.Ms12, base.k1, base.k2)
    p23 = conjugate_partner_indices(base.dsg.Ms23, base.k2, base.k3)
    PQ12, orbits12 = paired_gram(Q12, p12)
    PQ23, orbits23 = paired_gram(Q23, p23)
    peigs = (np.linalg.eigvalsh(PQ12).min(),
             np.linalg.eigvalsh(PQ23).min())
    check("C1 charge-conjugation-paired linear event algebra is PSD",
          min(peigs) > -2e-9,
          "min Gram eigs %.3e, %.3e; orbit counts %d,%d" %
          (peigs[0], peigs[1], len(orbits12), len(orbits23)))

    milp_certified = False
    if args.milp:
        print("\nRunning exact stage-23 Boolean MILP...")
        result, subset = exact_boolean_milp(R23)
        gap = getattr(result, "mip_gap", np.nan)
        bound = getattr(result, "mip_dual_bound", np.nan)
        check("C2 global nonempty Boolean minimum certified by MILP",
              result.success and result.fun >= -1e-9 and bound >= -1e-9,
              "min %.8e; bound %.8e; gap %.3e; subset %s" %
              (result.fun, bound, gap, subset))
        milp_certified = result.success and result.fun >= -1e-9 and bound >= -1e-9

    full_boolean_ok = exact12[0] >= -1e-9 and search23[0] >= -1e-9
    if milp_certified:
        print("\nFINITE BOOLEAN CERTIFICATE: exhaustive stage 12 plus the zero-gap")
        print("stage-23 MILP prove every nonempty cylinder subset is positive.")
    elif full_boolean_ok:
        print("\nNo negative Boolean subset was found.  Stage 12 is exhaustive;")
        print("stage 23 remains a finite QUBO search, not a proof of copositivity.")
    else:
        print("\nBOOLEAN WITNESS: elementary positivity does not extend to the full")
        print("cylinder algebra for this metric; the subset above has negative weight.")

    if FAILS:
        print("\n%d CHECK(S) FAILED: %s" % (len(FAILS), FAILS))
        raise SystemExit(1)
    print("\nALL WITNESS IDENTITIES PASSED")


if __name__ == "__main__":
    main()
