# Seed contact requires coupled birth weights under fixed unit activity

## Outcome

**There is no strictly positive scalar seed-contact extension of the current
branching process that retains all developed-unit event weights.** This is
an exact finite obstruction, not a failed fit or a seed-count approximation.

The proof needs less than freezing every old coefficient. It uses:

- each developed unit contributes its fixed total effect mI;
- the fork coefficient is unchanged by preparing an untouched remote seed;
- the existing seed maps/routing and exact disjoint-event identities;
- normalized rows and nonnegative scalar coefficients, with the required
  seed contacts positive.

Under the first, third and fourth conditions, positive contact instead forces
the fork coefficient to depend on that remote seed's availability. Thus a
genuine joint law must revise the growth weights, the activity-budget
structure, or another explicitly named assumption. This is not a theorem
against all inter-unit interaction or all possible joint laws.

The [previous branching baseline](atomic_exchange_branching.md) remains
unchanged. The [seed-contact support](cross_unit_exchange_obstruction.md)
remains kinematically viable. No new global inter-unit probability law is
accepted in this round.

## 1. The actual boundary

The verifier replays the saved single-seed history to four seeds, prepares
three of them into developed units, and brings one developed unit to its
native whole-front fork. Let c be the remaining seed.

Immediately before the fork:

- c is the only seed, with budget mc = 1/4;
- all other units are developed and retain their total budget contributions;
- the selected fork has coefficient f = (1/4) times the old exact root
  coordinate p9;
- c's owner is incomparable with both fork-input owners.

The fork creates two seed children a and b, each with budget 1/8. Their
owners coincide, but are incomparable with c's owner. The seed-contact
graph is therefore the three-vertex star:

```text
a -- c -- b        a and b share an owner, so have no native Ki contact
```

All other units remain developed spectators. They are not removed from
the normalization, stopped, or made terminal. Their total contribution is
subtracted using the stated mI contract.

The proof below allows general positive mc, ma and mb. The actual replay
uses mc=1/4, ma=mb=1/8; equal budget for all three seeds is not assumed.

## 2. What a one-seed or two-seed row forces

Write s_i for the scalar coefficient of seed preparation S(i).
The coefficients may depend on the complete structural history. We do not
identify histories merely because they have the same number of seeds or
owner-interface type. They are scalar multipliers of the stipulated native
maps, not charge-dependent operator filters or newly measured records.

If i is the only seed, developed units contribute (1-mi)I and no seed contact
exists. Normalization forces s_i=mi.

For two seeds i,j with no legal contact, normalization and their preparation
square give:

```text
s_i + s_j = mi + mj
s_i*mj = s_j*mi.
```

Consequently s_i=mi and s_j=mj. The singleton weights in the second equation
come from the preceding one-seed row argument, not a chosen rate ansatz.

For two incomparable seeds with contact coefficient q, the same argument
gives:

```text
s_i + s_j + q = mi + mj
s_i*mj = s_j*mi
s_i = mi * (1 - q/(mi+mj)).
```

A positive contact reduces each preparation coefficient below its budget.
This is an exact consequence of these row and square constraints.

## 3. The three-seed star forces suppression

At the post-fork star, let the preparation coefficients be sc, sa, sb and
the two contact coefficients be za and zb. Let qa be the contact coefficient
in the two-seed state after S(a), and qb its counterpart after S(b).
These are distinct full-history weights; they need not be equal.

Preparing c leaves the co-owned a,b pair with no contact, so the subsequent
preparations have coefficients ma and mb. Preparing a instead leaves the
incomparable pair c,b. Using the two-seed result and the S(c)/S(a) square:

```text
sc*ma = sa*mc*(1 - qa/(mc+mb)).
sc*mb = sb*mc*(1 - qb/(mc+ma)).
sc + sa + sb + za + zb = mc + ma + mb.
```

Eliminating the pair-preparation coefficients gives the quantitative identity:

```text
P = za + zb + sa*qa/(mc+mb) + sb*qb/(mc+ma)
sc/mc = 1 - P/(mc+ma+mb).
```

Every term in P is nonnegative. Positive source contact makes P>0, hence
sc<mc. The verification script checks this as an exact symbolic combination
of the row and square residuals, not by substituting fitted probabilities.

Equivalently, imposing sc=mc forces a sum of nonnegative terms containing
the positive source contact to vanish. That is the obstruction certificate.

## 4. Attaching the fork gives the contradiction

Before the fork, c is the only seed and its coefficient is mc. Let f_before
be the fork coefficient while c remains a seed, and f_after the coefficient
of that same fork after the remote S(c). The native fork and S(c) consume
disjoint carriers and have matching two-order maps and routed endpoints.
Their scalar square is:

```text
f_before * sc = mc * f_after.
```

The frozen developed-unit law has f_after=f_before>0, which forces sc=mc.
Section 3 requires sc<mc. No assignment of strictly positive seed-contact
and preparation coefficients can satisfy both.

