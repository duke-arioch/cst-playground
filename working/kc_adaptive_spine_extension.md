# Adaptive Kc gluing: a positive spine family, not full two-sided support

## Result

**Kc can coexist with the required fork matching and actual cross contact.**
There is a normalized, projective, central all-depth family supporting Kc
runs before a pure fork, before an early cross-contact fork, and after new
splits on an already crossed lineage. No Kc is replaced by Ki, no input is
silently transported to repair its owner, and no scheduler record is added.

This is not the general Kc gluing theorem. The positive construction follows
one distinguished spectator lineage. A partner left behind after that lineage
moves remains dormant in this component. Thus Kc followed by separate uses
of both spectator outputs is still missing. This is a deliberate support
restriction in an existence construction, not an acceptable final physical
rule or a deduction that such histories are forbidden.

Two tempting extensions fail exact independent-order tests: unilateral waking
of a departed sibling, and allocating Kc probability by proportionally
reducing every action on its bundle. The latter has a nonzero analytic defect
throughout its nontrivial parameter range, not just at a tested value.

Twelve checks pass. The scope is Kc-bearing spines around the existing two
fork cores, not arbitrary spectator forests, arbitrary core dynamics, or QG.

## 1. The distinction exposed by the previous failure

[The previous construction](reconvergence_spectator_extension.md) fixed a
spectator template containing a future Kc. Inserting a cross on one of its
input wires could make that future Kc non-native. That ruled out an unchanged
template recipe, not every probability law supporting Kc.

Here Kc is an available alternative while its inputs are co-owned. It is not
a promise that survives consumption of an input. Histories in which Kc
actually occurs keep that exact event. Histories choosing a cross instead
continue from their actual new live state; they do not contain the abandoned
Kc occurrence. Its native precondition is never relaxed.

The fixed prepared A,B,C boundary, original protected A,B versions and class
C_r remain as in [the contact-sector result](pair_contact_sector_extension.md).
With H the probability of one full marked presentation and unit primitive
weights, the restricted requirement remains

```text
H(X_Ki) = r H(X_F),  r>0.
```

It includes zero=zero and is not universal spectator-odds invariance.

## 2. Adaptive spectator state and probabilities

Track a distinguished live spectator carrier c, initially C. Optionally it
has a designated co-owned partner d. The bookkeeping records actual carrier
names and the core progress; it is determined by the full marked history in
this component. The prepared boundary and the native S0/S1 output convention
are fixed. Choosing S0 for the continued lineage is supplied, not derived.

Choose supplied parameters

```text
0<p<1,  sigma>0,  kappa>0,  sigma+kappa<1,
q=1-p,  beta=1-sigma-kappa.
```

Reserve total weight p for the old finite core and its continuation. The
spectator has total weight q, distributed as follows:

| Spectator mode | T on c | S on c | Kc on c,d |
|---|---:|---:|---:|
| No designated co-owned partner | q(beta+kappa) | q sigma | 0 |
| Designated partner present | q beta | q sigma | q kappa |

Transitions are native:

- T on c leaves the new c as the distinguished carrier and drops the
  partner designation; the old partner, if any, stays live but dormant.
- S on c selects S0(c) as the new distinguished carrier and S1(c) as its
  new co-owned partner. An older partner is left dormant.
- Kc consumes the designated co-owned pair, retains both named outputs at
  their new common owner, and preserves their designation.

Every supported spectator birth touches the distinguished carrier. Arbitrarily
many Kc events can occur in one run, and arbitrarily many new S/Kc stages
can occur along the spine. There is no finite run-length or depth cutoff.
Other native actions remain legal but may have zero probability.

## 3. Coupling to the two cores

Use the early and late finite cores from
[the geometric fork result](geometric_fork_boundary_mixture.md). Their ready
events share the p weight according to remaining linear-extension counts.

In the early Ki sector, Ki(A,B) is followed by the unordered pair
F(A,c), T_B, then F(current c,B). The cross output becomes the distinguished
carrier and clears the partner designation. In the late Ki sector, the two
first transports T_A,T_B precede their fusion and the later cross to c.
Its output likewise becomes the distinguished carrier. Each F-sector
partner starts with F(A,B),S(F(A,B)) and uses those children in place of A,B.

