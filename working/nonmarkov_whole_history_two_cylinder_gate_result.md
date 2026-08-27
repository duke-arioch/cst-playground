# Non-Markov whole-history two-cylinder gate

## Verdict

**Existence passes; selection fails.**  On the complete two-birth path space
above the certified five-event completed future, there are strongly positive,
symmetry-invariant decoherence functionals that:

- retain the exact CSG probability of every fine-grained history;
- coarse-grain to the exact classical first-birth cylinder;
- contain coherence between different first-birth alternatives;
- act on non-neutral histories and change completed-endpoint effects;
- respect the incomparable-birth swap, exterior spectator pullback, and the
  already-certified completed boundary.

They are not remotely unique.  The invariant fixed-diagonal extension space
has dimension **8,614**.  The tested principles therefore establish that a
non-Markov escape exists, not that CST selects a quantum dynamics.

## Premortem result

The flagged failure mode was decisive: any strictly positive classical
diagonal admits sufficiently small positive off-diagonal perturbations.  Thus
positivity alone could only have produced a false sense of derivation.  The
pre-registered discriminants were instead the dimension of the constrained
space and whether a surviving perturbation affected a completed endpoint.

The second discriminant passes, but the first exposes enormous freedom.  This
is a compatibility theorem and an explicit witness, not a mechanism.

## Construction

The complete census contains 11 first births and 175 legal two-birth labeled
histories, of which 123 are non-neutral.  They coarse-grain to 114 unlabeled
completed endpoints.  For each of four CSG coupling families the starting
kernel is the diagonal matrix of exact two-step CSG path probabilities.

We classified real symmetric, zero-diagonal perturbations by the orbitals of
the parent symmetries and the swap of incomparable newborns.  The starting
completed causet is asymmetric, so the nontrivial history symmetry group has
order two.  There are 8,680 off-diagonal orbitals.  Requiring

\[
M H M^{\mathsf T}=0,
\]

where \(M\) forgets the second birth, has rank 66.  This is exactly the number
of entries in a symmetric \(11\times11\) first-cylinder matrix.  Hence

\[
\dim\ker(H\mapsto MHM^{\mathsf T})=8680-66=8614.
\]

A deterministic nullspace vector with non-neutral, cross-first-birth support
and nonzero endpoint image was scaled to form

\[
D_{\pm}=\operatorname{diag}(w)\pm\epsilon H.
\]

Both signs are positive for all four CSG families.  Their existence also makes
the nonuniqueness concrete rather than merely a parameter count.

## Numerical audit

| Check | Result |
|---|---:|
| Histories / endpoint classes | 175 / 114 |
| Invariant off-diagonal orbitals | 8,680 |
| First-cylinder constraint rank | 66 |
| Extension dimension | **8,614** |
| Minimum kernel eigenvalue | \(6.20\times10^{-5}\) |
| Maximum first-cylinder residual | \(1.11\times10^{-16}\) |
| Maximum symmetry residual | \(6.94\times10^{-18}\) |
| Maximum cross-first coherence | \(7.29\times10^{-5}\) |
| Completed-endpoint perturbation norm | \(2.07\times10^{-4}\) |
| Non-neutral witness pairs | 7,503 |
| Maximum grade-2 residual (877,975 triples) | \(1.11\times10^{-16}\) |
| Maximum completed-boundary pullback residual | \(5.00\times10^{-16}\) |
| Minimum joint-boundary eigenvalue | \(-6.24\times10^{-17}\) (roundoff) |

The exact CSG diagonals, normalization, cylinder marginal, spectator pullback,
and completed-boundary composition all pass to roundoff.

## What this changes

The finite local stopping theorem remains intact: this construction does not
factor coherence into read-local Markov transition phases.  Instead, \(H\) is
a relation between whole two-birth histories.  Its contributions can cancel
when the second birth is forgotten while remaining visible after a different
completed-endpoint coarse graining.  It therefore escapes the theorem by
changing its Markov-local hypothesis, exactly as advertised.

There is an interpretive price.  The first cylinder cannot simultaneously be
an irreversibly read durable archive and later exhibit cross-first coherence.
It must be an *unmeasured cut through history*.  The causet events and their
decorated records may be durable, while the alternative history label is not
automatically a classical measurement record.  A physical read would apply a
decohering instrument and destroy the corresponding cross-cylinder terms.

Several passed checks are structural rather than selective.  Grade-2
additivity follows from a bilinear decoherence functional; a product spectator
gives exterior pullback; and tensoring with the certified cap gives boundary
composition.  These are necessary consistency checks, but they do not explain
why nature chooses one of the 8,614 directions.

## Next gate

The next useful constraint is **three-cylinder projective/refoliation
consistency**, not another search for a prettier two-cylinder witness.

Construct a minimal three-birth history complex containing two independent
reorderings and require one strongly positive \(D_3\) to:

1. have the exact three-step CSG diagonal;
2. coarse-grain to the same nonclassical \(D_2\) at every admissible
   two-cylinder cut;
3. commute with independent-birth refoliations and parent relabelings;
4. preserve exterior Bell independence and completed-cap covariance; and
5. retain a nonzero, nonneutral completed-endpoint effect.

This is the first proposed gate that is not automatically satisfied by taking
a small perturbation at one fixed depth.  If every nonclassical \(D_2\) dies,
the non-Markov escape was only a finite-depth artifact.  If a much smaller
family extends, the consistency equations begin selecting dynamics.  If the
full freedom persists, an additional global law—rather than more local CST
constraints—is demonstrably required.

## Reproduction

Run:

```powershell
python working/nonmarkov_whole_history_two_cylinder_gate.py
```

Machine-readable output is in
`working/nonmarkov_whole_history_two_cylinder_gate.json`.
