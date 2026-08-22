# Finite causal network from the selected Fibonacci tube event

## Construction

Put persistent right-`M_2` tube memories on a homogeneous oriented ring.  An
elementary event creates a geometry mediator in `|+>`, acts on neighboring
memories `A,B` with the previously selected derived word

```text
GA GB B GB GA,       B = F R F,
```

and appends the outgoing geometry channel `g` to the event log.  The memory
instrument is

```text
K_g = <g| U_event |+>.
```

If the event retains the same resolved fusion tree, these are the fixed-tree
Kraus operators.  If its incidence advances to the adjacent fusion tree, the
target output must be transported by the Fibonacci associator:

```text
K_g^advance = (I tensor F) K_g.
```

This is not another fitted angle.  It is the basis transport already fixed by
the fusion category.  The two cases must remain distinct because whether an
event changes the tree is incidence data.

The event is unitary at `1.110e-15`; its two-Kraus instrument is trace
preserving at `1.110e-15`, has Choi rank two with minimum eigenvalue
`-4.354e-16`, and produces neighboring-memory negativity `0.388055`.

## Event-frequency selection

For an `N`-edge homogeneous ring, let `p_i` be the probability that the next
event occurs on edge `i`.  Spatial relabeling covariance gives

```text
p_i = p_(i+1),
```

and event-count normalization gives `sum_i p_i=1`.  The resulting `N` by `N`
constraint system has full rank, hence uniquely

```text
p_i = 1/N.
```

For the tested `N=6` ring this is `1/6`, with residual `2.776e-17`.  A biased
rate vector breaks translation covariance by `1.007e-3`.  In continuous time
the same argument makes the Poisson hazards equal, but their common scale is
only a choice of clock; local covariance does not determine seconds per event.

## Locality and ordering

The normalized ring instrument is trace preserving at `1.110e-15` and
translation covariant at `3.470e-18`.  A remote one-event spectator is
unchanged at `4.441e-16`, and disjoint events commute at `3.779e-18`.

The two incidence branches differ sharply:

- Fixed-tree neighboring channels commute at `5.204e-18`.  Every local `Z`
  charge is invariant at `1.110e-15`.
- Tree-advancing neighboring channels have order residual `5.500e-3` and
  change the target `Z` read by `1.236`.  Their order is genuine causal data.

Thus the fixed-tree law is exactly scheduler-independent, while recoupling
creates the noncommutativity needed for local-charge propagation.

## Propagation and the fixed-tree obstruction

Start with two states that differ only by `|0>` versus `|1>` at one memory and
average exactly over the selected uniform edge law.  The tree-advancing branch
has an exact light cone: the largest signal outside graph distance `t` through
the first two events is `1.943e-16`.  A distance-two local signal first appears
at event three (`0.003071`).

The fixed-tree positive control is a real obstruction, not a weak numerical
effect.  After four events its local signal profile is

```text
1.000000  0.221436  0  0  0  0.221436,
```

and the beyond-neighbor signal is `2.220e-16`.  Diagonal crossings can dress
and entangle neighboring memories, but they cannot relay this locally encoded
charge through successive fixed-tree events.  The earlier two-patch result was
therefore a one-hop response, not by itself a propagating phase.

An exhaustive open-chain search finds no endpoint-propagating log of length
three.  The shortest log is

```text
1 0 1 2,
```

which gives endpoint trace-distance signal `0.072788`.  Repeating exactly that
log while retaining all four geometry mediators gives the same endpoint
signal, and the two complete quantum histories retain global trace distance
`1.000000000000`.

## Coarse geometry record

For each edge define the emitted geometry activity

```text
a_i(rho) = Pr(g_i=1 | an event occurs on edge i),
A(rho)   = (1/N) sum_i a_i(rho).
```

This is a local, translation-invariant observable of the append-only event
log.  The two source states initially give coarse activities
`0.469069/0.559605`; after 24 unconditioned events they give
`0.507253/0.510714`.  Their global memory trace distance contracts

```text
t = 0 / 6 / 12 / 24:  1.000000 / 0.451054 / 0.230872 / 0.060495.
```

The same microscopic event law therefore has two operational regimes:

1. retain the quantum geometry log, and global information is preserved by an
   isometry;
2. forget that log, and the memory dynamics is a local contractive channel
   with a classical activity record.

## Scope and next decision

This is a finite `N=6` ring and an open four-memory propagation certificate.
Uniform frequency is selected only among one homogeneous event class.  The
calculation does not select the common physical clock rate, or the relative
abundance of fixed-tree versus tree-advancing incidence types.  The activity
`A` is a candidate coarse geometric observable, not yet a metric, curvature,
or classical field equation.

The next non-arbitrary question is combinatorial: count fixed-tree and
tree-advancing incidences in actual append-only triangulated growth and test
whether those counts select their frequency mixture.  Then study size scaling
and the hydrodynamic law of the activity and charge profiles.

## Reproduce

```text
python working/fusion_tube_causal_network.py
```
