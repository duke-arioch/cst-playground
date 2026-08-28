# Cubic phase to renormalized-geometry bridge gate

## Verdict

**Honest coarse-graining cannot carry the cubic boundary response into causal
geometry under the frozen architecture.**

The current future-geometry channel has seventeen intrinsic outcomes and POVM

\[
 E_g=p_{\rm CSG}(g)I_{27}.
\]

It is scalar on the complete three-top phase algebra.  Consequently

\[
 \Pr(g\mid\sigma)=\operatorname{Tr}(\rho_3(\sigma)E_g)
 =p_{\rm CSG}(g)
\]

for every `[sigma] in D3/S3`.  Any honest geometry coarse-graining is a
stochastic post-processing `C`, and therefore `C G_0(rho)=C p_CSG` remains
state independent.  This is a theorem about the existing channel, not a
failed parameter fit.

| CSG family | normalization residual | phase-output TV | postprocessed TV |
|---|---:|---:|---:|
| percolation_0.2 | 3.331e-16 | 9.705e-17 | 1.665e-16 |
| percolation_0.7 | 2.220e-16 | 8.977e-17 | 1.388e-16 |
| percolation_1.4 | 1.110e-16 | 9.639e-17 | 1.388e-16 |
| generic_positive | 4.441e-16 | 1.107e-16 | 1.388e-16 |

The earlier cap-conditioned census found the same screening directly, with
worst conditional future-geometry TV `8.610e-17`.

## Why the cubic observable is not geometry

The symmetric three-cycle

\[
 O_3={V_{123}+V_{132}\over2},
 \qquad \langle O_3\rangle=\operatorname{Tr}(\sigma^3),
\]

is a lawful invariant boundary observable.  Its covariance residual is
`0.000e+00`.  But it acts in the decoration fibre over
one fixed causal order.  Calling its value curvature, volume, or shape would
not derive geometry; it would define a new interpretation map.

## Positive bridges exist but are radically nonunique

To ensure that the null result was not a positivity obstruction, a control
POVM was constructed by perturbing two geometry effects in opposite directions
with the centered cubic observable.  Every control is positive, normalized,
fully `S3_label x S3_top` covariant, and reproduces the original CSG output on
the maximally mixed phase:

| CSG family | perturbation scale | coherent-phase geometry TV | minimum effect eigenvalue |
|---|---:|---:|---:|
| percolation_0.2 | 0.054508 | 0.048452 | 1.286e-04 |
| percolation_0.7 | 0.040766 | 0.036236 | 4.917e-03 |
| percolation_1.4 | 0.041538 | 0.036923 | 3.785e-04 |
| generic_positive | 0.048380 | 0.043004 | 1.376e-03 |

These are possible response laws, not predictions.  At an interior constant
POVM, normalized covariant seventeen-outcome channels have tangent dimension

```text
(17-1) x 31 = 496.
```

Even after fixing the complete CSG output on one reference phase, the freedom
is

```text
(17-1) x (31-1) = 480 dimensions.
```

Thus covariance, positivity, normalization, and one fixed unread marginal do
not come close to selecting a bridge.  Choosing the cubic direction, the two
geometry outcomes, and its scale would be a new backreaction law.

## Consequence

The architecture now separates cleanly:

```text
derived three-top phase response        -> nonzero and locally complete
ordinary causal-geometry coarse-grain   -> exactly phase blind
positive covariant response channels    -> plentiful but unselected
```

So the proposed bridge does not exist inside the frozen Markov theory.  The
remaining alternatives are conceptual rather than another finite parameter
scan:

1. keep causal order classical and treat the quantum phase as relational
   boundary physics;
2. add an explicitly retained measurement result followed by classical
   feedback; or
3. replace Markov factorization with a selected non-Markov whole-history law.

Only the third could make geometry intrinsically quantum without reducing the
effect to published classical feedback, and it requires a new foundational
principle.  No raw-label frame, geometry reinterpretation, feedback channel,
or non-Markov law was added here.
