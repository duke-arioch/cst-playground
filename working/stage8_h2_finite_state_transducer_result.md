# Finite-state reconstruction of the exact H2 response

## Decision

The finite-state route passes its stage-8 gate.  The exact quadratic response
does not require the 15,934-class microscopic read lookup.  On every one of
65,461 distinct marked transitions it is determined by

```text
current memory = (L1, L2)
input          = (f, c, h_new, j)
output         = (g, next L1, next L2),
```

where `c` is the spectator-reduced intrinsic read-core size, `h_new` is the
number of Hasse edges among post-seed vertices in that core, and `j` is the
number of its post-seed vertices that jointly read both archive arms.  `c` is
not the global parent stage.  There are zero conflicting outputs.

This is a non-tautological result: `g` is not part of the input.  The separate
`(f,g)` response-pair alphabet was retained only as a positive control.

## Exact ablation

The successful ten-scalar incidence summary was exhaustively ablated over all
512 subsets that retain `f`.  No one-, two-, or three-feature input succeeds.
There are 21 successful four-feature inputs.  The selected one above has the
smallest observed raw alphabet:

```text
features                         4
raw input symbols              84
observed state/input rows      142
conflicting rows                 0
behaviorally distinct actions   34.
```

Thus the count interface is not a disguised exact-read-class key.  It reduces
15,934 exact read classes to 84 intrinsic symbols and the realized transition
table to 142 rows.  The other minimal subsets show that the four coordinates
are not unique; what is stable is the need for `f` plus three coarse measures
of growth extent and joint archive incidence.

## Memory audit

The exact potential supplies 24 observed `(L1,L2)` levels in the parent/child
union.  Only nine occur as parents through the present horizon; 15 first occur
at stage 9 and therefore have no tested outgoing transitions.  Partial Mealy
minimization produces ten behavioral blocks: the nine parent levels remain
distinct and the 15 child-only levels merge into a single terminal block.

Consequently:

```text
safe finite-horizon memory claim        24 exact potential levels
observed parent memory levels            9
partial-horizon behavioral quotient     10 blocks
unresolved stage-9 boundary levels      15.
```

The ten-block quotient is useful bookkeeping but is not yet an all-depth
claim.  Stage-9 outgoing transitions could split its terminal block.

## Interpretation

This is the first compact recursive law in the quadratic branch.  The earlier
static formula searches failed because `g` is not a function of the current
read alone.  It is a function of a small durable consistency state together
with a coarse event type.  In event-sourcing language, `(L1,L2)` is transaction
metadata: it records just enough path history to make the next local response
deterministic while preserving exact spacelike sewing.

The result also sharpens the physical content.  Besides the already fixed
first-order response `f`, the second-order compatibility term needs only:

1. how many precursor events the intrinsic read retains (`c`),
2. how much internal causal incidence the added region contains (`h_new`), and
3. how many events jointly access the two durable archive arms (`j`).

That is a concrete bridge between decorated growth and the generated `H^2`
operator channel: quadratic backreaction is controlled by causal composition
and joint access, not by the full microscopic causet label.

## What is and is not established

Established exactly through parent stage 8:

- deterministic reconstruction of `g` and the next potential state;
- zero conflicts on all distinct marked transitions;
- exhaustive minimality within the declared ten scalar reads;
- an 84-symbol, 142-row realization rather than a 15,934-class lookup.

Not yet established:

- persistence of the same table on outgoing stage-9 transitions;
- an all-depth bound on the number of memory levels;
- uniqueness of the four scalar coordinates;
- derivation of the 142 rows from a still smaller algebraic rule.

The subsequent stationary-alphabet gate sharpens this result.  No
preregistered bounded reduction passes, but a separately labeled post-hoc
signed-Z6 code does: `(sign(f), |f| mod 6)` plus boundary presence, new-Hasse
parity and the joint-reader zero/mod-3 sector.  It has 47 observed symbols and
108 rows with zero conflicts.  Because the Z6 hypothesis was suggested by a
mod-3 collision on this same horizon, stage 9 is its required independent
validation rather than an already justified frozen-table extrapolation.

## Premortem ledger

| Check | Status | Note |
|---|---|---|
| Analytical test first | CLEAN | Exact determinism was tested before fitting a table. |
| Observable well-defined | CLEAN | Inputs are intrinsic quotient-invariant reads. |
| Smuggled assumptions | FLAGGED | The ten-feature vocabulary is a declared model class. |
| Algorithm artifact | CLEAN | Duplicate marked edges were removed before auditing. |
| Effect size | CLEAN | Conflict counts are exact, not statistical. |
| Simplest alternative | CLEAN | Exact-read and `g`-containing alphabets are controls only. |
| Falsifiability | CLEAN | Stage-9 persistence is a frozen-rule prediction. |
