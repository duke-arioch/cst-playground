# Structural preservation: the wide-sector normalizer theorem

## Result and honest stopping point

We stop advancing the finite census. The new result is an **all-size
necessary normal form**, obtained by an induction on commuting histories:

> In any strictly positive infinite solution of the declared native scalar
> contract, fix a state X with at least four live carriers. Along every
> continuation that stays at four or more live carriers, the square factor
> depends only on the number of births since X. Its inverse rescaling is
> one quadratic polynomial, with strictly positive second difference.

This strengthens the earlier result about an individual independent-birth
cube. The histories here may contain dependent births, splits, retaining
joins, and fusions, provided their intermediate fronts remain wide.

The two coefficients have an explicit update that preserves the formal
positive-normalizer family. **This is not yet a preservation theorem for
native action probabilities.** No infinite positive H is constructed, no
earlier weight is changed, and no new horizon is added.

- [Exact audit](support_frontier_wide_sector_gate.py)
- [Certificate](support_frontier_wide_sector_gate.json)
- Dependencies: [square–cube normal form](frontier_overlap_normal_form.md),
  [quadratic cube recurrence](frontier_quadratic_cube_recurrence.md), and
  [the missing preservation contract](frontier_preservation_contract.md).

## 1. Assumptions, including the conditional quantifier

Keep the native unit-weight T/S/Kc/Ki/F menu, strictly positive scalar H,
harmonic normalization, scalar spectator equations, full marked archives,
and the fixed prepared boundary. Width is the number of **live carrier
versions**, not the number of maximal events and not spatial dimension.

Let W be the states with width at least four. In the W-restricted graph retain
exactly the native births whose child is also in W. This restriction is for
the proof, not a proposal to forbid exits in the physical model. Original
probability rows still sum over **all** enabled native actions, including
exits from W. No conditional renormalization on staying wide is performed.

The theorem assumes an all-depth positive solution to derive necessary
structure. It must not then use that structure to claim the assumed solution
exists. Finite versions of the argument apply whenever all the required
descendants and equations are supplied.

Write the established square factor and spectator transport as

```text
chi_X = H(X) H(X_ac) / [H(X_a) H(X_c)],
p(c | X_a) = chi_X p(c | X),  a independent of c.
```

## 2. A connected graph of diamonds entirely inside W

At any X in W, connect two W-preserving actions a,b when they are independent
and their common two-birth endpoint is also in W.

This graph is connected at every size:

1. Unary T/S actions on different tokens are independent and never decrease
   width. Unary alternatives on the same token connect through T on another.
2. Every allowed binary action connects to T on a token outside its two
   inputs. The common endpoint has the same width as the binary child and
   therefore remains in W.

It is unnecessary for every independent pair to remain in W. Two independent
F actions at width five can end at width three; that edge is excluded. The
transport connections above still give a connected graph. This detail is
essential to using the induction without silently traversing narrow states.

## 3. From successor equality to arbitrary-history equality

The existing three-birth identity implies that at width at least four,
**all** immediate children of X have the same chi. A binary action has two
unused transports with which to form an independent triple, and the unary
triple graph is connected. This includes an F child of width three, although
such a child is not used as an intermediate point below.

We now prove by induction, simultaneously for every X in W, that every
W-preserving path of length r from X ends at a state with one common value
f_r(X) of chi.

- r=0 is trivial; r=1 is the successor equality above.
- Suppose f_r is defined for every state in W, with r>=1. For a connected
  action pair a,b from section 2, its common child X_ab lies in W. The
  induction hypothesis gives

  ```text
  f_r(X_a) = f_(r-1)(X_ab) = f_r(X_b).
  ```

  Connectivity makes f_r(X_a) the same for every W-preserving first action.
  This defines f_(r+1)(X).

There are arbitrarily long W paths, because transports preserve width.
This is an induction proof, not an extrapolation from a finite census.

For fixed X, denote the common values by gamma_r. The conclusion concerns
the normalizer only: neither H itself nor the distribution over enabled
actions has become a function of grade alone.

## 4. The wide-sector quadratic and its update

Define

```text
q_0 = 1,
q_(r+1) = q_r / gamma_r.
```

At any W descendant of X, use three transports on distinct live tokens.
The whole cube remains in W. The previous local quadratic theorem, now
combined with section 3, gives at every r

