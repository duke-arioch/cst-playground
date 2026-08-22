# Spectator mixed-diamond channel result

## Why a spectator is necessary

The first mixed full/partial-top diamond starts from a stem with trivial
holonomy memory.  Its ancestral Hilbert space is one-dimensional, so comparing
two coherent paths tests only one prepared state.  An arbitrary interchanger
can always map one pure vector to another; that is too weak to classify a
growth rule.

The minimal nontrivial-domain control begins with one full top already present.
The ancestral carrier is `M3`.  A new full top and a partial top are then added
in either order:

```text
cycle ranks:  2 -> 4 -> 5
              2 -> 3 -> 5

memories:    M3 -> M9  -> M18
              M3 -> M6  -> M18.
```

The product ordering is `M18 = M3(ancestor) x M3(new full) x M2(partial)`.
The two composite memory embeddings coincide exactly.

## Complete channel test

The canonical nonselective Lüders channel for the exact unsharp phase-frame
POVM was applied at each birth.  Instead of testing only the ancestral vacuum,
the complete `M3 -> M18` superoperators were constructed and converted to
`54 x 54` Choi matrices.

```text
lambda   channel residual   Choi-spectrum residual
0.00       0                 0
0.25       0.004465467       0.04763350
0.50       0.01020710        0.09153458
0.75       0.01369928        0.09465483
1.00       0.01388889        0.02777778
```

On the grid `lambda=0,0.01,...,1`, every positive value has both a nonzero
channel mismatch and a nonzero Choi-spectral mismatch.  The smallest positive
grid values are `1.59e-5` and `2.01e-4`, respectively.  At the sharp endpoint
the displayed values are numerically `1/72` and `1/36`.

The exact memory square residual is zero.  The maximum trace-preservation
residual is `4.00e-15`, the minimum Choi eigenvalue is `-5.94e-16`, and an
independent direct-square-root implementation agrees with the closed-form
Lüders superoperator to `6.66e-16`.

## Interpretation

This eliminates two simple explanations of the earlier vacuum result.

1. The mismatch is not special to one initial state: it is a mismatch of the
   complete channels on a nontrivial ancestral memory.
2. It is not removable by a unitary acting only on the final `M18` memory.  An
   output unitary conjugates the Choi matrix and preserves its spectrum, while
   the two spectra differ at every tested positive `lambda`.

The result remains a falsification of **canonical repeated Lüders dynamics**,
not a no-go theorem for all coherent instruments.  Unrestricted CP instruments
close trivially by erasing the input to the maximally mixed state.  A viable
middle class must therefore retain coherence without allowing arbitrary reset.

## Revised dynamical target

The next object should be an outcome-resolved minimal Stinespring isometry for
each birth, with:

1. the endpoint POVM as its pulled-back record observable;
2. the outcome environment retained rather than traced out;
3. translation and causal-automorphism covariance;
4. a single natural interchanger for incomparable births, tested on the full
   ancestral carrier and in spectator contexts;
5. a non-erasure/minimality condition excluding measure-and-prepare resets.

The mathematical task is consequently a classification of covariant pure
instruments and their interchangers, not an unrestricted Choi feasibility
problem.

The first such construction has now been found.  Minimal newborn-only
Stinespring factors close after swapping their retained records for every
`lambda`.  A top-symmetric controlled-clock deformation produces three exact
connection classes `k in Z3`, with interchanger
`R_k(f,p)=omega^(k f p)`.  The nonzero classes form a complex-conjugate pair
and pass full-top permutation, middle-reflection-up-to-coboundary, cocycle, and
hexagon checks.  This supplies a viable non-erasing interaction but does not
select `lambda`.

Machine source and certificate:

- `spectator_mixed_diamond.py`
- `spectator_mixed_diamond.json`
- `coherent_weyl_interchanger.py`
- `coherent_weyl_interchanger.json`
- `coherent_bicharacter_connection_result.md`
