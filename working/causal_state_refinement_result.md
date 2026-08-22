# Exact causal-state refinement

## Result

The refinement works and reveals a sharp two-level structure:

- the **qualitative support** of future births is strongly compressible and is
  consistent with a small finite carrier;
- the **canonical multiplicities** of those births rapidly reconstruct almost
  the entire causet.

Thus a finite boundary *type* may exist, but it cannot by itself contain the
exact probabilistic geometry. The full causet must continue to supply
combinatorial multiplicities, while the finite type can organize which local
quantum instrument is available.

## Premortem and definition

| Check | Status | Resolution |
|---|---|---|
| Analytical test first | CLEAN | Refinement is exact backward recursion on a finite growth DAG. |
| Observable well-defined | CLEAN | States are unlabelled causets and edges carry intrinsic newborn shapes. |
| Smuggled assumptions | CLEAN | Support-only and multiplicity-sensitive partitions are both computed without growth weights. |
| Physical vs algorithmic | CLEAN | Canonical isomorphism classes remove natural-label order. |
| Effect size | CLEAN | Class counts and compression ratios are reported exactly. |
| Simplest alternative | CLEAN | Structural move combinatorics are not interpreted as emergent dynamics. |
| Falsifiability | CLEAN | Stabilization supports finite memory; continuing class proliferation opposes it. |

At a finite horizon, terminal causets are first identified. Moving backward,
two causets are equivalent when they have the same intrinsic newborn-shape
transitions into the same child equivalence classes. Two variants are used:

```text
support equivalence   : remember whether a colored transition exists;
counting equivalence  : also remember how many precursor ideals realize it.
```

The calculation was repeated with and without preserving the present
`h_sigma` inventory. The future-only version is the genuinely minimal
predictive partition and is the primary result below.

## Exact growth graph

A sparse canonical growth graph reproduces the known unlabelled causet counts:

```text
n             1   2   3    4    5    6     7      8
causets       1   2   5   16   63  318  2045  16999.
```

No dense transfer matrix and no decorated or probabilistic ansatz enters this
census.

## One-step prediction

The coarsest future-only partitions with one birth of lookahead are

| stage | causets | support classes | multiplicity classes |
|---:|---:|---:|---:|
| 2 | 2 | 2 | 2 |
| 3 | 5 | 5 | 5 |
| 4 | 16 | 5 | 13 |
| 5 | 63 | 5 | 32 |
| 6 | 318 | 5 | 76 |
| 7 | 2045 | 5 | 169 |

The support partition stabilizes at five classes from stages four through
seven in this window. Multiplicity classes continue to grow.

## Deeper lookahead

At horizon eight, the future-only class counts are

| stage | causets | support classes | multiplicity classes |
|---:|---:|---:|---:|
| 4 | 16 | 6 | 16 |
| 5 | 63 | 6 | 63 |
| 6 | 318 | 6 | 317 |
| 7 | 2045 | 5 | 169 |

Stage seven has only one-step lookahead and the terminal stage has no
predictive information. For the stages with two or more future births, six
support classes suffice, whereas canonical multiplicity distinguishes:

```text
all 16 four-element causets by horizon 6,
all 63 five-element causets by horizon 7,
317 of 318 six-element causets by horizon 8.
```

Every lumpability residual is exactly zero by independent verification of the
constructed signatures.

## Why multiplicity matters

Support asks only which causal births are possible. Multiplicity also records
how many precursor ideals lead to each isomorphism class of child. It is still
pure causal-set combinatorics, not a chosen probability. Any dynamics that
attaches the same local amplitude to equivalent legal precursor events will
inherit these factors when probabilities are collected on unlabelled causets.

A specially chosen action could cancel or ignore multiplicity, but that would
be additional dynamics. Therefore the census does not prove that every CST
law needs nearly full-causet memory. It proves the conditional statement:

> Exact multiplicity-sensitive prediction cannot be compressed into the small
> qualitative support state in this finite window.

## Relation to the quantum archive

This does not contradict the finite `M9` archive result. The two objects have
different jobs:

```text
full causal set          carries exact structural incidence and multiplicity;
small support type       chooses which local birth/read instrument is legal;
M9 coherent archive     carries the retained qutrit information.
```

The data suggest—but do not yet prove—a finite qualitative carrier of roughly
five or six types. The boundary quantum density could live on a direct sum of
those types tensored with `M9`, while the causet itself supplies the large
classical combinatorial factors. This is much narrower than assigning an
independent density to every causet and avoids asking `h_sigma` to remember
connectivity it demonstrably loses.

## Scope

The evidence is finite-horizon. It does not prove either that support types
stabilize forever or that multiplicity memory is infinite. Decorations were
not included; because the underlying legal structural moves remain, a fully
decorated exact predictor must at least account for this structural split,
although quantum encodings may compress classical predictive states in ways
not tested here.

## Recommended next gate

Characterize the five one-step and six deeper support classes by intrinsic
order invariants and construct their quotient transition table. Then test
whether the same finite table closes across stages four through eight. A
stage-independent closed table would provide the missing finite qualitative
boundary carrier. Failure would reject the apparent plateau as a short-horizon
artifact before any density or action is placed on it.

## Reproduction

```text
python working/causal_state_refinement.py
```

Machine-readable output is in `causal_state_refinement.json`.
