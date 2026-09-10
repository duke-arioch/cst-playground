# Pair renewal: compatibility, repeated rules and recurrence

## Result and decision

There is a general conditional criterion for the centered two-charge Ki/F
selection sector. It separates three questions that a larger growth run cannot
answer by itself:

1. Can the supported alternatives carry a nonzero, consistently transported
   pair profile?
2. Are profiles on newly created input versions instances of the same supplied
   rule, rather than unrelated choices?
3. Does the resulting process return to active pair choices indefinitely?

For a finite profile-constraint graph, question 1 has an exact classification:
a component admits a nonzero centered profile exactly when it has no forced
zero and every product of comparison ratios around a loop is one. Infinite
components additionally require bounded relative profile scales for a
nonzero positive completion. These statements are conditional on a supplied
scalar central law and the existing local-input, full-domain instrument
contract; they do not construct that scalar law.

For a faithful finite growth interface with uniformly positive branch effects,
question 3 has a separate graph criterion: every reachable closed strongly
connected class must contain an active interaction action. This guarantees
infinitely many active occurrences almost surely. It does not guarantee new
information, a persistent state contrast or a continuum limit.

The current side-rejoin model fails this recurrence criterion exactly. Its
369 interface vertices and 1,829 positive action edges have five closed
classes, each with four vertices, and none contains an active pair choice.
Its 40 active action edges all leave the original undecided sector permanently.
There is no reason to increase its depth or retune its coupling.

[Script](support_pair_renewal_criterion.py) and
[certificate](support_pair_renewal_criterion.json): 18 exact checks pass.
No new growth support, rate, state, operator species or observer rule is adopted.

## 1. Contract and what this criterion classifies

Keep the charge-only regular G=F3^2 carriers, native T/S/Kc/Ki/F operations,
delivered consumed inputs, fixed named outputs, and full marked histories.
All old records remain explicit. Candidate events are exclusive CP branches;
coherent unrecorded alternatives have a different normalization problem.

Take a **given** normalized scalar central law s, including its zero support.
Let H_a be the centered two-input part of a candidate's trace-normalized effect.
The [joint instrument normal form](joint_instrument_normal_form.md) implies

```text
s_Ki(X,p) H_Ki(X,p) + s_F(X,p) H_F(X,p) = 0
```

for each incomparable distinct-owner pair p of actual input versions. The
centered projection subtracts each one-input mean and adds the total mean.
For nine charge values its real diagonal space has dimension (9-1)^2=64,
before optional exchange or relabeling restrictions.

The necessity arguments below apply to these centered components even when
other one-input terms are present. The sufficiency construction takes the
pure centered sector: F_a=I+H_a for the specified pair candidates and identity
profiles elsewhere. It uses fixed compatible native isometries followed by
the positive filters, as in the
[completed side-rejoin CP assembly](side_rejoin_cp_assembly.md). It classifies
existence of such a completion, not every possible backaction or its uniqueness.

Live character charge, unsigned edge-incidence views and auxiliary scalar
weights remain different objects. The criterion does not identify their
carriers or restore independent-Haar fresh preparation to the charged maps.

## 2. The profile-constraint graph

### Begin with actual version contexts, not a guessed front quotient

For each supported candidate (X,p,a), where a is Ki or F, retain its consumed
versions and fixed ordered charge domain. Identify two such candidates only
when a chain of **positive disjoint squares** forces their normalized CP
shapes to agree. These comparisons preserve the consumed versions. They
do not identify arbitrary histories with the same front, newly transported
versions, or a newly created pair.

Unsupported candidates have no normalized shape and are not vertices. A zero
square imposes no equality between two nonzero shapes through a vanishing
factor. Its scalar zero-product condition must still hold. This avoids
silently assuming strict full support in the comparison graph.

After these forced identifications, a graph vertex carries one centered
operator H. Set Z_K=H_Ki and Z_F=-H_F. Each context with both candidates
supported contributes the positive-weight equation

