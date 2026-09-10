# Sixth-budget freedom: the repaired fourth table is still excluded

**Follow-up:** the [joint earlier-state audit](frontier_joint_earlier_audit.md)
constructs a different fourth table and a fifth allocation admitting 123141
positive sixth-grade endpoint weights. Every harmonic and spectator equation
is verified exactly. The fixed-table exclusion below remains valid; the
new result changes the earlier table and solves its conditions jointly.

## Result

**No positive fifth-grade allocation above the repaired fourth-grade table
can have a nonnegative sixth-grade extension.** The remaining failure is
not removable by reallocating fifth-grade weight.

One fifth-grade parent, index 1831 in the saved full-archive ordering, is
forced to allocate 1241/1206 of its weight to a single sixth-grade ratio
component. This leaves -35/1206, about -2.90%, before paying any other
successors. The ratio is independent of every fifth-grade choice compatible
with the repaired fourth table.

This excludes that particular earlier boundary, not the native growth menu
or the whole programme. It does not retract the valid positive fifth-grade
models already constructed. No sixth-grade model is claimed.

[Script](support_frontier_sixth_budget_freedom_gate.py) and
[exact census, identities and controls](support_frontier_sixth_budget_freedom_gate.json).
The earlier repair is documented in the
[backward-compatibility audit](frontier_backward_compatibility_audit.md).

## What was held fixed

The source is the same connected prepared boundary. The T/S/Kc/Ki/F menu,
unit primitive weights, full operation-marked archive and scalar spectator
odds are unchanged. Grades zero through three retain their original saved
values. Grade four is exactly the repaired table satisfying
z_41=z_203=(4/9)z_16, not the original excluded fourth table.

All 7502 fifth-grade ratio-component coordinates y remain free and positive:

```text
H5(x) = s5_x y_component(x).
R_P(y) = sum_{x successor of P} H5(x) - H4(P) = 0.
```

The normalization equations have rank 1676. Their strictly positive affine
family therefore has dimension 5826; the existing fifth-grade witness
establishes that this family is nonempty. These are component coordinates,
not decorations, event species or physical coupling constants.

## Why looking only at the worst failed row was insufficient

The preceding constructed witness had 148 failed budgets. Its most overfull
row was parent 512. With y left symbolic, that row's cleared budget reduces
to

```text
-7/1861200 + (981/10) y_357.
```

That expression is adjustable. It is not an obstruction to the whole
fifth-grade family. Consequently the gate examined every affected budget
instead of trying to repair only the largest observed violation.

The census found:

| Item | Exact result |
|---|---:|
| Sixth-grade endpoints | 123141 |
| Sixth-grade ratio generators | 143306 |
| Symbolic ratio-loop residuals | 0 |
| Core rows | 440 |
| Forced components | 2 |
| Non-core rows touching a forced component | 11456 |
| Constant reduced budget numerators | 3546 |
| Nonconstant affine reduced budget numerators | 7910 |
| Negative constant rows | 32 |

All 440 core equalities hold throughout this fifth-grade family, not just
at the previously constructed point. Their original-row identities are
stored and directly reconstructed by the verifier. Thus the earlier
equality repair genuinely survives fifth-grade variation. Positivity is
what fails.

The 3546 constant numerators comprise 3514 positive and 32 negative ones;
there are no zero constants. The negative rows have five distinct constant
values. A single one suffices to exclude the fixed earlier table.

## The short exact obstruction

Let C be sixth-grade component 43. For a fifth-grade parent P define

```text
E_P(y) = sum_{x successor of P, x in C} f6_x(y) / H5(P),
```

where H6(x)=f6_x(y) A_C on this ratio component. Parent 311 is a core row:
all of its successors lie in C. Therefore its normalization forces
A_C=1/E_311. Put M=y_0 y_10, which is strictly positive.

Two exact identities, modulo the existing fifth-grade normalization rows,
give

```text
M E_311 = 67/930600,
67/930600 - M E_1831 = -7/3350160.
```

The first identity is reconstructed using four original normalization rows;
the second uses three. The certificate contains the raw affine polynomials
and rational row multipliers, not just their reduced values. Verification
rebuilds the polynomials from the ratio graph and separately sums those
original rows to reproduce them.

