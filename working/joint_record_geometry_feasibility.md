# Joint fresh-record feedback: finite feasibility and a spectator-condition obstruction

## Verdict

Solving the joint equations does better than splicing two laws: **nontrivial
finite feedback can satisfy normalization, unchanged outside probabilities,
and independent-birth consistency simultaneously**. An explicit positive
two-step construction transfers probability between a fork and a chain.

However, that construction fails the record-conditioned Bell-style spectator
condition previously used in the benchmark. A short induction explains why:
in the positive record-diagonal geometry-kernel class considered here,
normalization, that spectator condition, and unchanged unreadable branches
together force the new record's probability feedback to be trivial.

All **13/13 diagnostic checks pass**, confirming both finite feasibility
without that condition and failure of the full previous contract. This is
not an adopted replacement law, an infinite-horizon construction, or a
general theorem excluding quantum or state-dependent feedback.

Sources: [the failed splice](fresh_record_growth_update_audit.md),
[the fixed-record native process](located_record_open_growth_assembly.md),
[D48's positive endpoint-ratio classification](global_holonomy_amplitude_doob_boundary_theorem.md).

## 1. What is included in this joint test

Use the same actual publication branch: two future arms `u,v` above the
prepared base `B`, then a publisher `w` above both. It faithfully records the
new native diamond holonomy `ell` in `U`, with all nine outcomes retained.
The previous audit explicitly checked its complete native copy map. The
current script recomputes that read as a control.

The old record is fixed to its zero sector for the nontrivial example, so
the baseline is the existing future-order kernel `K` with `p=1/3`. For other
old sectors the baseline can be retained. Let `U=0` retain the baseline as
well, and let every nonzero `U` use the same candidate feedback. Earlier
records are not overwritten. These are supplied, invariant record classes,
not newly selected law parameters.

We solve on the state graph of geometry **and the retained U value**. The
new-edge Haar preparation remains the old factorized native map. The feedback
weight can depend on the current geometry and `U`, but not on arbitrary
unpublished cochains or a new quantum channel. Thus this is a genuine joint
test in a restricted diagonal class, not the most general quantum joint
growth/read process.

The publication is a declared test operation, not an autonomous trigger for
every eligible closure. No new observer species or mandatory growth stage is
introduced. The finite horizons below are computational cutoffs, not proposed
physical stopping rules.

## 2. Solve the equations together

For a strictly positive baseline, use D48's endpoint-ratio form

```text
L_U(C,D) = K(C,D) F_U(D)/F_U(C).
```

Normalize the source by `F_U(source)=1`. Independent-history ratios telescope
to the same endpoint automatically. Row normalization is the linear equation

```text
F_U(C) = sum_D K(C,D) F_U(D).
```

If the newborn cannot read `U`, require its probability to stay equal to the
baseline. This adds the linear constraint

```text
F_U(D)=F_U(C)       for a newborn whose precursor omits w.
```

We impose these equations simultaneously, rather than fixing desired branch
weights first and normalizing each row separately. Isomorphic new-event
orders are identified exactly while the prepared source is held pointwise
fixed. All allowed ideals remain in the open menu.

Write `F=1+epsilon v`. The constraints on `v` are homogeneous rational linear
equations. The script computes their exact nullspace and scales a nonzero
direction so every `F` remains positive. This is a feasibility certificate,
not a principle selecting that direction or its scale.

| Additional events represented | Relative endpoint states | Free deformation dimension |
|---:|---:|---:|
| 1 | 6 | 0 |
| 2 | 35 | 1 |
| 3 | 233 | 12 |

Positive, nontrivial two- and three-step witnesses exist. They are independently
solved witnesses: **no common projective infinite sequence is certified**.
We do not resolve the horizon issue by treating a terminal weighting as an
autonomous law.

## 3. Explicit finite feedback that fixes the previous mixed square

For the two-step witness, `F=1` on every nonterminal state and all terminal
states except two:

```text
F(two new incomparable descendants of w) = 3/2,
F(a two-event chain above w)              = 2/3.
```

After the first descendant `a` of `w`, the second birth can be another
descendant of `w` incomparable with `a`, or can extend `a` into a chain.
Their probabilities are:

| Outcome | Baseline / U=0 | Nonzero U feedback |
|---|---:|---:|
| Internal fork | `2/9` | `1/3` |
| Internal chain | `1/3` | `2/9` |

All remaining outcome probabilities are unchanged. Probability `1/9` is
transferred between those two outcomes. Neither result is selected or
postselected; the whole row remains normalized.

All 25 independent-birth squares from the published source pass, including
mixed readable/unreadable pairs. The actual native endpoint edges and
positive amplitudes agree under the newborn-label identification. The old
factor-two splice defect is absent.

For every newborn outside the future of `w`, the coefficient is exactly the
baseline, independently of `U`. States containing only such additional
events have `F=1`; incoming publication weights are therefore not tilted in
this finite construction. One can compose the complete native read with
these complete conditional continuation maps, retaining every `U` outcome.

This is ordinary classical record-mediated geometry feedback with a native
quantum archive. It does not supply an interference observable between
different geometries or demonstrate quantum-gravitational dynamics.

## 4. The retained-record spectator test still fails

At the parent containing one new descendant `a` of `w`, compare:

- a birth with precursor the inclusive past of `w`, omitting `a`;
- a base-only birth, also omitting `a` and unable to read `U`.

The event `a` is outside the union of those precursors. The tested Bell-style
condition says deleting it should leave their probability ratio unchanged,
with the same retained record value. The finite joint witness gives

```text
odds with a present:  (1/3)/(16/81) = 27/16,
odds after deleting a: (1/3)/(8/27) = 9/8.
```

This is a failure **with U retained**, not the earlier failure caused by
forgetting a record or resetting its prior. Normalization and refoliation
pass; the spectator-ratio condition does not.

It is also not evidence by itself of operational superluminal signalling.
The spectator condition compares probability ratios on different parent
causets. Identifying it with a physical signalling condition would require
additional operational and timing assumptions. Conversely, merely giving a
record a causal location does not prove the full model is non-signalling.

## 5. Why a different diagonal joint fit cannot satisfy all three conditions

Here is the scoped all-size argument. Let `K` be the positive normalized
baseline, satisfying the tested spectator ratios. Let `L_U` be a proposed
normalized geometry kernel with the same positive open menu, for a fixed
fresh record. Require:

1. Every precursor omitting `w` has the same probability under `L_U` and `K`.
2. The Bell-style ratio condition holds between readable and unreadable
   alternatives, under deletion outside their union.
3. The full precursor and a base-only precursor are always available with
   positive baseline probability.

For a readable ideal `I`, compare it with the base-only alternative. Delete
everything outside `I`; since `I` contains `w`, it contains the whole fixed
publication source. Both kernels satisfy the same ratio identity and agree
on the base-only alternative. Therefore

```text
L_U(C,I)/K(C,I) = L_U(I,I)/K(I,I) = g_U(I).
```

The feedback multiplier is consequently a function of the reduced precursor
state, not of outside geometry. At the smallest published parent, the only
readable ideal is full; normalization and fixed outside probabilities give
`g_U=1` there.

Induct on parent size. Suppose `g_U(J)=1` on every smaller readable parent.
Normalize at a parent `I`. Every proper readable ideal has multiplier one
by induction, and every unreadable ideal is unchanged by assumption. Only
the full ideal can differ. Since its baseline mass is positive,

```text
1 = sum_(proper J) K(I,J) + K(I,I) g_U(I)
  = 1 + K(I,I) [g_U(I)-1]
```

forces `g_U(I)=1`. Thus `L_U=K` throughout this class.

The script checks this triangular determination on all 233 represented
relative endpoint states. The induction supplies the all-size statement;
the finite check is corroboration. Refoliation was not needed in this last
argument: normalization, the specified spectator condition and unchanged
unreadable branches already suffice.

## 6. What the argument does not cover

This is not a no-go for all CST feedback or all joint quantum processes.
Its domain is a positive geometry Markov kernel controlled by the fixed
fresh record, with independent normalized Haar append factors. In particular:

- New cochain-dependent or non-diagonal instruments need a different joint
  state and locality comparison; normalization need not reduce to the same
  scalar geometry equation.
- Additional evolving records or boundary resources can change what state
  must be retained when deleting a putative spectator.
- A different support family may remove the always-available reference or
  full-precursor alternatives, at the cost of a declared eligibility law.
- A different spectator condition changes the theorem's assumptions.
- “A channel does not read U” need not mean identical conditional observed
  probabilities in a more general state correlated with U. Equality here
  is the explicit branch-level condition for this benchmark class.

None of these changes is adopted here. The fixed-record construction avoids
this obstruction because all of its eligible births already contain the
original controller; there is no unreadable reference branch relative to
that record. A newly created local record introduces precisely that boundary.

## Programme decision

Follow-up: [spectator_operational_locality_audit.md](spectator_operational_locality_audit.md)
checks the primary-source assumptions and native read restriction. Equal-size,
equal-cutoff and zero-crossing-edge controls preserve the failed Bell verdict.
Generic deletion does change endpoint incidence charges, so read matching must
not be asserted without that qualification. The audit distinguishes this
failure from an operational signalling claim and also prices the separate
unchanged-global-next-birth-probability assumption.

The last splice failure did not mean joint normalization was impossible.
The explicit finite construction disproves that stronger suggestion. But it
does not satisfy the full prior locality contract, and the induction says
fitting more coefficients inside this same class will not repair that.

The next useful step is an **assumption audit**, not another parameter scan:
what physical operational principle licenses the spectator-ratio condition
once records and their causal availability are part of the state? Is the
stated comparison preserving all relevant context, and how does it differ
from no-signalling? If that axiom is retained, new work must explicitly leave
the present diagonal/factorized state class or alter support; if it is changed,
the finite witness still needs a genuine all-depth extension. Neither choice
should be made merely to obtain a positive result.

## Premortem and reproduction

The premortem skill required analytic tests first and an explicit finite-horizon
warning. Once the spectator condition failed, promotion to a programme law
stopped. The documentation skill separates the positive finite construction,
its rejected contract, and the limited rigidity argument.

| Check | Status | Finding |
|---|---|---|
| Analytical first | CLEAN | Joint harmonic constraints and the rigidity induction are explicit |
| Observable | CLEAN | Same-outcome branch maps and retained-record probability ratios are separated |
| Added assumptions | Explicit | Fixed source, positive diagonal class and finite horizon are supplied |
| Ordering | PASS finitely | All 25 native independent squares pass for the two-step witness |
| Locality promotion | FLAG | The retained-record spectator ratio fails |
| Scale and alternative explanation | Bounded | Finite classical feedback; no all-depth or QG inference |
| Falsifier | Executed | The odds `27/16` versus `9/8` reject the full contract |

Run `python working/support_joint_record_geometry_feasibility_gate.py`.
[Certificate and explicit weights](support_joint_record_geometry_feasibility_gate.json).
The previous audit certificate is checked and hashed, and native publication
is recomputed. This is not a comprehensive rerun of upstream research.
