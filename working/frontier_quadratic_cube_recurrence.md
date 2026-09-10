# Quadratic normalization on independent-birth cubes

## Result and boundary of the result

There is an explicit local recurrence, derived from the existing native
unary/binary menu and scalar spectator contract:

```text
chi_next = 1 / (3 - 3 chi_1 + chi_0 chi_1).
```

Here chi_0 and chi_1 are consecutive square factors on an independent-birth
cube, not arbitrary consecutive times in a realized history. The next factor
is the one required to normalize the row at the top of a three-birth cube.
The same recurrence applies to successive ranks of a larger such cube.

After removing spectator rescaling, the total action weight is quadratic
in cube rank. This is an all-size local theorem under the hypotheses below,
not a polynomial fit. Exact checks reproduce all 12332 outgoing probabilities
at the 456 saved three-maximum parents, and verify the quadratic extrapolation
at 80 four-maximum sixth-grade parents without constructing seventh endpoints.

**The recurrence does not yet define an infinite process.** Different cubes
can require incompatible values for the same shared factor. The old failed
fixture gives an exact example; the repaired fixture resolves that example
by making its two recurrence inputs agree. Outside-row budgets also remain
necessary. The global problem is compatibility of these local recurrences
and budgets, not evaluation of one recurrence in isolation.

[Exact certificate](support_frontier_quadratic_cube_gate.json),
[executable](support_frontier_quadratic_cube_gate.py), and
[preceding load-transfer formulation](frontier_load_transfer.md).

## 1. Hypotheses and cube coordinates

Keep the unit-weight T/S/Kc/Ki/F menu, positive scalar H, harmonic normalization,
full operation-marked archives, and the prepared boundary fixed pointwise.
The argument uses both input arity at most two and the actual native enabling
rules: an action's availability is determined by its input versions and their
owners' relation. Arbitrary global enabling guards are not covered.

Let P have m>=3 removable new maxima. Removing all of them gives X. Their
births a_1,...,a_m were independent at X. Reappend any subset S to obtain X_S;
these states form the maximal-deletion cube. All proper vertices and their
outgoing rows lie within the supplied prefix through P's grade. No outgoing
row at P is assumed when predicting its requirement.

The square–cube theorem implies that chi_(X_S) is the same for all subsets
of size r whenever 0<=r<=m-2. Indeed, adjacent r-subsets are joined using
an independent triple over their (r-1)-subset intersection; the corresponding
subset graph is connected. Write that common factor chi_r.

Define the inverse rescalings

```text
q_0 = 1,
q_(r+1) = q_r/chi_r,       0 <= r <= m-2.
```

All these quantities are positive. At a proper vertex X_S of rank r, rescale
the known transition probabilities by q_r:

```text
R_S(b) = q_r p(b | X_S).
```

For a cube birth a_i disjoint from b, the spectator identity gives
p(b|X_(S+i))=chi_r p(b|X_S). Hence R_(S+i)(b)=R_S(b).
The rescaled rate is unchanged by independent spectator toggles.

## 2. Why the total rescaled weight has degree at most two

Identify a prospective action by its kind and fully provenanced input
versions, including the structural signatures of their owners. Token text
alone is insufficient: transport can leave the token name unchanged while
changing its owner/version.

Across this cube, any one input version is either unaffected, is present
only before one selected birth, or is present only after one selected birth.
Selected births cannot consume one another's outputs. A prospective native
action has at most two inputs, so its availability depends on at most two
cube bits. The fixed input owners determine whether Kc, Ki, or F is enabled;
spectator toggles cannot change their relation.

For a given prospective action, the proper cube vertices at which it is
enabled are connected by toggling unrelated births (or consist of one vertex).
The spectator identity therefore assigns it a common rescaled rate R(b)>0.
Every action at the top also occurs at some proper vertex: at most two of
the m>=3 selected births can affect its inputs. Thus no unknown top-only
rate is needed.

