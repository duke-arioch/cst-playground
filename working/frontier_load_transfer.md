# Deletion-transfer loads: bounded-degree lookahead, not yet preserved growth

## Outcome

The square–cube normal form makes the remaining extension conditions simpler
than their original ratio-graph coordinates suggest. Under the same native
unit-weight T/S/Kc/Ki/F menu and full marked archives:

- with data through grade n-2 fixed, agreement of the core normalization
  demands for grade n is **linear in H at grade n-1**;
- every outside parent touches at most two shared square-factor components;
- consequently its strict extension-budget test is polynomial of degree at
  most two in that same latest layer, after multiplying positive denominators.

These bounds hold at arbitrary finite depth by the arguments below. The number
of variables and constraints can still grow rapidly. Bounded degree is not
bounded computational cost or an existence theorem.

In the complete native graphs through grade six, every outside parent touches
at most one *forced* component. There all budget tests are linear, and the
positive next-extendable latest-layer region, with the older prefix fixed, is
a relatively open convex polyhedral region. The saved unsuccessful and
successful fifth allocations locate an exact boundary of this region.

**No family invariant under another birth has been constructed.** Convexity
under mixing compatible latest-layer tables is different from preservation
under growth. No seventh-grade graph, new dynamics, or geometry claim is made.

[Exact audit](support_frontier_load_transfer_gate.json),
[script](support_frontier_load_transfer_gate.py), and
[square–cube theorem and one-step criterion](frontier_overlap_normal_form.md).

## 1. The cancellation

Fix positive harmonic, spectator-compatible data through n-2. Allow the
positive values h(P)=H(P) at grade n-1 to vary subject to their own harmonic
and spectator equations. Those equations are affine/linear because all older
values are fixed.

Consider a shared successor Y=P_a at grade n. It has at least two removable
new maxima. The newborn a is one; choose another, c. Then c was an untouched
maximum of P. Set X=P without c. The births a and c are independent at X, and
the square formula gives

```text
H_new(P_a) = chi_[X] h(P) h(X_a) / H(X),
H_new(P_a)/h(P) = chi_[X] h(X_a)/H(X).
```

The second factor is a conditional probability in the alternative deletion
context X, not necessarily a context visited on the realized history. This
is a comparison identity, not permission for an observer to access that
alternative history. No physical deletion operation is added.

For each parent P and shared component C define the transferred sum

```text
S_PC(h) = sum over actions a with component C of h(X_a)/H(X).
```

Choose a legal c for each term. Each denominator belongs to fixed grade n-2,
so S_PC is a homogeneous linear form with positive coefficients in h. Count
enabled actions with their multiplicities.

### Independence of the deletion choice

If c and d are both eligible for the same action a, delete them both and put
Z=P without c,d. Earlier spectator compatibility gives

```text
h(Z_da)/h(Z_ca) = H(Z_d)/H(Z_c).
```

Thus h(Z_da)/H(Z_d)=h(Z_ca)/H(Z_c): either deletion gives the same transferred
rate. The three independent births a,c,d also connect the relevant square
components by the preceding cube theorem. The linear formulas may differ
off the valid earlier affine slice; their values agree on it. This distinction
matters when treating the h variables as independent formal symbols.

## 2. Core demands become load equalities

A core parent has at least three removable new maxima and all its successors
in one shared component C. Its normalization is

```text
1 = chi_C L_P(h),       L_P(h) := S_PC(h),
chi_C = 1/L_P(h).
```

The load L_P is strictly positive. Hence two core parents P,Q in C agree
exactly when

```text
L_P(h) - L_Q(h) = 0.
```

This is linear in the latest layer. Select one representative core parent
per forced component and write its load L_C. Choosing the representative
does not change the solution set after imposing all core agreement equations.
The reciprocal is the demanded square factor, not a free new coupling.

The same cancellation explains how loads evolve when the latest table is
varied: for h_t=(1-t)h_0+t h_1, L_C(h_t) interpolates linearly, whereas
chi_C(h_t)=1/L_C(h_t) generally does not. Treating chi as fixed along an
allocation segment requires a separate check.

## 3. Why at most two shared components matter outside the core

