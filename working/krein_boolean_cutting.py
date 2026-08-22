"""Cutting-plane search for a compatible metric positive on Boolean cylinder
coarse grainings.

All stage-12 subsets and all stage-23 singletons/pairs are permanent
constraints.  At each round, multi-start binary descent finds negative
stage-23 subsets; those exact indicator vectors are retained as differentiable
constraints in every later metric optimization.  Absence of a found cut is
evidence, not a copositivity proof.
"""

import argparse
from pathlib import Path
import sys

import numpy as np
import torch

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import working.krein_boolean_optimize as pairsearch
import working.krein_metric_feasibility as search


def subset_values(R, X):
    return torch.einsum("ki,ij,kj->k", X, R, X)


def descend(R, x):
    x = x.copy().astype(int)
    n = len(x)
    for _ in range(6 * n):
        field = R @ x
        sign = 1 - 2 * x
        delta = 2 * sign * field + np.diag(R)
        i = int(np.argmin(delta))
        if delta[i] >= -1e-13:
            break
        x[i] = 1 - x[i]
    return float(x @ R @ x), x


def find_negative_cuts(R, trials, seed, keep=12):
    rng = np.random.default_rng(seed)
    n = len(R)
    starts = [np.ones(n, dtype=int)]
    for p in (0.06, 0.12, 0.25, 0.5, 0.75, 0.9):
        starts.extend((rng.random(n) < p).astype(int)
                      for _ in range(max(1, trials // 6)))
    found = {}
    for x in starts:
        q, y = descend(R, x)
        if q < -1e-10:
            key = tuple(np.flatnonzero(y).tolist())
            found[key] = min(q, found.get(key, np.inf))
    return sorted(((q, k) for k, q in found.items()))[:keep]


def all_stage12_indicators():
    return np.array([[float(mask & (1 << i) != 0) for i in range(5)]
                     for mask in range(1, 1 << 5)])


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--rounds", type=int, default=6)
    parser.add_argument("--steps", type=int, default=70)
    parser.add_argument("--trials", type=int, default=3600)
    parser.add_argument("--lr", type=float, default=0.0025)
    parser.add_argument("--input", type=Path,
                        default=Path(__file__).with_name("krein_pair_witness.npz"))
    parser.add_argument("--save", type=Path,
                        default=Path(__file__).with_name("krein_cut_witness.npz"))
    args = parser.parse_args()

    model = search.DenseCone(20260818)
    pairsearch.initialize_from_witness(model, args.input)
    optimizer = torch.optim.Adam(model.parameters(), lr=args.lr)
    X12 = torch.tensor(all_stage12_indicators(), dtype=search.RDTYPE)
    cuts = []

    for outer in range(args.rounds):
        with torch.no_grad():
            H3 = model.metric()
            _, Q23 = pairsearch.grams(H3)
            R23 = Q23.real.cpu().numpy()
        new = find_negative_cuts(R23, args.trials, 20260818 + outer)
        existing = {tuple(np.flatnonzero(x).tolist()) for x in cuts}
        for q, idx in new:
            if idx not in existing:
                x = np.zeros(len(R23))
                x[list(idx)] = 1.0
                cuts.append(x)
                existing.add(idx)

        print("round %d: search worst=% .8e, new=%d, retained cuts=%d" %
              (outer + 1, new[0][0] if new else 0.0, len(new), len(cuts)))
        if not new:
            break

        Xcuts = torch.tensor(np.array(cuts), dtype=search.RDTYPE)
        for step in range(args.steps):
            optimizer.zero_grad()
            H3 = model.metric()
            Q12, Q23 = pairsearch.grams(H3)
            c12 = subset_values(Q12.real, X12)
            c23, _ = pairsearch.singleton_pair_constraints(Q23)
            ccuts = subset_values(Q23.real, Xcuts)
            c = torch.cat((c12, c23, ccuts))
            frac = step / max(args.steps - 1, 1)
            tau = 3e-3 * (1.5e-4 / 3e-3) ** frac
            soft_worst = -tau * torch.logsumexp(-c / tau, dim=0)
            loss = -soft_worst + 2e-6 * model.size_penalty()
            loss.backward()
            torch.nn.utils.clip_grad_norm_(model.parameters(), 10.0)
            optimizer.step()

        with torch.no_grad():
            H3 = model.metric()
            Q12, Q23 = pairsearch.grams(H3)
            c12 = subset_values(Q12.real, X12)
            c23, pairs = pairsearch.singleton_pair_constraints(Q23)
            ccuts = subset_values(Q23.real, Xcuts)
            print("  post-opt minima: stage12=% .3e atom/pair=% .3e cuts=% .3e" %
                  (float(c12.min()), float(c23.min()), float(ccuts.min())))

    with torch.no_grad():
        H3 = model.metric().cpu().numpy()
        Q12, Q23 = pairsearch.grams(torch.tensor(H3, dtype=search.DTYPE))
        q = np.concatenate((np.diag(Q12.cpu().numpy()).real,
                            np.diag(Q23.cpu().numpy()).real))
        R23 = Q23.real.cpu().numpy()
    audit = find_negative_cuts(R23, 4 * args.trials, 20260999, keep=20)
    eig = np.linalg.eigvalsh(H3)
    print("\nindependent-seed audit: %d negative local minima" % len(audit))
    if audit:
        print("  worst=% .10e on %s" % audit[0])
    print("metric condition %.3e; elementary min %.3e" %
          (eig.max() / eig.min(), q.min()))

    np.savez_compressed(args.save, H3=H3, q=q,
                        cuts=np.array(cuts), audit_count=len(audit),
                        audit_worst=(audit[0][0] if audit else 0.0))
    print("saved: %s" % args.save)
    if audit:
        print("NEGATIVITY MIGRATES: retained cuts were repaired, but new negative")
        print("Boolean subsets remain under an independent-seed search.")
    else:
        print("NO NEGATIVE SUBSET FOUND after cutting-plane repair.")
        print("This is not a proof of Boolean copositivity.")


if __name__ == "__main__":
    main()
