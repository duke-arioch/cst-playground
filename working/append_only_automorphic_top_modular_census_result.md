# Automorphic-top modular quotient census

## Verdict

The characteristic/top-count mechanism generalizes, but the nine-state Hesse
quotient is uniquely minimal in the tested family.

For (m) automorphic top births over a common cut, let

\[
V_m(\mathbb F_p)
=\{(x_1,\ldots,x_m)\in\mathbb F_p^m:\sum_i x_i=0\}.
\]

The exact census finds

\[
\boxed{
(1,\ldots,1)\in V_m(\mathbb F_p)
\quad\Longleftrightarrow\quad
p\mid m.
}
\]

When (p\mid m), this diagonal common mode is the unique nonzero proper
(S_m)-invariant submodule in every tested case.  Quotienting it leaves

\[
\dim(V_m/\langle\mathbf1\rangle)=m-2.
\]

When (p\nmid m), the zero-sum module has no proper nonzero invariant
subspace in the complete (m\leq5) census.  No nontrivial top-symmetric
compression is then available.

Tensoring the quotient with the two-dimensional decoration space produces a
canonical symplectic phase space.  Explicit top-invariant Weyl tight frames
exist in all three divisible cases:

| tops (m) | characteristic (p) | top quotient dim. | Weyl labels | boundary Hilbert dim. |
|---:|---:|---:|---:|---:|
| 3 | 3 | 1 | 9 | 3 |
| 4 | 2 | 2 | 16 | 4 |
| 5 | 5 | 3 | 15,625 | 125 |

Only (m=p=3) produces one top quotient degree, a nine-element
(mathbb F_3^2) phase space, and a qutrit boundary.  The Hesse construction is
therefore not the first member of an unchanged family of qutrit reads.  It is
the uniquely small member of a broader modular family.

## Complete module census

Every subspace of (V_m) was enumerated for (m=3,4,5) and
(p=2,3,5,7).  The largest proper invariant subspace gives the smallest
possible nonzero top-symmetric quotient.

| (m) | (p) | (dim V_m) | invariant dimensions besides (0,V_m) | smallest quotient dim. | diagonal quotient? |
|---:|---:|---:|---:|---:|---:|
| 3 | 2 | 2 | none | 2 | no |
| 3 | 3 | 2 | 1 | 1 | yes |
| 3 | 5 | 2 | none | 2 | no |
| 3 | 7 | 2 | none | 2 | no |
| 4 | 2 | 3 | 1 | 2 | yes |
| 4 | 3 | 3 | none | 3 | no |
| 4 | 5 | 3 | none | 3 | no |
| 4 | 7 | 3 | none | 3 | no |
| 5 | 2 | 4 | none | 4 | no |
| 5 | 3 | 4 | none | 4 | no |
| 5 | 5 | 4 | 1 | 3 | yes |
| 5 | 7 | 4 | none | 4 | no |

The largest census, (m=5,p=7), exhausted all 3,652 subspaces.  Thus the
irreducibility statements here are finite classifications, not samples.

The one-dimensional sign quotient required to reproduce the previous
(K=\mathbb F_p^2) terminal register occurs only for

\[
(m,p)=(3,3).
\]

Every other entry has

\[
\operatorname{Hom}_{S_m}(V_m,\mathrm{sign})=0.
\]

## Why the larger quotients remain quantum-compatible

The ordinary dot product on (mathbb F_p^m) restricts to (V_m).  When
(p\mid m), its radical is exactly the diagonal line, so it descends to a
nondegenerate (S_m)-invariant symmetric form (g) on

\[
\overline V_m=V_m/\langle\mathbf1\rangle.
\]

Let the two-dimensional decoration space carry its standard alternating form
(J).  Then

\[
\Omega=g\otimes J
\]

is a nondegenerate alternating form on

\[
\overline V_m\otimes\mathbb F_p^2.
\]

Every top permutation preserves (Omega) exactly.  Hence the modular quotient
is naturally a finite Weyl phase space and its top action has a Clifford/Weyl
intertwiner.

All quotient, form-descent, orthogonality, and symplectic residuals are zero in
the 12-case census.

## Explicit invariant Weyl frames

Existence was checked rather than inferred.  For each divisible case, a
declared top-invariant fiducial was chosen with normalized amplitudes

\[
\phi(0)=1,
\qquad
\phi(x\ne0)=2e^{i\pi/4}.
\]

Its Weyl orbit gives a tight comparison frame.  Adjacent top transpositions
generate the full (S_m), and every generator has an exact quantum
intertwiner.

