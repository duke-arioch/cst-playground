# Simple boundary observables do not generate the read-local response

## Question

Does one comprehensible terminal property of the marked causet select the
harmonic potential that generates the surviving `K2,2` feedback?

Nineteen stage-seven observables were fixed before the run: a constant control,
eight Boolean archive-future/frontier predicates, six count observables, and
four next-step probability masses.  They were assigned to all 347 canonical
stage-seven marked causets and propagated backward exactly under each baseline.
No intermediate response coefficients were fitted.

## Test

For a terminal observable `B`, backward propagation gives

```text
s_B(P) = E[B | P].
```

This potential is harmonic by construction.  It passes only if

1. its seven root transition differences are a nonzero multiple of the
   derived `g/p` response direction; and
2. its difference is exactly zero on all 438 unread transitions through
   six-event parents.

Single observables are the actual state-selection test.  Linear spans of the
predeclared dictionary are included only to diagnose whether the terminal
distinctions are sufficient.

## Result

No single observable passes for any of the six baselines.  The constant control
is perfectly read-local but has zero seed response.

Several dictionaries span the seed exactly and retain exact locality on all
five unread root outcomes:

```text
dictionary                 seed span   root locality
existence predicates          pass          pass
marked-future counts          pass          pass
predicates plus counts        pass          pass
all 18 nonconstant terms      pass          pass.
```

Every one fails when unread transitions from the six marked five-event parents
are added.  The exact full-system ranks are baseline-independent:

```text
existence predicates                 7 / 8
marked-future counts                 5 / 6
next-step probability masses         2 / 3
predicates plus counts              12 / 13
all predeclared observables         14 / 15.
```

The rank gaps already occur in the stage-five training layer; the 42
six-event parents are not needed to reject the dictionaries.  A deterministic
incremental audit locates the first contradiction on an unread transition from
a five-event parent.  Its particular representative depends on the baseline
and row ordering, so it is a locator rather than a unique minimal certificate.

The one-step probability-mass observables require a stage-seven-to-eight CSG
coupling.  The controls were extended transparently by `t^7` for transitive
percolation and by positive values 17 and 6 for the two generic sequences.
The negative result does not depend on these choices: the order-only predicate
and count dictionaries fail in exactly the same way.

## Interpretation

The failure mechanism is clear.  A simple global terminal event generally has
its conditional probability changed by an unread spectator birth.  Using that
probability as the archive-coupled Doob potential would therefore create an
`A` response on a transition whose support cannot read `A`.

This does not contradict the previous unrestricted result:

```text
unrestricted read-local harmonic potentials   67-dimensional family
simple terminal order observables              none
full predeclared terminal dictionary            insufficient.
```

Special boundary functions exist, but ordinary causal-order predicates do not
pick them out.  Enlarging the dictionary with arbitrary terminal polynomials
would amount to fitting those 67 directions and would not explain them.

## Next gate

Read locality itself tells us what state variable to seek.  Join marked states
whenever an unread transition requires their potentials to be equal.  The
connected components of this unread-edge graph are the minimal state classes
on which any read-local harmonic potential can vary.

The next test should classify that quotient and ask whether its component label
has a simple interpretation in the incidence-flow/conserved-decoration
language.  A small quotient invariant would identify the missing persistent
register.  A large unstructured quotient would instead say that the boundary
state is genuinely global.

Machine-readable output:
`completion_location_boundary_observable_gate.json`.

