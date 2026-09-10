# Three-maximal-event extension and conditional rigidity

## Result

The saved four-birth connected witness extends strictly positively to a fifth
birth, including every native Ki and F option. All earlier continuation values
are imported from the existing certificate and held fixed. No preceding
probability is refitted.

The new level contains 13,592 operation-marked endpoints. The 51,918 spectator
comparisons are mutually consistent over the rationals, including 1,616
retention-versus-fusion comparisons. Every new normalization row has an exact
positive solution; 3,281 new Ki edges and 3,281 F edges remain positive.

The structural result is more informative than the extra depth. The sixteen
parents with three incomparable maximal new events have no private
normalization variable. Nevertheless their sixteen equations reduce to one
independent equation, with a compatible right-hand side. All successors of
each such parent belong to one spectator-ratio component. Their next-event
probabilities are therefore uniquely fixed by the saved earlier state and
normalization.

This is conditional finite rigidity. It does not select the earlier boundary
state, certify an infinite extension, or derive physical numerical couplings.
The pointwise fixed preparation, marked carrier provenance and scalar
occurrence layer retain the preceding gate's scope.

[Certificate](support_three_front_extension_gate.json) and
[reproduction script](support_three_front_extension_gate.py).

## Exact reduction before optimization

Write x_u=H(u) for a fifth-level endpoint. Since the fourth-level H values
are fixed and positive, each spectator equation has the form

```text
H(X_b) H(X_ca) = H(X_a) H(X_cb),
x_v = r_uv x_u,        r_uv > 0.
```

Treat these as a graph of proportionality constraints. Choosing a spanning
tree assigns a rational scale f_u to each vertex. A strictly positive solution
exists for the ratio equations only if every remaining edge agrees with those
scales: every loop multiplier must be one. If it is not, the component is
forced to zero. That would reject strict full support for this prefix before
any normalization solve.

All loops pass. A star of comparisons for each spectator generates the same
pairwise equalities and uses 11,854 edges instead of materializing every
redundant pair. Final verification checks all original comparisons again.
The 13,592 endpoint values reduce to 7,502 component amplitudes z_j:

```text
x_u = f_u z_component(u).
```

Within each component the scales are normalized so that their minimum is one.
This is only a coordinate convention for the exact solve.

## Where the coupled normalization lives

Each fourth-level parent Y now gives a positive linear equation

```text
sum_j A_Yj z_j = H(Y),
A_Yj = sum_(actions Y->u in component j) w(a) f_u.
```

Here all primitive weights are one, as in the saved witness. A component
appearing in only one row is private to that row. Once the other components
are assigned, its value can be chosen to fill the remaining positive mass.

Of the 7,502 amplitudes, 7,409 are private and 93 are shared. Exactly sixteen
of the 1,691 normalization rows have no private component. These are exactly
the sixteen three-maximal-new-event parents identified in the preceding gate.
No binary birth can cover all three maximal events in one step, so the simple
private-child construction is unavailable there.

Yet the coupled system has exact rank one. In fact, only one of the 93 shared
components appears in these sixteen rows. Every parent has H(Y)=1/21384.
After dividing its row by H(Y), all sixteen rows are identical:

```text
7444800 z_* = 1.
```

The coefficient depends on the chosen component-scale convention and the
saved boundary table. It is not a physical constant. What matters is the
identity of the normalized rows and the resulting compatibility of their
required component amplitude.

The parents have different menus: three through six live carriers and
12, 19, 28 or 39 enabled actions. Their agreement is therefore not equality
of raw menu counts. The spectator-imposed endpoint ratios compensate those
different counts in this particular witness.

## A useful general criterion

The following elementary criterion applies to any positive continuation
extension whose ratio graph is consistent. If every successor of a parent Y
belongs to one ratio component, then normalization fixes

```text
z = H(Y) / sum_a w(a) f_(Y_a),
p(a|Y) = w(a) f_(Y_a) / sum_b w(b) f_(Y_b).
```

There is no remaining choice of probabilities in that row. If several
parents use that same component, their required values of z must agree.
This gives an exact compatibility test, not merely an optimization target.

