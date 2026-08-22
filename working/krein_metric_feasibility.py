"""
Search the complete compatible terminal-metric cone for a metric that makes
all 66 actual decorated Rideout--Sorkin elementary events nonnegative.

This is a falsification search, not by itself an infeasibility proof.  The
terminal metric is parameterized in the +/- eigenspaces of the derived Nambu
charge-conjugation parity.  Dense mode uses independent complex Cholesky
factors and therefore covers every strictly positive metric commuting with
parity.  Diagonal mode is a fast 82-parameter subcone diagnostic.

The objective maximizes a smooth approximation to the worst generalized Born
quadratic.  A nonnegative true minimum is a constructive counterexample to
the proposed event-algebra obstruction.
"""

import argparse
import contextlib
import io
from pathlib import Path
import sys

import numpy as np
import torch


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

# Reuse the already regression-tested reconstruction.  Its output is hidden,
# but all of its assertions execute before the search begins.
with contextlib.redirect_stdout(io.StringIO()):
    import working.krein_rs_actual as base


DTYPE = torch.complex128
RDTYPE = torch.float64
DEVICE = torch.device("cpu")


def ct(a):
    return torch.as_tensor(a, dtype=DTYPE, device=DEVICE)


def parity_eigenbasis(P):
    """Columns span the + and - eigenspaces of [[0,P],[P,0]]."""
    d = P.shape[0]
    eye = np.eye(d)
    return np.block([[eye, eye], [P, -P]]) / np.sqrt(2.0)


U3 = ct(parity_eigenbasis(base.P3))
TN12, TN23 = ct(base.TN12), ct(base.TN23)
K1, K2, K3 = ct(base.k1), ct(base.k2), ct(base.k3)
A12 = torch.stack([ct(base.nambu(M)) for M in base.Ms12])
A23 = torch.stack([ct(base.nambu(M)) for M in base.dsg.Ms23])


def batch_prob(Gs, Gt, events):
    """tr(Gs^-1 A^H Gt A), batched over rectangular event matrices."""
    invs = torch.linalg.inv(Gs)
    gram = events.mH @ Gt @ events
    return torch.einsum("ij,eji->e", invs, gram).real


def probabilities(H3):
    H2 = TN23.mH @ H3 @ TN23
    H1 = TN12.mH @ H2 @ TN12
    G1, G2, G3 = H1 @ K1, H2 @ K2, H3 @ K3
    return torch.cat((batch_prob(G1, G2, A12),
                      batch_prob(G2, G3, A23)))


class DiagonalCone(torch.nn.Module):
    def __init__(self, seed):
        super().__init__()
        rng = np.random.default_rng(seed)
        x = 0.02 * rng.standard_normal(2 * base.d3)
        self.log_weights = torch.nn.Parameter(
            torch.tensor(x, dtype=RDTYPE, device=DEVICE))

    def metric(self):
        x = self.log_weights - self.log_weights.mean()
        h = torch.diag(torch.exp(x)).to(DTYPE)
        return U3 @ h @ U3.mH

    def size_penalty(self):
        x = self.log_weights - self.log_weights.mean()
        return torch.mean(x * x)


class DenseCone(torch.nn.Module):
    def __init__(self, seed):
        super().__init__()
        rng = np.random.default_rng(seed)
        d = base.d3
        # Identity plus a small dense perturbation breaks permutation symmetry.
        re_p = 0.003 * rng.standard_normal((d, d))
        im_p = 0.003 * rng.standard_normal((d, d))
        re_m = 0.003 * rng.standard_normal((d, d))
        im_m = 0.003 * rng.standard_normal((d, d))
        re_p += np.eye(d)
        re_m += np.eye(d)
        self.re_p = torch.nn.Parameter(torch.tensor(re_p, dtype=RDTYPE))
        self.im_p = torch.nn.Parameter(torch.tensor(im_p, dtype=RDTYPE))
        self.re_m = torch.nn.Parameter(torch.tensor(re_m, dtype=RDTYPE))
        self.im_m = torch.nn.Parameter(torch.tensor(im_m, dtype=RDTYPE))

    @staticmethod
    def factor(re, im):
        # A full factor LL^H covers the positive cone; an epsilon prevents a
        # numerical boundary singularity without imposing a meaningful scale.
        return torch.complex(re, im)

    def metric(self):
        lp = self.factor(self.re_p, self.im_p)
        lm = self.factor(self.re_m, self.im_m)
        hp = lp @ lp.mH + 1e-8 * torch.eye(base.d3, dtype=DTYPE)
        hm = lm @ lm.mH + 1e-8 * torch.eye(base.d3, dtype=DTYPE)
        # Remove the irrelevant common positive scale.
        scale = (torch.trace(hp).real + torch.trace(hm).real) / (2 * base.d3)
        hpm = torch.block_diag(hp / scale, hm / scale)
        return U3 @ hpm @ U3.mH

    def size_penalty(self):
        # Weak gauge fixing only; feasibility is controlled by the probabilities.
        hp0 = self.re_p - torch.eye(base.d3, dtype=RDTYPE)
        hm0 = self.re_m - torch.eye(base.d3, dtype=RDTYPE)
        return 1e-4 * (torch.mean(hp0 * hp0 + self.im_p * self.im_p)
                       + torch.mean(hm0 * hm0 + self.im_m * self.im_m))


