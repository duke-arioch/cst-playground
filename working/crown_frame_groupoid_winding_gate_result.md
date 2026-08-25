# The crown frame descends; orientation does not

## Verdict

The frame-groupoid gate passes, with one essential qualification:

```text
cyclic frame origin C3                 AUXILIARY GAUGE
reflection                             NOT GAUGE
closed Wilson winding                  FRAME-INDEPENDENT
orientation-conjugate doublet          MUST REMAIN
durable point labels                   NOT NEEDED FOR CLOSED OPERATOR
dynamical rank-6 projector             NOT NEEDED FOR CLOSED OPERATOR
Wilson wrap cocycle derived            NO
physical Dehn twist fully derived      NO
```

This removes the frame-selection obstruction from the closed winding construction. It does not yet derive the character-valued wrap rule that makes the winding nontrivial.

## Frame groupoid

The six proper colourings split into two cyclic frame orbits:

\[
\mathcal F_+=\{012,201,120\},\qquad
\mathcal F_-=\{021,102,210\}.
\]

Their cyclic boundary-incidence signatures are respectively

\[
(1,1,1),\qquad(2,2,2).
\]

Changing among the three frames in either set only changes the cyclic origin. Reflection exchanges the two sets and reverses the origin:

\[
0\mapsto0,\qquad1\leftrightarrow2.
\]

Thus the six-state \(S_3\) torsor is not one undifferentiated gauge orbit for the quantum winding. It consists of two \(C_3\) gauge fibers exchanged by orientation reversal.

## Exact chart descent

Let \(X\) be the phase-free qutrit shift. The three chart transports are powers of \(X\), and their composition residual is exactly zero. If \(W_m^{(j)}\) places the character phase on wrap link \(j\), then

\[
W_m^{(j)}=X^j W_m^{(0)}X^{-j}.
\]

Consequently all open chart operators agree after transport to a common frame. More importantly,

\[
\left(W_m^{(j)}\right)^3=\omega^m I
\]

for every chart \(j\). The exhaustive maximum residuals are:

| check | maximum residual |
|---|---:|
| chart covariance | 0 |
| transported open operator | 0 |
| closed frame independence | \(6.5\times10^{-16}\) |
| return of every pure counter state | \(6.5\times10^{-16}\) |
| average over three cyclic origins | \(6.0\times10^{-16}\) |
| trace over auxiliary counter | \(6.0\times10^{-16}\) |

The conclusion does not depend on preparing a special counter state. Every counter basis state returns to itself with the same Wilson phase after three advances. The auxiliary qutrit may therefore be discarded after closure.

## Descended physical operator

For charge \(c\), holonomy \(h\), and \(\chi_c(h)=\omega^{c\cdot h}\), quotienting cyclic origin leaves the orientation doublet

\[
T(c,h)=
\begin{pmatrix}
\chi_c(h)&0\\
0&\overline{\chi_c(h)}
\end{pmatrix}.
\]

Across all 81 charge-holonomy sectors:

- unitarity residual is at most \(1.1\times10^{-16}\);
- \(T^3=I\) residual is at most \(1.3\times10^{-15}\);
- reflection satisfies \(STS=T^\dagger\) exactly;
- the chart-level reflected open transport matches the reversed conjugate up to diagonal wrap gauge, within \(6.7\times10^{-16}\).

The operator is also multiplicative under both holonomy addition and charge addition, with maximum residual \(6.5\times10^{-16}\). It is therefore the expected bicharacter-valued closed winding, not merely a phase attached independently to each finite sector.

## Why reflection cannot be averaged away

As a control, treat all six frames as one scalar gauge orbit. The resulting average is

\[
\frac{\chi+\bar\chi}{2}=\operatorname{Re}\chi.
\]

For either nontrivial cube root this equals \(-1/2\), whose modulus is not one. This wrong quotient is nonunitary in exactly the 48 nontrivial sectors, with unitarity defect

\[
1-|-1/2|^2=\frac34.
\]

Therefore orientation is not a disposable coordinate choice in this construction. A reflection-invariant theory must retain the conjugate doublet, or supply a physical orientation selector. Simply summing the two amplitudes destroys the winding operator.

## Locality

The descended operator acts on the charge-holonomy character sector and orientation doublet, tensor identity on a disjoint spectator. Both its spectator commutator and factorization residual are exactly zero. The inherited compensator's disjoint-support residual is also zero.

This confirms locality of the conditional winding operator; it does not add a new geometry-backreaction law.

## What this resolves

We no longer need growth to choose one of six proper colourings or maintain six durable point labels. The intrinsic frame torsor can be used as auxiliary sewing data:

1. choose any cyclic origin;
2. compose the three seam advances in that chart;
3. transport or average within its \(C_3\) fiber;
4. discard the returned counter;
5. retain only the orientation-conjugate Wilson operator.

The result is independent of all cyclic marking choices. In this precise finite sense, the earlier marked/unmarked obstruction is removed.

## What remains unproved

The rule

\[
W_m^3=\chi_c(h)I
\]

was descended consistently, but its wrap phase was still installed using the already available Wilson character. We have not shown that CST growth, incidence conservation, the bicharacter, or the associator forces that particular central extension.

That is now the sole crux of this line. The next gate should classify every local, unitary, \(C_3\)-equivariant qutrit seam transport compatible with:

1. charge and holonomy gluing;
2. reflection conjugation;
3. spectator locality;
4. the existing incidence-character carrier.

If these conditions uniquely force \(W_m^3=\chi I\) up to gauge, the twist becomes structurally derived. If they leave a free cocycle parameter—including the trivial choice—then the topological spin remains an additional sewing postulate.

## Premortem ledger

| Check | Status | Note |
|---|---|---|
| Analytical test first | CLEAN | Six frames and all 81 sectors were exhausted exactly. |
| Observable well-defined | CLEAN | The observable is the transported, closed three-advance endomorphism after eliminating the auxiliary counter. |
| Smuggled assumption | CLEAN FOR DESCENT | The Wilson wrap cocycle remains explicitly labelled as an underived input. |
| Algorithm artifact | CLEAN | The result is invariant under every cyclic origin and counter preparation. |
| Effect size | CLEAN | Passing statements are operator identities; the wrong quotient has exact defect \(3/4\). |
| Simplest alternative | CLEAN | Treating reflection as gauge was directly tested and rejected. |
| Falsifiability | CLEAN | Chart dependence, failed counter return, gluing failure, incorrect reflection, or spectator leakage would reject descent. |

## Reproduction

```powershell
python working/crown_frame_groupoid_winding_gate.py
```

The machine certificate is `working/crown_frame_groupoid_winding_gate.json`.
