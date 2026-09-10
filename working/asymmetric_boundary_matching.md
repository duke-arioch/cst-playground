# Asymmetric continuations: a positive matched two-sided release family

## Verdict

The original restricted Ki/F matching contract can coexist with spectator
Kc, both spectator outputs acting, separate first use of the Ki outputs,
early or late cross-contact, and later spectator reconvergence. This round
constructs a positive normalized central supporting family **from unchanged
BASE**, with the matching condition holding at every depth.

The improvement over the previous round is not a relaxed matching rule.
It is a different F continuation. Ki retains its second core output. F
instead transports its single core output, crosses with the left spectator,
and later splits that merged output to create a new auxiliary output. These
are distinct native histories. They have equal continuation weights as seen
through the cross-contact, without having identical futures.

This is an existence theorem for a restricted supporting family, not a
unique or adopted physical law. It is not full native support. Thirteen
exact checks pass, including the remaining full-support counterexample and
a control showing that boundary matching does not select the later dynamics.

## 1. Contract and the assumption removed

Use the original BASE and native rules in
[the contact-sector construction](pair_contact_sector_extension.md). The
original A,B input versions are protected. All old operation-marked events
are retained. Independent actions have disjoint live input versions, even
when they have overlapping causal pasts. Joins of distinct comparable owners
are still forbidden. The prepared boundary is fixed pointwise; port symmetry
beyond that contract is not asserted.

For every full marked context X retaining those original inputs, C_r asks

```text
H(X_Ki) = r H(X_F),     r>0.
```

The [previous joint law](joint_release_resolvent.md) normalized correctly
but failed this equation. Its F output had to split before entering exactly
the Ki continuation. That extra condition forced a spectator eigenvector
equation incompatible with the specified cross-conversion family.

Here F does not simulate Ki by an inserted initial split. No event is
deleted, no extra output is assumed to exist early, and no hidden scheduler
or clock register is introduced. The later F-side output is born at an
actual native S event. This is a scalar construction, not a claim about
cloning quantum states or compatibility with an unimplemented CP lift.

## 2. The common-boundary-source principle

Retain the raw spectator operator M from the preceding report, in states
U,C,I,L,R: unsplit C; co-owned spectators; incomparable spectators; L upper;
R upper. For a function f on the four split states, left advancement gives

```text
U_L f = (f_L, f_I, f_L, f_I).
```

This is the relation update produced by a left transport, an external
left cross, or a split whose S0 child continues as logical L. In particular,
the immediate cross can see f_I and f_L, but not f_C and f_R independently.
This is a statement about the construction's continuation map, not about
an observer's physical information access.

Suppose the two pre-cross branches have the same raw spectator operator M,
the same total raw core-transport weight b, and cross-continuation sources
g_K,g_F. Their positive transient potentials satisfy

```text
v_K = ((Lambda-b)I-M)^(-1) g_K,
v_F = ((Lambda-b)I-M)^(-1) g_F.
```

If g_K=g_F, then v_K=v_F. With initial raw Ki/F weights r and one, the
protected ratio is exactly r. Identical full continuations are sufficient
but unnecessary: equality of their cross pullbacks is enough here.

The sources must come from **actual positive normalized continuations**.
Choosing arbitrary positive vectors with equal pullbacks is not sufficient.
The construction below supplies those continuations and checks native
legality, normalization and all independent-order identities separately.

This principle assumes the named common pre-cross operator and transport
budget, a positive resolvent, and closed native raw support. It is not yet
a necessary-and-sufficient classification of arbitrary C_r measures.

## 3. A continuous family, not a fitted point

Choose

```text
r>0,
0 <= gamma < 1/2,
Lambda = 5-gamma,
z = 3-gamma,
0 < s < z,
t = z-s,
d = z/(4-gamma),
A = z/2+d,
tau > A/Lambda.
```

These are supplied supporting-measure choices, not physical parameter
predictions. The stated range is a convenient sufficient positive region,
not a claim of maximal admissibility. Taking gamma>0 makes both core
transports positive before the cross.

### Ki branch and its post-cross continuation X

Before the cross, allow T_A with raw weight gamma, T_B with weight 1-gamma,
and F(A,L) with weight one once the spectator pair exists. Core transports
preserve the spectator relation and keep the crossing owner incomparable
with the spectator owners. Their total raw weight is one.

After the cross, the merged output continues as logical L. Allow raw left
transport two, right transport one, native pair synchronization 3/2, and
T_B with weight 1-gamma. The positive potential is

```text
h_X(C,I,L,R) = (2/3, 1, 1/2, 2/3).
```

