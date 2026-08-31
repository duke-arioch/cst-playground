# Causal temporal-polarization obstruction to modular (S)

## Verdict

The pointed-double modular (S) matrix has an exact topological realization,
but not as an endomorphism of the timelike-core causal boundary already derived
in this project.

On the unpolarized torus, the quarter-turn

\[
J=\begin{pmatrix}0&-1\\1&0\end{pmatrix}
\]

exchanges meridian and longitude.  In the two-holonomy basis
\(\lvert m,\ell\rangle\), let \(P_J\lvert x\rangle=\lvert Jx\rangle\).
Fourier transforming the longitude holonomy to its character label gives

\[
\lvert m,c\rangle
=\frac1{\sqrt3}\sum_{\ell\in\mathbb F_3}
\omega^{c\ell}\lvert m,\ell\rangle .
\]

In this mixed flux/charge basis,

\[
F_\ell P_JF_\ell^\dagger
=S_{D(\mathbb Z_3)},\qquad
S_{(m,c),(m',c')}
=\frac13\omega^{-(cm'+c'm)}.
\]

The machine residual is \(4.22\times10^{-16}\).  This supplies the missing
mathematical meaning of the candidate matrix: it is exactly the torus cycle
exchange after converting the second holonomy into dual provenance.

The same construction also proves why it is not presently causal.  The
timelike-core boundary has a canonical temporal cohomology class

\[
\tau\in H^1(T^2;\mathbb F_3),
\]

and hence a distinguished meridian line

\[
M=\ker\tau\subset H_1(T^2;\mathbb F_3).
\]

Every endomorphism in the existing causal boundary category preserves
\(\tau\), and therefore preserves \(M\).  But

\[
J^2=-I,
\]

and the characteristic polynomial of \(J\) is \(x^2+1\).  Since \(-1\) is
not a square in \(\mathbb F_3\), this polynomial is irreducible.  Consequently
\(J\) has no invariant \(\mathbb F_3\) line.  Neither does any conjugate of
\(J\), so a change of homology basis cannot evade the obstruction.

Therefore:

> A causal torus boundary with a retained temporal polarization cannot realize
> pointed-double modular (S) as an invertible boundary endomorphism.

This is a no-go inside the present timelike-core causal boundary category, not
a no-go for quantum doubles, noninvertible cobordisms, coherent sums over
causal polarizations, or an infrared theory in which the temporal class has
become unread.

## Exact group classification

The gate exhausts all 48 elements of \(GL(2,3)\) and all four projective lines
in \(\mathbb F_3^2\).

In the basis where \(M=\langle(1,0)\rangle\) and
\(\tau=(0,1)\):

- the full stabilizer of the meridian line has 12 elements;
- imposing \(\tau A=\tau\) and \(\det A=1\) leaves exactly

  \[
  A_n=\begin{pmatrix}1&n\\0&1\end{pmatrix},
  \qquad n\in\mathbb F_3;
  \]

- these are precisely the three framing shears already obtained from the
  oriented six-cycle crown shifts;
- none realizes modular \(S\);
- even the generous 12-element line stabilizer has best entrywise projective
  residual \(1/\sqrt3\) and best Hilbert--Schmidt fidelity \(1/3\) with
  modular \(S\).

The conjugacy class of \(J\) has six elements.  All six have zero invariant
projective lines.  The obstruction is therefore basis-independent.

## Interpretation

This negative result resolves an ambiguity in the pointed-double bridge.  The
candidate \(S\) matrix was not an arbitrary successful algebraic import: it
is exactly the operation that exchanges the seam flux with the dual
provenance supplied by the doubled seam theorem.  The reason CST has not
produced it as a cylinder is now structural rather than merely a failed
search: causal order has already chosen which cycle is temporal, whereas
modular \(S\) erases that distinction by exchanging the cycles.

That suggests three logically distinct statuses:

1. **Fundamental causal evolution:** excluded for invertible endomorphisms
   retaining \(\tau\).
2. **Change of polarization:** mathematically exact, but relates boundary
   descriptions with different choices of temporal line rather than evolving
   one fixed causal boundary.
3. **Emergent infrared symmetry:** possible only if coarse-graining forgets
   the temporal polarization while preserving the pointed-double boundary
   functor.

The third possibility is now the minimal constructive test.  There are four
temporal lines in \(\mathbb P^1(\mathbb F_3)\).  One should group-average or
quotient over them and ask whether the resulting unpolarized boundary object
is composable, still admits the maps \(Q_f\), and carries the full \(J\)
action.  A pass would make modular \(S\) an emergent symmetry after causal
which-cycle information is discarded.  A failure would leave modular \(S\)
as an external Euclidean/TQFT bridge.

## Scope and assumptions

The positive identification with \(D(\mathbb Z_3)\) uses the already declared
conditional pointed-double dictionary.  The causal obstruction itself does
not: it needs only the previously derived temporal class, its meridian kernel,
and finite-field homology.

The theorem does not exclude:

- a noninvertible causal cobordism;
- a coherent superposition of differently polarized causal boundaries;
- topology change that destroys and recreates the timelike core;
- modular symmetry after the temporal record becomes operationally
  inaccessible.

It does exclude every invertible boundary operation that retains the existing
timelike-core temporal class, including every larger causet realization with
the same causal boundary contract.

## Reproduction

```powershell
python working/support_causal_modular_s_boundary_rotation_gate.py
```

The full certificate is
`working/support_causal_modular_s_boundary_rotation_gate.json`.

