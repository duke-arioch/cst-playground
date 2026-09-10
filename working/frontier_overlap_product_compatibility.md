# Overlap products: separating older-state conflicts from allocation budgets

## Outcome

For the native scalar model, each core parent's next normalization load has
the form

```text
L_P = 3 - d_P H(P),
```

where d_P uses only data strictly below P. This is an all-size consequence
of the local three-birth recurrence on valid positive prefixes. Hence core
parents sharing a next square factor must have equal products d_P H(P).

Writing the latest ratio-compatible layer as H(P)=s_P z_j turns those
conditions into **weighted equalities between positive component coordinates**:

```text
a_P z_j = a_Q z_k,       a_P=d_P s_P.
```

The coefficient data are fixed by the older prefix. Signs, zeros, self-loops,
and products around cycles classify the positive solutions of this core
equality subsystem. Latest-layer normalization and narrow-front budgets
must still be imposed; the subsystem is not a growth law by itself.

The finite audit has two useful conclusions:

1. The old failed fixture requires 7365600 z_10=6771600 z_10 with z_10>0.
   This immediately excludes every positive latest allocation over that
   older fixture, reproducing the earlier obstruction without a long
   elimination identity.
2. With the repaired H4 fixed, **every positive normalized spectator-compatible
   H5 passes all sixth core agreements**, not just the saved allocation.
   The 424+16 core rows reduce to two individually unconstrained positive
   component scales. Narrow budgets remain genuine restrictions: the saved
   pre-reallocation H5 fails 24 and the final H5 passes all of them.

No seventh-grade graph or infinite positive process is constructed.

[Exact audit](support_frontier_overlap_product_gate.json),
[script](support_frontier_overlap_product_gate.py),
[local recurrence](frontier_quadratic_cube_recurrence.md), and
[transferred budgets](frontier_load_transfer.md).

## 1. Deriving the coefficient from older data

Keep the native unit-weight T/S/Kc/Ki/F menu, full operation-marked archives,
strictly positive H, harmonic normalization and scalar spectator equations.
The prepared boundary remains fixed. Let P be at grade n-1 and have at least
three removable new maxima. Select any three of them, a,b,c, and put
X=P without a,b,c. Other maxima, if present, remain in X.

Use the three-birth cube over X. Set

```text
alpha = H(X) H(X_ab) / [H(X_a) H(X_b)],
k     = H(X_a) / [H(X_ab) H(X_ac)],
beta  = k H(P).
```

Alpha is its first square factor and beta the common factor at its one-birth
vertices. All entries in alpha and k lie at grades at most n-2. Thus they
are fixed when the current H at n-1 is varied with its older prefix held fixed.

The preceding recurrence gives

```text
L_P = 3 - 3 beta + alpha beta
    = 3 - (3-alpha) k H(P).
```

Therefore d_P=(3-alpha)k has the claimed older-data dependence. This identity
uses proper-cube normalization. It is not an identity for arbitrary
unconstrained assignments of H values.

Different choices of a,b,c give the same load because the inherited rate for
each action is independent of which untouched maximum is deleted. Since
H(P)>0, they also give the same d_P on a valid prefix. The finite audit checks
all four choices at every one of the 80 four-maximum sixth parents: 320
three-birth subcubes, using no seventh endpoint.

There is no general assumption d_P>0. If alpha>3 it is negative; if alpha=3
it is zero. The observed audit coefficients are positive, but the general
classification retains both other cases. On a valid positive prefix L_P>0
follows from its direct sum of positive inherited rates.

## 2. The core agreement problem is a weighted equality network

With H through n-2 fixed, solve the current n-1 spectator ratios as
H(P)=s_P z_j(P), where s_P>0 is an older-data factor and z_j>0 is the free
scale of its current ratio component. The preceding square–cube theorem
justifies this parameterization of the ratio subsystem.

All core parents in a next shared component C must demand the same load.
Equivalently,

