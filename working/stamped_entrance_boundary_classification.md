# Entrance-law classification: fusion is boundary-supported

## Outcome

The active ownership/stamp path graph admits an infinite normalized,
projective central measure in which a prescribed first fusion occurs after
four births with probability one, up to the two orders of its independent
transports. Each ordered fusion cylinder has probability `1/2`.

The same primitive unit-weight graph also admits a no-fusion tail. Convex
mixtures interpolate between the two. Therefore the T/S/K/F maps and their
weights do **not** determine whether this fusion occurs: the entrance or
boundary state is operationally load-bearing.

This is not a full-support growth law. The fusion boundary may give zero
probability to other enabled histories, and spectator consistency has not
been tested. It establishes projectivity, normalization, centrality and
positive fusion support—not strict positivity, a unique state, or geometry.

The [finite certificate](support_stamped_entrance_cone_gate.json) passes nine
checks. The infinite result additionally uses the comb and compactness
arguments below; it is not extrapolated from four finite values.

## The exact entrance cone

Let `V_n` be the finite anonymous active ownership/stamp states after n
births, and let `d_n(x)` be the total primitive weight of histories from the
source to x. With unit weights this is their count. If action a takes x to y,
the backward probability is

```text
P(x,a | y) = d_n(x) w(a) / d_(n+1)(y).
```

The predecessor sum is exactly one. Any terminal distribution `q_N` therefore
pulls back to normalized earlier distributions, with equal primitive-product
weight for histories ending at the same active state. This is the tested
centrality/refoliation condition. Compatible distributions at every level
define an infinite central measure.

For an ordered prefix pi ending at x, its probability conditioned on endpoint
y is

```text
w(pi) * continuation_weight(x -> y) / d_N(y).
```

The maximum over y is the exact envelope over all finite terminal
distributions, because individual endpoints are the vertices of the terminal
simplex. These envelopes cannot increase with N: each deeper endpoint pulls
back to a convex combination of shallower ones.

The quotient retains all live stamps, same-owner relations and causal
comparisons, while forgetting carrier names and inactive archives:

| Birth depth | Quotient classes | Ordered histories |
|---:|---:|---:|
| 0 | 1 | 1 |
| 1 | 2 | 2 |
| 2 | 4 | 7 |
| 3 | 9 | 34 |
| 4 | 22 | 249 |
| 5 | 57 | 2,594 |
| 6 | 158 | 35,709 |
| 7 | 468 | 620,476 |

The calculated maximum cylinder probabilities are:

| Ordered prefix | Envelopes through available horizons |
|---|---|
| Source T | `1,1,1,1,1,1,1` |
| Source S | `1,1,1,1,1,1,1` |
| S then Kc | `1/2,1/3,1/3,1/4,1/4,8/33` |
| S, separate, then F | `1/2,1/2,1/2,1/2` |
| S, separate, then Ki | `1/6,1/12,2/29,3/79` |

The decreasing Kc/Ki rows are unresolved finite sequences. The fusion row
has an explicit all-depth witness. For contrast, its flat-terminal
probability falls from `1/249` to `17/310238`: flat continuation selects
against fusion, whereas a suitable entrance state preserves it.

## The all-depth fusion spine

Take the four-birth prefix:

1. Split the source zero-stamp carrier.
2. Transport both children, in either order, making their owners incomparable.
3. Fuse them into one stamp-one carrier.

Fix one transport order as the ordered cylinder pi. Thereafter repeatedly
split at the maximal block, producing a causal comb whose live owners are
totally ordered except for a co-located maximal pair. Every live stamp is one.

At total grade `4+r`, this endpoint has `r+1` carriers. If an arbitrary
history to it contains s splits, f fusions, t transports and k retentions,
grade and live-count bookkeeping gives

```text
s - f = r,
2f + t + k = 4.
```

Because every final stamp is one, f=1 requires exactly one pre-fusion split;
its co-located zero children require exactly two transports, so `t=2`,
`k=0`, and all r later operations are splits. The only other numerical case,
f=2 and t=k=0, leaves two incomparable fusion branches. Single-input splits
cannot turn those branches into the selected totally ordered comb. No larger
f is possible.