```text
gamma_(r+2) = 1 / (3 - 3 gamma_(r+1) + gamma_r gamma_(r+1)),
q_(r+3) - 3 q_(r+2) + 3 q_(r+1) - q_r = 0.
```

Consequently, for the whole W future of X,

```text
q_X(r) = 1 + A_X r + C_X r(r-1)/2,
gamma_r = q_X(r)/q_X(r+1).
```

Here A_X=q_X(1)-1 and C_X=q_X(2)-2q_X(1)+1. This polynomial is derived in
the stated region, not imposed universally on the prepared universe or on
paths that leave W. Relative birth count is a mathematical grading; no
physical clock or spacetime metric has been selected.

If Y is any W-preserving descendant of X at relative grade k, its polynomial
is the normalized translate

```text
q_Y(r) = q_X(k+r)/q_X(k),
A_Y = (A_X + k C_X)/q_X(k),
C_Y = C_X/q_X(k).
```

In particular every W-preserving birth has the same coefficient update:

```text
(A, C) -> ((A+C)/(1+A), C/(1+A)).
```

When two wide cones overlap, their normalized translates at the shared state
must agree. Equivalently, their two translated coefficients must agree.
This gives a necessary two-coefficient matching test, not a proof that all
cones and narrow excursions can be glued.

An algebraic invariant of the update, for C nonzero, is

```text
I = (A/C - 1/2)^2 - 2/C.
```

It records the quadratic's shape under translation and normalization. It is
not an additional physical conservation law or a selected cosmological state.

## 5. Strict positive curvature comes from the native join menu

First take a W state Y with two live versions u,v owned by the same event.
Compare its four contexts obtained by transporting neither, just u, just v,
or both. In a wide cone rescale an action probability at relative grade r as

```text
R_Z(b) = q(r) p(b | Z).
```

An unrelated spectator leaves R unchanged. In the mixed difference of the
four complete row sums, every prospective action not depending on both
transport bits cancels. Availability of the remaining binary actions is:

| Context | Relation of the designated owners | Pair actions |
|---|---|---|
| Neither transported | Same owner | Kc |
| Only u transported | Comparable | None |
| Only v transported | Comparable | None |
| Both transported | Incomparable | Ki, F |

The unary/binary native enabling rules and full input-version provenance are
important here. No unrelated append changes the relation of fixed owners.
With q based at Y, the mixed difference therefore yields

```text
C_Y = p(Kc_uv | Y)
      + q_Y(2) [p(Ki_uv | Y_TuTv) + p(F_uv | Y_TuTv)] > 0.
```

All three terms are strictly positive under full support. These are complete
native probabilities, not probabilities conditioned on the selected pair.

For an arbitrary X in W, perform any split. Its child Y remains in W and has
a co-owned pair. The identity gives C_Y>0, and the translation formula gives
C_X=q_X(1) C_Y>0. Thus **every realizable all-depth wide normalizer has strictly
positive curvature**. Constant or linear q is excluded in this full-support
native contract. This says nothing about different menus or zero-support
models.

## 6. A preserved normalizer family, not yet a preserved growth family

Define the formal set

```text
K = {(A,C): C>0 and 1+A n+C n(n-1)/2>0 for every integer n>=0}.
```

It is nonempty: A>=0, C>0 is a simple sufficient subfamily. It is invariant
under the update in section 4 because q_new(n)=q(n+1)/q(1)>0 and
C_new=C/q(1)>0. For C>0, membership can be decided from the minimum at the
nonnegative integers nearest the vertex 1/2-A/C; an infinite numerical scan
is unnecessary.

Positive curvature alone is not enough. For example A=-9/10, C=1/100 gives
q(1)=1/10>0 but q(2)=-79/100. This is an algebraic control, not a native state.

For fixed coefficients, the action-level problem can now be stated without
guessing another normalizer: find strictly positive rescaled action weights
R_Z(b), invariant under eligible independent spectator appends within W, with

```text
sum over ALL enabled b at Z of R_Z(b) = q_X(relative grade of Z).
```

These are linear sum and equality requirements when q is fixed. They are a
necessary action-rate representation, not a supplied positive solution.
Input versions still carry their full archive provenance; their number is
not bounded by the two normalizer coefficients. Endpoint sewing, overlapping
wide cones, and the full rows at narrow states remain obligations of any
constructive sufficiency proof.

**A point in K is not an infinite native H.** Selecting A,C without producing
these weights would only replace the old missing step with a new assumption.

