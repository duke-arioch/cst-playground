# Unread-edge quotient reveals a dependency-closed causal access log

## Construction

Read locality requires the archive-coupled potential to remain unchanged on
every transition whose precursor cannot read the old `H1` archive.  Contracting
all such transitions therefore gives the minimal state quotient on which any
read-local potential can vary.

The canonical marked graph through stage seven contains

```text
marked states             396
unread transitions        438
readable transitions      282.
```

The unread quotient has 117 components.  The number of distinct components
present at successive stages is

```text
stage 4       1
stage 5       3
stage 6      16
stage 7     117.
```

## Exact normal-form result

Orient every unread edge from parent to child and reverse-reduce a state by
deleting unread births.  Every one of the 396 states has exactly one irreducible
normal form.  Equivalently, every quotient component has one and only one
unread-reduced core.

The cores first appear by stage as

```text
stage 4 core       1
stage 5 cores      2
stage 6 cores     13
stage 7 cores    101.
```

There is also no history ambiguity in the number of archive-reading births.
For every canonical causet, all growth histories contain the same number of
readable operations.  That number is exactly

```text
# new events in the causal future of the marked completion c.
```

The core is nevertheless richer than a read counter.  Later readable events
may causally depend on earlier unread events, so dependency-preserving
reduction must retain those events.  Among the 117 irreducible cores,

```text
unread dependency overhead 0       31 cores
unread dependency overhead 1       52 cores
unread dependency overhead 2       34 cores.
```

Thus the normal form is a dependency-closed access log, not merely the list or
count of archive reads.

## Not a homology charge

The quotient count 117 is not a power of three and does not have the form of a
`Z3` character-sector count.  The predeclared intrinsic feature bases contain
nonconstant unread invariants, but their joint content reduces to ten labels,
principally the numbers of completion-exclusive and common-future events.
Those labels do not classify the quotient: up to 26 distinct access cores share
one label.

The component is therefore not just the incidence-flow/homology charge.  It
retains the causal organization of operations that accessed that charge.

## Cross-check against the harmonic gate

Using one potential variable per quotient component gives, for every one of
the six baseline controls,

```text
quotient variables                 117
coefficient rank / augmented rank  50 / 50
affine dimension                    67.
```

This exactly reproduces the previous unrestricted harmonic result.  The
quotient loses no read-local dynamics and introduces none.  All readable
transitions cross between distinct components; there are 143 distinct
nontrivial component edges.

## Interpretation

The result supplies a concrete version of the database-log analogy:

```text
causet events          immutable causal log entries
unread births          archive-state no-ops
readable births        archive-state operations
unread quotient core   dependency-preserving compacted access log.
```

This is not yet a selected growth law.  The quotient still supports 67
harmonic directions, and its 117 states at this finite horizon are not a small
fixed charge alphabet.  What has been gained is the correct candidate state
object on which a law should act.

## Next gate

Test Markov sufficiency, or lumpability.  For two full causets in the same
access-core component, aggregate the scalar growth probabilities by target
component and compare them exactly.

Two versions matter:

1. strong lumpability, including the probability of an unread self/no-op;
2. jump-chain lumpability, conditioning on the next readable core update.

If the jump chain is lumpable, the access core has autonomous dynamics and
unread geometry supplies only a variable waiting time.  If it fails, the core
must remain coupled to the surrounding causal geometry or carry an additional
environment register.

Machine-readable output:
`completion_location_unread_quotient_gate.json`.

