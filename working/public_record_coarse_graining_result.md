# Public-record-aware coarse-graining gate

## Verdict

The canonical public record removes the hidden-archive identifiability
degeneracy, but it does **not** generate a second selector equation.

The obstruction is now exact:

```text
lossless public composition       retains p and theta, but grows its alphabet;
post-induced CST renormalization  fixes every transitive-percolation p;
single-link closure               requires an extra, nonunique quotient read.
```

Thus scale/functorial consistency selects the architecture and functional form,
not the two remaining numerical constants.

## 1. Lossless public composition

For a block of `n` potential marked links, the minimal lossless public record is

```text
(r,H),
r = number of present links,
H = sum of their F_3^2 marks.
```

Its exact probability is

```text
P_n(r,H)
 = binom(n,r)(1-p)^(n-r)p^r kappa_theta^(*r)(H).
```

The count `r` is essential: `(r,H)=(0,0)` is absence, while `(r,H)=(1,0)`
is a present zero-decorated link. Composition is simply

```text
(r,H) + (s,K) = (r+s,H+K),
```

and is associative without a blocking convention.

For the exact control `(p,theta)=(2/5,1/3)`, direct path enumeration and the
closed formula agree exactly through block size six. All binary bracketings
with block sizes through three agree exactly, and all 24 `SL(2,3)` covariance
checks pass. The public outcome counts are

```text
n                         1   2   3   4   5   6
number of outcomes       10  19  28  37  46  55
```

or `1+9n` in general. Both parameters are recovered exactly at every size:

```text
p     = E[r]/n,
theta = P(H=0 | r=1).
```

The public parameter rank is therefore two. If `r` is unread, the total-mark
distribution is exactly the `n`-fold convolution of the nine-weight hidden
archive law. Its support remains the fixed nine Weyl directions, with exact
compression residual zero. This reproduces the earlier public-record versus
hidden-`M9` distinction:

```text
full public record:  rank 2 and growing classical count memory,
hidden M9 archive:   rank 1 and fixed coherent operator memory.
```

There is no canonical map back from the `1+9n` public outcomes to the original
ten outcomes. Such a map must decide what a block means as one effective link.

## 2. The established CST renormalization

The post-induced or "cosmic" CSG renormalization is

```text
M^N t_k = sum_(l=0)^N binom(N,l) t_(k+l).
```

For transitive percolation, `t_k=t^k`, hence

```text
M^N t_k = (1+t)^N t^k.
```

The common factor is projectively irrelevant, so every `t`, equivalently every
`p=t/(1+t)`, is fixed. Exact rational checks through `k=8` and post size six
have zero residual. A nonextremal two-atom moment mixture is changed, confirming
that the test is not tautological.

This agrees with the known classification: the transitive-percolation laws
form the full fixed line of the post-induced CSG map, rather than one isolated
fixed point. See Martin, O'Connor, Rideout and Sorkin,
[arXiv:gr-qc/0009063](https://arxiv.org/abs/gr-qc/0009063).

In our extremal shared-channel model, a post shifts the geometric ancestor
data but does not change the current newborn-star iid mark kernel. The edge law
`kappa_theta` is therefore unchanged as well. Within this model,

```text
(p,theta) -> (p,theta)
```

under the canonical CST map, giving selector rank zero on the two-parameter
family.

## 3. Forced one-link quotient controls

Two natural but inequivalent lossy reads expose the assumption cost.

For two links in series, an effective path exists only when both exist:

```text
p' = p^2,
theta' = F(theta).
```

For two links in parallel, an effective relation exists when either exists:

```text
p' = 2p-p^2,
theta' = [2p(1-p)theta+p^2 F(theta)]/p'.
```

Here additive mark composition gives

```text
F(theta) = theta^2 + (1-theta)^2/8,
F(theta)-theta = (theta-1)(9theta-1)/8.
```

Series blocking drives presence toward `p=0`; parallel blocking drives it
toward `p=1`. Their common primitive fixed point is

```text
(p,theta)=(1,1/9).
```

It has `p(1-theta)=8/9`, so it exactly matches the primitive idempotent hidden
archive found in the previous gate. But this is the dense/chain endpoint of
transitive percolation, obtained by erasing the public link count. It is not an
interior continuum selector.

An equal stochastic mixture of the series and parallel reads instead gives

```text
p'=p,
theta'=(1-p)theta+pF(theta).
```

Its primitive branch selects `theta=1/9` while leaving every `p` fixed. This is
mathematically clean but adds an equal-series/parallel weighting not supplied
by CST.

The different results from equally covariant local quotient reads prove that
single-link reclosure is a modelling decision, not a consequence of the
public record.

## Interpretation and next gate

This closes the kinematic selection route. The following ingredients now have
clear jobs:

```text
Bell causality + covariance       -> admissible CSG family,
exchangeability + extremality     -> transitive-percolation form,
incidence conservation            -> legitimate decorated sectors,
coherent M9 functor               -> finite quantum information retention,
public outcome resolution         -> separate identifiability of p and theta.
```

None fixes the numerical values. The known CST renormalization confirms why:
transitive percolation is a fixed **line**, and the iid decoration bias is an
independent fixed coordinate.

The next legitimate selector must therefore be dynamical rather than
kinematic: a dimensionless continuum or criticality observable sensitive to
`p`, followed by a test of whether conservation/archive coherence relates its
scale to `theta`. A promising minimal gate is finite-size scaling of ordering
fraction, height/width and interval abundances under transitive percolation,
testing whether any constant `p` has a scale-stable finite-dimensional regime
or whether a specific running `p(n)` is required.

## Reproduction

```text
python working/public_record_coarse_graining.py
```

Machine-readable output is in `working/public_record_coarse_graining.json`.