Explicitly, with R_i the harmonic residual at fourth-grade parent index i:

```text
M E_311 - 67/930600
  = (81/100)(R_1585 + R_17) + (9/10)R_16 - (837/940)R_1401,

67/930600 - M E_1831 + 7/3350160
  = -(9/10)(R_467 + R_227) + (42/1175)R_1401.
```

These use six distinct earlier rows in total. Their indices refer to the
saved endpoint ordering, not physical event labels.

Consequently the fraction of parent 1831's weight already demanded by C is

```text
E_1831 / E_311
  = 1 + (7/3350160)/(67/930600)
  = 1241/1206 > 1.
```

Every other successor contribution must be nonnegative. None can cancel
this overcommitment. Hence there is no nonnegative sixth extension of any
strictly positive fifth table above this fixed repaired fourth table.

This argument uses positivity of the fifth coordinates when dividing by
M and H5(P). It does not classify zero-support fifth boundaries.

## Controls and reproducibility

The saved reserve-half fifth table and a separately constructed
reserve-quarter fifth table are distinct and strictly positive. The
verifier checks every earlier harmonic equation and all spectator ratio
generators at grades two through five for both tables. Grade one has no
two-birth spectator square.

For each table the verifier rebuilds the sixth ratio factors numerically
using exact rational arithmetic, independently of the symbolic reduction.
Both give the same forced mass 1241/1206 at parent 1831. No optimizer,
floating-point tolerance, Monte Carlo sampling or seventh-grade graph is
used. Both earlier source files are hashed and checked unchanged.

From the project root:

```text
python working/support_frontier_sixth_budget_freedom_gate.py
python working/support_frontier_sixth_budget_freedom_gate.py --certify
python working/support_frontier_sixth_budget_freedom_gate.py --verify
```

The first command recomputes the whole symbolic census; the second derives
the short obstruction and verifies it; the third replays the saved identities
and both numerical controls without redoing the census. The optional
`--construct` diagnostic tests the line between reserve-half and
reserve-quarter allocations. It stops at the constant negative inequality;
its line failure is not used as the proof of full-family exclusion.

Python 3.11 and the imported project modules' dependencies are used. Native
archive construction and action semantics remain inherited from the shared
builders, not independently reimplemented here.

## Interpretation and next decision

The result distinguishes two issues which the prior numerical test could
not: its worst row could change with the allocation, but other rows cannot.
The repaired fourth table clears the sixth equality requirements and still
fails a necessary earlier-state positivity condition.

Further fifth-grade allocation searches over this table should stop. So
should deeper enumeration from it. The next useful bounded question is
whether the earlier fourth-grade variables can satisfy the backward-traced
equalities and budget inequalities **together**, with grades zero through
three fixed. Start from the short new obstruction rather than introducing
another arbitrary earlier fixture. That joint feasibility problem is open;
we have not shown that the earlier fixed grades themselves are incompatible.

This is finite scalar boundary compatibility. It neither establishes an
all-depth growth law nor derives quantum operators, observer dynamics,
topology or geometry. No new physical rule has been adopted.

## Premortem

| Check | Status | Note |
|---|---|---|
| 1. Analytical test first | CLEAN | The full-family exclusion is a pair of rational row identities, not a failed numerical search. |
| 2. Observable well-defined | CLEAN | The target is finite scalar extension feasibility, not a spacetime observable. |
| 3. Smuggled assumptions | CLEAN | The repaired earlier table and the existing scalar contract are explicit fixed inputs. |
| 4. Physical vs artifact | CLEAN | All fifth-coordinate choices are covered algebraically; two distinct exact allocations provide controls. |
| 5. Effect size | CLEAN | The unavoidable overcommitment is exactly 35/1206, with no sampling error. |
| 6. Simplest alternative | CLEAN | A bad fifth allocation cannot explain the invariant excess; a bad earlier boundary can. |
| 7. Falsifiability | CLEAN | A failed original-row identity or a different exact mass for any admissible positive fifth table defeats the exclusion. |

All seven checks are clean for this scoped conclusion. The premortem stops
allocation tuning at the analytical obstruction. Documentation keeps the
excluded boundary distinct from the still-open existence of other boundaries.
