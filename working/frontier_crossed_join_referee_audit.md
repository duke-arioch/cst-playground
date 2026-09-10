# Audit of the crossed-join obstruction

## Verdict

**The obstruction survives the audit under the stated native full-support
scalar contract.** No mathematical repair was identified in the dependency
chain, positive-zero certificate, or grade-nine upper bound.

There were two distinct new checks:

1. A fresh-context assistant referee reviewed the analytic arguments without
   relying on the recorded machine passes as proofs.
2. A new checker reimplemented the native causal semantics and archive
   comparison without importing any project code, and verified the saved
   certificate against that implementation.

This is stronger internal validation, not external peer review or a literature
novelty assessment. The fresh referee is another assistant in this task, not
a human reviewer or an independent institution. The analytic proof and the
machine certificate have different responsibilities; neither replaces the
other.

- [Audited proof](frontier_crossed_join_obstruction.md)
- [Wide-normalizer dependency](frontier_wide_sector_preservation.md)
- [Independent-semantics checker](audit_crossed_join_standalone.py)
- [Exact new audit record](support_frontier_crossed_join_standalone_audit.json)

## 1. Analytic referee findings

The fresh review accepted the following steps, with their stated hypotheses:

| Step | What was checked |
|---|---|
| Common square factor | Spectator ratios give equality on edge stars; commutation and the connected action-independence graph give one chi. |
| Common child factor | Independent triples and strict positivity give equal successor chi; two unused transports connect each binary action at width four. |
| Wide-history induction | The indices in f_r(X_a)=f_(r-1)(X_ab)=f_r(X_b) are correct; every intermediary used in the connecting graph stays wide. |
| Quadratic normalizer | Full action provenance and unary/binary availability give degree at most two on transport cubes; full row normalization includes exit actions. |
| Crossed joins | Disjoint versions from the same old owners remain enabled after the other join, and the two newborn owners are incomparable. |
| Positive-zero identity | The grid and both matching identities have the claimed signs and multiplicities; all final terms are strictly positive. |
| Depth bound | Relative H depth seven supplies common chi through five, q through six, and all required complete rows; the entrance lies at boundary grade two. |

The last point establishes impossibility through boundary grade nine, not
that grade nine is the smallest obstructed horizon. No seventh/eighth
feasibility decision is needed to exclude indefinite growth.

As a separate hand calculation, the referee recovered the aggregate row
coefficients by relative grade:

```text
grade:        0   1   2   3   4   5   6
coefficient: +1  -4  +4   0  +1  -4  +2
```

Their sums against 1, n, and n(n-1)/2 are zero. Their sum against 2^n is 25.
The positive remainder has 16 cross-pair units, eight Kc units, and 32
diamond-top cross-pair units: 56 units over 52 distinct rate classes.

## 2. Independent native semantics and canonicalization

The earlier generator and separate checker shared the production menu and
archive key. The new standard-library-only checker removes that shared
implementation dependency for this finite certificate.

It reconstructs states from:

- explicit ancestor sets for each event;
- a live-token-to-owner map;
- independently implemented enabling rules and T/S/Kc/Ki/F updates;
- a deterministic topological serialization of the full marked causal archive,
  rather than the production recursive-signature key.

It replays the preparation and every supplied event, checks each complete
menu, rebuilds all single-append links between the named states, and licenses
every spectator identification by an actual disjoint append. Matching token
names alone is insufficient: an unchanged input version and the corresponding
full marked endpoint must both agree.

Exact results:

| Item | Result |
|---|---:|
| Native parents | 21, all width four |
| Complete action-context nodes | 322 |
| Reconstructed native links | 28 |
| Licensed spectator identifications | 148 |
| Recomputed rate classes | 174 |
| Strictly positive classes in the zero sum | 52 |
| Total positive integer coefficient | 56 |
| Constant/linear/quadratic RHS coefficients | 0, 0, 0 |

A negative control attempts to identify Kc before and after a retaining move
on the same token names. The owners have changed, so these are new versions;
the checker rejects the proposed spectator identification.

Of the 148 licensed identifications, 100 share no input owner, 32 share one,
and 16 share two. All still have disjoint input-token sets under the declared
contract. This census locates owner-sharing comparisons in the proof. It is
not a minimal-assumption analysis and does not prove that removing just those
comparisons would produce a consistent replacement model.