## 7. Exact checks on already available data

The script uses the older repaired positive sixth witness from
`support_frontier_joint_earlier_gate.json`, not the latest seventh-lookahead
allocation. Its finite validity is rechecked: all H values are positive,
all harmonic rows hold, and all 156238 spectator-ratio generators through six
hold. No earlier certificate is modified.

The audit then checks:

| Test | Exact result |
|---|---:|
| Wide parent internal-diamond graphs | 88 connected |
| Internal commuting pairs | 4608 |
| Two-F pairs excluded for crossing below width four | 44 |
| Wide cones with available chi data | 88 |
| State comparisons inside those cones | 1965 |
| Co-owned curvature patches | 96, all strictly positive |

All five native action kinds occur in the tested wide continuations. The
finite normalizer sequences agree exactly, including non-independent birth
histories. Symbolic algebra separately verifies the polynomial shift,
recurrence, and normalized-discriminant identities.

One example has

```text
A = 8735/162,  C = 43351/810,
q(0..3) = 1, 8897/162, 43837/270, 43648/135.
```

Its co-owned curvature decomposition is

```text
43351/810 = 1/20 + 86621/3240 + 86621/3240.
             Kc        Ki             F
```

A three-carrier control has successor factors 162/8897 after unary choices
but 9/55 after F. Thus the all-child equality cannot silently be extended to
arbitrary narrow states. This control does not classify every restricted
three-carrier subgraph.

The old finite witness is already known to have a later extension obstruction.
These checks do not rescind it: they verify finite instances of necessary
identities, not an all-depth realization of the new form. The native builder
and canonicalization are shared upstream code, not an independent semantics
implementation. The written induction, rather than the finite counts,
supports the conditional all-size claim.

## 8. Next proof target and stop rule

Keep the seventh-budget census paused. The next structural task is to ask
whether the fixed-quadratic action-rate representation above has a positive
native realization compatible with the narrow states. Start with native
transport/split/retain/fuse identities, especially the comparable-pair zeros
in section 5, rather than freely choosing numerical action weights.

There are now three distinct obligations:

1. Wide normalization: necessary form and its formal positivity preservation
   are established here.
2. Native allocation: construct compatible positive action weights realizing
   those sums, or exhibit a structural contradiction.
3. Narrow transitions: preserve the full probabilities and endpoint equations
   on exits, narrow evolutions, and reentry, with unchanged old data.

If the proposed representation cannot resolve an obligation, report that
missing lemma explicitly. Another finite positive fit is not its substitute.
No claim of unique state, quantum amplitudes, geometry, or quantum gravity
is added by this normalizer theorem.

## Premortem and reproduction

| Check | Status for scoped claim | Reason |
|---|---|---|
| 1. Analytical first | CLEAN | The induction and mixed-difference argument precede the finite audit. |
| 2. Defined observable | CLEAN | q rescales the existing probabilities; width counts live versions. |
| 3. Assumptions visible | CLEAN | All-depth existence is a hypothesis for necessity, not a conclusion; W does not remove exit probabilities. |
| 4. Algorithm artifact | CLEAN | No fit or optimizer; exact source replay and symbolic identities supplement a written proof. |
| 5. Scale and scope | CLEAN | Two coefficients describe normalizers within a wide cone, not all rates or physical fields. |
| 6. Alternative explanation | CLEAN | Formal positive quadratics are explicitly not native growth realizations. |
| 7. Falsifier | CLEAN | An unconnected internal diamond graph, nonradial compatible wide cone, or failed pair-curvature cancellation defeats the respective lemma. |

All seven checks are clean for these scoped claims. The premortem prevents
promoting the formal normalizer invariant family into the desired full
preservation theorem. Documentation separates the proof, audit, and missing
construction.

```text
python working/support_frontier_wide_sector_gate.py
```

## Follow-up: the native realization is obstructed

The [crossed-join positive-zero proof](frontier_crossed_join_obstruction.md)
answers the proposed realization question negatively under this report's
unchanged full-support scalar assumptions. A retaining grid and four crossed
Ki diamonds force a nonempty positive rate sum to vanish. The formal
normalizer family K remains mathematically nonempty, but it has no infinite
native positive realization. The proof also excludes a full positive prefix
through grade nine over the prepared boundary, without a horizon census.
The next step is a referee audit and explicit assumption review, not further
finite allocation tuning.