Its pair operator has eigenvalue four; the B transport adds 1-gamma, giving
Lambda. B remains a real live carrier. Both spectator outputs continue to
act, with Kc at co-owned cuts and Ki at incomparable cuts.

### F branch and its different post-cross continuation Y

Before the cross, allow transport of the single F(A,B) output with raw weight
one, and its fusion with L with weight one. The first has the same aggregate
effect on the spectator state as the two Ki-side core transport channels.

After this cross there is no retained core B. The merged output serves as
L, and the raw Y actions are

| Native action | Raw weight |
|---|---:|
| T_L | t |
| T_R | 1 |
| Kc(L,R), when co-owned | Lambda-A/tau |
| Ki(L,R), when incomparable | 1/tau |
| S_L | s |

The split is a real event: its S0 output becomes the next L and its S1 output
becomes a new auxiliary B, followed by the X continuation. This does not
identify the new output with an earlier event or erase the F history.

The Y potential is

```text
h_Y(C,I,L,R) = (tau, 1, 1/2, d).
```

The two potentials differ, but

```text
U_L h_Y = U_L h_X = (1/2, 1, 1/2, 1).
```

Both synchronization weights are positive in the stated parameter region.
They need not be equal to each other or to the X synchronization weight.
The cross and S_L both consume L, so these changes do not alter a disjoint
synchronization action. The disjoint right transport keeps raw weight one.

## 4. Exact harmonic and normalization proof

Let M_Y include Y's transports and pair synchronizations but not S_L. Then

```text
Lambda h_Y = M_Y h_Y + s U_L h_X.
```

The four rows follow directly from t+s=z:

```text
L: Lambda/2 = z/2 + 1,
R: (Lambda-1)d = z,
I: Lambda = z + 1 + (1/tau)tau,
C: Lambda tau = z/2 + d + (Lambda-A/tau)tau.
```

Each term is an actual native continuation. Because s U_L h_X is strictly
positive, the h_Y-weighted row sums of M_Y/Lambda are strictly below one.
Thus its continuation to the split is a convergent positive resolvent; the
split occurs almost surely. X is an infinite normalized continuation.

Include an initial zero entry in the cross source for U, where no spectator
pair yet exists:

```text
g = (0, 1/2, 1, 1/2, 1).
v = ((Lambda-1)I-M)^(-1) g.
h_D = (Lambda I-M)^(-1) ((r+1)v).
h_K = h_F = v.
```

The maximum row sum of M+I is 9/2, below Lambda in the chosen gamma range.
Both inverse operators therefore have convergent nonnegative geometric
series. Every state reaches a positive source, giving strict positivity of
v and h_D. The pre-join and pending-cross phases exit almost surely. No
terminal cutoff or cap is introduced.

For all supported actions use one joint normalization rule:

```text
P(a | X) = w(X,a) h(Xa)/(Lambda h(X)).
```

The harmonic equations normalize every row. Raw products and logical-name
updates agree on disjoint squares. Core joins commute with spectators;
core transports commute with spectators and each other; a cross commutes
with the opposite spectator transport and, on the Ki side, T_B. Y's split
commutes with T_R. Every other supported binary operation shares an input
with the relevant pair actions. Changed weights occur only across actions
which consume the changed lineage. Unsupported actions cannot gain positive
weight merely by swapping with a disjoint supported action.

Consequently every history has weight

```text
[product of raw action weights] h(endpoint)/(Lambda^n h(BASE)).
```

It is independent of presentation. This is the all-depth centrality proof;
finite enumeration below tests its implementation.

## 5. The original matching equation now holds

At every supported protected context with spectator relation q,

```text
P(Ki | X) = r v(q)/(Lambda h_D(q)),
P(F  | X) =   v(q)/(Lambda h_D(q)).
```

Hence H(X_Ki)=r H(X_F). Unsupported protected contexts have zero for both.
All original protected versions and all earlier spectator presentations
remain in scope. No prepared event has been moved out of the test.

