# The second topology-changing cylinder and the automorphic-top tower

## Verdict

The second nonisomorphic cylinder retains quantum geometry at finite size:

\[
\boxed{\eta_3^{\max}=\frac1{\sqrt3}}.
\]

Its gauge-invariant (pi/3) Bargmann phase survives with

\[
(\eta_3^{\max})^3=\frac1{3\sqrt3}\approx0.192450
\]

of the sharp magnitude.

But the same exact calculation generalizes to (m) causally identical tops:

\[
\boxed{\eta_m^{\max}=\frac1{\sqrt m}}.
\]

Consequently, if ordinary CST permits arbitrarily many such tops and one demands a single stage-independent visibility with exact boundary pullback through every extension, then

\[
\boxed{\eta_{\rm universal}=0}. 
\]

Finite topology change remains quantum; unbounded exact naturality classicalizes the comparison.

## The explicit second cylinder

Use the seven-event causet

\[
0<\{1,2,3\}<\{4,5,6\},
\]

where all three maximal events have the same three parents. Its Hasse graph has

```text
vertices                   7
Hasse edges               12
cycle rank                 6
displayed cycle-basis rank 6
incidence-kernel residual  0
```

The six cycle coordinates split as

\[
(g,h,k),\qquad g,h,k\in\mathbb Z_3^2,
\]

where (g) is the old theta cycle pair and (h,k) compare the old top with the two new tops.

The three top transpositions act exactly on this cycle space. Their involution and (S_3) braid residuals are both zero. The three possible parent embeddings are

\[
(g,0,0),\qquad(g,g,0),\qquad(g,0,g).
\]

Every pair intersects only at (g=0), with exact overlap residual zero. Thus this is genuinely a three-slice version of the earlier duplicate-top problem, not a repetition of the same two-slice cylinder.

## Exact (S_m) reduction

For (m) identical tops, there are (m) automorphic parent slices. Let

\[
A=A_\eta=\frac{1-\eta}{3}I+\eta E_{\rm Hesse},
\]

and let (C) be the common off-diagonal compression of the child effect between two different slices. Define

\[
D=A-C.
\]

The permutation representation of (S_m) splits into one symmetric sector and (m-1) standard sectors. Positivity of the child effect and its complement becomes

\[
\begin{array}{ll}
F_{\rm sym}=mA-(m-1)D\geq0,
&F_{\rm std}=D\geq0,\\[2mm]
(I-F)_{\rm sym}=I+(m-1)M-mA+(m-1)D\geq0,
&(I-F)_{\rm std}=I-M-D\geq0,
\end{array}
\]

where (M=|0\rangle\langle0|) is the shared-history projector.

On the unique nontrivial two-projection plane, write (D=d|n\rangle\langle n|). The four inequalities give

\[
\frac{m(1+\eta+\eta^2)-3}{3(m-1)}
\leq d\leq
\frac{m(1+\eta-2\eta^2)}{3(m-1)}.
\]

The interval is nonempty exactly when

\[
m\eta^2\leq1.
\]

At equality, an explicit (D) on the remaining Hesse range and kernel summands makes all four blocks positive. Hence the bound is both necessary and sufficient:

\[
\eta_m^{\max}=m^{-1/2}.
\]

The construction was directly audited for (m=2,ldots,16); every reduced LMI is positive to machine precision and every upper bound is saturated.

## First two cylinders

| identical tops (m) | cycle rank | maximum visibility | retained Bargmann magnitude |
|---:|---:|---:|---:|
| 2 | 4 | (1/\sqrt2=0.707107) | (1/(2\sqrt2)=0.353553) |
| 3 | 6 | (1/\sqrt3=0.577350) | (1/(3\sqrt3)=0.192450) |

The second cylinder therefore confirms the mechanism but tightens the allowed interval.

## The unbounded-top consequence

Sequential growth can add arbitrarily many incomparable maxima with the same three-element precursor. At (m) tops the cycle rank is (2m), while exact (S_m) covariance gives

