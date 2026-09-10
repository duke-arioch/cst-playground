# Reserved-slack continuation: a finite lift, but no all-depth seed

## Result

The proposed conservative continuation rule works for one step, but it does
not produce a family preserved by further growth. More importantly, its
failure is **not repairable by choosing different fifth-grade values** while
keeping the original saved fourth-grade boundary fixed.

An exact symbolic identity shows that every strictly positive fifth-grade
boundary above that original fourth-grade table encounters incompatible
sixth-grade normalization requirements. This excludes the entire positive
5826-dimensional fifth-grade affine family above this one fixed table.

Thus the original fourth-grade fixture admits positive fifth-grade
extensions, but cannot be the restriction of a strictly positive all-depth
process under the tested scalar contract. We have not proved this for every
fourth-grade table, the altered fourth-grade example, or the native model
as a whole.

[Script](support_frontier_reserved_slack_gate.py) and
[certificate](support_frontier_reserved_slack_gate.json).

## Why this construction was tested

The [preceding budget audit](frontier_positive_budget_audit.md) classified
which boundaries in the fixed finite slice have positive fifth-grade
extensions. It did not prove that an extension lands in the next admissible
region. A rule that simply preserves positive weight at the current step
might or might not preserve future compatibility.

Two available shortcuts do not solve this problem. The all-depth central
mixture theorem does not supply spectator odds, and the isolated-sector
product theorem omits native cross-sector joins. Neither is imported as a
solution for the connected menu.

The diagnostic retains T/S/Kc/Ki/F, unit primitive weights, the full marked
archive, and the pointwise fixed prepared boundary. No new decoration,
clock, null birth, cap, or physical allocation rule is introduced. A reserve
fraction of one half is a candidate numerical continuation policy only.

## An explicit positive lift on the admissible finite domain

Solve a next layer's spectator ratios into positive component factors:

```text
H_next(x) = f_x z_component(x),
min_{x in each component} f_x = 1.
```

The minimum convention removes dependence on the graph traversal's root
scale. It is not a physical normalization constant. In a parent row P let
A_Pj be the sum of f_x over its successors in component j, counting every
enabled action.

Assume the layer has the incidence structure found in this audit: every
row without a private component uses a single component, its fixed
amplitude requirements agree with other such rows, and every other row
has a private component. Let F be the forced components and U the other
shared components. For each non-core parent define

```text
r_P = H(P) - sum_{j in F} A_Pj z_j > 0,
L_P = sum_{j in U} A_Pj.
```

For any supplied reserve fraction rho strictly between zero and one, set

```text
epsilon = min_{P with L_P>0} (1-rho) r_P / L_P,
z_j = epsilon                     for j in U,
z_j = (r_P - epsilon L_P)
      / sum_{k private to P} A_Pk  for j private to P.
```

If U is empty its amplitude assignment is vacuous. The remaining private
budget is at least rho*r_P>0 in every row. Hence the construction solves
all normalization and ratio equations positively, without an optimizer.
This is a constructive finite-layer theorem whenever the stated incidence
and admissibility hypotheses hold. It is not a proof that its output meets
the next layer's hypotheses.

Applied to the original fourth-grade table with rho=1/2, it gives a new
exact fifth-grade witness:

- 13592 positive endpoint values;
- 7409 private components, 92 free shared components, one forced component;
- epsilon = 1/559167840, also the minimum fifth-grade endpoint weight;
- every row and all 11854 generating spectator comparisons exact;
- at least half of every uncommitted budget left for its private components.

The entire table is stored. No earlier H value is changed or reoptimized.

## The next-stage test fails at an equality, not a budget

Exactly one further layer is constructed to challenge forward closure.
It contains 123141 endpoints and 143306 generating ratio edges, reducing
to 57839 components. All ratios are consistent. There are 440 core rows,
57503 private components, and two components appearing in the core.

However, sixteen comparisons with a reference core row demand unequal
amplitudes. One sufficient pair consists of fifth-grade parents 311 and
12578. Both have three maximal new events. They have respectively 28 and
39 enabled actions, all lying in the same sixth-grade ratio component.
Their normalization requirements disagree.

The algorithm stops at this equality conflict. It does not assign sixth-grade
weights, tune the reserve fraction, or attempt a seventh grade. Merely
reserving more positive slack could not repair an equality contradiction.

## The conflict is forced by the original fourth-grade table

To separate the allocation rule from the supplied earlier state, discard
all selected fifth-grade values and give its 7502 ratio components formal
positive coordinates y_j:

```text
H5(x) = s_x y_component(x).
```

Here s_x is determined only by the fixed original fourth-grade table. The
1691 fifth-grade normalization rows have exact rank 1676, leaving an affine
family of dimension 5826 with a nonempty strictly positive part. Define
their residual polynomials by

```text
Q_P(y) = sum_{x successor of P} H5(x) - H4(P).
```

The sixth-grade ratio graph is rebuilt symbolically. Every loop cancels
identically for all 7502 positive coordinates, before imposing Q_P=0.
Let f_u(y) be its resulting monomial factors, and define each of the two
selected core parents' normalized requirement

```text
E_A(y) = sum_{u successor of A} f_u(y) / H5(A),
E_B(y) = sum_{u successor of B} f_u(y) / H5(B).
```

They demand E_A*Z=1 and E_B*Z=1 for the same component amplitude Z. The
script clears the positive denominator y_0*y_10 in E_A-E_B. Its numerator
has 41 terms and is linear. Exact elimination gives the following identity:

