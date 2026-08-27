# NPT nullspace gate

The gate does **not pass**: no tested refoliation-invariant, cylinder-null
direction became NPT while global positivity was still certified.  This is a
strong constrained negative result, not yet a proof over the full nullspace.

## Symmetry reduction

The exact action-preserving refoliation subgroup forces full parent permutation
symmetry on 49 of 55 nontrivial endpoint fibers.  Those fibers are
automatically invariant under partial transpose.  The search was therefore
restricted to the six three-parent fibers not covered by that obstruction.

Each exceptional fiber retains only the identity and the reversal of its first
and third parents, so partial-transpose-odd directions are algebraically
possible.

## Threshold search

- invariant orbital sector: 2,500 dimensions;
- exact linear-constraint rank: 74;
- nullity lower bound: 2,426;
- initial directions tested: 353;
- partial-transpose-odd initial directions: 73;
- deterministic local-refinement proposals: 72;
- accepted local improvements: 9.

The raw Gershgorin screen gave a best threshold ratio
`epsilon_NPT / epsilon_PSD = 1.66426`.  Perron/Collatz diagonal balancing,
which remains an upper bound on the absolute whitened spectral radius, reduced
the optimized certified ratio to `1.02647411712`.  A pass requires a strict
ratio below one.

A 260-step, fully reorthogonalized sign-specific Lanczos diagnostic reduced
the estimated ratio further to `1.00377026121`.  It still places global PSD
loss just before NPT onset.  Because this final number is an eigenvalue
diagnostic rather than an a priori bound, it is supporting evidence and is not
used as the certificate.

## Interpretation

This separates two statements that were previously conflated:

1. refoliation symmetry does not algebraically erase every quantum direction;
   the exceptional fibers really do admit partial-transpose-odd responses;
2. those responses appear locked to the boundary of the globally positive
   decoherence cone, so the tested fixed-diagonal three-cylinder model cannot
   move into an NPT interior.

The next useful task is analytical, not a larger random search: determine
whether partial transpose on each exceptional endpoint fiber is a positive map
on the DGC-invariant cylinder-consistent cone.  A proof would upgrade the
observed boundary locking into a finite-depth classical-mediation theorem; a
counterexample would identify the missing optimized direction.


## Scope

This calculation covers a deterministic 2,500-orbital invariant sector, not
the entire full-history cone.  The finite search cannot prove that all 2,426
null directions, or directions outside this sector, remain PPT.  Nor does it
alter the already established completed-boundary quantum functional.
