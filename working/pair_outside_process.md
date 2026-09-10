# Pair coupling with spectators: matched outside processes and a contact identity

## What this round establishes

The nonvacuous Ki/F problem has an all-depth reformulation: the auxiliary
scalar law must induce the **same stopped outside process** after retention
and fusion, until the first event consumes one of the respective new outputs.
All cross joins remain present; a cross join is one possible stopping event.
The probabilities and identities of events after first contact need not match.

There is also a general contact identity, proved below without choosing a
boundary state or fitting a coefficient. For an initially enabled, fixed-input-
version event a, let p_a be its probability now, R_a its probability of ever
occurring, and tau_a the number of births after a until its first output contact,
conditioned on choosing a now. In a normalized all-depth central process,

```text
p_a E[tau_a | a now] = R_a <= 1.
```

An event that occurs cannot have all its outputs left untouched forever, and
this first-contact wait has finite mean when p_a>0. This is an order-consistency
constraint, not a proper-time scale, a local clock, or a derived force law.
Here and below, outputs means **live carrier outputs**, not immutable archived
records. No old record is required to be read or erased.

The accompanying finite diagnostic fixes ratios 1 and 2 in advance, solves
only the protected pair's constraints, and checks exact rational witnesses.
It is NOT an infinite extension proof. The main outstanding question remains
whether a full-support scalar central law admits this matching at all depths.
No new physical rule is adopted.

## 1. Contract and why this is not the old no-go

Use the native T/S/Kc/Ki/F menu, full marked archives, positive auxiliary scalar
weights s, and independent-input-version order squares. Do not reinstate
universal spectator odds. Fix an incomparable pair of actual live versions
A,B, with at least one outside carrier. Restrict attention to its class of
contexts linked by appends not consuming A or B.

Write k_X=s_Ki(X), f_X=s_F(X). Nonzero centered pair profiles in the
[joint normal form](joint_instrument_normal_form.md) require

```text
k_X/f_X = r > 0
```

on this class. The value r is profile data. No common value across different
versions or ancestries is required. The earlier full-front
[bottleneck](bottleneck_pair_coupling.md) did not solve any such comparisons.

The tested prepared boundary is

```text
past = (0, 1, 1, 0)
live = (A at 1, B at 2, C at 3).
```

The first three points supply the two arms; C has an unrelated owner. All
native operations on this prepared boundary and its descendants are enabled
as usual, including joins of A or B with C or its descendants. This is a
prepared boundary, not a derivation of these systems from an empty universe.

## 2. Exact equivalence: ratio invariance and matched outside transitions

Let c be an enabled event disjoint from A,B. Scalar centrality gives

```text
k_X s_c(X_Ki) = s_c(X) k_(X_c),
f_X s_c(X_F)  = s_c(X) f_(X_c).
```

Strict positivity then proves the equivalence

```text
k_(X_c)/f_(X_c) = k_X/f_X
        iff
s_c(X_Ki) = s_c(X_F).
```

Thus the ratio requirement is exactly equality of the outside candidate's
conditional scalar probability in the two post-join contexts. This comparison
does not identify those full archives: they retain different operation marks,
different live output counts, and potentially different future causal orders.

Iterate the same equations over any outside-only history pi. Its consumed
versions, causal relations and enabled outside menu match across the two
branches. Until an output of the marked join is touched,

```text
P_s(pi | Ki now, X) = P_s(pi | F now, X).
```

Here pi may include outside splits, transports and joins among outsiders.
It is not restricted to a lone transport chain. The identity is for every
finite such history, not merely its length or an average readout.

### First contact is an exit, not a forbidden operation

At corresponding outside histories pi, let O be the common enabled outside
menu. Full row normalization implies

```text
sum_(a touches Ki outputs) s_a(X_Ki,pi)
  = 1 - sum_(c in O) s_c(X_Ki,pi)
  = 1 - sum_(c in O) s_c(X_F,pi)
  = sum_(b touches F output) s_b(X_F,pi).
```

These are aggregate first-contact probabilities. The contact menus do not
have to be isomorphic. In particular, retention has two outputs and fusion
has one. An event joining an output with an outside carrier is included in
these sums, not deleted to manufacture an isolated product graph.

Consequently the two scalar branches have the same survival function for
the number of outside births before first contact and the same contact-lag
distribution. This is a necessary reformulation; by itself it does not build
the full central continuations after contact.

### Scalar matching is not quantum no-steering

s is the normalized-effect-trace component of the instrument, not the actual
quantum-state-conditioned occurrence probability. Nonconstant Ki and F effects
can condition an initially entangled spectator differently. Matching the
auxiliary outside kernels does NOT claim those conditional reduced states,
their readouts, or their physical contact-lag distributions are equal.
The full CP-map squares, with consistently identified outputs, remain the
appropriate quantum consistency condition.

## 3. A general all-depth first-contact identity

This lemma needs central history probabilities, recursive normalization,
exclusive recorded event alternatives, persistence of an unconsumed input
version under outside appends, and no resurrection of a consumed version.
These are properties of the current native interface. It does not require
Ki/F matching, any uniform odds axiom, or active-state Markov sufficiency.

