# Fresh decisions obey a conditional response law, not a reset law

## Verdict

The response calculation extends to every core-decision interface in the
existing positive guarded component. The earlier, more restrictive charge
identity does **not** apply at every fresh decision. One allowed exchange
already leaves its input sector; the failure persists after both core owners
are renewed. Returning to a decision is not returning to the original state.

This is a scope classification within the supplied model, not a new dynamics
proposal. The generalized identity follows analytically from the existing
effects. The finite audit checks the hypotheses over the complete 58-interface
component, including its 20 core-decision interfaces; it is not a deeper history
scan. Twenty-one named checks pass, including a rerun of the existing positive
law certificate. No rate is fitted or newly selected.

## 1. The identity at an arbitrary delivered decision state

Fix one current interface whose two core carriers have incomparable owners.
Call its normalized delivered state rho, including any spectator and archive
correlations. A and B below mean the **current** core carriers, not necessarily
the initial carriers with those names. Define:

| Symbol | Definition |
| --- | --- |
| u | Input probability q_A=q_B=0 |
| m | Input expectation of g(q_A)g(q_B), with g(0)=1 and g(nonzero)=-1/8 |
| b | Scalar weight of core F; core Ki has weight 2b |
| s | Sum of scalar weights of all supported within-spectator actions |
| G | Next event is core Ki or a supported within-spectator action |
| Z | Probability of G |
| Y | Probability both current core charges are zero at output, conditional on G |
| H | Probability the next event is core Ki or core F |

Every branch in G preserves the same two core charge factors. Spectator-only
maps are trace-preserving and disjoint from those factors. After discarding
spectator outputs, even a correlated input contributes s times its input core
marginal. This uses the complete spectator channel, not conditioning on one
of its internal outcomes.

The native core effects are I+M/4 for Ki and I-M/2 for F, where
M=g(q_A)g(q_B). Their weighted sum is 3b I. The zero-pair projector has
M eigenvalue 1. Consequently:

```text
Z  = (2+m/2)b+s
ZY = u(5b/2+s)
H  = 3b

6 Z (Y-u) = u(1-m) H.
```

The final line eliminates b and s. It is an observable consistency relation,
not a selection of their values. It requires neither core neutrality nor a
singleton spectator. It holds for arbitrary delivered density operators
because these effects and the charge read are diagonal; off-diagonal input
coherence does not contribute to these particular probabilities. It does not
say that u and m describe the full quantum state.

The interface census contains five singleton spectators, three common-owner
pairs, five comparable-owner pairs, and seven incomparable-owner pairs. Their
supported spectator menus satisfy the required trace-preservation and core
disjointness. The audit checks 711 spectator input columns and 1,620 core
effect columns (81 per decision interface). Native column orthogonality and
the law certificate remain inherited, checked dependencies.

This is a conditional statement at any occurrence of an audited interface,
regardless of how long its history is. It does not justify pooling unlike
contexts and substituting averaged u, m, H into a nonlinear identity. Nor is
the marked-boundary diagnostic asserted to be available to every internal
observer. Event records remain orthogonal and retained globally; the coarse
read traces records, rather than coherently adding histories.

## 2. What the previous charge identity additionally required

For a singleton spectator in the globally neutral live-charge sector, define:

```text
t   = input probability exactly one core charge is zero
ell = input probability the core total charge is nonzero
m   = (1+63u-9t)/64
d   = 1-u-t/2-ell
X   = total scalar weight of cross-role exchanges = 1-3b-s
L   = unconditioned probability the current core total is nonzero
      after the next event, including every event branch.
```

There are five singleton decision contexts, numbered 0, 4, 38, 42 and 43 in
the existing census. Context 0 has two exchanges whose equal scalar weights
are forced by its state-action symmetry. The other four have no exchanges.
We therefore do not impose a new equal-rate hypothesis on this component.

Global neutrality makes the singleton charge minus the core total. Under
paired equal exchanges, the averaged post-exchange nonneutral probability is
1-u-t/2. Core and spectator-only actions preserve their respective totals.
Thus the full row gives:

```text
L = ell+d X

(2-m)d Z(Y-u) = u(1-m)[d(1-Z)-(L-ell)].
```

All 405 globally neutral charge columns across these five contexts verify
this calculation against the actual native maps. This is not a result for
arbitrary spectator width or asymmetric exchange menus outside this class.
The polynomial form is intentional: d may vanish or be negative.

When the core total and singleton charge are zero, ell=t=0. Then the corrected
identity reduces to (1-u)/64 times the previous neutral-sector identity:

```text
(127-63u) Z(Y-u) = 63u[(1-u)(1-Z)-L].
```

No division by 1-u is used to infer the endpoint u=1; the old formula is
separately trivial there in this sector.

For precision, the exact residual of that old formula outside its guaranteed
sector is:

```text
R_old = (127-63u) Z(Y-u) - 63u[(1-u)(1-Z)-L]
      = u[63 ell(1-X) + (9/2)t b - (63/2)t X].
```

