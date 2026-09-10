# Event selection, retained records, and spectator odds: provenance audit

## Verdict

The crossed-join no-go remains valid. Its scalar spectator-odds condition
was an explicitly tested additional assumption, not a consequence of the
programme's disjoint quantum-map composition. The earlier documents already
recognized this distinction. The new obstruction closes that particular
full-support scalar construction; it does not invalidate the quantum maps.

The outstanding integration problem is precise: **maps for a prescribed event
do not yet specify a consistent law selecting events.** Retaining a full log,
delivering quantum carriers, and decohering against records do not supply
that law or prove its spectator-odds axiom.

This audit adds an analytic selection/backaction constraint and an exact
15-check semantic control. It installs no weaker spectator rule, publication
trigger, scheduler, or replacement growth law. No novelty or QG claim is made.

## 1. Where the extra assumption entered

| Source | Established or explicitly supplied | What it did not establish |
|---|---|---|
| [Charged provenance composition](charged_provenance_composition.md) | Prescribed isometries; disjoint consumed factors compose in either order with all outputs retained | Normalized selection among events; occurrence Bell causality |
| [Full-archive isolated extension](full_archive_isolated_spectator_theorem.md) | Product/interleaving laws preserve local odds on an explicitly isolated graph | Connected native law with cross joins; arbitrary correlated boundary states preserving odds |
| Same isolated extension | Correlated full-support central mixture changes local split probability from 1/2 to 5/8 after a spectator split | No signalling follows from this conditional change |
| [Connected spectator extension](connected_spectator_extension_audit.md) | Resource matching checks carrier versions, owners, restricted precursor order and marks; the additional scalar odds equation is then imposed | No theorem equates those structural checks with invariant conditioned state or occurrence odds |
| [Crossed-join audit](frontier_crossed_join_referee_audit.md) | The full-support scalar package is inconsistent; audited finite positive-zero certificate | No unique replacement axiom; no operational signal demonstrated |

The exact added condition was, for input-disjoint spectator c and alternatives
a,b on matched surviving versions,

```text
p(a | X_c) / p(b | X_c) = p(a | X) / p(b | X).
```

It permits common rescaling, not necessarily unchanged absolute probabilities.
Combined with the scalar refoliation squares it implies
`p(c|X_a)=p(c|X_b)`. This is stronger than commutation of unweighted maps.
The connected gate explicitly described it as a condition on global next-birth
selection, not a theorem about observer marginals or signalling.

Thus this is not the discovery of a previously hidden proof error. We explored
an extra classical-style constraint through finite compatible windows and
have now disproved its all-depth compatibility with the stated native menu.

Shared owners can prepare correlations, but owner sharing alone neither
proves an odds violation nor licenses its removal. Disjoint owners can also
carry correlations from a common past. Removing only shared-owner comparisons
has not been shown sufficient to repair the construction.

## 2. Three different comparisons

On a declared pair of carrier factors A,B, let E_a be a local read effect and
J_c a selected spectator branch on B, with effect F_c=J_c*(I). For state rho,

```text
P(a,c) = Tr[rho (E_a tensor F_c)],
P(a|c) = P(a,c)/P(c).
```

The local branch maps can commute while these conditional odds change.
For positive denominators, preservation of a/b odds requires the additional
state-dependent identity

```text
Tr[rho (E_a tensor F_c)] Tr[rho (E_b tensor I)]
 = Tr[rho (E_b tensor F_c)] Tr[rho (E_a tensor I)].
```

Neither disjoint support nor commutation implies this identity. For a complete
local outcome family, preservation of all outcome odds is precisely statistical
independence of those outcomes from c in that trial. This last characterization
must NOT be transferred to the incomplete competing native action menu: its
global scheduling probabilities and allowed common rescaling differ.

If the spectator outcome is instead unread, completeness gives

```text
sum_c F_c = I,
Tr_B[(id tensor sum_c J_c)(rho)] = Tr_B rho.
```

This holds for arbitrary correlated inputs on those declared factors. It
does not permit an observer to learn c without receiving its record. It also
does not prove operational causality of an unspecified global event selector.