Fix a context X and one enabled event a with its actual input versions. A
different event consuming any of them prevents this particular a from ever
occurring. Until that happens or a occurs, other births are outside events.
After a occurs, define contact as the first consumption of any live output
version created by a. Until contact every subsequent birth is disjoint from a.

### No infinite untouched tail

Let A_n be the event that a is the next birth, followed by n outside births
without touching any of a's outputs. For each such history, commute a to
each of the n+1 possible positions among those births. The resulting histories
are valid and end at the same full marked state; centrality gives them equal
probability. They are distinct because a consumes fixed versions and occurs
only once. Deleting a recovers the original outside history, so histories
from different outside paths are not multiply counted. Hence

```text
(n+1) P_X(A_n) <= 1.
```

The decreasing intersection of A_n has probability zero. Conditional on
a now with p_a>0, contact therefore occurs almost surely. Applying the same
argument at the countably many possible contexts where a could occur also
rules out a occurring later and then remaining untouched forever.

### Count histories stopped at first contact

Suppose a is first and contact is the tau-th birth after it. There are tau-1
outside births in between. There are exactly tau positions for a before
contact; swapping over those outside births leaves the first-contact event
at the same position and preserves the complete marked endpoint.

These variable-length first-contact cylinders are disjoint across contact
times: none can extend another without contradicting that the earlier
cylinder already had its first contact. Conversely every history where a
eventually occurs and is later touched can be uniquely mapped to one with
a first, by moving a left across the outside events preceding it. Thus summing
all placements and contact times gives

```text
R_a = sum_(tau>=1) tau P_X(a first, first contact at lag tau)
    = p_a E[tau_a | a now].
```

The argument uses nonnegative sums; it assumes no finite expectation in
advance. Since R_a<=1 it proves the expectation is finite. The elementary
survival bound alone would not prove this: an O(1/n) bound is not summable.
The stopped-cylinder identity is the stronger step.

This identity also applies to actual probabilities of a normalized exclusive
CP-instrument process with full CP order squares, for any fixed initial
quantum state. Such squares equate the probabilities of the swapped complete
histories. It does not apply unmodified to coherent unrecorded alternatives.

### Consequence for the matched Ki/F pair

The two scalar lag distributions coincide; call their common mean L. The
fixed-version Ki and F occurrences are mutually exclusive. Therefore

```text
R_Ki = k_X L,
R_F  = f_X L,
R_pair = (k_X+f_X) L <= 1,
R_Ki/R_F = k_X/f_X = r.
```

If delta_X is the probability of a first birth other than Ki/F that consumes
A or B, then R_pair<=1-delta_X. Full support makes delta_X>0. A real outside
carrier also gives positive probability of a delayed contact, so L>1. In
particular, a proposed matched outside process with an infinite mean contact
lag cannot extend to the required normalized all-depth law.

The identities concern birth counts relative to a chosen finite cut. They
do not select an absolute proper time, spacetime metric, interaction rate,
or continuum scale. They also do not imply every individual retained output
is eventually used; first contact consumes at least one output.

In the native menu, this contact is the first causal descendant of the new
event: before any output is consumed, every new birth is outside its future.
Thus newly born events have a later causal descendant almost surely. This
does not assert the same for an arbitrary permanently idle point supplied
as part of the fixed prepared boundary; its birth was not an alternative
in the growth histories being compared.

### A normalized, almost-sure-contact counterexample that still fails

Consider the abstract common outside survival law

```text
S_n = 1/(n+1),
P(tau=t) = 1/[t(t+1)],    t>=1.
```

At each step the conditional exit probability is 1/(n+2) and the continue
probability is (n+1)/(n+2). Both are positive and sum to one. Contact happens
almost surely because S_n tends to zero. Yet its mean is infinite: every
dyadic block in the sum of 1/(t+1) contributes at least 1/2.

For initial join probability 1/2, the simple survival insertion bounds pass
at every n. The stronger stopped identity already requires probability mass

```text
(1/2) sum_(t=1..10) t P(tau=t) = 55991/55440 > 1.
```

That is impossible. Thus equal, positive, normalized outside kernels with
almost-sure contact are not sufficient. This is an abstract compatibility
countercontrol, not a purported native full-growth law; any native embedding
with these specified probabilities would fail the identity.

## 4. Finite test and what it can certify

The script builds complete marked endpoint classes relative to the fixed
prepared boundary, retaining all native edges. At a single diagnostic horizon
it solves the linear equations

```text
H(root)=1,
H(X)=sum_(a enabled) H(X_a),
H(X_Ki)=r H(X_F) when the ORIGINAL A,B versions remain live.
```

Only this protected pair's odds are constrained. Positive r values 1 and 2
are specified before solving; neither is inferred, fitted to an observable,
or proposed as a preferred physical coefficient. A small common H floor is
a finite strict-feasibility device. The solver's output is accepted only
after conversion to rational numbers and exact checking of every equation.

This tests a class containing actual spectator appends, not just a boundary
padding comparison. T or S on either protected carrier leaves the class by
changing its version; T or S on C does not. After outside splits there may
be many outsiders, and their native joins stay enabled.

