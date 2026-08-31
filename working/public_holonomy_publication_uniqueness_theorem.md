# Uniqueness theorem for faithful public-holonomy publication

## Purpose and boundary of the result

The public-ledger theorem determines which holonomy information becomes
available during growth. This theorem asks a different question:

> If that information becomes a sharp, faithful, durable public record, is the
> measurement mechanism still free?

The answer is essentially no. The induced measurement channel is uniquely the
dephasing conditional expectation. At minimum pointer capacity, its pure
Stinespring dilation is the controlled copy up to pointer coordinates and
sector phases. Strict affine record covariance removes the nonconstant phases.

The theorem does **not** imply that publication occurs. The identity/no-record
channel remains natural, local, and nondemolition. Publication is still the
one remaining physical trigger.

## Setup

Let `X` be a finite holonomy record set. In the CST application,

\[
X=H^1(G;\mathbb F_3)
\]

or, relative to an already published parent class, one extension fiber of
cardinality `3^r`. Let

\[
\mathcal H_X=\ell^2(X),\qquad P_x=|x\rangle\langle x|.
\]

Let a pure publication dilation be an isometry

\[
V:\mathcal H_X\longrightarrow\mathcal H_X\otimes\mathcal K_P.
\]

We separate five conditions.

1. **Nondemolition:** the holonomy sector is not changed,
   `(P_x tensor I)V=VP_x`.
2. **Sharp faithful public record:** a pointer PVM distinguishes every `x`
   with zero error.
3. **Minimal fresh memory:** the pointer has the smallest dimension consistent
   with condition 2.
4. **Naturality:** graph isomorphisms, record charts, and affine record actions
   act on source and pointer together.
5. **Channel-level spectator locality:** on a neutral spectator the
   implementation factors as a core publication tensored with spectator
   identity, up to an outcome-independent spectator evolution.

The fifth condition is stronger than Bell locality of outcome probabilities.
That distinction is necessary.

## The classification theorem

### 1. Nondemolition block form

Nondemolition implies

\[
V|x\rangle=|x\rangle|\phi_x\rangle
\]

for normalized pointer states `phi_x`. Conversely, every map of this form is
an isometry because the source sectors are already orthogonal. Therefore
nondemolition alone places no orthogonality requirement on the pointer.

### 2. Faithfulness forces orthogonal pointer states

Perfect discrimination of pure states is possible exactly when

\[
\langle\phi_y|\phi_x\rangle=\delta_{xy}.
\]

Tracing the pointer then gives

\[
\operatorname{tr}_P(V\rho V^\dagger)
=\sum_xP_x\rho P_x
=:\Delta_X(\rho).
\]

Thus every sharp faithful nondemolition publication has the same reduced
channel: the diagonal conditional expectation in the intrinsic `H^1` basis.
This is the measurement-channel uniqueness statement.

### 3. Minimal dilation is controlled copy

Faithfulness requires `dim K_P >= |X|`. At equality, the orthonormal family
`{phi_x}` is a basis. Hence a pointer unitary `U` and phases `theta_x` give

\[
V|x\rangle=e^{i\theta_x}|x\rangle U|x\rangle.
\]

Equivalently, `V` is the canonical controlled copy followed by a pointer
unitary and a diagonal source-sector phase. These phases do not change
`Delta_X`, so the traced channel is more rigid than its coherent dilation.

Repeatability and two-reader order independence do not remove the phases.
Graph-automorphism covariance only makes them constant on automorphism
orbits. If the strict covariance group includes all additive translations of
the record, it is transitive on `X`, so every `theta_x` is equal. The common
phase is physically irrelevant. Under this full affine covariance the
canonical controlled copy is unique up to pointer coordinates and one global
phase.

### 4. Exact incremental memory

For a growth restriction

\[
f:X_{\rm child}\to X_{\rm parent}
\]

with a previously published parent value `y`, faithfulness only needs to
distinguish the extensions in `f^{-1}(y)`. If the birth raises cycle rank by
`r`, the public-ledger theorem gives