Finally, a prescribed native isometry V_c is already trace preserving:
`V_c* V_c=I`. Applying it without selecting a read outcome is the complete-map
case, not an informative conditioning event. Treating "c is selected as the
next birth" as an outcome requires selection data beyond V_c.

## 3. Exact control: correlations survive native record-induced decoherence

Use the existing uniform fixed-total-zero split over G=F3^2:

```text
|psi> = (1/3) sum_a |a,-a>.
```

The uniform coefficient is a diagnostic preparation, not a selected state.
Two prescribed native transports copy the two live charges into their new
edge factors. The complete output remains pure. Ignoring those retained edges
gives the live pair

```text
rho_live = (1/9) sum_a |a,-a><a,-a|.
```

Its purity is 1/9 rather than 1, but the charge anticorrelation is unchanged.
We do not claim that the transported live pair remains entangled.

For a full-support semantic control, supply two diagonal Kraus operators on
B. K0 has entry 4/5 on charge zero and 3/5 elsewhere; K1 swaps those entries.
Their effects sum to identity. These charge-diagonal filters commute with
the character gauge action on the declared carrier. They are diagnostic
reads, not new native birth types or an adopted publication rule. Sharp
A-charge reads commute with both filters.

| Quantity | Coherent split | Live pair after tracing transport edges |
|---|---:|---:|
| Prior odds A=0 versus a fixed A!=0 | 1 | 1 |
| Odds after B outcome 0 | 16/9 | 16/9 |
| Odds after B outcome 1 | 9/16 | 9/16 |
| A=0 probability with B outcome unread | 1/9 | 1/9 |

Every reported local outcome has strictly positive probability; no undefined
odds or zero-probability postselection drives the contrast. The script checks
the unread marginal identity on all 6,561 matrix units of the full two-carrier
operator space, not only on the charge-constrained test state. It separately
reproduces the earlier classical boundary-mixture 1/2 -> 5/8 control.

The numerical filter values illustrate an analytic distinction; they tune
no desired physical outcome. For any nonconstant diagonal filter, a correlated
charge preparation can change these conditional odds. Decoherence is not
statistical decorrelation, even when the entire environment remains in the log.

## 4. General constraint: selection cannot be informative and undisturbed

Fix one archive X and one prescribed isometry V for a candidate event. Suppose
a linear, trace-nonincreasing CP branch J is required to satisfy, for EVERY
input density matrix on its declared domain,

```text
J(rho) = p(rho) V rho V*,
p(rho) = Tr J(rho).
```

Then p is constant on that domain: `J(rho)=s V rho V*` for one scalar s.

Proof: for distinct density matrices rho,sigma and 0<t<1, linearity and
application of V* and V give

```text
t p(rho) rho + (1-t) p(sigma) sigma
 = p(t rho+(1-t) sigma) [t rho+(1-t) sigma].
```

Distinct trace-one density matrices are linearly independent, forcing both
probabilities to equal the mixture probability. The argument permits zero
branch probabilities. If a superselection restriction narrows the domain, the
claim applies only to the allowed convex domain; it does not assume access to
forbidden cross-sector coherences.

An exact two-state control with proposed probabilities 16/25 and 9/25 gives
a diagonal discrepancy (+7/100,-7/100) between linear mixing and the claimed
undisturbed conditional output. The theorem, not this example, supplies the
general conclusion. This is an elementary linearity constraint, not a claimed
new theorem of quantum mechanics.

Consequences for this programme:

- Existing native isometries cannot acquire quantum-state-dependent occurrence
  probabilities while keeping their conditional action unchanged for all states.
- Complete reads after a scalar-weighted isometry can redistribute record
  outcomes, but summing every outcome leaves that candidate's total probability
  at the scalar weight. Record-sensitive later growth still needs its own law.
- Selection may instead involve a filter/backaction, additional state/resources,
  or a narrower promised input class. Each changes the specification and must
  be stated and checked. A formal expression such as V sqrt(E) does not derive E
  or solve multi-event normalization and refoliation.
- The scalar s may depend on the fixed archive X; this proof does not exclude
  archive-dependent laws. The crossed-join obstruction independently excludes
  the particular archive-dependent scalar package already tested.

