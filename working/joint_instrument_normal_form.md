# Joint normalization and independent-order consistency

## Outcome

The joint operator equations admit an exact normal form under the inherited
local-input, fixed-output and exclusive-event instrument contract:

```text
event CP map = positive scalar weight * trace-normalized local CP shape.
```

Independent-order consistency forces the CP shape to be unchanged under a
disjoint spectator append. Full instrument normalization then forces the
scalar weights themselves to form a normalized scalar central growth law,
with additional pointwise equations balancing the charge-sensitive shapes.

This is a reduction of the coupled construction problem, not its solution.
It neither derives the old full spectator-odds axiom nor makes the scalar
problem disappear. A positive all-depth **uncoupled** assembly exists by
combining the earlier full-archive central-measure theorem with fixed local
trace-preserving operations. A genuinely state-sensitive all-depth assembly
on this interface has not been constructed or ruled out here.

The new pair-interaction consequence is useful: a genuine joint charge term
in Ki selection must cancel one in F selection. Their scalar odds are then
fixed by those profiles and invariant under the relevant spectator extensions.
This is a restricted consequence of the operator equations, not an assumption
of invariant odds for every competing pair.

Sixteen exact controls pass. No operator fit, selected cosmological state,
new event type, or replacement physical law is installed.

## 1. Contract and equations

Keep the charge-only regular carriers, native T/S/Kc/Ki/F menu and full-input
domain of [selection/backaction classification](selection_backaction_classification.md).
Fix a structural marked archive X and its live input versions. Classical
structural history dependence of coefficients is permitted; active-front
Markov sufficiency, a global clock and a preferred boundary are not imposed.

For each candidate a, let J_(a|X) be its nonzero CP map including its internal
outcomes with consistently identified output records. It acts only on the
consumed input factors and fresh outputs, and as identity on everything else.
Its local effect is E_(a|X)=J_(a|X)^*(I). The full row equation is

```text
sum_a [E_(a|X) tensor I_unconsumed] = I_live(X).                    (N)
```

For disjoint consumed versions a,b, identify the named new events and output
factors in both orders and require equality of the full CP maps:

```text
J_(b|X_a) o J_(a|X) = J_(a|X_b) o J_(b|X).                        (D)
```

This compares backaction, not just probabilities. Gauge-neutral outcome
records and the fixed signature types remain explicit. The maps are not
allowed to inspect an undelivered old quantum record merely because X includes
its birth. If a record is supplied as a live controlling input, or a classical
record sector is instead made a conditioning parameter, that domain/access
choice must be specified separately; it is not hidden in this factorization.

We work at CP-map level. Equality here does not fix coherent amplitude phases
between different unrecorded event alternatives. An amplitude-only theory or
an identification mixing the two events' output factors is outside this test.
The output identification used in (D) preserves their named local resources.

## 2. Tensor rigidity of a disjoint square

On the two disjoint input factors, (D) reads

```text
A tensor B' = A' tensor B,

A = J_(a|X), A' = J_(a|X_b),
B = J_(b|X), B' = J_(b|X_a).
```

All four factors are nonzero linear maps between the same respective local
operator spaces after identifying outputs. Equality of nonzero simple tensors
implies proportionality: apply a linear functional nonzero on A to obtain
proportional B,B', and substitute back. Because the maps are nonzero CP,
their proportionality factor is real and positive. Thus

```text
J_(a|X_b) = lambda_(a,b;X) J_(a|X),
J_(b|X_a) = lambda_(a,b;X) J_(b|X),   lambda_(a,b;X)>0.             (R)
```

No invertibility, absence of correlations in the input, or ordinary statistical
independence is needed. The full input-domain hypothesis matters: equality
only on one prepared state would not establish this tensor identity.

This is a common factor for ONE independent pair. It need not have the same
value for (a,c) and (b,c) when a,b are competing alternatives. Accordingly it
does not imply their spectator odds are invariant.

The distinction has an exact control: two isolated binary sectors with joint
table (5,3;3,5)/16 and fair ordering define normalized, order-consistent
two-event probabilities. Against a fixed outcome in the second sector the
two first-sector alternatives have square factors 5/2 and 3/2. This is a
semantic counterexample to the implication, not a full native growth model.
The earlier [isolated archive example](full_archive_isolated_spectator_theorem.md)
already exhibits the corresponding conditional-correlation issue.

## 3. A canonical scalar component and fixed local shapes

Let d_a be the dimension of a's consumed input space. Define

```text
s_(a|X) = Tr E_(a|X) / d_a > 0,
Phi_(a|X) = J_(a|X) / s_(a|X),
F_(a|X) = Phi_(a|X)^*(I),   Tr F_(a|X)/d_a = 1.
```