Neutrality is sufficient, but accidental cancellations outside that sector
are possible when exchanges are present. At no-exchange singleton contexts,
the residual is u[63 ell+(9/2)t b]. For u>0 it is strictly positive whenever
ell>0. Thus the failure there is structural, not roundoff or a poor rate choice.

## 3. Reachable counterexample, including genuinely refreshed owners

Start from the previous preparation: mass 1/2 on (0,0,0), and mass 1/16 on
each (q,-q,0) for the eight nonzero charges, with the existing matching records.
Apply the supported unfiltered cross-role Ki(A,C). The new core is B,C and
the singleton spectator is A. This is a core-decision interface with:

```text
u=1/2, m=7/16, t=ell=1/2.
```

No cross-role exchanges are supported in that resulting context. Its full
next-event row gives:

```text
s=1-3b, Z=1-25b/32, ZY=1/2-b/4, L=1/2
R_old=9b/8+63/4 > 0.
```

The general response identity and corrected singleton identity both still
hold. Global live charge is conserved. It is the role partition's charge
sector that changed, not total conservation.

To exclude an ambiguity in the word "fresh", continue with core Ki(B,C),
then T(B), then T(C). Both current core owners are now new. Direct native
replay, keeping all records, yields:

```text
u=40/71, m=289/568, t=ell=31/71
R_old=(1240/5041)(63+9b/2) > 0.
```

Renewing the owners has not repaired the sector assumption. The certificate's
strict positivity and the native positive effects make these finite supported
histories nonzero-probability witnesses. No external reset was inserted.

## 4. Positive controls: return without reset

Two native histories do return to the original structural interface in the
required neutral sector, but they deliver different charge states:

| Conditioned native history | Delivered u | Delivered m | ell and t |
| --- | --- | --- | --- |
| Ki(A,B), T(A), T(B) | 320/577 | 20737/36928 | Both zero |
| F(A,B), split its output, T on each split carrier | 1/9 | 1/8 | Both zero |

The old identity passes with these **updated** populations, not with the
original u=1/2. Fine-history scalar factors cancel on conditioning, as in the
earlier normal-form result. The F/split history redistributes live charge
through native maps while its records retain the earlier inputs; it does not
reset the complete universe-state.

These are two explicit renewals, not a classification of every first-return
history or a derivation of a stationary distribution. The existing recurrence
theorem concerns supported exchanges and decisions, not repeated neutral
preparation.

## 5. Premortem and claim limits

The proposed extension was a question to test, not a premise of a new model.
The blanket claim that every return restores the old formula is rejected;
no computation below that claim is used to infer stationary physics.

| Check | Status for the scoped result | Note |
| --- | --- | --- |
| 1. Analytical test first | CLEAN | Effects give the general identity and the exact old-formula defect before any scaling study. |
| 2. Observable well-defined | CLEAN | A fixed current interface supplies common core factors; G and rejection form a complete diagnostic instrument. |
| 3. Smuggled assumptions | CLEAN | Supplied roles, profiles and guarded component are explicit; neutrality is tested, not presumed preserved. |
| 4. Physical vs artifact | CLEAN | Exact operator relations and native replays replace sampling; no physical-time or geometry claim is made. |
| 5. Effect size | CLEAN | The counterexample residual is exact and strictly positive, not an estimated small signal. |
| 6. Simplest alternative | CLEAN | Selection and charge redistribution explain the results; no emergent mechanism is claimed. |
| 7. Falsifiability | CLEAN | A failed spectator TP column, core effect, normalization, or replay residual invalidates the corresponding statement. |

All seven checks are clean for the restricted conclusion. This does not
rescue the rejected reset interpretation. The general formula is a consequence
of the chosen instrument profiles, not independent evidence for those profiles
or an empirically tested law of nature.

No unique rates, dynamically closed moment set, neutral-sector recurrence,
stationary state, observer trigger, continuum geometry, or QG theory is derived.
The result applies within the existing prepared guarded component, not to
arbitrary supplied causet boundaries; the earlier outside-boundary obstruction
is unchanged.

## 6. Reproduction and next question

Run from the project root with Python and the existing SymPy dependency:

```powershell
& 'C:/Users/matth/AppData/Local/Programs/Python/Python311/python.exe' working/support_guarded_exchange_fresh_decision.py
```

[The script](support_guarded_exchange_fresh_decision.py) writes
[the exact certificate](support_guarded_exchange_fresh_decision.json): 21 named
checks pass, with source hashes, the complete decision census, rational replay
moments, and symbolic residuals. The existing 19-check positive-law certificate
is rerun; the preceding coarse-gate script and output hashes are checked.
No optimizer or new rate search is run.

The next useful question is **dynamical closure**, not another depth:
do these few charge statistics determine their own updates under the existing
exchange, split and core-decision maps, or can two delivered states agree on
them and evolve differently? First seek an exact separating pair or a closed
observable space. This would distinguish a compact recurrent response theory
from one requiring additional charge correlations and context. It must not
assume that the response identity already supplies that closure.
