"""
z4core.py -- shared primitives for the Z_N causet / ledger verification suite.

Every script in this library imports its core physics objects from here, so that
the Cayley distance, the face amplitude, the charge cost, and the group Fourier
transform have a SINGLE definition across all of the papers' numerical claims.
(Previously each script redefined these, under five different names and with at
least one divergent default coupling -- a latent inconsistency this module removes.)

Conventions (Z_N, written additively):
  - word/Cayley metric        d(h) = min(h, N-h)
  - character                 chi_k(h) = i^{k h mod 4}     (Z4; the phase is a Z4 character)
  - face amplitude            a_beta(h) = e^{-beta d(h)/2} * i^{h mod 4}
  - charge cost               g_gamma(h) = e^{-gamma d(h)}
  - Fourier (Z4)              p_hat(k) = sum_h p(h) conj(chi_k(h))
  - dual coeffs (real, Z_N)   sum_h e^{-beta f(h)} cos(2 pi k h / N)   (for J-Hermitian real f)

Stdlib + (optionally) numpy only. No script-specific logic lives here.
"""
import math
import cmath
import sys

__all__ = [
    "d4", "word_metric", "chi", "fourier", "inv_fourier", "conv", "tilde",
    "face_amp", "charge_cost", "dual_real", "Checks",
]


# --------------------------------------------------------------------------
# group geometry
# --------------------------------------------------------------------------
def d4(h):
    """Cayley distance on Z4: min(h, 4-h), values (0,1,2,1)."""
    h %= 4
    return min(h, 4 - h)


def word_metric(n):
    """Cycle word metric on Z_n as a length-n list: [min(h, n-h)]."""
    return [min(h, n - h) for h in range(n)]


# --------------------------------------------------------------------------
# Z4 harmonic analysis
# --------------------------------------------------------------------------
def chi(k, h):
    """Z4 character chi_k(h) = i^{k h}."""
    return 1j ** ((k * h) % 4)


def fourier(p):
    """Z4 Fourier transform: p_hat(k) = sum_h p(h) conj(chi_k(h)). Returns length-4 list."""
    return [sum(p[h] * chi(k, h).conjugate() for h in range(4)) for k in range(4)]


def inv_fourier(P):
    """Inverse Z4 Fourier transform."""
    return [sum(P[k] * chi(k, h) for k in range(4)) / 4 for h in range(4)]


def conv(f, g, n=4):
    """Cyclic convolution on Z_n: (f * g)(h) = sum_u f(u) g(h-u)."""
    return [sum(f[u] * g[(h - u) % n] for u in range(n)) for h in range(n)]


def tilde(f, n=4):
    """Reflection-conjugate: f~(h) = conj(f(-h)); satisfies (a hat) of conv(m, m~) = |m_hat|^2."""
    return [f[(-h) % n].conjugate() for h in range(n)]


# --------------------------------------------------------------------------
# local weights
# --------------------------------------------------------------------------
def face_amp(h, beta=1.0, n=4):
    """Face amplitude a_beta(h) = e^{-beta d_n(h)/2} * i^{h mod 4}.

    The modulus uses the Z_n word metric; the phase is the Z4 character i^h
    (a quantized topological term) regardless of n -- which is precisely the
    object whose closure under sewing distinguishes n <= 4 (see cutpos_*).

    The phase is written as cmath.exp(i*pi*(h%4)/2) -- the exact form that
    generated the manuscript numbers. (The algebraically identical 1j**(h%4)
    differs at ~1e-16 and, through an ill-conditioned global-coupling control
    in dsg_pachner, would visibly move that one figure; we keep the original.)"""
    d = min(h % n, (n - h) % n)
    return math.exp(-beta * d / 2) * cmath.exp(1j * math.pi * (h % 4) / 2)


def charge_cost(h, gamma=0.7, n=4):
    """Soft charge cost g_gamma(h) = e^{-gamma d_n(h)} (a positive-definite vertex weight)."""
    d = min(h % n, (n - h) % n)
    return math.exp(-gamma * d)


def dual_real(f, beta, n):
    """Dual coefficients of e^{-beta f} on Z_n via the real (cosine) transform:
    [sum_h e^{-beta f(h)} cos(2 pi k h / n)]_k. Valid for J-Hermitian (symmetric) f."""
    return [sum(math.exp(-beta * f[h]) * math.cos(2 * math.pi * k * h / n) for h in range(n))
            for k in range(n)]


# --------------------------------------------------------------------------
# assertion / reporting harness (shared by every script in the suite)
# --------------------------------------------------------------------------
class Checks:
    """Accumulate named checks, print a uniform table, exit nonzero on any failure.

    Usage:
        chk = Checks("my script")
        chk.zero("residual exact", value)          # |value| < tol
        chk.near("commutator norm 1", v, 1.0)      # |value - target| < tol
        chk.greater("control fires", v, 0.005)     # value > threshold
        chk.is_true("flag holds", cond, detail)
        chk.finish()                               # prints table; sys.exit(1) on FAIL
    """

    def __init__(self, title=""):
        self.title = title
        self.rows = []

    def add(self, name, ok, detail=""):
        self.rows.append((name, bool(ok), str(detail)))
        return bool(ok)

    def zero(self, name, value, tol=1e-9):
        return self.add(name, abs(value) < tol, f"{value:.2e}")

    def near(self, name, value, target, tol=1e-9):
        return self.add(name, abs(value - target) < tol, f"{value:.6g} vs {target:g}")

    def greater(self, name, value, threshold, detail=None):
        return self.add(name, value > threshold, detail if detail is not None else f"{value:.4g} > {threshold:g}")

    def less(self, name, value, threshold, detail=None):
        return self.add(name, value < threshold, detail if detail is not None else f"{value:.4g} < {threshold:g}")

    def is_true(self, name, cond, detail=""):
        return self.add(name, bool(cond), detail or str(bool(cond)))

    def finish(self):
        print(f"\n{'claim':<52} {'measured':<22} status")
        print("-" * 84)
        ok = True
        for name, passed, detail in self.rows:
            print(f"{name:<52} {detail:<22} {'PASS' if passed else 'FAIL'}")
            ok = ok and passed
        print("-" * 84)
        if not ok:
            print("REGRESSION DETECTED")
            sys.exit(1)
        print("ALL CHECKS PASSED" + (f": {self.title}" if self.title else "") + ".")
