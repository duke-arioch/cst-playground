# Crossed retaining joins: a positive-zero obstruction

## Result

**The declared full-support native scalar contract has no infinite positive
solution.** The new proof combines the derived wide-sector quadratic with a
small pattern of native retaining moves and crossed joins. It produces a
nonempty sum of strictly positive action weights equal to zero.

This is not an optimizer failure, a failure of the latest chosen state, or
a rejected extra rate ansatz. The contradiction applies to every choice of
positive H under the named assumptions. The formal positive-quadratic family
from the previous report remains nonempty, but none of its members can be
realized indefinitely by the full native positive action contract.

A finite version gives an upper bound: **a strictly positive full prefix
through grade nine above the prepared four-event boundary is impossible**.
This is a proof-based horizon bound, not a census of grade nine, and it does
not assert that grade nine is the first possible obstruction.

The scope is the current native scalar model. This is not a no-go theorem
for CST, conserved decorations, quantum growth, or the full programme.

Artifacts:

- [Certificate generator](support_frontier_crossed_join_gate.py)
- [Integer certificate and native contexts](support_frontier_crossed_join_gate.json)
- [Separate verifier](verify_frontier_crossed_join_certificate.py)
- [Verification result](support_frontier_crossed_join_verification.json)
- Analytic dependency: [wide-sector normalizer theorem](frontier_wide_sector_preservation.md).

## 1. Assumptions and dependency boundary

The argument retains:

1. The native T/S/Kc/Ki/F menu and its input-version/owner semantics.
2. Strict positivity for every enabled native action.
3. Harmonic scalar H, giving p(a|X)=H(X_a)/H(X) and normalized complete rows.
4. The existing scalar spectator equation for disjoint input-token actions,
   including actions on distinct outputs of the same owners.
5. Full marked-archive covariance under commuting independent births.
6. The prepared four-event boundary with two incomparable live arms, from
   which splitting both arms reaches the entrance configuration below.

The wide normalizer is a consequence of these conditions, not another
assumption chosen for numerical convenience. The short certificate checker
verifies the contradiction **given that consequence**. Its derivation remains
the separate written induction and quadratic argument in the preceding report.

All contexts in this proof have exactly four live carriers. No narrow-front
excursion, coarse graining, symmetry between action weights, constant local
rate, or archive-free state assumption is used. Full probability rows are
retained, including F options that would leave the wide region.

## 2. Rescaled native action weights

At a fixed wide entrance X, the necessary normalizer is

```text
q(n) = 1 + A n + C n(n-1)/2,
R_Z(a) = q(n) p(a|Z),  n = births from X to Z.
```

Every R is strictly positive. The full row sum is q(n). For a native spectator
append b independent of a, with the parent and spectator child still wide,

```text
R_(Z_b)(a) = R_Z(a).
```

This invariance follows by cancellation of the previously derived chi
rescaling. It is not an assumed local-rate formula. Input versions, not just
token text, must be matched. All such matches in the certificate are replayed.

## 3. A retaining-move rectangle

Split each of the two prepared incomparable arms once. The resulting entrance
has two incomparable owners, each with two live outputs:

```text
L = {l0, l1},     R = {r0, r1}.
```

Perform i retaining Kc moves on L and j retaining Kc moves on R, for
0<=i,j<=2. Each Kc consumes both versions in its own pair and re-emits two
versions at one new owner. The two sides remain incomparable, and all these
moves commute across sides. Denote the resulting state by X_ij.

Let D_ij be the sum of the eight cross-owner action weights at X_ij: Ki and F
on each of the four pairs {l_a,r_b}. Thus D_ij>0.

Every other enabled action uses only L or only R. Spectator invariance makes
their aggregate weights functions U_i and V_j of their own sides only.
Complete normalization gives

```text
q(i+j) = U_i + V_j + D_ij.
```

Taking the rectangle with corners (0,0), (2,0), (0,2), (2,2) cancels U,V:

```text
D00 + D22 - D20 - D02 = q(0)+q(4)-2q(2) = 4C.        (1)
```

