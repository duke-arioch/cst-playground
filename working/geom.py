"""
geom.py -- geometry estimators (Myrheim-Meyer dimension, ordering fraction,
height) directly from an n-poset bitmask (bit i*n+j set iff i precedes j,
transitively closed -- fastdp.py's convention).
"""
import math

def relation_count(mask, n):
    """R = number of related (comparable, ordered) pairs = popcount(mask)."""
    return bin(mask).count("1")

def ordering_fraction(mask, n):
    """r = 2R / (n(n-1)) -- Myrheim-Meyer ordering fraction."""
    if n < 2:
        return float("nan")
    R = relation_count(mask, n)
    return 2.0 * R / (n * (n - 1))

def height(mask, n):
    """longest chain length (# elements), via memoized DP on the precedes-DAG."""
    memo = {}
    def rank(x):
        if x in memo:
            return memo[x]
        preds = [i for i in range(n) if i != x and (mask >> (i * n + x)) & 1]
        r = 1 + max((rank(i) for i in preds), default=0)
        memo[x] = r
        return r
    return max(rank(x) for x in range(n)) if n > 0 else 0

# ---------------------------------------------------------------- MM dimension
# Myrheim-Meyer relation (flat-spacetime causal-set convention, e.g.
# Myrheim 1978 / Meyer 1988 / Reid gr-qc/0207103 eq. (1) up to normalization
# -- see note below): the expected ordering fraction of N points sprinkled
# in a d-dim causal diamond as N -> infinity is
#   r(d) = Gamma(d+1) Gamma(d/2) / (2 Gamma(3d/2)).
# NORMALIZATION NOTE: some secondary sources quote a "4" in the denominator
# instead of "2". We use "2" here because it is the constant PINNED by two
# independent, unambiguous checks: (i) r(1) must equal 1 exactly (a 1-dim
# causal diamond is a chain: every pair of sprinkled points is timelike
# separated, so ALL pairs are related) -- Gamma(2)Gamma(0.5)/(C*Gamma(1.5))
# = 1 forces C=2, not 4; (ii) a direct first-principles check in d=2: in null
# coordinates (u,v) a 2D causal diamond is exactly a rectangle and x<y iff
# BOTH u_x<u_y and v_x<v_y, so for iid uniform points P(comparable) =
# P(u1<u2,v1<v2) + P(u1>u2,v1>v2) = 1/4+1/4 = 1/2 = r(2), which again forces
# C=2 (C=4 would give r(2)=1/4, contradicting this direct calculation). We
# flag this explicitly since a wrong constant silently produces a systematic
# offset in every reported MM-dim number; r is inverted numerically (r is
# monotonic decreasing in d on d >= 1, with r(1) = 1 for a chain). Finite-n
# causet classes are NOT sprinkled ensembles, so "MM-dim" here is a shape
# descriptor (the d whose infinite-N sprinkling expectation matches this
# class's r), not a claim of actual dimensionality at n=4,5 -- reported
# alongside the raw ordering fraction r for exactly this reason (E2 is the
# more trustworthy number at these tiny n; MM-dim is included per spec).

def _mm_f(d):
    return math.exp(math.lgamma(d + 1) + math.lgamma(d / 2.0)
                     - math.log(2.0) - math.lgamma(1.5 * d))

def mm_dimension(r, lo=1.0, hi=60.0, iters=100):
    """invert r(d) = f(d) for d, given ordering fraction r in (0, 1].
    r=1 -> d=1 (chain) exactly; r<=0 -> +inf (antichain / no relations)."""
    if r >= 1.0 - 1e-15:
        return 1.0
    if r <= 0.0:
        return float("inf")
    while _mm_f(hi) > r and hi < 1e5:
        hi *= 2.0
    if _mm_f(hi) > r:
        return float("inf")
    a, b = lo, hi
    fa = _mm_f(a)
    assert fa >= r - 1e-12, f"bisection bracket invalid: f({a})={fa} < r={r}"
    for _ in range(iters):
        m = 0.5 * (a + b)
        if _mm_f(m) > r:
            a = m
        else:
            b = m
    return 0.5 * (a + b)