```text
Z_F = R_X Z_K,       R_X=s_Ki(X,p)/s_F(X,p)>0.
```

If only one candidate is supported, its vertex is **pinned to zero**, by
the pair normalization equation. A pin propagates through every attached
nonzero-ratio comparison.

The natural graph initially separates different actual input pairs. Declaring
that fresh pairs use one identical rule adds explicit identification edges
between their charge domains. Those are extra law data, not a consequence of
spectator covariance. Fix their factor ordering or require a symmetric profile;
do not hide a coordinate or resource identification in the word 'same'.

### Finite-component classification

**Proposition.** In a finite connected component of these scalar operator
equations, a nonzero solution exists if and only if there is no zero pin and
every oriented loop has ratio product one (traversing an edge backwards uses
the reciprocal). On a passing component every solution has form

```text
Z_v = lambda_v M,     lambda_v>0,
```

for one arbitrary centered operator M on the identified charge domain.

**Proof.** Choose a root. Multiplying the edge ratios along a path fixes
lambda_v relative to that root. Two paths agree exactly when their closed
comparison loop has product one. A loop with product c!=1 gives M=c M,
forcing M=0; a pinned vertex likewise forces the root and all other vertices
to zero. If neither occurs, path products define all lambda_v and satisfy
every equation. A centered real diagonal M of sufficiently small nonzero
norm then makes every F_K=I+lambda_K M and F_F=I-lambda_F M strictly positive,
because there are finitely many coefficients. QED.

For several components the free operators are independent unless a supplied
rule identifies them. A failed component does not kill unrelated components.
The comparison loops are consistency loops, not directed cycles in a causet.

### Infinite components: finite feasibility is not enough

For an infinite flat, unpinned component, a nonzero centered M necessarily
has both positive and negative eigenvalues. If its positive coefficients
lambda_v are unbounded, some I+lambda_K M or I-lambda_F M eventually loses
positivity. Conversely bounded coefficients permit a sufficiently small
common M and a uniform positive lower bound on all the profiles.

Thus bounded relative scales are necessary and sufficient for a nonzero
positive pure-centered completion of that component, under the fixed-domain
identifications above. They do not select its scale. For example, the abstract
constraints Z_Fn=2 Z_Kn and Z_K(n+1)=Z_Fn are flat and unpinned, but give
lambda_Kn=2^n. Every finite truncation permits a shrinking nonzero amplitude;
the infinite system does not. This is an algebraic warning, not a constructed
native growth process. Tuning at successive depths would miss it.

### From profiles to complete CP maps

For any chosen positive solution use the existing fixed native isometries V_a
and define L_a=sqrt(s_a) V_a sqrt(F_a), with zero map off support. Pair
corrections cancel separately, so the entire row sums to identity. Shapes
remain fixed across positive disjoint comparisons; disjoint V maps and filters
therefore compose in either order with the same scalar central product.
Zero-product squares give zero CP compositions on both sides.

This supplies sufficiency under the stated signature/access contract and
the full comparison graph. It does not generate missing scalar probabilities,
permit arbitrary context-dependent phases, or prove all-state no-signalling
for unspecified observable algebras. Independent gauge admissibility and
native output identifications remain part of the inherited map construction.

## 3. Two sharp consequences

### Having both choices available is not sufficient

The earlier [unmatched scalar continuation](joint_release_resolvent.md) is
a native counterexample, not merely an abstract coefficient graph. Ki and F
on the same original A/B versions are both positive, and their disjoint
squares with the actual S_C event have equal positive path weights. Yet

```text
before S_C: s_Ki/s_F = 208/133,
after S_C:  s_Ki/s_F = 52/27.
```

Both positive squares force the respective Ki and F profiles to stay fixed.
The two distinct ratios then force their centered pair components to zero.
Support alone passes; profile consistency fails. The repaired side-rejoin
law does not have this defect on its original pair.