## 5. How the pieces fit, and what is still missing

| Piece | Role in the existing constructions | Important boundary |
|---|---|---|
| Events and causal log | Marked appends, consumed versions, owners, order and retained provenance | A formal archive description is not automatically a classical record accessible at every descendant |
| Quantum carrier layer | States on specified live/edge/environment factors; prescribed operations transform them | It is not an independently derived second spacetime |
| Conservation and covariance | Restrict admissible charge assignments and maps | They do not by themselves choose state, read, or occurrence weights |
| Publication records | A specified interaction correlates an orthogonal pointer with a read | Publication need not happen at every event; its trigger is not derived |
| Decoherence | An accessible reduced description loses coherence when distinguishing records are ignored | Complete information and classical correlations may remain globally retained |
| Internal observers | Physical read/record-carrying subsystems in the conditional protocols | Inclusive-past membership alone does not license arbitrary coherent archive access |
| Occurrence dynamics | Must select/weight compatible event alternatives and normalize their continuation | The proposed full-support scalar contract fails; no replacement is certified here |
| Geometry | Causal pattern produced by a completed growth law would be an input to geometric questions | No metric, dimension, continuum limit, or gravitational dynamics follows from this audit |

The [native instrument/selector audit](native_instrument_scheduler_audit.md)
already showed why unrestricted access to shared ancestral coherence is
unsafe and why adding complete candidate isometries gives multiple copies of
identity, not one exclusive instrument. The present carrier-factor control
does not overturn that warning or identify the whole archive with a tensor
product of independently accessible laboratories.

The [closure-publication theorem](rank_one_closure_publication_process_theorem.md)
likewise distinguishes unread publication, coherent uncomputation, pointer
reset, and conditioning. None can be substituted for the others to restore
the scalar odds axiom.

## 6. Decision and next work

Keep the excluded scalar allocation search closed. Preserve the native-map
certificates and their qualifications. Do not claim that operator-valued
weights automatically evade the no-go: any resulting probabilities satisfying
the same forbidden scalar package inherit its contradiction.

The next useful target is a **selection/backaction compatibility classification**
on the already delivered carrier interface, not a new depth census. State what
one event branch may do to its inputs; distinguish the event's occurrence from
its internal read outcomes; retain every outcome; and impose the inherited
charge, archive-retention and independent-composition requirements on the
complete maps. First ask whether they leave any non-scalar selection effect.
If they do, identify exactly which freedoms remain; do not fit or silently
choose one. If they do not, report the obstruction on that interface.

This is an explicit proposal for the next analysis, not an adoption of a new
event instrument. Normalization across the whole enabled menu and consistent
all-depth growth would remain obligations even after a local positive result.

## Premortem and reproduction

The premortem stopped promotion of commutation/decoherence to a justification
of scalar odds. The authorized provenance audit and semantic controls continue
without adopting that implication. Documentation keeps historical assumptions,
new deductions, and unresolved construction tasks separate.

| Check | Status | Finding |
|---|---|---|
| 1. Analytic first | CLEAN | Trace preservation and linearity decide the distinctions before any scan |
| 2. Observable | CLEAN within diagnostic | Local read odds are not relabeled native birth-selection probabilities |
| 3. Assumptions | FLAG for replacement-law adoption | Selection effects, triggers and allowed access remain to be specified |
| 4. Artifact | CLEAN | Exact rational identities; no sampled dynamics, optimizer or cutoff |
| 5. Scale | CLEAN | Exact finite contrast; no continuum interpretation |
| 6. Alternative | CLEAN | Classical correlation suffices; quantum novelty is not needed |
| 7. Falsifier | CLEAN | A failed completeness, partial trace, linearity proof or provenance attribution rejects the corresponding claim |

Run `python working/support_spectator_odds_provenance_audit.py`.
[Script](support_spectator_odds_provenance_audit.py),
[exact output](support_spectator_odds_provenance_audit.json).
The script independently reconstructs the displayed split/transport formulas;
it does not reverify the complete upstream native maps or the crossed-join proof.
