# Split composition: compatible maps, coefficients retained in the archive

## Result

**18 diagnostics pass.** The candidate one-to-two split composes with charged
transport and both compact and retaining joins on the tested supports. Three
independent-operation squares agree as complete complex maps, not merely as
charge probabilities. All retained-output maps are isometric.

The useful structural result is that a split-and-rejoin cycle can return a
carrier's total charge while depositing the split coefficients in the loop
archive. Two equally symmetric splits give different global loop-holonomy
statistics with identical final live states for a neutral input. An early
retained record changes the reduced archive, without losing complete quantum
information.

This is a composition certificate for a supplied operation family, not a
selection of that family or an autonomous growth law. It does not repair the
[earlier uniform-menu occurrence failure](enabled_operation_menu_audit.md).

## Contract and analytic check before computation

Use G=F3^2, nine-dimensional regular charged carriers, the native edge
Fourier basis, and the signature from the
[one-to-two audit](one_to_two_split_audit.md):

```text
S|t> = |t>_fresh-edge sum_a c_t(a)|a,t-a>_children,
sum_a |c_t(a)|^2 = 1.
```

The coefficients are fixed local operation data in each comparison. They do
not depend on birth index, a spectator, or an inspected unknown input state.
The tests use uniform, equal-half, and generic normalized complex arrays.
The first two satisfy the previous exchange/GL(2,3) conditions; the generic
array is a stress test, not a symmetry-respecting proposal.

Transport and joins are the representatives in the
[charged delivery protocol](charged_delivery_protocol.md). Disjoint operations
consume disjoint live input versions and create distinct newborn factors.
Their scalar coefficients multiply in either order, while the marked causal
relations and output factors agree. This argument applies to any normalized
fixed local c_t, not just the three numerical examples. It does not supply
probabilities for choosing which operation occurs.

The explicit squares are:

| Independent operations | Initial arrangement | Input columns per coefficient array |
|---|---|---:|
| Split A / transport B | A,B co-located | 81 |
| Split A / split B | A,B co-located | 81 |
| Split C / compact fusion A,B | A,B delivered to incomparable parents; C remains at source | 729 |

All nine comparisons have zero order residual. The largest full-column Gram
residual is 2.23e-15. Semantic event names identify the same birth in the two
orders; they are not additional physical birth labels. Old edge factors and
live carrier identities remain in the comparison. No histories are merged
merely because their total charges agree.

## A complete split, delivery, rejoin and continuation

Begin with one regular carrier at s. Split at x into L,R, transport L to u
and R to v, rejoin at z, and continue to w. The six native edges are

```text
s->x, x->u, x->v, u->z, v->z, z->w.
```

With compact fusion, the complete map is

```text
|t> -> |t>_(sx) sum_a c_t(a)
        |a,t-a,a,t-a>_(xu,xv,uz,vz) |t>_(zw) |t>_live-w.
```

With a retaining join, replace the final live |t> by |a,t-a>. The final
edge still has charge t. These formulas are verified on all nine input
columns, both arm orders, all three coefficient arrays, with and without an
explicit early pointer: twelve settings. Every intermediate stage has the
correct Hasse edges and boundary gauge characters, and no old edge is
overwritten. Recovery of a complex reference from the complete output has
residual below 1.67e-16.

The final compact live channel alone is

```text
rho -> sum_t rho[t,t] |t><t|.
```

It returns charge eigenstates, not arbitrary input coherence. Source charge
coherence is in joint correlations with the edge archive. The numerical
partial trace agrees with this expression to 2.84e-17. Thus compact rejoining
is not the inverse of splitting on the whole physical output, nor a reset
that removes the archive.

## What the coefficients become

For the physically gauge-neutral input |0>, write the diamond archive basis
as |Phi_a>=|a,-a,a,-a>. Compact fusion with no pointer leaves the pure archive
sum_a c_0(a)|Phi_a>. This has a gauge-invariant loop-holonomy distribution
given by the squared finite Fourier transform of c_0.

| Neutral-input setting | Diamond archive purity | Probability of zero loop holonomy | Final live state |
|---|---:|---:|---|
| Uniform split, compact join, no pointer | 1 | 1 | Neutral charge eigenstate |
| Equal-half split, compact join, no pointer | 1 | 1/9 | Neutral charge eigenstate |
| Uniform split, retaining join, no pointer | 1/9 | 1/9 | Mixture of opposite-charge pairs |
| Uniform split, compact join, early pointer retained | 1/9 | 1/9 | Neutral charge eigenstate |

