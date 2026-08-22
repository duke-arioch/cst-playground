# Predictive fibers over incidence-cokernel sectors

## Question

What happens if the fiber base is an actual invariant of same-sign incidence
flow rather than the unrelated `Z3 x Z3` order-interface label?

## First causal separator

Use the two-event chain with one Hasse edge. Its unsigned incidence matrix is

```text
B = [1]
    [1].
```

Over `F3`, a cokernel-character basis is `(-1,1)`, so for vertex charges
`q0,q1 in G=Z3 x Z3` the invariant is

```text
I = q1-q0 in G.
```

The ambient 81 charge pairs split into nine sectors of nine states. All 729
tested same-sign translations preserve `I`. Growth from the neutral CST seed
occupies only `I=0`, agreeing with the earlier theorem that the reachable
block is one incidence-image coset.

## Exact one-step predictive census

The existing decorated-CST transfer was enumerated exactly from all 81 parent
states. It produces 1,215 distinct canonical child states, 27
geometry/cokernel public outcomes, and three child geometries.

Because no unique quantum read has yet been derived, several reads were kept
separate:

| Future read | rank in generated `I=0` sector | rank in each other sector |
|---|---:|---:|
| fully resolved amplitude | 9 | 9 |
| fully resolved probability | 9 | 9 |
| coherent geometry/cokernel amplitude | 2 | 3 |
| classical geometry/cokernel probability | 2 | 3 |
| geometry probability only | 2 | 3 |
| qualitative support only | 1 | 1 |

The full rank nine is unsurprising: retaining all child charges preserves the
parent microstate in the event log. After reading only public future geometry
and cokernel data, the generated sector compresses to rank two.

## Two-step horizon control

Starting from the nine reachable chain states:

| Horizon | final states | resolved amplitude rank | public coherent rank | public probability rank | support rank |
|---:|---:|---:|---:|---:|---:|
| 1 | 135 | 9 | 2 | 2 | 1 |
| 2 | 4,071 | 9 | 4 | 2 | 1 |

The probability profiles form exactly two classes at both horizons:

```text
(0,0) charge on both endpoints,
any of the eight equal nonzero charges on both endpoints.
```

This is the neutral/nonneutral orbit already built into the isotropic local
distance law. It is a useful compact state, but not yet a deep derivation.

The coherent result is different: its predictive rank grows from two to four.
Therefore “the invariant-conditioned fiber has dimension two” is true only
for the classical public-probability read. It is not yet a statement about the
quantum decoherence functional.

## Premortem ledger

| Check | Status | Note |
|---|---|---|
| Analytical test first | CLEAN | The cokernel invariant and selected reachable sector were derived before the rank census. |
| Observable well-defined | CLEAN | Resolved, coherent-public, classical-public and support reads are reported separately. |
| Smuggled assumptions | CLEAN | No read is promoted to a unique law; each coarse-graining is explicit. |
| Physical vs algorithmic | CLEAN | Enumeration uses canonical causets and exact transfers, with no sampling or birth-index observable. |
| Effect size | CLEAN | These are algebraic ranks, not noisy effect estimates. |
| Simplest alternative | CLEAN | The rank-two probability result is explicitly identified with the built-in neutral/nonneutral distance orbit. |
| Falsifiability | CLEAN | Loss of sector closure or horizon rank growth rejects bounded invariant-conditioned memory. |

## Decision

```text
actual incidence-invariant base                    CERTIFIED
nine ambient superselection sectors                CERTIFIED
neutral CST selects one sector                     CERTIFIED
old variable-rank translation obstruction          REMOVED
cokernel key alone predictively sufficient         FALSE
classical public-probability fiber                  RANK 2 THROUGH TWO STEPS
coherent public-amplitude fiber                     GROWS 2 -> 4
unique physical predictive algebra                 NOT SELECTED
all-stage bounded fiber                            OPEN
```

This replaces the incorrect moving-key bundle with a sounder architecture:

```text
fixed incidence superselection sector
    -> incidence-flow orbit inside that sector
    -> hidden predictive state for future growth.
```

The next gate should use the already constructed outcome-resolved CP archive
to define the quantum future observable on this actual chain separator. That
will decide whether the coherent rank-four growth is physical, whether a
finite `M9` archive absorbs it, or whether the apparent rank-two probability
state is only a classical shadow.

Reproduction:

```text
python working/incidence_invariant_separator_rank.py
```