Extend each R(b) by zero where that prospective action is unavailable. Its
availability indicator is a function of at most two Boolean variables, so
it has multilinear degree at most two. The total

```text
Q(S) = sum over enabled b at X_S of R(b)
```

also has degree at most two. At every proper vertex, normalization gives
Q(S)=q_|S|. The values at the empty set, all singletons, and all pairs fix
the degree-two polynomial completely. They give

```text
q(r) = 1 + r (q_1 - 1)
         + binomial(r,2) (q_2 - 2 q_1 + 1),
Q(S) = q(|S|), including the top.
```

This is the origin of the quadratic law: unary/binary availability and
spectator-compatible rates, not an assumption of a quadratic growth law.
The top value q(m) is positive because it is a sum of inherited positive
rates. Polynomial coefficients need not all be positive in general.

## 3. The normalized top row and recurrence

Every top action has a known R(b), so the unique locally required row is

```text
p(b | P) = R(b)/q(m).
```

Deleting any eligible old maximum gives
p(b|P without c)=R(b)/q_(m-1). Therefore the common top rescaling demand is

```text
chi_(m-1) = q_(m-1)/q(m),
L_P = q(m)/q_(m-1).
```

The latter is exactly the transferred load in the preceding report. Thus the
quadratic polynomial supplies a recurrence for that load, not a replacement
normalization convention.

On a three-birth cube, q_1=1/chi_0 and q_2=1/(chi_0 chi_1). Quadraticity gives

```text
q_3 = 3 q_2 - 3 q_1 + q_0,
chi_2 = q_2/q_3
      = 1/(3 - 3 chi_1 + chi_0 chi_1).
```

For a larger cube, the third finite differences of q vanish and the same
formula applies to consecutive ranks. This is not a global rank-only law:
different cube bases can have different coefficients, and a realized birth
sequence generally is not a sequence of independent cube toggles.

## 4. Exact tests and a local next-layer prediction

The verifier rebuilds the already available graph through six and rechecks
all saved positive-prefix equations. It replays every vertex of each tested
maximal-deletion cube, distinguishes input versions by owner provenance,
checks radial chi, checks constant rescaled action rates, and checks the
at-most-two-bit dependence of every prospective action's availability.

| Top grade | Maxima per cube | Cubes tested | Top outgoing probabilities available? |
|---|---:|---:|---|
| 4 | 3 | 16 | Yes, all checked against H5 |
| 5 | 3 | 440 | Yes, all checked against H6 |
| 6 | 4 | 80 | No H7 supplied; direct deleted-context loads checked |

The first two rows verify 12332 individual probabilities exactly. The third
row does not construct any seventh-grade endpoint or claim a consistent
seventh layer. It computes necessary local demands from existing sixth data.
The sixth scan selects all four-or-more-maximum parents; it is not an audit
of every sixth-grade core or its cross-context compatibility.

For one overlapping sequence in the saved fixture, the local polynomial is

```text
q(r) = 1 + (8735/162) r + (43351/810) binomial(r,2).
```

Its consecutive factors are

```text
162/8897, 44485/131511, 43837/87296,
then the local demand 8184/13613.
```

The final number is checked against the direct deletion load 13613/8184 at
sixth parent 116562, which has four maxima and 68 enabled actions. It is a
necessary local normalization value, not an assigned global seventh weight.
Positivity of this polynomial outside the physically available cube would
not establish the existence of larger cubes or indefinite growth.

## 5. What the old conflict means in these coordinates

The previously valid original fifth prefix fails sixth compatibility. Two
of its three-maximum parents, 311 and 12578, demand the same shared sixth
component, but the new local recurrence gives:

| Parent | chi_0 | chi_1 | Required chi_2 |
|---|---|---|---|
| 311 | 2/11 | 55/141 | 141/268 |
| 12578 | 9/22 | 55/141 | 94/187 |

