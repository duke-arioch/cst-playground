# Wire insertion and reconverging spectator extensions

## Verdict

Reconvergence is compatible with the restricted fork-matching condition.
For **any finite spectator history using T, S, Ki and F but no Kc**, there
is an all-depth central extension coupling that spectator history to either
of the two existing fork cores. The spectator may split, reconverge through
F, or join through Ki while retaining two outputs. There is no bound on the
chosen spectator history's size, width or number of reconvergences.

This is a new boundary-measure construction, not the old forest kernel with
additional moves. It uses capped spectator templates, their uniform
presentation measures, and an explicit sum over indistinguishable transport
assignments. Those assignments are mathematical summands, not extra physical
records. The physical measure is normalized, projective and central after
they are summed.

**Full native support remains open.** Kc requires co-owned inputs. A cross
insertion on only one of its two input wires can destroy that condition,
so the unchanged-template construction does not extend to arbitrary Kc
histories. This is a failure of that construction, not a Kc no-go theorem.
The two core templates are still supplied; arbitrary core histories are
not covered.

Eleven checks pass, including 8,908 native cross-insertion/completion replays.
No physical conservation law, selected dynamics, CP lift or QG claim follows.

## 1. The contract and what changes

Keep the fixed prepared A,B,C boundary, full operation-marked archive,
original protected A,B versions, and class C_r from
[the contact-sector construction](pair_contact_sector_extension.md). With
unit primitive weights, H(X) is the probability of one presentation of the
full marked endpoint X. The restricted equation is

```text
H(X_Ki) = r H(X_F),   r>0,
```

for every context retaining those original versions, including zero=zero.
It is not universal spectator-odds invariance and does not impose the same
ratio on every newly created pair.

The [forest extension](branching_forest_fork_extension.md) supplied a simple
forward unary spectator law with a conserved probability budget. Here the
spectator law is instead generated from an arbitrary chosen finite Kc-free
spectator endpoint. Its binary operations are scheduled by that endpoint's
partial order. The positive budgets are retained only to choose a core
cross-contact target consistently; they no longer determine spectator T/S
frequencies. Thus this is not a claim to preserve the old forest law unchanged.

## 2. A general spectator template

Start with any finite native spectator history pi grown from C alone, leaving
the prepared A,B versions untouched. Suppose its operations belong to
T,S,Ki,F. Complete its spectator front to one carrier using the existing
T/F cap lemma: fuse incomparable owners; transport a lower comparable owner
first; transport both carriers first when their owners coincide. This uses
no Kc, so the completed finite template remains Kc-free.

Let P be the partial order of the spectator events in that completed archive.
At an ideal I of P, choose the next ready spectator event e with probability

```text
D(P remaining after e) / D(P remaining),
```

where D counts linear extensions. This is the uniform-presentation law for
the fixed spectator endpoint. Every presentation of pi that it contains has
positive mass. After P is completed, the spectator component repeatedly
transports its one logical output forever.

This cap concerns the spectator projection. It need not be a common cap of
the combined physical history while the core is still growing. There is
no terminal cutoff imposed on the combined process.

## 3. Why Kc-free templates tolerate wire insertion

The coupling inserts core events on currently live spectator wires. The
initial cross fuses an external core carrier with a spectator port; later
core events advance the distinguished spectator lineage. Logical spectator
ports are mapped to their current physical carrier names, following native
split and fusion naming. At spectator S, the distinguished lineage follows
S0; at spectator F it follows the combined output; at Ki its selected
carrier is retained. This is a supplied convention, not a derived symmetry.

**Wire-insertion lemma.** The prescribed spectator operations remain native
under these insertions if P contains no Kc.

Unary T and S impose no two-owner compatibility requirement. A spectator Ki
or F originally uses incomparable owners. If its actual owners became
causally ordered after insertion, contracting the inserted wire events would
give an order relation between the original owners, contrary to that
incomparability. The core attachments do not introduce shortcuts between
unrelated spectator branches: the first external attachment adds ancestors
from the unrelated core, and later core attachments follow the distinguished
spectator lineage. The still-unconsumed core B successor is not an ancestor
of some other spectator branch before it is attached.

Equivalently, the original spectator partial order embeds unchanged; only
additional vertices and external ancestors appear along its wires. Logical
input owners can be advanced physically, but an originally incomparable
pair is not thereby made comparable. This proves legality for an arbitrary
Kc-free spectator template, not merely the enumerated examples.

Kc is different. Equality of two input owners need not survive subdivision
of only one input wire. That equality is precisely what its native signature
requires. This explains the boundary of this sufficient lemma; Kc-free is
not asserted to be necessary for every possible construction.

## 4. The coupled row and the auxiliary budgets

Use either core from [the geometric fork construction](geometric_fork_boundary_mixture.md):
the early core has Ki, independent cross F(A,t) and T_B, then F(flag,B);
the late core has Ki, independent T_A and T_B, their F, then a cross F
with a spectator port. The F-sector partner replaces the initial Ki by
F followed by S and substitutes its children into the same core future.
After the finite core, its continuation is T on the current flag.

