# Joint next-core compatibility with positive current growth

## Result

The complete seventh-core equality test is jointly feasible over the repaired
fourth prefix, while preserving strictly positive sixth extension budgets.
This closes the equality part of the following-generation test, not its
positivity-budget part.

The full compilation covers 7908 sixth core parents and yields 38 distinct
linear conditions on the fifth ratio coordinates. These conditions are
consistent with all current normalization equations and positive current
budgets. A numerical search was converted to an exact rational witness;
every equation and strict inequality was rechecked.

A new positive sixth layer was then reconstructed. Independent direct load
calculations, using native action probabilities rather than the compiled
linear conditions, verify all 7908 seventh-core agreements over 238854
transferred action terms.

**Seventh-layer outside budgets have not been tested.** No H7 table or seventh
endpoint graph is built, and no all-depth preservation claim is made.

Artifacts:

- [Full compilation](support_frontier_joint_next_core_gate.py) and
  [compiled conditions/census](support_frontier_joint_next_core_gate.json).
- [Joint feasibility solver](support_frontier_joint_next_feasibility_gate.py)
  and [exact rational witness](support_frontier_joint_next_feasibility_gate.json).
- [Direct reconstruction/replay](support_frontier_joint_next_replay_gate.py)
  and [verification certificate](support_frontier_joint_next_replay_gate.json).
- [Preceding targeted repair](frontier_targeted_next_overlap_repair.md).

## 1. Scope and fixed data

Keep the native unit-weight T/S/Kc/Ki/F menu, positive scalar H, harmonic
normalization, spectator equations and full marked archives. All H values
through grade four remain those of the repaired fourth prefix. The fifth
layer varies in its entire 7502-component ratio parameterization

```text
H5(x)=s_x z_j(x),       z_j>0,
```

where the factors s_x depend only on fixed older data. Neither the previous
one-parameter allocation line nor the single-coordinate repair is imposed.
They supply controls and a positive numerical scale, not restrictions on
the current search space.

The prospective seventh square-factor graph uses only existing fifth states
and independent triples over existing fourth states. It has 13538 vertices,
77074 edges and 1344 components. The graph describes equalities required by
any positive seventh extension; its construction does not create such an
extension.

## 2. Complete equality compilation

The product theorem gives, for each sixth core parent P,

```text
L_P=3-d_P H6(P),
H6(P)=s_P(z) y_j(P).
```

Here s_P(z) is a Laurent monomial in the positive fifth coordinates, obtained
from the sixth ratio graph, and d_P is the older-cube coefficient. All 123141
symbolic sixth endpoint factors are checked, with no symbolic ratio-loop
residuals. Their evaluations are also compared with a separate numeric
ratio-graph computation at the preceding targeted seed.

The complete core incidence census is:

| Prospective seventh component | Sixth core parents | Current sixth ratio coordinate |
|---|---:|---:|
| 0 | 7548 | 43 |
| 137 | 296 | 3759 |
| 276 | 16 | 5861 |
| 542 | 16 | 4955 |
| 544 | 16 | 4975 |
| 545 | 16 | 4980 |

Each group uses one current sixth coordinate. Because it is strictly positive,
equal load demands are equivalent to equality of its older coefficients
d_P s_P(z). Thus no unknown sixth allocation coordinate remains in these
core agreement tests.

Subtract each group's representative coefficient, clear positive monomial
denominators and remove common positive monomial factors. Every resulting
nonzero condition is affine. After identifying exact scalar multiples, there
are 38 distinct conditions. This list is not inferred from a partial scan:
all 7908 core parents, including four-maximum parents, are represented in
the certificate. The earlier targeted seed fails 29 of the 38 conditions.

The reduction preserves zero sets on the strictly positive coordinate
domain. It is not a classification of zero-support limits, where dividing
out a coordinate could discard solutions.

## 3. Joint feasibility problem and exact certificate

The simultaneous problem imposes:

1. all 1691 fifth normalization rows;
2. all 38 following-core coefficient equalities;
3. positivity of every fifth component coordinate;
4. all 11456 nontrivial sixth outside-budget inequalities.

The remaining sixth outside rows have no forced contribution and require no
additional inequality at this stage. Sixth core agreement is already an
identity over the valid fifth family with this repaired H4, as certified in
the preceding product audit and checked again in the reconstruction.

Exact sparse elimination gives normalization rank 1676 and joint rank 1714.
Thus the 38 future conditions are independent modulo current normalization.
The equality system is consistent.

For numerical conditioning only, component coordinates are scaled by the
known positive targeted seed. A linear program maximizes a common relative
margin for coordinate positivity and current budget inequalities. Its
floating-point optimum, about 0.571570623, is a search aid, not the certificate
or a physical parameter.

The candidate is converted to rational free coordinates and back-substituted
through the exact equality echelon system. The resulting certificate checks
all equalities exactly and all strict inequalities over rational arithmetic.
It retains at least the following exact fractions of the reference seed:

