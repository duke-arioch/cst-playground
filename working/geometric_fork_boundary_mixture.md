# Positive infinite boundary mixtures for forks, including early cross contact

## Verdict

The split-insertion tilt can be cancelled by a **positive, normalized,
all-depth boundary mixture that carries a genuine fork**. One construction
also permits a retained output to fuse with the outside carrier before the
other retained output is first used. Thus neither separate first use nor
early cross contact is, by itself, an obstruction to the restricted Ki/F
matching condition.

This is an existence result for selected support, **not a strictly
full-support law**. A spectator split followed by a fork remains excluded.
The construction works for every 0<p<1 and every supplied r>0; the rational
values used in the controls are not fitted or adopted physical parameters.

The all-depth statement follows from a normalization and centrality proof,
not extrapolation from the finite checks. Twelve exact controls pass.

## 1. Contract and relation to the previous result

Use the prepared boundary of [the contact-sector construction](pair_contact_sector_extension.md):
A and B have incomparable owners with a common ancestor; C has an unrelated
owner. The original A,B input versions are protected. Later versions with
the same token names are not the protected pair.

The state remains the full operation-marked archive with prepared boundary
fixed pointwise. Native T/S/Kc/Ki/F signatures are unchanged, including the
exclusion of joins between distinct comparable owners. Disjointness means
disjoint live input versions, not disjoint causal pasts.

For a normalized nonnegative central measure, let H(Y) be the probability
of any particular presentation of the full endpoint Y, with unit primitive
weights. The class C_r imposes, for every context retaining the protected pair,

```text
H(X_Ki) = r H(X_F).
```

This linear condition includes zero=zero at unsupported contexts. It is not
universal spectator-odds invariance. The earlier obstruction to that stronger
axiom is untouched.

The previous split-insertion map replaced Ki by F and inserted S below all
old Ki descendants. Deleting S gives an insertion multiplicity equal to the
old join's first-contact lag tau. A single capped endpoint generally tilts
the two outside-prefix probabilities by a nonconstant conditional mean of
tau. The present construction averages over infinitely many capped endpoints
so that this mean is constant.

## 2. Two finite templates with unbounded native transport

Each template specifies a finite partially ordered set of internal births.
The two indicated first users are unordered: both presentation orders are
included. There are exactly two internal linear extensions in each template.
Notation such as T_A refers to transport of the currently live A version.

### Early cross contact

The Ki-sector internal events are:

```text
a = Ki(A,B)
u = F(A,C)          v = T_B          [u and v incomparable]
d = F(F(A,C),B)

a < u,v < d
```

Before u, arbitrarily many stream births T_C may occur. After u, the stream
uses the fused C lineage F(A,C), until d. In particular u can occur before v:
the cross contact need not wait for both retained outputs to be used.

Its F-sector partner replaces a by F(A,B), inserts S(F(A,B)) immediately
below the old internal future in the partial order, and replaces A,B there
by S0(F(A,B)), S1(F(A,B)). The split need not be consecutive with F in a
presentation: stream births may intervene. There are four internal births
in the Ki sector and five in its F partner.

### Late cross contact

The second Ki-sector template is:

```text
a = Ki(A,B)
u = T_A            v = T_B          [u and v incomparable]
w = F(A,B)
d = F(F(A,B),C)

a < u,v < w < d
```

Here the stream remains T_C until d. The partner again replaces Ki by F,S
and uses the two split children. Internal counts are five and six.

### Native legality and the terminal continuation

Stream transports advance only the C lineage. In the early template its
owner is incomparable with the unused B branch until the final join; in the
late template it remains incomparable with the A,B branch until that join.
Every specified join therefore has native input owners. No comparable-owner
join is smuggled in. The final event d is a universal causal cap of the
grown archive. After it, take an infinite forced chain of T on its sole output.

The internal/stream distinction is construction bookkeeping, not an added
event mark, clock register or observed scheduler outcome. In these templates
the distinction is recoverable from the full marked history: the stream
transports C or its fused lineage, whereas internal transports use the other
specified carriers. The cap distinguishes the forced tail. This is an
archive-dependent boundary measure, not a claim that a local observer can
read that bookkeeping or implement the law using only an active interface.

