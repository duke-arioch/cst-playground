# Cut consistency and isolated spectators

## Outcome and limits

**15 diagnostics pass, including expected rejection controls.** There is a
positive result, but its resource restriction matters:

- A supplied cap of two live regular carriers admits an exact, indefinitely
  extendible event-count law. Its earlier probabilities agree across cuts.
- Two explicitly isolated copies preserve local choice odds in the presence
  of each other and satisfy independent-order squares.
- The unrestricted positive-weight menu does not admit the same stationary
  active-configuration eigenfunction construction with one finite constant.

The cap, isolation, operation weights and positive eigenvector are diagnostic
choices, not adopted programme rules or a derived cosmological state. The
positive control answers an existence question for a restricted model. It
does not solve the unrestricted occurrence problem from the
[preceding normalization audit](split_occurrence_normalization_audit.md).

## A finite active description, with an infinite archive

Keep T, S, Kc, Ki, F, but disable S whenever two carriers are live. Transport
continues indefinitely; no archived event or edge is deleted. With one or two
live carriers, enabling depends on four active ownership classes:

1. One live carrier.
2. Two co-located carriers.
3. Two carriers at distinct comparable owners.
4. Two carriers at incomparable owners.

Choose weights (T,S,Kc,Ki,F)=(1,1,1,1,2). These are supplied for an elementary
exact example, not inferred parameters. The weighted continuation matrix,
in the class order above, is

```text
M = [1 1 0 0]
    [0 1 2 0]
    [0 0 1 1]
    [2 1 0 2].
```

This quotient closes analytically: one carrier transports or splits; a
co-located pair transports to comparable owners or is retained; a comparable
pair's newer-owner transport keeps it comparable while older-owner transport
makes it incomparable; an incomparable pair transports, is retained together,
or fuses. Births preserve the inherited causal relation rule.

The positive vector phi=(1,2,2,4) obeys M phi=3 phi exactly. Hence

```text
H_n(s) = 3^(-n) phi(active_class(s)),
p(a|s) = w(a) phi(active_class(s_a)) / [3 phi(active_class(s))].
```

Every enabled probability is positive and rows sum to one. Explicitly:

| Active class | Per-operation probabilities |
|---|---|
| One carrier | T: 1/3; S: 2/3 |
| Co-located pair | Each T: 1/3; Kc: 1/3 |
| Comparable pair | Newer-owner T: 1/3; older-owner T: 2/3 |
| Incomparable pair | Each T: 1/3; Ki: 1/6; F: 1/6 |

No terminal depth occurs in these probabilities. For any prescribed cut N,
the weighted sum of phi over ordered continuations is

```text
sum_paths_to_N [product w(a)] phi(endpoint) = 3^N phi(initial).
```

Earlier marginals therefore agree for every cut, by induction, not only for
the six cuts enumerated. The first split remains 2/3 at each tested cut.
This uses compatible terminal weights phi instead of resetting the terminal
weight to one as in the rejected flat-terminal family.

The complete probability system is defined for arbitrarily many discrete
births. This says nothing about elapsed physical time or explosion in a
continuous-time interpretation. Because all supplied quantum maps are
isometries, retaining an orthogonal occurrence label would give a normalized
instrument at each step. Quantum maps, statistics of unlabeled geometries,
and stronger causality axioms are not recertified by this scalar construction.

## What the spectator test does and does not establish

An additional live carrier in the original menu can enable a future join.
It is not automatically a noninteracting spectator. To test genuinely
isolated spectators, use two disjoint copies of the capped process and
explicitly forbid cross-sector operations. Each sector has its own cap;
there is no shared global two-carrier limit.

For active states s,t, the product weight Phi(s,t)=phi(s)phi(t) satisfies
the additive continuation identity with eigenvalue 6. A sector-s action has

```text
p(a in s | s,t) = w(a) phi(s_a) / [6 phi(s)]
                = (1/2) p(a|s).
```

Thus an isolated spectator changes the absolute chance that the next global
birth occurs in s, but not the relative odds of two choices within s:

```text
p(a in s | s,t) / p(b in s | s,t) = p(a|s) / p(b|s).
```

The identity holds regardless of the spectator's active class. It also gives
commuting cross-sector probability squares, including split/split and
split/transport squares. The exact finite check includes 606 cross-sector
squares and 118 internal squares, with positive normalized path masses.
The single-sector check includes 119 squares and 259 histories at birth
depth six.

The resource restrictions are essential. A single capped sector never
enables a split concurrently with a disjoint live-carrier operation: splitting
is allowed only when one carrier is live. The product control tests such
independence only across explicitly isolated sectors. It is not a covert
resolution of the original unrestricted split/transport square.