```text
minimum relative component weight:
2182880555336341792690223625/3819091582630299381310281344 > 0,

minimum relative current budget numerator:
485053529021014559/848632713905106219 > 0.
```

Both are approximately 0.572. These margins compare this chosen coordinate
and budget scaling to one seed; they are not intrinsic physical robustness
parameters or a depth-uniform positivity theorem.

### A finite family, not just one successful point

There are 7502 fifth ratio coordinates and the joint equality rank is 1714.
All positivity and budget inequalities are strict at the exact witness.
Consequently a relative-open neighborhood within the joint affine space
also passes. The finite feasible family has dimension

```text
7502-1714=5788.
```

This is the dimension in the declared fixed-older-prefix scalar coordinates,
not a count of physical fields or quantum states. It does not imply closure
when the older data themselves are advanced by a birth.

## 4. Reconstructing a positive sixth layer

The replay script loads the exact H5 witness and applies the existing
reserved-slack construction with reserve fraction one half. This is a
diagnostic allocation procedure, not a selected dynamical law. It produces:

| Sixth-layer verification | Result |
|---|---:|
| Positive endpoints | 123141 |
| Exact ratio generators | 143306 |
| Ratio components | 57839 |
| Core rows | 440, all consistent |
| Forced shared components | 2 |
| Free shared components | 334 |
| Private components | 57503 |
| Failed outside budgets | 0 |
| Minimum fractional residual before free allocation | 861/252032 |

Every harmonic and spectator equation through six is rechecked. The full
sixth value array is reconstructible deterministically from the saved exact
H5 and the script; the certificate stores its hash and construction summary
rather than duplicating a large array. Original witnesses remain unchanged.

## 5. Direct following-core replay

For every sixth core parent, enumerate the native enabled actions. For each
action choose an untouched maximal event c, delete it as a history comparison,
and read the corresponding probability from the known context P without c.
Sum these probabilities to obtain the load directly.

The procedure checks 238854 action terms across all 7908 parents. Every load
is positive, agrees with 3-d_P H6(P), and agrees with all other loads in its
prospective seventh component. All six future core groups pass.

This replay does not use the compiled affine rows to calculate the loads.
Its component grouping comes from the audited existing-state overlap graph.
The native builder and canonicalization remain shared upstream assumptions;
this is an independent calculation of the loads, not an independently
implemented growth semantics.

## 6. What remains

We now have a fully verified positive sixth prefix whose **entire** seventh
core equality system passes, and a nonempty finite fifth family with the
same property for its compatible positive sixth continuations. The former
one-condition repair has been replaced by joint compatibility.

The missing one-step requirement is seventh outside-budget positivity.
Those rows can still be overcommitted even when all core demands agree.
The next test should compute those budgets from the existing sixth menus,
the prospective seventh overlap classes and the now-compatible forced loads.
The deletion-transfer formulation can do this without constructing a full
seventh endpoint graph. No sign outcome is assumed here.

Even a successful seventh extension would remain finite. An invariant
positive family under repeated growth, or another all-depth existence
argument with the required hypotheses, has not been supplied.

No new menu, coupling selection, conservation law, observer rule, clock,
continuum approximation, or geometry claim is introduced. The positive
linear-program witness is a consistency construction, not a derived universe
state or an optimal physical allocation.

## Reproduction and premortem

Run from the project root:

```text
python working/support_frontier_joint_next_core_gate.py
python working/support_frontier_joint_next_feasibility_gate.py
python working/support_frontier_joint_next_replay_gate.py
```

The scripts preserve and hash their source certificates. Compilation uses
only the graph through six; no seventh endpoint or H7 table is created.

| Check | Status for scoped result | Finding |
|---|---|---|
| 1. Analytical test first | CLEAN | The product normal form reduces the task before any new-layer enumeration. |
| 2. Observable defined | CLEAN | Component scales, inherited loads and exact budget inequalities are explicit. |
| 3. Assumptions | CLEAN | Older data stay fixed; optimization and reserve allocation are diagnostics, not new axioms. |
| 4. Algorithm artifact | CLEAN | Numerical output is replaced by an exact rational witness and direct load replay. |
| 5. Scale | CLEAN | Completeness is stated for seventh core equalities only; margins are relative to a named seed. |
| 6. Alternative explanation | CLEAN | Current positivity and complete following-core agreement are tested jointly, not inferred from the earlier targeted repair. |
| 7. Falsifier | CLEAN | Any omitted core, nonzero exact equality, nonpositive current budget or unequal replayed load rejects the respective claim. |

All scoped checks pass. The premortem and documentation preserve the
distinction between joint core compatibility, seventh positive extension,
and indefinite growth.

## Methodological follow-up: pause the layer census

At the user's request, the next seventh-budget census is paused in favor of
a structural preservation argument. The
[wide-sector normalizer theorem](frontier_wide_sector_preservation.md)
derives a necessary two-coefficient normalizer family and its formal
positivity preservation, without changing this certificate or constructing
an additional layer. Positive native action allocation and narrow-front
compatibility remain open; this does not certify seventh budgets.
