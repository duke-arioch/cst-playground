# Universal hop/stop propagation feasibility gate

## Verdict

NO INFORMATIVE UNIVERSAL-WEIGHT PASS: the resolved causal-chain control fails, while the physical 3+1D Hasse branch neither fits all scales nor gives D41 a same-z advantage and is additionally cancellation-noisy. This is evidence against a bare constant hop/stop law on these media, not a Hasse-path no-go theorem.

Johnston's trajectory rule reduces exactly to one effective parameter
`z = a b`, with endpoint amplitude `K/a = sum_k n_k z^(k-1)`.
The physically relevant positive-mass branch has `z < 0`. Values below
were fitted on interval sizes 24 and 48 only; size 96 is held out.

## Physical negative branch

`S_min` is the minimum, over all three Minkowski sizes, of the
effective number of absolute trajectory-length contributions. `S_min=1`
is the trivial one-length collapse. Error is bounded symmetric relative
error; `noise ratio <= 1` means the held-out discrepancy is no larger
than the Minkowski split-reference fluctuation.

| probe | S_min floor | model | fitted z | train max err | held-out err | ref-noise ratio | combined-noise ratio | all-size max err |
|---|---:|---|---:|---:|---:|---:|---:|---:|
| causal_chain | 1.00 | TP | -1e-06 | 0.0000 | 0.0000 | 24.89 | 24.79 | 0.0000 |
| causal_chain | 1.00 | D41 | -1e-06 | 0.0000 | 0.0000 | 29.93 | 29.37 | 0.0000 |
| causal_chain | 1.25 | TP | -0.00281838 | 0.0015 | 0.0028 | 24.36 | 24.28 | 0.0028 |
| causal_chain | 1.25 | D41 | -0.00281838 | 0.0016 | 0.0034 | 29.33 | 28.80 | 0.0034 |
| causal_chain | 1.50 | TP | -0.00724436 | 0.0121 | 0.0381 | 23.18 | 23.13 | 0.0381 |
| causal_chain | 1.50 | D41 | -0.00724436 | 0.0132 | 0.0458 | 27.87 | 27.43 | 0.0458 |
| causal_chain | 2.00 | TP | -0.0380189 | 0.3850 | 0.1543 | 20.14 | 20.14 | 0.3850 |
| causal_chain | 2.00 | D41 | -0.0384592 | 0.4219 | 0.1943 | 25.14 | 24.72 | 0.4219 |
| causal_chain | 3.00 | TP | -2.95121 | 1.8687 | 0.5343 | 37.69 | 0.27 | 1.8687 |
| causal_chain | 3.00 | D41 | -2.81838 | 0.5297 | 2.0000 | 91.45 | 1.89 | 2.0000 |
| Hasse_path | 1.00 | TP | -1.88365 | 1.9119 | 1.2467 | 19.80 | 0.62 | 1.9119 |
| Hasse_path | 1.00 | D41 | -1.71791 | 0.7482 | 1.2931 | 18.42 | 1.01 | 1.2931 |
| Hasse_path | 1.25 | TP | -1.88365 | 1.9119 | 1.2467 | 19.80 | 0.62 | 1.9119 |
| Hasse_path | 1.25 | D41 | -1.71791 | 0.7482 | 1.2931 | 18.42 | 1.01 | 1.2931 |
| Hasse_path | 1.50 | TP | -1.88365 | 1.9119 | 1.2467 | 19.80 | 0.62 | 1.9119 |
| Hasse_path | 1.50 | D41 | -1.71791 | 0.7482 | 1.2931 | 18.42 | 1.01 | 1.2931 |
| Hasse_path | 2.00 | TP | -1.88365 | 1.9119 | 1.2467 | 19.80 | 0.62 | 1.9119 |
| Hasse_path | 2.00 | D41 | -1.71791 | 0.7482 | 1.2931 | 18.42 | 1.01 | 1.2931 |
| Hasse_path | 3.00 | TP | -2.91743 | 2.0000 | 1.9996 | 8.76 | 0.99 | 2.0000 |
| Hasse_path | 3.00 | D41 | -6.76083 | 2.0000 | 2.0000 | 1.00 | 0.71 | 2.0000 |

## Same-z D41 comparison at the informative frontier

The D41-optimal `z` is applied unchanged to TP, preventing separate
fits from manufacturing a D41 advantage.

| probe | z chosen by D41 | held-out err D41 / TP | all-size max err D41 / TP | D41 wins both? |
|---|---:|---:|---:|---:|
| causal_chain | -0.0384592 | 0.1943 / 0.1551 | 0.4219 / 0.3971 | `False` |
| Hasse_path | -1.71791 | 1.2931 / 0.1727 | 1.2931 / 2.0000 | `False` |

## Scale drift if each size is allowed its own law

These negative-branch optima retain `S_min >= 2` but fit each size
separately. Strong drift in `z` is direct evidence against one
scale-independent hop/stop law. A small single-size error near a
cancellation zero is not by itself physical.

| probe | model | best z at N=24 | N=48 | N=96 |
|---|---|---:|---:|---:|
| causal_chain | TP | -0.0248313 | -2.63027 | -0.213796 |
| causal_chain | D41 | -2.7227 | -2.81838 | -0.239883 |
| Hasse_path | TP | -1.92752 | -1.54882 | -1.7378 |
| Hasse_path | D41 | -1.58489 | -1.7378 | -0.841395 |

## Positive noncancelling control

This branch is not a positive-mass Johnston propagator. It checks
whether the raw multiplicity geometry contains a D41 advantage when
alternating-sign cancellations are removed. The displayed `z` is
chosen by D41 at `S_min >= 2` and then applied unchanged to TP.

| probe | z | held-out err D41 / TP | D41 combined-noise ratio |
|---|---:|---:|---:|
| causal_chain | 0.0248313 | 0.0637 / 0.0538 | 33.22 |
| Hasse_path | 1.30317 | 0.4091 / 0.6673 | 10.29 |

## Premortem

| Check | Status | Note |
|---|---|---|
| 1. Analytical test first | CLEAN | Five-chain and diamond polynomials are checked exactly before the scan. |
| 2. Observable well-defined | CLEAN | The observable is the label-invariant ensemble-mean endpoint path sum; it is scoped as an imported scalar ansatz. |
| 3. Smuggled assumptions | CLEAN | Constant real `z`, its sign branches, and the support-floor convention are explicit modeling choices, not derived dynamics. |
| 4. Physical vs artifact | CLEAN | Exact cardinalities, endpoint treatment, sampling counts, and the coefficient evaluator are common to Minkowski, TP, and D41. |
| 5. Effect size | CLEAN | Held-out errors are reported against split-reference noise and at every tested scale. |
| 6. Simplest alternative | CLEAN | Effective support and shortest-term share expose the trivial `z -> 0` collapse. |
| 7. Falsifiability | CLEAN | A fit on sizes 24 and 48 must predict the untouched size 96; failure rejects the strong universal-weight feasibility claim at this resolution. |

## Scope

This gate does not derive `a`, `b`, mass, a field algebra, a vacuum,
or backreaction. It tests whether a standard causal-set scalar path
sum can be consistently hosted by the frozen causal media. The
Hasse-path probe is Johnston's 3+1-dimensional prescription; the
causal-chain probe is a structural control (Johnston uses it in 1+1
dimensions, not 3+1). The fundamental element volume `V0` is held
fixed, so one scale-independent `z` is required across subintervals.
The positive-`z` branch is a diagnostic control, not the positive-mass
Johnston branch.

## Reproduction

```text
python working/support_universal_hop_stop_propagation_gate.py
```