For these finite witnesses a coupled instrument is available conditionally
on the inherited native isometries. Set g(0)=1, g(q!=0)=-1/8 on the nine
charge characters, m(q,r')=g(q)g(r'), and

```text
alpha = 1/[2(1+r)],
F_Ki = I + alpha M,
F_F  = I - r alpha M.
```

On the protected class use E_Ki=k F_Ki and E_F=f F_F; all other effects are
s_a I. The pair corrections cancel because k=r f, their eigenvalues remain
strictly positive, and the profiles survive every disjoint append. Positive
square-root filtering followed by fixed native isometries then satisfies
the finite row and CP-square equations by the normal-form theorem. This
finite support is a distinguished prepared-version class, not a derived
universal or recurrent interaction rule.

The certificate checks full scalar rows and independent squares, all 81
pair-charge rows at each active context, positive cross-join edges, matched
outside probabilities and contact totals. Independently it enumerates
first-contact cylinders for every initially enabled event and checks the
finite stopped-insertion identity exactly, including the truncation at the
same cut. No Monte Carlo, large-scale simulation, or continuum extrapolation
is involved.

### Exact results at the diagnostic cut

The complete marked state counts at depths 0 through 4 are
`1, 12, 120, 1127, 10707`. For EACH of the two fixed ratios the certificate
verifies 1,260 normalized scalar rows, 5,586 independent squares, 40 active
pair contexts with actual outsiders, 3,240 pair-charge rows, 408 positive
cross-join edges, 43 outside-probability comparisons and 10 matched contact
totals. The first-contact insertion identity passes for all 12 initially
enabled candidates in each witness, giving 24 checks.

These are feasibility witnesses, not representative dynamics. For example,
the ratio-1 witness assigns the prepared Ki and F probabilities 681/500000
each, while T_A has probability 486041/500000. That strong arbitrary bias
comes from a free finite boundary solution, not a selected physical asymmetry
or a predicted effect size. Strict finite support is not a uniform lower
bound on interaction frequency as depth grows.

## 5. What remains, and the right next decision

This round does not establish or exclude an all-depth positive coupled family
with genuine spectators. Finite positive H values need not have an infinite
extension preserving them; the unconstrained full-archive existence theorem
does not automatically preserve these added ratio equations.

The remaining construction has a specific shape: find a common stopped
outside kernel with a finite mean contact lag, and compatible positive central
continuations on both contact boundaries, with all native cross joins present.
The insertion identities must hold, not just the rowwise exit sums. This is
an infinite positive-extension problem on full marked archives.

Multiplying all Ki-sector weights by one constant and all F-sector weights
by another cannot fix a reference whose Ki/F ratio already changes across
outside histories: it only multiplies every such ratio by the same constant.
The earlier flat-terminal counterexample therefore requires a change of its
conditional outside process, not a retuning of one global mixture coefficient.

The next useful step is a construction or obstruction for those common
stopped kernels and their contact continuations. Another optimized terminal
depth is not the general solution, and this document does not recommend one.
The programme has gained a nonvacuous finite compatibility control and an
all-depth timing constraint, not selected dynamics or a geometry theory.

## Premortem and reproduction

The premortem kept the ratio test separate from universal spectator odds,
flagged supplied boundary/profile data as unfit for automatic adoption, and
required real outside births and positive cross joins. It also prevents the
scalar matched-kernel result from being misread as quantum no-steering.

| Check | Status | Finding |
|---|---|---|
| Analytic first | CLEAN | Ratio equivalence and the stopped-insertion identity precede interpretation of the finite fit |
| Observable | CLEAN | Fixed input versions, first output contact, scalar versus quantum probabilities distinguished |
| Assumptions | FLAG for adoption | Prepared class, ratios, boundary weights and filters are supplied; no physical law is adopted |
| Artifact | CLEAN for scope | Exact endpoint and rational tests; finite cut is not an infinite limit |
| Scale | CLEAN | Birth-lag identity is not a proper-time or emergent-geometry claim |
| Alternative | CLEAN | Boundary compensation is permitted, not mistaken for state selection |
| Falsifier | CLEAN | Invalid insertion bijection, failed exact row/square, or an infinite-mean matched kernel refutes the relevant claim |

Run `python working/support_pair_outside_process.py`.
[Script](support_pair_outside_process.py),
[certificate](support_pair_outside_process.json).
Then run `python working/support_first_contact_identity.py` for the separate
[countercontrol script](support_first_contact_identity.py) and
[contact certificate](support_first_contact_identity.json).
Native menu/append semantics and endpoint canonicalization are inherited.
The infinite proof is analytic; the code audits finite identities rather than
claiming to test infinity. The documentation skill was used to separate the
theorem, finite feasibility evidence and still-open extension problem.

Follow-up: [paired contact-sector extension](pair_contact_sector_extension.md)
constructs nonnegative all-depth matched measures on every nonfork finite
sector, but rejects them as a full-support answer. The missing sector is
separate first use of both Ki outputs. A split-insertion partner for that
sector has an exact conditional-contact-mean tilt, not an automatic match.
