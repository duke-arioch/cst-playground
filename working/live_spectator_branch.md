# A live spectator split compatible with matched reconvergence

## Verdict

The current matched family can be extended to support a second spectator
split, with **both children active**, while retaining Kc, pure core forks,
early cross-contact, later reconvergence and the original Ki/F matching
contract from unchanged BASE. The new side child can transport and split
into an arbitrarily wide and deep unary forest. Every born side leaf is
eventually used with probability one.

This is one additional split of the interacting lineage, not arbitrary
interacting branching. The side forest cannot fuse or synchronize back into
the primary pair. A further split of the primary lineage before the core
join still has zero probability. Strict full native support remains open.

Unary forests were already available in the
[earlier forest family](branching_forest_fork_extension.md), which did not
support spectator binary reconvergence. The gain here is their coexistence
with the newer matched Kc/cross mechanism, not a rediscovery of unary growth.
No physical law, conserved decoration charge, parameter selection, CP lift,
geometry or QG result is adopted.

## 1. The interface test

Start with the [asymmetric matched law](asymmetric_boundary_matching.md),
at gamma=1/4, its delayed-split raw weight one, tau=2/3, and arbitrary r>0.
Its common normalization eigenvalue is Lambda=19/4. Write h_p for its
potentials in phases D,K,F,X,Y. The relation states C,I,L,R respectively
mean co-owned spectators, incomparable spectators, L upper and R upper.

Let a new native S_L send its S0 child along the existing interacting L
lineage, and give its S1 child a positive auxiliary budget delta. Subsequent
side activity contributes delta times the identity to the raw operator on
the primary potential. It does not change the primary L/R relation.

The required graft interface is

```text
U_L h'_p = U_L h_p,
U_L f = (f_L, f_I, f_L, f_I).
```

Here h'_p is the potential after the graft. Thus h'_p must agree with h_p
at I and L, not at every relation. We solve the post-graft harmonic equations
jointly, including the delta contribution, instead of adding an independent
side channel to unchanged normalized rows.

Choose a supplied raw graft weight 0<sigma<1. Before the graft, in phases
D,K,F,X with the initial spectator pair present, replace

```text
old T_L raw weight w
```

by two distinct physical exits:

```text
ordinary T_L: w-sigma,
new S_L:     sigma.
```

The equality of pullbacks preserves their aggregate continuation contribution.
It does not preserve the old T_L probability individually, and does not
identify T and S as physical events. This is exactly the distinction made
in the [composition theorem](native_boundary_composition_theorem.md).

No optional graft is added in phase Y: Y already uses the physical S_L for
its delayed F-side split. Excluding that overlap avoids assigning hidden
alternative roles to the same native action. A graft can occur later in X,
or earlier in D,K,F. It occurs at most once on the primary lineage in this
component. Full marked history determines which phase and port roles apply.

## 2. Solving the new positive boundary weights

Use v=h_K=h_F and d=h_D/(1+r) from the old law. Their U entries concern
the unsplit C state; after the new graft that state is unreachable. Define

```text
ell = Lambda-delta,
t = 1-delta,
v'_R = (t v_I + 1)/(ell-2),
d'_R = (t d_I + v'_R)/(ell-1),
J = t v_L + v'_R + 1/2,
a = [t d_L + d'_R - (d_C/v_C)J]/(d_C-v_C).
```

Set

```text
v' = (a v_C, v_I, v_L, v'_R),
d' = (a d_C, d_I, d_L, d'_R),
h'_K = h'_F = v',        h'_D = (1+r)d',
kappa'_Ki = (3/2)/a,
kappa'_Kc = ell-1-J/(a v_C).
```

These are the post-graft spectator synchronization weights shared by phases
D,K,F. Their left transport weight becomes 1-delta and the right transport
weight stays one. Core raw weights are unchanged: r and one for the protected
entries, gamma and 1-gamma for Ki-side transports, one for the F-side core
transport, and one for the actual cross.

For X use

```text
h'_X = (2/3, 1, 1/2, (2-delta)/(3-delta)).
```

Its raw left transport weight is 2-delta, right transport is one, retained-B
transport is 1-gamma, and synchronization weights are

```text
kappa'_Ki,X = 3/2,
kappa'_Kc,X = 4-delta - [(2-delta)/2+h'_X(R)]/(2/3).
```

