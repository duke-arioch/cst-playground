# Categorical Morita groupoid-convolution gate

## Verdict

The categorical object-weight rescue fails exactly.  There is no positive—or
even signed—weight $w([D])$ attached only to an intermediate unlabeled causet
that makes direct Morita contraction equal staged Morita contraction.  The
failure occurs at the first nontrivial case, is independent of the CSG
couplings, and cannot be repaired by natural-labelling multiplicities,
automorphism/stabilizer orders, coupling-dependent intermediate weights, or
source-dependent weights.

Therefore $q_N=1$ is not a functorial local Markov contraction in the tested
causet-only architecture.  It remains a contraction on a completed history
region or distinguished boundary.  A local version would require retaining the
refoliation/provenance 2-morphism itself, hence a higher and non-Markov history
theory rather than an object-local measure correction.

## Minimal analytic obstruction

Start from the one-event causet and add two events.  There are two unlabeled
two-event intermediates:

- $A$: the two-antichain;
- $C$: the two-chain.

Three final three-event causets give the complete contradiction:

1. The three-antichain is reachable only through $A$.  Direct and staged
   contraction require $w_A=1$.
2. The three-chain is reachable only through $C$.  They require $w_C=1$.
3. The one-link-plus-isolated causet has two refoliations, one through $A$ and
   one through $C$.  Direct Morita contraction counts the completed history
   once, while staged contraction gives

   \[
   w_A+w_C=1.
   \]

Together:

\[
w_A=1,\qquad w_C=1,\qquad w_A+w_C=1,
\]

or $1+1=1$.

The mixed staged/direct amplitude ratio is exactly 2 for all three percolation
controls and $2+4.4\times10^{-16}$ for the generic positive family.  The
direct kernels themselves satisfy DGC and initial relabelling invariance to
$5.56\times10^{-17}$.  The contradiction is therefore the quotient law, not
the dynamics or a labelling artifact.

## Full linear census

For each intermediate size, every equation from all four coupling families was
stacked into

\[
Q^{\rm direct}=M_{+}\,\mathrm{diag}(w)\,M_{-}.
\]

The unrestricted signed least-squares residual is a lower bound on every
positive solution:

| intermediate size | orbit variables | rank | maximum residual | result |
|---:|---:|---:|---:|---|
| 1 | 1 | 1 | $4.44\times10^{-16}$ | $w=1$, trivial pass |
| 2 | 2 | 2 | 0.2114 | **no solution** |
| 3 | 5 | 5 | 0.1664 | **no solution** |
| 4 | 16 | 16 | 0.1716 | **no solution** |

Using the best failed weights in longer cylinders still leaves residual 0.2264.
Every nontrivial stage is full column rank, so the problem is inconsistency, not
an unresolved null direction.

## Controls

- Solving each CSG family separately still fails: the best residuals are
  0.109–0.189 already at intermediate size 2.
- Allowing weights to depend on the source causet but not the final endpoint or
  couplings still fails, with residual 0.2114 at size 2.
- Natural-labelling multiplicity, inverse multiplicity, square-root inverse
  multiplicity, automorphism order, and inverse automorphism order all fail.
- At size 2 both natural-labelling multiplicities are one, so no multiplicity
  convention can evade the analytic contradiction.

An endpoint-dependent control can of course work: use weight one for the pure
endpoints and split unit weight between the two mixed channels.  But that rule
must know the final causet before assigning the intermediate transition.  It is
a final-boundary/history rule, not a Markov-local groupoid measure.

## Structural meaning

The two refoliations of the mixed final causet pass through nonisomorphic
intermediate causets.  Their equivalence is therefore not an automorphism of
either intermediate object.  It is a relation between **whole histories**—a
2-morphism connecting two factorizations.

Consequently:

- quotienting the completed history can identify them once;
- quotienting each intermediate object separately cannot know that the two
  channels later reconverge;
- retaining parent-stem provenance preserves the fine isometry;
- erasing that provenance locally requires future-endpoint information.

This is the precise reason the Morita cap is covariant but not Markov-functorial.

## Programme consequence

The stop rule for this line has been reached: do not fit endpoint-aware local
weights.  The minimal coherent architecture is now

```text
labelled/decorated CSG bulk with retained incidence and provenance
        -> completed observer or region boundary
        -> Morita quotient of whole refoliation histories
        -> positive bond-two boundary instrument
```

This is a boundary/history quantum theory, not a theory in which every
reconvergence automatically performs a local coherent erasure.  “Final” need
not mean the end of the universe; it means the boundary of the completed region
whose alternatives an observer's instrument compares.

The more ambitious alternative is to promote provenance and refoliation
2-morphisms to physical higher-categorical state.  That is a new theory, not a
repair of standard CSG, and should be pursued only if the boundary/history toy
model proves inadequate.

## Recommended next construction

Build the minimal **completed-region decoherence functional**:

1. keep fine decorated CSG histories and their certified incidence records;
2. quotient only complete refoliation groupoids at a chosen observer boundary;
3. apply the bond-two positive instrument there;
4. verify normalization under enlargement of the completed region, strong
   positivity, Bell independence for disjoint exterior growth, and recovery of
   the classical CSG diagonal when provenance is unread.

That would turn the accumulated gates into one coherent CST-to-quantum toy
model instead of continuing to modify the local growth law.

Machine record: `morita_groupoid_convolution_gate.json`.  Reproducer:
`morita_groupoid_convolution_gate.py`.