This is an isolated-sector odds result, not full Bell causality on arbitrary
causets. The matched sector constants also supply an equal sector scheduling
probability; that is a property of this chosen example, not a derived clock.

## The flat-terminal alternative also has a spectator problem

For comparison, retain the unrestricted menu and uniform weights within a
single-carrier subsystem. With two births remaining, the flat-terminal
construction's S/T odds are 5/2: splitting leaves five choices, transport two.

Now append a genuinely isolated deterministic transport chain, with one
enabled choice and no cross interactions. The same two-birth construction
gives local S/T odds (5+1)/(2+1)=2. This change is not caused by possible
interactions: the diagnostic explicitly excludes them. It is caused by
conditioning on a common finite total number of future births. This reinforces
the warning against treating flat future-history counting as a local law.

## Why the stationary active-state construction cannot cover unbounded growth

Consider the unrestricted menu with positive fixed transport weight tau and
positive weights for splits. Suppose the continuation family has the form

```text
H_n(s) = lambda^(-n) phi(active_configuration(s)),
sum_a w(a) phi(active_configuration(s_a)) = lambda phi(active_configuration(s)),
```

where lambda is a single finite constant, phi is strictly positive, and the
active configuration retains carrier identities and owner relations but not
archived birth ages or old edges.

Arbitrarily large N-carrier antichains are reachable: repeatedly split to
obtain N carriers, then transport each carrier to its own fresh event. The
new events are pairwise incomparable. For each such configuration, all N
single-carrier transports leave that active configuration unchanged up to
owner relabeling. Therefore the eigenfunction equation contains the terms

```text
lambda phi(s) >= N tau phi(s),
lambda >= N tau.
```

Strict positivity of additional split contributions makes the inequality
strict. Since N is unbounded, no finite lambda works. The code constructs
witnesses for N=1 through 8; the split-and-transport construction and inequality
establish the unrestricted statement analytically.

This obstruction does not apply to a general H_n(s), transport weights that
change with configuration, an archive-dependent phi, nonpositive-support
restrictions, or a different event-choice formulation. Those alternatives
would each need their assumptions priced. Nor does it exclude an infinite
limit of other families merely because this fixed-lambda construction fails.

## Premortem and next decision

| Check, in order | Status | Note |
|---|---|---|
| 1. Analytic first | CLEAN | Four-class identities and the N-transport inequality precede numerical evidence. |
| 2. Observable | CLEAN | Cut marginals, independent path probabilities and isolated local odds have explicit meanings. |
| 3. Assumptions | FLAG for unrestricted adoption | The positive example supplies a live cap, sector isolation and selected weights; none is derived. |
| 4. Algorithm artifact | CLEAN within scope | Event-count scheduling is distinguished from physical time and the flat-terminal spectator effect is identified as conditioning. |
| 5. Scale | CLEAN | Identities are exact; the uncapped obstruction has an all-N argument, not a fitted extrapolation. |
| 6. Alternative explanation | CLEAN | Finite active capacity and a positive weighted eigenvector explain the success. |
| 7. Falsifier | CLEAN | Row identities, marginal agreement or spectator odds would reject the claimed restricted construction if they failed. |

The premortem blocks transferring the positive control to the unrestricted
programme. It does not invalidate the control's exact identities. The useful
conclusion is that cut consistency and isolated spectator odds can coexist;
the current stationary active-state ansatz cannot extend them to unrestricted
positive branching.

The next step should retain the unrestricted menu and examine the necessary
equations for genuinely grade-dependent H_n, together with spectator odds,
before trying another fitted weight or importing a new physical clock. The
two-carrier cap is not recommended as a fundamental rule on this evidence.

## Reproduction

Run `python working/support_cut_spectator_continuation_gate.py`.
[Script](support_cut_spectator_continuation_gate.py),
[certificate](support_cut_spectator_continuation_gate.json).

The script reuses the preceding actual typed menu/step functions, applying an
explicit cap only in the positive control. Arithmetic is exact integer or
rational. The upstream certificate is checked and files hashed. No split
coefficient, adopted occurrence law, cap, isolated-sector structure,
cosmological state, physical-time interpretation or geometry claim is added.

Follow-up: the [grade-dependent anonymous-active obstruction](grade_active_continuation_obstruction.md)
now rules out arbitrary grade-dependent positive continuation weights on
that restricted information quotient, not just stationary eigenfunctions.
The analytic argument uses pattern-preserving births, extendible auxiliary
word distributions and unbounded excursions returning by fusion. Archive,
genealogy and quantum-state dependence remain outside its scope.
