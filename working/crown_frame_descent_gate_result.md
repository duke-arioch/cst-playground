# Crown frame: incidence faithfulness versus unique descent

## Question

Do the incidence archive or overlap-coherence equations force the six proper colourings required by the crown winding construction?

The short answer is:

```text
incidence derivative faithfulness             NO
faithful S3 action                             NO
ordinary coherent overlap descent              NO
unique pointwise descent                       YES, uniquely
nowhere-zero boundary incidence                YES, equivalently
existing growth dynamically imposes either     NO
```

Thus the six frames are uniquely characterized as a boundary **frame torsor**, but they are not a dynamically selected decoration sector.

## Exact finite model

Use the certified product representative of the minimal three-top archive,

\[
M_{27}\cong(\mathbb C^3)^{\otimes3},
\]

with classical spectrum \(X=\mathbb Z_3^3\). This is a capacity model, not a claim that the factorization has already been uniquely selected as physical.

The crown boundary automorphism group is

\[
D_3\cong S_3,
\]

acting by permutations of the three factor positions. All 27 colourings and all six group elements were exhausted.

## The complete orbit census

The \(S_3\) action splits \(X\) into:

| colouring type | orbit size | number of orbits | stabilizer | coherent transition triples | action faithful? | action free? |
|---|---:|---:|---:|---:|---|---|
| all equal | 1 | 3 | 6 | 36 | no | no |
| exactly two equal | 3 | 6 | 2 | 4 | yes | no |
| all distinct | 6 | 1 | 1 | 1 | yes | yes |

This separates three often-confused notions.

1. **Faithful group action is insufficient.** The six three-state orbits with two equal colours already carry faithful permutation actions of \(S_3\).
2. **Coherence is insufficient.** Every orbit admits transition maps satisfying the overlap composition equation.
3. **Unique pointwise descent is decisive.** A transition between two markings is unique exactly when the stabilizer is trivial. There is precisely one such orbit, containing the six permutations of \((0,1,2)\).

Consequently the proper-colouring sector is the unique \(S_3\)-torsor contained in the product spectrum.

## Incidence gives the same sector only after adding nondegeneracy

The cyclic boundary derivative is

\[
d(a,b,c)=(b-a,c-b,a-c).
\]

It is invariant under global colour translation. The 27 states form nine translation orbits, and \(d\) gives nine distinct zero-sum incidence signatures. Therefore the derivative is already faithful modulo its three-element translation kernel on **all** states, including the diagonal zero-incidence class. Incidence faithfulness alone cannot select the frame.

Requiring every boundary incidence to be nonzero does select it:

\[
d_i\ne0\;\forall i
\quad\Longleftrightarrow\quad
(a,b,c)\text{ all distinct}.
\]

Over \(\mathbb Z_3\), the six frames have only two incidence signatures,

\[
(1,1,1)\quad\text{and}\quad(2,2,2),
\]

each with three global-colour representatives. Modulo the unphysical origin of colour, the six-state torsor therefore reduces to the conjugate orientation pair already found by the compensator.

This is a strong structural match, but “incidence is nowhere zero” is not among the derived growth laws. Adding it as a hard constraint would be new dynamics.

## Why linear conservation and ordinary coherence could never work

The frame projector has the finite-field discriminant

\[
\Delta(a,b,c)=\prod_{i<j}(a_i-a_j)^2,
\]

which equals one on the six frames and zero on the other 21 states. It is covariant and intrinsic once the product spectrum is chosen, but it is nonlinear and three-body.

No system of affine-linear conservation or coherence equations over \(\mathbb F_3\) can select exactly six states: every nonempty solution set has cardinality \(3^k\). This analytically explains why zero-sum conservation stopped at nine states and why ordinary cocycle equations do not finish the job.

## The important reinterpretation

The failed dynamical selection may be telling us that we assigned the frame the wrong ontological role.

In a bordism or sewing construction, the set of pointwise markings of an unlabelled boundary is naturally a torsor under its automorphism group. One does not expect growth to choose a preferred coordinate frame. One uses the whole torsor as auxiliary comparison data and requires the final observable to be independent of its basepoint.

On that reading:

- the six proper colourings are not six competing physical decorations;
- they are the unique auxiliary \(S_3\) frame bundle for pointwise crown sewing;
- the three cyclic choices are gauge origins;
- reflection exchanges the two orientation sectors;
- the prior twisted qutrit carry already showed that moving the phase-bearing wrap link is diagonal gauge.

This could remove the need for a dynamical rank-six projection entirely. It does **not** yet prove that it does: we must explicitly eliminate the auxiliary frame and show that the physical winding operator survives.

## Verdict

The original proposed derivation fails:

```text
ordinary incidence + ordinary coherence -> proper frame
```

is false.

The sharper structural statement passes:

```text
pointwise marked crown boundary
    -> unique transition/descent requirement
    -> unique free S3 orbit
    -> six-state frame torsor
    -> two orientations after quotienting colour origin.
```

This is not a new conservation law and should not be advertised as one. It is a candidate functorial boundary construction.

## Next gate

Construct the frame-groupoid-averaged three-advance operator. The pass conditions are:

1. all three cyclic basepoints yield the same closed Wilson phase after quotienting frame gauge;
2. no physical amplitude depends on which of the six representatives was used;
3. orientation reversal sends \(\chi\mapsto\bar\chi\), rather than averaging the nontrivial phase to zero;
4. the resulting operator remains local on the character sector and factors from disjoint spectators.

If this passes, durable point labels were unnecessary: only a canonical auxiliary frame torsor and the physical orientation doublet are needed. If it fails, a genuine physical marking register must be added, and the current CST postulates do not derive it.

## Premortem ledger

| Check | Status | Note |
|---|---|---|
| Analytical test first | CLEAN | The entire problem is a 27-state exact census. |
| Observable well-defined | CLEAN | Stabilizers, transition multiplicities, incidence signatures and freeness are intrinsic. |
| Smuggled assumption | CLEAN | Unique descent and nowhere-zero incidence are explicitly classified as new conditional requirements. |
| Algorithm artifact | CLEAN | No sampling, ordering or optimization appears. |
| Effect size | CLEAN | All conclusions are exact ranks and integer multiplicities. |
| Simplest alternative | CLEAN | Ordinary coherence and merely faithful actions were tested and fail to select. |
| Falsifiability | CLEAN | A second free orbit, a nonproper free state, or ordinary-coherence exclusion of a degenerate orbit would overturn the result. |

## Reproduction

```powershell
python working/crown_frame_descent_gate.py
```

The full certificate is `working/crown_frame_descent_gate.json`.
