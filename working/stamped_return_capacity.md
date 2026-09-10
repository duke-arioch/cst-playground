# Stamped returns: a sharp capacity bound, not yet a growth law

## Result

The old fixed-endpoint obstruction does **not** extend directly to the
unbounded merge-depth stamp. The reason is stronger than nonrepetition on
a chosen family of trees:

> In any allowed history ending with one carrier stamped j, every earlier
> live front contains at most 2^j carriers. This bound is attainable.

There is also a conditional dynamical consequence. If a strictly positive,
all-depth continuation law of the currently tested form exists, then at a
one-carrier interface stamped j its next transport probability obeys
`p(T) <= 2^(-j)`. Since the only other enabled operation there is S,
`p(S) >= 1 - 2^(-j)`.

This is a necessary inequality, not a probability assignment or an existence
theorem. It neither selects a law nor proves that the remaining full
ownership-sensitive equations are inconsistent. No stamp, growth rule,
capacity cap or cosmological interpretation is adopted.

The [certificate](support_stamped_return_capacity_gate.json) passes 17
diagnostics. The general claims are proved below; finite checks verify
ingredients and counterexamples, not an infinite theorem by enumeration.

## Fixed candidate and scope

Continue the [stamped occurrence audit](stamped_occurrence_audit.md) without
changing the candidate operations:

```text
T and K: preserve all consumed stamps
S:       k -> (k,k)
F:       (a,b) -> 1+max(a,b)
```

The source has one carrier with stamp zero. Stamps are nonnegative integers.
The native uncapped owner-sensitive menu is unchanged. The first result
depends only on these updates and the enabled witness histories.

For the second result, additionally assume finite, strictly positive
continuation values H_n(x) at all reachable grades, with x the anonymous
active ownership pattern **including all live stamps**, and

```text
H_n(x) = sum_a w(a) H_(n+1)(a x),
p_n(a | x) = w(a) H_(n+1)(a x) / H_n(x).
```

Primitive operation-type weights are fixed and positive; denote transport,
split and fusion weights by tau, sigma and phi_F. No stationary/separable
form for H is imposed. Full archived history, carrier genealogy, density
matrices and birth ages are not arguments of this H. The birth grade n is
not physical time. These assumptions are the scope of the result, not CST
axioms derived here.

## 1. A monotone for every interleaving

Define the diagnostic quantity

```text
C(x) = sum over live carriers i of 2^(stamp_i).
```

Its change on each operation is exact:

| Operation | Change in C |
|---|---:|
| T, Kc, Ki | 0 |
| S at stamp k | 2^k |
| F at stamps a,b | 2^max(a,b) - 2^min(a,b) |

Every change is nonnegative. Since each live carrier contributes at least
one, the live count N at any earlier stage s satisfies

```text
N_s <= C(x_s) <= C(x_final).
```

For a single final stamp j, `C(x_final)=2^j`. This proves the upper bound
for arbitrary interleavings of split, transport, retention and fusion, not
only histories that finish all splits before beginning fusions.

This is **not a new conservation law**: S always increases C, and unequal
fusion increases it too. It is not energy, spatial volume, entropy or an
actual count of all past events. A three-leaf unequal merge ends at stamp
two, with C=4 despite peak live count three. It does not reconstruct the
history or provide an archive query.

Within the exponential family `sum b^k` with positive b, equal-input fusion
requires b>=2 for nondecrease; b=2 suffices also for unequal inputs. Thus the
base two comes from this chosen binary max-plus fusion rule, not the size of
the charge group, a number of event types or a spacetime dimension.

## 2. The capacity is sharp

For any j>=0, set N=2^j. Starting from the stamp-zero source:

1. Split N-1 times, leaving N zero-stamp carriers.
2. Transport each once to produce N incomparable occupied owners.
3. Optionally perform m transports on arbitrary carriers.
4. Fuse equal-depth pairs in a balanced binary tree.

The last stage ends at one stamp j. It preserves C=N throughout fusion,
and the peak live count is exactly N. Each dwell step has N choices,
all preserving the stamped active antichain. The prescribed non-dwell
excursion has length `ell_j=3N-2` and positive weight
`W_j=sigma^(N-1) tau^N phi_F^(N-1)`.

