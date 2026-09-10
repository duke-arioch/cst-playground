# Positive extension is an additional state-admissibility condition

## Verdict

**Automatic positive extension fails.** There is an exact, strictly positive
fourth-grade boundary satisfying every earlier scalar normalization and
spectator condition which has no nonnegative fifth-grade extension under
the same contract. New ratio loops are consistent and all sixteen rigid-core
normalization demands agree. The failure occurs elsewhere: their forced
contribution to one other parent exceeds that parent's available weight.

This answers the question left by the
[integrability audit](frontier_integrability_audit.md). It does not contradict
its equality theorem or the two previously constructed positive extensions.
It rejects the stronger inference that every valid finite boundary can be
continued automatically.

[Script](support_frontier_positive_budget_gate.py) and
[exact certificate](support_frontier_positive_budget_gate.json).

## The exact obstruction

Keep the saved grades zero through three fixed, with the native T/S/Kc/Ki/F
menu, unit primitive weights, full operation-marked archives, and the prepared
boundary fixed pointwise. As before, the 1691 fourth-grade entries have the
form H4(x)=s_x z_component(x), with 1110 positive component coordinates and
238 independent earlier normalization equations.

The constructed fourth-grade table has minimum entry **1/760320**. Every
earlier normalization equation and fourth-grade spectator comparison holds
exactly. Its fifth-grade ratio graph is consistent. All sixteen core parents
demand the same positive shared-component amplitude.

At fourth-grade parent index 16, that demand forces

```text
sum of probabilities already committed to the rigid component
    = 5820851 / 5764608
    = 1 + 56243 / 5764608
    approximately 1.0097566.
```

Thus the remaining normalized budget is exactly **-56243/5764608**. The
contradiction is about 0.976% of the full row weight, not numerical roundoff.
Even setting every remaining option to zero cannot normalize the row.

This parent has two maximal new events and four live carriers. Its thirteen
enabled actions comprise eight unary T/S actions, one co-located Kc action,
and four cross-front Ki/F actions. The first nine belong to the rigid
component and already exceed unit probability. The four Ki/F options cannot
receive nonnegative weight. Nothing in the test deletes those options.
The certificate gives the full parent marks, carriers, and action lists;
index 16 is an archive-key index, not a physical event label.

## Construction and checks

The search uses linear programming only to find a candidate boundary.
Normalize component variables relative to the saved positive point before
optimization, so the earlier normalization rows have right-hand side one.
Rationalize the candidate and impose the earlier affine equations exactly
by triangular back-substitution. The resulting endpoint of the search has
some zero coordinates and is not itself the strict-positive witness.

Mix it with the saved positive point:

```text
z_bad = (1/32) z_saved + (31/32) z_endpoint.
```

The mixture is strictly positive, remains on every earlier affine equation,
and still violates the budget. All 1691 resulting H4 values are saved as
fractions. The original source files are unchanged and hashed.

For this row alone, the affine numerator crosses zero at mixing fraction
18602/19367, before 31/32. That crossing is **not claimed to be the first
failure of the full system** along the interpolation. At the crossing the
earlier boundary is still strictly positive; the obstruction is not solely
a pathology at a zero-weight prior state.

Eight witness checks pass. An optimizer-free verification separately:

- checks strict positivity, the unchanged earlier levels, and all earlier
  normalization rows;
- checks all 3280 fourth-grade pairwise spectator comparisons and all 51918
  fifth-grade comparisons using exact rational numeric scales;
- verifies agreement of the sixteen core demands and recomputes the
  overfull row directly, without symbolic polynomial reduction or LP.

The 3280 count concerns the fourth-grade comparisons alone; comparisons at
earlier grades are inherited unchanged from the hashed earlier table.
This is an independent verification path for the algebraic witness, not an
independent implementation of the imported causal-archive machinery.

The original and the previously certified altered boundary both retain
positive budgets in **all 1188 affected non-core rows**. Their minimum
remaining fraction is 113/423. Their earlier positive-extension certificates
therefore remain consistent with this negative result.

## A concrete new inequality

Using the previous audit's component coordinates, the failing row requires

```text
N_16(z) = 1/216 - 31 z_16 + z_669 + z_57 + z_811 + z_162 > 0.
```

More precisely, modulo the earlier normalization equations,

```text
E(z) - sum_{rigid successors u of Y} f_u(z)/H4(Y)
    = N_16(z) / (z_0 z_16).
```

Both the denominator and E are positive on the valid earlier boundary
family. The sign of N_16 therefore equals the sign of the remaining budget.
At the saved point N_16=71/9720; at the strict-positive counterexample it is
-5113/81492480. This inequality is not implied by the earlier equalities
and positivity. Its coefficients and coordinate indices are properties of
this finite slice, not proposed physical constants.

## The entire finite admissibility region is polyhedral

