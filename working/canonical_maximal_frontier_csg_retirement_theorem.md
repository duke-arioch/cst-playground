# Canonical maximal-frontier CSG retirement theorem

## Theorem

Let `C_n` be transitive-percolation causal-set growth with coupling
`0<p<=1`, and let

```text
K_n=|Max(C_n)|.
```

Then

```text
K_(n+1) = 1 + Binomial(K_n,1-p)
```

conditionally on `K_n`.  More explicitly,

```text
K_n = sum_(j=0)^(n-1) X_j,
X_j ~ Bernoulli((1-p)^j),
```

with independent `X_j`.  Consequently,

```text
E[K_n] = [1-(1-p)^n]/p,

Var(K_n)
 = [1-(1-p)^n]/p
   -[1-(1-p)^(2n)]/[p(2-p)].
```

For fixed positive `p`, the frontier converges to the Poisson-binomial law
with probability-generating function

```text
product_(j=0)^infinity [1+(z-1)(1-p)^j],
```

stationary moments

```text
E[K]=1/p,
Var(K)=(1-p)/[p(2-p)],
```

and one old maximal event retires per append on average.

## Proof

In transitive percolation the newborn directly selects each old event with
probability `p`, independently, and its causal precursor is the transitive
closure of that selection.  An old maximal event has no old descendant.  It
therefore lies in the new precursor if and only if it was directly selected.
Every unselected old maximum remains maximal and the newborn is maximal.  This
gives the conditional binomial recursion.

An event of age `j` remains maximal precisely when it escaped direct selection
at each of the `j` later births, with probability `(1-p)^j`.  The selection
coins for distinct events are independent, giving the Bernoulli sum, PGF, and
moments.  Summing the expected retired tips conditionally gives
`p E[K]=1` in stationarity.

The active set is an intrinsic function of the final partial order.  Removing
a tip from the active set does not delete its event, relations, decorations,
or quantum archive carrier.  Thus causal retirement is exactly an
active-eligibility change on immutable history.

## DGC and finite certificate

Aggregating direct selections that generate the same precursor `P` gives the
standard transitive-percolation transition

```text
Pr(P)=p^m(1-p)^(n-varpi),
```

where `varpi=|P|` and `m` is the number of maximal elements of `P`.  A complete
growth path has weight

```text
p^(number of Hasse links)
(1-p)^(number of incomparable pairs),
```

which depends only on the final causet.  The machine census audits 12,131
selection transitions on parent causets through five events, generates all
4,824 naturally labelled six-event causets, checks the DGC exponents on each,
and closes 376,292 disjoint append squares exactly.

## Conditional continuum corollary

The existing, independently tuned transitive-percolation trajectory has

```text
p(N) ~ [a log N+b]/N.
```

The theorem therefore predicts, without another fit,

```text
E[K_N] ~ N/[a log N+b].
```

The maximal frontier diverges but its fraction of the immutable archive tends
to zero.  This is a cross-observable consequence of the tuned trajectory, not
a new dimension selection and not a repair of its known interval-abundance
mismatch with Minkowski sprinklings.

## Separation from the fixed-width block model

In one canonical append, any number from zero through `K` of the current tips
can retire.  The earlier effective model selects one pair and appends filler
handles to restore fixed width.  Their transition supports differ.  Hence the
geometry coupling `p` cannot be identified with `1-q0` by any existing
contract.

The compatibility cone and mass-condensation endpoint remain valid theorems
inside the declared fixed-width block extension.  They are not the canonical
maximal-tip geometry of ordinary CST.  The fusion scale `q0` may instead
govern a cap record, quantum instrument, or additional backreaction channel.

## Open bridge

The theorem supplies geometry-to-status coupling: causal growth determines
which records are currently active.  It does not supply status-to-geometry
backreaction because `p` is independent of decorations and the cosmological
state.  The next problem is to classify decoration-dependent local
modifications of CSG precursor weights, using the maximal-frontier read, that
preserve Bell causality and discrete general covariance.

Machine certificate:
`support_canonical_maximal_frontier_csg_retirement_gate.py` and its
JSON/result artifacts.

