# CST support locality of the canonical memory blocks

## Verdict

**Support locality does not select one Wedderburn block.**

Every axis in the 72-state carrier is backed by a genuine past-closed Hasse
cycle: full tops `A,F` have individual cycle rank two, while partial tops
`P,Q,R` have individual cycle rank one.  The gate therefore does not label a
tensor factor “local” merely because it appears in a product decomposition.

The exact local-commutant frontier is:

| carrier axes | past-closed events | cycle rank | invariant algebra dimension | noncommutative? |
|---|---:|---:|---:|---|
| identity | 0 | 0 | 1 | no |
| A+F | 6 | 4 | 10 | yes |
| P+Q+R | 7 | 3 | 2 | no |
| A+F+P+Q+R | 9 | 7 | 60 | yes |

The first noncommutative invariant algebra appears on the unique region
`A+F`, containing
`6` events and cycle rank
`4`.  But that one regional
algebra acts noncommutatively on
`4` quantum blocks
and gives full control of all
`3` qubit blocks.
The region is unique; the memory sector is not.

Decomposing that regional algebra gives

```text
2 M_1(C) + 2 M_2(C)
```

It contains `2` independent
qubit factors, not one.  Therefore moving from global blocks to the canonical
earliest regional algebra does not repair the selection problem.

## Block-by-block audit

| block | `m` | `d` | central projector local on | first noncommutative control | first full `M_m` control | status |
|---|---:|---:|---|---|---|---|
| M1-d2-1 | 1 | 2 | A+F+P+Q+R | none | identity | collective classical sector |
| M1-d2-2 | 1 | 2 | A+F+P+Q+R | none | identity | collective classical sector |
| M1-d2-3 | 1 | 2 | A+F+P+Q+R | none | identity | collective classical sector |
| M2-d2-1 | 2 | 2 | A+F+P+Q+R | A+F | A+F | global sector; proper-region control |
| M2-d2-2 | 2 | 2 | A+F+P+Q+R | A+F | A+F | global sector; proper-region control |
| M2-d2-3 | 2 | 2 | A+F+P+Q+R | A+F | A+F | global sector; proper-region control |
| M3-d6-1 | 3 | 6 | A+F+P+Q+R | A+F+P+Q+R | A+F+P+Q+R | global sector and control |
| M6-d6-1 | 6 | 6 | A+F+P+Q+R | A+F | A+F+P+Q+R | global sector; proper-region control |

Here a region is reported only when the statement is exact up to
`1.0e-09`.  “Full control” means that compressing the
region-supported invariant algebra to the central sector spans all `m^2`
memory operators.  It does not assume a preferred basis inside `M_m`.

All `8` canonical central projectors require
the entire nine-event carrier; the number readable on a proper past-closed
subregion is `0`.

The key obstruction is `the unique earliest quantum region controls several global central sectors, while no sector projector is locally readable`.  No unique
quantum block is distinguished by the smallest past-closed event support,
cycle rank, projector readability, onset of noncommutativity, or full-control
threshold.

## Physical interpretation

The blocks are not open-cut artifacts: they live on the completed carrier and
all axes used in their support tests are closed cycle records.  But their
central sector labels are collective.  A local region can act nontrivially on
several sectors without locally measuring which global central sector the
universe occupies.  Selecting a sector first and then calling its matrix
factor “the local memory” would reverse this logical order.

Thus the locality gate closes the proposed selector rather than killing the
quantum algebra.  The remaining choice is genuinely state/boundary data or a
new scale-dependent law; it is not hidden in causal support bookkeeping.

## Premortem ledger

| Check | Status | Note |
|---|---|---|
| Analytical test first | CLEAN | All 32 tensor supports and their exact past closures are exhausted. |
| Observable well-defined | CLEAN | Projector readability and block control are reported separately. |
| Smuggled assumptions | CLEAN | No block, state, or response operator is selected. |
| Physical vs algorithmic | CLEAN | Central projectors and intersection dimensions are basis-invariant. |
| Effect size | CLEAN | Results are integer algebra dimensions and exact support thresholds. |
| Simplest alternative | FLAG | Equal locality profiles leave boundary-state choice as the simpler explanation. |
| Falsifiability | CLEAN | One uniquely earliest closed-support quantum block would have passed. |

The FLAG stops any claim that locality has derived a preferred memory channel.

Reproduction:

```text
python working/support_commutant_block_locality_gate.py
```
