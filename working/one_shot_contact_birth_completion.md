# One-shot contact generation across a pre-birth boundary

Date: 2026-09-09. Separate conditional construction; the runnable atomic
baseline is unchanged.

## Result

**A marked pre-birth configuration admits a complete positive continuation
in which a native event creates a new cross-context contact opportunity.**
The release/birth comparisons join to exactly the same subsequent process,
not merely matching two-event probabilities. This extends the existing
[pending-contact law](joint_pending_contact_completion.md) across this
particular earlier boundary.

The required change is before the trigger: lower the competing singleton's
release coefficient and increase the paired context's combined Ki/F
coefficient. Keep the Ki/F ratio balanced. After either branch, use the
existing complete continuation without compensation patches or later resets.

This is one supplied contingent opportunity, not autonomous replenishment.
The initial mark and the rule for its resolution are new, declared data.
At most one pending cross-contact is generated. No seed-to-marked-boundary
law, persistent rearming rule, or emergent geometry is established.

## 1. The smallest marked configuration

At the starting boundary, specify:

- One singleton context A with budget a>0.
- One paired context C=(C0,C1) with budget b>0 and incomparable input owners.
- A's owner incomparable with both C input owners.
- An activation mark on these contexts, a supplied 0<p<1, and a supplied
  child-choice parameter 0<=theta<=1.

Write M=a+b<=1. Any remaining budget belongs to ordinary contexts outside
the marked configuration. Their complete instruments remain unchanged.
No pending matching exists initially. The mark is conditional-law data,
not an added quantum charge or a physical measurement record.

While armed, the marked configuration has exactly three alternatives:
S_A, Ki_C and F_C. Remote ordinary events preserve the mark. The first
marked event consumes it permanently:

| First marked event | Context update | Subsequent contact data |
| --- | --- | --- |
| S_A | Ordinary paired A outputs; C unchanged | Empty pending matching; ordinary continuation |
| Ki_C | C fissions into singleton contexts C0,C1, each budget b/2 | Pending A-C0 with probability theta, or A-C1 with probability 1-theta |
| F_C | C becomes singleton F(C0,C1), budget b | Pending A-F(C0,C1) with probability one |

The native Ki/F maps, charges and old records are unchanged. Ki genuinely
increases the number of contexts here. F instead creates a singleton carrier;
it is not a population-increasing event.

The Ki branch's pending alternatives are marginalized using the existing
common-map posterior rule, not physically sampled into a matching register.
Theta=1/2 treats the two children symmetrically; no parameter is selected
by consistency. The endpoint controls theta=0,1 are also tested.

## 2. Why activating only one outcome fails

Let the armed Ki_C and F_C scalar coefficients be 2f and f. Their ratio is
required by the nonconstant native effects:

    E_Ki = I + G_C/4,
    E_F  = I - G_C/2,
    G_C  = g tensor g.

Suppose A belongs to the post-Ki pending matching with marginal probability
r_K and to the post-F matching with probability r_F. Its subsequent release
coefficients are a(1-p*r_K) and a(1-p*r_F). After S_A, let the same C event
coefficients be 2f' and f'; the paired A outputs initially offer identity-
effect T events, so they cannot cancel an imbalance in G_C.

The two required release/birth comparisons give

    2f * a(1-p*r_K) = x * 2f',
     f * a(1-p*r_F) = x *  f'.

For f,a,p>0 these imply r_K=r_F. This is a necessary condition under the
specified scalar/native menu, not a theorem about arbitrary instruments.
In particular, F-only activation with r_F=1 and r_K=0 is excluded.

A negative control keeps the old source at a=1/3,b=2/3,p=1/2 and forces
both scalar squares. Filling the remaining row with identity-effect T
weight produces a scalar-normalized row with operator effect I+G_C/18.
The nonzero defect is checked on all 81 pair-charge columns. Scalar
normalization alone would miss it.

Our positive construction sets r_K=r_F=1. The child-choice distribution
can differ across outcomes, but the competition for A's release is equal.

## 3. Solve the earlier row, not a later compensation