Neither individual action weights nor U_i,V_j are assumed constant under
their own retaining moves. Their entire native archive dependence remains.

## 4. Two crossed-join diamonds bound the same cross weight

At either X_00 or X_22, consider two ways of partitioning the four live tokens
into disjoint crossed retaining joins:

```text
Matching 0: Ki(l0,r0) and Ki(l1,r1).
Matching 1: Ki(l0,r1) and Ki(l1,r0).
```

Both are native independent pairs, and both orders give the same full marked
endpoint. Ki retains two outputs, so each diamond stays at width four.

For one matching, call the two selected input groups a and b. The mixed
difference of complete row totals is C:

```text
Q_ab - Q_a - Q_b + Q_0 = C.
```

All actions depending on only one selected birth cancel by spectator
invariance. The remaining cross-group availability has a fixed native form:

| Context | Cross-group binary actions |
|---|---|
| Before either join | Two old co-owned Kc options plus two old incomparable input-pair totals |
| After only the first join | None: the newborn owner is above both old owners |
| After only the second join | None, for the same reason |
| After both joins | Ki and F between the two incomparable newborn output groups |

In particular, the zeros in the middle rows are native comparable-owner
zeros, not chosen zero probabilities for enabled actions.

Let I_ij>0 be the sum of the two old within-owner Kc weights. Let E_ij>0 be
the combined cross-group weight at the two new diamond tops, one top for
each matching. Adding the two matching identities counts every old
cross-owner pair once, and each old Kc twice:

```text
2C = 2 I_ij + D_ij + E_ij,    ij = 00 or 22.          (2)
```

Thus D00<2C and D22<2C. These inequalities already imply C>0; the earlier
separate positive-curvature lemma need not be invoked for the contradiction.

## 5. The contradiction

Equation (1) says

```text
D00 + D22 = 4C + D20 + D02 > 4C.
```

Equation (2), summed at the two corners, says that the same sum is strictly
less than 4C. Eliminating it gives the exact positive-zero identity

```text
D20 + D02 + 2 I00 + 2 I22 + E00 + E22 = 0.            (3)
```

Every term is strictly positive. No A, C, initial normalization constant, or
state-dependent rate value remains to tune. This excludes the proposed
positive native rate realization, and therefore excludes an infinite
full-support scalar H satisfying the stated contract.

The conclusion does not depend on the size of a positivity margin. Making
the implicated weights arbitrarily small cannot make their positive sum
exactly zero. For merely nonnegative abstract rates, (3) forces its named
terms to vanish; that does not by itself define spectator odds at zero H.

## 6. Finite depth accounting

The entrance X is at grade two above the prepared boundary. X_22 is four
births beyond X. Its crossed diamond tops are six births beyond X. Their
complete probability rows would use H one birth further, at grade nine above
the prepared boundary.

The finite version of the wide induction has the same bound:

- chi at relative grade r uses H through relative grade r+2;
- common chi through relative grade five therefore requires H through seven;
- q(0),...,q(6) and their quadratic recurrence use those factors and the
  normalized three-transport cubes, also covered through relative grade seven.

Consequently any full positive prefix through grade nine would supply all
premises of (3), giving a contradiction. We do not enumerate that prefix.
This does not decide whether some positive seventh or eighth prefix exists.
Earlier exact finite witnesses remain valid at their certified depths.

## 7. Machine certificate and separate check

Only 21 named native parent contexts are constructed: a 3-by-3 retaining
grid and the intermediate/top states of four crossed diamonds. All have
width four. Complete native menus supply 322 action-context variables.

The generator checks 148 licensed spectator identifications, preserving full
input-version provenance, and reduces them to 174 rate classes. An explicit
integer combination of complete normalization rows cancels the coefficients
of 1, n, and n(n-1)/2 exactly. Its remaining left-hand side contains:

```text
52 distinct rate classes,
56 total positive integer coefficient units,
no negative or zero retained coefficient.
```

These are the individual terms in (3). No numerical optimizer or candidate
probability table participates in the proof.

The separate verifier does not import the generator. It:

1. replays every marked parent with the native menu and checks the complete
   action-node inventory;
