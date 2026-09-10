# History at a reunion: accessible state, legal reads, and existing fusion feedback

## Outcome

**There is a small, exact state-mediated history response in a later fusion
under the unchanged baseline law.** A new history counter or readout is not
needed for this witness. It does not turn the immediate constant-weight
reunion into a history-dependent event, and it does not establish curvature.

The audit separates four claims:

| Claim | Result |
| --- | --- |
| All accumulated event counts can be recovered from the reunion's two input charges | False on the tested family; exact indistinguishable histories exist |
| Some history information reaches those charges | Yes, as different reduced states after two core repeats |
| A local charge read can be made consistent | Yes, as an explicitly supplied complementary read refinement, not an adopted growth rule |
| Existing dynamics can carry a history dependence into a later F choice | Yes, with no refinement or parameter change, on a supported conditional continuation |

The [script](support_reunion_history_access.py) passes 24 checks. Six actual
full-retained-state replays agree with the analytic reduction; two new
read-refined square controls check 7,290 input columns and 13,122 output
entries with exact rational/symbolic coefficients. The
[JSON](support_reunion_history_access.json) includes exact results and hashes.

## 1. Three different meanings of available information

The [previous family](causal_reunion_event_balance_audit.md) has k core
repeats `T T Ki` and l spectator repeats `T T F S` before a cross-context
Ki reunion. The declared initial state is the old neutral seed, not an
arbitrarily prepared mathematical input.

The full marked structural log determines the ancestral counts and heights.
The current scalar growth code consults only the old owner/role interface,
not those counts. Its full quantum archive retains the charge records, but
the native subsequent maps act on selected live carriers and append fresh
records; they do not automatically read old archive slots.

Consequently, being computable from the complete archive does not mean a
quantity is encoded in the two input charges or is an implemented local
control. Persistent carrier names and execution-index owner IDs must not
be interpreted as locally readable physical age counters.

In what follows, the two input-charge Hilbert spaces are identified by the
core/spectator roles. Statements of indistinguishability concern that selected
pair, not the complete archive, all four live carriers, or every conceivable
internal observer algebra.

## 2. Exact reduced state for the repeatable family

Write core charges as a,b and spectator charges as c,d. Immediately after
the two context splits, the diagonal weights are uniform on
`a+b+c+d=0` over G=F3^2. The native split records its input charge.

For the core pair, the active Ki factor is

```text
f(a,b) = 1 + g(a)g(b)/4,
g(0)=1, g(nonzero)=-1/8.
```

Each conditioned core repeat multiplies the weights by f and normalizes.
Its scalar event coefficient cancels in the conditional state. The three
possible f values are 5/4 (both zero), 31/32 (exactly one zero), and 257/256
(neither zero). The spectator repeat is unfiltered; its final S supplies a
uniform single output charge conditional on every incoming total charge.

Define

```text
A_k = (5/4)^k + 8(31/32)^k
B_k = (31/32)^k + 8(257/256)^k
Z_k = A_k + 8 B_k.
```

The two selected reunion inputs a,c have the exact reduced state

```text
rho_(k,l) = diag(r_k) tensor I_9/9,
r_k(0) = A_k/Z_k,
r_k(a != 0) = B_k/Z_k.
```

In particular it is independent of l. These are full reduced density
matrices, not a diagonal approximation: the retained input-charge records
and the two unselected carriers make distinct selected-pair basis terms
have orthogonal environments. The script explicitly checks this condition
before using the diagonal shortcut, and refuses it if off-diagonal terms
could survive. The evolving full pure state is never replaced by this
reduction.

The formula applies to all nonnegative integer k,l by the native repeat-word
argument. Exact full-state replays check k=0,1,2 and l=0,1; they do not by
themselves prove the all-repeat statement.

### What can and cannot be read

At k=0 and k=1, A_k=B_k=9, so both selected-pair states are exactly I_81/81.
Three extra core events have occurred, but no measurement confined to this
pair can distinguish these two histories. No such measurement can determine
l either, at any fixed k. The structural archive can still distinguish them.