```text
J_C = a_P z_j(P)  for every core P in C,
a_P = d_P s_P,
chi_C = 1/(3-J_C).
```

For the product equalities alone, the exact positive-solution criterion is:

- A group with all a_P zero imposes no coordinate restriction and has J_C=0.
- A group mixing zero and nonzero a_P is impossible with strictly positive z.
- Nonzero a_P within a group must have one sign.
- Each pair gives a positive ratio z_k/z_j=a_P/a_Q. Products of these ratios
  around every cycle, including self-loops, must equal one.

Necessity is immediate. Conversely, choose one positive scale in each
connected component of this ratio network and transport it along edges.
The cycle condition makes the result path-independent and positive, giving
all positive solutions of this subsystem. Coordinates not involved in a
nontrivial equality retain their freedom.

This construction does **not** impose the current harmonic rows or outside
budgets. Nor does it guarantee the resulting candidate values obey L_C>0
before the valid-prefix conditions are imposed. It must be intersected with
those conditions; it is not sufficient for full normalized growth.

### What the network diagnoses

If two rows use the same coordinate j but different coefficients a_P,a_Q,
the equation (a_P-a_Q)z_j=0 cannot be repaired by changing positive z_j.
Only changing older coefficient data (or leaving strict full support) can
remove this particular obstruction.

If the coordinates differ, their equality can instead constrain their ratio.
Whether such a ratio can be realized together with the harmonic rows and
budgets is a separate question. No claim is made that all future native
groups have only one current coordinate.

## 3. Full finite core census

The audit rechecks all saved prefix equations, reconstructs current and next
ratio components, computes d_P from three-birth cubes, and compares
3-d_P H(P) with direct deleted-context load sums.

| Target layer | Next core component | Core rows | Current ratio component(s) | Repaired coefficient agreement |
|---|---:|---:|---|---|
| 5 | 10 | 16 | 16 | All equal |
| 6 | 43 | 424 | 10 | All equal |
| 6 | 3759 | 16 | 485 | All equal |

Indices refer to the original ratio-graph ordering used by this executable,
not to the alternative square-component indices in the previous report.

In each group all rows use one current coordinate. With the older data fixed,
the coefficients s_P and d_P are fixed too. Exact equality of all their a_P
therefore proves core agreement for the entire positive current-layer family,
subject to the existing harmonic/spectator equations. This is a finite-horizon
universal statement, not merely testing the saved numerical point.

For repaired H4, the two sixth groups have products

```text
J_43   = 44215/43837,
J_3759 = 6615156003/281127338555
```

at the final saved H5. Their values are state-dependent. The core subsystem
does not fix either of its two current coordinate scales; any restrictions
on those scales arise elsewhere, including current normalization and budgets.
This single-coordinate incidence is a census fact through six, not an
all-depth theorem.

## 4. The old failure as a self-loop contradiction

The verifier separately loads and validates the original fifth prefix.
Within its sixth component 43, the 424 core rows have two coefficient values:
6771600 and 7365600. Both multiply the same positive current coordinate z_10.
Parents 311 and 12578 give the representative conflict:

```text
7365600 z_10 = 6771600 z_10,
z_10 > 0.
```

At the original saved value z_10=1/6700320, the products are respectively
155/141 and 95/94. Hence the loads are 268/141 and 187/94, reproducing the
earlier local-cube conflict. The two unequal coefficients depend only on the
original H through four; no choice of positive fifth coordinate can equate
them. The large integers reflect the chosen component scale, not physical
couplings. Their inequality is invariant under a common coordinate rescaling.

This recovers the earlier whole-family exclusion. It neither excludes the
repaired fourth table nor implies that all choices of older data fail.
The independent original certificate and its elimination proof are preserved.

## 5. Narrow-front positivity does not disappear

Let S_PC be the transferred sum for a forced component in an outside row.
The residual fraction is

```text
1 - sum_C S_PC/(3-J_C).
```

For one forced component the exact inequality is simply

