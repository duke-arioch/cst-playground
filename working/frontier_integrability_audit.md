# Frontier propagation: two compatibility conditions are inherited

## Result and scope

At the existing fifth-grade horizon, **every positive fourth-grade boundary
table satisfying the earlier scalar spectator and normalization equations
passes the ratio-loop and rigid-core normalization tests**, with the saved
grades zero through three held fixed. This is an exact symbolic result over
a continuous family, not a perturbation scan or another optimized witness.

There are two separate statements:

1. Earlier spectator equations alone make every new ratio loop consistent.
2. Adding earlier normalization makes all sixteen rigid parents demand the
   same amplitude for their shared successor component.

Neither condition adds an equation to the valid fourth-grade boundary
family. This explains why the previous boundary perturbations kept passing.
It does **not** establish positive completion of every boundary, propagation
at arbitrary depth, a selected state, or quantum-gravitational dynamics.

The model remains the native T/S/Kc/Ki/F scalar occurrence contract, with
unit primitive weights, full operation-marked archives, and the prepared
boundary fixed pointwise. No join is removed. Earlier quantum maps are not
recertified here, and the scalar spectator contract is not promoted to
general Bell causality or operational no-signalling.

[Executable audit](support_frontier_integrability_gate.py),
[certificate](support_frontier_integrability_gate.json), and
[preceding structural theorem](frontier_rigidity_structure_theorem.md).

## Analytical setup before computation

Use the same connected prepared boundary and the same endpoint graph:
grades zero through five have 1, 6, 37, 238, 1691 and 13592 endpoints.
The saved grades zero through three are fixed. At grade four, all earlier
spectator equations are positive ratio equations. Solving them gives

```text
H4(x) = s_x z_component(x),       s_x > 0, z_j > 0.
```

The factors s_x depend only on the saved third-grade table. There are 1110
independent component coordinates z_j before imposing normalization. These
coordinates are formal variables, not numerical fourth-grade data.

Earlier normalization is the affine system

```text
R_P(z) = sum_{x successor of P} s_x z_component(x) - H3(P) = 0.
```

Its 238 rows have exact rank 238. The saved strictly positive solution proves
that the positive part has nonempty relative interior. Thus its dimension
is 1110 - 238 = 872. These are degrees of freedom of this finite boundary
slice, not a count of independent infinite cosmological states.

## Ratio integrability without new boundary restrictions

A fifth-grade spectator edge u -> v carries

```text
H5(v)/H5(u) = H4(X_b)/H4(X_a).
```

Substitution of the formal fourth-grade coordinates makes each edge ratio
a positive rational coefficient times a Laurent monomial in z. Breadth-first
traversal assigns a monomial scale f_u(z) to each new endpoint. On every
closing edge, the proposed and assigned monomials agree exactly: the
coefficient quotient is one and every exponent difference is zero.

This verifies all loop constraints, since a spanning forest and its closing
edges generate the cycle relations. The 11854 generating edges give 7502
components. As a separate coverage check, the script reconstructs and checks
all 51918 pairwise spectator comparisons, not just the generating stars.

No fourth-grade normalization equation is used in this result. It holds
for every positive assignment of the 1110 component variables. The previous
numeric fourth-grade witness is used only afterward as an evaluation check.

## Shared-parent normalization is also inherited

Exactly sixteen fourth-grade parents have no private successor component.
They are exactly the three-maximal-new-event parents from the preceding
gate, and all their successors lie in one common ratio component C_star.
For a parent Y in this core define

```text
H5(u) = f_u(z) Z_star,           u in C_star,
E_Y(z) = sum_{u successor of Y} f_u(z) / H4(Y).
```

Its normalized row asks for E_Y(z) Z_star = 1. Compatibility is the equality
of all sixteen E_Y. Choose core parent index 1401 as the reference. Each of
the fifteen differences has the same positive monomial denominator z_0 z_16
in the script's coordinates. After clearing that denominator, each numerator
is **linear**, with 25 to 48 terms, and is an exact linear combination of
four or six earlier normalization rows.

For example, for the next core parent, index 1406:

```text
z_0 z_16 (E_1406 - E_1401)
    = -R_181 - (9/10) R_172 + R_185 + (9/10) R_176.
```

The indices refer to the sorted fast-key level arrays in the executable,
not birth-time observables. The certificate records all fifteen combinations.
The script checks them twice: polynomial substitution gives zero remainders,
and reconstructing the numerators directly from the original rows gives
exact equality. No floating-point solve enters these tests.

For valid earlier data all R_P vanish, so the sixteen requirements agree.
Their common E is positive because it is a sum of positive terms divided
by positive H4. Hence Z_star = 1/E consistently and positively assigns the
whole rigid component. This does not establish that its contributions fit
inside every non-core parent's normalization budget.

## Controls and reproducibility

Ten checks pass. In addition to the identities:

- Dropping the old spectator equations and assigning a distinct formal
  variable to each fourth-grade endpoint yields 5498 directed symbolic
  conflicts. Connectivity alone is insufficient.