```text
y_0 y_10 (E_A - E_B)
  = -1/297792
    + (81/100)(Q_1585 + Q_17)
    - (9/10)(Q_1611 + Q_1494 + Q_1454)
    + (9/10)Q_16
    - (27/376)Q_1401.
```

All indices refer to the executable's sorted full-archive level arrays.
The component coordinates here are fifth-grade coordinates, not the
fourth-grade coordinates used by the preceding budget audit. Coefficients
depend on the fixed earlier table and are not universal couplings.

The identity is verified both by exact polynomial reduction and by directly
reconstructing its numerator from the seven original normalization rows.
For a valid fifth-grade boundary all Q vanish. Since y_0*y_10>0,

```text
E_A - E_B = -1 / (297792 y_0 y_10) != 0.
```

This proves that **no strictly positive fifth-grade boundary over the saved
original fourth-grade table can satisfy the next layer's core normalization**.
It is not merely a failed search over fifth-grade parameters. In particular,
changing the reserve fraction or reallocating private weights cannot help
while that fourth-grade table is held fixed.

This argument does not classify zero-support fifth-grade limits, where
the division by positive coordinates would need a separate treatment.

## Original witness control and verification

The previously certified original fifth-grade table is loaded independently
from its saved certificate. All its earlier rows and ratio generators are
rechecked over the rationals. It also has consistent sixth-grade ratios but
fails the same pair. In the sixth-component root convention the demands are

```text
71/5289110784  versus  71/5535804384.
```

Their ratio is exactly 561/536, a difference of about 4.66% relative to the
smaller demand. The newly constructed reserved-slack witness has the same
demand ratio. The symbolic nonzero identity, not these two evaluations,
establishes the exclusion of the whole positive fifth-grade family.

Ten checks pass, including the expected rejection of forward closure,
the symbolic loop identities, the reconstructed seven-row contradiction,
and the previous-witness control. All arithmetic for the construction and
certificates is rational; no optimizer is called in this gate. Earlier data
and endpoint-order hashes are preserved. Full archive and native-menu
semantics are inherited from the earlier audited builders, not independently
reimplemented here.

## What changes in the programme

The finite results remain correct, but their interpretation is narrower:

| Statement | Current status |
|---|---|
| The original fourth-grade table has positive fifth-grade continuations | Certified, with several explicit witnesses |
| Those continuations can be adjusted to give a strictly positive sixth grade | Ruled out for that fixed fourth-grade table |
| Fifth-stage core equalities follow from earlier equations on the prior audited slice | Still true at that stage; not an all-depth induction theorem |
| Another fourth-grade boundary may admit positive sixth-grade continuation | Open |
| The full native scalar contract has an all-depth full-support state | Open |

The previous 872-dimensional region describes **one-step** admissibility,
not indefinite extendability. The original point is inside that region but
outside the two-step extendable set. The altered fourth-grade example is
not covered by the present exclusion unless its own symbolic audit is run.

We should stop treating the original finite fixture as a candidate
all-depth seed. The next bounded question is to trace this new compatibility
condition back to the **freely variable fourth-grade boundary**, keeping
earlier levels fixed initially. That can determine whether the obstruction
removes only some fourth-grade states or requires revisiting an even earlier
choice. No earlier table has been changed in this round.

This is a consistency analysis of scalar histories. It adds no selected
decoration, quantum instrument, observer mechanism, geometry, or QG claim.
It does not prove the whole programme inconsistent.

## Premortem and reproduction

| Check | Status | Finding |
|---|---|---|
| Analytical first | CLEAN | The positive lift is proved before its next-layer challenge; the failure is reduced to an exact identity. |
| Observable | CLEAN | The target is a shared component's normalization requirement, not a geometry observable. |
| Assumptions | CLEAN within scope | The reserve is a diagnostic policy, not an adopted law; the menu and earlier state remain fixed. |
| Algorithm artifact | CLEAN | Rational symbolic exclusion and a distinct saved witness separate failure from an allocation or optimizer artifact. |
| Size | CLEAN | The numeric controls disagree by 561/536; the family exclusion follows from a nonzero rational constant. |
| Alternative explanation | CLEAN | The cause is earlier-state incompatibility, not insufficient reserved slack. |
| Falsifier | CLEAN | A zero remainder or unequal endpoint identification would defeat the proof; the exact checks find neither. |

The premortem prevents promoting the finite positive lift to an all-depth
family. The diagnostic ends at the certified obstruction rather than
continuing on that rejected premise.

```text
python working/support_frontier_reserved_slack_gate.py
```

The script regenerates its own JSON, including the new fifth-grade table,
the sixth-grade conflict, the symbolic identity, and the old-witness control.
It does not overwrite earlier certificates. Python 3.11 and the dependencies
of the imported earlier modules are required.

## Follow-up: earlier variables resolve the traced equalities

[The backward-compatibility audit](frontier_backward_compatibility_audit.md)
derives two necessary earlier-state relations, z_41=z_203=(4/9)z_16, with
grades zero through three fixed. A rebuilt positive fourth-grade point
satisfies those relations and every fifth-grade budget. Its explicit fifth
continuation clears all 440 sixth-core normalization requirements, but still
fails 148 sixth-grade budget inequalities. Thus the old fixed-point exclusion
is not a blanket no-go; nor has the new point been shown sixth-extendable.
The next question is positivity over the remaining fifth-grade freedom.
