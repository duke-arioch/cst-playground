# Admissibility and boundaries: an exact partial classification

## Outcome

The whole operational parameter region is **not yet classified**. This round
establishes three narrower results without turning solver behavior into a
physical boundary:

1. Every strictly positive admissible law on the fixed 64-state support has
   recurrent charged decisions and exchange. Eventual recurrence cannot be lost
   inside that positive region.
2. An explicit positive box is certified around
   `(alpha,chi,zeta)=(1/2,1/20,1/7)` in the operational coordinates.
3. An exact nonnegative zero-exchange construction exists for every
   `0<=a<=1`. For `0<a<1`, both components still regenerate. At a=0 only the
   spectator continues; at a=1 only the core continues.

There is a crucial qualification to item 3: this is a solution stratum of the
same full nonnegative equations, **not a proved limiting face of the particular
positive component previously certified**. We have not proved a connecting path
from either positive witness to that stratum, or between the two positive
patches. The operational chart was local, not a global uniqueness theorem.

Artifacts:

- [Positive-region script](support_regenerative_region.py),
  [box certificate](support_regenerative_region.json), and
  [root witness](support_regenerative_region_witness.json).
- [Boundary classification script](support_regenerative_boundary_classification.py)
  and [exact results](support_regenerative_boundary_classification.json).
- [Numerical probes, explicitly not exclusion certificates](support_regenerative_region_probes.json).

Seven positive-box checks and seventeen boundary checks pass, in addition to
rerunning the inherited positive-law certificate. No source law, profile,
decoration or conservation rule was changed.

## 1. A general classification of eventual recurrence

For a fixed admissible law with all 185 supported weights strictly positive,
their minimum is positive. The retained charged effects are bounded below by
one-half of the identity. Every supported physical event therefore has a
positive uniform lower bound, conditional on any preceding quantum and record
history.

The support graph is the same for every such law: one strongly connected class
of 64 interfaces, containing 32 charged-decision edges and 25 exchange edges.
A bounded-length path to either event type exists from every interface.
Repeated block attempts have a uniform positive conditional success probability.
Both event types consequently recur infinitely often almost surely; the
waiting time to either type also has a finite expectation for each fixed law.

This classifies **eventual recurrence**, not every dynamical property. Event
frequencies, correlations, stationary behavior and quantitative waiting times
may vary with parameters. We do not rule out other changes of observables or
spectra, and we do not derive any spacetime scale.

For an admissible nonnegative boundary law, instead retain just its positive
edges and restrict to the states reachable from the initial boundary. The
relevant criterion is:

```text
An event class recurs almost surely
iff every reachable closed communicating class contains such an edge.
```

This is the finite-support criterion already established in the
[renewal analysis](pair_renewal_criterion.md). A small positive rate and a zero
rate are different, and losing one edge need not remove the event class from
all recurrent components.

There are also boundaries of a *coordinate description*, not necessarily of
the process. The map from weights to `(alpha,chi,zeta)` is only known to be
locally invertible. A fold or loss of coordinate rank could make a numerical
continuation fail while weights remain positive. No such fold is proved here;
it is one reason solver termination is not an exclusion certificate.

## 2. A proved inner box in the operational region

The necessary elementary inequalities for strictly positive support remain

`alpha>0`, `chi>0`, `alpha+chi<1`, and `0<zeta<1`.

We have not proved these sufficient, nor classified all their violations of
the joint equations. A bounded diagnostic search produced a positive candidate
at `(1/2,1/20,1/7)`. Other searches failed or returned negative weights.
Those results are retained only as diagnostics: they do not prove that the
corresponding triples admit no other positive solution.

The positive candidate was independently certified using the existing
exact-integer contraction method. The pins are now directly operational:

`p0=2*alpha/3=1/3`, `p3=chi=1/20`, and `p24=zeta=1/7`.

More than the center point is proved. For all three parameters varying
independently by at most delta, the same root box remains valid, where

`delta = 1996252909852571431866328581371122727 / 2592930421961693793325010689137351467078778880`,

approximately `7.69882945e-10`. This is a small conservative inner box, not an
estimate of the allowed region's total size or physical parameter sensitivity.

To verify the whole box, write F for the selected pinned polynomial system,
B for the dyadic approximate inverse, r for its root-box radius, c for the
center correction bound, and q for the uniform contraction bound. Changing
the operational parameters changes only the three constant pin terms. Thus

```text
||B delta F||_infinity <= L*delta,
L = max_i [(2/3)|B_i,alpha| + |B_i,chi| + |B_i,zeta|].
```

The verifier checks `c+L*delta+q*r<r` exactly. Every triple in the parameter
box therefore has a unique positive solution in the specified weight box,
satisfying all normalizations, squares and charged balances. This does not
assert global uniqueness outside that weight box. The construction does not
depend on rounding the approximate weights into an exact law.

## 3. An exact zero-exchange stratum

Return to the native component rules used by the regenerative benchmark, but
allow an arbitrary scalar share a:

