# Three transaction coordinates select a unique relative response law

## Question

The relative access-port architecture

```text
F_e = p_e [I + epsilon u_mu(e) A]
```

previously compressed 282 readable transition occurrences to 28 logical-port
classes, but left six generic or eight symmetric coefficient directions after
the original seed was fixed.  Which of the eight fields in that port signature
are actually necessary?

Every subset of the eight canonical fields was searched in increasing size.
Identical occurrence partitions were deduplicated.  A candidate passed only if
its coefficient and augmented ranks agreed exactly for all six scalar growth
baselines.

## Exact gate

| selected blocks | subsets | distinct partitions | generic passes | all-baseline passes |
|---:|---:|---:|---:|---:|
| 0 | 1 | 1 | 0 | 0 |
| 1 | 8 | 6 | 0 | 0 |
| 2 | 28 | 13 | 0 | 0 |
| 3 | 56 | 14 | 12 | 12 |

Thus no zero-, one-, or two-field interface works.  Three fields are necessary
and sufficient within the declared vocabulary.  The 12 passing descriptions
represent only four distinct occurrence partitions.

The most compressed passing partition is

```text
b = does the precursor contain the other cycle-completion event?
d = increase in dependency-closed access-core size
i = number of source-core events contained in the precursor.
```

It has 12 realized port classes rather than 28.  Its exact system has 129
variables and rank/augmented rank `128/128` for every baseline.  The projected
`u`-coefficient dimension is zero for every baseline:

| baseline family | `u` dimension after fixed seed |
|---|---:|
| uniform | 0 |
| transitive percolation, three controls | 0, 0, 0 |
| generic positive CSG, two controls | 0, 0 |

The continuation is therefore unique once the seed normalization and sign are
chosen.  Different scalar baselines may produce different numerical `u`
tables; uniqueness is relative to each fixed baseline, not an assertion that
one numerical table is baseline-independent.

## Why three syntactic versions are the same

For all 282 readable occurrences in this census,

```text
marked completion lies in precursor                     always true
core-size increase                                      1 + retained count
retained dependencies lying in precursor                all of them.
```

Consequently `d` can equivalently be represented by either the retained
dependency count or the retained-in-precursor count.  The three encodings all
induce the same 12-class partition.  The realized `(b,d,i)` classes and their
occurrence multiplicities are

```text
(0,1,3):49  (0,1,4):16  (0,1,5):5
(0,2,3):35  (0,2,4): 3  (0,3,3):13
(1,1,4):49  (1,1,5):26  (1,1,6):13
(1,2,4):44  (1,2,5): 8  (1,3,4):21.
```

The full 28-class control exactly reproduces the previous dimensions
`(8,8,8,8,6,6)`.  This guards against obtaining the new uniqueness by changing
the equations or seed.

## Interpretation

The minimal port is naturally transaction-like.  A readable birth need not
know the absolute causet, the absolute access core, `(rho,m)`, archive-category
vectors, or the full unread environment.  Its relative archive operator needs
only

```text
cross-channel flag       whether it also touches the other completion
write footprint          how much dependency-closed core the update installs
read footprint           how much of the existing core its precursor reads.
```

This strengthens the database-log picture without replacing CST events by
database records.  Events remain causal births; the decoration responds to the
logical operation induced by a birth on a dependency-compacted archive.

The important dynamical gain is selection.  The 28-field description was too
expressive and admitted spurious coefficient freedom.  Requiring the operator
to factor through the minimal read/write/cross-channel port removes that
freedom completely at this census depth.  In this precise sense, locality plus
minimal interface complexity selects the response law rather than merely
parameterizing it.

## Scope and next gate

Minimality is proved only among subsets of the eight declared fields and for
the canonical marked-state graph through stage six.  It is not yet a theorem
for arbitrary causets or longer growth histories.

The next gate should solve and display the 12 exact coefficients for each
baseline, test whether they obey a simple closed formula in `(b,d,i)`, and then
carry this same three-coordinate interface one birth farther.  A simple formula
that survives the next stage would turn the finite uniqueness result into a
credible candidate local law; failure at the next stage would identify the
first missing port coordinate.

Machine-readable output:
`completion_location_logical_port_ablation_gate.json`.