The saved certificate's SHA-256 is
`c7899a56c705fd5e2b11270e64cc60958cae68f455826648ace300c2596a132c`.
It is unchanged. The original witnesses and model code were not edited.

## 3. Clarification: odds invariance is not statistical independence

The operative axiom is the scalar spectator-odds equation for alternatives a,b
and a spectator c independent of each in the input-version sense:

```text
p(a | X_c) / p(b | X_c) = p(a | X) / p(b | X).
```

The derived common factor permits

```text
p(a | X_c) = chi_X p(a | X).
```

Thus the assumption is not chi=1, unchanged absolute probabilities, or a
factorization of all joint probabilities. The proof permits a nontrivial
common rescaling and removes it through R=q p.

What commutation alone fails to establish is this **relative-odds
invariance**. The distinction is particularly relevant when disjoint versions
have common owners or a common physical preparation. The previous shorthand
about "probabilistic independence" must be read in this precise sense; the
audited proof does not require ordinary statistical independence.

Whether this scalar odds axiom is physically appropriate has not been proved
by the mathematical audit. Nor has the audit identified a unique assumption
to discard. An operator-valued model would also need to demonstrate that its
occurrence probabilities do not simply retain the forbidden scalar package.

## 4. What the result means for tuning

Exploratory tuning was useful for finding feasible finite examples, exposing
their limits, and suggesting the structural identities. It cannot repair
this obstruction: the constant, linear, and quadratic normalization
coefficients cancel identically, leaving a positive sum equal to zero.

Three categories must remain separate in any final account:

1. **Derived constraints and constructions:** justified by a proof under
   stated assumptions, not by a successful fit.
2. **Free state data or empirical law parameters:** allowed to remain free
   if that freedom is honestly stated; they are not falsely presented as
   selected by consistency.
3. **Diagnostic fitting choices:** optimizer outputs and reserve allocations
   used to investigate finite feasibility; they have no automatic status as
   physical laws or a preferred universe state.

This audit eliminates category 3 as a rescue for the unchanged contract. It
does not establish a philosophical requirement that every parameter and
boundary state of every physical theory must be derivable.

## 5. Next decision, without changing the model

The current assumption package is inconsistent with indefinite full-support
growth. Keep its allocation search closed. The next useful work is an
assumption-level analysis: distinguish native commutation, causal/register
matching, and scalar odds invariance, and identify which statements were
derived and which were modelling choices.

In particular, ask whether the programme's actual interface and observer
contracts imply the disputed odds relation for shared-owner, disjoint-version
operations. If they do not, that establishes a missing physical justification;
it does not automatically validate a weaker replacement rule. Any replacement
must be proposed explicitly and checked for normalization, covariance, support,
and compositional consistency. No replacement is adopted in this round.

External mathematical review of the compact proof remains worthwhile before
publication or any claim of novelty. It is not a reason to continue tuning
the already excluded contract while awaiting review.

## Premortem

| Check | Status for scoped verdict | Note |
|---|---|---|
| Analytical first | CLEAN | The reviewer checked each implication and the hand cancellation, not a fit. |
| Observable defined | CLEAN | The audit concerns scalar H, chi, and rescaled action rates, not a new physical observable. |
| Assumptions visible | CLEAN | Full support and scalar odds invariance remain explicit, and are not justified merely by commutation. |
| Algorithm artifact | CLEAN | The new checker shares neither native implementation nor canonicalizer with the generator. |
| Scale | CLEAN | The grade-nine statement is an upper bound; no minimality or general CST/QG no-go is claimed. |
| Alternative explanation | CLEAN | The cancellation is independent of rate tuning and preserves archive dependence. |
| Falsifier | CLEAN | An invalid wide implication, wrong native action, unlicensed comparison, or failed exact cancellation would overturn the relevant step. |

All seven checks pass for the conditional mathematical claim. The premortem
led to an explicit correction of the independence terminology, not a change
to the equations or the no-go conclusion. Documentation separates internal
validation from external peer review and physical justification.

```text
python working/audit_crossed_join_standalone.py
```