Every shared successor of P has an untouched old maximum c, so its component
is the component of P without c. Therefore the number of shared components
in P's row is at most the number of removable new maxima of P.

An outside parent has a private successor, hence at most two such maxima by
the preceding native arity/join theorem. It consequently touches at most two
shared components, and in particular at most two forced ones. A core parent
instead has one shared component by the three-comparison theorem.

Let F(P) be the forced components appearing in an outside row. After forced
contributions its fractional residual is

```text
r_P(h)/h(P) = 1 - sum_{C in F(P)} S_PC(h)/L_C(h).
```

The all-size one-step criterion says this must be strictly positive. All
unforced shared factors can then be chosen sufficiently small and positive,
and the private values absorb the positive remainder.

Since the loads are positive, the equivalent tests are:

| Forced components in the row | Strict budget condition |
|---|---|
| None | Automatic at this stage |
| C | L_C - S_PC > 0 |
| C,D | L_C L_D - S_PC L_D - S_PD L_C > 0 |

Thus the maximal degree is two, independent of the horizon. This is a
description of next-extendable h tables with older data fixed. It is not
globally quadratic if earlier denominators are also allowed to vary, nor
does it bound the complexity after projecting away multiple future layers.

### Two useful convexity statements, both scoped

If every outside row sees at most one forced component, the earlier h
equations, core-load equalities, coordinate positivity and residual tests
are all linear. Their intersection is an open polyhedral region relative
to its equality subspace; it may be empty. Convex mixing stays within this
next-extendable region.

Even if two forced components occur, a slice with all L_C fixed to supplied
positive values again has linear inequalities and is convex. Fixing those
values is a conditional slice, not a derived law or a guaranteed nonempty
construction. We do not claim that the unrestricted quadratic region is
convex, or that a native two-forced-component row has been found.

Neither statement contradicts the earlier nonconvexity control for mixtures
that vary the older prefix. Here H through n-2 remains fixed.

## 4. Complete exact finite audit

The verifier reloads the positive sixth witness, checks every harmonic and
spectator equation, reconstructs square components from independent triples,
and builds the transferred linear forms directly from legal squares. It then
compares every residual with an independent computation using the original
ratio-graph component scales. No optimizer is used.

| Target grade | Core parents | Forced components | Outside rows: zero forced | One forced | Two forced |
|---|---:|---:|---:|---:|---:|
| 2 | 0 | 0 | 6 | 0 | 0 |
| 3 | 0 | 0 | 37 | 0 | 0 |
| 4 | 0 | 0 | 238 | 0 | 0 |
| 5 | 16 | 1 | 487 | 1188 | 0 |
| 6 | 440 | 2 | 1696 | 11456 | 0 |

Two *shared* components really do occur: at target grade six there are 569
outside rows with two shared components. None has both forced. Therefore
the all-size bound of two cannot simply be replaced by one for shared
components, and the observed forced-component bound is kept finite-only.

There are 25492 repeated-deletion checks across the audited layers. All
agree exactly. Their all-size counterpart is the earlier spectator identity
in section 1, not numerical extrapolation.

## 5. An exact boundary along the saved allocation segment

Let h_0 be the saved fifth table before its final reallocation and h_1 the
successful fifth table. Both are strictly positive, normalized and spectator
compatible, and have exactly the same data through grade four. Define

```text
h_t=(1-t)h_0+t h_1,       0 <= t <= 1.
```

Every h_t is therefore a valid positive fifth prefix. Core-load agreement
holds at both endpoints and is linear, so it holds on the entire segment.
It does not alone ensure positive sixth extension: h_0 fails 24 budgets.

### A rejected shortcut

The initial audit explicitly tested whether both loads stayed fixed. They
do not:

| Sixth square-component index | L(h_0) | L(h_1) |
|---|---|---|
| 8 | 87296/43837 | 87296/43837 |
| 108 | 175788/58835 | 836766859662/281127338555 |

The attempted fixed-load control was stopped by an assertion before a
certificate was written. The final audit records the false constancy claim
as a countercontrol and uses the actual linear budget numerators instead.
Component indices refer only to this reproducible census ordering.

### The complete segment test

