# Complementary diamond-memory gate

## Decision

The hoped-for simple statement—“the lost quantum information lives in the
single register \(d=g-h\)”—is false.

The correct result is more relational:

\[
\boxed{
\text{the complete pair }(s,d)=(k-B,\,g-h)
\text{ retains the CP1/Hesse information exactly, but }d\text{ alone does not.}
}
\]

Moreover, the \(d\) registers of adjacent diamonds do not compose by
themselves.  An additional bridge coordinate is required.  Quantum memory in
this architecture is therefore a joint visible–fiber–bridge ledger, not one
independent topological qudit per causal diamond.

## Canonical sum/difference coordinates

Relative to the old boundary, write

\[
 a=g-B,\qquad b=h-B.
\]

The diamond join and internal difference are

\[
 s=a+b=k-B,\qquad d=a-b=g-h.
\]

Because \(2^{-1}=2\) in \(\mathbb F_3\), the inverse is

\[
 a=2(s+d),\qquad b=2(s-d).
\]

Thus \((a,b)\leftrightarrow(s,d)\) is an exact permutation unitary on
\(K^2\).  It has zero unitarity and \(GL(2,3)\)-covariance residual.  Exchanging
the incomparable branches leaves \(s\) fixed and sends \(d\mapsto-d\), also
with zero residual.

This part is basis-independent: \(s\) is the visible affine displacement and
\(d\) is a translation-invariant vector carried by the diamond fiber.

## Exact joint recovery

Let

\[
 |\phi_{u,v}\rangle
 =u|0\rangle+\frac{v}{\sqrt8}\sum_{a\ne0}|a\rangle
\]

be the relative CP1 append state.  The two fork branches prepare
\(|\phi\rangle_a|\phi\rangle_b\).  Applying the sum/difference permutation
produces the joint state \(|\Psi\rangle_{s,d}\).

Inverting the permutation and tracing either reconstructed branch recovers
\(|\phi\rangle\langle\phi|\) with maximum residual
\(5.56\times10^{-16}\).

The one-append Hesse effect \(E\) also has a branch-neutral lift:

\[
 E_{sd}=U\frac{E\otimes I+I\otimes E}{2}U^\dagger.
\]

This effect is

- positive with spectrum in \([0,1]\) to \(4.45\times10^{-16}\);
- exactly invariant under branch exchange;
- exactly reproduces every sampled one-append Hesse probability, with residual
  \(1.67\times10^{-16}\); and
- genuinely joint, with operator-Schmidt rank \(5\) across \(s|d\).

The recovery is therefore not an ordering artifact or a formal inverse with an
unphysical readout.  The full diamond ledger carries a valid, symmetric quantum
observable.

## Why the difference fiber alone fails

Tracing \(s\) gives \(\rho_d\).  For covariant CP1 inputs this density matrix is
exactly \(GL(2,3)\)-invariant, but invariance is not sufficient for Hesse
readability.

Applying the original Hesse effect directly to \(d\) misses the desired
probability by as much as

\[
0.078125=\frac5{64}.
\]

More decisively, a 266-point CP1 census was used to ask whether **any** fixed
Hermitian effect \(F_d\) could obey

\[
 \operatorname{tr}(F_d\rho_d(u,v))
 =p_{\rm Hesse}(u,v)
\]

throughout the family.

The density-response design space has rank \(5\), while adjoining the desired
Hesse probability raises the rank to \(6\).  A direct linear-dependence witness
has

\[
 \left\|\sum_i c_i\rho_{d,i}\right\|=2.75\times10^{-13},
 \qquad
 \left|\sum_i c_i p_i\right|=3.12.
\]

Hence no state-independent Hermitian observable on \(d\) can reproduce the
target responses on this census.  The least-squares read misses held-out values
by \(6.41\times10^{-2}\) and has a negative eigenvalue \(-0.0782\); averaging it
over \(GL(2,3)\) changes neither defect.

No nontrivial duplicate \(\rho_d\) appeared on the grid.  Thus \(d\) may retain
enough information for nonlinear tomography using many preparations.  That is
not equivalent to carrying the Hesse effect in one physical measurement.
Quantum information being inferable is weaker than the observable being
localized there.

Generic states also make the localization failure visible as entanglement:

| kernel | \(S(\rho_d)\), bits |
|---|---:|
| copy | 0 |
| Haar | 0 |
| all distinct | 1.127 |
| generic real | 1.135 |
| phase twisted | 2.207 |
| contrast complement | 1.127 |

For generic kernels, the relevant information is in \(s\)-\(d\) correlations.

## Adjacent diamonds need bridge memory

For two diamonds in series, let their difference fibers be \(d_1,d_2\), their
intermediate join be \(k\), and the final visible label be \(\ell\).  Exhausting
all 59,049 microscopic ledgers shows that

\[
 (B,\ell,d_1,d_2)
\]

has exactly nine preimages everywhere.  The missing coordinate is

\[
 s_1=k-B.
\]

The completed coordinate system

\[
 (B,\ell,d_1,d_2,s_1)
\]

reconstructs every microscopic branch record with zero residual.

This is the same structural phenomenon seen in the Mayer--Vietoris tests:
local cycle records do not glue without the appropriate interface/cut record.
Here \(s_1\) records how the total visible displacement is divided across the
two causal regions.

## Revised architecture

The last two gates now support a precise, nontrivial separation:

```text
local effective growth:
    diamond RG -> classical uniform append law

complete quantum ledger:
    visible sums + diamond differences + interface bridge records

quantum observable:
    positive branch-symmetric joint effect on ledger correlations
```

This is more interesting than attaching an independent quantum label to each
event.  The local spacetime process becomes universal and classical, while
quantum structure remains relational and nonlocal across the causal ledger.

It is also more demanding: tracing the visible or bridge coordinates destroys
the ability to perform the Hesse read.  The quantum sector is not protected in
\(d\) alone.

## Premortem ledger

| Check | Status | Note |
|---|---|---|
| Analytical test first | CLEAN | Sum/difference invertibility and the missing bridge count are exact finite-field identities. |
| Observable well-defined | CLEAN | Recovery uses a positive, branch-symmetric effect; fiber-only failure is tested against all Hermitian effects. |
| Smuggled assumptions | CLEAN | Joint and reduced subsystem claims are kept distinct. |
| Physical vs algorithmic | CLEAN | All adjacent ledgers and all linear coordinate changes are exhausted. |
| Effect size | CLEAN | Joint recovery is exact; the fiber-only miss is order \(10^{-2}\), not numerical noise. |
| Simplest alternative | CLEAN | Global information conservation follows from unitarity; localization and sewing are the substantive results. |
| Falsifiability | CLEAN | A physical fiber-only effect or unique sewing without \(s_1\) would overturn the conclusion. |

## Decisive next gate

Build the completed two-diamond Hilbert ledger

\[
 \mathcal H_{B,\ell,d_1,d_2,s_1}
\]

and test **cylindrical consistency of the quantum observable**:

1. lift the branch-symmetric one-diamond Hesse effect through the second
   diamond;
2. compare “read the first region, then append” with “append, then read its
   pullback on the completed ledger”;
3. test every branch order and affine chart; and
4. measure whether the lifted effect closes in a bounded operator algebra or
   spreads to ever more bridge registers.

Pass would establish coexistence of classical local RG with a consistent
nonlocal quantum observable across scales.  Failure would mean the Hesse read
is only a terminal finite-region construction, not yet a continuum-compatible
quantum sector.

