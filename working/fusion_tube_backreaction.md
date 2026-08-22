# Multi-event tube--geometry backreaction

## Question

The right-regular `M_2` survived path renormalization, but a noiseless quantum
memory could still have been an inert spectator.  The next test requires:

1. the retained state to change observable geometry;
2. geometry to change the retained state;
3. positive geometry--tube entanglement;
4. exact fixed-channel covariance across alternative event logs; and
5. nonzero coherence after repeated coarse-grained cycles.

## Common physical interaction

Use the fully nontrivial four-tau, total-vacuum pentagon.  Its geometry fusion
space has dimension two and its tube-regular interface dimension is fourteen.

Before either alternative log, insert the same local unitary

```text
V = exp(i chi Q_geometry tensor Z_right),   chi = 0.27,
```

inside the derived `M_2` block.  It acts trivially on the three scalar tube
blocks and on the left tube index.

The two histories then contain

```text
interaction + 2 associator events,
interaction + 3 associator events.
```

Because `V` is common and occurs before the fork,

```text
(P_upper V)(P_lower V)^-1 = P_upper P_lower^-1.
```

The path-dependent holonomy therefore remains left-acting, while the physical
interaction uses the retained right quantum subsystem.

## Exact path reconciliation

The raw physical paths remain different (`1.495349` maximum entrywise
discrepancy).  Nevertheless the previously derived universal tube CPTP
expectation closes the complete matrix-unit basis:

```text
relative-holonomy change       1.862e-16
full-basis path residual       1.669e-16
positive-kernel path residual  4.365e-17
kernel minimum eigenvalue      9.071e-05
geometry/tube Schmidt rank     2
```

The positive kernel is full rank fourteen.  Thus path reconciliation is not
being achieved by projecting onto a zero or rank-one accident.

## Bidirectional response

Prepare superpositions in the geometry and right-`M_2` factors.  After the
interaction and either physical path:

```text
right state -> geometry trace distance  0.514136
geometry state -> right trace distance  0.514136
geometry--tube entanglement entropy      0.370185 bits
```

This is operational two-way coupling.  The right algebra is protected against
path holonomy but not isolated from geometry.

## Repeated event cycles

One cycle prepares the same local geometry seed, applies `V`, follows either
event log, and applies the fixed tube expectation.  Both paths give the same
coarse-grained state to `1.119e-16`.

For an initial right-state coherence `|rho_01|=0.5`, each cycle multiplies the
coherence by

```text
cos(2 chi) = 0.857708681364.
```

Measured values are

```text
n = 0    0.500000
n = 1    0.428854
n = 5    0.232097
n = 10   0.107738.
```

The quantum memory therefore does not disappear at the first coarse graining;
it has a tunable finite decoherence scale.  This supplies a concrete mechanism
by which a quantum event stream can approach a classical charge register over
many events.

## Honest scope

This witness deliberately selected the interaction angle and generator by
hand.  The minimal one-crossing version is now derived in
`working/fusion_tube_interaction_selection.py`: channel covariance selects
`Z_geometry tensor Z_right`, and Fibonacci framing fixes `chi=3 pi/10`.
Cycle number is still not physical proper time, and the two-channel geometry
is not a classical metric.  What this exploratory witness established was the
structural compatibility that had previously been missing:

```text
quantum tube memory
  + bidirectional geometry interaction
  + positive entanglement
  + alternative causal logs
  + one fixed CPTP reconciliation
  + gradual rather than instantaneous classicalization.
```

The next selection problem is to derive `V` from local annular tube
multiplication/event incidence and test a network of multiple interacting
patches.  That is where coupling strength, propagation, and an effective
geometry could begin to emerge rather than be prescribed.

## Reproduction

```powershell
python working/fusion_tube_backreaction.py
```