Thus every history to this endpoint contains the declared early fusion.
There are exactly two pre-fusion transport orders, followed by equal numbers
of continuations. Each ordered prefix consequently has probability `1/2`
at every depth. The script checks the explicit endpoints through r=3; the
argument applies to arbitrary r.

The finite central measures conditioned on these endpoints lie in compact
finite-level simplices. A diagonal convergent subsequence supplies compatible
distributions at every fixed grade; the finite cotransition maps preserve
compatibility in the limit. The fusion-cylinder probability remains `1/2`.
Their union has probability one, so fusion occurs in this boundary phase.

“Boundary” here means projective tail data selecting an infinite-history
measure. Interpreting it as a final spacetime or Hartle-Hawking state would
require an additional bridge.

## Law/state underdetermination

The no-fusion tail and fusion-comb tail live on the same primitive graph.
Their convex mixture with coefficient alpha is normalized and central, and
gives the fusion phase weight alpha. Alpha is state freedom, not a newly
derived coupling.

This corrects the previous stationary-cutoff extrapolation: its zero-fusion
answer diagnoses its killed upper boundary, not a universal obstruction.
It also explains why different finite terminal constructions disagreed:
they represented different boundary choices, not approximations guaranteed
to converge to one law.

Delivered provenance permits a state to condition on fusion, but does not
select that state. This is a concrete instance of the programme's recurring
law/state split.

## Remaining requirements

| Requirement | Status |
|---|---|
| Projective central measure with fusion | Constructed |
| Positive chosen-fusion probability | Constructed; fusion is certain in that phase |
| Uniqueness from primitive maps | False; a convex state family remains |
| Strict positivity on every enabled cylinder | Open |
| All-depth Kc and Ki support | Open |
| Spectator consistency | Open |
| Register-aware Bell causality beyond centrality | Open |
| Coherent quantum boundary functional | Not constructed |
| Geometry or continuum prediction | Not addressed |

Mixing the two known phases does not establish full support. A full-support
mixture is justified only after every finite cylinder—or a proven covering
family—extends to an infinite central measure. Kc and Ki are the first
unresolved witnesses. Their all-depth extendibility should be proved or
disproved analytically before spectator covariance is attempted.

If an envelope is proven to vanish, the active stamp interface cannot support
strict positivity. The honest alternatives would be to classify that
operation as null/gauge or expose already-retained history, not automatically
invent another decoration.

## Premortem

| Check | Status | Note |
|---|---|---|
| Analytic first | CLEAN | Convex endpoint extrema and the comb provide exact arguments. |
| Observable | CLEAN | Ordered cylinders and their two-order union are distinguished. |
| Assumptions | FLAG for adoption | Unit weights, active quotient and a selected tail are conditional. |
| Algorithm artifact | CLEAN for existence | Enumeration checks the cone; compactness and counting establish the witness. |
| Scale | CLEAN | Fusion is all-r; Kc/Ki trends are not extrapolated. |
| Alternative explanation | CLEAN | Tail conditioning, not emergent dynamics, explains survival. |
| Falsifier | CLEAN | A no-fusion history reaching the comb, or failed cotransition normalization, breaks the construction. |

The flag blocks adoption and uniqueness claims, not the conditional existence
result.

## Reproduction

Run `python working/support_stamped_entrance_cone_gate.py`.
[Script](support_stamped_entrance_cone_gate.py),
[certificate](support_stamped_entrance_cone_gate.json).
The certificate uses exact integer/rational arithmetic and checks nine finite
claims plus stored upstream certificates. Quantum coherence and spectators
are not silently included.

## Follow-up: retention cylinders survive

[Retention boundary phase](retention_boundary_phase.md) solves the Kc/Ki
extendibility witnesses with an exact four-class eigenprofile. Their ordered
prefix probabilities are `(rho-1)/rho^2` and `(rho-1)/rho^4`, approximately
0.23335 and 0.03211. This zero-stamp phase assigns zero to fusion and
capacity-crossing moves, so it is not a full-support law. Together with the
fusion-comb phase it covers representative cylinders of all five operation
types. The next unresolved question is an every-cylinder boundary-extension
theorem, followed—not preceded—by spectator covariance.