2. verifies that every proposed rate identification has an actual native
   independent append, including matching the subsequent marked endpoint;
3. recomputes rate classes by graph search rather than the generator's
   union-find implementation;
4. reconstructs the integer row combination and verifies its three zero
   polynomial coefficients and its 52 positive remaining terms.

Both pass. They still share the upstream native menu and archive-key code;
this is a separate certificate calculation, not an independently implemented
semantics or an external referee review.

Two negative controls locate the obstruction:

- Uniform positive weights within each row can normalize to a positive
  quadratic q, but fail all 148 tested spectator identifications. Row
  normalization alone is not impossible.
- Before spectator identification, the row combination has coefficients
  of both signs. A nonquadratic q(n)=2^n leaves RHS 25 rather than zero.
  This is a dependency control, not an available escape under the unchanged
  native contract, which already forces the quadratic.

## 8. Programme consequence and next decision

The invariant-family search for this **unchanged full-support scalar native
contract is closed negatively**. Another finite allocation repair cannot
yield the missing infinite model. The previous wide normalizer theorem has
done its intended job: it turns a difficult extension search into an exact
obstruction to realization.

Do not promote this to a failure of the full decorated/quantum programme.
The proof does not cover quantum operator-valued growth in general, different
spectator contracts, different admissible menus, or separately formulated
support restrictions. None is adopted here.

One assumption deserving particular physical scrutiny is treating disjoint
input versions as scalar spectators even when the two crossed births use
different outputs of the **same two owners**. Such births commute in the
current native semantics, but commutation does not itself imply the scalar
spectator-odds equation. That equation preserves relative odds among untouched
alternatives; it permits a nontrivial common chi rescaling and does not demand
unchanged absolute probabilities or ordinary statistical factorization.
The proof shows the current combination of assumptions is inconsistent;
it does not identify a unique axiom to discard.

The next task should be an independent referee audit of the short proof and
its dependency on the wide normalizer, followed by an explicit assumption
decision. Do not silently remove joins, assign zero weights, change the
spectator definition, or introduce a nonquadratic clock to keep the search
running. No model change is authorized by this negative result alone.

## Premortem and reproduction

| Check | Status for scoped result | Finding |
|---|---|---|
| 1. Analytical first | CLEAN | A retaining rectangle and four diamonds give the contradiction before any optimization. |
| 2. Observable defined | CLEAN | R is the derived rescaling of complete native action probabilities; all contexts stay wide. |
| 3. Assumptions visible | CLEAN | No archive-blind, equal-weight, local-rate, or narrow-front assumption is added; the wide theorem is an explicit dependency. |
| 4. Algorithm artifact | CLEAN | A separate checker reconstructs the exact positive-zero certificate from native contexts. |
| 5. Scope and size | CLEAN | The exclusion concerns the named full-support scalar contract, with a proved finite upper bound rather than a simulated horizon. |
| 6. Alternative explanation | CLEAN | Positive normalized rows exist without the spectator identifications; the contradiction is their joint algebra. |
| 7. Falsifier | CLEAN | An unlicensed comparison, nonzero polynomial RHS, incorrect cancellation, or failure of the analytic wide lemma defeats the respective step. |

All seven checks pass for this conditional scope. The premortem prevents
mistaking a rate-ansatz failure for a model obstruction, or a model obstruction
for a universal CST/QG no-go. The documentation keeps the finite certificate,
analytic dependency, and physical interpretation separate.

```text
python working/support_frontier_crossed_join_gate.py
python working/verify_frontier_crossed_join_certificate.py
```

## Follow-up: fresh analytic and independent-semantics audit

The [referee audit](frontier_crossed_join_referee_audit.md) finds no mathematical
error in the proof or depth bound. A fresh-context assistant referee checked
the analytic dependencies; a new standard-library-only implementation of
native ancestry, ownership, menus and canonicalization independently confirms
all 148 comparisons and the 52-term positive-zero certificate. The audit also
clarifies relative-odds invariance versus ordinary statistical independence.
This is stronger internal verification, not external peer review. No model
assumption, certificate, or earlier witness is changed.
