# Multi-horizon naturality of the Hesse geometry quotient

## Verdict

The Hesse comparison quotient survives growth that preserves the cycle rank. It also survives the birth of one new cycle **provided the new cycle is retained as durable memory**.

It does not extend as a sharp, universal quotient across symmetric topology-changing growth:

\[
\boxed{Q_{\rm Hesse}\text{ is valid on a fixed interface, but is not the universal CST boundary functor}.}
\]

The rejecting example is a six-event causet with two automorphic tops. The obstruction is exact and applies to every positive child effect with the required sharp parent pullback, not merely to the factorized extension tested first.

## Three growth cylinders

Begin with the five-event theta causet

\[
0<\{1,2,3\}<4,
\]

whose Hasse graph has cycle rank two. Three births were tested:

| extension | newborn parents | resulting cycle rank |
|---|---:|---:|
| fixed topology | `{4}` | 2 |
| one new cycle | `{1,2}` | 3 |
| symmetric duplicate top | `{1,2,3}` | 4 |

The displayed cycle bases have exact unsigned-incidence residual zero and ranks (2,3,4), respectively.

## Fixed cycle rank passes

Adding a single edge above the old top creates no new cycle. The history coordinates and Hesse boundary qutrit transport unchanged:

```text
naturality residual       0
```

Thus the previous result was not merely a one-stage accident. The comparator is consistent along cylinders that preserve its rank-two cycle interface.

## A newborn cycle must be remembered

When the newborn has two parents, a third independent cycle appears. There are three minimal responses.

### Retain it

Use

\[
Q_3=Q_{\rm Hesse}\otimes I_3.
\]

The boundary grows from dimension (3) to (9). This is still a coisometry, and the parent-to-child naturality square commutes exactly:

```text
coisometry residual       1.11e-16
naturality residual       0
```

### Erase it uniformly

Using the translation-invariant covector

\[
\langle+|=\frac1{\sqrt3}(1,1,1)
\]

preserves cycle-translation covariance, but shrinks the old boundary amplitude by (1/\sqrt3):

```text
parent singular-value ratio       0.577350
naturality defect                 0.172546
```

### Select the zero sector

Using (langle0|) makes the parent square commute exactly, but a cycle translation moves the selected sector to an orthogonal one:

```text
naturality residual               0
translation-covariance defect     1/3
```

This is an exact three-way incompatibility:

\[
\text{immediate erasure}
+\text{ exact parent naturality}
+\text{ cycle-translation covariance}
\quad\text{cannot coexist}. 
\]

Within this minimal cylinder, durable topological memory is not an aesthetic choice; it is forced.

## The symmetric duplicate-top obstruction

Now add a second top (5) above all three middle events. Tops (4) and (5) are exchanged by a causet automorphism. Write the four cycle coordinates as

\[
x=(g,h),\qquad g,h\in\mathbb Z_3^2,
\]

where (g) denotes the old theta cycles and (h) the relative-top cycles. The top swap acts as

\[
(g,h)\longmapsto(g,g-h).
\]

Retaining the new coordinates with (Q_{\rm Hesse}\otimes I_9) gives an exact coisometry and an exact growth square—but it remembers which top was old. The unlabeled top swap changes even the magnitudes of its matrix elements:

```text
top-swap effect defect             1/6
top-swap magnitude defect          1/6
```

Because magnitudes change, no diagonal branch rephasing can repair it.

## Why no other sharp extension can repair it

Let (E=Q_{\rm Hesse}^{\dagger}Q_{\rm Hesse}) be the sharp parent projector, (V) the embedding of the parent cycle slice, and (T) the top swap. Suppose a positive child effect (F), with (0\leq F\leq I), satisfied both

\[
V^\dagger F V=E,
\qquad [F,T]=0.
\]

Since (E) has only eigenvalues zero and one, positivity saturation forces (V\operatorname{ran}E) into the unit eigenspace of (F) and (V\ker E) into its zero eigenspace. Top-swap invariance then requires

\[
E\,V^\dagger T V\,(I-E)=0.
\]

The exact finite calculation gives

\[
\left\|E\,V^\dagger T V\,(I-E)\right\|_{\max}=\frac{2}{9}.
\]

Therefore such an (F) does not exist. This rules out every sharp positive extension with exact parent pullback—not just the tensor-product proposal.

The obvious symmetry repairs confirm the theorem:

| attempted repair | result |
|---|---:|
| average the quotient over the two tops | parent pullback defect `1/12` |
| take the invariant support of both quotient ranges | boundary rank grows to `51`; pullback defect `8/27` |
| double the two conjugate orientation sectors | obstruction remains `2/9` |

## Connected-spectator meaning

The duplicate top is also a concrete connected Bell spectator. Consider later precursors

```text
A = {0,1,2,3,4}
B = {0,1,2,3}.
```

Top (5) lies in neither precursor, but it is causally attached to their common past. Removing it returns the original theta parent. Since an unlabeled automorphism exchanges tops (4) and (5), a quotient that declares one top's cycles “old quantum memory” and the other's “new retained memory” is reading birth provenance, not causal structure.

The failure occurs before a numerical Bell-weight ratio can even be defined consistently. Hence the sharp Hesse proposal fails a prerequisite for full connected-spectator Bell causality.

## What this teaches us

The previous success remains real but narrower:

- decorated rank-two interfaces can support genuine cross-history phases;
- fixed-topology cylinders transport those phases consistently;
- topology creation forces additional durable memory; but
- a sharp old/new split becomes noncovariant when causal symmetry can exchange the cycles.

This is close in spirit to the earlier CAP/CRDT observation: the incompatible requirement is now identifiable. We demanded simultaneously:

1. exact sharp/coisometric comparison;
2. exact inheritance of the old boundary effect;
3. erasure of birth provenance; and
4. covariance under topology-changing causal automorphisms.

The duplicate-top theorem says all four cannot be retained. Keeping provenance would undermine unlabeled CST, and abandoning covariance is unacceptable. The controlled constraint to relax is therefore **sharpness/exact coisometry**, not conservation or causal covariance.

## Premortem ledger

| check | status | note |
|---|---|---|
| analytical test first | CLEAN | Three exact six-event cylinders decide the issue. |
| observable well-defined | CLEAN | Pullback naturality and automorphism covariance are coordinate-independent requirements. |
| smuggled assumption | **CAUGHT** | Tensoring with new memory silently distinguishes old from new topology. |
| algorithm artifact | CLEAN | The rejecting transformation is an unlabeled causet automorphism. |
| effect size | CLEAN | The obstruction is exactly (2/9). |
| simplest alternative | CLEAN | Averaging, invariant support, phase gauge and orientation doubling all fail. |
| falsifiability | **TRIGGERED** | The symmetric duplicate-top cylinder rejects the universal sharp quotient. |

## Next minimal test

Replace the sharp projector by an unsharp positive comparison effect and solve the symmetric extension problem:

> What is the largest nonzero coherent visibility compatible with exact parent/child consistency, top-swap covariance, incidence conservation, and connected-spectator locality?

There are two meaningful outcomes:

- a positive bound (\eta_*>0): topology-changing CST permits quantum geometry, but forces intrinsically unsharp comparison;
- only (\eta_*=0): full naturality drives the boundary read to a diagonal/scalar classical quotient.

That is now the cleanest decisive gate.

## Reproduction

```powershell
python working/hesse_multihorizon_naturality_gate.py
```

The full certificate is `working/hesse_multihorizon_naturality_gate.json`.
