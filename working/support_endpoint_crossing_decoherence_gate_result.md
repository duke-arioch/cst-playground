# Endpoint-crossing decoherence-functional gate

## Verdict

**PASS on the certified support tower.**  For every `tau>0`, two histories
containing nonisomorphic three-birth causal shapes have a nonzero interference
term when compared at their common four-birth physical boundary.

The construction adds no phase, eraser, or coupling.  It uses the four marked
last-birth sectors with exact weights `1/4`, the derived raw comparison
coisometry, its canonical support projector and complement, and the durable
state `K_tau`.

Both outcome kernels are strongly positive and grade-2 additive.  When the
cap result is unread, their cross terms cancel exactly and the classical CSG
diagonal `(1/4,3/4)` is recovered.  This is finite completed-region quantum
causal geometry, not yet a quantum local growth law or continuum theory.

## Physical alternatives and comparison

The conditioned D4 support object has four marked D3 sectors `F,P,Q,R`, each
containing six of its 24 natural orders.  Under causal automorphisms they form
two nonisomorphic shapes:

```text
missing full F          multiplicity 1, weight 1/4
missing one of P,Q,R    multiplicity 3, weight 3/4.
```

Their common D4 completion is the physical boundary.  On the marked sectors,

\[
K_\tau^{(4)}={1-\tau\over4}I_4
 +\tau|\Omega_4\rangle\langle\Omega_4|,
\qquad |\Omega_4\rangle={1\over2}(1,1,1,1)^T,
\]

and the derived fold is

\[
Q_4={1\over2}[I,I,I,I].
\]

It is an exact coisometry, so

\[
E_{\rm yes}=Q_4^\dagger Q_4,
\qquad E_{\rm no}=I-E_{\rm yes}
\]

is a complete projective cap instrument.  The cross-context gate fixes its
relative phase to zero.

For outcome `y`, define

\[
D_y=K_\tau^{(4)}\circ E_y^T.
\]

This is the fine-history formula `D_y(i,j)=Tr(E_y P_i K_tau P_j)`.
Strong positivity follows from the Schur product theorem, while completeness
gives

\[
D_{\rm yes}+D_{\rm no}={1\over4}I_4.
\]

## The two-shape kernels

Summing `P,Q,R` only after constructing the positive marked kernels gives

\[
D_{\rm yes}^{\rm shape}
={1\over16}\begin{pmatrix}1&3\tau\\3\tau&3+6\tau\end{pmatrix},
\]

\[
D_{\rm no}^{\rm shape}
={1\over16}\begin{pmatrix}3&-3\tau\\-3\tau&9-6\tau\end{pmatrix}.
\]

Both are positive for `0<=tau<=1`, and their sum is exactly
`diag(1/4,3/4)`.  The cross entry between nonisomorphic shapes is

\[
D_{\rm yes}^{CV}={3\tau\over16},
\]

contributing `3 tau/8` to the selected probability.  The full probabilities
are

\[
P({\rm yes})={1\over4}+{3\tau\over4},
\qquad P({\rm no})={3(1-\tau)\over4}.
\]

Half of the coherent probability shift is cross-shape interference; half is
interference among the three marked presentations within the partial shape.

## Why the marked construction matters

Applying the reduced two-shape projector directly at `tau<1` would silently
erase antisymmetric `P,Q,R` records.  The gate instead defines the instrument
with `Q_raw` on all marked sectors and then coarse-grains the positive outcome
kernels.

Separately, an exact covariant CPTP channel sends the four-sector state to
`K_tau(1/4,3/4)`.  Its coherent component descends `Q_4` to

\[
Q_2=[(1/2)I,(\sqrt3/2)I],
\]

while its two antisymmetric record components are invisible to the cap fold.

## Gates

| test | worst result |
|---|---:|
| minimum eigenvalue, marked and shape kernels | `-3.54e-17` |
| unread CSG residual | `0` |
| normalization residual | `0` |
| grade-2 residual | `0` |
| partial-shape S3 covariance residual | `0` |
| Q/projector/complement residuals | `0` |
| inherited growth-square residual | `0` |
| inherited cross-context residual | `2.54e-16` |
| payload partial-trace residual | `5.56e-17` |
| disjoint-spectator residual | `5.56e-17` |
| four-to-two state descent residual | `3.33e-16` |

All inherited one- and two-step face-durability gates also pass.

## Interpretation

The earlier target was phrased too strongly as interference between different
final boundary conditions.  Quantum histories instead require different
internal geometries ending at one physical proposition.  This support tower
now provides exactly that.

The live/unread geometry marginal remains classical CSG, and `tau=0` has no
geometry interference.  Thus the result is state-dependent completed-region
quantum geometry—not a claim that local birth probabilities themselves are
complex or that inequivalent final universes interfere.

More generally, whenever a natural common-boundary coisometry `Q` exists,
`E=Q^*Q` and the Schur kernels

\[
K\circ E^T,\qquad K\circ(I-E)^T
\]

give a normalized strongly positive completed-region instrument with diagonal
unread recovery.  The remaining hard problem is extending and composing the
natural `Q_raw` functor on larger and overlapping causal regions.

## Next gate

Apply this construction simultaneously to overlapping caps in the five-sector
raw tower.  Require direct-versus-staged equality, compatible marginals,
spacelike order independence, spectator locality, and preservation of one
`tau`.  A pass would establish composable observer physics rather than a
special single-cap effect.