## 3. A normalized central measure at every depth

Fix 0<p<1 and put q=1-p. At an unfinished template prefix:

- With total probability p, perform an available internal birth, choosing
  it in proportion to the number of remaining internal linear extensions.
- With probability q, perform the next native stream transport.

All other native actions remain legal but have zero measure in this component.
After the cap the next tail transport has probability one.

Let m be the total number of internal births and n the number of stream births
before the cap. Every particular completed history has weight

```text
p^m q^n / 2.
```

There are exactly 2 binom(n+m-1,m-1) such histories: choose either internal
linear extension and interleave n stream births before the m-th internal
birth, which must be last. Thus the total mass is

```text
sum[n>=0] binom(n+m-1,m-1) p^m q^n = 1.
```

This convergent geometric-series identity normalizes the infinite mixture.
Equivalently the number of stream births is the number of failures before
the m-th success in a Bernoulli sequence. No infinite surviving pre-cap mass
is omitted. Conditional transition rows also define consistent finite
cylinders directly; the forced continuation makes the paths infinite.

For a pre-cap prefix with j internal births, n stream births and remaining
internal linear-extension count D, telescoping gives its history weight

```text
p^j q^n D / 2.
```

These data depend only on the full marked endpoint. Every linear extension
of a supported endpoint remains a permitted template history: it preserves
the internal ideal and the C-lineage order. This proves centrality, not just
normalization. It also means a zero-weight action cannot acquire a positive
two-step history merely by exchanging disjoint births. After the universal
cap, the tail is forced and introduces no additional presentation order.

Consequently each component is a positive mixture of uniform-presentation
capped boundary measures, followed by forced infinite tails.

## 4. Exact removal of the insertion tilt

Write nu_K and nu_F for the separately normalized sector measures of either
template. Before the designated join the supported protected outside
prefixes are exactly T_C^n. In both sectors,

```text
P(T_C^n) = q^n,
P(T_C^n, designated join now) = q^n p.
```

After that join, until its first contact, the outside stream is still T_C.
The aggregate probability of an internal contact is p: either u or v in
the Ki sector, or the inserted S in the F sector. Therefore for every
supported protected outside prefix,

```text
P(tau=t | prefix, join now) = q^(t-1) p,   t>=1,
E[tau | prefix, join now] = 1/p.
```

This is the auxiliary scalar first-contact distribution. It is neither a
proper-time law nor a statement of quantum no-steering after conditional
Ki/F operations.

For a matched capped endpoint j with n stream births, let L_Kj and L_Fj
be its Ki and F presentation counts. The previous insertion identity says
Z_j=L_Fj/L_Kj is the mean insertion multiplicity in that Ki endpoint.
The new mixture assigns endpoint masses

```text
alpha_Kj = L_Kj p^m q^n / 2,
alpha_Fj = L_Fj p^(m+1) q^n / 2
         = p Z_j alpha_Kj.
```

Both endpoint mixtures are normalized. The total Ki insertion mean is
therefore Z=1/p, exactly equal to the conditional mean after every supported
outside prefix. This cancels the conditional tilt using positive weights,
without signed subtraction or terminal-depth tuning.

Finally set

```text
mu_r = (r nu_K + nu_F)/(1+r).
```

For every supported protected context the Ki/F history-weight ratio is r.
At any other protected context both weights vanish. Hence mu_r belongs to
C_r for every r>0, for both templates, at all depths. Positive mixtures of
these measures also belong to C_r.

## 5. What support is gained, and what remains missing

For p=2/5 the following specific prefix probabilities, within their respective
Ki-sector measures, are both p^3/2=4/125:

```text
Ki(A,B), T_A, T_B              [late-cross template]
Ki(A,B), F(A,C), T_B           [early-cross template].
```

Their independent first-contact reverse orders have the same positive weight.
In the branch mixture mu_r these probabilities are multiplied by r/(1+r).
Thus the old zero on every separate-first-use fork is genuinely removed for
some forks, including one with early cross contact and an actual outsider.