The outside-only subkernels after Ki and F are also identical: each outside
action has weight w_out v(q')/(Lambda v(q)). Their aggregate first-contact
probabilities agree, even though Ki can first use either output separately
and F has only one core output before its cross. The post-contact histories
need not agree, and do not.

Thus this family belongs to C_r for every supplied r>0 in the stated region.
It can legitimately be mixed with the existing C_r supporting components.
Unlike the previous unmatched joint law, it fills the named support gap
without breaking that contract.

## 6. Support gained and exact controls

The main rational control uses r=2, gamma=1/4, s=1, tau=2/3. This gives
Lambda=19/4, Y transport weight t=7/4, Y Kc weight 127/80, and Y Ki weight
3/2. None of these numbers is adopted as physical data.

All four fixture families start at unchanged BASE. They include

```text
S_C, Kc(L,R), T_L, T_R, Ki(A,B), T_A, T_B
```

and its continuation through the A/L cross; an early-cross version in which
F(A,L) precedes T_B; and an F-sector version with core transport, actual
cross, a later split, and further pair Ki/Kc.

| Fixture | Births | Equal-weight full presentations |
|---|---:|---:|
| Ki with early cross and reconvergence | 9 | 86 |
| Two-sided spectator release and pure core fork | 7 | 140 |
| Core fork followed by late cross | 9 | 270 |
| F with post-cross split and reconvergence | 11 | 160 |

Every presentation in each fixture has exactly the same positive probability;
exact rational masses are in the certificate. The formerly missing pure-fork
cylinder is now positive in a matched measure, not merely in an unmatched
law or a conditional process with Ki already fixed in its past.

Run `python working/support_asymmetric_boundary_matching.py`.
[Script](support_asymmetric_boundary_matching.py) and
[exact certificate with hashes](support_asymmetric_boundary_matching.json).
Thirteen checks pass across three parameter choices: 4,941 normalized rows,
198,766 native disjoint squares including 171,361 zero-mass squares, 369
protected ratio contexts, 957 matching outside-action comparisons, and all
656 fixture presentations. The prefix census runs through five preceding
births. The all-depth claims come from the proofs above, not that depth.
Native menu/append, relation, rational-solve and fingerprint helpers are
inherited from the named source files, whose hashes are recorded.

## 7. Limits and falsifiers

The legal cylinder S_C,S_L still has zero probability: this component permits
only the initial spectator split and the specified F-side post-cross split.
Other native core joins are also omitted. Therefore it is **not** a strictly
full-support law, nor a proof that every legal fork cylinder has a matched
extension. The older countable-mixture reduction is not thereby completed.

Boundary matching also leaves genuine freedom. At fixed r,gamma, changing
s,tau leaves h_D,h_K,h_F and the entire Ki continuation unchanged. Two tested
choices give the same probability of reaching the F-side cross, but next
split probabilities 4/19 and 2/19. Compatibility has been established;
unique dynamics has not been selected.

A countercontrol replaces h_Y by h_X while retaining the Y kernel. Although
the cross pullbacks still agree, the R harmonic equation has residual -1/4
at the main control. Thus matching pullbacks alone is not a normalization
proof. The previous obligatory pre-cross split counterexample remains a
failure as well; its theorem was not invalidated by this different family.

| Premortem check | Status | Reason |
|---|---|---|
| Analytical test first | CLEAN | Pullback and four harmonic equations precede enumeration |
| Observable defined | CLEAN | Actual native histories and protected input versions from BASE |
| Smuggled assumptions | CLEAN for existence only | New F continuation, port choice and raw coefficients are supplied, not derived physics |
| Physical versus artifact | CLEAN for scalar claim | Raw-square closure and telescoping, not a birth schedule, prove covariance |
| Effect size | CLEAN | Exact positive cylinder weights and exact matching identities |
| Simplest explanation | CLEAN | An engineered asymmetric supporting family, not emergent geometry |
| Falsifiability | CLEAN | A native square defect, failed harmonic row or nonconstant protected ratio refutes the construction |

All seven checks are clean for the scoped existence claim. The premortem
kept full support, uniqueness and a CP lift out of the conclusion. The
documentation skill keeps the remaining zeros and surviving parameter
freedom beside the positive theorem.

## 8. What this changes in the programme

The two-sided-release/cross matching difficulty was not an impossibility
under C_r. Insisting that F split into an identical Ki future excluded a
valid alternative. Matching the weights at the interaction boundary is
weaker and, in this example, sufficient.

The immediate next task should be to consolidate this positive construction
into a reusable native gluing statement: what conditions on two continuation
operators guarantee a common positive boundary source and closed raw
support? The principle in section 2 supplies one sufficient form; its reach
under arbitrary spectator branching and core templates remains open. That
is a structural generalization, not another release-depth scan. No physical
law, parameter selection, decoration classification, geometry or QG claim
has been added to the programme by this scalar supporting example.

### Follow-up: finite native composition theorem

[The composition theorem](native_boundary_composition_theorem.md) makes the
positive boundary-source argument reusable for any finite certified nesting.
It distinguishes aggregate from individually resolved exits and equality on
admitted harmonic data from unrestricted operator equality. The asymmetric
family passes the transfer, block-completion and native-seam certificates;
arbitrary new native interfaces and strict full support remain open.