\[
|f^{-1}(y)|=3^r.
\]

Orthogonality gives the lower bound `dim K_fresh >= 3^r`; a controlled copy in
any fiber chart attains it. Therefore exactly `r` fresh pointer trits are
necessary and sufficient. The pointer is a fiberwise torsor register, not a
canonically named global tensor factor.

### 5. Restriction and refoliation

Reading the parent label from a copied child record gives `f(x)`, exactly the
same classical label obtained by restricting first. Thus public labels are
restriction-natural.

At the channel level, fine publication contains more irreversible information
than coarse publication. If `Delta_f` pinches only between distinct parent
fibers, then

\[
\Delta_X\Delta_f=\Delta_f\Delta_X=\Delta_X.
\]

It would be incorrect to claim `Delta_X=Delta_f`. Instead, full final
publication absorbs every earlier coarse publication. Consequently, once the
same final `H^1` class is faithfully published, different sequences of
intermediate closure reads have the same final dephasing channel. This is the
proper refoliation statement.

### 6. Why probability Bell locality is insufficient

Let `S` be a spectator and choose unitaries `U_x` on it. The dilation

\[
V_{\rm twist}|x\rangle|s\rangle
=|x\rangle U_x|s\rangle|x\rangle_P
\]

is nondemolition, repeatable, minimally faithful, and has pointer effects

\[
P_x\otimes I_S.
\]

Therefore every outcome probability depends only on the reduced core state:
it passes the probability-level Bell test. Nevertheless, the spectator's
conditional state depends on `x`; the implementation is not channel-local.

Requiring channel-level spectator locality removes this freedom. Up to one
outcome-independent spectator evolution, the dilation factors as

\[
V_X\otimes I_S.
\]

If the spectator must be untouched, that common evolution is the identity.
Thus channel-level locality is the load-bearing hypothesis for local
implementation uniqueness.

## Controls showing what is not derived

### Unfaithful partial record

Pointer states may overlap while the source holonomy remains nondemolished.
Tracing such a pointer only partially suppresses coherence, and the record has
nonzero discrimination error. This is a valid weak measurement, not a sharp
public fact.

### No publication

The isometry

\[
V_0|x\rangle=|x\rangle|0\rangle
\]

is natural, nondemolition, repeatable in the vacuous sense, and spectator
local. It preserves every source coherence and carries no faithful record.
Hence none of the kinematic principles forces publication to happen.

## The precise conclusion

```text
if no public fact is required:
    identity/no-record and partial records remain possible

if a sharp faithful public fact is required:
    the reduced channel is uniquely H¹ dephasing

if minimum memory is also required:
    the pure dilation is controlled copy up to pointer unitary and phases

if strict affine covariance is required:
    nonconstant phases disappear

if channel-level spectator locality is required:
    hidden outcome-dependent spectator twists disappear
```

The mechanism is therefore classified. The remaining freedom is the trigger:
why, whether, or under what physical condition an available closure class is
promoted to a public fact.

## Premortem audit

| Check | Status | Note |
|---|---|---|
| 1. Analytical test first | CLEAN | Nondemolition block form and orthogonal-pointer minimality prove the classification directly. |
| 2. Observable well-defined | CLEAN | “Public” means a perfectly distinguishable durable pointer; traced channel and coherent dilation are separated. |
| 3. Smuggled assumptions | CLEAN | Faithfulness, minimality, affine covariance, and channel locality are named hypotheses. |
| 4. Physical vs artifact | CLEAN | The proof is basis-free and the certificate exhausts the declared restriction charts. |
| 5. Effect size | CLEAN | Memory is exactly `3^r`; the spectator counterexample has order-one channel defect. |
| 6. Simplest alternative | CLEAN | Identity/no-publication and overlapping-pointer partial records are retained. |
| 7. Falsifiability | CLEAN | A smaller faithful pointer, nondephasing faithful read, or channel-local non-copy dilation would reject the theorem. |

