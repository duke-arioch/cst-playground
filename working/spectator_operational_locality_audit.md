# Spectator ratios, local operations, and global next-birth probabilities

## Verdict

The previous finite feedback really fails the tested spectator-ratio contract.
It is not rescued by preserving the publisher, matching the incidence read,
or comparing at the same growth stage. However, that failure is **not yet an
operational signalling demonstration**. Conversely, our complete growth maps
have not been proved operationally non-signalling.

The audit identifies two distinct additional requirements in the obstruction:
the CSG-style spectator ratio, and exact invariance of every unreadable
**globally normalized next-birth probability** under the fresh record. Neither
should silently be substituted for locality of a physical operation.

All **12/12 diagnostic checks pass**. These certify the distinctions and
counterexamples below, not a new growth law. No axiom is removed, no replacement
is installed, and no geometry/QG prediction is added.

## 1. What the original condition actually says

Rideout and Sorkin introduce Bell causality as a strong classical dynamical
condition. For two possible births, their equation (2) equates the odds on
the full parent with the odds after deleting everything outside the union
of their precursors. It compares different growth stages, not merely two
orders of the same births. They separately impose path independence and
normalization, and leave appropriate quantum analogues as a question.
See [the original paper, sections 3 and 5](https://arxiv.org/html/gr-qc/9904062v3).

Thus the ratio condition has a physical motivation, but is not a theorem of
the bare partial-order kinematics. Our extension to retained decorated records
is an additional model contract. Its failure must remain visible if we claim
that contract; it need not disqualify every other causal quantum architecture.

There is also a useful provenance correction: the original paper's section
4.1, Lemma 1, already uses an outside reference transition plus normalization
to determine the other transitions recursively. Our recent rigidity induction
is a record-localized application of this type of argument, not a newly
discovered general no-go for dynamical matter.

## 2. The counterexample survives the obvious repairs

Recompute the exact two-step endpoint potential in
[joint_record_geometry_feasibility.md](joint_record_geometry_feasibility.md).
The prepared future source is `u,v < w`; `w` holds the fresh record `U`.
All events also lie above the older prepared base `B`. Compare:

- `I`: a newborn above all of `u,v,w`, but not above the spectator;
- `J`: a newborn above `B` only.

The same nonzero `U` is retained throughout. The candidate probabilities are:

| Current parent beyond B | Probability I | Probability J | Odds I/J |
|---|---:|---:|---:|
| Source u,v,w | 1/3 | 8/27 | 9/8 |
| Source plus a descendant of w | 1/3 | 16/81 | 27/16 |
| Source plus an event with precursor B only | 2/9 | 16/81 | 9/8 |

The last two rows have the same cardinality, the same number of remaining
steps in the fixed cutoff, and the same candidate precursors. In both cases
the added event is outside their union, and deleting it gives the first row.
This excludes a discrepancy caused *solely* by comparing different stage
numbers or remaining horizons. It does **not** establish a cutoff-independent
extension: the potential remains a supplied finite-boundary weighting.

The baseline has odds `9/8` in all three cases. The discrepancy is therefore
specific to the deformation, not to ordinary normalization of the reference.

### Native record and incidence audit

Restricting to an order ideal preserves its internal Hasse edges: every
intermediate element between two retained events belongs to that ideal too.
The script checks 383 base-containing ideal restrictions, with zero failures.

For the two spectators above, the only discarded edge is respectively `w-a`
or `s-a`, where `s` is the maximum of the older base. All four edges of the
publication loop remain. Hence its holonomy and stored `U` remain available;
the zero boundary of its signed cycle functional is checked exactly.

But **the full-parent endpoint charge is not generically preserved**.
For edge value `g` the unsigned incidence read at its old endpoint includes
an additional `g`. Recomputing the restricted charge subtracts that value.
All eight nonzero values of `F3^2` exhibit this change. It would be wrong to
claim that merely retaining the loop preserves every native register.

The zero-edge comparison removes this loophole. At `g=0` every old incidence
charge agrees exactly, and both parents still give the unequal odds above.
This edge value has weight `1/9` in the supplied Haar append. It is a supported
comparison in the declared edge basis, not a new gauge-invariant zero-edge
axiom, a forced growth outcome, or a selected outcome used to normalize the
process. The scalar feedback ignores the edge value, so refining both births
by the same independent zero-edge outcome multiplies both probabilities by
`1/9` and leaves their odds unchanged. No postselection repair is being used.

## 3. Three different meanings of locality

| Requirement | Object compared | Status here |
|---|---|---|
| Spectator-ratio condition | Two next-birth odds on different parent causets | Fails for the finite feedback |
| Instrument/read locality | The operation depends only on its declared readable algebra | Not equivalent to a scalar geometry odds test |
| Operational no-signalling | A remote intervention cannot alter accessible outcome marginals | Not yet certified for this geometry process |

For operational causality the intervention, input state, accessible output,
and complete channel must be specified. Beckman, Gottesman, Nielsen and
Preskill formulate precisely such tests and distinguish causal operations
from locally implementable ones. Complete positivity alone is insufficient.
See [their paper, sections I–II](https://preskill.caltech.edu/pubs/preskill-2001-causal.pdf).

As an explicit semantic control, for a tensor-product system a local complete
channel on its second factor obeys

```text
Tr_B[(id_A tensor Phi_B)(rho_AB)] = Tr_B[rho_AB].
```

The Kraus completeness identity proves this for arbitrary states, including
correlated ones. The script checks identity, flip, dephasing and reset channels
on all 16 matrix units: 64 exact comparisons, zero failures. Yet conditioning
a Bell pair on the remote zero outcome changes the local zero probability
from `1/2` to `1`. The unconditioned marginal is unchanged. Conditional
correlation is not a controllable remote message.

This is only a meaning-of-terms control. It neither supplies a tensor
factorization for our constrained native archives nor proves that deleting
an event is a physically available intervention. Those bridges remain open.

## 4. The other strong assumption: probabilities versus operations

Our rigidity result required every branch whose precursor omits `w` to have
exactly its baseline probability, for each fixed `U`. In the tested diagonal
factorized model that is an explicit, well-defined equation. It is not a
general consequence of an operation being unable to read `U`.

Even the elementary distinction between a branch weight and a normalized
choice illustrates the issue. Let an unreadable option have weight `1`, and
a readable alternative have weight `1` or `2` depending on a record. The
unreadable weight does not read the record; its probability in the common
normalized menu changes from `1/2` to `1/3`. This is arithmetic, **not** an
adopted local-rate model or proof of physical causality. Implementing that
menu might itself require forbidden communication.

The missing question is what an internal observer can actually measure. Is a
global choice of the next born event an accessible local trial? What defines
an opportunity to act, its null outcome, and any scheduling information?
Without that specification, requiring invariant global next-choice
probabilities may be stronger than the intended operational condition, while
ignoring their dependence may be too permissive.

Thus the previous induction remains correct in its stated scalar class.
There is no justification for singling out Bell causality as the one mistaken
assumption, or for declaring a quantum loophole in a classical feedback fit.

## 5. Programme decision and next bounded step

Keep the existing successful fixed-record assembly and the finite feedback
certificate with their current scopes. Do not promote the latter or scan
another scalar parameter family.

The next useful task is a **native instrument-versus-scheduler audit** using
the already constructed read and append maps. Choose two incomparable
continuations with an explicitly matched incidence/read boundary. Specify
the complete accessible instrument, retaining all outcomes, and ask whether
changing a disjoint permitted operation changes its accessible marginal.
Separately track the coefficient that selects a birth from the global menu.

Pre-register three possible findings:

1. A defined native operational intervention changes a remote marginal:
   reject that implementation, regardless of its scalar consistency.
2. Complete local instruments agree but a global birth-selection mechanism
   is missing: classify a protocol-level assembly, not autonomous dynamics.
3. Both the operations and selection admit a consistent implementation:
   only then test their repeated-growth and refoliation equations.

If the requisite operational comparison cannot be defined from current
native data, that is the result; do not introduce an external clock or
factorization merely to obtain a passing test. This next audit is a proposal,
not a changed locality axiom. All-depth extension of the finite potential is
a separate unfinished obligation.

## Reproduction and premortem

Follow-up: [native_instrument_scheduler_audit.md](native_instrument_scheduler_audit.md)
executes the bounded native comparison. Compatible publications preserve the
tested private read algebra, but a broader charge-preserving shared-past phase
probe gives a conditional counterexample to unrestricted quantum access.
Four complete append operations also do not form a normalized exclusive menu.
These separate operational access and selection gaps; neither is repaired by
changing the prior spectator contract.

Run `python working/support_spectator_operational_locality_audit.py`.
[Exact certificate](support_spectator_operational_locality_audit.json).
The prior certificate is checked and hashed; its two-step solution is solved
again. This does not rerun or audit every upstream module.

The premortem required separate tests for stage artifacts, native read
mismatch and conditioning artifacts. The first two do not rescue the failed
ratio; the third prevents an unjustified signalling inference. The outstanding
FLAG is the absent native operational interpretation of the global next-birth
selection. It stops law promotion, not the scoped diagnostic. Documentation
keeps the original assumptions, exact new controls and remaining gap separate.
