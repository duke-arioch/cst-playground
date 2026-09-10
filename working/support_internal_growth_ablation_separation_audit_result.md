# Internal growth-ablation separation audit

## Verdict

THE PROPOSED FOUR-RUNG ABLATION IS NOT CURRENTLY LICENSED. Factorized incidence-conserving decorations leave vanilla unmarked geometry exactly unchanged; abstract D41 endpoint coupling changes it through a nonzero shared-newborn covariance; the bridge identifying D41 type with the conserved incidence/provenance archive remains conditional and must not be assumed.

This is an architecture audit, not a new model, external import or
programme promotion. It replaces the invalid four-rung simulation with
the exact comparisons that our current constructions actually license.

## Exact separation

| comparison | status | conclusion |
|---|---|---|
| vanilla -> inert labels | `exact_no_change_in_unmarked_geometry` | At D41 contrast c=0, p_same=p_different=p0 for every type state mu; labels are statistically present but causally inert. |
| vanilla -> factorized incidence decorations | `exact_no_change_in_unmarked_geometry` | The marked transition is geometry_weight times a normalized decoration product; summing all legal marks returns the same geometry weight. Incidence conservation constrains the marked sector but supplies no backreaction in this product model. |
| vanilla -> abstract D41 coupling | `genuine_unmarked_geometry_response` | A shared newborn type makes different parent selections correlated after types are forgotten; the exact three-event witness has positive covariance even though every one-parent marginal remains p0. Existing finite gates find a real but non-manifoldlike geometry response. |
| incidence archive -> D41 type | `unlicensed_bridge` | No derived append-local, support-closed identification maps the conserved incidence/provenance archive to the primitive D41 endpoint type on all causets. Treating them as one ablation family would assume the result under investigation. |

For the exact biased D41 witness `mu=(1/2,1/4,1/4)`, `c=3/2`,
and `p0=1/100`, the same-type and different-type probabilities are
`1/40` and `1/1000`. One parent is still selected with probability
`p0`, but two selections sharing the newborn type have covariance
`9/1000000`. Thus D41's geometry response is already
visible on the smallest nontrivial star and is not a simulation artifact.

By contrast, the factorized marked channel satisfies

```text
sum_phi product_i kappa(phi_i) = 1
```

exactly for every tested star size `m=0,...,6` (and algebraically for
all finite `m`). Its incidence data restrict legal decorated states
but do not alter the unmarked geometry marginal.

## What the programme currently establishes

1. Incidence conservation supplies a legitimate decorated state
   space and conserved flow structure that evades the undecorated
   S&S assumptions.
2. In the present factorized marked growth law, that conservation
   structure does not backreact on causal geometry.
3. D41 proves that a legal symmetric durable endpoint coupling can
   backreact on unmarked geometry, but its endpoint type is primitive.
4. The existing all-causet identification of that primitive type with
   incidence/provenance data remains conditional. Consequently, we
   have not shown that conservation causes the D41 geometry response.
5. Existing finite tests show the D41 response is real but mixed:
   held-out interval abundances improve while midpoint scaling fails.

## Cross-check against earlier bridge work

This separation is not an isolated reinterpretation. The previous
charge-to-qutrit bridge gate found that the public `Z3 x Z3` ledgers
match but their dynamics do not: all nine reachable charge states
carry distinct mark laws, the tested qutrit POVM cannot reproduce
them, and treating legal incidence translation as a unitary symmetry
was explicitly ruled out. The minimal honest combined model therefore
kept the qutrit sector passive and measured zero next-geometry shift.
The present audit and those earlier failures point to the same
architectural boundary: common alphabet and conservation are not a
backreaction law.

## Valid next question

The next internal task is not another geometry fit. It is a bridge
admissibility classification: determine whether any nonconstant
endpoint type can be read canonically from the incidence/provenance
archive while remaining append-local, durable, relabeling-covariant,
support-closed, incidence-compatible and symmetric under endpoint
exchange. Until such a map exists, incidence conservation and D41
must remain separate branches of the programme.

## Premortem

| check | status | note |
|---|---|---|
| 1. Analytical test first | `CLEAN` | The product marginal and D41 three-event covariance are evaluated exactly; no simulation is needed. |
| 2. Observable well-defined | `CLEAN` | The observable is the unmarked causal-order transition law after summing every decoration. |
| 3. Smuggled assumptions | `CLEAN_AFTER_REDESIGN` | The proposed incidence-to-D41 rung was removed and is classified as an unlicensed bridge. |
| 4. Physical vs artifact | `CLEAN` | The separation is an exact probability identity, independent of sampler or seed. |
| 5. Effect size | `CLEAN` | Factorized conservation has exactly zero unmarked effect; D41 has an exact nonzero covariance witness and separately recorded finite effect sizes. |
| 6. Simplest alternative | `CLEAN` | The boring explanation is decisive: decorations that factorize are bookkeeping for geometry; only explicit coupling produces backreaction. |
| 7. Falsifiability | `CLEAN` | A derived nonfactorizing incidence coupling or a canonical archive-to-type map would overturn the present separation classification. |

## Reproduction

```text
python working/support_internal_growth_ablation_separation_audit.py
```