At k=2 the pair differs from k=0. Its exact trace distance is

```text
D(rho_2,rho_0) = 7/9225 = 0.0007588075880758808.
```

This gives a bound on single-copy outcome-probability differences, not an
event-count estimator with perfect accuracy. Every finite-k pair state is
full rank, so distinct ones cannot be perfectly distinguished from one copy.
The history signal is created by conditioning on the prescribed core Ki
outcomes. It is not a demonstration that more elapsed events in general
produce this signal, or that these histories are typical.

## 3. A legal local read, clearly separated from dynamics

As a diagnostic, take the symmetric predicate P: at least one of the two
incoming charges is zero. It is invariant under swapping the inputs and
under all 48 GL(2,3) transformations. It is diagonal in the native charge
basis, hence compatible with the existing charge-character action. This
does not assert an additional symmetry under physical charge translations.

The native Ki already copies both incoming charges into its fresh edge
records. Thus this same predicate can be evaluated on those actual records
after the reunion. Its probability is

```text
Pr(P=1 | selected reunion, k) = 1/9 + (8/9) A_k/Z_k.
```

The difference k=2 minus k=0 is 56/83025, approximately 0.000674496.
Evaluating it externally is not automatic internal publication.

A conditional read extension can be defined with projectors P_1=P and
P_0=I-P. If K_e is an old Ki branch map, use K_(e,z)=K_e P_z. Then

```text
sum_z K_(e,z)^dagger K_(e,z) = K_e^dagger K_e.
```

This identity holds for active as well as unfiltered Ki because their effects
are diagonal. All other branches remain unchanged; the complete old row
effect is preserved. Live charges are unchanged. One may retain the z flag
coherently, or treat it as an instrument outcome with the corresponding
conditioning. These are different access interpretations.

For a composition-safe specification, apply the same symmetric rule to every
Ki, rather than identify one event by a scheduler-dependent name. Disjoint
events do not change the selected input charges of one another; the added
local read maps commute on those factors. Together with the old native
square identities this extends the order argument. Two direct full-column
controls cover an active Ki against spectator S and two disjoint cross Ki
events, including retained old and new records.

Two limitations are essential:

- The added flag/read rule is a supplied conditional extension, not installed
  in the simulator or used in the positive feedback witness below.
- Summing the read outcomes preserves the old *effect*, not the old complete
  quantum channel. Discarding the flag dephases full-output coherences between
  its sectors. A coherent retained implementation is an enlarged isometry,
  not an assertion that reading has no backaction.

Both read outcomes correspond to the same causal Ki append. Their combined
reunion probability is still p23. This read construction alone does not
choose a different causal geometry.

## 4. Existing history-to-fusion feedback, with no new read

Starting from each actual pre-reunion full state, execute the old cross Ki.
Let its core input be a and its spectator input c. The untouched core partner
b now shares a core role with c; a has moved to the spectator role. The old
support permits the following continuation:

```text
T(b)             advance the lower owner of the new core pair
Ki(b,c)          the existing active core instrument
T(b), T(c)       either permissible order
inspect F(b,c)   existing alternative at the resulting active core interface.
```

The first T(b) is scheduled after the cross reunion but is causally
incomparable with it; it does not consume the reunion's output. The subsequent
Ki(b,c), and hence the inspected F, are causal descendants of the reunion.
No arbitrary global elapsed-time comparison is involved.

Importantly, the memory here is carried in the retained live state, including
the previously *unselected* b carrier. This is not a proof that the original
selected pair alone causally transmits the whole effect. It is an actual
integration of an old core memory with the delivered spectator carrier.

At the first new core Ki, b has zero probability r_k(0), while c is uniform
and independent of b. Its mean profile is one, but conditioning creates
correlations through `1+g(b)g(c)/4`. The next active F reads those correlations.
Its exact mean effect factor is

```text
E_F(k) = 1 - (1 + 63 r_k(0))/4096.
```

All six tested continuations have the same old scalar coefficient p146.
Consequently their next-F probabilities are p146 times this factor. The
actual full-state replay, with every old record retained, gives

