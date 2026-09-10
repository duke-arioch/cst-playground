# Coupled birth/contact: fixed activity is the obstruction, not just fixed rates

## Result

This round strengthens the [previous birth obstruction](seed_contact_birth_obstruction.md):
**allowing every developed-unit event weight to vary still does not permit
positive seed contact if every developed unit must retain its fixed total
activity mI.** Spectator-independence of the fork weight is now a consequence
of the other local equations, rather than an additional assumption.

Releasing that per-unit activity constraint permits an exact positive repair
of the identified birth neighborhood. It retains total normalization, native
charge conservation, quantum profiles, records, support and unit routing.
The repair passes the complete source and immediate-successor rows and all
native squares based at the source. **It is not a global coupled law.**

There are thus three different statuses:

| Claim | Status |
| --- | --- |
| Positive seed contact with fixed per-unit activities, arbitrary individual weights | Excluded under the stated scalar/native contracts |
| Released-activity assignment on the tested birth neighborhood | Exact positive local constraint solution |
| Positive globally consistent growing contact law | Open |

The established branching baseline is unchanged. Its activity budgets were
auxiliary scheduling allocations, not the physical conserved charge. This
round does not relax physical charge conservation.

## 1. Generalized obstruction without frozen individual weights

Use the same actual single-seed history as the preceding certificate. Unit
U is ready to fork and c is the only seed. We additionally evolve a separate
spectator to a genuinely active core Ki/F interface, to avoid vacuous quantum
profile checks later. All of this is replayed in the certified baseline.

The ready unit U has exactly three unfiltered native actions:

- its whole-front Ki fork, with unknown coefficient f;
- a core singleton split, with unknown coefficient x;
- a spectator singleton split, with unknown coefficient y.

All three consume carriers disjoint from S(c). Write f', x', y' for their
coefficients after S(c). None of these six coefficients is held fixed.

Before the fork, c is the only seed. The fixed developed-unit aggregate
effects and normalization force its preparation coefficient to be mc.
The two nonfork actions leave c as the only seed, so its preparation
coefficient after either is also mc. Their event-order squares imply:

```text
x*mc = mc*x', hence x'=x
y*mc = mc*y', hence y'=y.
```

The fixed activity of U gives two complete row identities:

```text
f+x+y = mU
f'+x'+y' = mU.
```

Consequently f'=f. The fork/S(c) square then forces the post-fork preparation
coefficient sc to equal mc. But positive contact in the newborn three-seed
star forces sc<mc by the preceding exact nonnegative-sum certificate.

This closes the fixed-activity loophole left open in the previous report.
Merely retuning the fork, or all the internal probabilities, cannot work
while these per-unit aggregate effects remain fixed.

### Exact summed identity