After S_A, require the unmodified ordinary continuation. Thus the C
coefficients there are 2b/3 and b/3. Write x for the armed S_A coefficient
and f for the armed F_C coefficient. The complete local row and square give

    x + 3f = M,
    f * a(1-p) = x * b/3.

Their unique solution under these assumptions is

    P(S_A) scalar = M*a*(1-p)/(M-a*p),
    Ki_C scalar   = 2*M*b/[3*(M-a*p)],
    F_C scalar    =   M*b/[3*(M-a*p)].

All are strictly positive for a,b>0 and 0<p<1. The combined Ki/F probability
is M*b/(M-a*p), independent of the quantum state, although each outcome
probability individually includes its native charge-dependent effect.

Relative to the ordinary source row, an amount

    Delta = a*b*p/(M-a*p)

is transferred from S_A activity to combined C activity. Total activity is
still M. Physical charge is not transferred by this scalar bookkeeping.
Fixed per-context activity is explicitly released, in accordance with the
[previous obstruction](coupled_activity_obstruction_and_patch.md).

Unlike an after-release compensation, this solution needs no special row
after S_A. The potential future contact is part of the present conditional
law. This is not retrocausation or a literal anticipation by the system.

## 4. Why this is a complete continuation, not a local patch

There are only two modes, read from the marked history: armed and resolved.

**Armed normalization.** The three marked effects sum to M*I because the
Ki/F coefficients have ratio 2:1. Ordinary remote contexts contribute
(1-M)*I. This holds for arbitrary entangled inputs and retained archives.

**Resolved normalization.** Once the mark is consumed, every future row is
exactly the certified pending-contact continuation, including empty matching
as the ordinary case. The mark never rearms.

**Local comparisons.** The only supported factor-disjoint pair of events
inside the armed configuration is S_A against one of Ki_C or F_C. Their
products agree by the equations above. After C first, every pending
alternative contains A, so subsequent S_A deletes the edge in every
component. The posterior becomes exactly empty. After S_A first, C evolves
under the ordinary law with no activation. Both orders therefore reach the
same contexts, nominal budgets, resolved mode and empty posterior, with the
same native endpoint under the standard owner-event relabeling. All future
conditional instruments consequently coincide, not just this square.

**Remote comparisons.** Armed remote events operate on other ordinary
contexts and preserve the marked inputs, budgets and owner relations.
Their coefficients and native maps commute with the marked event. If the
marked event occurs first, the new pending edge contains no remote input;
the ordinary remote update and its coefficient remain the same. The
inherited ordinary law covers comparisons between two remote events.

**Support zeros.** An old unsupported cross-contact cannot become positive
through a disjoint event. Newly enabled A-C contacts use a C output version
created by Ki_C or F_C; the trigger and new contact are causally dependent.
All other armed support changes consume an involved input. Resolved zeros
are covered by the inherited pending-contact proof.

These cases cover every reachable armed or resolved state, with no history
length cutoff. The common positive-root native maps retain the old records.
For the local joins, exact equality of their nonnegative column entries
implies equality of the fixed-positive-root linear maps, hence of the CP
maps on off-diagonal matrix units as well as diagonal states.

This proves a complete conditional law from the supplied marked boundary.
It does not prove compatibility with arbitrary preparations of that mark,
or with additional overlapping marked configurations.

## 5. Exact example and a real cross-contact

Take a=1/3, b=2/3, p=1/2 and theta=1/2. The source scalar coefficients are

    S_A = 1/5,    Ki_C = 8/15,    F_C = 4/15.

Compare C then S_A against S_A then C:

    Ki: (8/15)(1/6) = (1/5)(4/9) = 4/45,
     F: (4/15)(1/6) = (1/5)(2/9) = 2/45.

Their common native charge maps multiply these scalar products. Keeping
the old source instead gives F comparison products 1/27 versus 2/27,
so the earlier-row adjustment is essential under this continuation choice.

