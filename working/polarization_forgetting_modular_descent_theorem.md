# Polarization-forgetting modular-descent theorem

## Verdict

The minimal polarization-forgetting construction passes algebraically.

The result does not overturn the causal modular-\(S\) no-go.  Modular \(S\)
still cannot act within a boundary sector carrying one fixed temporal line.
Instead, the new construction proves that after a covariant contraction of
the temporal-line context, the existing pointed-double boundary functor
supports a nontrivial and fully natural \(SL(2,3)\) mapping-class action.

This is the first explicit mechanism in the causet arm by which modular
covariance can be emergent rather than fundamental.

## The Fourier form of the boundary functor

Let \(f:V_c\to V_p\) be any surjective \(\mathbb F_3\)-linear holonomy
restriction, with \(k=\dim\ker f\).  The pointed-double boundary coisometry in
the mixed flux/charge basis is

\[
Q_f\lvert x,a\rangle
=3^{-k/2}\lvert f(x),b\rangle
\quad\text{if }a=f^*b,
\]

and zero otherwise.

Fourier transform the charge coordinate to a second holonomy \(\ell\):

\[
\lvert x,a\rangle
=3^{-r/2}\sum_{\ell\in V}\omega^{-a\cdot\ell}
\lvert x,\ell\rangle .
\]

Then the same map becomes

\[
\widetilde Q_f\lvert x,\ell\rangle
=3^{-k}\lvert f(x),f(\ell)\rangle .
\]

Thus \(Q_f\) is simply the normalized pushforward of **both** torus
holonomies.  Every target pair has \(3^{2k}\) preimages, so the amplitude
\(3^{-k}\) makes \(\widetilde Q_f\) a coisometry.

This form immediately proves composition.  For
\(V_2\xrightarrow{f}V_1\xrightarrow{g}V_0\), kernel dimensions add and

\[
\widetilde Q_g\widetilde Q_f=\widetilde Q_{gf}.
\]

The finite gate checks every 61 surjective map through rank two and every
matrix composition square.  Maximum residuals are below
\(4.45\times10^{-16}\).

## Full mapping-class naturality

For

\[
A=\begin{pmatrix}a&b\\c&d\end{pmatrix}\in SL(2,3),
\]

define the unpolarized two-holonomy action

\[
U_A\lvert x,\ell\rangle
=\lvert ax+b\ell,cx+d\ell\rangle .
\]

Linearity of \(f\) gives the exact intertwining identity

\[
\widetilde Q_f U_A^{(c)}
=U_A^{(p)}\widetilde Q_f .
\]

This holds for all 24 elements of \(SL(2,3)\), not only for its modular
generators.  The gate exhausts 1,464 mapping-class/restriction squares with
maximum residual \(3.33\times10^{-16}\).

Under the partial Fourier transform:

\[
S\longleftrightarrow
\begin{pmatrix}0&-1\\1&0\end{pmatrix},
\qquad
T\longleftrightarrow
\begin{pmatrix}1&0\\-1&1\end{pmatrix}.
\]

These representatives are unique in the fixed convention and generate all
24 elements of \(SL(2,3)\).  The earlier compression identities therefore
admit a stronger statement:

> In the unpolarized two-holonomy presentation, the entire pointed-double
> boundary functor is an \(SL(2,3)\) intertwiner.

## The four-line context register

There are four temporal lines

\[
\mathbb P^1(\mathbb F_3)
=\{(0,1),(1,0),(1,1),(1,2)\}.
\]

Introduce the contextual boundary carrier

\[
\widehat{\mathcal H}(V)
=\mathbb C[\mathbb P^1(\mathbb F_3)]
\otimes\mathbb C[V\oplus V].
\]

The mapping-class group acts simultaneously on the temporal line and the two
holonomies.  Its action on the four lines is transitive.  Consequently its
positive invariant vector is unique up to phase:

\[
\lvert u\rangle=\frac12\sum_L\lvert L\rangle .
\]

The polarization contraction

\[
E_V=\langle u\rvert\otimes I
\]

is a coisometry and obeys

\[
E_V\widehat U_A=U_AE_V,
\qquad
E_{V_p}(I\otimes\widetilde Q_f)
=\widetilde Q_fE_{V_c}.
\]

All 61 forgetful/\(Q_f\) squares and all 24 symmetry squares pass with zero
machine residual.  After contracting only the line register, the modular
quarter-turn remains nontrivial on \(V\oplus V\).

This must be distinguished from gauging the **entire** simultaneous
\(SL(2,3)\) action.  Projection to its invariant subspace makes every group
element, including \(J\), act as the identity.  That construction is
mathematically consistent but physically empty as a modular action.  The
successful gate forgets the causal line while retaining the relational
two-holonomy data.

## Compatibility with the previous no-go

The two results answer different questions:

```text
fixed temporal line + invertible causal endomorphism       modular S forbidden
contract temporal-line context + retain two holonomies     modular S descends
gauge the complete mapping-class action                     modular S trivial
```

No element representing \(S\) fixes a temporal line.  The new contraction is
noninvertible, so it does not turn \(S\) into causal evolution inside a fixed
sector.  It maps the four-sector contextual carrier to an unpolarized boundary
on which \(S\) is a genuine, nontrivial symmetry.

## Physical price

The contraction \(E_V\) is not a unitary erasure of a durable record.  It is a
boundary cap, evaluation state, or coarse-graining map.  Symmetry and
positivity uniquely choose the uniform vector *once such a contraction is
allowed*, but the present CST dynamics has not yet derived the physical
process that makes the temporal-line record inaccessible.

Therefore the honest classification is:

> **Conditional emergent modular descent passes.**

The conditional input is no longer the algebra of the modular action or the
compatibility of \(Q_f\).  Those are exact.  The remaining input is the
physical polarization-retirement/evaluation operation.

This moves the open question to a familiar location: the boundary state.  If
existing causal retirement can implement the contraction without deleting a
durable record nonunitarily, modular covariance is an emergent infrared
symmetry.  If not, \(\langle u\rvert\) is a discrete Hartle--Hawking or
topological boundary evaluation.

## Next gate

Test the contraction against the existing retirement and sink architecture:

1. represent the temporal-line register as an explicit durable context;
2. retire it through the certified quantum-archive instrument;
3. require Stinespring unitarity and spectator/Bell locality;
4. compare the accessible reduced channel with \(E_V\) and with classical
   trace-out;
5. verify that the descended \(SL(2,3)\) action and every \(Q_f\) square remain
   operationally well defined.

Failure means the uniform contraction is a boundary condition rather than
dynamics.  Success gives a concrete causal-to-topological infrared channel.

## Reproduction

```powershell
python working/support_polarization_forgetting_modular_descent_gate.py
```

Machine certificate:
`working/support_polarization_forgetting_modular_descent_gate.json`.

