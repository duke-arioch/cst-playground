# Existing-growth redundant holonomy-record trigger: result

## Decision

**FAIL: the existing append dynamics do not generate a redundant public
holonomy record.**

On the first six-event common future with genuine Wilson memory, both the bare
CSG geometry channel and the existing public-Weyl leaf act independently of
the Wilson class `h in F3^2`. After excluding the original cycle carrier from
the alleged reader fragments, one or two newly produced disjoint fragments
have identical conditional states for all nine holonomies.

Consequently:

```text
single-reader Holevo information       0
two-reader Holevo information          0
pairwise trace distance                0
pairwise root fidelity                 1
source off-diagonal before append      1/9
source off-diagonal after append       1/9
source off-diagonal after explicit copy 0
```

The result holds for all four certified positive CSG families. The largest
numerical information residue is `4.44e-16`.

## Why shared causal access is not redundancy

A descendant whose strict past contains the original Wilson square can
compute `h` perfectly. Two such descendants can both do so. But both “reader
fragments” then contain or query the same nine-state source cycle. Their
intersection is nontrivial; they are not tensor-disjoint environment
fragments carrying independently produced copies.

This is analogous to two database clients querying the same durable row. It
establishes accessibility, not redundant record creation. Once the source
cycle is cut away, the new fragments contain exactly zero information about
`h`.

## Controls

### Explicit sharp copy

Adding the controlled copy gives each reader the full

\[
I(h:R)=\ln 9=2.197224577336
\]

and makes every pair of conditional reader states orthogonal. Tracing a reader
dephases the source exactly. This verifies the diagnostic, but the copy is the
additional publication law being tested—it is not present in bare growth.

### Free Wilson-conditioned cap response

The earlier existence witness with `p(0)=3/4` and `p(h!=0)=1/4` creates a
noisy record of the two symmetry orbits:

| record | information (nats) |
|---|---:|
| one cap | `0.0531631` |
| two counterfactual iid caps | `0.0997030` |
| infinite-reader zero/nonzero ceiling | `0.3488321` |
| faithful full-`h` record | `ln 9 = 2.1972246` |

All eight nonzero holonomies remain mutually indistinguishable. Moreover,
`p0,p1` are free coupling inputs, and the two-iid-cap repetition is not a
certified nested dynamics. This is evidence that a chosen backreaction can
create partial records, not that CST supplies a trigger.

## Interpretation

The result closes the most economical dynamical escape:

```text
cycle becomes available
        does not imply
existing future growth redundantly broadcasts it
```

The current model supports three distinct regimes:

1. coherent/no publication—realized by bare CSG plus the existing leaf;
2. partial orbit record—possible after choosing a free Wilson response;
3. sharp faithful publication—realized by the additional controlled-copy law.

The present axioms select the first as the unmodified channel but do not derive
a transition to the third. Publication therefore remains a new law or a
cosmological state/boundary condition.

## Premortem audit

| Check | Status | Note |
|---|---|---|
| 1. Analytical test first | CLEAN | The `I_h tensor Phi` factorization fixes the baseline answer before simulation. |
| 2. Observable well-defined | CLEAN | Reader fragments exclude the original cycle; trace distance, fidelity, Holevo information, and source dephasing are used. |
| 3. Smuggled assumptions | CLEAN | Sharp copy and `p0,p1` response appear only as named controls. |
| 4. Physical vs artifact | CLEAN | Every holonomy, exact outcome alphabet, and four CSG families are checked without sampling or natural labels. |
| 5. Effect size | CLEAN | Baseline information is exactly zero; sharp-copy information is `ln 9`. |
| 6. Simplest alternative | CLEAN | Apparent perfect access is explained by both descendants sharing the source cycle. |
| 7. Falsifiability | CLEAN | Any `h`-dependent new fragment, source dephasing, or orthogonal existing reader record would reverse the verdict. |

## Reproduction

```powershell
python working\support_existing_growth_holonomy_redundant_record_trigger_gate.py
```

Machine ledger:
`support_existing_growth_holonomy_redundant_record_trigger_gate.json`.

