# Smallest marked-Hesse operator sewing square

## Verdict

The certified singleton and pair endpoint effects do **not** sew under their
canonical selective Lüders completion.

For the two incomparable marked births, let

\[
K_S=\sqrt S,\qquad K_P=\sqrt P.
\]

The two path maps have Kraus operators

\[
A=K_PK_S,\qquad B=K_SK_P.
\]

Their CP maps are not proportional.  The best possible positive rescaling of
one Choi matrix leaves relative residual

\[
\boxed{0.257113}.
\]

Both paths contain one singleton rate and one pair rate.  Their scalar factor
is therefore the same product \(f_Sf_P\), regardless of order.  Consequently
no choice of the relative rate \(\lambda\), and no Perron selection of scalar
rates, can repair this operator mismatch.

This rejects the canonical Lüders completion, not the Hesse endpoint effects or
the whole marked-core architecture.

## The actual growth diamond

The ancestral object is the two-top theta core, whose history coordinates are

\[
(g,h)\in\mathbb Z_3^2\times\mathbb Z_3^2
\]

and whose history space has dimension 81.  One new incomparable birth reads a
marked singleton top; the other reads the marked pair.  Both precursor sets are
down-sets of the same parent, so both birth orders are legal.

The comparison is made in the allowed neutral boundary-register sector.  Thus
neither birth shifts the other's read class, and chart transport cannot explain
the mismatch.  A fundamental rule must sew this sector even if nonneutral
births require additional transported charts.

The endpoint data are exactly those already certified:

- singleton comparison effect \(S=E_{\rm Hesse}\otimes I_9\);
- pair effect \(P\) at visibility \(\eta=1/\sqrt2\);
- pair top-swap residual zero; and
- parent pullback residual \(5.55\times10^{-17}\).

The full marked-core shifter-completeness hypothesis is still not proved: the
operator assignment has not been constructed on every realizable core class.
This square establishes the required common-parent availability only for the
tested singleton/pair core.

## Complete CP-map comparison

The Choi matrix of a one-Kraus map is the dyad of its vectorized Kraus operator.
Thus proportionality is decided by a Hilbert--Schmidt ray overlap without
constructing a \(6561\times6561\) superoperator.

| diagnostic | top 4 singleton | top 5 singleton |
|---|---:|---:|
| effect commutator, maximum entry | 0.023710 | 0.023710 |
| relative Kraus-order defect | 0.184136 | 0.184136 |
| Kraus-ray overlap | 0.966381 | 0.966381 |
| best scaled-Choi residual | **0.257113** | **0.257113** |
| normalized Choi-ray distance | 0.259301 | 0.259301 |
| worst path-probability difference | 0.146130 | 0.146130 |
| relative probability difference | **0.169947** | **0.169947** |

The same defect for the two top-related singleton occurrences is the required
automorphism control; their diagnostic difference is only \(2.02\times10^{-12}\)
from numerical square roots of degenerate effects.

Tensoring a neutral two-dimensional spectator onto both maps changes the Choi
ray overlap by only \(7.77\times10^{-16}\).  The failure is therefore local to
the overlapping read cores, not an external-spectator artifact.

## Why rates cannot help

With raw scalar occurrence rates included, the two path Kraus operators become

\[
\sqrt{f_Pf_S}\,A,
\qquad
\sqrt{f_Sf_P}\,B.
\]

The prefactors are identical.  More generally, even allowing an arbitrary
positive relative Choi scale does not help, because the two Choi matrices lie on
different rays.  There is no scalar sewing equation for this square to feed to
a conversion matrix.

This is the analytical distinction that the proposed Perron shortcut missed:
operator proportionality must hold before scalar rate selection is meaningful.

## Scope and surviving route

Lüders updating was never derived from CST.  An effect specifies outcome
probabilities but not the post-outcome state.  Hence the negative result says:

\[
\boxed{\text{marked Hesse endpoint effects}
\;\not\Rightarrow\;
\text{a sewable Lüders growth instrument}.}
\]

The viable next class is narrower than arbitrary CP maps but larger than
Lüders maps:

1. a minimal pure/Stinespring instrument for each marked core;
2. a retained outcome record rather than an erased environment;
3. exact covariance and incidence preservation;
4. a natural interchanger between the retained records of incomparable births;
5. a non-erasure condition.

This is consistent with the earlier mixed-diamond result, where retained-record
interchangers repaired failures that no late output unitary could repair.  It
does not promise that such an interchanger exists for the Hesse singleton/pair
square.

## Premortem ledger

| check | status | note |
|---|---|---|
| analytical test first | CLEAN | Rank-one Choi proportionality reduces to one Hilbert--Schmidt overlap. |
| observable well-defined | CLEAN | Complete selective CP maps are compared on the full 81-dimensional ancestral core. |
| smuggled assumption | **CAUGHT AND SCOPED** | Lüders square roots are a tested completion, not a CST consequence. |
| algorithm artifact | CLEAN | Both top-related markings and a neutral tensor spectator give the same diagnostic. |
| effect size | CLEAN | Choi residual 0.257 and relative probability defect 0.170. |
| simplest alternative | CLEAN | Noncommuting state updates, not failure of the endpoint POVMs. |
| falsifiability | CLEAN | Choi proportionality would have permitted a scalar sewing equation; it fails. |

## Reproduction

```powershell
python working/hesse_marked_core_sewing_gate.py
```

The complete certificate is `working/hesse_marked_core_sewing_gate.json`.
