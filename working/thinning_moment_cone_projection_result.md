# Direct finite-moment-cone projection gate

## Question

Can the finite archive supply the missing nonlinear lift by restricting CSG
couplings to a positive finite mixture of TP rates,

```text
t_k = sum_a w_a s_a^k,
w_a > 0, s_a > 0, sum_a w_a = 1?
```

Rank three is suggested by the truncated Hankel reconstruction and fits inside
the `M9` archive capacity. Rank two is the minimal control.

## Gate

The rank-three lift had to satisfy all of the following before iteration:

1. approach the unrestricted-CSG Hellinger projection;
2. improve materially on rank two;
3. give the same continued moments from independent starts;
4. give compatible unseen moments under Hellinger and Euclidean projection;
5. avoid boundary nodes or effectively zero-weight redundant atoms.

The fit uses the complete unlabeled `7 -> 6` thinned distribution. Atom order
is removed by sorting, while continuation is compared in the invariant
coordinates `delta_2,...,delta_8`.

## Result

Both ranks reproduce the observable finite law almost equally well:

| `s` | rank-2 minus rank-3 Hellinger TV | rank-3 excess TV over unrestricted |
|---:|---:|---:|
| 0.02 | `4.74e-8` | `-6.17e-8` |
| 0.05 | `1.09e-7` | `2.13e-8` |
| 0.10 | `7.75e-7` | `-1.35e-8` |

These differences are negligible relative to the baseline projection TVs,
which range from approximately `6e-5` to `2.85e-3`. The extra third atom is
not selected by the observable distribution.

The continuation is not robust:

```text
maximum rank-3 Hellinger multistart spread       0.175
maximum rank-3 Hellinger/Euclidean delta_6 gap  2.378
maximum rank-2 Euclidean multistart spread       0.990
maximum rank-2 Hellinger/Euclidean delta_6 gap  1.139
```

At `s=0.05`, for example, the Euclidean rank-three fit places more than
`99.9%` of the weight near the central mode and sends tiny weights to rate
ratios near five. Hellinger instead finds the moderate three-node
quadrature-like solution. Both fit the measured finite law, but they predict
very different higher couplings. This is rare-sector non-identifiability, not
new physics.

The sparse `s=0.02` cell appears more metric-compatible only because its rare
component is almost invisible; even there the rank-two Hellinger multistart
continuation spread is `0.321` and the Euclidean spread is `0.213`.

## Interpretation

The earlier positive three-node quadrature was mathematically correct as a
truncated moment interpolation. It did not show that three archive modes were
dynamically selected. Direct fitting demonstrates that two and three modes are
observationally degenerate at this horizon, while their infinite extensions
are scheme-dependent.

Consequently, `M9` capacity cannot by itself define the archive-to-rate map.
Choosing a particular finite mixture would add precisely the free dynamical
input that the parameter-free program was trying to derive.

What survives is the closure-independent finite result: thinning drives TP
toward a coherent pair-cumulant channel. What does not survive is a unique
positive classical continuation of that channel to all `t_k`.

## Decision

The rank-three lift fails, and the rank-two fallback also fails. Neither was
iterated, and no large-`N` interval simulation was run. Doing so would turn the
projection metric and optimizer continuation into apparent dynamics.

This closes the current parameter-free classical route:

```text
conserved archive
  -> uniquely selected finite mixture of classical TP rates
  -> running positive CSG geometry.
```

A chosen mixture remains a legitimate phenomenological model, but it is not
derived from conservation, Bell causality, archive capacity or thinning.

The remaining principled options are:

1. introduce and justify a new physical archive-to-rate selection axiom; or
2. move beyond scalar positive CSG transitions to the already-constructed
   retained-record coherent instrument/quantum-measure layer, where archive
   phases can affect histories without being compressed into an unobservable
   classical rate mixture.

Reproduction:

```text
python working/thinning_rank3_moment_projection.py
python working/thinning_rank2_metric_control.py
```