All 11456 relevant outside rows have a single forced component, so their
budget numerators interpolate linearly. Checking them all gives

```text
h_t admits a strictly positive sixth extension
  iff 4117619/4447926 < t <= 1      on this segment.
```

The lower threshold is about 0.926. One limiting parent is index 13579. Its
linear numerator is

```text
[ -4117619 + 4447926 t ] / 1031659958.
```

Its forced component has the constant load 87296/43837, so the residual
fraction changes from -374329/186765824 to 330307/2054424064. The certificate
stores the complete sparse linear form in fifth endpoint coordinates.

At the threshold this row has exactly zero residual while the fifth prefix
remains strictly positive. Its private sixth continuations cannot all receive
positive weight. This is a next-extension obstruction, not loss of positivity
of the existing table. We make no claim here about nonnegative sixth extensions.

At the explicit interior test t=8565545/8895852, every fifth equation, all
core-load agreements and every strict sixth budget test pass over the
rationals. Existence of a positive sixth completion follows from the preceding
one-step theorem; this script does not write a second large sixth table.

This re-expresses the earlier finite allocation repair in intrinsic square
coordinates. It is not a new independent physical solution, a measure of how
rare viable states are, or evidence for critical/continuum behavior.

## 6. Where this leaves preservation

There is now a direct way to test whether a latest-layer allocation preserves
one more step of viability, without treating component-root scale expressions
as complicated rational constraints. Core loads are linear; outside budgets
have degree at most two, and are linear in the existing sixth graph.

The all-depth question remains genuinely different. We need a nonempty family
whose every chosen lift can itself be lifted within that family, or a suitable
constructive selection that guarantees this recursively. The current report
does not provide either. Its finite convex family is preserved under mixing
with fixed older data, not under extending the archive.

The next research target should be an explicit recursive relation for these
loads and residuals that supplies such closure, or a structural obstruction to
it. The equations above are a smaller description in which to ask that
question. A seventh enumeration or another isolated positive allocation would
not by itself answer it. No extra conservation law, observer rule, clock,
global state, or geometric interpretation is introduced.

## Reproduction and assumption audit

From the project root, run:

```text
python working/support_frontier_load_transfer_gate.py
```

The script writes only its own JSON certificate, records hashes, preserves
the source witness, and builds no grade beyond six. Native menu semantics,
full-archive canonicalization, and maximal-deletion closure are inherited
from the existing builders and the preceding structural proofs.

| Premortem check | Status for final claims | Finding |
|---|---|---|
| 1. Analytical test first | CLEAN | Parent cancellation and the maximal-deletion bound precede the finite interpretation. |
| 2. Observable defined | CLEAN | Loads are defined from full marked alternative contexts; no observer access or geometry is inferred. |
| 3. Assumptions | CLEAN after rejected control | Fixed older data are explicit; fixed loads were tested, failed, and were not used for the segment result. |
| 4. Algorithm artifact | CLEAN | Residuals agree with the original ratio-graph computation over exact rationals. |
| 5. Scale | CLEAN | The exact threshold concerns one chosen segment only, with no typicality or scaling claim. |
| 6. Alternative explanation | CLEAN | The numerical repair is identified as the saved repair in new coordinates, not a new physical mechanism. |
| 7. Falsifier | CLEAN | Unequal legal deletion rates, more than two outside shared components, or mismatched residuals would reject the respective claim. |

The premortem prevented the failed fixed-load shortcut from becoming an
assumption. All final scoped checks are clean. The documentation separates
the all-size algebraic bound, finite linear region, and still-open recursive
existence problem.

## Follow-up: a local normalization recurrence

[The quadratic cube recurrence](frontier_quadratic_cube_recurrence.md) derives
an explicit local evolution of the transferred load. Spectator-rescaled
action rates on an independent-birth cube have availability depending on at
most two cube bits, so their total is exactly quadratic. This yields
chi_next=1/(3-3 chi_1+chi_0 chi_1). It predicts the known core rows exactly
and expresses the old incompatible pair as unequal earlier recurrence inputs.
Agreement across all cubes and positive narrow-row budgets remain required;
the local recurrence is not an infinite-process construction.
