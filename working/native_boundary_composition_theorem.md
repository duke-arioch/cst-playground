# Finite native boundary composition theorem

## Result and scope

The asymmetric matched growth example is an instance of a reusable
composition rule. Different native continuations can replace one another
without changing specified upstream history weights when their **entry
transfer weights agree on the admitted downstream harmonic data**. Positive
transient completion propagates that equality upstream. Any finite nesting
of certified components is handled by the same theorem.

Three separate obligations remain: positive harmonic completion, the required
boundary-weight equality, and native raw event-order covariance across every
join. None follows from the other two. In particular, the theorem does not
license arbitrary native branching, a new finite-state summary, or a change
to the Ki/F contract merely because some small matrices match.

This is a theorem about the supplied scalar growth framework, using elementary
positive linear algebra and an explicit native realization. No claim of
literature novelty, unique physical dynamics, full native support, a CP lift,
geometry, or quantum gravity is made.

## 1. Native data which must be supplied

Work with the existing full operation-marked histories, fixed prepared
boundary, actual live input versions and native T/S/Kc/Ki/F legality. Each
finite endpoint has presentations connected by swaps of incomparable births.
In this native setting such swaps act on disjoint live input versions.

A component description must satisfy the following conditions.

1. **Recoverable bookkeeping.** Its phase, logical ports and interface state
   are functions of the full marked endpoint, covariant under relabeling of
   new events. They are not a hidden schedule or an appended physical record.
   No general active-state sufficiency is assumed.
2. **Faithful raw action sums.** Nonnegative weights w(X,a) are assigned to
   actual native actions. An interface matrix entry sums all relevant native
   actions, with their multiplicities. Distinct actions with the same summary
   successor are not silently identified as physical events.
3. **Closed support and mixed squares.** At every native disjoint square,
   including squares crossing component boundaries and involving zero-weight
   actions, the two raw products agree. The resulting endpoint bookkeeping
   agrees as well. The corresponding native swapped endpoints must be the
   same full marked endpoint. This is an independent realization obligation.
4. **One common normalization eigenvalue.** A number Lambda>0 is used for
   each actual birth throughout the composition. Different component
   eigenvalues cannot simply be joined without rechecking the raw squares.
5. **Finite interfaces for this theorem.** The projected raw action sums are
   well-defined on each specified finite interface. This can describe
   unbounded archives and arbitrarily many transports; it does not prove
   that every native process has such a finite interface.

The theorem is conditional on these data. It composes certified native
realizations; it does not synthesize their cross-boundary event rules.

## 2. Positive completion of one component

Let A be the nonnegative raw operator for births which remain in a transient
component. Let B map downstream potential values h to the raw continuation
source supplied by exit births. Entries in B include the actual exit-action
weights and the appropriate successor-interface maps. Suppose

```text
v = R_A B h,              R_A = (Lambda I-A)^(-1),
rho(A) < Lambda,
Bh >= 0,
v > 0 on the component's reachable states.
```

The downstream data must themselves have a certified positive harmonic
native continuation at Lambda. They are not arbitrary positive terminal
numbers. States which cannot reach a positive source must be excluded from
the claimed positive support or separately handled; the inverse alone does
not make every entry positive.

**Lemma 1.** These conditions give a unique harmonic completion v on this
transient component, normalized native transition rows, and almost-sure exit.

**Proof.** The inverse is the convergent positive series

```text
R_A B h = sum[n>=0] Lambda^(-n-1) A^n B h.
```

Hence Lambda v=Av+Bh. Use P(a|X)=w(X,a)h(Xa)/(Lambda h(X)), with v inside
the component and h downstream. The harmonic equation normalizes the row.
The internal substochastic matrix is

```text
Q_A = diag(v)^(-1) A diag(v)/Lambda.
```

Its spectral radius is below one, so the probability of remaining forever
in this finite component is zero. Invertibility gives uniqueness. QED.

A convenient exact certificate is a positive vector phi and c<1 satisfying
A phi <= c Lambda phi. An ordinary row-sum bound is the special case
phi=1. This is sufficient, not required, for rho(A)<Lambda.

**Why the qualification matters.** If A=[Lambda] and Bh=0, every scalar
v>0 is harmonic and the process stays forever. The resolvent is singular.
Source data do not determine that harmonic tail. Extending the result to
countable interfaces would require explicit convergence and a vanishing-tail
condition; neither is inferred here from finite tests.

## 3. The native centrality lemma

**Lemma 2.** If the native conditions in section 1 and all component harmonic
equations hold, the completed process is normalized and central at every
depth. A supported length-n history has probability

```text
H(history) = product_a w(X,a) * h(endpoint)
             / (Lambda^n h(prepared boundary)).
```