For Y use z=3-gamma-delta and

```text
h'_Y = (2/3, 1, 1/2, z/(4-gamma-delta)),
kappa'_Ki,Y = 3/2,
kappa'_Kc,Y = ell - [z/2+h'_Y(R)]/(2/3).
```

Y's old delayed-split weight stays one, and its left transport decreases by
delta. Its real S event still creates the B used in X, separately from the
new side forest. The cross and the delayed split still have the common
I/L pullback (1/2,1,1/2,1).

These formulas are obtained from the R, I and C harmonic equations, not
from a terminal-depth fit. The admissible family consists of 0<delta<1 for
which the displayed potentials and synchronization weights are strictly
positive. All denominators and positivity conditions are explicit. A full
classification of that interval is not claimed.

At delta=1/4 they give

```text
a = 7463/7315,
kappa'_Kc = 672/439,        kappa'_Ki = 21945/14926,
kappa'_Kc,X = 261/176,      kappa'_Ki,X = 3/2,
kappa'_Kc,Y = 87/56,        kappa'_Ki,Y = 3/2.
```

All potentials and weights are positive. Positivity is strict, and the
formulas are continuous here, so this is not an isolated fine-tuned point.
The separate exact delta=1/3 control also passes. Sigma and the forest
transport/split fraction can vary in (0,1), and r remains arbitrary positive.
These are supplied supporting-law choices, not predicted physical constants.

## 3. An active forest, not a frozen output

The new side root has budget delta. A side leaf of budget m has raw weights

```text
T_leaf: theta m,
S_leaf: (1-theta)m,       0<theta<1.
```

Transport preserves m. Splitting gives each child m/2. Thus every live budget
is positive and their sum is always delta, at every finite history. This
reuses the earlier unary-forest budget mechanism; the new work is the matched
interface into the reconverging primary process.

The budgets are auxiliary probability data recoverable from the marked
ancestry, not the programme's physical decoration charges or an incidence
conservation law. No extra scheduler record is appended. This construction
does not establish that local events can access all the bookkeeping used to
specify the supporting law.

Each side operation leaves the primary potential unchanged. Its total
probability of using a particular still-live leaf is therefore exactly

```text
P(leaf used next | full history) = m/Lambda.
```

Until that leaf is used, its mass does not change. The probability of avoiding
it for n further births is (1-m/Lambda)^n, which tends to zero. Conditional
on any leaf's birth, it is used almost surely. There are only countably many
born leaves, so almost surely none remains unused forever. There is no
uniform waiting-time bound over all generations: increasingly small budgets
can give increasingly long waits. Birth counts here are mathematical growth
steps, not an inferred physical clock or proper time.

The primary child also has a positive transport probability bounded below
over its finite set of phase/relation cases until it is used; side growth
does not change that bound. Both children are genuinely active. The side
forest has no bound on unary depth or width, but no supported binary joins.

## 4. Why matching and centrality survive

The side forest has unbounded full bookkeeping, but its raw action on the
chosen primary potential is exactly delta I. This finite interface identity
is proved by conservation of the auxiliary budget; it is not assumed from
a general finite-state description of arbitrary forests.

All twenty post-graft phase/relation harmonic rows are verified independently
from the native census. In D and K/F they read

```text
Lambda h'_D = (M'+delta I)h'_D + (r+1)v',
Lambda v'   = (M'+(delta+1)I)v' + (1/2,1,1/2,1).
```

The X and Y equations include their displayed pair operators, delta I, and
respectively the retained-B transport or the delayed-split exit. Before the
graft, the original potentials still solve the rows because the new split
and reduced transport have the old combined contribution. In phase Y the
old nongrafted law is unchanged.

Use the same joint rule P(a|X)=w(X,a)h(Xa)/(Lambda h(X)). Every row is
normalized and positive on its support. At both nongrafted and grafted
protected contexts, h_K=h_F or h'_K=h'_F, with unchanged raw entry ratio r.
Therefore H(X_Ki)=r H(X_F) for every supported context. Unsupported protected
contexts have zero on both sides. The original input versions and original
prepared boundary stay fixed.

