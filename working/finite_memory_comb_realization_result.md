# Finite-memory CP-comb / matrix-product realization gate

## Question

Can one stationary finite-memory completely positive append rule generate the
one-, two-, and three-diamond decoherence kernels?

## Premortem

| Check | Status | Note |
|---|---|---|
| Analytical test first | CLEAN | CP causality and quantum-measure consistency give distinct exact pullback equations. |
| Observable well-defined | FLAG | A CP comb uses partial trace; a quantum-measure cylinder uses a coherent double sum. They cannot be identified silently. |
| Smuggled assumptions | FLAG | The growing public insertion register is separated from the protected archive bond using canonical Lehmer digits. |
| Physical vs algorithmic | CLEAN | Lehmer insertion order is the actual newborn order, not an optimizer coordinate. |
| Effect size | CLEAN | Pullback failures, forced supports, and MPO ranks are exact finite diagnostics. |
| Simplest alternative | CLEAN | The classical zero-interference sector is included as a control. |
| Falsifiability | CLEAN | Linear inconsistency on the positivity-forced support rejects a CP-comb continuation. |

## Two different consistency laws

Write a permutation in its canonical newborn-insertion digits. If `C_n` is
the order Gram matrix, quantum-measure cylinder consistency is

```text
sum_(x,y) C_(n+1)[alpha x, beta y] = (n+1) C_n[alpha,beta].
```

A standard CP comb instead uses partial trace over the emitted insertion
record:

```text
sum_x C_(n+1)[alpha x, beta x] = (n+1) C_n[alpha,beta].
```

The first retains coherent cross-extension terms; the second does not.

## Certified representatives

The previously certified Gram matrices pass the coherent rule but fail the
CP trace rule:

| Sector | Coherent `3->2` | Coherent `4->3` | Trace `3->2` | Trace `4->3` |
|---|---:|---:|---:|---:|
| `z=1` | `4.4e-16` | `8.4e-15` | `2.40` | `3.06` |
| `z=-1/2` | `0` | `8.0e-15` | `1.12` | `0.843` |
| `z=0` | `0` | `0` | `0` | `0` |

Their canonical matrix-product operator ranks are

```text
two diamonds:   4             in each quantum sector
three diamonds: (4,16)        in each quantum sector
classical sector: 1 throughout.
```

Thus the inherited coherent representatives require bond 16, exceeding the
protected `M9` archive. This is not a minimal-bond theorem because the global
representatives are nonunique.

## Simultaneous coherent-plus-CP feasibility

The stronger test searched over all positive representatives satisfying unit
diagonal, both overlap-window compressions, coherent cylinder pullback, and CP
partial-trace pullback.

### Constructive sector `z=1`

At three events a simultaneous solution exists:

```text
constraint residual                   2.66e-15
forced kernel rank                    4
positive support dimension            2
minimum support eigenvalue             1.26795
homogeneous support dimension          0.
```

It is unique. At four events its coherent and trace marginals force a
19-dimensional kernel, leaving only a five-dimensional support. On that
mandatory support the linear equations are already inconsistent:

```text
best linear residual                   0.805886
positive-cone iteration residual       0.809392.
```

This is an analytic obstruction, not failed numerical convergence. Since the
three-event precursor is unique, changing the invisible representative cannot
repair it.

### Suppressive and classical controls

The `z=-1/2` sector admits simultaneous four-event completion with residual
`1.99e-12`, but the displayed solution has MPO bond 15 and retains a
222-dimensional homogeneous space. The `z=0` sector is the trivial bond-1
comb.

## Decision

```text
coherent quantum-measure hierarchy             PASS
certified standard CP partial-trace hierarchy  FAIL
any CP-compatible z=1 four-event continuation  NO-GO
standard finite-memory CP-comb route            CLOSED
current coherent representatives fit M9         NO (bond 16)
all coherent MPO completions below M9 excluded  NO
```

The constructive `z=1` sector is indispensable to the selected one-diamond
interference pattern, so the full theory cannot be an ordinary retained-output
CP comb. This clarifies why the earlier retained-record instrument became
classical: CP trace causality and quantum-measure cylinder causality are
genuinely different structures.

## Remaining route

A quantum-measure-specific matrix-product amplitude law remains possible. It
would use coherent cylinder contraction rather than partial trace, and its
boundary contraction must be part of the dynamics rather than an arbitrary
quantum eraser. The next narrow gate is to search the coherent affine cone for
a positive MPO completion of bond at most nine. A pass would show that `M9`
can carry the quantum-measure transfer; a fail would rule out the presently
selected archive capacity.

Even after such a pass, one further derivation would be required: why CST/Bell
causality chooses the coherent cylinder boundary functional. Without that,
the old readout ambiguity has merely been encoded in tensor-network language.

Reproduction:

```text
python working/finite_memory_comb_realization.py
```
