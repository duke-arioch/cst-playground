# Two-diamond cylindrical Hesse gate

## Decision

The quantum observable passes the two-diamond scale-consistency test.

The positive, branch-symmetric one-diamond Hesse effect lifts through a second
diamond with exact Heisenberg cylindrical consistency.  The two regional effects
commute, and their descriptions agree in every branch ordering and transported
affine chart.

There is one important qualification:

\[
\boxed{
\text{cylindrical consistency passes, but uniform locality fails under minimal
ledger compression.}
}
\]

Keeping every local sum as an immutable append record restores strict local
support.  Thus redundancy is not an incidental implementation detail—it is what
allows the nonlocal quantum ledger to retain locally supported observables.

## Completed two-diamond ledger

At fine resolution the independent relative coordinates are

\[
 (s_1,d_1,s_2,d_2),
\]

where \(s_i\) is the visible displacement and \(d_i\) the difference/cycle
fiber of diamond \(i\).  The minimal nonredundant completed coordinates are

\[
 (S=s_1+s_2,d_1,d_2,s_1),
\qquad s_2=S-s_1.
\]

The resulting permutation of the \(9^4=6561\) basis ledgers is exactly
bijective.  The retained \(s_1\) is precisely the bridge record identified by
the preceding sewing census.

## Cylindrical consistency

Let \(E_{sd}\) be the positive one-diamond effect

\[
 E_{sd}=U\frac{E\otimes I+I\otimes E}{2}U^\dagger.
\]

Appending a normalized second-diamond state \(|\psi\rangle\) defines the
cylindrical embedding

\[
 J_\psi:|x\rangle\mapsto
 R\bigl(|x\rangle\otimes|\psi\rangle\bigr),
\]

where \(R\) is the exact fine-to-completed ledger permutation.  If
\(E_1^{(2)}\) is the first-region effect written on the completed ledger, then

\[
 J_\psi^\dagger E_1^{(2)}J_\psi=E_{sd}.
\]

This identity was checked for all six representative CP1 extension states:

| diagnostic | maximum residual |
|---|---:|
| embedding isometry | \(6.66\times10^{-16}\) |
| first-region Heisenberg pullback | \(1.67\times10^{-16}\) |
| direct state probabilities | \(3.33\times10^{-15}\) |
| second-region scalar pullback | \(8.51\times10^{-17}\) |

The first identity is independent of which normalized extension state is
chosen.  “Read the first region and then append” therefore agrees with “append
and read the lifted effect.”

## Compatible regional observables

Before recoding, the regional effects act on separate tensor factors:

\[
 E_1=E_{sd}\otimes I,
 \qquad
 E_2=I\otimes E_{sd}.
\]

Their completed versions consequently commute even though both involve the
visible total and bridge coordinates:

\[
 \|[E_1^{(2)},E_2^{(2)}]\|_{\max}
 =4.43\times10^{-18}.
\]

This is a genuine compatibility result.  The two reads overlap in the
compressed coordinate description but remain jointly measurable because they
descend from disjoint regional observables on the append ledger.

## Branch and chart naturality

Exchanging the two incomparable branches inside either diamond acts as

\[
 d_i\mapsto-d_i.
\]

The corresponding effect residual is \(5.56\times10^{-16}\).

All 48 nontrivial \(GL(2,3)\) charts were exhausted.  The ledger coordinate
square commutes exactly, and transporting the Hesse frame before or after the
two-diamond lift agrees to \(9.31\times10^{-16}\).  Common affine translations
act trivially on these relative coordinates.

Thus the pass does not rely on a preferred branch, basis, or chart.  As before,
the Hesse fiducial is transported structure rather than something selected by
the causal set alone.

## Observable support

On the minimal completed tensor product, the first regional effect is identity
on \(d_2\) and has nontrivial support on

\[
 (S,d_1,s_1).
\]

The second is identity on \(d_1\) and supported on

\[
 (S,d_2,s_1).
\]

Both are positive effects.  Their single-register operator-Schmidt ranks are

| effect | total \(S\) | local difference | bridge \(s_1\) |
|---|---:|---:|---:|
| first region | 9 | 5 | 9 |
| second region | 8 | 5 | 3 |

Every listed rank exceeds one, so the three-register support is real rather
than an artifact of notation.

## What happens at larger scale

Consider \(n\) serial diamonds.  A minimal nonredundant ledger retains

\[
 S=\sum_i s_i,\qquad d_1,\ldots,d_n,qquad
 s_1,\ldots,s_{n-1},
\]

and reconstructs the omitted final displacement as

\[
 s_n=S-\sum_{i<n}s_i.
\]

For every fixed retained early region, its lifted Hesse effect has bounded
three-register support \((S,s_i,d_i)\).  But the effect belonging to the omitted
last region is controlled by every bridge register.  Its support grows as
\(n+1\).

| diamonds | fixed early read | omitted-region read |
|---:|---:|---:|
| 1 | 2 registers | 2 |
| 2 | 3 | 3 |
| 3 | 3 | 4 |
| 4 | 3 | 5 |
| 8 | 3 | 9 |

No choice of one omitted local sum can make every region uniformly local on a
minimal unconstrained tensor product; it merely moves which region becomes
nonlocal.

On the redundant append-only ledger that retains every \((s_i,d_i)\), each
regional effect remains exactly two-register local at every scale.  The total
visible displacement is then a derived constraint/summary rather than a
replacement for the individual records.

## Architectural meaning

We now have a consistent three-layer picture:

```text
effective local geometry:
    causal-diamond RG -> universal classical append law

immutable fine ledger:
    retain every local sum, cycle difference, and incidence relation

quantum observables:
    bounded positive effects on neighboring ledger registers
    with cylindrically consistent pullbacks across growth
```

This is a concrete payoff from the database-log intuition.  Normalizing the log
into a minimal state representation creates long-range dependencies.  Keeping
the redundant event-sourced record preserves locality and makes different
regional quantum reads compatible.

It also clarifies what has and has not emerged.  We have not derived quantum
gravity.  We have found a finite causal architecture in which classical local
universality and nonlocal quantum observability coexist without postselection.

## Premortem ledger

| Check | Status | Note |
|---|---|---|
| Analytical test first | CLEAN | Ledger recoding and Heisenberg pullback are exact permutation/tensor identities. |
| Observable well-defined | CLEAN | All reads are positive branch-symmetric effects. |
| Smuggled assumptions | CLEAN WITH SCOPE | The extension state is explicit; early-region consistency is independent of which normalized CP1 extension is used. |
| Physical vs algorithmic | CLEAN | All branch swaps and 48 nontrivial affine charts are exhausted. |
| Effect size | CLEAN | Consistency is exact-scale and support growth is integer-valued. |
| Simplest alternative | CLEAN | Equality follows from retaining the bridge; locality under compression is the substantive result. |
| Falsifiability | CLEAN | Pullback failure, noncommutation, chart dependence, or growing support for a fixed early read would reject the claim. |

## Decisive next gate

Serial cylindrical consistency is necessary but not enough.  The next test
should use a three-region causal cover with two different gluing trees:

\[
 (R_1\cup R_2)\cup R_3
 \qquad\text{versus}\qquad
 R_1\cup(R_2\cup R_3).
\]

Retain the redundant local \((s_i,d_i)\) append records and compare the induced
regional Hesse effects under both parenthesizations, all birth orders, and all
chart transports.

- Pass would make the observable assignment associative and begin a genuine
  causal cosheaf/tensor-network construction.
- Failure would show that the current consistency is special to a serial
  refinement and cannot yet define quantum observables on arbitrary causets.