| ((m,p)) | coisometry residual | covariance residual | example Bargmann phase | magnitude |
|---:|---:|---:|---:|---:|
| (3,3) | (1.11\times10^{-16}) | 0 | (-\pi/3) | (5.24\times10^{-3}) |
| (4,2) | (2.22\times10^{-16}) | 0 | (-\pi/2) | (1.13\times10^{-3}) |
| (5,5) | (1.55\times10^{-15}) | 0 | (-\pi/5) | (5.17\times10^{-11}) |

These phases demonstrate that symmetry does not force the larger comparisons
to be classical.  Their particular values and magnitudes are **not derived**:
they depend on the declared fiducial.  The (m=5) witness is especially tiny
and should be treated only as an existence certificate, not as a dynamically
significant effect.

The certified statement is therefore:

> Incidence and top symmetry provide a valid finite symplectic register and
> permit covariant quantum comparisons.  They do not select a comparison
> frame or its visibility.

## What is special about (m=p=3)

The general rule is (p\mid m), not (p=m).  For example, four tops select
characteristic two, while six tops would admit both characteristics two and
three.

However, the quotient size is controlled by (m-2).  Requiring all of the
following:

1. a nontrivial diagonal common-mode quotient;
2. no preferred top;
3. a two-dimensional decoration phase space after quotient; and
4. the smallest nonclassical boundary Hilbert space

forces

\[
m-2=1,
\qquad p\mid m,
\]

whose odd-prime solution is

\[
\boxed{m=p=3.}
\]

This explains why the Hesse qutrit repeatedly fits the smallest successful
causal motifs.  It does not explain why fundamental growth should privilege
three automorphic alternatives; that remains a dynamical or structural
question.

The (m=4,p=2) case also revives the exponent-two degeneracies already found
elsewhere: orientation sign collapses, naive flow bookkeeping can become
accidentally correct, and real-character descriptions obscure distinctions.
Its four-dimensional Weyl frame is mathematically valid but does not overturn
those reasons for preferring the odd characteristic-three probe.

## Updated architecture

The tested hierarchy is now:

```text
m append records with public cut incidence
        ↓ impose total-boundary closure
K ⊗ V_m closed causal memory
        ↓ if p divides m, quotient diagonal common mode
K ⊗ (V_m / diagonal), with an invariant symplectic form
        ↓ choose an additional invariant fiducial
top-covariant Weyl boundary comparison
```

At (m=p=3), this hierarchy collapses to the nine-state Hesse-compatible
register previously discovered.  For larger (m), its dimension grows
rapidly.

## Premortem ledger

| check | status | note |
|---|---|---|
| analytical test first | CLEAN | Every invariant subspace in dimensions at most four was enumerated. |
| observable well-defined | CLEAN | Quotient, descended form, and intertwining are basis-independent properties. |
| smuggled assumption | CLEAN WITH SCOPE | Weyl fiducials are declared modelling inputs, not CST predictions. |
| algorithm artifact | CLEAN | Module actions are exact; quantum covariance is checked on group generators. |
| effect size | CLEAN WITH SCOPE | Algebraic effects are exact; the (m=5) phase witness is extremely small and seed-dependent. |
| simplest alternative | CLEAN | Modular deleted-permutation modules explain the complete pattern. |
| falsifiability | CLEAN | Extra invariant submodules or a degenerate descended form would reject the rule. |

## Where to go next

The kinematic possibility space has narrowed enough.  The main uncertainty is
no longer another overlap identity:

> Does causal growth prepare coherence across the diagonal common-mode fibers,
> or does durable provenance leave those fibers decohered?

The terminal quotient only retains a Hesse/Weyl phase if the boundary state has
coherence between histories in the same quotient fiber.  Append-only memory
permits that comparison but does not guarantee the required state.

The next test should therefore construct the smallest growth state on the
(m=p=3) triple-top causet and compare:

1. fully coherent amplitudes across each diagonal fiber;
2. provenance-decohered mixtures of the same histories; and
3. states generated by a local, register-aware growth kernel.

The decisive observable is the surviving fiber off-diagonal norm and Hesse
Bargmann visibility.  If every admissible local growth kernel produces a
diagonal fiber state, the terminal Hesse mechanism is kinematically elegant
but dynamically inaccessible.  If a local kernel naturally preserves the
coherence, we will have connected the append-only CST dynamics to the quantum
boundary read.

## Reproduction

```powershell
python working/append_only_automorphic_top_modular_census.py
```

The complete certificate is
`working/append_only_automorphic_top_modular_census.json`.