```text
E_F(0) = E_F(1) = 511/512
E_F(2) = 4190151/4198400
E_F(0) - E_F(2) = 49/4198400.
```

Using the old rational root enclosure, the corresponding absolute probability
decrease is certified in

```text
[1.7376574566184714e-6, 1.737657478357613e-6].
```

That is about 1.74 per million, or 0.000174 percentage points. It is exact
and nonzero, but small. The chosen suffix is a conditioned supported history,
not an averaged prediction or a claim about typical runs. Its probability
has not been discarded from a purported ensemble calculation.

Normalization and native order consistency here are those of the unchanged
certified law; the competing active Ki/F effects balance at operator level.
No feedback coefficient, counter, state reset, terminal condition or read
flag has been added. The closed formula also has a finite conditional limit
as k grows: r_k(0) tends to one and E_F tends to 63/64. This is not critical
behavior, a continuum limit, or evidence that repeated histories are common.

## 5. Why an isolated extra reunion bias would not be legitimate

For comparison only, change one reunion effect to
`p23 [I + delta (P - 17 I/81)]` while leaving every other branch unchanged.
The row residual is exactly `delta p23 (P - 17 I/81)`. Its eigenvalues are
proportional to -17/81 and 64/81, so it is nonzero for nonzero delta. Yet its
expectation on I_81/81 vanishes. Checking only the uniform state would miss
this operator-normalization failure.

This rejects an isolated modification with all other effects fixed. It does
not reject every compensated structural response or operator-valued growth
law. The complementary read above illustrates the distinction: it is a
complete instrument, but it does not alter aggregate event selection.

## 6. Programme decision

The earlier immediate-reunion result remains correct: that event has constant
probability. The stronger claim that history cannot affect subsequent
growth is now explicitly false in this architecture. Different conditioned
histories can alter live charge statistics, and the existing later instrument
can use them to alter a fusion probability.

What is still absent is a derived response to ancestral count or causal depth
as such. Some count distinctions are invisible to the selected charges;
others become statistical state differences because of the specific native
processes. History length is not interchangeable with process identity.

The next useful geometry-facing test is to compare **complete normalized
distributions of future unlabelled causal orders** from these actual states,
including every branch. Ki and F initially append the same parent-related
event, despite retaining different live resources, so a different F weight
alone is not yet a different unlabelled event geometry. The test must follow
the difference far enough to affect causal relations, without conditioning
on only the displayed suffix or merely plotting charge/record differences.

There is no reason to keep increasing k to reconfirm a derived formula.
Cross-unit confinement, a volume interpretation, dimension and curvature
remain separate unsolved issues.

## 7. Premortem, scope and reproduction

| Check | Status | Note |
| --- | --- | --- |
| Analytical first | CLEAN | Exact reduced-state and response formulas precede interpretation |
| Defined observable | CLEAN | Selected-pair state, explicit charge predicate, actual F probability |
| Hidden assumptions | CLEAN, scoped | Neutral seed and native types retained; optional read clearly supplied |
| Algorithm artifact | CLEAN | Full-state replay; inherited covariance; independent local-read squares |
| Effect size | CLEAN | Small certified probability change reported without inflation |
| Simplest explanation | CLEAN, scoped | Conditional quantum filtering explains it; no gravitational interpretation claimed |
| Falsifiability | CLEAN | Equal pair states defeat perfect count reads; a zero F difference would defeat the feedback witness |

The premortem prevents calling the read a geometry law or the small response
curvature. The documentation skill separates existing dynamics, optional
access, and open geometry. A trivial unmatched parenthesis was corrected
during the debugging pass before substantive execution; no failed scientific
check was removed or weakened.

```powershell
& 'C:/Users/matth/AppData/Local/Programs/Python/Python311/python.exe' working/support_reunion_history_access.py
```

The command checks prior hashes and the exact root read-only and regenerates
only this audit's JSON. It neither edits old source/certificates nor modifies
the runtime or its saved demo traces. Native-map conventions and old all-depth
composition are inherited; the new column controls are finite checks, not a
fresh proof of every previous result.
