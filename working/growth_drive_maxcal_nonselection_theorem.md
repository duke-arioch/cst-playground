# Growth-drive decomposition and MaxCal nonselection theorem

## Status

`D46 derived_contract`, with exact finite certificates through five events.

This result is independent of adopting CSG. Its primary domain is the append
DAG of finite naturally labelled causal sets. Transitive percolation is used
only as an explicit witness that familiar covariance and projectivity
conditions admit more than one law.

## 1. Four different questions had been conflated

For the present programme, a complete stochastic growth dynamics contains at
least four logically distinct pieces:

1. **Update existence:** why an append occurs at all, rather than the system
   remaining on its current causet.
2. **Event timing:** a clock or holding rate `gamma(C)` for leaving causet `C`.
3. **Branch selection:** a conditional kernel `K(D|C)` over allowed children.
4. **Publication:** which quantum instrument, if any, copies a newly available
   gauge-invariant quantity into a durable record.

The rank-one closure-copy construction supplies a conditional example of the
fourth item. A CSG transition law addresses the third item after append-only
updating is assumed. Neither one by itself supplies all four.

This immediately corrects the proposed identification “growth drive equals
publication trigger.” A tree append can occur without producing a new cycle
holonomy, and a completed-region instrument can publish without adding an
event. Growth and publication may be coupled by a new law, but they are not
the same operation.

## 2. Hard-constraint maximum caliber does not select a law

Let `X` be a finite path space, let `A` be its legal subset, and let `R(x)>0`
be a reference probability. Maximize relative path entropy

`C_R(P) = -D(P||R)`

over probabilities supported on `A`. Define `R_A=R(.|A)`. For every admissible
`P`,

`D(P||R) = D(P||R_A) - log R(A)`.

The second term is constant, while Gibbs' inequality gives
`D(P||R_A)>=0`, with equality only for `P=R_A`. Therefore

`argmax C_R(P) = R(.|A)`.

If the reference is already supported on the legal append paths, the
maximizer is exactly the reference. Counting measure produces a uniform law
because uniformity was supplied in the reference, not because the causal or
quantum contracts derived it.

With moment constraints, the Lagrange equations instead give

`P_lambda(x) proportional to R(x) exp(sum_a lambda_a F_a(x))`.

That is useful as a modelling family, but the reference `R`, observables
`F_a`, and target moments fixing `lambda_a` are additional physical inputs.
Maximum caliber organizes those inputs; it does not manufacture them.

## 3. Covariance and projectivity pull in different directions

The finite append census gives a particularly small obstruction.

### Fixed-horizon uniformity

Give each naturally labelled `N`-event causet equal probability. This is
discretely generally covariant at that horizon: every natural labelling of an
unlabelled causet has the same weight. But deleting the last event does not
give the uniform measure at horizon `N-1`; parents are weighted by their
number of available downsets. The first failure occurs from three events to
two:

`TV(marginal(U_3), U_2) = 1/14`.

The exact TVs for child horizons two through five are

`0, 1/14, 11/140, 23/238`.

### Local uniformity

At each causet `C`, choose uniformly among its downsets. This defines a valid
Markov process and is exactly projective by construction. But it is not
discretely generally covariant. At three events, isomorphic one-relation
causets already receive probabilities `1/8` and `1/6` in two natural
presentations. The number of failing isomorphism classes at horizons two
through five is

`0, 1, 8, 47`.

Thus the two most immediate meanings of “uniform” do not define the same law:
one preserves covariance and loses projectivity; the other preserves
projectivity and loses covariance.

## 4. The reference-measure dependence is order one

At five events, compare two positive relabelling-covariant references:

- `R_0(C)` constant;
- `R_2(C) proportional to 2^{number of Hasse links of C}`.

Hard-constraint MaxCal returns each reference unchanged. Their total variation
distance is

`158707/617967 ~= 0.256825`.

Their mean relation and link counts also differ. This is not a numerical
ambiguity or a small correction; it is direct dependence on an unselected
reference.

## 5. CSG is a witness, not a commitment

For comparison only, take the transitive-percolation transition

`K_p(S|C)=p^{m(S)}(1-p)^{|C|-|S|}`,

where `S` is a downset and `m(S)` is its number of maximal elements. Both
`p=1/3` and `p=2/3` are normalized, projective, and discretely generally
covariant. Yet their five-event distributions differ by

`TV = 13133/19683 ~= 0.667226`.

So even inside a standard covariant/projective comparison family, the current
contracts do not select a member. This theorem neither privileges that family
nor imports its assumptions into the programme.

## 6. Stationarity does not force growth

On the all-causet immutable-edge carrier, the identity channel is CPTP,
automorphism covariant, local, conservation preserving, and stationary on the
coherent Haar state. It appends no event. This is an exact counterexample to
any claim that the present quantum kinematics plus state stationarity force
growth.

If “one append per step” is imposed, non-growth is excluded by the update
axiom itself. Stationarity may then constrain the allowed branch kernel, but
it cannot explain why updates occur.

Even after a conditional branch kernel is fixed, continuous-time rates can be
written

`q(C,D)=gamma(C) K(D|C)`

for any positive function `gamma`. The sequence of visited causets is the
same, while the waiting-time law changes. The branching measure therefore
does not determine the clock.

## 7. Consequence for the programme

The result is a nonselection theorem, not a failure of the decorated
architecture. The established kinematics, conserved archive, comparison
maps, state construction, and conditional publication instrument remain
intact. What is now explicit is that they define an admissible arena rather
than a unique universe measure.

The next dynamics proposal must say which of the four drive components it is
adding and price every new input. “Maximum caliber” is not by itself such a
proposal unless its reference measure and macroscopic constraints are given
an independent physical origin.

## Reproducibility

Run:

`python working/support_growth_drive_maxcal_nonselection_gate.py`

Machine-readable output:
`support_growth_drive_maxcal_nonselection_gate.json`.

Human-readable certificate:
`support_growth_drive_maxcal_nonselection_gate_result.md`.