```text
each core branch       = a * its intrinsic component weight
each spectator branch  = (1-a) * its intrinsic component weight
every cross exchange   = 0.
```

This defines weights on the same complete 64-interface list, including contexts
that become unreachable without exchange. It does not assume the original
25-state quotient applies at those other contexts.

Every weight is affine in a. The script verifies, as polynomial identities,
all 64 row normalizations, all 135 positive-parent-support square equations,
and all 16 charged Ki/F balances. The 2286 originally two-sided zero squares
stay zero because support has only been removed, never added. All weights
are nonnegative exactly when `0<=a<=1`; the initial core and spectator totals
are a and 1-a. The full CP shape conditions are inherited unchanged.

Thus this is a whole exact family, not merely tests at several a values.
Its positive support is constant throughout `0<a<1`, so reachability and
recurrence checks at interior representatives apply throughout that interval.

| Part of this explicit stratum | Reachable interfaces | Charged core decisions | Spectator activity | Exchange |
|---|---:|---|---|---|
| `0<a<1` | 25 | Recur | Recurs | Absent |
| `a=0` | 5 | Core frozen | Recurs | Absent |
| `a=1` | 5 | Recur | Spectator frozen | Absent |

The lesson is precise: **exchange can be absent without regenerative dynamics
being absent**. This does not show that every way of taking an exchange rate
to zero has the same outcome.

On this stratum, `alpha=a` and `chi=0`. For `a>0`, the native prefix defining
zeta remains reachable and `zeta=0`. At a=0 that prefix has zero probability,
so zeta ceases to be an operational conditional readout. The full-interface
formula still assigns its branch weight zero, but an off-support assignment
is not an observed conditional probability.

In particular, the statement that a=0 freezes the core is about this
**zero-exchange construction**. It is not a theorem about all possible laws
with initial alpha=0 and nonzero exchange elsewhere.

## 4. Boundary waiting times, without mistaking event count for geometry

At every interface in this zero-exchange construction, the aggregate physical
core probability is a, independent of the input state. The analogous spectator
probability is 1-a. Therefore

```text
mean number of global appends to the next core birth      = 1/a
mean number of global appends to the next spectator birth = 1/(1-a).
```

These are geometric waiting laws in **event count**, not metric proper time.
Their endpoint divergences distinguish the two freeze mechanisms. A divergence
of this sort is not evidence for a continuum limit or emergent dimension.

There is also a general conditional bound for approaching an all-exchange-zero
stratum. Each interface has at most one exchange option, and exchange is TP.
If every exchange weight is at most delta, its hazard at any birth is at most
delta. Hence

`P(no exchange in n births) >= (1-delta)^n`,

and the expected waiting count to first exchange is at least `1/delta`.
If an admissible sequence actually makes every exchange weight tend to zero,
exchange waiting counts must diverge, although core regeneration may survive.
This is a conditional theorem; it does not itself produce that sequence or
prove connection to the previously certified positive component.

## What is proved, and what remains open

| Question | Status |
|---|---|
| Can eventual exchange/core recurrence be lost while all supported weights stay positive? | No, on this fixed finite support |
| Is there a certified region in operational coordinates? | Yes, the explicit conservative inner box |
| Are the elementary probability inequalities a sufficient global domain? | Not established |
| Do exact zero-exchange solutions exist with ongoing regeneration? | Yes, the explicit affine family |
| Does the original positive component reach that family continuously? | Not established |
| Are failed/negative numerical roots proof of excluded triples? | No |
| Are metric criticality or QG obtained from the waiting divergences? | No |

The next decisive connection question is now sharper: **can exchange be
continuously turned off along the certified interacting component, or is that
component separated from the explicit zero-exchange family?** It requires
certified continuation or an analytic obstruction, not coloring a parameter
plot according to whether an optimizer converged.

## Premortem and reproduction

| Check | Status | Reason |
|---|---|---|
| Analytic first | CLEAN | Finite-support recurrence and an affine exact family precede boundary interpretation |
| Observable | CLEAN | Event-count waits and reachable conditional readouts are distinguished from metric time |
| Assumptions | CLEAN | Fixed support/profile; explicit nonnegative construction; no unproved closure connection |
| Algorithm artifact | CLEAN | Only exact certificates establish admissibility; probe failures establish no exclusion |
| Scale | CLEAN | Conservative inner box and conditional divergence, not a global phase diagram |
| Simpler explanation | CLEAN | Loss of transitions and disconnected recurrent components explain freezing |
| Falsifier | CLEAN | A failed polynomial identity, contraction inequality or reachable-class classification defeats the claim |

Use `python working/support_regenerative_region.py` to verify the saved positive
box without an optimizer. Use `python working/support_regenerative_boundary_classification.py`
to reproduce the polynomial identities and boundary support classification.
Optional `--probe` and `--build` on the region script perform diagnostic search
and certificate construction, respectively; they are not required for verification.