\[
\eta\leq\frac1{\sqrt m}.
\]

If the same parent effect must pull back exactly from every such cylinder, then it must satisfy this inequality for every (m). Therefore only

\[
\eta=0
\]

survives.

This is not the original Sorkin--Surya no-go returning unchanged. Decoration still supports conserved finite-interface coherence and genuine finite-cylinder phases. The new obstruction comes from combining:

1. arbitrary automorphic incidence multiplicity;
2. unlabeled causal covariance;
3. a fixed visibility; and
4. exact boundary naturality across rank-changing extensions.

The fourth condition is stronger than register-aware Bell causality by itself and must remain explicitly labelled as such.

## Why bounded incidence now matters

If the number of causally identical alternatives visible to one comparison is bounded by (m\leq M), then a nonzero universal floor remains possible:

\[
\eta\leq\frac1{\sqrt M}.
\]

This makes a bounded-incidence principle structurally meaningful: it prevents unlimited automorphism-orbit dilution of quantum phase.

The earlier stage-8 result found a bounded **description** of local incidence using a finite mod-6 operation histogram. That is supportive but not sufficient here. A finite descriptor can encode arbitrarily large multiplicity modulo six; it does not impose a hard bound on the number of identical tops. The two notions of “bounded incidence” must not be conflated.

There are now three possible escapes:

1. **Bound comparison support:** only a finite causal neighborhood participates in one coherent quotient.
2. **Allow visibility to run:** use (eta_m\sim m^{-1/2}) as a genuine coarse-graining/decoherence law instead of demanding exact pullback.
3. **Retain top provenance:** distinguish the copies with durable records, which restores consistency but removes their cross-geometry interference.

The first two preserve some quantum geometry. The third returns to the append-only record theory.

## Physical interpretation

The (m^{-1/2}) law is the amplitude dilution expected when one coherent comparison is shared among (m) indistinguishable alternatives. Its Bargmann magnitude decays as

\[
|\mathcal B_m|\propto m^{-3/2}.
\]

This offers a plausible finite-to-macroscopic story:

- small causal interfaces can be genuinely quantum;
- topology creation adds unavoidable comparison noise;
- large automorphism orbits become effectively classical.

However, interpreting this as physical renormalization requires relaxing exact boundary pullback in a controlled CP manner. Under the current exact-natural-transformation axiom it is a no-go, not a running law.

## Premortem ledger

| check | status | note |
|---|---|---|
| analytical test first | CLEAN | (S_m) representation theory reduces every cylinder to four finite blocks. |
| observable well-defined | CLEAN | The visibility is fixed-trace Hesse coherence; the phase is the Bargmann invariant. |
| smuggled assumption | **DECLARED** | Exact pullback across rank-changing cylinders is stronger than Bell causality. |
| algorithm artifact | CLEAN | Incidence kernels and unlabeled top automorphisms are exact. |
| effect size | CLEAN | The second-cylinder visibility is (1/\sqrt3); the tower decay is algebraic. |
| simplest alternative | CLEAN | Decay follows from orbit multiplicity, not simulated decoherence. |
| falsifiability | CLEAN | Bounded support, nonexact pullback, or a physical distinguishing register invalidates the zero-limit inference. |

## Where to go next

The most informative next question is no longer a third finite cylinder. The general tower already contains all (m).

We should decide between two sharply different architectures:

1. derive a local bound (M) on the coherent comparison support from the durable finite-register/read architecture; or
2. replace exact pullback with a CP renormalization law and test whether
   
   \[
   \eta_m=m^{-1/2}
   \]
   
   composes consistently, respects connected-spectator Bell ratios, and retains the incidence conservation law.

The first produces permanently local quantum geometry. The second produces scale-dependent decoherence and a classical macroscopic limit.

## Reproduction

```powershell
python working/hesse_multi_top_visibility_gate.py
```

The complete certificate is `working/hesse_multi_top_visibility_gate.json`.
