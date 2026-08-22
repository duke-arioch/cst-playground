"""Optimize a compatible dense terminal metric against all singleton and
two-event Boolean coarse-graining constraints at both CST growth stages.

This starts from the independently verified elementary-positive witness.  A
solution falsifies any claimed obstruction at Boolean degree two; failure is
only numerical evidence and is not promoted to a theorem.
"""

import argparse
from pathlib import Path
import sys

import numpy as np
import torch

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import working.krein_metric_feasibility as search


def event_gram(Gs, Gt, events):
    X = torch.linalg.inv(Gs)
    return torch.einsum("bc,eac,ad,fdb->ef",
                        X, events.conj(), Gt, events)


def grams(H3):
    H2 = search.TN23.mH @ H3 @ search.TN23
    H1 = search.TN12.mH @ H2 @ search.TN12
    G1, G2, G3 = H1 @ search.K1, H2 @ search.K2, H3 @ search.K3
    return (event_gram(G1, G2, search.A12),
            event_gram(G2, G3, search.A23))


def singleton_pair_constraints(Q):
    R = Q.real
    diag = torch.diagonal(R)
    ij = torch.triu_indices(len(R), len(R), offset=1)
    pairs = diag[ij[0]] + diag[ij[1]] + 2 * R[ij[0], ij[1]]
    return torch.cat((diag, pairs)), pairs


def initialize_from_witness(model, path):
    H3 = np.load(path)["H3"]
    U = search.U3.detach().cpu().numpy()
    hpms = U.conj().T @ H3 @ U
    d = search.base.d3
    hp = 0.5 * (hpms[:d, :d] + hpms[:d, :d].conj().T)
    hm = 0.5 * (hpms[d:, d:] + hpms[d:, d:].conj().T)
    lp, lm = np.linalg.cholesky(hp), np.linalg.cholesky(hm)
    with torch.no_grad():
        model.re_p.copy_(torch.tensor(lp.real, dtype=search.RDTYPE))
        model.im_p.copy_(torch.tensor(lp.imag, dtype=search.RDTYPE))
        model.re_m.copy_(torch.tensor(lm.real, dtype=search.RDTYPE))
        model.im_m.copy_(torch.tensor(lm.imag, dtype=search.RDTYPE))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--steps", type=int, default=180)
    parser.add_argument("--lr", type=float, default=0.003)
    parser.add_argument("--input", type=Path,
                        default=Path(__file__).with_name("krein_metric_witness.npz"))
    parser.add_argument("--save", type=Path,
                        default=Path(__file__).with_name("krein_pair_witness.npz"))
    args = parser.parse_args()

    model = search.DenseCone(20260817)
    initialize_from_witness(model, args.input)
    optimizer = torch.optim.Adam(model.parameters(), lr=args.lr)
    best = None
    best_feasible = None

    print("All-singleton/all-pair compatible-metric search")
    for step in range(args.steps + 1):
        optimizer.zero_grad()
        H3 = model.metric()
        Q12, Q23 = grams(H3)
        c12, p12 = singleton_pair_constraints(Q12)
        c23, p23 = singleton_pair_constraints(Q23)
        constraints = torch.cat((c12, c23))
        frac = step / max(args.steps, 1)
        tau = 4e-3 * (1e-4 / 4e-3) ** frac
        soft_worst = -tau * torch.logsumexp(-constraints / tau, dim=0)
        loss = -soft_worst + 2e-6 * model.size_penalty()

        if step < args.steps:
            loss.backward()
            torch.nn.utils.clip_grad_norm_(model.parameters(), 10.0)
            optimizer.step()

        cn = constraints.detach().cpu().numpy()
        qn = np.concatenate((np.diag(Q12.detach().cpu().numpy()).real,
                             np.diag(Q23.detach().cpu().numpy()).real))
        pn = np.concatenate((p12.detach().cpu().numpy(),
                             p23.detach().cpu().numpy()))
        Hn = H3.detach().cpu().numpy()
        eig = np.linalg.eigvalsh(Hn)
        condition = float(eig.max() / eig.min())
        record = (float(cn.min()), float(qn.min()), float(pn.min()),
                  Hn, qn.copy(), step, condition)
        if best is None or record[0] > best[0]:
            best = record
        if record[0] > 1e-8 and (best_feasible is None or condition < best_feasible[6]):
            best_feasible = record

        if step % max(1, args.steps // 12) == 0 or step == args.steps:
            print("  step %4d  worst all=% .8e  atom=% .8e  pair=% .8e  neg=%d" %
                  (step, cn.min(), qn.min(), pn.min(), int(np.sum(cn < -1e-9))))

    chosen = best_feasible if best_feasible is not None else best
    worst, atom, pair, H3, q, step, condition = chosen
    eig = np.linalg.eigvalsh(H3)
    label = "best-conditioned feasible" if best_feasible is not None else "best margin"
    print("\n%s step %d: worst=% .10e, atom=% .10e, pair=% .10e" %
          (label, step, worst, atom, pair))
    print("H3 eigenvalue range [%.3e, %.3e], condition %.3e" %
          (eig.min(), eig.max(), condition))

    if worst > 1e-8:
        np.savez_compressed(args.save, H3=H3, q=q, worst=worst,
                            atom_min=atom, pair_min=pair, step=step)
        print("FALSIFIED AT DEGREE TWO: every atom and pair is positive.")
        print("saved witness: %s" % args.save)
    else:
        print("NOT FALSIFIED: no all-pair-positive metric was found.")
        print("This is a search result, not an infeasibility proof.")


if __name__ == "__main__":
    main()
