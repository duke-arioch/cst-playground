# Decorated two-cap union-carrier gate

## Verdict

**The 216-state decorated union carrier exists and covaries, but its local
faces force exact cap-order/decoration factorization.**

There is no face-compatible nonfactorizing comparison left for the decorations
to select.  Consequently the decorated append law cannot derive a measurement
order or an unsharpness parameter without abandoning an already-certified
local `Q5` face or adding a genuinely new mixed associator.

Within the present support tower, the observer fork is now a theorem rather
than an unfinished numerical search.

## Union incidence carrier

The genuine two-cap union has ten events and eighteen Hasse edges:

```text
one root
three middle events
three full-support tops: AL, F, AR
three pair-supported tops: P, Q, R
```

Over `F3`, both the oriented and unoriented incidence matrices have rank nine.
The connected cycle rank is

\[
 E-V+1=18-10+1=9.
\]

An explicit nine-column cycle basis has rank nine and zero oriented boundary.
The full character group therefore has size `3^9 = 19683`.  The direct
extension of the certified support carrier is

\[
 \mathcal H_{216}
 =T_{A_L}\times T_F\times T_{A_R}
  \times B_P\times B_Q\times B_R,
\]

where each `T` is the three-point triangular full-top carrier and each `B` is
the two-point partial-top carrier.  Hence

\[
 \dim\mathcal H_{216}=3^3 2^3=216.
\]

## Exact covariance

The carrier is affinely closed under:

- middle rotation;
- middle reflection;
- `AL <-> F`;
- `F <-> AR`.

The last two generate every permutation of the three full tops.  All carrier
permutation and resolved-comparison covariance residuals are exactly zero.
The middle actions require the expected affine character shifts; the full-top
swaps require no shift.

All six inherited nontrivial `P/Q/R` associators also pass.  Their largest
unitarity residual is `1.14e-16`, while every `Q6` covariance residual is zero.
No new mixed union-only associator was introduced.

## Resolved union comparison

Let `U_x` be the resolved parent-plus-newborn unitary for missing top `x`.
The derived six-sector comparison is

\[
 Q_6={1\over\sqrt6}
 [U_{A_L},U_F,U_{A_R},U_P,U_Q,U_R]
 :\mathbb C^{1296}\longrightarrow\mathbb C^{216}.
\]

Its coisometry residual is `2.22e-16`.  After transporting every sector by
`U_x^dagger`,

\[
 Q_6=\langle\Omega_6|\otimes I_{216}
\]

exactly.  The measured factorization residual is zero.

Restricting and renormalizing to either physical support region gives its
certified five-sector comparison tensored with the resolved label of the
exterior full top:

```text
left  face: AL,F,P,Q,R     residual 5.56e-17
right face: AR,F,P,Q,R     residual 5.56e-17
```

Thus the old 72-state `Q5` law is recovered rather than merely approximated.

## Factorization theorem

Write a general union comparison in transported blocks as

\[
 Q=[B_{A_L},B_F,B_{A_R},B_P,B_Q,B_R].
\]

Suppose the left face agrees with its certified `Q5` up to output unitary
`W_L`, and the right face agrees up to `W_R`.  Face normalization gives

\[
 B_x={1\over\sqrt6}W_L
 \quad(x\in L),
 \qquad
 B_x={1\over\sqrt6}W_R
 \quad(x\in R).
\]

The faces share the four full-rank blocks `F,P,Q,R`.  Any one shared block
already implies `W_L=W_R`; the four provide redundant certification.
Therefore

\[
 \boxed{Q_6=\langle\Omega_6|\otimes W}
\]

for one common output unitary `W`.  That unitary is a boundary-carrier gauge
and contains no cap-order information.

Accordingly,

```text
dimension of face-compatible nonfactorizing comparison space = 0.
```

This theorem is stronger than a symmetry scan.  It follows from the two local
cylinder requirements themselves.

## Nonfactorizing controls

Coisometry alone is insufficient.  As a control, apply a nonconstant `Z3`
decoration phase to only `AL`, or only `AR`.  Both altered maps remain global
coisometries to `2.23e-16`, demonstrating that normalization does permit
sector-controlled decoration.

However, each control violates the certified local face containing that
sector by

\[
 0.7745966692.
\]

The exclusion is therefore order one.  It is local compatibility—not a
numerically fragile covariance preference—that removes the coupling.

## Interpretation

The programme now has a clean three-way separation:

```text
append law and decorations:
    determine allowed histories and covariant comparison maps

global state tau:
    determines retained/coherent history evaluation

observer operation:
    chooses which compatible observable or ordered instrument is performed
```

It was reasonable to ask whether the last line followed from the first.  On
this support tower it does not, and demanding that it do so was too strong.
Ordinary quantum theory also supplies an algebra of possible operations rather
than dynamically selecting which measurement an observer performs.  Sharp
overlapping cap questions are incompatible; ordered instruments and unsharp
joint POVMs are different legal experimental choices.

This is not another free bulk coupling.  `eta` belongs to a chosen order-free
joint apparatus, just as detector resolution does.  It need not be a constant
of the universe or part of the cosmological state.

## Scope

The result covers:

1. the explicit ten-event support union;
2. its incidence and supported character carrier;
3. the generated causal symmetry group;
4. all inherited nontrivial `P/Q/R` associators;
5. resolved append maps and both certified regional faces.

It does not rule out postulating a new associator that exists only when both
exclusive tops are present and mixes decoration with cap order.  No such
object is supplied by CST, incidence conservation, the existing chain
complex, or either local support region.  Adding one would therefore be new
boundary/observer law, not a derivation from the frozen architecture.

## Next step

Stop trying to make bulk growth select an observer's POVM.  The next physical
gate should instead use the certified operation algebra correctly: append a
future geometry after one completed-cap outcome and test whether

1. conditioned future geometry depends nontrivially on that outcome;
2. summing over the unread outcome restores the classical CSG continuation;
3. spacelike spectators remain Bell-independent; and
4. different legal factorizations give the same conditioned probability.

A pass would turn the completed-region interference into an operational
quantum-gravity prediction without confusing measurement choice with a law of
Nature.

