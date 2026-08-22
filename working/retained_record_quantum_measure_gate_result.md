# Retained-record amplitude-level quantum-measure gate

## Question

Does the already-derived Bell-local retained-record instrument itself define a
parameter-free quantum measure capable of modifying geometric growth?

For two sequential public outcomes, a fine history is
`alpha=(a,b)` with class operator

```text
C_alpha = K_b K_a.
```

The physical Stinespring construction retains an orthogonal record of every
outcome. It is compared with a hypothetical coherent erasure that sums class
operators before taking the Born norm.

## Exact retained-record result

With an orthogonal history record, the decoherence functional is

```text
D_record(alpha,beta)
  = delta_(alpha,beta) Tr(C_alpha rho C_beta^dagger).
```

At the representative interior instrument point `(scale,lambda)=(0.57,0.52)`,
all 81 two-event histories and all nine public total outcomes were evaluated:

```text
sequential completeness residual  2.44e-15
total quantum measure             1 - 1.3e-15
maximum off-diagonal              0
minimum eigenvalue                1.70e-3
grade-2 residual                  6.94e-18
```

Thus the physical retained-record measure is normalized and strongly
positive, but exactly classical on its fine-history algebra. The coherent
internal archive does not create interference between distinct recorded
growth histories.

This conclusion is analytic and parameter-independent: it follows from the
record factors `|alpha>` themselves, not from the chosen numerical point.

## Coherent-erasure control

If the orthogonal record is discarded coherently rather than traced, use

```text
D_erase(alpha,beta)=Tr(C_alpha rho C_beta^dagger).
```

This Gram matrix is strongly positive and grade-2 additive. It also contains
large cross terms:

```text
maximum history off-diagonal       0.05091
maximum relative coarse interference 5.335
canonical-gauge total measure      46.1064
```

But this is not a physical measure selected by the instrument. Independently
rephasing each outcome Kraus operator leaves all effects, channels and retained
probabilities unchanged to `2.22e-16`, while changing

```text
raw total measure range                   7.404
raw coarse-measure range                  0.478
unit-total-renormalized coarse range      3.259.
```

The gauge dependence survives global normalization. A coherent eraser is
therefore an additional archive measurement/boundary condition, not something
contained in the CP instrument.

## Derived cocycle control

The already-derived Heisenberg phases

```text
sigma_k((f,p),(f',p')) = omega^(k p f'),  k=0,1,2
```

were applied to the history class operators. Their total measures are

```text
k=0: 46.1064
k=1:  5.78702
k=2:  5.78702.
```

All remain strongly positive and grade-2 additive, but none supplies the
normalization or removes the Kraus/readout ambiguity. The cocycle transports
relative phases consistently; it does not choose the final coherent archive
effect against which those phases are read.

## Decision

The parameter-free gate fails:

```text
retained record       -> normalized but no interference;
coherent record erase -> interference but gauge/readout dependent;
Heisenberg cocycle    -> consistent phase transport but no selected measure.
```

The finite `M9` archive therefore supports genuine quantum information while
the geometry marginal remains a classical mixture. This is a meaningful
boundary of the current construction: internal quantum coherence is not yet
quantum spacetime dynamics.

The next principled model cannot merely “untrace” the archive. It must do one
of two explicit things:

1. derive a physical, covariant archive readout/quantum-eraser effect; or
2. replace permanently orthogonal public birth records with a decorated
   cylinder-event decoherence functional, while rechecking register-aware Bell
   causality and the S&S assumptions.

The second is the cleaner foundational route. Its minimal gate is a decorated
diamond decoherence kernel whose diagonal reproduces legal CSG probabilities,
whose off-diagonal pairs only histories with the same conserved final
interface, and whose pullbacks satisfy normalization, strong positivity,
covariance and quantum Bell causality without a freely chosen final projector.

Reproduction:

```text
python working/retained_record_quantum_measure_gate.py
```