### Overlap between competing pairs is not the same obstruction

The terms for pairs AB, AC and BC may coexist in one row. Each pair's Ki/F
correction cancels on its own input factors, even though those factors overlap.
No higher-order mixed term appears in the sum of effects.

A native three-incomparable-owner row checks this on all 729 charge inputs:
each unary event has scalar weight 1/12; each Ki has weight 1/9; each F has
weight 1/18. The same profiles I+M/4 and I-M/2 work on all three pairs.
Every effect is positive and their sum is identity. This is a one-row control,
not an all-depth scalar law or an adopted weight assignment.

AB and BC cannot both consume the same B version in succession. They are
alternative events, not a licensed disjoint square. Requiring their maps to
commute would add an unjustified axiom. Subsequent events on the changed
versions still need the same full normalization and genuine disjoint squares.

## 4. What 'the same rule on fresh pairs' additionally requires

For the fixed-profile family

```text
F_Ki=I+epsilon M,      F_F=I-r epsilon M,
```

with nonzero M and epsilon, every context to which this rule is assigned must
have both alternatives supported and scalar ratio r. The assignment must be
constant across every forced positive spectator-comparison class. A decision
to turn it on after a disjoint spectator event cannot evade these equalities.

No principle examined here forces two causally distinct new pairs to share
M, epsilon or r. Imposing that recurrence of the same rule is a legitimate
candidate physical law, but it must be stated and checked globally. Allowing
arbitrary ancestry-dependent coefficients may solve the weaker graph problem
without answering the identical-rule question.

Once several such classes are compatible, overlap of their candidate input
pairs is not an additional row-normalization obstruction in this sector.
Actual successor maps and the support of newly created versions still have
to exist; algebraic profile compatibility is not a resource-delivery theorem.

## 5. Actual recurrence is a different theorem

Call an action active when its assigned centered pair profile is nonzero.
Repeated active occurrences consume successive actual input versions; a cycle
in an interface summary never means a causal cycle in the appended archive.

Assume a faithful finite interface for the supplied law, with a finite set of
positive action types, and a bound on each supported action effect

```text
E_a(X) >= c s_a(X) I,       c>0,
```

uniform over all reachable input states and contexts of its interface type.
The chosen small bounded profiles above can ensure such a bound. In particular
no dark input state can silently delete a structurally supported transition.
The scalar weights of the selected finite action types also have a positive
minimum. These are hypotheses, not automatic facts about arbitrary infinite
archives or semidefinite filters.

**Finite-interface recurrence theorem.** From the specified initial interface,
active actions occur infinitely often with probability one, for every allowed
initial quantum state, if and only if every reachable closed strongly connected
class contains an active action.

**Proof.** If a reachable closed class has no active action, a finite path
enters it with a strictly positive state-independent lower probability. Once
there it cannot produce another active action, so almost-sure infinite activity
fails. Conversely, if all reachable closed classes contain active actions,
every reachable vertex has a path to an active action. Finiteness gives a
common path-length bound L and a positive lower probability delta for a chosen
path, uniformly over the conditional quantum state. Hence the probability of
no active occurrence in n successive L-step blocks is at most (1-delta)^n.
The bound applies again after each occurrence. Countably many probability-one
returns imply infinitely many occurrences. QED.

This proof does not assume the quantum state is Markovian on the structural
front. It uses full-state conditional probability bounds. Event counts index
the proof; they are not proper time, and the theorem does not give a physical
interaction density or dimension.

For an infinite interface, the finite-graph conclusion cannot be used without
a separate recurrence bound. The abstract hazards h_n=2^(-n-2) give infinitely
many possible opportunities but expected total activity sum h_n=1/2, hence
only finitely many occurrences almost surely. All opportunities being legal
is insufficient. This countercontrol is a stochastic skeleton, not a new
native causet model. A valid infinite construction could instead supply a
uniform return bound of the kind proved above, or an appropriate separate
return analysis; none is supplied here.