Both local cubes satisfy all proper normalization and spectator equations.
Both top demands are positive. They are nevertheless unequal, so there is
no global assignment satisfying both. The audit also verifies that their
ratio matches the discrepancy in the independent original ratio-component
scale convention. This is the known failure rederived, not a second failure
of the repaired state.

The recurrence makes the backward restriction transparent. For two cubes,
agreement of their next demands requires

```text
chi_1 (3-chi_0) = chi'_1 (3-chi'_0).
```

If chi_1=chi'_1>0, this is equivalent to chi_0=chi'_0. The old pair had the
same intermediate factor but different earlier factors: the incompatibility
was already present in those earlier inputs. Reserving more terminal slack
could not fix it.

In the repaired fixture, both cubes instead have

```text
chi_0 = 162/8897,
chi_1 = 44485/131511,
chi_2 = 43837/87296.
```

Their complete saved outgoing rows also pass. The audit verifies this
specific pair; the existing sixth certificate supplies the full finite
compatibility claim. No all-depth sufficiency is inferred from repairing it.

## 6. Programme consequence

We now have an explicit local recursive law for the required scalar
normalization factors. This improves on merely knowing that the next-layer
conditions have bounded algebraic degree. It also expresses one of the
previous complicated normalization conflicts as incompatible recurrence inputs.

The missing invariant family must do two things at once:

1. make these local recurrences agree whenever different cubes refer to the
   same shared factor, at every depth;
2. keep positive residual budgets on the one- and two-maximum rows.

Neither is supplied by iterating the displayed scalar recurrence on a single
sequence. Those narrow rows include genuine allocation freedom and native
joins, and cannot be removed to obtain an easier theorem. The relevant next
question is whether a compatible family of cube coefficients plus narrow-row
allocations can be defined recursively. A universal polynomial in total event
count would be an additional ansatz, not the result proved here.

No additional event type, charge law, observer mechanism, global time,
physical coupling, continuum limit, or geometry is introduced. No novelty
claim relative to the literature is made. This is a structural result inside
the exploratory native scalar model, not a theorem about arbitrary CST/CSG
or the full quantum programme.

## Reproduction and premortem

From the project root:

```text
python working/support_frontier_quadratic_cube_gate.py
```

The script uses exact rational arithmetic, hashes and preserves both source
certificates, and writes only its own small certificate. Native graph keys,
menu semantics, and maximal-deletion closure are inherited; the audit checks
replayed cube states and full input provenance rather than silently replacing
them with unmarked causal sets.

| Check | Status for scoped conclusion | Finding |
|---|---|---|
| 1. Analytical test first | CLEAN | Degree-two availability gives the recurrence before numerical fitting. |
| 2. Observable defined | CLEAN | q is a cube-relative inverse rescaling; chi retains its earlier conditional-probability meaning. |
| 3. Assumptions | CLEAN | Native enabling, two-input arity, positive scalar odds and full archives are explicit. |
| 4. Algorithm artifact | CLEAN | Exact probabilities and independent deletion loads agree with the polynomial, without a fitted coefficient. |
| 5. Scale | CLEAN | Counts and a local next demand are reported; no large-depth or continuum extrapolation is made. |
| 6. Simplest alternative | CLEAN | A valid old prefix obeys the local recurrence but fails cross-cube agreement, excluding local recurrence as a global existence proof. |
| 7. Falsifier | CLEAN | A prospective action depending on three cube bits, varying rescaled rate, or nonquadratic total would defeat the proof's respective premise. |

All final scoped checks are clean. The premortem prevents promotion from
local recursive normalization to a recursively preserved global state family.

## Follow-up: overlap products

[The overlap-product audit](frontier_overlap_product_compatibility.md) rewrites
each core load as 3-d_P H(P), with d_P fixed by older data. Core agreement is
then a weighted equality network in the current ratio coordinates. The old
conflict becomes unequal coefficients multiplying one positive coordinate.
For repaired H4, the entire positive normalized spectator-compatible fifth
family passes sixth core agreement, while its narrow budgets still restrict
which allocations extend. No all-depth closure is claimed.