After the finite core, its p share performs T on the current distinguished
carrier forever. It clears the partner designation just as a spectator T
does. When the two mechanisms produce the same physical T, their weights
are added and they have exactly the same successor data. No additional
outcome label is attached. Unlike the previous spectator-template mixture,
this construction does not need a nontrivial posterior over those T roles.

After a cross has separated an old pair, its old Kc is unavailable. A later
S on the crossed lineage creates a new, genuine co-owned pair on which Kc
can occur. That is new co-ownership, not retroactive repair of the old one.

## 4. All-depth verification

### Legality and normalization

The partner designation is present only when the two actual owners coincide.
T, S and the core cross updates maintain this invariant. Hence every offered
Kc is native. The core joins retain the earlier legality proof: the first
cross meets a C-derived lineage unrelated to its core input; in the early
core, the B successor remains incomparable with the distinguished lineage
until their final join. Dormant carriers do not create new causal edges.

Both spectator rows sum to q. The core row sums to p, including after its
finite programme completes. All offered probabilities are positive. These
finite normalized rows define compatible cylinders and an infinite process
directly. No cap limit or fitted terminal condition establishes normalization.

### Centrality

Spectator alternatives all touch c, so none of them form a disjoint pair
with each other. A spectator action disjoint from a core action leaves the
core progress factors unchanged, and that core action leaves the spectator
mode unchanged. Any core action that changes the mode consumes c and is
therefore not disjoint from the affected spectator alternatives.

The independent internal core pair retains its telescoping probability
square. Post-core T weights, including the sum of identical mechanisms,
are unchanged by disjoint actions. A dormant carrier is never reactivated,
so a zero-weight action on it does not acquire positive weight after a
disjoint birth.

The state updates also commute under these swaps. Supported full marked
endpoint presentations are connected by adjacent disjoint swaps, with equal
probability products and identical recovered bookkeeping. This proves
centrality; the finite controls below audit the implementation of the argument.

### Protected-pair matching

Before the original pair join, only the spectator process acts. For any
supported outside prefix pi of length n, write W(pi) for its probability
under the same spectator process with total share one. The normalized
sector measures satisfy

```text
nu_K(pi) = nu_F(pi) = q^n W(pi),
nu_K(pi,Ki) = nu_F(pi,F) = p q^n W(pi).
```

Other protected contexts have both weights zero. Thus
(r nu_K+nu_F)/(1+r) lies in C_r for every r>0 throughout the parameter range.
Until first contact with the join outputs, the spectator actions remain
outside and the aggregate contact hazard is p in each sector. The common
first-contact mean is still 1/p. This is scalar bookkeeping, not quantum
no-steering or physical proper time.

## 5. The support gain and remaining zero

At p=2/5, sigma=1/4, kappa=1/5, the following prefixes have equal positive
Ki-sector mass q^2 sigma kappa p^3/2 = 9/15625:

```text
S_C, Kc(S0(C),S1(C)), Ki(A,B), T_A, T_B
S_C, Kc(S0(C),S1(C)), Ki(A,B), F(A,S0(C)), T_B.
```

The first belongs to the late core and the second to the early core. The
paired measure multiplies these masses by r/(1+r). Kc and the fork can
also appear in their other causally allowed presentation orders. The
general result is positive for any finite allowed spine prefix, including
any finite Kc run length; the displayed parameters are controls, not a fit.

However the legal cylinder

```text
S_C, Kc(S0(C),S1(C)), T_S0(C), T_S1(C), Ki(A,B), T_A, T_B
```

has zero probability here. After T_S0(C), the other output remains dormant.
The earlier Kc-free families cannot supply its Kc, and the nonfork-support
family cannot supply its designated Ki fork. Mixing these constructed
families still leaves the cylinder absent. The all-fork-cylinder and strict
full-native-support theorems remain open.

This positive example excludes a blanket incompatibility of Kc with matched
forks and cross contact. It does not extend the previous arbitrary-spectator
template theorem to all Kc-bearing templates.

## 6. Two failed repairs, with exact scope

### Unilateral waking violates support closure

At the co-owned cut, suppose T_c has probability a>0 while T_d has probability
zero. If T_d is assigned probability epsilon>0 only after T_c, their disjoint
square would have weights a epsilon and zero. No central measure can have
that particular pattern. This is the existing support-closure requirement,
not a new physical prohibition on waking or observing a carrier.

