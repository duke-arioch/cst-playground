# The stage-9 conflict is not read-local or potential-memory local

## Decision

The targeted separator census fails.  No combination of the declared bounded
read-core refinements removes the immutable stage-9 aliases.  More strongly,
even the exact intrinsic read class together with the complete exact
coboundary polynomial leaves 60 fixed conflicts unresolved.

Therefore the four-field failure cannot be repaired by adding another motif
of the same Bell-local read core or by retaining higher coefficients of the
existing response potential.  A successful stationary model would need a new
durable context register that the birth is physically permitted to read.

## Bounded read-core separator census

The 233 fixed-row conflicts were reconstructed independently, giving 466
stage-9 arm occurrences and 13 aliased minimal keys.  Ten bounded intrinsic
fields were tested in all 1,023 nonempty combinations:

```text
full five-field local histogram
zero/mod-6 local degree-boundary histogram
old-archive access histogram
reader-colored Hasse edges
reader-colored length-two paths
boundary sectors by reader color
new-event count sector
new-Hasse count sector
old support mask
full-support bit.
```

Nine singleton fields leave all 233 conflicts unresolved.  The full-five-field,
zero/mod-6 local and boundary-color refinements each separate only one arm,
leaving 232 conflicts.  Combining all ten fields still leaves those same 232.
There is no bounded separator in the declared family.

## Exact read-class control

The exact canonical register-aware read class was then used as a deliberately
non-compressive control.  It separates many of the stage-9 occurrences from
their stage-8 aliases, but not all:

```text
fixed conflict occurrences                    233
arm occurrences                               466
arms still aliased under exact read class      224
diamonds fixed on both arms                      60.
```

Those 60 cannot be distinguished by any function of the present intrinsic
read class.  Continuing to add local Hasse motifs would therefore be futile;
the complete local object is already identical.

## Full coherent-potential memory control

The durable-state truncation was tested next.  The original transducer kept
only `(L1,L2)`, while exact coboundary integration supplies a full polynomial
potential.  The following parent-memory refinements were crossed with the
exact read class:

```text
polynomial degree
L3
L4
(L3,L4)
all coefficients above quadratic order
the complete root-normalized polynomial.
```

Every refinement leaves exactly the same 60 conflicts and 224 aliased arms.
Thus the obstruction is not loss of higher coherent coefficients.  Distinct
ambient causal states can have the same complete response potential and offer
the same exact read, yet require different next states for diamond confluence.

## Consequence for the architecture

The finite-horizon stage-8 transducer remains an exact compression, but the
proposed state/input split is not Markovian at the next horizon:

```text
(complete response potential, exact Bell-local read)
```

is not a sufficient causal state.

One must not repair this by appending arbitrary parent geometry.  That would
allow disjoint spectators to influence a transition and undo the
register-aware Bell-causality discipline that motivated the construction.
Any additional state must be a durable register with an explicit supported
read—plausibly incidence-flow provenance, a boundary charge sector, or a
topological memory class.

The database analogy is precise here: a materialized value plus an operation
payload can be insufficient for serializable composition; causal version
context may also be required.  But that context must be part of the physical
register, not a hidden global timestamp.

## Next gate

The next admissible test is a **supported-state separator census** on the 60
remaining diamonds:

1. enumerate durable incidence/homology registers already present in the
   decorated growth construction;
2. retain only registers whose support lies in the transition's accessible
   causal region;
3. test whether a bounded register value separates all 60 exact-read/full-
   potential aliases;
4. if one passes, rerun all stage-9 locality and diamond equations with it;
5. if none passes, abandon the stationary finite-register escape route rather
   than adding unrestricted ambient context.

## Supported structural-state outcome

The follow-up census tests seven archive-relative structural descriptors in
all 127 nonempty combinations. Three singleton fields appear to separate all
60 conflicts, but a support audit rejects each one. Every one of the 120
residual arm occurrences omits the intermediate newborn from its precursor;
nevertheless the successful future-profile, ancestry-histogram and
archive-component descriptors all read outside that precursor. They are
ambient spectator clocks, not admissible registers.

This closes the current-geometry repair. Because the witnesses are
undecorated, it does not yet close conserved history provenance. The final
finite-register gate is an explicit decorated-history lift: transport an
actual incidence/homology value on persistent readable ideals, verify
spectator invariance, and retest the 60 aliases.

That final gate now fails analytically. The identity decoration gives every
history a legal all-zero lift of unit event weight. Both orders of all 60
residual diamonds survive in this neutral sector, where every incidence,
cokernel and cycle value is trivial. Hence the current conserved decoration
cannot be a universal separator, and the finite-register stationary repair is
closed under the existing growth rules.

## Premortem ledger

| Check | Status | Note |
|---|---|---|
| Analytical test first | CLEAN | Exact witness-set separation was used. |
| Observable well-defined | CLEAN | All descriptors are canonical intrinsic reads or root-normalized potentials. |
| Smuggled assumptions | CLEAN | The post-hoc vocabulary is explicit and no pass is promoted to dynamics. |
| Algorithm artifact | CLEAN | Exact read-class and full-potential controls remove compression artifacts. |
| Effect size | CLEAN | Sixty exact contradictions survive the strongest controls. |
| Simplest alternative | CLEAN | Both missing local detail and truncated algebraic memory were rejected. |
| Falsifiability | TRIGGERED | No declared bounded read separator exists; exact local/potential data also fail. |
