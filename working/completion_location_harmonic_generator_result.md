# Harmonic generator: existence survives, local compression fails

## Question

Can the growing cone of causally ordered `K2,2` response coefficients be
replaced by one stage-independent scalar valuation on the marked causet?

The correct normalized linear construction is a harmonic, or infinitesimal
Doob, transform:

```text
r(P -> Q) = s(Q) - s(P),
s(P) = sum_Q p(Q|P) s(Q).
```

The second equation makes the conditional response sum vanish.  The first
makes response sums telescope between common marked endpoints, so spacelike
sewing is automatic.  Read locality remains an independent requirement:
`s(Q)=s(P)` whenever the precursor for `P -> Q` cannot read the old `H1`
archive.

## Exact census

The old `H1` line and completion event are retained and all newborn natural
labels are quotiented.  Starting from the two-level `K2,2` parent gives

```text
stage 4 marked states       1
stage 5 marked states       6
stage 6 marked states      42
stage 7 marked states     347
total potential variables 396.
```

The finite-horizon system contains

```text
seed equations                         7
harmonic equations at stages 4,5,6    1 + 6 + 42
unread-locality equations              5 + 41 + 392
total equations                        494.
```

For the uniform control, three transitive-percolation baselines and two
generic positive CSG baselines, the unrestricted result is identical:

```text
coefficient rank / augmented rank     329 / 329
finite-horizon affine dimension         67.
```

Thus a nonzero harmonic, read-local extension of the derived seed response
exists.  The generator idea itself passes.

## Predeclared local-valuation test

Three bases were fixed before reading the result:

1. six linear archive-population features;
2. sixteen linear archive and intrinsic order/interval features;
3. the same features plus fifteen quadratic archive-population compensators.

Every basis reproduces the seven seed responses exactly.  None survives the
six marked five-event parents.  For every tested baseline:

```text
basis                           training rank / augmented
archive linear                           4 / 5
causal-local linear                     11 / 12
quadratic archive compensators          19 / 20.
```

The failure is therefore in training, before the 42 six-event parents reserved
as a held-out layer.

The ablation is diagnostic:

| basis | seed + harmonicity | seed + read locality | both |
|---|---:|---:|---:|
| archive linear | fail | pass | fail |
| causal-local linear | fail | pass | fail |
| quadratic compensators | pass | pass | fail |
| unrestricted marked-state potential | pass | pass | pass |

The most generous small basis is not separately incompatible with either
normalization or locality.  It fails only when the same low-degree valuation
must do both jobs.

## Decision

The result is not a no-go against decorated backreaction:

```text
harmonic/Doob generator                    EXISTS
read-local nonzero K2,2 seed extension     EXISTS
small intrinsic local valuation            REJECTED
finite-horizon boundary freedom             67 dimensions
magnitude or sign selected                  NO.
```

The honest interpretation is that the response can be encoded by a harmonic
boundary/state potential, but not by the tested low-degree function of local
archive populations and elementary causet invariants.  Adding arbitrary
higher polynomials would merely reparameterize the 67-dimensional boundary
space and would not constitute a derived law.

This leaves two physically distinct possibilities:

1. a cosmological/tail state selects a Doob transform of the baseline CST
   growth law;
2. the present marked state is incomplete and further persistent decorations
   provide the sufficient statistic on which a genuinely local generator
   depends.

The next clean gate is therefore a boundary-observable test: assign simple,
predeclared terminal predicates to the 347 stage-seven marked states, propagate
their conditional probabilities backward, and ask whether any one tail event
spans the required seed direction while obeying read locality.  A pass would
turn the abstract boundary freedom into a comprehensible state-selection
mechanism; a failure would point to missing persistent state rather than a
more complicated polynomial of the present geometry.

Machine-readable output:
`completion_location_harmonic_generator_gate.json`.