Here the early pointer is the supplied coherent copy |a>_L|blank> ->
|a>_L|a>_pointer at x. Every pointer value is retained in the complete map;
there is no postselection or physical erasure. Tracing it only to evaluate
the archive marginal removes off-diagonal terms between a values. A retaining
live pair has the same effect on that marginal. In either case the archive
is diagonal in the Fourier-charge basis and its holonomy distribution is
uniform. This last statement holds for nonuniform coefficient magnitudes too.

This reuses the prior record/coherence mechanism with an explicit split
preparation. It does not establish a new measurement axiom. In particular,
the loop holonomy is a global archived observable, not something delivered
automatically to w. The uniform construction makes one loop sharply flat;
it does not derive flat spacetime, a metric, or spatial dimension.

## Resources and endpoint limitations

The live dimension evolves as 9 -> 81 at the split and stays 81 through the
separate transports. Compact fusion reduces it to 9 by storing distinctions
in two fresh incoming edges; retaining fusion leaves it 81. The full protocol
creates six nine-dimensional native edge factors. The inherited optional
pointer has ten states: one blank plus nine outcome values. Its occupied
support has dimension nine when read and one when blank; that is not its
common register dimension. The return-memory audit corrected the certificate's
old ambiguous `pointer_dimension` field to distinguish these quantities.
The split's extra live capacity and pure
multiplicity preparation remain exactly the supplied resources priced in
the preceding audit. No archived register is reclaimed or reset.

Compact fusion is still rejected for co-located full-input regular pairs:
one new edge does not have the multiplicity of the two-parent signature.
Although a particular known split image might admit an inverse on that
restricted code, that does not certify a full-input compact-fusion operation.
Already-consumed split inputs are also rejected as stale.

Different nested splits are not required to agree in this gate. A left-child
versus right-child split changes the delivered carrier identities and
owners. The script has a fixed-identity rejection control, not a theorem
excluding every possible isomorphism or a supplied associator between such
histories. A stronger identification would require an explicit comparison
map on the complete endpoint, including historical edges. It is not licensed
by equality of total charge alone.

## Premortem

These assessments concern the restricted composition claim, not adoption as
a fundamental dynamics.

| Check, in order | Status | Reason |
|---|---|---|
| 1. Analytic test first | CLEAN | Local tensor composition and the displayed loop map precede numerical checks. |
| 2. Observable well-defined | CLEAN | Full-output Gram matrices and gauge-invariant global loop holonomy have explicit factor contracts. |
| 3. Smuggled assumptions | CLEAN | Coefficients, fresh capacity, prescribed support and optional pointer are explicitly supplied, not derived. |
| 4. Physical versus artifact | CLEAN | Complete complex maps agree under the certified independent order changes; no scheduler observable is inferred. |
| 5. Effect size | CLEAN | The neutral controls differ by 8/9 in zero-holonomy probability; no scaling claim is made. |
| 6. Simplest explanation | CLEAN | Charge-preserving isometries transfer amplitudes into an archive; retained records account for its reduced coherence. |
| 7. Falsifiability | CLEAN | A failed endpoint equality, Gram identity, boundary charge or reference recovery would reject the relevant composition claim. |

All seven are clean within this scope. Neither these checks nor symmetry
select c_t or an occurrence law. The next worthwhile question is whether
the enlarged candidate menu admits a normalized, independent-order-consistent
event-choice rule without hidden schedule dependence. Start with analytic
normalization squares, not coefficient fitting or long geometry simulations.

## Reproduction

Run `python working/support_split_composition_gate.py`.
[Script](support_split_composition_gate.py),
[certificate](support_split_composition_gate.json).

The script reuses the actual delivery birth maps, extends them with an
explicit sparse split, checks full-column Gram matrices and reference recovery,
and computes the neutral archive density matrices by tracing the actual live
and pointer labels. Upstream certificates are checked and source files hashed;
their complete original suites are not rerun. There is no change to the
adopted menu, prediction passport, occurrence weights or cosmological state.

Follow-up: [occurrence normalization](split_occurrence_normalization_audit.md)
now rules out fixed positive type weights normalized over the current menu.
A finite-horizon continuation control passes independent squares, but its
flat-terminal family fails the horizon-marginal test. No indefinite growth
law is certified.