The verifier also executes Ki_C followed by the new cross-context Ki(A,C0)
on a neutral charge-basis input. The full recorded history has probability
5/54. The birth, contact and pre-existing record all remain; the pending edge
is consumed. This is an actual positive native history from the supplied
boundary, not just a new line in an event menu.

## 6. Contact supply and its exact limit

Until the mark resolves, its total selection probability at every global
step is M, even during remote growth. Thus it resolves almost surely,
with expected global waiting count 1/M. This is an event-count statement,
not a physical-time claim.

Conditional on resolution, the probability of a C event is b/(M-a*p).
Either C outcome creates exactly one pending edge in every component.
That edge eventually resolves, and its probability of resolving by contact
rather than endpoint release is p. This holds for all payload states because
the combined contact instrument has an identity effect. Consequently

    Pr(ever executing the generated cross-contact) = b*p/(M-a*p).

The example gives 2/5. This is an unconditioned all-future probability from
the marked boundary, not a success rate among selected surviving histories.

The mark is used once and pending edges only disappear thereafter. Thus
there can be at most one such cross-contact. Ordinary internal interactions
may continue indefinitely; they are not counted as new cross-contact supply.

It is legitimate to view the mark as a prearranged contingent opportunity.
What is new relative to a fixed live matching at the starting cut is that
its eligible endpoint versions do not yet exist. The construction does not
derive its own supply of marks or evade the need for boundary data.

## 7. Audit and interpretation guardrails

[Verifier](support_one_shot_contact_birth.py) and
[exact certificate](support_one_shot_contact_birth.json).

Nineteen named checks pass. The 117 source/successor fixtures include unequal
budgets, a live remote context and its growth, three p controls including
p=0, and three child-choice priors. They check 7,722 native disjoint squares:
562 positive and 7,160 zero, plus 105 balanced active pairs. Direct new
join checks cover all 1,458 input columns and 13,122 nonzero entries for
the two local square classes, with retained old records.

The prior certificate and its directly listed sources are hash-verified;
the native charge, orthogonal-record and positive-root audit is rerun.
The previous full fixture census is not rerun. The all-length conclusion
rests on the two-mode proof and the inherited complete law, not these finite
regressions. The p=0 physical source row recovers the ordinary rule.

| Premortem check | Status | Reason |
| --- | --- | --- |
| Analytical first | CLEAN | Operator balance and a two-equation source system precede computation |
| Defined observable | CLEAN | Native enabled input versions, history CP maps and pending cross-contact count |
| Declared assumptions | CLEAN | Mark, parameters, routing and prepared boundary are explicit |
| Order artifact | CLEAN for accepted rule | Both orders join identical full continuations; one-outcome and frozen-source controls are rejected |
| Effect size | CLEAN | Exact source weights, 5/54 history witness and 2/5 eventual-contact probability |
| Simpler explanation | CLEAN | A supplied contingent opportunity is not described as autonomous generation of unlimited opportunities |
| Falsifiability | CLEAN | A nonzero row effect residual, unequal square, or differing continuation after a join rejects the construction |

The premortem rejects the one-outcome activation recipe and prevents the
positive one-shot result from being promoted to a self-organizing universe.
The documentation skill keeps the complete conditional theorem separate
from missing preparation and recurrence claims.

Run from the repository root, without Python -O:

```powershell
& 'C:/Users/matth/AppData/Local/Programs/Python/Python311/python.exe' working/support_one_shot_contact_birth.py
```

## 8. Next research gate

The single birth/contact interface no longer requires a merely local
compensation patch. Preserve this complete one-shot construction as a
positive control.

The next missing mechanism is **creation of an armed configuration by an
earlier native history**, or a rule that renews one after its first use.
That rule must assign compatible probabilities on both sides of its own
activation boundary and resolve competing marks that share a context.
Neither property follows from the present proof. Simply inserting a new
mark whenever the same visible shape returns would be a different law.

Test the smallest repeatable preparation/activation cycle, including the
no-contact branch and all native independent-order comparisons. Do not
replace this question with a larger partner census, a group-size threshold,
or a claim that a supplied mark is emergent spatial adjacency.