- Retaining old spectator equations but setting z_j = j+1 violates all 238
  old normalization rows and yields sixteen distinct core coefficients.
  The normalization identities genuinely use the earlier harmonic contract.
- Both the original and the previously certified altered boundary reproduce
  the exact numeric fifth-grade scales. Both give a common core coefficient
  6700320 with the present root-scale convention; that coordinate value is
  not a coupling and differs from a minimum-normalized component convention.
- Prior endpoint-index hashes match. The original and altered source data
  are read-only and their hashes are recorded, together with the new script
  hash and terminal ordering hash.

The deliberately invalid controls are not counterexamples to extension of
valid earlier data. Exact arithmetic certifies these algebraic tests; it
does not constitute an independent review of all imported archive-building
code. Canonicalization and menu correctness inherit the earlier audits.

Run from the project root:

```text
python working/support_frontier_integrability_gate.py
```

The run regenerates only its own JSON certificate. The environment used
Python 3.11; imported earlier modules also require NumPy, SciPy and SymPy.

## What remains: an exact positive-budget criterion

There are 7409 private components and 93 shared components. Only C_star is
fixed by the rigid core; the other 92 shared amplitudes remain adjustable.
Every non-core parent has at least one private component. Consequently, at
this finite graph, positive completion is equivalent to the following strict
budget inequalities for non-core parents:

```text
B_Y(z) = H4(Y) - (1/E(z)) sum_{u successor of Y, u in C_star} f_u(z) > 0.
```

Necessity: all other successor components need strictly positive weight.
Sufficiency: if all budgets are positive, assign the other 92 shared
components a common sufficiently small positive amplitude. There are only
finitely many rows, so their contributions can fit strictly inside every
budget. Distribute each row's remaining positive weight among its private
components. Those components occur in no other row. This solves all rows
while retaining the already satisfied spectator ratios.

Only 1188 non-core parents meet C_star; for the others B_Y=H4(Y)>0 already.
**Whether the 1188 strict inequalities follow from valid earlier data is
not tested or proved in this round.** This is the next focused question:
reduce their signs using the same earlier equations, seeking either a
positive decomposition or a valid earlier boundary with a violated budget.
No deeper horizon or new physical axiom is needed to pose that test.

The separate all-depth propagation theorem remains open even if the finite
budget test succeeds. The preceding all-size successor-connectivity theorem
and the present fixed-horizon algebraic identities must not be conflated.

## Premortem and claim ledger

| Check | Status | Finding |
|---|---|---|
| Analytical first | CLEAN | Formal monomial loops and affine identities are checked before any larger simulation. |
| Observable | CLEAN | The target is explicitly algebraic compatibility of marked scalar histories, not a physical observable claim. |
| Assumptions | CLEAN within declared scope | Native menu, fixed preparation, unit weights and fixed grades zero through three are inherited; no new rule is introduced. |
| Algorithm artifact | CLEAN within audit | Exact rational identities and reconstructed row certificates replace numerical feasibility tolerances. |
| Scale | CLEAN | The quantified family is the 872-dimensional finite boundary slice, not arbitrary depth. |
| Alternative explanation | CLEAN | The apparent new equalities are consequences of existing equations, not evidence of state selection. |
| Falsifier | CLEAN | A nontrivial loop monomial or nonzero normalization remainder would reject the corresponding implication. |

All seven checks are clean for this scoped algebraic question. The premortem
keeps any physics or infinite-extension interpretation outside the claim.

| Claim | Status | Certificate or remaining test |
|---|---|---|
| Grade-four odds imply grade-five ratio integrability | Exact on the fixed finite family | All formal loops and 51918 pair comparisons |
| Earlier harmonic rows imply rigid-core normalization compatibility | Exact on the same family | Fifteen explicit earlier-row combinations |
| No additional equality restriction from these two tests | Derived on that family | 872-dimensional positive affine slice retained |
| Every valid boundary has positive fifth-grade completion | Open | 1188 strict residual-budget inequalities |
| The same implication holds at arbitrary depth | Open | Requires an all-size propagation proof |
| A state, quantum growth law or geometry is selected | Not established | No such claim is made |

## Follow-up: the positive-budget test

[The subsequent audit](frontier_positive_budget_audit.md) rejects universal
positive extension with an exact strictly positive earlier-valid boundary.
One non-core row's forced contribution is 5820851/5764608 of its available
weight. All ratio/core equalities still pass. Both old successful boundaries
retain positive budgets. All 1188 budget conditions have exact affine
numerators modulo the earlier equations, describing a proper nonempty open
polyhedral admissibility region in the same 872-dimensional boundary slice.
Thus the remaining obstruction was genuine positivity, not another equality.

At the next horizon, the
[reserved-slack audit](frontier_reserved_slack_audit.md) finds an additional
core equality obstruction for the original saved fourth-grade boundary,
independent of every positive fifth-grade choice. The equality inheritance
proved in this document is therefore genuinely stage-specific and cannot
serve as an all-depth induction hypothesis.
