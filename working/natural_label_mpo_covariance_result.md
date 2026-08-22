# Natural-label covariance and causal-separator memory

## Question

Does the canonical newborn-insertion MPO bond measure intrinsic causal memory,
or the cost of serializing an unphysical natural labeling?

The test is necessary because the four births `A,B,C,D` are incomparable. All
24 natural labelings describe the same unlabeled order configuration and must
be treated as gauge.

## Premortem

| Check | Status | Note |
|---|---|---|
| Analytical test first | CLEAN | All 24 relabelings can be enumerated exactly. |
| Observable well-defined | FLAG | Sequential Lehmer MPO rank was not known to be generally covariant. |
| Smuggled assumptions | FLAG | Identifying a serialization bond with the protected `M9` archive required an unproved encoding theorem. |
| Physical vs algorithmic | FLAG | Natural birth labels are gauge for incomparable births. |
| Effect size | CLEAN | The rank jump is exact: `9 -> 16`. |
| Simplest alternative | CLEAN | A physical separator quotient is tested directly. |
| Falsifiability | CLEAN | Rank invariance across all 24 labels was the gate. |

The flags motivate the audit and forbid interpreting the serial rank as
physical capacity before it passes.

## Serialization audit

For each event relabeling, the same `C4` was transformed and then recoded in
the canonical Lehmer digits of the new natural labeling.

| Representative | Rank distribution over 24 natural labels |
|---|---:|
| constructive physical bond-16 | `[4,16]` in 24/24 |
| suppressive physical bond-16 | `[4,16]` in 24/24 |
| suppressive serial bond-9 | `[4,9]` in 12/24; `[4,16]` in 12/24 |
| constructive non-PSD affine bond-9, `6+3` | `[4,9]` in 12/24; `[4,16]` in 12/24 |
| constructive non-PSD affine bond-9, `7+2` | `[4,9]` in 12/24; `[4,16]` in 12/24 |

The 12/12 split is not permutation parity: rank-nine and rank-16 cases each
contain both even and odd relabelings. It is a subgroup-chain/serialization
effect.

Therefore the suppressive bond-nine certificate is not a covariant `M9`
realization. Its worst-natural-label serial rank is 16, just like the
constructive representative. The previous sign-sensitive archive-capacity
interpretation is withdrawn.

## Intrinsic separator replacement

The sewing construction already provides physical cylinder maps. Let `N_L`
restrict a four-order history to `ABC`, and `N_R` restrict it to `BCD`. The
cross-Hankel matrix

```text
H_BC = N_L C4 N_R^T / 4
```

measures predictive coupling between the two observable regions across their
shared `BC` separator. Under event relabeling, both the kernel and the charts
are relabeled.

| Representative | Cross-Hankel rank | Chart ranks | Shared-order sector ranks | Covariance residual |
|---|---:|---:|---:|---:|
| constructive physical | 4 | `4,4` | `3,3` | `1.11e-16` |
| suppressive physical bond-16 | 6 | `6,6` | `3,3` | `1.11e-16` |
| suppressive serial bond-9 | 6 | `6,6` | `3,3` | `1.11e-16` |

These ranks are invariant under all 24 natural labels and are numerically no
larger than nine. Thus both interference signs have small **order-sector**
causal-separator memory; the apparent rank-16 obstruction belongs to the
complete order log. This does not yet embed that order memory into the
independent holonomy-character `M9` register.

The two suppressive global representatives differ at the separator by
`0.03685` entrywise despite having the same rank. Separator rank establishes
capacity, not selection of a unique process.

## Interpretation

The database analogy is useful at exactly this distinction:

```text
raw serialized transaction log       -> natural-label Lehmer MPO
causally relevant materialized view  -> separator predictive quotient.
```

A physical theory may retain a compact causal state while its gauge-redundant
audit log is arbitrarily expensive to serialize. CST general covariance says
the latter cost cannot define a fundamental archive dimension.

## Decision

```text
serial MPO rank generally covariant             NO
suppressive serial bond-9 certificate intrinsic NO
rank-16 serial obstruction physical             NO
separator predictive rank generally covariant   YES
tested order-separator dimension <= 9            YES (ranks 4 and 6)
embedding into character M9                      NOT PROVED
unique separator dynamics selected               NO
all-stage physical-algebra closure proved        NO
```

The SOS/positivity grind is paused because it addressed a noncovariant
serialization constraint. The next gate is functorial closure of an invariant
causal-cut observable algebra under growth. It must show that the separator
predictive state, including decorations and conserved incidence data, evolves
without leakage and remains bounded beyond this four-birth test.

## Joint-decoration follow-up

The combined order-plus-decoration cross-Hankel matrix has unconditional rank
52, not at most nine. It decomposes over the nine public shared labels
`(h1,h2) in Z3^2` with ranks `[4,6,6,6,6,6,6,6,6]`. Therefore the covariant
replacement is a public-keyed bundle of hidden fibers of maximum rank six,
not one unconditional `M9`. See `decorated_separator_memory_audit_result.md`.

Reproduction:

```text
python working/natural_label_mpo_covariance.py
python working/causal_separator_memory_audit.py
python working/decorated_separator_memory_audit.py
```
