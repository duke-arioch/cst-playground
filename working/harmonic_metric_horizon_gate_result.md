# Harmonic-metric horizon gate

## Question

Can a positive future metric repair trace preservation without destroying the
raw decorated sewing law, and does the resulting birth dynamics become
independent of the arbitrary future cutoff?

For a fully resolved event record, define the finite-horizon metric by

```text
h_n(s) = sum_e |w(e|s)|^2 h_(n+1)(child_e),    h_N=1,
```

and the transformed event amplitude by

```text
wtilde(e|s) = w(e|s) sqrt[h_(n+1)(child_e)/h_n(s)].
```

## Exact finite-horizon result

The construction works. On exact `Z3 x Z3` growth through 4,912 stage-four
states, and with the identity terminal layer extended implicitly to horizon
five,

```text
worst completeness residual        2.33e-14
worst transformed V-square defect  6.94e-18
minimum future metric              positive
```

The earlier conflict is therefore resolved: the maps are complete, while the
metric ratios telescope along competing paths and preserve the raw amplitude
cocycle. This is a genuine construction, not another failed scalar
normalization.

## Horizon dependence

Finite-horizon existence is automatic and was not treated as evidence of a
fundamental law. The nontrivial observable is the total-variation distance
between the same fine event distribution when the identity terminal horizon
is moved.

```text
fixed stage 1:
  horizon 2 -> 3       0.0890073
  horizon 3 -> 4       0.0757299
  horizon 4 -> 5       0.0665291

fixed stage 2:
  horizon 3 -> 4       0.1461771
  horizon 4 -> 5       0.1148222

stage 3, horizon 4 -> 5 (near boundary)  0.2268807
```

Exact horizon independence fails. However, drift decreases at both fixed early
stages on every available increment. The ratios are `0.851, 0.878` at stage
one and `0.785` at stage two. This is finite-size evidence for backward
forgetting, not an asymptotic result.

The dominant stage-one witness is the neutral linked birth. Its probability
changes

```text
0.46255 -> 0.37354 -> 0.29781
```

as the horizon moves from two to four. The increments shrink, but the sequence
has not yet visibly settled.

## Terminal-boundary stress test

The choice `h_N=1` is not hidden. Two positive factor-two alternatives were
propagated backward from stage four:

```text
terminal perturbation      stage-2 max TV    stage-1 TV
all-neutral charge              0.08123          0.03903
antichain geometry              0.01761          0.00587
```

Both perturbations remain detectable, so boundary independence fails at this
size. Both are attenuated backward, by factors `0.48` and `0.33` respectively.
The stress functions are diagnostics, not proposed physical final states.

## Interpretation

The harmonic metric has passed its first substantive test:

```text
positive finite-horizon completion             PASS
fine labeled covariance/sewing                  PASS
exact cutoff independence                       FAIL
finite-size contraction toward the past         OBSERVED
unique infinite-horizon harmonic ray            OPEN
fundamental quantum growth law selected          NOT YET
```

This is better than either previous option. Local normalization broke
covariance, while a no-event Kraus operator introduced an external clock. The
future metric achieves completeness using only legal completions and preserves
the event-log composition law.

The important limitation is that a fully retained event log can encode old
distinctions forever, so independence from *arbitrary* terminal functions is
too strong. The physical question is whether the identity-completion sequence,
and a justified cone of local/covariant terminal reads, converge to the same
projective harmonic ray.

## Next gate

The next target is a projective-contraction test for the backward completion
operator. We should either:

1. extend the identity-boundary sequence beyond horizon five using symmetry or
   predictive-state compression; or
2. certify contraction on the previously identified local/covariant read cone,
   rather than on all functions of the complete event log.

A uniform contraction below one would give a unique positive harmonic ray and
turn the present finite-horizon construction into an intrinsic CST dynamics.
Failure or a nonzero limiting drift would show that an additional future-state
or boundary-selection principle is genuinely required.

## Premortem ledger

| Check | Status | Note |
|---|---|---|
| Analytical test first | CLEAN | Finite-horizon positivity and completeness were treated as identities, not discoveries. |
| Observable | CLEAN | TV compares identical fine legal events from identical canonical states. |
| New assumption | CLEAN | Terminal identity was exposed and stress-tested. |
| Algorithm artifact | CLEAN | Cutoff dependence is the measured quantity. |
| Effect size | CLEAN | Full TV distances and ratios are reported. |
| Alternative explanation | CLEAN | Boundary inheritance is the null control. |
| Falsifier | CLEAN | Persistent horizon drift rejects intrinsic selection. |

Machine-readable data are in `harmonic_metric_horizon_gate.json`; the exact
test is `harmonic_metric_horizon_gate.py`.
