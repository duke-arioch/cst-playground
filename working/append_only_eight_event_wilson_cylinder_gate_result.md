# Eight-event Wilson cylinder gate

## Verdict: **PASS: CSG baseline sews; uniform-ideal baseline does not**

The two cap events are kept incomparable.  In the first route, event 6 is the
core cap and event 7 uses the original six-event full precursor.  In the second
route their roles are exchanged.  Swapping newborn labels 6 and 7 maps the two
final relations exactly, so this is a genuine DGC cylinder rather than a
comparison of different causets.

## Premortem control: a real failure

The original parent has **17** ideals.  The core-cap intermediate
has **20**, while the full-cap intermediate has **18**.
Normalizing uniform ideal weights separately therefore gives

\[
\frac{P(A\!\to\!B)}{P(B\!\to\!A)}
=\frac{18}{20}=0.9.
\]

The mismatch is 10%, independent of \(h\).  Thus the preceding uniform-ideal
all-birth kernel was a valid one-step witness but **not** a fundamental
cylinder-consistent law.  It is retired.

## CSG repair and Wilson deformation

For CSG couplings \(t_k>0\), each precursor ideal \(I\) has raw weight

\[
\lambda(|I|,m_I)
=\sum_{k=m_I}^{|I|}
\binom{|I|-m_I}{k-m_I}t_k,
\]

and the exhaustive ideal sum equals \(\lambda(n,0)\) for the original parent
and both intermediates.  The largest identity residual across all four tested
coupling families is `1.421e-14`.

At every parent, replace only the core/full pair by

\[
w_A(h)=B p(h),
\qquad
w_B(h)=B[1-p(h)],
\]

where \(B\) is their unchanged CSG total.  Because both marked precursors have
the same intrinsic signatures before and after the peer append, \(B\) is
stage-independent to `0.000e+00`.  Consequently

\[
P(A\!\to\!B\mid h)=P(B\!\to\!A\mid h)
\]

for all nine Wilson sectors and all four coupling families.  The maximum
probability residual is `2.168e-19` and the
coherent square-root amplitude residual is
`6.939e-18`.

## Positivity, locality, and archives

- every deformed all-birth kernel is positive and normalized, with maximum
  residual `4.441e-16`;
- every all-birth quantum map is isometric to
  `4.441e-16`;
- every ratio among nonreading transitions is Wilson-independent to
  `0.000e+00`;
- the marked core/full ideals are invariant under every parent automorphism;
- after the canonical AB/BA archive exchange, the minimum coherent visibility
  is `1.000000000000`.

No fitted phase or interchanger is required beyond exchanging the two peer
archive records.

## Premortem ledger

| Check | Status | Result |
|---|---|---|
| Analytical test first | CLEAN | The 17/20/18 ideal counts expose the naive defect. |
| Observable well-defined | CLEAN | Both paths reach the same final causet after newborn exchange. |
| Smuggled assumption | FLAG RESOLVED | Uniform weights retired; existing CSG \(\lambda\) baseline used. |
| Physical vs artifact | CLEAN | Automorphism and archive exchanges remove natural labels. |
| Effect size | CLEAN | The rejected defect is 10%; accepted residuals are exact zeros/numerical roundoff. |
| Simplest alternative | CLEAN | Intermediate normalization fully explains the naive failure. |
| Falsifiability | CLEAN | CSG sums, path products, or archive visibility could have failed. |

## Consequence

The Wilson-conditioned response survives its first nontrivial cylinder, but
only after replacing the exploratory uniform-ideal baseline with genuine CSG
weights.  The free zero/nonzero response is not constrained by this peer
square: its \(p(h)[1-p(h)]\) factors commute and cancel between routes.

The next decisive gate is nested rather than peer growth: append a second
timelike cap causally above the first while both read the same durable Wilson
core.  That will show whether this nondemolition response composes cleanly or
recreates the overlapping-backreaction obstruction that killed repeated Hesse
updates.