For j=0 the witness is simply one transport. Different dwell histories
have different full archives; they have the same endpoint only under the
stated active-stamp continuation description. Nothing is physically reset.

In particular, no alternate interleaving can restore the old proof's
unbounded live-front multiplicity at a **fixed** j: the upper bound applies
to all such histories. Stamps do not have to record all past events to
block that particular recurrence argument.

## 3. What survives of the old obstruction

The maximal occupied owner holds one or two carriers. T on the first case
or Kc on the second preserves the entire active ownership pattern and stamps.
The old algebraic decomposition therefore still holds:

```text
L = delta I + B,    delta=min(tau,kappa_c)>0,    B>=0.
```

The cut-consistent auxiliary-word variance argument in the
[earlier proof](grade_active_continuation_obstruction.md) still gives
`H_(n+1)(x)^2 <= H_n(x) H_(n+2)(x)`. It uses arbitrary extensions with
the same earlier marginals; finite exchangeability alone is insufficient.

Let o_j denote a one-carrier active state stamped j. Fix any reachable
grade n for it and write

```text
R_j(n) = H_n(o_j) / H_(n+1)(o_j).
```

The ratio is finite and positive. Log-convexity makes subsequent ratios
nonincreasing, so

```text
H_k(o_j) >= H_n(o_j) R_j(n)^(-(k-n)),    k>=n.
```

Use the sharp excursion with N=2^j and m arbitrary dwell transports. Its
contribution to the source continuation gives, for sufficiently large m,

```text
H_0(o_0) >= W_j (N tau)^m H_(ell_j+m)(o_j)
         >= W_j H_n(o_j) R_j(n)^(n-ell_j) (N tau/R_j(n))^m.
```

All factors outside the last power are fixed, finite and strictly positive.
If `R_j(n) < N tau`, increasing m contradicts finite H_0. Hence necessarily

```text
R_j(n) >= 2^j tau
```

at every reachable grade n for o_j. No uniform upper bound on these ratios
across j follows from positivity and log-convexity. That is the missing step
in trying to reuse the old finite-tag contradiction: endpoints can now have
different ratios growing with their finite, but unbounded, capacities.

This necessary bound is not claimed optimal; retention and other families
of histories could strengthen it. It already rules out a uniformly bounded
family of endpoint ratios, or one growing asymptotically slower than 2^j.

## 4. A conditional prediction for event choice

At o_j, transport is a self-pattern move. Its probability must be
`p_n(T | o_j)=tau/R_j(n)`, so the preceding bound gives:

| Return stamp j | Maximum p(T) | Minimum p(S) |
|---:|---:|---:|
| 0 | 1 | 0 |
| 1 | 1/2 | 1/2 |
| 2 | 1/4 | 3/4 |
| 3 | 1/8 | 7/8 |
| 4 | 1/16 | 15/16 |
| 5 | 1/32 | 31/32 |

The stamp-zero bound is only trivial; strict positivity still requires both
T and S there. The table contains bounds, not measured or selected values.
The cancellation of tau does not make them universal physics: it occurs
inside the fixed-weight scalar continuation assumptions.

Thus, **if this kind of law exists**, deeper one-carrier returns necessarily
favor splitting more strongly. The source is the multiplicity of available
histories, not an independently postulated preference to branch. No statement
about a continuum dimension, total expansion rate, observer production or
physical time follows. No infinite law has yet passed spectator consistency.

## 5. Necessary is not sufficient: explicit rejection control

At unit primitive weights, try the deliberately simple sequence
`H_n(x)=C(x)^(-n)`. At every one-carrier endpoint it saturates the necessary
ratio bound; at every x it is log-convex, with equality. Nevertheless, at
the source the recursion is

```text
left:  H_0(o_0) = 1
right: H_1(T o_0) + H_1(S o_0) = 1 + 1/2 = 3/2.
```

It fails. We have not obtained a law by finding a monotone or an exponential
scale. The earlier failure of stamp-multiset-only H also remains in force.

## Verification and scope ledger