Repeated nonconstant instruments also need not generate fresh information.
They can encounter the same charge sector repeatedly, or become insensitive
on the actually reached states. Reachable-state response and any phase-to-
geometry mechanism are additional questions, not consequences of graph recurrence.

## 6. Application to the current construction and next target

The latest CP assembly already showed that only the original pair has
complementary support. The new recurrence audit independently follows every
positive action of its exact finite interface:

| Quantity | Result |
|---|---:|
| Reachable interface vertices | 369 |
| Positive native action edges, retaining multiplicity | 1,829 |
| Active Ki/F action edges | 40 |
| Reachable closed classes | 5 |
| Vertices per closed class | 4 |
| Active actions in any closed class | 0 |

All active actions leave phase D, and no supported transition from a later
phase returns to D. The closed classes lie in the continuing X phase: the
archive grows forever there, but this centered pair-selection mechanism has
finished. For the existing filters the lower bound c=1/2 is available. The
recurrence theorem therefore applies without a simulation or a late-time fit.

The next useful construction, if pursued, is **one native regenerative
component** whose supported Ki and F outcomes both lead to fresh pairs with
complementary support and the same consistent profile, while actual outside
activity remains possible. Its entire recurrent interface should be solved
at once. It must not restart from a freshly prepared boundary, discard records,
or normalize a small cycle while ignoring mixed native squares.

The [finite boundary composition theorem](native_boundary_composition_theorem.md)
handles acyclic component assembly; it does not automatically close a recurrent
component back onto itself. A cyclic continuation needs its own global
positive harmonic solution and native-square certificate. Such a construction
would change the current support, and remains unbuilt. The current turn
supplies the criterion and rejection diagnostics, not a hidden modification
of the programme or a general solution of its growth law.

## 7. Premortem, controls and evidential limits

I used the documentation skill to keep three levels distinct: the general
conditional proof, native checks on previously supplied laws, and abstract
counterexamples that are not claimed to be native realizations.

| Check | Status | Finding |
|---|---|---|
| 1. Analytical first | CLEAN | Pair projection, scalar ratio transport and a finite return bound give the results before a long run. |
| 2. Observable | CLEAN | Profile compatibility and repeated active actions are defined separately from geometry and fresh information. |
| 3. Assumptions | CLEAN for conditional theorem | Full input domain, scalar centrality, version comparisons, finite-interface and positivity hypotheses are explicit. |
| 4. Algorithmic artifact | CLEAN | Exact rational constraints and complete current-interface traversal; comparison cycles are not causal cycles. |
| 5. Scale | CLEAN | No macroscopic magnitude, physical interaction rate or continuum scaling is inferred. |
| 6. Simplest alternative | CLEAN | One-shot support and absorbing interface classes explain the current lack of renewal; no new physical prohibition is inferred. |
| 7. Falsifiability | CLEAN | A wrong pair projection, nonconstant normalized shape on a positive disjoint square, or a counterexample under the uniform finite return hypotheses would reject the respective theorem. |

All seven checks are clean for these scoped claims. Renewal, unique dynamics
and QG are not declared established. Infinite boundedness and finite positivity
assumptions are load-bearing and must not be dropped when using the criterion.

The script checks finite flat/nonflat ratio systems, zero-pin propagation,
independent components, a same-rule mismatch and a finite segment of the
unbounded-scale example. Those are algebraic controls, not new native laws.
It recomputes the native unmatched Ki/F/S_C counterexample, the 729-input
overlap row, and all positive transitions in the current 369-state interface.
It verifies the preceding CP certificate and its recorded source hashes.
No full upstream suite or independent proof audit is claimed. The infinite
and general results rest on the arguments above, not on extrapolating the
finite test counts. No literature-novelty claim is made.

Reproduce with `python working/support_pair_renewal_criterion.py`.