Let the two row residuals be R_before=f+x+y-mU and
R_after=f'+x'+y'-mU. Let Qx=mc*(x-x'), Qy=mc*(y-y'),
and Qf=f*sc-mc*f'. Then:

```text
Qf + mc*(R_after-R_before) + Qx + Qy = f*(sc-mc).
```

The script verifies this symbolically. Setting the rows and squares to zero
with f>0 forces sc=mc. This is a local normalization argument, not a fitted
inconsistency or a restriction to weights depending only on owner interfaces.

The assumptions retained are the native seed-contact support/routing,
scalar structural-state coefficients, positive required branches, fixed
developed-unit total effects, and the standing disjoint-event contract.
Other supports, operator-valued instruments, or variable activity are not
excluded by this theorem.

## 2. What must change at the identified square

The previous positive seed-cohort control supplies a ratio r=sc/mc with
0<r<1. At the actual unequal-budget witness it gives r=3/5. This is a
diagnostic control value, not a selected coupling.

Keep the source weights f,x,y and its seed coefficient mc for the local
repair. After S(c), the fork square requires f'=r*f, while the other two
squares require x'=x and y'=y. Therefore U's effective activity after S(c)
must be:

```text
mU - Delta, where Delta=(1-r)*f > 0.
```

Keeping every other contribution unchanged would leave the complete row
short by Delta. One explicit compensation is to give the newly prepared
c-unit activity mc+Delta, scaling its complete old conditional instrument
by the same positive factor. This restores the total row to I.

In the exact witness:

```text
f = p9/4
r = 3/5
Delta = p9/10
U activity after S(c) = 1/4 - p9/10
new c-unit activity  = 1/4 + p9/10.
```

Here p9 is the old certified exact positive root coordinate. No rounded
center or new optimizer is used. The effective activity of U stays positive
because only its positive fork branch is reduced by a factor between zero
and one, while its other positive branches remain.

The unit metadata and nominal budget labels are unchanged in this partial
assignment. What changes is their **effective contribution to a normalized
row**. This is not yet a rule for transporting stored budgets along arbitrary
histories, and no such rule is smuggled into the endpoint comparison.

## 3. The local released-activity patch

The patch assigns:

1. The complete old source row.
2. After S(c), the reduced fork coefficient and compensating c-unit scaling
   described above; all remaining old coefficients are unchanged.
3. After the fork, the exact seed-cohort preparation/contact row from the
   previous control, with the other developed units unchanged.
4. After each other source action, the complete old row.

Every row uses the same native maps and the supported unit updates. Charge
profiles are not reset or replaced. The modified fork is unfiltered; scaling
a complete conditional instrument preserves its profile cancellation.

The complete audit has:

- 10 full rows, with 102 positive branches;
- 8 nontrivial active-core Ki/F profile-balance checks;
- 1,180 native disjoint-event source comparisons: 33 positive, 1,147 zero;
- matching routed unit endpoints and native causal shapes under the usual
  event-order relabeling;
- a negative control: reducing the fork without the compensation fails
  normalization by exactly Delta.

All 28 diagnostic checks pass. Row and profile identities are reduced using
the old exact certificate's linear equalities; path products use its exact
binomial identities. The native full-record map conventions are inherited,
with unchanged active flags on compared paths. This is not a fresh dense
matrix enumeration of the entire quantum state space.

The charged spectator is an actual additional baseline history, not an
arbitrarily supplied owner diagram. Its presence ensures that checking
quantum normalization is more than checking scalar sums on unfiltered rows.

### Limit of the positive result

This checks one source, all its immediate successor rows, and every native
square based at that source. It does **not** assign compatible rows to all
deeper histories or audit all squares based at those successors. The
compensation might encounter an obstruction elsewhere. The patch proves
that releasing fixed unit activity removes the identified local obstruction;
it does not prove that variable activity is sufficient globally.

## 4. An all-state formulation to replace depth-by-depth repairs

The useful next target is a single global feasibility problem. Here is a
precisely scoped sufficient family, derived by substitution rather than
imported as an additional physical axiom. Exhaustiveness is not claimed.

Take a positive reference weight W(s,e) equal to the certified baseline
coefficient for old actions. For a legal seed contact between nominal
budgets mi,mj, choose reference weight kappa*mi*mj with kappa>0. This choice
is a supplied reference family, not a derived contact rate. The complete
reference row is deliberately not normalized once contacts are present.

These reference weights obey the old disjoint-order product identities:
old unit products are certified, and a disjoint action does not change the
budgets of the input seed units of a contact. Their native map/support
compatibility is the seed-contact contract already established.

Seek one strictly positive structural continuation function h, invariant
under the native endpoint relabelings, and set:

```text
w(s,e) = W(s,e) * h(s_e)/h(s).
```

The two-event product becomes:

```text
W(s,e)*W(s_e,d) * h(s_ed)/h(s).
```

The intermediate h cancels. All disjoint-event product identities are then
built in, provided h is consistently defined on the common endpoints.
Developed-unit weights and effective activities can change in this family.

### Remaining requirements are linear in h

For every structural state s require:

```text
sum_e W(s,e)*h(s_e) = h(s).
```

This supplies the scalar row normalization. It is not enough on its own:
the quantum profiles must also balance. For an active core pair the
reference Ki/F weights have ratio 2:1 and the native effects are
I+M/4 and I-M/2. After the h transformation their nonconstant coefficient is:

```text
m*pF * (h(s_Ki)-h(s_F)) / (2*h(s)).
```

Thus impose, for every active pair:

```text
h(s_Ki) = h(s_F).
```

These profile conditions plus the scalar row equation cancel all the
nonconstant native profile terms and give the full effect I, not merely a
trace-normalized stochastic row. Both the telescoping and profile identities
are checked symbolically in the verifier.

The target is therefore a **positive, relabeling-invariant solution of one
all-state linear system**, with the exact reference coefficients held fixed.
This is a sufficient family for a joint law, not a theorem that every
possible joint law has this form. Its own positivity/existence question
remains open. No global h, unique boundary condition, or selected kappa is
constructed in this round. Finite feasible truncations alone would not
establish such a solution.

## 5. Programme decision and premortem

The previous suggestion to vary internal weights while retaining fixed
per-unit activity is now ruled out by the stronger identity in section 1.
Do not keep searching that class. The appropriate retained question is
whether a globally consistent variable-activity law exists with the same
native quantum maps, records and contact support.

The local patch is a diagnostic baseline for that question. Do not promote
it by extending one depth at a time. The balanced positive continuation
system in section 4 is a specific all-state candidate formulation to attack;
another global construction could also be considered with its assumptions
declared.

| Premortem check | Status | Note |
| --- | --- | --- |
| Analytical first | CLEAN | Summed row/square identity decides fixed activity before fitting |
| Observable | CLEAN | Effective scheduling activity is distinguished from physical charge |
| Hidden assumptions | CLEAN | Fixed activity is exposed; reference potential family and compensation are supplied |
| Order artifact | FLAG: fixed-activity class stopped | Individual retuning cannot satisfy the complete row/square system |
| Effect size | CLEAN | Exact identities and certified-root expressions, not simulated rates |
| Alternative explanation | CLEAN | The obstruction is an auxiliary scheduling restriction, not a universal ban on interaction |
| Falsifiability | CLEAN | Complete local row/square audit, charged spectator and uncompensated negative control |

The premortem stopped the fixed-activity attempt. The documentation skill
keeps the positive neighborhood repair distinct from a global law. There
is no first-principles rate selection, new Bell-causality result, geometry,
continuum, QG or literature-novelty claim.

[Verifier](support_coupled_activity_gate.py) and
[exact output](support_coupled_activity_gate.json).

Run with existing dependencies, without -O:

```powershell
& 'C:/Users/matth/AppData/Local/Programs/Python/Python311/python.exe' working/support_coupled_activity_gate.py
```
