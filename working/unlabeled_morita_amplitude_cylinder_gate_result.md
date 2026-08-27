# Unlabeled Morita amplitude-cylinder compatibility gate

## Verdict

The Morita orbit weight $q_N=1$ is a positive, cap-covariant contraction, but
it is **not** the normalized orbit measure induced by standard CSG growth and it
does not compose when applied after successive births.  Standard CSG instead
forces the Hilbert orbit factor $q_N=\sqrt N$.  That factor normalizes and
composes, but it is cap dependent.

Thus the present dynamics support the earlier **distinguished cap / boundary
operation** reading.  A local measurement at every reconvergence is not derived
inside ordinary CSG.  It remains possible only if a further categorical
groupoid-convolution law supplies the intermediate orbit weights needed to make
Morita contraction functorial.

## What was kept separate

The gate does not identify three inequivalent cylinders:

1. **Labelled CSG probability cylinder:** fine transition probabilities add to
   one.
2. **Labelled Hilbert cylinder:** square-root branches are orthogonal, so the
   fine branching map is an isometry.
3. **Unlabeled amplitude cylinder:** histories with isomorphic final causets are
   contracted to one amplitude.

Confusing the first or second with the third would automatically insert the
very orbit factor under investigation.

## Exhaustive finite census

All naturally labelled causets through five events were used:

| events | naturally labelled | unlabeled | largest labelling orbit |
|---:|---:|---:|---:|
| 0 | 1 | 1 | 1 |
| 1 | 1 | 1 | 1 |
| 2 | 2 | 2 | 1 |
| 3 | 7 | 5 | 3 |
| 4 | 40 | 16 | 6 |
| 5 | 357 | 63 | 25 |

Every legal order ideal was used as a birth precursor, for all four positive
CSG coupling families.

## Cylinder results

| construction | normalization | composition | cap covariance |
|---|---|---|---|
| fine labelled CSG isometry | PASS, $2.22\times10^{-16}$ | PASS | labelled |
| unlabeled stochastic CSG | PASS, $2.22\times10^{-16}$ | PASS, $1.11\times10^{-16}$ | classical mixture |
| normalized Hilbert orbit, $q_N=\sqrt N$ | column-normalized | PASS, $2.22\times10^{-16}$ | **FAIL**, diameter 0.7049 |
| bare Morita orbit, $q_N=1$ | **FAIL**, residual 0.6701 | **FAIL**, residual 0.5392 | PASS, $4.68\times10^{-16}$ |
| coherent counting, $q_N=N$ | not Hilbert-normalized | multiplicative at a terminal sum | **FAIL**, diameter 1.1297 |

The direct many-birth Morita contraction itself is well defined: amplitudes
inside each final orbit agree to $5.56\times10^{-17}$, and changing the initial
natural labelling changes them by only $1.39\times10^{-17}$.  The failure is
specifically functoriality:

\[
Q^{\rm Morita}_{n+2,n}
\ne
Q^{\rm Morita}_{n+2,n+1}Q^{\rm Morita}_{n+1,n}.
\]

Quotienting at the intermediate stage counts orbit channels differently from
quotienting once at the final stage.

## Why ordinary normalization does not repair Morita weight

One can normalize each bare-Morita column by a parent-dependent factor.  This
preserves ratios among representative transitions within that parent to
roundoff, so Bell ratios alone do not expose the problem.  But:

- the normalizer varies across parents by as much as 0.7410;
- the resulting probabilities differ from CSG orbit probabilities by 0.3184;
- DGC fails first at three events;
- the maximum relative DGC residual reaches 1.4287.

The original CSG amplitudes retain DGC to $4.44\times10^{-16}$.  The failure is
therefore caused by Morita renormalization, not by the CSG couplings.

The unique simple orbit factor that exactly recovers the stochastic CSG columns
is the square-root multiplicity:

\[
A(C\to[D])=\sqrt{\sum_{I:C\to D}p(I)}=\sqrt{m_{CD}}\,a_{CD}
\]

when the orbit amplitudes are equal.  Its probability residual is
$5.55\times10^{-17}$.  This is ordinary orthogonal orbit aggregation, not new
quantum dynamics—and it is exactly the cap-dependent weighting found in the
preceding gate.

## Where the missing norm goes

Let $J_n$ embed normalized unlabeled orbit states into the labelled Hilbert
space and $V_n$ be the fine CSG isometry.  The projected map

\[
U_n=J_{n+1}^\dagger V_nJ_n
\]

is a contraction but not an isometry:

- maximum isometry residual: 0.6162;
- maximum image leakage: 0.5705;
- maximum lost-norm eigenvalue: exactly $2/3$ to numerical precision;
- minimum lost-norm eigenvalue: $-3.13\times10^{-16}$, i.e. positive to
  roundoff.

Despite the loss, these normalized-orbit maps compose through every tested
depth.  This does not rescue Morita weight: normalized orbit vectors implement
$q_N=\sqrt N$, not $q_N=1$.

The discarded sector is precisely parent-stem provenance.  Refining the target
label to

\[
([D],[C])
\]

restores one-step closure and isometry, with maximum residual
$6.66\times10^{-16}$.  The underlying CSG evolution is therefore healthy; a
causet-only quotient has forgotten which incoming stem reached the child.

## Interpretation

This result reconciles the database/log intuition with the sequential dynamics:

- independent append orders may be duplicate presentations of one completed
  partial order;
- but during growth, their incoming-prefix provenance is part of the reversible
  Hilbert record;
- deleting that record gives the classical stochastic quotient;
- coherently erasing it with Morita weight is a special contraction, not the
  default growth law.

Consequently the bond-two cap remains meaningful and positive.  What fails is
the stronger claim that standard CSG automatically performs that erasure at
every reconvergence.

## Next decisive gate

Test whether **categorical groupoid convolution** supplies the missing
composition law.  Introduce one intermediate weight $w([D])$ per unlabeled
orbit and solve simultaneously, across all parents, children, depths, and CSG
families,

\[
Q^{\rm Morita}_{n+2,n}
=Q^{\rm Morita}_{n+2,n+1}\,W_{n+1}\,
 Q^{\rm Morita}_{n+1,n}.
\]

Pre-register:

- a unique coupling-independent solution equal to inverse groupoid
  cardinality/stabilizer data: local Morita measurement is categorically
  derived;
- no common positive solution: Morita contraction is genuinely terminal;
- coupling-dependent solutions: a repair exists only as new dynamics.

Machine record: `unlabeled_morita_amplitude_cylinder_gate.json`.  Reproducer:
`unlabeled_morita_amplitude_cylinder_gate.py`.