def optimize(mode, seed, steps, learning_rate):
    model = DiagonalCone(seed) if mode == "diagonal" else DenseCone(seed)
    optimizer = torch.optim.Adam(model.parameters(), lr=learning_rate)
    best = None
    best_feasible = None

    for step in range(steps + 1):
        optimizer.zero_grad()
        H3 = model.metric()
        q = probabilities(H3)

        # Anneal the soft minimum so early iterations see several competing
        # constraints and late iterations approach the true worst event.
        frac = step / max(steps, 1)
        tau = 5e-3 * (2e-4 / 5e-3) ** frac
        soft_worst = -tau * torch.logsumexp(-q / tau, dim=0)
        loss = -soft_worst + 2e-6 * model.size_penalty()

        if step < steps:
            loss.backward()
            torch.nn.utils.clip_grad_norm_(model.parameters(), 10.0)
            optimizer.step()

        qn = q.detach().cpu().numpy()
        Hn = H3.detach().cpu().numpy()
        eig = np.linalg.eigvalsh(Hn)
        cond = float(eig.max() / eig.min())
        record = (float(qn.min()), qn.copy(), Hn, cond, step)
        if best is None or record[0] > best[0]:
            best = record
        if record[0] > 1e-8 and (best_feasible is None or cond < best_feasible[3]):
            best_feasible = record

        if step % max(1, steps // 10) == 0 or step == steps:
            neg = int(np.sum(qn < -1e-9))
            print("  step %4d  true min=% .8e  negative=%2d  soft min=% .8e" %
                  (step, qn.min(), neg, float(soft_worst.detach())))

    return best, best_feasible


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--mode", choices=("diagonal", "dense"),
                        default="diagonal")
    parser.add_argument("--steps", type=int, default=400)
    parser.add_argument("--starts", type=int, default=3)
    parser.add_argument("--lr", type=float, default=None)
    parser.add_argument("--save", type=Path, default=None,
                        help="save the best feasible witness as a NumPy archive")
    args = parser.parse_args()
    lr = args.lr if args.lr is not None else (0.04 if args.mode == "diagonal" else 0.006)

    overall = None
    feasible = None
    print("Compatible terminal-metric falsification search")
    print("  mode=%s, starts=%d, steps=%d, lr=%g" %
          (args.mode, args.starts, args.steps, lr))
    for start in range(args.starts):
        print("\nstart %d" % (start + 1))
        result, candidate = optimize(args.mode, 20260815 + start, args.steps, lr)
        if overall is None or result[0] > overall[0]:
            overall = result
        if candidate is not None and (feasible is None or candidate[3] < feasible[3]):
            feasible = candidate

    chosen = feasible if feasible is not None else overall
    worst, q, H3, condition, chosen_step = chosen
    order = np.argsort(q)[:10]
    label = "BEST-CONDITIONED FEASIBLE WITNESS" if feasible is not None else "BEST TRUE MINIMUM FOUND"
    print("\n%s: worst q = %.10e" % (label, worst))
    print("negative events at best point: %d" % int(np.sum(q < -1e-9)))
    print("ten tightest event constraints:")
    for i in order:
        print("  #%02d  q=% .10e  stage=%d" %
              (i, q[i], base.stage_tags[i]))
    print("terminal metric eigenvalue range: [%.3e, %.3e]" %
          (np.linalg.eigvalsh(H3).min(), np.linalg.eigvalsh(H3).max()))
    print("terminal metric condition number: %.3e (step %d)" %
          (condition, chosen_step))

    if worst >= -1e-8:
        print("\nFALSIFIED: a compatible metric with all event weights nonnegative was found.")
        if args.save is not None:
            args.save.parent.mkdir(parents=True, exist_ok=True)
            np.savez_compressed(args.save, H3=H3, q=q,
                                mode=args.mode, condition=condition,
                                worst=worst, step=chosen_step)
            print("saved witness: %s" % args.save)
    else:
        print("\nNOT FALSIFIED by this search.  This is numerical evidence, not an")
        print("infeasibility certificate; a global proof still requires an analytic")
        print("inequality or a rigorously dualized formulation.")


if __name__ == "__main__":
    main()