All sixteen core parents meet this criterion, and their required values agree.
The certificate stores the resulting rational probabilities for every action
in each of these rows. They can be computed from the ratio scales alone;
the optimizer is unnecessary for these particular rows.

The numerical probabilities still inherit the arbitrary choices in the saved
earlier table, including distinctions between marked carriers. Uniqueness
conditional on that table must not be called state selection or a derivation
of symmetry. Nor has one-component structure been proved for every wider
front or every admissible earlier state.

## Filling the rest and checking it exactly

After fixing the core, the remaining shared amplitudes must leave positive
mass in the rows with private components. The script solves only that reduced
positive system. It then converts shared values to fractions, checks the
small core exactly, and fills private components using exact row remainders.
Every terminal weight is strictly positive. In this witness the smallest is

```text
176866933 / 49470162238214784 ≈ 3.5752e-9.
```

This is a continuation value in a supplied normalization convention, not a
probability lower bound at all depths or an asymptotic observable.

The first, unreduced numerical solve illustrates why the exact verification
matters. It reported a positive common floor while returning some zero values
and failing rational row checks. Its scale was below ordinary absolute solver
tolerances. That output was rejected. Eliminating private variables, scaling
the remaining problem, and verifying over the rationals produced the stated
certificate. No claim rests on numerical solver success alone.

The final checks establish:

- exact old and new normalization rows, with the old table unchanged;
- exact satisfaction of every spectator ratio, not only the generating edges;
- matching complete marked endpoints for 14,126 directed disjoint-order
  comparisons at the new layer;
- preserved designated live versions and restricted scalar causal inputs;
- strict positivity of every fifth-level endpoint and hence every enabled
  transition from the positive fourth level.

The new endpoint key encodes each operation's kind, token inputs and complete
recursive owner ancestry, plus the final live carriers. The prepared base
is fixed. Unique event signatures permit reconstruction of the marked DAG,
so this key does not discard causal history. It is cross-checked against the
previous exhaustive permutation key on all shared grades, with matching saved
index hashes. Twenty-five fifth-level endpoints receive an additional
exhaustive-key sample check. Charge amplitudes and quantum operator locality
are not independently audited by this scalar representation.

## Implication and next step

The anticipated lack of a single binary common cap does not obstruct this
extension. Shared ratio constraints supply compatible normalization instead.
We now have a finite example where previously fixed state information forces
later probabilities across several connected configurations.

The next useful question is why the one-component condition occurs. Determine
which part follows from the native operation structure and earlier spectator
equations, and which part depends on this selected boundary table. A proof or
counterexample for that condition would tell us whether the observed rigidity
can propagate. Simply solving a larger level would add less understanding.

Follow-up: [structural frontier rigidity](frontier_rigidity_structure_theorem.md)
proves a state-independent three-comparison path between any two successors
whenever at least three maximal new events are removable. An exact second
positive fifth-level boundary changes some forced numerical probabilities,
separating structural conditional uniqueness from state selection. Ratio
consistency and global extension remain separate questions.

Infinite projectivity with strict support is still open under the connected
spectator contract. So are compatibility across preparations, arbitrary-causet
Bell comparisons and an operational interpretation of the scalar scheduler.
This round supplies no quantum-gravity or continuum prediction.

## Premortem

| Check | Status | Finding |
|---|---|---|
| Analytical first | CLEAN | Exact ratio loops and rank reduction precede the successful positivity solve. |
| Observable | CLEAN in scope | Compare scalar continuation equations on full marked future diagrams with fixed preparation. |
| Assumptions | FLAG for adoption | The saved finite boundary is supplied; conditional rigidity does not select it. |
| Algorithm | CLEAN after rejection | The tolerance-level trial is rejected; the final witness satisfies all rational equations exactly. |
| Size | CLEAN | The small minimum H is reported without a scaling or physical interpretation. |
| Alternative explanation | CLEAN | The rank-one compatibility explains this success; it is not inferred from a larger passing census alone. |
| Falsifier | CLEAN | An inconsistent ratio cycle, incompatible core right-hand side or nonpositive exact remainder rejects the extension. |

The adoption flag preserves the exploratory status of the construction.
Run `python working/support_three_front_extension_gate.py` to reproduce.