This is a unique algebraic normalization, not a physical maximally mixed
preparation or reset. Phi is a **CP shape**, not necessarily a trace-preserving
or trace-nonincreasing channel: F can have eigenvalues greater than one.
Only the actual scaled map J must be an admissible branch.

Equation (R) gives exact equality of Phi across each disjoint append. Thus
Phi is constant on each connected class of candidate contexts linked by those
appends. This does not identify arbitrary histories sharing a live interface,
or assume a universal map for every event of the same type.

Taking the normalized trace over the full live input space in (N) yields

```text
sum_a s_(a|X) = 1.                                                (S1)
```

The identity extension on untouched factors cancels their dimensions. Taking
the scale part of (R) gives

```text
s_(a|X) s_(b|X_a) = s_(b|X) s_(a|X_b).                            (S2)
```

Hence s defines a normalized scalar central law on the structural marked
growth graph when the family exists at every context. Under the inherited
endpoint identifications, adjacent independent swaps generate the permissible
history reordering. This is the same graph-level consistency requirement used
in the prior scalar work, without its extra universal spectator-odds equation.

Do not identify products of s with the physical event-history probabilities
of a coupled model. The actual probability is

```text
p(a|rho,X) = s_(a|X) Tr[F_(a|X) rho_inputs].
```

After several events the CP shapes also transform and condition rho. The
auxiliary scalar law is not obtained by physically re-preparing a maximally
mixed state at every step.

## 4. Necessary and sufficient reduced equations

For positive s and nonzero local CP shapes of normalized effect trace, the
joint conditions (N),(D) are equivalent to:

1. s obeys (S1),(S2);
2. shapes are unchanged under each licensed disjoint append, with matching
   named outputs;
3. the centered effect equation holds on every full input space:

```text
sum_a s_(a|X) [F_(a|X)-I_a] tensor I_unconsumed = 0.                (B)
```

Necessity was proved above. Conversely (S1) and (B) give (N), making every
positive branch trace-nonincreasing; fixed disjoint shapes commute, and (S2)
then gives (D). These are conditions on an entire family, not a proof that
any independently chosen profiles and scalar law satisfy them.

By the preceding native-menu theorem all aggregate effects, hence all F, are
diagonal in individual live charges. Equation (B) therefore becomes the
pointwise balance equation

```text
sum_a s_(a|X) [f_a(q_inputs;X)-1] = 0   for every live q.           (Bq)
```

Backaction remains genuinely operator-valued. An exact negative control
changes a local diagonal phase while keeping its effect fixed. Every effect
comparison passes, but the full disjoint CP square fails. An effect-only
solver would miss that inconsistency.

## 5. Charge interaction sectors isolate the remaining scalar constraints

Expand a diagonal profile into its constant, one-input and centered two-input
parts, using the uniform character average only as an algebraic projection.
For a two-input function f, its centered interaction part is

```text
f_int(q,r) = f(q,r) - mean_q f(q,r) - mean_r f(q,r) + mean_(q,r) f.
```

Terms on other input sets cannot cancel this pair component in (Bq).
This gives a stronger restriction than simple diagonality:

| Input pair | Necessary balance of genuine two-input interaction |
|---|---|
| Co-owned | Kc is unique, so its profile has NO centered two-input term; it is an additive function of the two charges |
| Incomparable distinct owners | s_Ki f_Ki,int + s_F f_F,int = 0 |

For the second row, if one interaction is nonzero, both are nonzero and must
be opposite proportional functions. Their ratio fixes s_Ki/s_F. Since both
profiles remain fixed when a disjoint spectator advances, these particular
scalar odds must remain fixed too. This does not force a universal constant
across different consumed versions or ancestries.

An exact single-row control sets g(0)=1 and g(q!=0)=-1/8, m(q,r)=g(q)g(r),

```text
f_Ki = 1 + m/4,   f_F = 1 - m/2,
s_Ki = 1/5,       s_F = 1/10,
each of the four unary scalar weights = 7/40.
```

All 81 input pairs normalize and all effects are strictly positive. Changing
the Ki/F weights to equal 3/20 keeps their scalar sum but breaks operator
normalization. This is a row feasibility control, not a selected profile or
an order-consistent all-depth process.

The one-input components have analogous linear balance equations involving
T/S and the additive parts of all incident pair candidates. For the special
case of opposite nonconstant T/S profiles with all other profiles constant,
their scalar weights must be equal. We do not impose that restricted family
as a general law or assume binary contributions vanish in the programme.

## 6. Positive baseline and failed coupled shortcut

### All-depth uncoupled assembly exists conditionally