Choose any 0<p<1. Allocate total weight p to the core and 1-p to the spectator
component. Each component uses its own remaining-linear-extension counts
until its finite template completes, then its indicated transport tail.
The native legality lemma ensures that these intended events remain enabled.

Initially give spectator port C auxiliary mass one. T preserves a port mass;
S splits it in proportions alpha and 1-alpha, with any 0<alpha<1; Ki retains
the two separate masses; F adds them. A core cross selects port t with
probability m_t and leaves its mass on the mapped combined output. A later
core attachment preserves that mass. Hence all masses stay positive and
sum to one. A spectator birth disjoint from t leaves m_t unchanged.

These masses are probability bookkeeping, not physical decoration charges.
The cap, template, parameters and flag convention are all supplied choices.
No numerical tuning selects them, and no new live record is required.

## 5. Summing the indistinguishable mechanisms

There is a new issue beyond the forest proof. A physical T on the flag can
be either a core-tail event or the next prescribed spectator T. These
interpretations may leave different spectator-template progress states.
They cannot be merged merely by assigning one deterministic next state.
Nor may they be treated as distinguishable physical records.

Use finite role assignments z only to evaluate the measure. At a physical
history h, maintain the exact conditional distribution w_h(z). If K_z(a,z')
is the role-resolved row, then

```text
P(a | h) = sum[z,z'] w_h(z) K_z(a,z'),
w_(h,a)(z') = sum[z] w_h(z) K_z(a,z') / P(a | h).
```

This is ordinary positive probability marginalization, not coherent amplitude
addition or quantum interference. At each finite depth there are finitely
many assignments. The script keeps both interpretations when they differ
and sums them when they coincide. Its fixtures actually reach a posterior
with two different progress states; this is not a vacuous check.

The individual role state is therefore **not** asserted to be uniquely
recoverable from the physical archive. The resulting posterior and physical
continuation probabilities are functions of the full marked archive for
this supplied measure. This distinction prevents a hidden scheduler from
being promoted into the ontology or into a local observer's accessible data.

## 6. Normalization, centrality and pair matching

### All-depth normalization and projectivity

Every role-resolved row sums to p+(1-p)=1. The cross-target probabilities
sum to one and all declared alternatives are positive. Marginalization
preserves the normalized row. These rows define consistent finite cylinder
measures and hence an infinite process. Each component completes its finite
template almost surely, then continues its tail. No fitted horizon, limiting
normalization or signed boundary weight is used.

### Centrality survives forgetting roles

For a fixed assignment, disjoint internal core events have the usual
telescoping D-ratio square, as do disjoint spectator events. A disjoint
core/spectator pair leaves both progress factors unchanged. In particular,
an outside binary join on other ports preserves the selected cross port's
mass. Budgets on those other ports may merge, but their sum remains one.
The wire-insertion lemma preserves native legality in either order.

Tail events follow their own component ancestors. A core tail follows the
core's final joining event, not an arbitrary earlier stopping cut. This
matters: a tail declared to start after an unrelated event could otherwise
exclude a valid reordered presentation. Here disjoint tail/template events
also commute, and their role weights agree in both orders.

Every physical adjacent disjoint swap gives a weight-preserving bijection
between compatible role assignments before and after that swap. Summing
over this finite fiber gives equal physical history probabilities. Supported
histories remain supported under the swap, including the corresponding
zero-versus-zero comparisons. Linear extensions are connected by such
swaps, so the physical measure is central on full marked endpoints. The
same bijection gives identical progress posteriors at those endpoints;
the machine controls check that stronger property as well as total mass.

This is a justified marginalization of a construction, not an assertion
that every arbitrary coarse-graining preserves centrality.

### Protected-pair matching

Before the original join, every supported history pi is spectator-only.
Let n be its length and W_P(pi) its probability under the supplied spectator
component. The two sectors obey

```text
nu_K(pi) = nu_F(pi) = (1-p)^n W_P(pi),
nu_K(pi,Ki) = nu_F(pi,F) = p (1-p)^n W_P(pi).
```

The designated join has a unique role: the spectator has not acquired any
core port yet. Thus the transport-role marginalization does not alter this
identity. At other protected contexts both designated-join weights are zero.
The branch mixture (r nu_K+nu_F)/(1+r) consequently lies in C_r for every r>0.
Until first contact, the aggregate core contact hazard is p in both sectors,
so the common first-contact lag still has mean 1/p. This is an auxiliary
scalar identity, not a claim of quantum spectator no-steering.

## 7. The support theorem and its limits

For any chosen finite Kc-free spectator history pi, the cap construction
above gives a supporting measure. It assigns positive probability to pi
followed by the designated fork core, including an early cross to any
current spectator port. It also supports the template's compatible
interleavings with the core and continued wire insertions. A positive
countable mixture over spectator templates supports every such spectator
prefix/fork test in this class simultaneously, at a fixed r.

This does **not** establish every conceivable coupled Kc-free history:
the core templates are fixed, and a physical coupled history need not project
to a legal spectator template when core insertions are deleted. It also
does not preserve arbitrary previously specified cylinder probabilities.
It is a supporting-extension theorem for the stated class, not full native
support or a uniqueness result.

For p=2/5 and alpha=1/3 the late Ki-sector control assigns

```text
S_C, T_S0(C), T_S1(C), F(S0(C),S1(C)), Ki(A,B), T_A, T_B
```

probability 162/78125. In the paired measure this is multiplied by r/(1+r).
This is a genuine spectator reconvergence followed by a fork, previously
absent from the forest construction.

The remaining legal zero is

```text
S_C, Kc(S0(C),S1(C)), Ki(A,B), T_A, T_B.
```

All new components are Kc-free, while the older nonfork measure excludes
the designated separate-use fork. Mixing these families leaves this zero.
The arbitrary-fork-cylinder theorem and strict full native support remain open.

## 8. A native counterexample to unchanged Kc insertion

Start a spectator template with S_C,Kc(S0(C),S1(C)). Now insert core Ki(A,B)
and the cross F(A,S0(C)) between those two spectator events. The mapped
Kc would use F(A,S0(C)) and S1(C). Their owners are distinct and comparable:
the latter is still the S_C owner, an ancestor of the cross.

That Kc is not native. The implementation explicitly verifies the owner
relation and the absent menu action, then rejects the unchanged template.
We do not patch it by silently replacing Kc with Ki or adding transports:
those would be different physical histories and would not fill the missing
Kc cylinder.

This refutes the universal wire-insertion recipe with Kc included. It says
nothing yet about other central boundary measures that rearrange or correlate
the component continuations. Reconvergence as such is not the obstruction.

## 9. Exact controls and premortem

Run `python working/support_reconvergence_spectator_extension.py`.
[Script](support_reconvergence_spectator_extension.py),
[certificate and source hashes](support_reconvergence_spectator_extension.json).

Eleven checks pass. Three spectator templates cover an F reconvergence, a
Ki reconvergence followed by T/F capping, and nested branching/rejoining.
Both core styles and both initial sectors yield 290 tested physical rows,
16,742 native disjoint squares (15,923 zero-mass squares), and 888 ratio
comparisons. Eight longer fixtures have eleven through sixteen births;
all 648 endpoint presentations replay with equal physical probabilities
and equal progress posteriors. Their prefixes add 2,480 square checks.

A separate census takes all 221 spectator histories through four births
without Kc, caps them using T/F, and inserts the early core at every
canonical-template cut and every current spectator port in both sectors.
All 8,908 completed native replays pass, including subsequent core and
spectator transports. This census tests legality, not every presentation
of every capped census endpoint. The all-template result is the analytic
wire-insertion lemma, not extrapolation from four births.

Tests use p=2/5,alpha=1/3 and, in the insertion census, p=1/3,alpha=1/2;
ratios are 1,2,7/3. The theorem applies throughout the stated open parameter
ranges. Native menu/append, presentation and core-poset helpers are inherited.
The role-resolved kernel, physical marginalization, posterior square checks
and insertion census are new here.

The premortem required both the native Kc failure and the nontrivial
role-marginalization test. The documentation skill keeps this change of
construction separate from the previous forward forest law.

| Check | Status | Finding |
|---|---|---|
| 1. Analytical test first | CLEAN | Wire insertion distinguishes inequality-based Ki/F legality from Kc's owner equality |
| 2. Observable well-defined | CLEAN | Physical full marked cylinder probabilities sum role assignments; no extra record is assumed |
| 3. Smuggled assumptions | CLEAN for scoped existence | Templates, caps, budgets, parameters and flag convention are supplied boundary choices |
| 4. Physical versus artifact | CLEAN | Physical probabilities and posteriors agree under all tested presentation changes |
| 5. Effect size | CLEAN | Exact positive reconvergence/fork cylinder; no emergent geometry or scaling claim |
| 6. Simplest alternative | CLEAN | A template-and-marginalization existence construction, not derived physical dynamics |
| 7. Falsifiability | CLEAN | Illegal Kc-free replay, unmatched physical square or mismatched protected ratio refutes the corresponding theorem |

**Full-support adoption gate: FAIL.** The co-owned Kc/fork cylinder is still
absent. The next structural target is a Kc-compatible extension that does
not silently change the history or introduce a physical scheduler record.
If this insertion method must be abandoned for that step, its failure should
not be promoted to a new axiom excluding Kc. No new parameter tuning or
larger depth scan is the general solution.

### Follow-up: Kc itself is compatible on adaptive spine support

[The adaptive-spine construction](kc_adaptive_spine_extension.md) gives
positive all-depth Kc/fork and Kc/early-cross histories without rewriting
Kc or adding a physical scheduler. It changes the continuation when an
input is consumed, rather than preserving a now-invalid future template.
It is narrower in spectator branching: departed partners remain dormant.
The general two-sided release/full-support problem remains open. Exact
countercontrols reject unilateral sibling waking and proportional diversion
of the earlier forest kernel's pair-consuming probabilities into Kc.