**Proof.** The transition factors telescope. A disjoint swap preserves the
raw product by the mixed-square condition and preserves endpoint h by
recoverability. Adjacent swaps connect presentations. Zero-support squares
prevent a positive history from acquiring a zero-weight alternate
presentation. The normalized, finitely branching rows define consistent
infinite cylinders. QED.

This is not a numerical extrapolation to larger depths. Equally, checking
only matrices or only positive-positive action pairs is not a proof of the
native hypotheses.

## 4. Entry transfers and the exact Ki/F criterion

Let E_j pull the potential in waiting component j back to the state created
by its specified entry event. E_j is the native successor map written on
the chosen interfaces; it does not average over distinct physical entries.
Define

```text
T_j = E_j R_(A_j) B_j.
```

If an actual protected Ki entry has raw coefficient d_K>0 and the F entry
has d_F>0, their completed history weights obey C_r exactly when

```text
d_K T_K h_K = r d_F T_F h_F
```

at every supported protected context. Both sides must be zero at unsupported
protected contexts. Here the histories share the same preceding endpoint,
so its probability and its normalization denominator cancel. This is a
necessary-and-sufficient entry-weight condition **within the certified
operator realization**, not a classification of all C_r measures.

For d_K=r,d_F=1 and identical entry-coordinate maps, it reduces to
R_(A_K)B_Kh_K=R_(A_F)B_Fh_F. Equal raw sources are sufficient when the waiting
operator is common, but are not necessary when it differs. As an abstract
algebra control at Lambda=3, A_K=[1], g_K=[2] and A_F=[2], g_F=[1] both
give v=[1]. No native realization is asserted for that scalar control.

This formulation allows different future operations, different continuation
spaces, and different waiting operators when their native seams can actually
be certified. It does not assume an F-then-S simulation of Ki.

## 5. Replacement and finite composition theorem

**Theorem.** Consider a finite, acyclic graph of component dependencies,
with positive harmonic terminal components and positive transient components
as in Lemma 1. Internal birth loops are allowed. Suppose all entry/exit maps
are faithful and all native mixed-square conditions hold for the full
realization. Then:

- Eliminating components in downstream-to-upstream order yields a normalized
  all-depth central law by Lemmas 1 and 2.
- Replacing a downstream component while preserving its aggregate source
  B h at an unchanged upstream interface preserves the upstream potential,
  all upstream internal history weights, and its total exit probability.
- More generally, equal entry transfers on specified admitted downstream
  data preserve the corresponding entry weights, including the C_r equation.
- Transfer composition is associative. Any finite nesting is covered without
  a separate proof for each number of layers.

**Proof.** Positive completion propagates by backward substitution. For two
successive transient components, the equations are

```text
(Lambda I-A_1)v_1 = B_1 v_2,
(Lambda I-A_2)v_2 = B_2 h,
v_1 = R_1 B_1 R_2 B_2 h.
```

This is also the solution of the triangular block system with internal
operator [[A_1,B_1],[0,A_2]]. Matrix multiplication and substitution are
associative. Equal sources or the stated equal transfer values give equal
upstream potentials. Unchanged raw internal weights then give identical
internal transition probabilities. Apply finite induction on the dependency
graph and Lemma 2. QED.

One must recertify a replacement's new native seams even if its transfer
matches. Infinite nesting, feedback between components, newly added native
operations, and arbitrary spectator branching are not consequences of this
finite acyclic theorem. Feedback may instead be included in one transient
block if its positivity and convergence are independently established.

## 6. Two distinctions the certificate must retain

### Aggregate versus individually resolved exits

If B=sum_a B_a, preserving Bh does not necessarily preserve each B_a h.
Thus an upstream history ending with a particular named exit event is
preserved only when that event's own continuation contribution matches.
One can require equality of the vector of all B_a h values when these exits
are to remain individually distinguishable.

An exact abstract control has Lambda=3, A=[1], B=[1,1]. Downstream values
(1,3) and (2,2) give the same potential v=2 and total exit probability 2/3.
But their two exit probabilities are (1/6,1/2) and (1/3,1/3). This is not a
native physics example; it falsifies the stronger algebraic inference.
The actual Ki and F entries in section 4 are always compared individually.

### One potential, an admitted space, or an unrestricted operator identity

The statement T_1 h=T_2 h for one allowed h is weaker than T_1=T_2. To certify
replacement for an entire downstream class, specify that class. For fixed
downstream raw operator C, its harmonic space is ker(C-Lambda I); positive
vectors in that space which meet the reachability conditions are admitted.
Equality on a spanning basis is sufficient for equality on the admitted
positive cone. Testing all unconstrained vectors is unnecessarily strong
for that fixed downstream law.

For fixed certified raw operators, the positive harmonic data map linearly
to a cone of attainable entry values E R_A B h. Finding common values is a
cone-intersection problem in this finite realization. This does not remove
the native realization hypotheses, establish an arbitrary finite-state
reduction, or classify cases where the raw operators themselves change.

## 7. Application to the asymmetric matched family

