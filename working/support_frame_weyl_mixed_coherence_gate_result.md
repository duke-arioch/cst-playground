# Mixed frame/Weyl coherence typing gate

## Verdict

**THE TWO COHERENT STRUCTURES CURRENTLY FORM AN EXTERNAL PRODUCT, NOT ONE
INTERACTING GROWTH 2-FUNCTOR.**

Their mixed squares close exactly, but only because the frame archive and the
Weyl/associator package act on separate certified factors. No nontrivial
shared action is already forced by the model.

## Classification

For the equiangular `n`-cap carrier, full `S_n` covariance gives the familiar
decomposition into trivial and standard representations. Its operator
commutant therefore has dimension two. Requiring an operator also to preserve
every individual cap effect reduces that commutant to scalars:

| `n` | `S_n` carrier commutant | also preserving every cap effect |
|---:|---:|---:|
| 3 | 2 | 1 |
| 4 | 2 | 1 |
| 5 | 2 | 1 |
| 6 | 2 | 1 |

Likewise, the centralizer of the full `S_n` action on cap outcomes has size
one for every tested `n`. Analytically this is the trivial center/natural
centralizer statement for the transitive cap action at `n>=3`.

Thus a Weyl charge cannot act nontrivially on the frame observables while
remaining natural under every cap permutation. It may contribute sector
phases that are invisible to all cap effects, but those do not constitute an
interaction.

## Tensor-product control

Using the actual two-order `5->3` archive interchanger, a nontrivial Weyl
bicharacter phase, and a nontrivial associator-character slice gives

```text
[J_archive,R_Weyl]       = 0,
[J_archive,alpha]        = 0,
J_archive R_Weyl alpha  = alpha R_Weyl J_archive
```

with residuals `0`, `0`, and `2.26e-16`. This is valid coherence, but it is
the external tensor product. Calling it a mixed hexagon would overstate what
was proved.

## Smallest possible bridge

After choosing an oriented three-cap frame, a genuine order-three rotation
does act on the frame carrier and permute its cap effects. Its cube is the
identity and its effect covariance is exact. But it does not commute with
reflection:

```text
||U_rotation U_reflection - U_reflection U_rotation|| = sqrt(3).
```

So this action is unavailable on the unoriented fully `S_3`-natural frame.
The existing reflection-conjugate orientation doublet could accommodate it by
swapping the two orientations, but identifying that doublet with a cyclic cap
frame is an additional named bridge—not a consequence of the present frame
POVM or incidence archive.

## Consequence

The program now has two separately coherent pieces:

1. a projective frame observer with provenance-retaining archive
   interchangers;
2. a decorated-history Weyl interchanger and associator.

They can coexist consistently. They do not interact without a
decoration-dependent observer law or an oriented/colored cap structure. The
next honest construction is therefore a **conditional oriented-doublet
bridge gate**: let the two orientation sectors carry conjugate `Z3` cap
rotations, make reflection exchange them, and test the genuinely overlapping
mixed square and pentagon. A pass would produce the first nonfactorizing local
piece of the desired growth 2-functor.

## Reproduction

```text
python working/support_frame_weyl_mixed_coherence_gate.py
```

All `8/8` classification and control gates pass.