For native mixed squares, the graft consumes L. Its disjoint R transport
and core operations keep their raw weights across it. Changed pair
synchronizations share L with the graft. Afterward, operations on different
forest leaves preserve each other's budgets, and all forest operations
preserve the primary data and weights. Primary operations preserve the
forest. The earlier primary raw-square argument continues with the changed
constant weights. The forest ancestry and primary phase/port maps are
recoverable from the full marked endpoint. These cases also keep zero
support closed under disjoint swaps.

The harmonic factors telescope, giving an all-depth central normalized law.
Every finite state has finitely many live actions despite the unbounded
forest. Consistent infinite cylinders follow directly from the normalized
rows; no infinite-nesting theorem or horizon extrapolation is used.

## 5. Exact tests and countercontrols

Run `python working/support_live_spectator_branch.py`.
[Script](support_live_spectator_branch.py) and
[certificate with hashes](support_live_spectator_branch.json).

Thirteen checks pass. The tests include 40 independent interface rows across
two controls, 656 native prefix rows, 44,434 disjoint squares including 37,881
zero-mass squares, and 134 protected ratio contexts, 65 already grafted.
The main census runs through four preceding births, the second through three;
the proofs above establish arbitrary depth and forest size.

| Positive fixture | Births | Equal-weight full presentations |
|---|---:|---:|
| Both new children used, then pure core fork | 7 | 140 |
| Kc, graft, both children used, cross and reconvergence | 11 | 1,047 |
| Grafted F branch with delayed split and reconvergence | 10 | 319 |
| Side forest splits and both its children act | 8 | 384 |

All 1,890 presentations replay as the same respective full marked endpoint
with equal positive probability. Exact masses are retained in the certificate.

At the main control delta=1/4, a new side root has use probability 1/19 per
birth until its first use. Simply adding that live channel to the unchanged
old normalized law would instead produce row total 20/19. The joint changes
above are necessary for this construction. Zero budget would give an idle
output; it is excluded by the liveness hypothesis, not counted as a success.

The old T_L probability is split between two **different** event outcomes.
At the control their probabilities are 2593167/22516615 for T_L and
864389/22516615 for S_L, summing to the old 3457556/22516615. This verifies
aggregate interface preservation, not equality of individual event laws.

Two explicit legal zeros remain: after S_C,S_L, another S on the primary
S0 child in phase D; and an A/side-leaf cross after the original Ki. The
first is another primary graft, the second would couple the side forest
back into the interacting process. Neither is supported here.

## 6. Premortem and programme consequence

| Check | Status | Reason |
|---|---|---|
| Analytical test first | CLEAN | Pullback and harmonic equations solved before native census |
| Observable defined | CLEAN | Native graft, distinct child actions and original protected histories |
| Smuggled assumptions | CLEAN for supporting-law existence | Graft budget, unary side restriction and adjusted raw weights are explicit choices |
| Physical versus artifact | CLEAN for scalar claim | Full marked covariance; auxiliary budgets are not physical charges or clock readings |
| Effect size | CLEAN | Strict positive activity and almost-sure leaf use, without a uniform lifetime claim |
| Simplest explanation | CLEAN | Active unary forest coupled through a certified interface, not interacting matter emergence |
| Falsifiability | CLEAN | A failed row, mixed square, protected ratio or leaf-budget identity refutes the corresponding result |

All seven checks are clean for the scoped claim. The premortem required
actual child activity and retained the uncoupled-side limitation. The
documentation skill keeps that distinction beside the positive result.

The composition method now admits a genuinely new native branching
interface while retaining the matched reconvergence mechanism. Further
unary side depth is already covered; another depth scan is unnecessary.
The next distinct challenge is allowing a side branch to rejoin the primary
process. That would invalidate the simple delta I interface and needs a
new certified interaction map. This round neither settles that problem nor
selects fundamental event dynamics.

Follow-up: [the side-rejoin gate](side_rejoin_transfer_gate.md) constructs a
positive local fusion continuation from a fixed prepared post-cross cut,
but rejects transport-budget conversion as an unchanged-interface replacement.
Its four matching equations require fusion raw weight -25/44. This excludes
all positive rates in that fixed-kernel family, not arbitrary rejoining.
The side carrier in that test is transport-only; the unbounded unary forest
above has not acquired a certified interacting continuation.