Importantly, this is not just the old uniform-pool rejection. No common
contact rate, smooth perturbation, symmetry of seed rates, or finite
owner-state ansatz enters the proof.

If developed units retain their total activities but their individual
weights may change, the same calculation instead supplies a necessary
growth/contact relation:

```text
0 < f_after/f_before = sc/mc < 1.
```

The fork must have a larger coefficient while the remote seed is still
available than after it prepares. This does not determine either coefficient
or show that all remaining equations can be solved. It is a necessary local
constraint on a prospective joint law, not a constructed dynamics or a
new Bell-causality conclusion. No physical causal influence is inferred
merely from comparing structural-state coefficients.

## 5. Positive control: contact within a fixed cohort

To distinguish the birth obstruction from an error in the seed-contact
equations, the verifier constructs a positive rational solution of the row
and seed-event square constraints on the star and all its
seed-preparation/contact descendants **without new seed arrivals**.
Developed-unit actions contribute to each row, but their evolving histories
are not enumerated in this control. This is a restricted constraint solution,
not a second accepted process with those actions somehow switched off.

Give every legal seed contact unnormalized base coefficient kappa, and each
seed preparation its budget mi. On this cohort define:

```text
h(state) = 1 + sum_over_legal_contacts_ij kappa/(mi+mj)
preparation coefficient = mi * h(next)/h(state)
contact coefficient     = kappa * h(next)/h(state).
```

Any contact in this star leaves no further legal seed contact. Preparing a
seed gives either a smaller star/pair or a contact-free boundary. These facts
make the finite recursion exact: the seed coefficients sum to the current
seed budget. Developed units' frozen aggregate contributions complete the
row to I. The potential ratios telescope in every preparation/contact square.

The diagnostic choice kappa=1/8 gives, on the actual unequal-budget star:

| Action | Coefficient |
| --- | ---: |
| S(c) | 3/20 |
| S(a), S(b), each | 1/10 |
| Ki(a,c), Ki(b,c), each | 3/40 |
| Other developed units, total | 1/2 |

These sum to one. The script checks all 58 history boundaries, 57 positive
edges and 22 disjoint positive native squares in this preparation/contact
continuation. This is exhaustive for that finite control, not for growing
units. No new numerical fit was performed; kappa is a supplied diagnostic
parameter, not a selected constant.

Attaching the unchanged old fork fails: the preparation coefficient changes
from 1/4 before birth to 3/20 after it. The two fork/preparation path factors
have ratio 3/5. Ordinary seed-contact consistency succeeds; birth covariance
is precisely where this control stops. The general theorem does not depend
on the potential form or on kappa.

## 6. Verification, assumptions and next decision

[Verifier](support_seed_contact_birth_obstruction.py) and
[exact output](support_seed_contact_birth_obstruction.json).

All 26 diagnostic checks pass. They cover source preservation, a complete
single-seed witness replay, owner incomparability, the unchanged old fork
coordinate, all required preparation/contact menus, native square endpoints,
the symbolic nonnegative-sum certificate, and the positive cohort control.
The old positive-root certificate and full native-map conventions are
inherited from the saved verified baseline; they are not independently
rederived in this script.

The theorem's activity-budget assumption is load-bearing. If a joint law
changes developed-unit total effects, uses different event support/routing,
introduces new instruments, or changes the independent-order contract, the
present proof does not apply without modification. Allowing arbitrary scalar
coefficients for *both* seed events and developed-unit events is still open.

The conclusion is therefore: **stop attempting a seed-rate-only extension
of frozen developed-unit dynamics.** If we continue on the fixed-budget
architecture, formulate the coupled birth/contact weight problem with the
necessary ratio above from the start, checking internal normalization,
profile balances and all disjoint-event identities together. Changing one
fork coefficient to repair this square alone would not be a valid law.

| Premortem check | Status | Note |
| --- | --- | --- |
| Analytical first | CLEAN | Exact small-boundary constraints, no simulation or fit |
| Observable | CLEAN | Scalar coefficients of specified native instrument branches |
| Hidden assumptions | CLEAN | Fixed unit activity and spectator-independent fork explicitly isolated |
| Order artifact | FLAG: frozen extension rejected | Required birth/preparation products cannot agree |
| Effect size | CLEAN | Exact sign certificate; diagnostic ratio 3/5 is not a measured physical rate |
| Alternative explanation | CLEAN | Budget/normalization compatibility explains the result without geometry claims |
| Falsifiability | CLEAN | Full-history witness, symbolic identity and positive cohort control |

The premortem stops the frozen-law extension. The documentation skill keeps
the necessary growth/contact coupling separate from a sufficient joint law.
There is no continuum, geometry, universal interaction no-go, or literature
novelty claim.

Reproduce with the existing environment, without -O:

```powershell
& 'C:/Users/matth/AppData/Local/Programs/Python/Python311/python.exe' working/support_seed_contact_birth_obstruction.py
```