Choose any strictly positive scalar central measure from the
[full-archive extension theorem](full_archive_cylinder_extension_theorem.md),
without adding the subsequently rejected spectator-odds axiom. Choose fixed
gauge-conserving local trace-preserving maps for the native signatures, with
all supplied read/environment outputs retained and disjoint interchange.
Then F_a=I, so (B) is automatic. Setting J_(a|X)=s_(a|X) Phi_a satisfies
both joint equations at every finite context.

The resulting event cylinders normalize recursively and are independent of
the allowed presentation order. Summing subsequent outcomes recovers earlier
record-cylinder probabilities. This is NOT a claim that tracing newly created
physical factors reverses a channel or recovers a consumed earlier live state.
This is a conditional all-depth operational assembly, inherited from the scalar
existence theorem and the prescribed-map composition—not a numerical limit.

It can have nontrivial internal quantum operations and record statistics,
including the earlier mixer. But after summing internal records the structural
event law is s and has no dependence on the quantum input. The scalar boundary
measure and the maps are freely supplied. It is quantum processing on
scalar-selected causal growth, not the requested backreaction mechanism or
interference between final geometries.

### A normalized charge-sensitive menu does not suffice

As an explicit shortcut test, let every enabled T have profile 1+f(q), every
S profile 1-f(q), every binary profile one, with f(0)=1/2 and f(q!=0)=-1/16.
Choose s=1/(current menu size). Every full input row normalizes, since T/S
cancel on each token. Profiles are unchanged for surviving inputs.

Start with a co-owned pair A,B, both charge zero. The actual native menu has
five options. After T_A it has FOUR, because the transported owner and the
untransported owner are comparable; after S_B it has SEVEN. Do not treat
those owners as incomparable or all newly co-located. The two disjoint orders
have probabilities

```text
T_A then S_B: 3/80,
S_B then T_A: 3/140.
```

The normalized CP row cannot cure this scalar square defect. This is the
old direct-normalization failure in the newly classified setting, not a new
no-go for all possible coupled weights. The 891 checked charge assignments
validate row normalization only; the exact square rejects the shortcut.

## 7. What is resolved and the next bounded target

| Question | Status |
|---|---|
| Can local shapes vary arbitrarily after a disjoint birth? | No; exact CP squares force proportionality |
| Can a scalar component be extracted without choosing a quantum state? | Yes, uniquely by normalized effect trace |
| Do the extracted weights normalize and satisfy scalar squares? | Yes, necessarily |
| Is the previous full spectator-odds axiom thereby derived? | No |
| Do any all-depth joint solutions exist? | Yes, the conditional uncoupled class |
| Does a genuinely charge-sensitive full-support native family exist? | Not decided here |
| Are a boundary state, CP profiles or backaction selected? | No |

The next useful question is now smaller: **can a positive scalar central
family satisfy the restricted Ki/F odds required by a nonzero two-input
profile, on the relevant spectator-connected version classes?** Treat those
ratios as profile data to classify, not coefficients to tune. Permit ancestry
dependence where the theorem permits it; do not silently require a single
universal ratio or restore the discarded active-front compression.

A failure would reject that interaction sector under its stated support;
a compatible family would provide scalar weights for a coupled candidate,
after which its actual local CP backaction must satisfy the remaining equations.
This would not by itself settle one-input couplings, record-controlled
extensions, coherent geometry amplitudes, or quantum gravity.

## Premortem, verification, and provenance

The premortem prevented three false positives: treating a trace-normalized CP
shape as a physical channel, equating pair-specific rescaling with the old
universal odds axiom, and accepting a normalized row without an order square.
Documentation keeps the normal-form theorem, conditional baseline, and open
coupled problem separate.

| Check | Status | Finding |
|---|---|---|
| Analytic first | CLEAN | Simple tensors and the normalized trace give the reduction |
| Observable | CLEAN | Auxiliary scalar weights are distinguished from actual state-conditioned probabilities |
| Assumptions | CLEAN for theorem; FLAG for adoption | Full-domain local CP maps and named-output identification are explicit; no coupled family is chosen |
| Algorithm | CLEAN | Exact fractions; no optimizer or boundary-limit extrapolation |
| Scale | CLEAN | General equations with finite controls, not an emergent-geometry claim |
| Alternative | CLEAN | The uncoupled assembly and scalar normalizer explain the easy passes/failures |
| Falsifier | CLEAN | A nonproportional nonzero local CP square, failed trace reduction, or invalid native support would reject the corresponding step |

Run `python working/support_joint_instrument_normal_form.py`.
[Script](support_joint_instrument_normal_form.py),
[exact output](support_joint_instrument_normal_form.json).
The finite scalar control checks 31 normalized contexts and 44 native squares
at one fixed horizon. It inherits the existing menu/append implementation;
the earlier all-depth scalar existence proof is not reproved computationally.
