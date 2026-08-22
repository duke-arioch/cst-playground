# Identity-boundary phase gate

## Question

Although uniform projective contraction fails, does the distinguished free
terminal condition `h_N=1` converge toward a nontrivial decorated growth law?

The observable is the exact first-birth cylinder law after summing every legal
future completion to horizon `N`.

## Exact horizon-six method

The stage-five state space was not enumerated or truncated. Decoration sums for
one precursor ideal were reduced exactly to a nine-state group convolution,
and two future layers were accumulated over all `1,206,475` raw stage-four
events. The fast strength formula agrees with direct event enumeration on the
validation census to `5.95e-12` absolute residual.

The analytical reason to expect drift is already present at stage two:

```text
two-event antichain raw next births     100
two-event chain raw next births          19
```

Fewer old relations allow more order ideals. Zero decorations inject the chain
events into corresponding antichain events, while the additional antichain
ideals supply strictly more positive future weight. This identifies future-
branch entropy as the null explanation before extrapolation.

## First-birth law

| horizon | unlinked | neutral linked | nonneutral linked | total linked | unlinked/linked odds |
|---:|---:|---:|---:|---:|---:|
| 2 | 0.46255 | 0.46255 | 0.07490 | 0.53745 | 0.86063 |
| 3 | 0.53883 | 0.37354 | 0.08762 | 0.46117 | 1.16842 |
| 4 | 0.59461 | 0.29781 | 0.10758 | 0.40539 | 1.46674 |
| 5 | 0.63888 | 0.23128 | 0.12984 | 0.36112 | 1.76918 |
| 6 | 0.67645 | 0.17420 | 0.14934 | 0.32355 | 2.09075 |

Every additional exact horizon moves probability from linked to unlinked
growth. There is no reversal or plateau through horizon six.

The odds increments are

```text
0.30778, 0.29833, 0.30244, 0.32157.
```

A linear fit gives

```text
odds(N) = 0.24674 + 0.30610 N,
R^2 = 0.999836,
maximum odds residual = 0.00807.
```

If that finite-size law persists, total linked probability decays roughly as
`1/N` and the identity-boundary limit is edgeless. This is a diagnostic
extrapolation, not an asymptotic proof.

The more direct future-weight ratio between the two-event antichain and neutral
chain is

```text
1.000, 1.443, 1.997, 2.762, 3.883.
```

The decoration sector is not simply disappearing first. At horizon six,
nonneutral marks already constitute about `46.2%` of the remaining linked
probability. What is being suppressed is causal linking itself; decorated
structure remains active conditionally on a link.

## Decision

```text
exact horizon-six free-boundary sum             PASS
monotone unlinked drift                         YES, horizons 2--6
nontrivial free-boundary plateau                NOT OBSERVED
infinite edgeless limit                         STRONGLY INDICATED, NOT PROVED
identity boundary as viable intrinsic selector REJECT AT CURRENT GATE
finite-horizon harmonic family                  STILL EXACT
```

The current raw amplitude plus `h_N=1` therefore does not explain a universe
with persistent causal structure. It preferentially counts the vastly larger
future branching available to less-related stems.

## What this eliminates—and what it does not

This eliminates the final normalization-only rescue of the present raw growth
law:

- local normalization breaks fine sewing;
- all-event scalar normalization is charge dependent;
- harmonic normalization works but requires a future state;
- uniform future-state forgetting fails; and
- the canonical identity future state drifts toward unlinked growth.

It does **not** eliminate decorated conservation, the incidence amplitude
cocycle, the finite-horizon harmonic construction, or the S&S escape. The
failure lies in dynamical selection of geometry, not in the kinematic carrier.

## Narrowed next step: a critical Bell-local geometry counterweight

The accumulated work has already classified the allowed positive Bell-local
geometric weights by the CSG variables `(varpi,m)`. That gives a principled
next test rather than an arbitrary new parameter.

Use the transitive-percolation control

```text
lambda_t(varpi,m) = t^m (1+t)^(varpi-m)
```

at the **amplitude** level through `sqrt(lambda_t)`, multiplied by the existing
decorated cocycle. Classical CSG covariance implies that its path products are
independent of natural labeling; this must still be explicitly rechecked after
coupling to decorations.

Then scan `t` for a critical point where the identity-boundary unlinked odds
stop running toward either extreme. The gates are:

1. raw fine decorated sewing remains exact;
2. harmonic completeness and positivity remain exact;
3. the horizon drift crosses from unlinked to linked dominance; and
4. a nontrivial fixed cylinder law appears without a chosen future boundary.

If no such critical point exists, the theory genuinely requires a
cosmological state/boundary postulate. If it does, the geometry coupling plays
the role of an entropy-canceling critical parameter rather than an arbitrary
normalization constant.

## Premortem ledger

| Check | Status | Note |
|---|---|---|
| Analytical test first | CLEAN | Order-ideal inclusion identifies the entropic bias before extrapolation. |
| Observable | CLEAN | The first-birth law is a covariant cylinder probability. |
| New assumption | CLEAN | Only the declared identity terminal metric is used. |
| Algorithm artifact | CLEAN | Horizon six is summed exactly, without sampling or fitting. |
| Effect size | CLEAN | Full masses, odds and residuals are reported. |
| Alternative explanation | CLEAN | Future-branch entropy is the null mechanism. |
| Falsifier | CLEAN | A horizon-six plateau or reversal would have rejected the diagnosis. |

Machine-readable results are in `identity_boundary_phase_gate.json`; the
reproducible calculation is `identity_boundary_phase_gate.py`.
