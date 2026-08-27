# Read-local decorated Kraus tangent classification

## Verdict

Within the certified decorated Markov state, the classification is complete:

```text
physical record/geometry probability tangents     1
physical independent-birth phase tangents         0
```

The surviving direction is the already glimpsed zero/nonzero-Wilson-record
contrast between the two geometry classes.  It integrates to positive,
normalized kernels and passes Bell causality, DGC, record covariance, and the
completed-boundary cap.  It is a classical record-conditioned backreaction,
not coherent carrier evolution.

Every DGC-flat read-local phase on the complete first Wilson-parent diamond
complex is an endpoint-basis coboundary.  After quotienting gauge, no coherent
local bulk tangent remains.

## Declared scope

The local state contains:

- the six-event Wilson parent;
- its zero/nonzero $GL(2,3)$ record orbit;
- the immutable three-archive family;
- the two mature geometry classes; and
- every independent legal birth from that parent.

It does **not** contain a locally generated future-geometry qubit.  The earlier
carrier-genesis classification excluded such a carrier under the same Markov
and Bell assumptions.  Also outside this gate are timelike Weyl processes,
non-Markov endpoint rules, and higher-categorical physical state.

## Premortem

| Check | Status | Note |
|---|---|---|
| Analytical test first | CLEAN | Both sectors reduce to finite rank/nullity calculations. |
| Observable well-defined | CLEAN | A physical tangent is normalized and read-local, modulo record-blind response and endpoint basis coboundaries. |
| Smuggled assumption | **FLAG/CONTAINED** | Completeness is claimed only for the existing decorated Markov state; no unavailable local carrier is inserted. |
| Physical versus algorithmic | CLEAN | All 17 births and all 136 distinct commuting faces are included. |
| Effect size | CLEAN | Dimensions are exact; surviving directions are integrated at finite amplitude. |
| Simplest alternative | DECISIVE | The lone direction is ordinary record-conditioned probability redistribution. |
| Falsifiability | CLEAN | Nonzero $H^1$, failed contrast sewing, or a covariantly generated carrier would change the conclusion. |

## Probability/effect tangent

$GL(2,3)$ has two record orbits of sizes 1 and 8, preserved by cycle reversal.
The durable archive has two geometry classes.  In the ordered basis

\[
(0,T),(0,N),(\ne0,T),(\ne0,N),
\]

constant-total normalization is

\[
\begin{pmatrix}
1&1&0&0\\
0&0&1&1
\end{pmatrix}\delta=0.
\]

The matrix has rank two and nullity two.  One tangent,

\[
(1,-1,1,-1),
\]

is record blind and is quotiented as an ordinary undecorated redistribution.
The remaining physical direction is

\[
\boxed{(1,-1,-1,1)}.
\]

It increases the $T$ weight for $h=0$ while decreasing it for $h\ne0$, with
the opposite changes in $N$.

The direction was integrated at
$\epsilon=\pm0.05,\pm0.10$ for all four CSG families and all nine records:

| Audit | Result |
|---|---:|
| DGC instances | 6,912 |
| Maximum DGC residual | $1.73\times10^{-18}$ |
| Bell comparisons | 110,160 |
| Maximum Bell residual | exactly $0$ |
| Normalization residual | $1.11\times10^{-16}$ |
| Minimum transition probability | $6.43\times10^{-4}$ |
| Minimum completed-cap eigenvalue | $-9.71\times10^{-17}$ |
| Unread-cap/classical residual | $2.22\times10^{-16}$ |

The negative eigenvalue is roundoff.  This is an integrable physical coupling
direction, not merely a formal infinitesimal.

## Complete phase complex

The 17 root births give 17 one-step children.  Every pair of distinct births
forms a commuting diamond, giving 136 final vertices and 136 square faces.
The resulting cell complex has

\[
(V,E,F)=(154,289,136).
\]

Let $\partial_1:C_1\to C_0$ and $\partial_2:C_2\to C_1$.  The exact census
finds

\[
\operatorname{rank}\partial_1=153,
\qquad
\operatorname{rank}\partial_2=136,
\qquad
\partial_1\partial_2=0.
\]

A DGC-compatible phase is a closed 1-cochain.  Therefore

\[
\dim Z^1=289-136=153,
\qquad
\dim B^1=153,
\]

and hence

\[
\boxed{H^1=0}.
\]

The same ranks hold over $\mathbb F_2$, $\mathbb F_3$, and $\mathbb F_5$.
Thus the result is not a floating-point rank accident.  It applies component
by component to a linearized matrix-valued connection as well: multiplying by
two record orbits and the four-dimensional $\mathfrak u(2)$ algebra still
gives zero physical phase dimension.

The intrinsic phase used as the preceding gate's underdetermination control
has exactly zero diamond curvature.  Solving for endpoint potentials
reconstructs it with residual $3.38\times10^{-14}$, confirming that it is a
pure basis coboundary rather than quantum holonomy.

## Meaning for the programme

The mature finite architecture now separates cleanly:

```text
decorated stochastic bulk:
    one genuine Wilson-record/geometry response coupling

read-local coherent bulk phase:
    none after DGC and gauge quotient

completed-region boundary:
    positive conditioned interference remains
```

So the programme has not derived quantum bulk geometry.  It has derived a
classical decorated causal dynamics with one physical backreaction contrast,
together with a nonclassical completed-boundary functional.  This is a
coherent boundary-quantum/classical-bulk toy theory.

The no-go is not broader than that.  Timelike noncommutativity has no reversed
legal diamond and is invisible to this $H^1$ calculation.  A whole-history
quantum measure or higher-categorical provenance state would also evade the
finite Markov ansatz by changing the state space, not by finding a missed
local phase direction.

## Recommended next step

Stop the local Markov phase search.  Consolidate the accumulated results into
a **boundary-quantum/classical-bulk dichotomy theorem** with explicit
hypotheses and escape clauses.  It should state:

1. incidence/Wilson memory and one classical backreaction direction survive;
2. independent-birth DGC-flat phases are gauge on the first complete local
   complex;
3. no local future-geometry carrier is generated under the certified Bell
   assumptions;
4. completed-region contraction nevertheless supports a positive quantum
   boundary functional;
5. quantum bulk dynamics therefore requires an explicitly identified relaxed
   assumption: timelike field/interface transport, non-Markov whole-history
   dynamics, or higher-categorical state.

Only after that consolidation should we choose one of those three escape
routes.  This avoids reopening phase ansätze already excluded by the theorem.

## Reproducibility

- Script: `read_local_kraus_tangent_classification_gate.py`
- Machine ledger: `read_local_kraus_tangent_classification_gate.json`

