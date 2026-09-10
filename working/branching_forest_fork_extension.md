# Fork matching with arbitrary unary spectator forests

## Outcome

There is a normalized, projective, central family with the restricted Ki/F
ratio that supports **arbitrary finite unary spectator forests** around the
two previously constructed fork cores. The spectator can repeatedly split,
both children can continue growing, and growth can continue on multiple
branches after a cross contact. There is no bound on forest depth or width.

This is not a larger terminal-cut fit. The forward probabilities satisfy
normalization and disjoint-order covariance analytically at every finite
state. No final common cap or frozen spectator tail is required.

The previous missing cylinder `S_C, Ki(A,B), T_A, T_B` is now positive.
However, spectator-only binary operations are still absent. In particular,
`S_C, Kc(S0(C),S1(C)), Ki(A,B), T_A, T_B` remains a native legal zero.
**The general arbitrary-fork-cylinder extension theorem is not proved.**

The extension is general in spectator branching, not in the choice of core
interaction template. Eleven exact controls pass. No new physical growth
law, charge conservation postulate, CP lift, geometry or QG claim is adopted.

## 1. Fixed contract

Retain the prepared boundary and protected original A,B input versions from
[the paired contact sectors](pair_contact_sector_extension.md). The original
C owner is unrelated to the A,B owners. Use the full operation-marked archive,
with the prepared boundary fixed pointwise. All native T/S/Kc/Ki/F actions
remain legal; a partial central measure may assign some of them zero mass.

For fixed supplied r>0, C_r is the convex class of normalized nonnegative
central measures obeying

```text
H(X_Ki) = r H(X_F)
```

at every context retaining the original A,B versions. H is the probability
of one specific presentation of the full marked endpoint, with unit primitive
weights. This is not universal spectator-odds invariance, nor matching across
every subsequently created pair class.

The [geometric fork mixture](geometric_fork_boundary_mixture.md) used one
outside transport lineage. Its finite core templates are retained here, but
the outside process and the post-core continuation are changed.

## 2. Probability budgets on a growing forest

Assign the initial outside carrier C a budget m_C=1. Choose any
0<p,beta,alpha<1 and write q=1-p. A live forest carrier t of budget m_t has
the following spectator-action probabilities:

```text
T_t: q beta m_t
S_t: q (1-beta) m_t.
```

Transport preserves its budget. A split distributes it to the two native
output names:

```text
m_S0(t) = alpha m_t,
m_S1(t) = (1-alpha) m_t.
```

All budgets remain strictly positive and their sum remains one. Hence the
total spectator probability is always q, independent of the number of
carriers. A birth on one carrier leaves every disjoint carrier's budget
and probabilities unchanged.

These numbers are **auxiliary probability weights**, not the programme's
physical decoration charges or incidence conservation law. They are supplied
boundary-law data reconstructed from the operation-marked ancestry. No
additional register or scheduler outcome is appended to the physical state.
This proof does not establish that a local event can access those data.

Both children can subsequently transport or split; neither is forced dormant.
Any finite sequence of these unary operations has positive weight. Every
finite state still has finitely many actions, even though the supported
forest width is unbounded over the family.

## 3. Coupling the forest to the fork cores

Reserve total probability p for core progress. As before, among currently
ready core events choose proportionally to their remaining internal
linear-extension counts. Each core has two internal presentation orders.

### Early-cross core

In its Ki sector:

```text
a = Ki(A,B)
u = F(A,t), selecting any current forest carrier t with probability m_t
v = T_B
d = F(flag,B)

a < u,v < d; u and v are incomparable.
```

At u, the fused output inherits t's entire budget and becomes the distinguished
forest lineage, denoted flag. If that lineage splits, its S0 child carries
the flag and its S1 child remains an ordinary, active forest carrier. All
forest carriers, including the flagged one, continue their unary process.
The final d uses the current flag and the B version produced by v; its output
again inherits the flagged budget and flag.

The F-sector partner begins with F(A,B), then S(F(A,B)); replace core A,B by
its two split children. Those core children are not forest-budget carriers
until the designated cross contact. Thus the inserted split remains a genuine
first contact of the F output, not an outside event.

### Late-cross core

Use Ki(A,B), independent T_A and T_B, F(A,B), then fuse that core output
with any current forest carrier t chosen with probability m_t. Its output
inherits t's budget and the flag. The F-sector partner again inserts S after
the initial F and substitutes the two children into the same core future.

### Continuation without a terminal cap

After all finite core events, the p share performs T on the current flag
forever. The q share continues the full forest process. Other forest branches
need not lie below the last core event and are not frozen.

