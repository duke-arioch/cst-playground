# Bell-local CSG criticality scan

## Question

Can the previously classified Bell-local transitive-percolation weight cancel
the free-boundary order-ideal entropy and select a nontrivial, stage-independent
decorated growth law?

The tested amplitude is

```text
A_t(I,phi) = sqrt(lambda_t(varpi,m)) A_dec(I,phi),
lambda_t(varpi,m) = t^m (1+t)^(varpi-m).
```

This is not an arbitrary feature deformation. It is the one-parameter
transitive-percolation ray inside the exact positive CSG cone.

## Sewing and holdout protocol

The CSG factors commute across incomparable births and their completed-causet
products are natural-label independent. Coupling them to the existing
decoration amplitude preserves the marked `V` square to `1.43e-17`; the mixed
linked/unlinked square is exact.

The critical parameter was trained only on horizons two through five by
setting the linear slope of log unlinked/linked odds to zero. The parameter was
then frozen before exact horizon six was evaluated over `1,206,475` raw
stage-four events.

Predeclared gates:

```text
absolute horizon-6 log-odds drift      < 0.02
unlinked probability                   between 0.1 and 0.9
fine decorated sewing residual         < 1e-10
low/high controls                       opposite drift signs
```

## Trained candidate

Training found one crossing,

```text
t_train = 0.7719469879.
```

Its cylinder law is nearly stationary on the training window:

| horizon | unlinked | total linked | log odds |
|---:|---:|---:|---:|
| 2 | 0.52716 | 0.47284 | 0.10875 |
| 3 | 0.52458 | 0.47542 | 0.09838 |
| 4 | 0.52383 | 0.47617 | 0.09540 |
| 5 | 0.52741 | 0.47259 | 0.10975 |

The sealed horizon gives

```text
horizon-6 unlinked probability       0.5361109
horizon-6 total linked probability   0.4638891
horizon-6 log odds                   0.1446954
held-out log-odds drift              +0.0349504.
```

The candidate fails the 2% gate. The probability change is less than one
percentage point, so the miss is close, but it is a real out-of-sample miss.
Both 30%-low and 30%-high controls drift positive at horizon six; the trained
phase crossing has moved.

## Running critical coupling

After the holdout verdict was fixed, the zero-drift coupling was located
separately for each adjacent horizon pair:

```text
2 -> 3       1.0137612
3 -> 4       0.8237812
4 -> 5       0.6131045
5 -> 6       0.4753006   (post-holdout interpolated diagnostic)
```

Successive ratios are

```text
0.8126, 0.7443, 0.7752.
```

A log-linear diagnostic fit gives a scale factor `0.7735` per horizon and
`R^2=0.9958`. This strongly indicates flow toward `t=0`, the unlinked endpoint,
rather than stabilization at a positive fixed coupling. Four increments do
not constitute an asymptotic theorem.

## Decision

```text
transitive-percolation amplitude covariance      PASS
finite-scale entropy counterweight               PASS
trained nonzero critical point                    FAILS SEALED HORIZON
stage-independent positive critical t             NOT FOUND
running t inserted as microscopic law             FORBIDDEN/EXTERNAL
nontrivial transitive-percolation fixed point      NOT CERTIFIED
```

The one-parameter Bell-local repair is therefore eliminated as a fundamental
selection mechanism. It can balance the geometry at a chosen finite scale,
but the required bare coupling runs rapidly with the future cutoff. Promoting
that running value to the microscopic rule would insert the same external
stage/clock dependence that the harmonic construction was meant to avoid.

## What survives

- The entire CSG factor is compatible with fine decorated sewing.
- Harmonic completion remains positive and exact at every finite horizon.
- The incidence conservation law and S&S escape remain intact.
- CSG geometry weights can counteract entropy; the failure is lack of a fixed
  point on the transitive-percolation ray.

This distinguishes a kinematic success from dynamical selection more sharply:
the carrier is viable, but the simplest covariant geometry coupling does not
choose a universe.

## Narrowed next possibility

Only two principled routes remain:

1. **Full CSG recursive stationarity.** Allow the already-classified positive
   sequence `{t_k}`, and solve recursively for whether a stage-independent
   sequence can keep the *entire* first-birth decorated cylinder law stationary.
   Positivity and the unfitted neutral/nonneutral split must be holdout gates.
   This is the last dynamics-only option, but it risks exposing rather than
   removing the known infinite CSG freedom.
2. **A cosmological state principle.** Accept that the legal growth functor and
   its quantum state are separate inputs, and seek a covariant no-boundary,
   extremal-harmonic, or other state-selection condition.

The first route is worth one tightly constrained test because it uses no new
local variables. If it merely fits one new `t_k` per horizon, with no closed
positive pattern and no prediction of the decoration split, it should be
terminated rather than celebrated.

## Premortem ledger

| Check | Status | Note |
|---|---|---|
| Analytical test first | CLEAN | CSG and decorated sewing were checked before the scan. |
| Observable | CLEAN | The first-birth law is a covariant cylinder probability. |
| New assumption | CLEAN | Transitive percolation is the previously classified one-parameter control. |
| Algorithm artifact | CLEAN | `t` was frozen before exact horizon six. |
| Effect size | CLEAN | A 2% log-odds gate and non-extreme probability window were declared. |
| Alternative explanation | CLEAN | Low/high controls diagnose movement of the crossing. |
| Falsifier | CLEAN | The sealed drift rejected the candidate. |

Machine-readable results are in `csg_criticality_scan.json`; the reproducible
calculation is `csg_criticality_scan.py`.
