# Event/child bond rejection and regroup

## Rank gate result

The retained bond was built directly from the growth law.  Its columns are
current decorated CST states and its rows are canonical next children.  Raw
amplitudes are coherently summed inside each child, but only growth events whose
maximal support touches an existing Hasse edge are retained.

The proposed finite bond is rejected before any CP fit:

| stage | matrix shape | rank | stable rank | entropy-effective rank | modes for 99% weight |
|---:|---:|---:|---:|---:|---:|
| 2 | `126 x 10` | 9 | `6.98` | `8.86` | 9 |
| 3 | `4647 x 181` | 180 | `20.09` | `101.69` | 175 |

The unrestricted stage-3 transfer has rank 181, entropy-effective rank `110.68`,
and needs 177 modes for 99% weight.  Overlap filtering therefore removes almost
no predictive dimension: essentially the entire microscopic boundary is copied
into the child bond.  A rank-2, 4, 8, 16 or 32 truncation would be an erasure
ansatz, not a discovered finite memory.

No truncated CP fit or stage-4 prediction was run after this gate failed.  That
was the predeclared stopping rule and prevents a flexible low-rank model from
being presented as evidence for a bond that the spectrum does not contain.

## What the sequence of failures now says

The following increasingly faithful scalar/state-space constructions have all
failed:

```text
static local Gram
joint geometry-charge CP metric
geometry-block full Gram
free incidence heat
classical overlap-conditioned heat
coherent scalar burial adjacency
finite event/child Stinespring bond
```

Yet several structural results survive every failure:

```text
rectangular conserved growth lies outside the S&S fixed-space hypotheses;
Z3 x Z3 is the minimal tested clock plus protected-doublet carrier;
incidence flow is the exact reachable motion;
growth weights factor on disjoint supports and respond on overlaps;
distinct overlapping histories interfere when buried into one child;
the full microscopic boundary record is not finitely compressible.
```

The last item changes the question.  We have repeatedly asked for closure on the
full decorated-state algebra.  Quantum gravity need not preserve that algebra;
it needs a physical observable/process algebra after gauge, null and geometric
information have been coarse-grained.

## New inspiration: close the physical algebra, not the microstate space

The fusion arm already supplies the relevant precedent.  Its successful
universal conditional expectation erases geometry and a left tube index while
retaining

```text
A_phys = C + C + C + M2,
```

a seven-dimensional noncommutative algebra.  Full microscopic fusion data do
not close; the retained right-tube algebra does.  The factorized CST experiment
also proved that the physical clock `M2` can remain noiseless while a separate
metric factor mixes.

The next CST question should therefore be a no-fit algebra-leakage audit:

```text
Does T_n^dag A_phys,n+1 T_n lie in A_phys,n,
after a joint geometry-charge conditional expectation?
```

Measure

```text
epsilon_n = ||(1-P_phys) T_n^dag(A_phys,n+1) T_n||
            / ||T_n^dag(A_phys,n+1) T_n||
```

on a complete matrix-unit basis, not on sampled states.  The target algebra must
contain the protected clock/doublet `M2` and a small geometry center derived from
causal shape sectors.  Stage 4 remains a holdout.  If leakage is small or zero,
the microscopic rank explosion is irrelevant in exactly the same way that a
large environment is irrelevant to a noiseless subsystem.  If leakage is large,
the present abelian decoration is insufficient and the next honest enlargement
is to attach the fusion/tube label itself to CST events.

## Two fallback interpretations

1. **Predictive quotient rather than raw-child SVD.**  The appropriate finite
   dimension may be the Hankel rank between selected physical past and future
   observables, not the rank of the microscopic transfer.  This becomes the
   computational form of the algebra-leakage test.

2. **Nonunique metric as boundary-state data.**  Rectangular growth generically
   has large positive extension freedom.  A unique stage-independent metric may
   be the wrong target; locality and symmetry may define a convex family, with a
   vacuum/cosmological boundary condition selecting one member.  This preserves
   the S&S escape but weakens the claim that CST dynamics alone selects the
   quantum state.

The recommended next experiment is the physical-algebra leakage audit.  It is
smaller and more falsifiable than another kernel fit, and it directly tests the
common mechanism that already succeeds on the fusion side.

## Reproduction

```powershell
python working/event_child_bond_svd.py
```
