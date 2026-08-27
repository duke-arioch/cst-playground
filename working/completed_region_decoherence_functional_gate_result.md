# Completed-region decoherence-functional gate

## Verdict

**PASS, within the finite mature sector.**  The certified ingredients now form
one normalized, strongly positive completed-region decoherence functional.  It
has genuine interference when a boundary outcome is retained, while forgetting
that outcome exactly restores the classical decorated-CSG mixture.

This is the first point at which the programme has an integrated finite toy
model rather than a collection of compatible components:

```text
append-only decorated CSG bulk
        |
incidence/Wilson record + retained parent provenance
        |
whole-history Morita contraction at a completed region
        |
positive bond-two boundary instrument
        |
conditional quantum decoherence functional
```

The result supports the completed-observer/region reading.  It does **not**
resurrect automatic coherent erasure after every birth.

## Construction

For a durable record $h\in\mathbb Z_3^2$, use the two-component carrier

\[
c_h=(\sqrt{p(h)},\sqrt{1-p(h)}),
\qquad
p(0)=\frac34,
\qquad
p(h\ne0)=\frac14.
\]

Let $E$ be the positive bond-two cap effect on the two geometry/provenance
alternatives and let $C_h=\operatorname{diag}(c_h)$.  The two outcome kernels
are

\[
D_{\mathrm{yes}}(h)=C_h^*EC_h,
\qquad
D_{\mathrm{no}}(h)=C_h^*(I-E)C_h.
\]

Consequently

\[
D_{\mathrm{yes}}(h)+D_{\mathrm{no}}(h)
=C_h^*C_h
=\operatorname{diag}(|c_h|^2).
\]

The off-diagonal terms of the two conditioned kernels are equal and opposite.
Thus a selected boundary result exhibits interference, but an unread boundary
has exactly the classical decorated-growth diagonal.  This identity holds for
each record $h$ separately; the uniform record prior used in the displayed
direct sum is not a physical restriction.

The whole-history Morita map averages completion orders independently within
each geometry arm.  Its operator norm is at most one and it returns the common
representative amplitude when natural labellings are gauge copies.  It is used
once, at the completed boundary, rather than inserted into the Markov growth
law.

## Census and numerical gates

The test covers all 15 five/six-event cap embeddings, four positive CSG
families, and all nine record values: 60 cap-family instances and 540
cap-family-record instances.

| Gate | Worst result |
|---|---:|
| Minimum eigenvalue, yes kernel | $-5.20\times10^{-18}$ |
| Minimum eigenvalue, no kernel | $-8.67\times10^{-18}$ |
| Total normalization residual | $2.22\times10^{-16}$ |
| Unread/classical residual | $1.39\times10^{-17}$ |
| Conditioned interference magnitude | $0.3946$--$0.4312$ |
| Interference after forgetting outcome | exactly $0$ |
| Morita contraction residual | $1.39\times10^{-17}$ |
| Maximum Morita operator norm | $1$ |
| Record-$GL(2,3)$ covariance residual | exactly $0$ |
| Cap-shape projective diameter | $4.68\times10^{-16}$ |
| Neutral region-enlargement kernel residual | $2.78\times10^{-17}$ |
| Disjoint exterior-spectator pullback residual | $2.78\times10^{-17}$ |
| DGC residual | $1.39\times10^{-17}$ |

The negative eigenvalues are roundoff.  Exterior checks include classical
binary and coherent binary/ternary spectators; partial trace returns the
original completed-region kernel.

## What the pass establishes

1. Classical sequential growth and quantum alternatives can coexist without
   changing the fine bulk transition probabilities.  Quantum interference is
   a property of a retained boundary comparison, not of indiscriminate local
   birth amplitudes.
2. The incidence/Wilson record is not merely decorative: it changes the
   boundary outcome probabilities while preserving its $GL(2,3)$ orbit
   covariance.
3. Parent provenance may remain fine in the bulk and be coherently compared at
   a completed region by a bounded whole-history contraction.
4. The construction survives neutral future extension and disjoint exterior
   spectators, so the selected cap is a region boundary rather than necessarily
   the final boundary of the universe.
5. The categorical no-go and this positive result fit together: object-local
   Markov erasure fails, whereas endpoint-aware completed-region contraction
   works.

## Assumption audit

The premortem changed the evidential claim.  Strong positivity, normalization,
and unread recovery are guaranteed once $0\le E\le I$ and the complementary
outcome is included; the numerics verify the implementation and covariance but
do not dynamically derive those identities.  The nontrivial information is the
compatibility of this construction with all cap embeddings, records, CSG
families, neutral enlargements, DGC, and exterior pullbacks.

Still assumed rather than derived:

- which physical subsystem supplies a completed comparison boundary;
- why the particular record-to-carrier map and cap effect are selected;
- that the tested two-geometry sector represents the relevant low-energy
  alternatives;
- factorized or independently prepared disjoint spectators;
- neutral universal-top enlargement, rather than every possible overlapping
  future growth.

The gate does not yet establish a continuum/manifold limit, Lorentzian field
theory, gravitational dynamics, or recovery of general relativity.  It is a
finite operational quantum model built on CST, not yet a theory of macroscopic
quantum gravity.

## Next discriminating gate

Do **not** return to local quotient repair.  The next test should compose two
completed-region instruments.  For disjoint and causally nested regions, form
the joint outcome functional and require:

- strong positivity and normalization of the joint outcome table;
- recovery of either one-region functional when the other outcome is unread;
- order independence for spacelike-separated completed regions;
- consistent conditioning for nested regions;
- no signalling through a disjoint exterior;
- agreement between direct and staged boundary contraction wherever both are
  defined.

A pass would promote the present object from a single-boundary toy experiment
to a finite operational quantum theory with composable observers.  A failure
would locate the remaining defect precisely in observer/region gluing.

## Reproducibility

- Script: `completed_region_decoherence_functional_gate.py`
- Full machine ledger: `completed_region_decoherence_functional_gate.json`

