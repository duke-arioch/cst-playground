# Handoff: current CST-to-quantum funnel and the theta-network result

## Executive summary

Our current claim is narrower and stronger than “a conservation law evades the
S&S no-go.”  The conservation law changes the kinematics: legal growth acts on
enlarging decorated boundary sectors, and legal internal motion is incidence
flow inside a fixed incidence-image coset.  That places the construction outside
the fixed bare-transition endomorphism algebra assumed by the S&S obstruction.
Conservation alone does not create quantum mechanics.  The quantum sector only
appears after adding coherent cycle memory and the Fibonacci tube conditional
expectation.

The latest theta-network test adds a new selection principle.  Independent
Fibonacci qubits attached to a chosen cycle basis are not physical: four of six
path permutations shear the basis and break that factorized readout.  The
smallest faithful basis-covariant memory is instead a branch qutrit `M3`.
Crucially, this does not require a new elementary qutrit.  Two tube-right qubits
contain exactly two covariant rank-three coordinate corners; each is obtained
by projecting out one oppositely signed joint weight.  This is now our most
specific candidate for the network-gluing rule.

## What the funnel has established

1. **The S&S escape is a hypothesis change, not a loophole.** Growth maps are
   rectangular injections between enlarging decorated sectors; Bell comparison
   is made after matching a conserved interface; and the physical inner product
   is induced from future completion.  We have not disproved the S&S theorem.

2. **The conserved object is incidence structure.** The initially proposed
   opposite-sign vertex flow has zero closure.  Same-sign endpoint shifts are
   changes of an underlying unoriented edge decoration and close on 100% of
   tested reachable states.  Single-vertex shifts also fail.  Reachable states
   within each geometry form the selected incidence-image sector; naive vertex
   charge sum is not the invariant.

3. **Small scalar/static boundary kernels fail.** Product Grams, commuting and
   noncommuting bond-two kernels, geometry-block `D=4`, classical heat flow and
   compressed collision kernels all fail held-out recursion or coherence-anatomy
   gates.  The microscopic event/child bond is essentially extensive.  This
   pushed us from “reproduce the full future Gram” to “close a small physical
   observable algebra after coarse-graining.”

4. **Abelian CST has the right representation but no canonical right factor.**
   `Z3 x Z3` supplies a complex clock character and an `S3` standard doublet,
   but the intrinsic seven-dimensional `C3 + M2` algebra leaks badly under CST
   pullback.  Rapidly growing multiplicities do not canonically select the
   noiseless right `M2`.

5. **Fibonacci tubes provide that missing factor.** On a two-event CST diamond,
   raw `F/R` path dependence is erased exactly by the tube expectation, whose
   range is `C3 + M2`; the retained right `M2` remains noncommutative.  The
   `Z3` clock doublet acts on this same right qubit as the standard `S3` irrep.

6. **Hasse cycles create genuine fixed-charge quantum information.** On the
   four-element diamond, cycle holonomy distinguishes histories with identical
   vertex charges.  Coupling it to tube-right gives `0.811278` bits of
   fixed-charge entanglement.  The `S3`-covariant trine POVM then gives positive,
   normalized quantum-state-dependent growth weights.  Its exact tradeoff is
   `response=eta/3`, `Bell negativity=sqrt(1-eta^2)/2`, so viable persistent
   backreaction requires `0<eta<1`.

7. **Overlapping cycles require cohomological duals and more memory.** The naive
   self-paired local fluxes on two shared-edge diamonds are singular over `Z3`,
   but equivariant dual reads exist uniquely modulo vertex charges.  One `M2`
   cannot faithfully carry `Z3^2`; two tube qubits sew exactly and symmetry makes
   their `eta` values equal, but does not determine the common value.

## New theta-network result

For the five-element Hasse graph `K_(2,3)`, `H1` has dimension two and the six
permutations of the three causal branches produce six distinct basis changes,
four with shear terms.  Conserved holonomy reads transform contragrediently by
`M^(-T)`; this homology/cohomology distinction is essential in characteristic
three.

An exhaustive diagonal-character classification gives:

| memory | faithful and covariant? |
|---|---|
| `M2` | no |
| branch `M3` | yes; 18 character triangles |
| full factorized two-tube `M4` readout | no; only 2/6 basis changes |

The canonical qutrit characters are `((1,1),(0,1),(0,0))`.  Its path-change
intertwiners close below `6.8e-16`, and its joint commutant is scalar, so it
generates full `M3`.  A nine-outcome Hesse SIC gives a positive normalized
path-covariant backreaction read with `0.251629` bits of state/outcome mutual
information.

The important constructive surprise is inside `M2 tensor M2`.  Exactly two of
its four coordinate rank-three corners are covariant:

```text
exclude (2,1): ((1,1),(1,2),(2,2))
exclude (1,2): ((1,1),(2,1),(2,2)).
```

The first is the branch qutrit up to a common global character; the second is
its conjugate.  Thus topology does not say “add a qutrit.”  It says “when two
cycle memories meet, glue them collectively and remove one anti-aligned joint
weight.”

## Status of the central idea

The best current statement is:

```text
decorated sequential growth
  + incidence-image conservation
  + coherent Hasse-cycle holonomy
  + Fibonacci F/R recoupling and tube expectation
  + collective, basis-covariant gluing of cycle memories
  -> a protected noncommutative physical algebra
  -> positive quantum-dependent growth weights.
```

This is a concrete finite toy route around the premises of S&S, not yet a full
CST-to-QG theory.  In particular, the Fibonacci label and the new rank-three
gluing projection have not been derived from bare order, `eta` is not fixed,
and arbitrary-causet Bell causality/Markov consistency and a continuum regime
remain open.

## Recommended next test

Do not fit another kernel.  Build the two-tube gluing map explicitly from the
Fibonacci category (`F`, `R`, evaluation/coevaluation and the existing tube
conditional expectation).  Premortem gate it as follows:

- its image must be one of the two covariant `M3` corners without inserting a
  rank-three projector by hand;
- it must be CP/normalized and commute with all six theta path permutations;
- it must retain the qutrit Hesse/trine response and fixed-charge coherence;
- its complementary fourth state must be null, confined or consistently sent
  to a central sector;
- failure means Fibonacci tube labels alone do not yet explain collective cycle
  gluing, and the enrichment must be enlarged.

## Reproducibility pointers

- `working/core_constraint_funnel.md` — full chronological ledger
- `working/theta_hasse_basis_change.py` — exact latest audit
- `working/theta_hasse_basis_change.json` — machine-readable results
- `working/theta_hasse_basis_change_result.md` — interpretation
- `working/overlapping_diamond_dual_memory.py` — preceding two-cycle audit
- `working/cst_fibonacci_backreaction_instrument.py` — local backreaction family
- `working/cst_fibonacci_cycle_holonomy.py` — fixed-charge cycle coupling
- `working/cst_fibonacci_diamond.py` — first combined CST × Fibonacci closure