But the native legal cylinder

```text
S_C, Ki(A,B), T_A, T_B
```

has zero probability in both new template families. It also has zero in the
previous nonfork-support measure mu0, because its designated Ki has separate
first users. Mixing all these families still leaves this cylinder absent.
Changing p or r, or reweighting these same components, cannot remove that
structural zero. This is a failure of strict full support for this construction,
not an impossibility theorem for C_r.

## 6. Exact controls and reproducibility

Run `python working/support_geometric_fork_mixture.py`.
[Script](support_geometric_fork_mixture.py),
[certificate with source hashes](support_geometric_fork_mixture.json).

The controls use p=1/3,2/5 and r=1,2,7/3. Across both templates and sectors:

- 1,628 normalized prefix rows and 22,288 native disjoint-square checks
  through seven births, including squares involving zero-probability actions.
- Exhaustive completed histories with zero through five stream births;
  their full marked endpoint presentations are checked against an independent
  linear-extension count. History weights and binomial counts are exact.
- Exact cutoff mass plus an analytic remainder equals one in each case.
- 108 protected-prefix ratio comparisons, 54 endpoint tilt-reweighting
  comparisons and 48 conditional-contact-distribution comparisons.
- Positive pure-fork and early-cross controls, plus native replay and explicit
  zero mass for the spectator-split/fork countercontrol.

All twelve reported checks pass, including the expected rejection of full
support. Finite tests check the implementation; the argument above establishes
the arbitrary-depth and arbitrary-parameter statements. Native menu/append
helpers and endpoint counting utilities are inherited from the linked scripts.
This round does not implement a new CP lift or audit all earlier programme code.

## 7. Premortem and next mathematical target

The premortem separates the scoped existence theorem from adoption as a
physical law. It prevents the successful fork construction from being reported
as a full-support solution. The documentation skill keeps that distinction
alongside the proof and the reproducible controls.

| Check | Status | Finding |
|---|---|---|
| 1. Analytical test first | CLEAN | Geometric normalization and constant conditional mean precede finite controls |
| 2. Observable well-defined | CLEAN | Full marked histories and original input versions; no metric or quantum observable inferred |
| 3. Smuggled assumptions | CLEAN for existence only | Templates, p, r and forced tails are supplied boundary choices, explicitly not derived physics |
| 4. Physical versus artifact | CLEAN for stated claim | Endpoint weights are presentation-independent; no stream counter is promoted to physical time |
| 5. Effect size | CLEAN | Exact positive fork masses; no macroscopic density or scaling claim |
| 6. Simplest alternative | CLEAN | This is an engineered boundary measure, not emergent selection of a growth law |
| 7. Falsifiability | CLEAN | A missing supported-endpoint presentation, nonzero square defect or nonconstant protected-prefix ratio refutes the theorem |

**Adoption gate: FAIL for strict full support.** The explicit spectator-split
cylinder is the reason to stop short of that interpretation.

The next task is a general fork-cylinder extension argument: can a matched
positive central measure support an arbitrary prescribed legal fork cylinder,
including spectator branching and later native overlaps? The prior countable
mixture reduction would then give full support. It is not necessary to make
every individual supporting component full support.

The immediate structural issue is extending the transport-stream construction
to branching spectator histories without losing centrality or the common
conditional contact mean. This is not automatically achieved by adding legal
actions to a normalized row. Seek a reusable extension theorem or a positive
obstruction, not another sequence of fitted horizons. No new rule is adopted;
geometry, dynamics selection and quantum gravity remain beyond this result.

### Follow-up: unbounded spectator forests

[The branching-forest extension](branching_forest_fork_extension.md) replaces
the single transport stream by an arbitrarily branching unary spectator
process with inherited positive probability budgets. It supports the formerly
missing spectator-split/fork cylinder, including forest activity after cross
contact, without a final cap. Spectator binary re-mergers and arbitrary core
templates remain outside that theorem; strict full native support is still open.
