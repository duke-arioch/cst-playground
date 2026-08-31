# Provenance-retaining frame archive lift

## Verdict

**PASS — THE FRAME EFFECT TOWER HAS A COHERENT, REFOLIATION-COVARIANT
STINESPRING LIFT ON THE ENLARGED ARCHIVE/HISTORY CARRIER.**

The strict same-carrier obstruction was real, but it was caused by discarding
the very provenance that the CST architecture says must remain durable.

## Construction

The canonical coherent dilation of the `n`-carrier frame POVM is

```text
W_n = direct_sum_j sqrt(F_j^(n)).
```

It is an isometry because `sum_j F_j=I`. For a deletion path `p:m->n` with
coisometry `C_p`, embed the coarse input by `C_p^*`, apply `W_m`, and retain:

- the original high-carrier outcome;
- the complete high carrier;
- the coarse public outcome obtained by deleting the named caps.

The archived path dilation is therefore a grouping of `W_m C_p^*`, not a
destructive merge of its quantum sectors.

For every public outcome `k`, its block satisfies the exact Gram identity

```text
A_(p,k)^* A_(p,k) = F_k^(n).
```

Consequently blockwise polar/Stinespring uniqueness supplies an isometric
interchanger between `A_(p,k)` and the canonical target block
`sqrt(F_k^(n))`.

## Refoliation coherence

For two paths `p,q` with the same endpoint, define the archive interchanger
by matching their polar embeddings on the support of each public effect. Then

```text
J_(q<-p,k) A_(p,k) = A_(q,k).
```

For three paths, these satisfy

```text
J_(r<-q) J_(q<-p) = J_(r<-p)
```

on the realized Stinespring image. Their action on the unused orthogonal
complement is arbitrary archive gauge and has no physical matrix elements.

Explicit tests cover:

- every single `4->3` deletion;
- both orders of a `5->3` two-cap deletion;
- all six orders of a `6->3` three-cap deletion;
- `lambda=1,0.9,0.5`;
- permutation covariance of every canonical dilation from three through six
  caps.

All eight gates pass. Maximum residuals are:

| identity | residual |
|---|---:|
| public block Gram | `4.11e-15` |
| complete archive isometry | `4.00e-15` |
| polar factorization | `1.55e-15` |
| path interchanger | `3.78e-15` |
| physical-image cocycle | `3.78e-15` |
| permutation covariance | `1.11e-15` |

## Meaning and price

The enlarged map is globally isometric and therefore preserves the quantum
input on its image. A public classical instrument is obtained by reading or
dephasing the public record; the untouched Stinespring archive is its quantum
purification. Thus this is a no-collapse history-level lift, not a claim that
a classical measurement leaves the compressed carrier undisturbed.

This result is structural. Once the projective effect identity holds,
Stinespring uniqueness guarantees such a provenance-retaining lift. It proves
that the observer law is dynamically consistent with the durable-archive
architecture; it does not select `lambda`, the frame POVM, or a cosmological
state.

The remaining open step is no longer CP existence on this tower. It is to
embed this archive lift into the complete decorated-causet growth 2-functor,
including the existing Weyl interchangers, associator, and arbitrary
non-equiangular completed boundaries.

## Reproduction

```text
python working/support_frame_povm_provenance_archive_lift_gate.py
```