A flagged T can now arise from either share. It is one physical action,
with probability

```text
p + q beta m_flag.
```

The contributions are added, not given distinguishable hidden record labels.
They lead to the same next archive and the same reconstructed bookkeeping.
A flagged S still has probability q(1-beta)m_flag and transfers the flag
to S0. This handles an otherwise misleading duplication of mechanisms.

## 4. All-depth proof

### Native legality

Before the first cross, every forest owner descends only from C, so it is
incomparable with the chosen core input owner. The initial cross is always
native, regardless of forest shape. In the early core, the B output of v
has no descendants in the forest. It is incomparable with the flagged
lineage until d, even if that lineage has repeatedly split or transported.
All other core joins have the same native legality as in the previous core.

Forest T and S are always enabled. No spectator-only binary action is used,
so changing co-ownership or comparability within the forest does not threaten
the declared support. That last restriction is important, not incidental.

### Normalization and projectivity

The forest probabilities sum to q. Before core completion the ready-event
linear-extension identity makes the core probabilities sum to p; choosing
the cross target preserves that sum since sum_t m_t=1. After completion the
core contribution is the single flagged transport of weight p. Thus every
finite row is nonnegative, finite and normalized.

Multiplying these conditional rows defines compatible probability measures
on finite histories, hence a normalized infinite path measure. There is no
limiting terminal boundary, survival-mass omission or depth-dependent fit.
All declared moves have strictly positive probability. Finitely many core
events complete almost surely: until completion each next birth advances
the core with conditional probability p. This is a statement about this
constructed process, not a physical time law.

### Centrality on full marked endpoints

All adjacent disjoint swaps preserve both the endpoint and its reconstructed
budget/flag/core data. The probability squares fall into three cases:

1. Two forest births on different carriers preserve each other's budgets;
   their scalar factors commute.
2. A forest birth and a disjoint core birth preserve each other's factors.
   In particular, splitting another forest carrier leaves the selected cross
   carrier's m_t unchanged, and the total forest budget stays one. Cross
   actions sharing that carrier are not disjoint and require no such swap.
3. The two independent internal core births have the same telescoping
   linear-extension factor in either order. When one is the early cross,
   its chosen target mass is unchanged by the B transport.

After core completion, the added flagged-T probability also stays unchanged
under any disjoint forest birth. Legal zero-weight actions remain zero across
a supported disjoint swap: to become a supported core action, a new input
version or a shared input must be involved. Spectator-only binary actions
never become supported.

Consequently the support is closed under adjacent disjoint swaps and their
probability products agree. Linear extensions of a fixed operation-marked
endpoint are connected by these swaps. The budget and flag are reconstructible
from that endpoint: core cross events have no competing spectator binary
interpretation; core-only carriers are distinct until the cross; subsequent
flag descent uses the named S0 output. The post-completion duplicate T has
already been merged. Thus H is well-defined on the full marked endpoint,
not on an extra unobserved scheduler label. This proves centrality.

### Protected-pair matching

Let pi be any unary forest prefix before the original A,B join, of length n.
Let W(pi) be its history probability in the forest process with total weight
one rather than q. The separately normalized Ki and F sector measures obey

```text
nu_K(pi) = nu_F(pi) = q^n W(pi),
nu_K(pi,Ki) = nu_F(pi,F) = p q^n W(pi).
```

At every other protected context, both designated-join probabilities vanish.
Mixing the sectors as mu_r=(r nu_K+nu_F)/(1+r) therefore gives a member of C_r
at every depth. This holds for both core templates and for every allowed
p,beta,alpha,r, not just the rational test values.

Before first contact with the designated join, all forest actions are still
outside actions. The aggregate contact probability is p in both sectors.
The first-contact lag consequently retains the geometric law with mean 1/p
after every supported protected outside prefix. It is an auxiliary scalar
law, not quantum no-steering or a proper-time measurement.

## 5. Support gain and decisive limitations

Every unary forest prefix pi can precede the core. In the late Ki sector,
pi followed by Ki(A,B),T_A,T_B has positive mass; in the early Ki sector,
pi followed by Ki(A,B),F(A,t),T_B has positive mass for every current forest
carrier t. Independent first-contact reverse orders are also positive.
Arbitrary further finite forest activity is allowed around these core
events and after completion, using the current flagged lineage when needed.

For p=2/5, beta=3/5 and alpha=1/3, the previously missing cylinder has
Ki-sector mass

```text
P(S_C,Ki(A,B),T_A,T_B) = q(1-beta) p^3/2 = 24/3125.
```