The script checks 2,886 edges across all ordered histories through five
births, with counts `1,2,7,34,249,2594`. It exercises all five operation
types, checks the stepwise C identities and prior-front bound, and verifies
the stamped self-pattern birth. A separate full-input window checks all
49 fusion pairs a,b=0,...,6; these assigned input values are not claimed to
have been reached in the five-birth census.

Balanced constructions saturate the bound at N=1,2,4,8,16,32. Seven-birth
dwell padding changes the grade but not the endpoint stamp or peak count.
Reachable comb merges with 3 through 8 leaves check strict increases of C
under unequal fusion. Exact rational controls show dwell amplification for
a hypothetical R_3=5<8 with two positive prefactors. These are rejected
hypotheses, not values estimated from an existing H.

| Claim | Status | What would break it |
|---|---|---|
| Every earlier front is bounded by final C | Analytic for the declared stamp updates | An allowed step with decreasing C, negative stamps, or an unaccounted live carrier |
| Maximum return front at stamp j is exactly 2^j | Analytic plus actual-menu witnesses | Disabled sharp excursion or a counterexample to the monotone |
| R_j(n)>=2^j tau and p(T)<=2^-j | Necessary under the stated all-depth scalar assumptions | Failure of the stamped self-birth/log-convexity argument, or of fixed-weight dwell counting |
| A positive all-depth H exists | Open | Requires construction and verification, not merely satisfying the bounds |
| Spectator-compatible dynamics exists | Open | Requires an actual law and a separate locality check |
| A new conservation law or geometry has been derived | Not claimed | C is explicitly nonconserved and no geometric observable was evaluated |

## Premortem and next decision

| Check, in order | Status | Note |
|---|---|---|
| 1. Analytic first | CLEAN | The stepwise monotone and sharp excursion determine the bound before numerical interpretation. |
| 2. Observable | CLEAN | Live counts and conditional next-operation probabilities are defined on the stated interfaces. |
| 3. Assumptions | CLEAN for the scoped claim | The stamp rule and probability ansatz remain supplied choices; none is promoted. |
| 4. Algorithm artifact | CLEAN | The all-history inequality is order-independent; grade is not identified with physical time. |
| 5. Scale | CLEAN | The all-j argument is explicit; finite witnesses only verify its implementation. |
| 6. Alternative explanation | CLEAN | Binary max fusion explains the exponential scale; no emergent spacetime interpretation is needed. |
| 7. Falsifier | CLEAN | Decreasing C or a failed dwell/log-convexity step invalidates the corresponding theorem; a ratio-only trial is actively rejected. |

All seven are clean for these conditional claims. This is a positive answer
about the **specific recurrence mechanism**: the unbounded stamp really
removes its fixed-endpoint, arbitrarily-wide return premise. It is not a
positive answer about complete dynamics.

The next useful diagnostic is a coupled-support calculation, not another
terminal fit: use C to organize finite active-state blocks, retain owner
relations, and test nonnegative eigenprofiles of the fixed-weight operator,
including whether fusion successors receive positive support. A finite
boundary at C<=M must be explicitly recorded as a diagnostic truncation,
not a physical cap. Such calculations could expose a stronger obstruction
or ingredients for grade-dependent mixtures; neither conclusion follows
from one finite cutoff. They should not silently reinstate the stationary
strict-positivity ansatz already rejected on the unrestricted interface.

## Reproduction

Run `python working/support_stamped_return_capacity_gate.py`.
[Script](support_stamped_return_capacity_gate.py),
[certificate](support_stamped_return_capacity_gate.json).
The script hashes its inherited sources and checks stored upstream
certificates. It does not independently rerun the charged quantum matrices
or formally verify the infinite log-convexity theorem.

## Follow-up: coupled finite support

[Coupled spectral audit](stamped_coupled_spectral_audit.md) retains full active
owner relations at diagnostic boundaries C<=1,...,6. The unit-weight dominant
profile supports exactly the zero-stamp sector and gives zero probability to
all 1,716 retained fusion actions encountered from positive states at M=6.
Source splitting rises to about 0.938. This rejects the stationary cutoff
regularization as a strictly positive law; it is explained by its killed
upper boundary and does not settle unrestricted grade-dependent continuation.
