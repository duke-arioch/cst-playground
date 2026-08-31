# Null-complete provenance-resolved module instrument gate

## Verdict

**THE MODULE LAW EXTENDS THROUGH THE COMPLETE THREE-CAP FRAME INSTRUMENT,
INCLUDING NULL, AND THROUGH EVERY TESTED DELETION PATH—BUT ONLY WHEN THE
RETAINED CONTEXT REMAINS IN THE ARCHIVE.**

This sharpens the previous module-pentagon pass.  The hidden `Z3` module label
can be carried through the actual POVM/Stinespring instrument, not merely its
abstract coherence equations.  Deleted cap outcomes can merge publicly into
null without destroying the module orbit because their original outcomes and
module labels remain orthogonal archive sectors.

At the same time, a single context-free high-carrier action is linearly
impossible already at `4 -> 3`.  Provenance is therefore load-bearing.

## Instrument construction

For module orbit `X=Z3`, the public frame effects are

```text
E_k = I_X tensor F_k.
```

The public read forgets `X`, while the Stinespring archive retains it.  In
particular, public outcome `0` is a single null label but contains all three
orthogonal hidden module sectors.

For a deletion path `p:m->3`, use

```text
I_X tensor (W_m C_p^*)
```

and coarse-grain the original null outcome plus every deleted cap outcome to
public null.  Neither the original high outcome nor `X` is erased.  The
history action cycles the retained oriented triple and fixes deleted caps,
blockwise in the durable deletion context.

## Exhaustive finite audit

The test includes three values of `lambda`, every retained triple, and every
deletion order:

```text
4 -> 3:   4 paths
5 -> 3:  20 paths
6 -> 3: 120 paths
total: 3*(4+20+120)=432 paths.
```

| observable | maximum residual |
|---|---:|
| canonical module-instrument isometry | `1.33e-15` |
| public module-resolved effect identity | `9.99e-16` |
| canonical history-action covariance | `5.55e-16` |
| canonical module-associator naturality | `0` |
| deletion comparison covariance | `4.02e-15` |
| public record/coarse-map covariance | `0` |
| path-dilation covariance | `3.95e-15` |
| module path covariance | `3.95e-15` |
| path module-associator naturality | `0` |
| public-block module Gram identity | `4.77e-15` |
| module path isometry | `5.55e-15` |

All nine classification gates pass.

For a path deleting `r` caps, the public null block retains exactly

```text
3*(1+r)
```

orthogonal `(module label, original null/deleted outcome)` archive sectors.
Thus public forgetting is compatible with global coherence precisely because
the universe does not erase the provenance.

## Strict context-free control

The control asks for one high action `X` descending through all four `4 -> 3`
comparisons.  It gives `X` every advantage:

- `X` may be any complex linear map, not necessarily unitary;
- each target triple may independently choose either orientation;
- each target may independently choose any cube-root phase;
- a second control lets `X` act jointly on the full module-plus-carrier space.

All `6^4=1296` target assignments were tested for each `lambda`.  The best
relative least-squares residual is

```text
0.594088526.
```

The same value persists after allowing joint module/carrier action.  Hence no
strict context-free action exists even at the linear level.  The successful
construction is genuinely pseudonatural on provenance-resolved context
blocks, not strict naturality disguised by notation.

## Interpretation and remaining freedom

This closes the most immediate null-branch loophole in the module construction
and extends it through every deletion context up to six caps.  It also explains
why repeated same-carrier attempts failed: compressing away context demands
one operator satisfy mutually incompatible oriented descents.

The result remains conditional.  The model must retain both the `Z3` module
orbit and the deletion/context record.  The current axioms do not select an
all-depth distribution or field of oriented triples.  The next problem is no
longer local CP consistency; it is global contextual gluing:

1. define an all-`n` provenance/context index category;
2. prove its blockwise module interchangers obey deletion-order cocycles on
   the physical Stinespring image; and
3. test overlap descent when two retained triples share caps.

## Premortem conclusion

Null was audited as a full hidden-sector branch rather than a scalar public
label.  Every triple and deletion order was included.  The simplest
context-free alternative was allowed arbitrary linear freedom and still
failed by an order-one margin.  The pass therefore belongs specifically to
durable provenance-resolved dynamics.

Reproduction:

```text
python working/support_module_frame_instrument_null_deletion_gate.py
```

