# Mixed full/partial-top growth diamond

## Question

Take the completed theta stem (one bottom, three middle events, and a full
maximal event above all three middles) and add a second maximal event above
only two middles.  The full and partial tops are incomparable, so either may
be born first.  This is the first legal growth diamond in this programme whose
two intermediate stems have different cycle ranks:

```text
full first:     0 -> H1 rank 2 -> H1 rank 3
partial first:  0 -> H1 rank 1 -> H1 rank 3.
```

The test asks whether exact marginal inheritance, causal covariance, and
path-independent growth select the final memory and the unsharpness parameter
`lambda`.

## Kinematic classification

The one-cycle partial-top stem carries the inversion-covariant two-state
phase frame `M2`.  The full-top theta stem carries the previously classified
three-state frame `M3`.  The final cycle space is `Z3^3`; under exchange of the
two supported middles its cycle and character action is

```text
[[2, 1, 0],
 [0, 1, 0],
 [0, 0, 2]]  mod 3.
```

All affine lifts and invariant character unions through dimension six were
enumerated.  There are nine valid affine lifts and nine induced orbit
partitions.  Although 135 five-state carriers contain both ancestral
subframes, they collapse to five affine classes and none admits compatible
exact embeddings.  At dimension six there are 351 raw carriers and thirteen
affine classes; exactly one class passes both ancestral marginals and the
memory commuting square:

```text
M6 = M3 x M2.
```

Its embeddings are `I3 tensor |+2>` from the full-first branch and
`|+3> tensor I2` from the partial-first branch.  The commuting-square residual
is exactly zero at machine precision.  The largest constraint residual for
the passing class is `6.66e-16`; every other `M5` or `M6` class fails by at
least `0.312`.

The finite carrier census is exhaustive in the stated character coordinates;
the joint embedding feasibility equations are solved numerically in their
exhaustive Fourier-copy parametrization, so the large residual gap is a strong
finite certificate rather than a symbolic global-minimum proof.  A subsequent
abelian phase-frame rigidity theorem strengthens the scope: every transitive
rank-one covariant POVM for `Z3^3` is unitarily equivalent to a multiplicity-free
character phase frame.  Thus the character description itself is forced by
the covariance assumptions.  The remaining possible escapes are higher-rank
effects, multiple outcome orbits, nonabelian decoration, or relaxed inheritance.

## Dynamical test: repeated Lüders growth

For the product carrier, the complete affine unsharp POVM family has exact
`M3` and `M2` marginals for every `lambda`.  The canonical Lüders channel was
then applied at each birth along both paths, starting from the same vacuum.

```text
lambda   channel mismatch   spectral mismatch
0.00       0                 0
0.25       0.004553076       0.01055141
0.50       0.015731999       0.03350093
0.75       0.029723945       0.06047707
1.00       0.04166667        0.08333333
```

On the 101-point scan `lambda=0,0.01,...,1`, every positive value has a
nonzero channel mismatch and a nonzero spectral mismatch.  The smallest
positive-grid values occur at `lambda=0.01`, where they are respectively
`8.29e-6` and `2.07e-5`.  The purity of the full-first state is also lower than
that of the partial-first state at all 100 positive grid points.

The spectral mismatch is decisive: a unitary acting only on the final
six-state memory preserves eigenvalues, so no late `F`- or `R`-like
interchanger can repair the repeated-Lüders paths for the tested positive
values of `lambda`.

## What this establishes

The mixed causal geometry does produce a new structural result.  Exact
functorial inheritance forces the first interacting memory to be the product
`M3 x M2`; apparent five-state compressions are false.  But the simplest
local dynamics on that memory is not generally covariant: canonical repeated
Lüders updating remembers which incomparable event was born first.

This does **not** derive `lambda=0`.  Lüders updating was an additional
modeling choice, not a CST axiom, and the scan is not a continuum proof of a
unique root.  It instead falsifies the naive positive-`lambda` Lüders
instrument and localizes the missing datum.  It must enter before tracing out
the measurement record--as a coherent/Stinespring interchanger, an
environmental birth-order record, or a different completely positive
instrument satisfying the same endpoint POVM marginals.

## General-CP control and revised next gate

An analytical Choi precheck shows that unrestricted CP instruments are too
large a class.  For a growth isometry `J`, endpoint effects `E_x`, and any
destination state `sigma`,

```text
Phi_x(rho) = Tr(J^* E_x J rho) sigma
```

is a CP outcome map with the required effect.  Taking `sigma=I/d` gives a
covariant trace-preserving reset instrument.  Both paths then end at `I6/6`,
so the mixed diamond closes for every `lambda`.  A 101-point machine control
finds maximum diamond, effect, and trace-preserving residuals respectively
`1.11e-16`, `5.55e-17`, and `1.11e-15`; all Choi matrices are positive to
`2.29e-17` numerical tolerance.

Consequently general CP feasibility cannot select the coupling.  Moreover,
if all four Markov step channels are unknown, equality of their composites is
bilinear in the Choi variables, not an SDP.  The meaningful next dynamical
gate must exclude erasure: retain the outcome environment and require a
coherence-preserving Stinespring growth rule plus a causal interchanger around
the diamond.  This tests whether local causal consistency constrains an
amplitude-level connection rather than an arbitrary open-system channel.

Machine source and full certificate:

- `mixed_partial_top_diamond.py`
- `mixed_partial_top_diamond.json`
- `mixed_diamond_general_cp_control.py`
- `mixed_diamond_general_cp_control.json`
- `abelian_phase_frame_rigidity_result.md`
