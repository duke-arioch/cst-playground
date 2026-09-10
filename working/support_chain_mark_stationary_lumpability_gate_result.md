# Actual-chain stationary lumpability gate

## Verdict

STATIONARY INFORMATIVE LUMPABILITY FAILS. THE NINE ACTUAL CHAIN MARK LAWS HAVE ROW-DIFFERENCE RANK EIGHT, SO EVERY FIXED STOCHASTIC READ WITH A CONTEXT-INDEPENDENT OUTPUT LAW IS CONSTANT IN THE MARK AND ERASES IT. NO NONTRIVIAL DETERMINISTIC PARTITION WORKS, EVEN WHEN A DIFFERENT PARTITION AND OUTPUT RELABELING ARE ALLOWED IN EVERY CHARGE CONTEXT.

This gate changes no law and adds no type. It asks only whether the
existing one-edge decorated-CST mark kernel can supply the fixed
context-independent newborn state required by D41.

## All stochastic reads at once

Let `P` be the `9 x 9` matrix `P(phi|q)` and let `R(a|phi)` be
any fixed finite stochastic read. A stationary output state requires

```text
P_q R = mu   for all q.
```

The eight row differences have rank
`8` and nullity `1`. Their smallest
nonzero singular value is
`0.131476`, while the constant
vector residual is `1.076e-16`.
Therefore every column of `R` is constant in `phi`: the only fixed
stationary stochastic reads discard the mark completely and prepare
an externally chosen output distribution `mu`.

## Fixed deterministic partitions

Every set partition of the nine marks was tested. `min TV` is the
smallest possible worst-context distance for one global partition.

| output types | partitions | exact stationary | min TV |
|---:|---:|---:|---:|
| 2 | 255 | 0 | 0.157089 |
| 3 | 3025 | 0 | 0.182701 |
| 4 | 7770 | 0 | 0.208314 |
| 5 | 6951 | 0 | 0.233927 |
| 6 | 2646 | 0 | 0.259539 |
| 7 | 462 | 0 | 0.285152 |
| 8 | 36 | 0 | 0.310765 |
| 9 | 1 | 0 | 0.336377 |

## Moving-partition control

As an intentionally overpermissive control, every charge context
may choose a different deterministic partition and may relabel its
outputs. Even then, no common nontrivial output law exists.

| output types | common laws | closest q0/q1 TV |
|---:|---:|---:|
| 2 | 0 | 0.001037 |
| 3 | 0 | 0.008192 |
| 4 | 0 | 0.016384 |
| 5 | 0 | 0.032767 |
| 6 | 0 | 0.075801 |
| 7 | 0 | 0.118834 |
| 8 | 0 | 0.161868 |
| 9 | 0 | 0.336377 |

The closest case is binary and still has TV
`0.001037`,
more than seven orders of magnitude above the audit tolerance.

## Programme consequence

The nine-state birth flux from the previous bridge classification
cannot acquire D41's fixed iid state through any fixed informative
postprocessing of the actual one-edge mark. This one-edge obstruction
is sufficient to block an all-context stationary type law.

The remaining logical choices are now explicit and none is adopted:

1. retain D41's type state as independent cosmological input;
2. change the decorated mark kernel; or
3. replace fixed-alphabet D41 by a context/archive-dependent
   backreaction theorem and rederive normalization, Bell causality
   and DGC from the joint transition law.

The third option is the only route that uses the existing conserved
kernel without erasing its information, but it is new theorem work,
not an automatic continuation of D41.

## Premortem

| check | status | note |
|---|---|---|
| 1. Analytical test first | `CLEAN` | Rank/nullspace decides every fixed stochastic read before the partition census. |
| 2. Observable well-defined | `CLEAN` | The observable is the complete normalized conditional mark law P(phi|q), not a selected moment or gauge-dependent amplitude. |
| 3. Smuggled assumptions | `CLEAN` | A fixed read is exactly the stationary-alphabet hypothesis; charge-dependent partitions are reported separately as a stronger control, not accepted physics. |
| 4. Physical vs artifact | `CLEAN` | The source kernel and all finite partitions are evaluated deterministically; no sampler or optimization is used. |
| 5. Effect size | `CLEAN` | The smallest moving-partition gap and smallest nonzero singular value are reported against a 1e-10 tolerance. |
| 6. Simplest alternative | `CLEAN` | The trivial constant stochastic channel is isolated explicitly: it achieves stationarity only by erasing the mark. |
| 7. Falsifiability | `CLEAN` | A nonconstant null vector or any common nontrivial partition law would falsify the obstruction. |

## Reproduction

```text
python working/support_chain_mark_stationary_lumpability_gate.py
```
