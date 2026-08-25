# Incidence-derived homology pushforward on the mixed-top diamond

## Verdict

The common-chart assumption is removed on the first cycle-rank-changing growth
diamond.

\[
\boxed{H_1(\text{final};\mathbb F_3)
\cong
H_1(\text{full-top core};\mathbb F_3)
\oplus
H_1(\text{partial-top core};\mathbb F_3).}
\]

This is not a chosen coordinate splitting.  Each local cycle is embedded by
zero extension into the final **edge-chain space**.  The two images intersect
only at zero and together equal the complete final cycle kernel.

Consequently:

- both birth orders append exactly the same final homology record;
- all local basis choices describe the same edge-chain subspaces;
- the causal middle-vertex automorphism preserves the two summands; and
- the terminal boundary read is intrinsically
  \(R_{\rm Hesse}\otimes I_3\), independent of growth order.

## The causal diamond

The two incomparable births are:

- a full top above all three middle events; and
- a partial top above the first two middle events.

Their two growth orders have cycle ranks

```text
full first:       0 -> 2 -> 3
partial first:    0 -> 1 -> 3.
```

The subgraphs overlap on the three bottom-to-middle edges.  That overlap is a
connected tree: its cycle rank is zero.

## Basis-free pushforwards

Let \(B_F,B_P,B_X\) be the incidence matrices of the full core, partial core,
and final union.  Their exact kernels over \(\mathbb F_3\) have dimensions

\[
\dim\ker B_F=2,
\qquad
\dim\ker B_P=1,
\qquad
\dim\ker B_X=3.
\]

Zero-extension of local edge vectors gives canonical inclusions

\[
i_F:\ker B_F\hookrightarrow\ker B_X,
\qquad
i_P:\ker B_P\hookrightarrow\ker B_X.
\]

The exact census finds

```text
rank [i_F i_P]             3
dimension Im(i_F)∩Im(i_P) 0
combined final cycles      27 / 27.
```

Every final cycle has a unique decomposition

\[
z=i_F(u)+i_P(v),
\qquad
u\in\mathbb F_3^2,quad v\in\mathbb F_3.
\]

All 27 pairs were enumerated.  Full-then-partial and partial-then-full give the
same eight-edge vector with residual zero after the canonical record-factor
swap.

## Why this is not a basis artifact

Every \(GL(2,\mathbb F_3)\) change of the full-core cycle basis and both
nonzero rescalings of the partial-cycle basis were exhausted:

```text
48 x 2 = 96 local basis choices.
```

All 96 preserve the same final 27-element subspace and retain combined rank
three.  Coordinates change; the durable edge record does not.

The causal automorphism exchanging the two supported middle events acts on the
displayed final coordinates by

\[
\begin{pmatrix}
2&1&0\\
0&1&0\\
0&0&2
\end{pmatrix}.
\]

The off-block entries vanish exactly.  Thus it transforms the rank-two Hesse
summand internally and inverts the rank-one spectator without mixing them.

## Boundary quantum comparison

The intrinsic direct sum gives a record-Hilbert factorization

\[
\ell^2(H_1(X))
\cong
\ell^2(\mathbb F_3^2)
\otimes
\ell^2(\mathbb F_3).
\]

The boundary quotient is therefore

\[
Q_X=R_{\rm Hesse}\otimes I_3.
\]

| diagnostic | result |
|---|---:|
| quotient coisometry residual | \(1.11\times10^{-16}\) |
| record-factor swap unitarity residual | 0 |
| growth-order residual | 0 |
| Hesse Bargmann phase | \(\pi/3\) |
| Hesse Bargmann magnitude | \(1/216\) |

The partial cycle is a genuine spectator of the marked full-top Hesse read.  It
is retained rather than erased, and either birth order produces the same
boundary observable.

## The structural explanation

This success is the graph Mayer--Vietoris sequence in causal clothing.  For the
union \(X=F\cup P\), the overlap \(F\cap P\) is connected and acyclic.  Hence

\[
\widetilde H_0(F\cap P)=0
\]

and exactness reduces the gluing law to

\[
H_1(X)\simeq H_1(F)\oplus H_1(P).
\]

This suggests the general append-only memory is not one fixed group register.
It is a homological gluing ledger:

```text
local H1 cycle records
    + reduced H0 records of disconnected overlaps
    -> global H1 boundary memory.
```

The second term is precisely a cut-connectivity or cut-flux record.  It is the
same kind of boundary datum that repaired our earlier naive spectator
factorizations.

## Scope and next gate

The calculation concerns differences of decoration logs inside a fixed public
incidence sector.  Such differences are cycles canonically.  Absolute
decorations still require their public incidence register or a reference
section; nothing here changes that distinction.

The direct sum works because this overlap is connected.  If two local cores
overlap in \(c>1\) connected components, Mayer--Vietoris predicts \(c-1\)
additional global cycle directions not contained in either local \(H_1\).

The next gate should therefore use the smallest disconnected-overlap diamond
and test whether appending

\[
\widetilde H_0(F\cap P)
\]

as a cut-flux record completes the commuting square.  That is an analytical,
pre-registered prediction rather than another free mechanism.

## Premortem ledger

| check | status | note |
|---|---|---|
| analytical test first | CLEAN | Exact incidence kernels over \(\mathbb F_3\). |
| observable well-defined | CLEAN | Edge-chain cycles in a fixed incidence sector precede all coordinate choices. |
| smuggled assumption | CLEAN WITH SCOPE | The two supports are marked by their causal attachments; no complement is chosen. |
| algorithm artifact | CLEAN | All 27 cycles and 96 local basis changes are exhausted. |
| effect size | CLEAN | Exact direct sum and full \(\pi/3\) boundary phase. |
| simplest alternative | CLEAN | Connected-overlap Mayer--Vietoris explains the result completely. |
| falsifiability | CLEAN | A disconnected overlap must expose the predicted reduced-\(H_0\) term. |

## Reproduction

```powershell
python working/append_only_homology_pushforward_gate.py
```

The full certificate is `working/append_only_homology_pushforward_gate.json`.