Use the [existing family](asymmetric_boundary_matching.md) at its main
control r=2, gamma=1/4, s=1, tau=2/3, Lambda=19/4.

- X is the recurrent continuation retaining the Ki-side B or the new output
  created by the F-side split; its raw operator includes that B transport.
- Y is the F-side post-cross component before its split. Its exit operator
  is B_Y=s U_L, and its completion is h_Y=R_Y B_Y h_X.
- W is either pre-cross waiting component. Its raw operator is A_W=M+I.
  The cross map B_W is U_L on split states and zero on the unsplit state.
- D is the original protected pre-join component, with internal operator M
  and individually resolved entries of raw weights r and one.

The Ki route and F route therefore supply

```text
v_K = R_W B_W h_X,
v_F = R_W B_W R_Y B_Y h_X.
```

They agree. Sequential completion equals the direct nine-state triangular
block solve, and an added upstream shell gives the same result in either
order of matrix association.

Exact contraction bounds are 14/19 for D, 18/19 for W, and 16/19 for Y
(the last uses h_Y as its positive weighting vector). The X harmonic space
has dimension one, spanned by its positive h_X. Hence the matching holds on
the **entire admitted harmonic cone for this fixed X operator**, not just a
numerically selected vector.

The difference of the two unrestricted transfer matrices has rank one,
however: they are not identical on arbitrary four-component vectors. A
positive perturbation in a witnessed nonzero column breaks matching, but
also fails X's harmonic equation. It is not an allowed alternative state
under that fixed X law. This distinguishes a valid restricted theorem from
an unsupported unrestricted operator claim.

Varying s,tau in the earlier family changes Y's raw operator. That freedom
must not be relabeled automatically as boundary-state freedom of one fixed
law. The theorem handles both fixed-operator harmonic data and separately
certified changes of component dynamics, but they are different operations.

## 8. Native countercontrol and reproducibility

Local normalization cannot replace the native seam check. On the native
two-port co-owned ROOT, give S_A,T_B,T_A raw weights 1,1,8. After S_A give
T_B,T_S0(A) weights 2,8. After T_B give S_A,T_B weights 1,9. All these rows
sum to ten, so h=1 and Lambda=10 normalize them. Nevertheless the independent
S_A/T_B square has probabilities 1/50 and 1/100. A forced transport elsewhere
can complete normalized rows; it cannot fix that failed square. This is an
explicit native counterexample to inferring centrality from normalization.

Run `python working/support_native_boundary_composition.py`.
[Script](support_native_boundary_composition.py) and
[certificate](support_native_boundary_composition.json).

Thirteen checks pass. The native realization is sampled once at each of its
23 phase/relation classes, yielding 807 native squares including 696 zero
squares. This is a structural representative audit, not an exhaustive census
of all full archives. The earlier 198,766-square full-prefix census is not
rerun or relabeled as a new result: its certificate and source hashes are
verified. The all-depth proof still rests on the native invariants and
lemmas, not either finite count. Abstract scalar controls are explicitly
separated from native realizations.

| Premortem check | Status | Reason |
|---|---|---|
| Analytical test first | CLEAN | Resolvent, telescoping and block identities precede testing |
| Observable defined | CLEAN | Entry histories and individually named exits are distinguished |
| Smuggled assumptions | CLEAN for the scoped theorem | Native seams, finite interfaces, common Lambda and transient completion are explicit hypotheses |
| Physical versus artifact | CLEAN for scalar law | Full marked endpoint covariance, not a hidden schedule, is required |
| Effect size | CLEAN | Exact identities and nonzero counterexamples; no macroscopic scaling claim |
| Simplest explanation | CLEAN | Positive linear composition, not new physical dynamics |
| Falsifiability | CLEAN | A failed seam, divergent completion, or unequal admitted entry transfer rejects the proposed composition |

All seven checks are clean for this conditional finite-interface theorem.
The premortem prevented aggregate matching from being promoted to exit-label
matching or unrestricted operator equality. The documentation skill records
those limits beside the proof and certificates.

## 9. Programme consequence

We can stop re-proving this composition property layer by layer: any finite
certified nesting is covered. What remains is to construct and certify new
native interfaces, not to assume that every additional legal operation fits
the existing ones. The current scalar example still lacks strict full native
support and a CP lift. The theorem gives a reusable test for proposed
extensions without selecting parameters or moving toward geometry by
assumption.

### Follow-up: a certified live-branch interface

[The live spectator graft](live_spectator_branch.md) applies the interface
test to an additional native S_L. Both children act; the new side child
supports an unbounded unary forest with positive inherited budgets. Its
action on the primary potential is exactly delta I, proved directly, while
the jointly adjusted primary potentials preserve the required graft
pullbacks and original Ki/F ratio. Side rejoining and repeated primary
grafts remain unsupported; arbitrary branching is not inferred.
