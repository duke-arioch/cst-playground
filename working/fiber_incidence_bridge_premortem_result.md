# Fiber/incidence bridge: analytical premortem

## Proposed step

Couple the path-independent rank-4/rank-6 separator-fiber isometries to the
same-sign `Z3 x Z3` incidence flow, then test a five-birth overlap cube.

## Smallest-case obstruction

The two constructions currently use different meanings of “separator”:

1. The fiber square is built from four **incomparable** births. `BC` denotes
   the overlap of the order-history charts `ABC` and `BCD`.
2. Incidence flow acts on an actual Hasse edge `(i,j)` by shifting both
   endpoint charges by the same group element.

For the four-element antichain used by the fiber model,

```text
Hasse edges = [].
```

There is therefore no incidence move on the object whose fiber maps were just
constructed. A chart overlap is not a causal link.

There is also a register mismatch. The sewn interface key `(h1,h2)` has nine
values. Two boundary-vertex charges would have `9^2=81` values. Identifying
the nine-value key with a single edge decoration is dimensionally possible,
but it creates a sharper obstruction.

## Transitive-orbit rank obstruction

Translation of one `Z3 x Z3` edge decoration is a transitive, invertible group
action on its nine labels. The conditional predictive ranks are

```text
rank F_0 = 4,
rank F_g = 6  for every g != 0.
```

An invertible transport `U_a:F_g -> F_(g+a)` requires equal dimensions along
each group orbit. Since the translation orbit contains all nine labels, it
would require

```text
rank F_0 = rank F_g,
```

which is false. Thus the rank-4/rank-6 bundle cannot carry the legal incidence
translations as a reversible fiberwise `Z3 x Z3` action.

The machine census finds `16/81` source/translation pairs with unequal source
and target ranks: for each of the eight nonzero translations, one move leaves
the rank-4 origin and one move enters it.

This is independent of numerical tolerances and makes a five-birth cube of
the proposed coupled maps premature.

## Premortem ledger

| Check | Status | Note |
|---|---|---|
| 1. Analytical test first | FLAG | The antichain has no Hasse edge, and transitive translation is incompatible with variable fiber rank. |
| 2. Observable well-defined | NOT RUN | Protocol stops at the first flag; “BC separator” has already been shown ambiguous. |
| 3. Smuggled assumptions | NOT RUN | The missing bridge would have been an additional physical postulate. |
| 4. Physical vs artifact | NOT RUN | A five-birth computation cannot repair an undefined register identification. |
| 5. Effect size | NOT RUN | No coupled observable exists yet. |
| 6. Simplest alternative | NOT RUN | The simplest explanation is that the two `Z3 x Z3` appearances are different registers. |
| 7. Falsifiability | NOT RUN | The analytical rank obstruction already falsifies the naïve bridge. |

## What survives

The previous result remains valid:

```text
order-history fiber maps commute on the tested square.
```

The incidence result also remains valid:

```text
same-sign shifts are the legal motions within reachable charge sectors.
```

What fails is their direct identification.

## Corrected possibilities

Only three routes remain:

1. **Invariant-key route.** Identify the public fiber key with an
   incidence-flow invariant (for example appropriate cokernel data), not with
   the translated edge label. Incidence flow then acts inside a base fiber
   rather than transitively between unequal-rank fibers.
2. **Unconditioned-register route.** Retain the full 52-dimensional decorated
   separator state while incidence translations mix the nine public keys;
   conditional rank-4/rank-6 compression is performed only after the flow is
   read or stopped.
3. **Irreversible-channel route.** Replace reversible incidence translation
   by a genuinely dissipative CP update between unequal-dimensional supports.
   This is new dynamics and cannot be called the incidence group action.

The first route is the most conservative and best aligned with the actual
conservation theorem: legal flows preserve incidence-image cosets/cokernel
characters. The next gate should classify those invariant keys on the first
nontrivial causal separator and recompute the predictive ranks conditioned on
them. Only then is an incidence-coupled coherence cube well-defined.

Reproduction:

```text
python working/fiber_incidence_bridge_gate.py
```