After the counterexample was verified, the optimizer scan stopped. A
separate algebra-only pass compiled **all 1188** nontrivial budget
inequalities. Every one has an affine numerator after clearing a positive
monomial denominator and using earlier normalization equations. There are
536 distinct resulting affine expressions; no claim of irredundancy or
facet minimality is made.

For each row the certificate stores the denominator, the affine expression,
and an explicit combination of original earlier normalization rows that
relates the original numerator to the reduced expression. These combinations
are reconstructed and checked exactly, not inferred from sampled states.

Recall the necessity-and-sufficiency argument from the preceding audit.
Once the rigid component has its forced positive amplitude, each non-core
row must retain a strictly positive budget. If it does, the other 92 shared
components can be assigned sufficiently small positive amplitudes. Each row
then distributes its remaining weight among its private components; there
are 7409 such components and each belongs to just one row. Finiteness makes
a simultaneous sufficiently small choice possible.

Consequently, on this fixed finite slice, the boundary tables admitting a
strictly positive fifth-grade extension are exactly

```text
earlier affine normalization equations,
z_j > 0 for all 1110 component coordinates,
N_Y(z) > 0 for all 1188 affected non-core parents.
```

This is a **proper, nonempty, relatively open convex polyhedral region**
inside the earlier 872-dimensional positive boundary slice. It still has
dimension 872: the saved point satisfies every inequality strictly, so a
relative neighborhood survives. Inequalities exclude a region of states;
they do not reduce the local dimension or select a unique state.

The failure is robust as well: the strict-negative witness has a relative
neighborhood of positive, earlier-valid boundaries that fail this row.

## Programme implications and next move

The sequence is now precise:

1. Native frontier structure forces successor-ratio connectivity.
2. Earlier equations propagate the new ratio and rigid-core equalities on
   the audited slice.
3. Positive completion imposes additional, genuinely restrictive inequalities.

A positive finite boundary with all currently imposed equations is not
necessarily the restriction of a longer process. Future extendability is
an admissibility requirement on candidate states. This is consistency
between descriptions, not a backwards-in-time influence or an observer's
access to alternate histories.

No extra physical law has been added. The rejected proposition is universal
one-step extension of earlier-valid tables. The surviving problem is to
construct states that remain admissible under successive growth. Infinite
existence with the full spectator contract remains open; central extension
without that contract and the two finite positive witnesses are unaffected.

The next useful direction is a structurally defined family with a preserved
positive-budget margin, or an all-size construction that guarantees these
inequalities. Do not deepen the numerical horizon on an arbitrary finite
boundary and interpret an eventual failure as failure of the whole model.
Neither this result nor the previous equality result establishes quantum
kinematics, an observer dynamics, geometry, or quantum gravity.

## Premortem and reproduction

| Check | Status | Finding |
|---|---|---|
| Analytical first | CLEAN | Normalized budgets reduce to affine numerators; LP is used only for candidate discovery. |
| Observable | CLEAN | The tested quantity is a remaining scalar normalization weight, not a physical geometry observable. |
| Assumptions | CLEAN within scope | The same marked preparation, menu, unit weights, and fixed earlier levels are retained. |
| Algorithm artifact | CLEAN | An optimizer-free exact replay verifies a strictly positive counterexample. |
| Effect size | CLEAN | The forced submass exceeds one by exactly 56243/5764608. |
| Alternative explanation | CLEAN | All earlier equalities and new ratio/core equalities pass; the failure is a budget inequality. |
| Falsifier | CLEAN | An earlier-invalid or non-overfull witness would invalidate the counterexample; neither occurs. |

All checks are clean for this test. The universal-extension hypothesis is
rejected, and no all-depth simulation is undertaken on its basis. This is
how the premortem constrains the interpretation, not a new premise adopted
by the programme.

```text
python working/support_frontier_positive_budget_gate.py
python working/support_frontier_positive_budget_gate.py --verify-only
```

The first command reconstructs the witness and the full affine census and
writes its own certificate. The second reads and verifies the witness without
running an optimizer or rewriting the certificate. Python 3.11, NumPy, SciPy,
and the dependencies of the imported earlier scripts are used.

## Follow-up: one-step admissibility is not forward invariant

[The reserved-slack audit](frontier_reserved_slack_audit.md) supplies an
optimizer-free positive fifth-grade lift but finds a sixth-grade core
equality conflict. Symbolically, a pair of normalized requirements differs
by -1/(297792*y_0*y_10) after all fifth-grade equations are imposed. This
excludes every positive fifth-grade boundary above the original saved
fourth-grade table, not just one allocation policy. The one-step admissible
region proved here remains valid, but the original point is not two-step
extendable. Other fourth-grade boundaries and all-depth existence remain
open; the next question moves back to the earlier freely chosen values.