Its mass in mu_r is this value times r/(1+r). Parameter choices are controls,
not fitted or selected values.

The legal cylinder

```text
S_C, Kc(S0(C),S1(C)), Ki(A,B), T_A, T_B
```

still has zero mass. It is also absent from the earlier one-stream fork
families and from the nonfork-support measure mu0. Their positive mixtures
therefore do not yet supply full native support. We have neither proved
that reconvergence is impossible nor allowed ourselves to ban it physically.
Other core interaction templates also remain outside the theorem.

### A countercontrol against uniform current-port choice

After S_C, suppose instead that the q share chooses uniformly among the two
current forest carriers, keeping the same T/S proportions. Consider T on
S0(C) and S on S1(C), which are disjoint. At the displayed parameters:

```text
P(T then S) = 27/1250,
P(S then T) = 9/625.
```

The second denominator changes when the split increases the carrier count.
This normalized shortcut fails centrality. Inherited positive budgets avoid
that denominator change. This is why the present result is a structural
extension, rather than simply enabling more actions in the old row.

## 6. Controls and assumption audit

Run `python working/support_branching_forest_fork.py`.
[Script](support_branching_forest_fork.py),
[certificate and source hashes](support_branching_forest_fork.json).

Eleven checks pass. Two parameter triples, both sectors and both cores give
568 prefix rows and 55,172 native disjoint-square checks through four births,
including 48,116 zero-mass squares. These are presentation-counted tests,
not counts of distinct unlabeled states. All 185 unary forest prefixes
through four births enter 2,220 ratio and 1,480 contact-hazard comparisons.

Four longer fixtures reach nine or ten births, including post-cross splitting
and post-core continuation. All 267 linear extensions replay natively with
equal endpoint history masses and identical recovered bookkeeping. Their
prefixes add 1,620 square checks. The old-zero positive control, new-zero
native replay, and uniform-current-port failure are explicit. The arbitrary
depth and width claims come from the proof, not these census bounds.

Native menu/append routines, marked-endpoint replay helpers and core-poset
definitions are inherited. The new probability rows, dynamic cross-target
selection, budget inheritance and merged post-core transport are exercised
here. This is not a re-audit of every earlier programme mechanism.

The premortem kept the auxiliary conservation rule separate from physical
conservation, and required a legal support counterexample before accepting
the scope. The documentation skill records the theorem and that failure
together.

| Check | Status | Finding |
|---|---|---|
| 1. Analytical test first | CLEAN | Budget conservation and disjoint factors give all-depth identities before finite testing |
| 2. Observable well-defined | CLEAN | Actual-version histories and full marked endpoints, not geometry or a hidden scheduler |
| 3. Smuggled assumptions | CLEAN for scoped existence | Budgets, parameters, flag convention and two cores are declared choices, not derived physical laws |
| 4. Physical versus artifact | CLEAN for scoped claim | Swaps preserve weights; indistinguishable flagged transports are summed |
| 5. Effect size | CLEAN | Exact positive cylinder masses; no macroscopic scaling claim |
| 6. Simplest alternative | CLEAN | This is a designed central family; uniform-port normalization is explicitly rejected |
| 7. Falsifiability | CLEAN | A square defect, non-reconstructible flag, illegal core move or unmatched protected context refutes the theorem |

**Strict-full-support adoption gate: FAIL.** The spectator Kc/fork cylinder
is the exact counterexample. None of the selected probability budgets is
adopted as new physics.

## 7. Where the general problem now sits

Arbitrary unary spectator branching is no longer the obstacle. The next
general structural question is whether compatible binary spectator updates
can be included while retaining positive probabilities, normalization and
all overlapping disjoint-order squares, including those around cross contact.
Conserving a sum under a merger alone is not sufficient: the native owner
relations change which other binary operations are available.

Seek a reconvergence extension theorem or an obstruction for a stated class
of positive archive laws, and distinguish either from a failure of this
budget ansatz. Do not replace that task with more tree depths or parameter
scans. The broader arbitrary-fork-cylinder theorem, and therefore strict
full support in C_r via the previous countable-mixture reduction, remains open.

### Follow-up: reconverging spectator templates

[The wire-insertion construction](reconvergence_spectator_extension.md)
supports arbitrary finite spectator templates using T,S,Ki,F, coupled to
the two fork cores at all depths. It is a new boundary-measure construction,
not an unchanged extension of the forward forest kernel. Physical transport
probabilities sum indistinguishable role assignments. Ordinary reconvergence
is supported; Kc's co-owner equality can fail under one-wire cross insertion,
and full native support remains open.