The control transfers epsilon=1/100 from a positive T_c probability to T_d
after T_c, preserving a positive normalized row. It gives 33/10000 versus
zero. Allowing both release orders must be addressed at the shared cut;
it cannot be repaired by adding just the missing later edge.

### Proportional bundle insertion also fails

Consider the earlier two-active-branch forest kernel immediately after
S_C and core Ki(A,B), before the early core's cross u and B transport v.
Let R be the total probability of actions touching the spectator pair.
An apparently natural normalized repair scales all those actions by
1-gamma and assigns their removed probability gamma R to Kc, with gamma>0.

Before v, the cross has total probability p/2, so R=q+p/2. After v, its
probability is p, so R'=q+p. Kc and v are disjoint. Kc preserves the
forest budgets and core progress, and v retains probability p/2. Thus

```text
P(Kc then v) = gamma (q+p/2) p/2,
P(v then Kc) = (p/2) gamma (q+p),
second - first = gamma p^2/4 > 0.
```

For p=2/5 and gamma=1/4 the two probabilities are 1/25 and 1/20. Every row
in this test is normalized and positive on its selected support. The
failure is covariance, and varying the positive gamma cannot fix it.

This rejects that proportional-rescaling recipe with the stated core
weights. It does not reject arbitrary archive-dependent probabilities,
different jointly constructed core weights, or other Kc boundary mixtures.

## 7. Controls, assumptions and next step

Run `python working/support_kc_adaptive_spine.py`.
[Script](support_kc_adaptive_spine.py),
[certificate and hashes](support_kc_adaptive_spine.json).

Twelve checks pass. Two parameter triples, both core styles and both initial
sectors give 1,616 rows and 129,316 native disjoint-square checks through
five births, including 124,538 zero-mass squares. All 144 supported outside
prefixes through five births enter 1,728 ratio and 1,152 contact-hazard
comparisons. Eight eleven-to-thirteen-birth fixtures replay all 230 marked
endpoint presentations, adding 4,184 square checks. They include Kc before
cross contact and on new pairs after cross contact and after core completion.

The legal missing cylinder and both normalized-but-noncentral repair controls
are explicit. Native menu/append, endpoint replay, core-poset and prior
forest-kernel helpers are inherited. The adaptive row and the two repair
controls are new. Arbitrary depth, run length and parameters are analytic
statements, not extrapolations from the finite census.

The premortem keeps availability distinct from a promised future Kc and
requires the two-sided support check. The documentation skill keeps the
new spine construction separate from the broader but Kc-free template law.

| Check | Status | Finding |
|---|---|---|
| 1. Analytical test first | CLEAN | Mode-local transitions and the two repair equations precede scale testing |
| 2. Observable well-defined | CLEAN | Native full marked histories; identical transport mechanisms are summed |
| 3. Smuggled assumptions | CLEAN for scoped existence | Preferred lineage, dormant partners, parameters and core templates are explicit supplied choices |
| 4. Physical versus artifact | CLEAN | Positive and zero-weight disjoint squares are checked; no scheduler record is added |
| 5. Effect size | CLEAN | Exact positive Kc/fork prefixes and exact nonzero repair defects |
| 6. Simplest alternative | CLEAN | Adaptive support resolves this example; no emergence or physical selection is claimed |
| 7. Falsifiability | CLEAN | Illegal offered Kc, a square defect or a mismatched protected ratio refutes the corresponding claim |

**Full-support adoption gate: FAIL.** The dormant-partner choice is not
adopted as physics. The result shows that supporting each primitive in some
matched family is weaker than supporting all their legal compositions.

The next general target is a two-sided Kc release construction: allow both
outputs to have independent first users while enforcing the overlapping
Kc/transport/cross equations simultaneously. It must allow context-dependent
weights to adjust together; appending one edge or proportionally diverting
its competitors is not sufficient. Another Kc run-length scan would not
address this issue. No new axiom, parameter tuning, geometry or QG claim is
justified by this partial construction.

### Follow-up: two-sided release and the fixed-share assumption

[The two-sided release analysis](two_sided_kc_release.md) gives a normalized
central pair kernel with Kc and both release orders, plus a genuine cross
lift from a fixed prepared post-Ki cut. It does not extend that conditional
law back to C_r. Four native cross/transport squares exclude a constant
total cross share for the unchanged new pair kernel, even with arbitrary
full-archive target weights. The next issue is joint normalization and
initial-boundary matching, not unilateral waking or more run lengths.