```text
S_PC + J_C < 3.
```

For two it remains

```text
(3-J_C)(3-J_D) - S_PC(3-J_D) - S_PD(3-J_C) > 0,
```

with positive load denominators. The all-size outside-row bound is two;
the complete sixth census still has at most one forced component per outside
row. These are exactly the earlier load-budget conditions in product
coordinates, not additional restrictions.

The saved pre-reallocation and final H5 share all older data. The script
checks every d_P is unchanged and all core products agree within their
groups at both endpoints. It then rechecks all 11456 affected narrow rows:

| H5 allocation | Core agreement | Failed narrow budgets | Minimum budget numerator |
|---|---|---:|---|
| Before final reallocation | Pass | 24 | -4117619/1031659958 |
| Final saved allocation | Pass | 0 | 330307/1031659958 |

Thus repairing the older coefficient conflict is not enough to ensure
positive extension. The actual latest allocation still matters for budgets.
Conversely, keeping more slack cannot repair an unequal-coefficient self-loop.

## 6. What has and has not been closed

The local recurrence now has an explicit cross-context consistency test:
a weighted equality network on current component coordinates. It identifies
which equality defects are frozen in older data and which could constrain
current allocations. In the repaired finite fixture, the sixth equality
part is settled for all admissible fifth allocations; only the narrow-budget
inequalities select the extendable subset.

This is not a recursively closed global family. When another layer is added,
its future coefficient data change, and we have not proved those new networks
are consistent or that their requirements intersect the positive budget
region. The next substantive target is to select allocations that also make
the next generation of older-data coefficient tests agree, or to prove that
some structural condition ensures this. Rechecking another isolated positive
allocation would not establish that result.

No new growth menu, physical coupling, conservation law, observer rule,
universal rank polynomial, or geometry is adopted. All-size statements here
are conditional native scalar identities and a core-subsystem classification;
the repaired-family and incidence claims stop at the named finite horizon.

## Reproduction and premortem

Run from the project root:

```text
python working/support_frontier_overlap_product_gate.py
```

The script uses exact fractions and writes only its own JSON certificate.
It hashes and preserves both source witnesses, builds no graph beyond six,
and retains inherited native graph/canonicalization assumptions. Seven small
abstract network controls check consistent and inconsistent cycles, same-sign
negative coefficients, opposite signs, all-zero groups, mixed zero/nonzero
groups, and conflicting self-loops. These are solver controls, not native
physical witnesses.

| Check | Status for scoped conclusions | Finding |
|---|---|---|
| 1. Analytical test first | CLEAN | The three-birth recurrence gives d_P before a new census. |
| 2. Observable defined | CLEAN | Loads and products are tied to named full marked states and component conventions. |
| 3. Assumptions | CLEAN | Older data are fixed; normalization is required for the load identity; signs and zeros are not discarded. |
| 4. Algorithm artifact | CLEAN | Cube coefficients reproduce direct deleted-context sums, including every four-maximum triple choice. |
| 5. Scale | CLEAN | The exact obstruction and finite family are reported without a depth-limit or geometry claim. |
| 6. Alternative explanation | CLEAN | The old failure is explicitly the known failure in simpler coordinates; a core-compatible budget failure is retained. |
| 7. Falsifier | CLEAN | A differing triple-choice coefficient, failed product identity, or incorrectly classified positive cycle rejects the relevant result. |

All final scoped checks are clean. The premortem and documentation keep the
core subsystem, complete one-step feasibility, and recursive existence separate.

## Follow-up: a targeted following-generation repair

[The next-overlap test](frontier_targeted_next_overlap_repair.md) finds a
necessary seventh conflict in the saved H5 and excludes its entire positive
one-parameter reallocation line. In the broader fixed-H4 family the condition
becomes a relation between z_357 and z_10. A targeted repair of 45 fifth values
satisfies it while preserving every known sixth core agreement and budget.
This provides current viability plus one future condition, not a complete
seventh certificate or recursive closure.
