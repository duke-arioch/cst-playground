# Selecting the tube--geometry interaction

## Question

The first backreaction witness used

```text
V(chi) = exp(i chi Z_geometry tensor Z_right)
```

with `chi=0.27` chosen by hand.  This note asks whether the local Fibonacci
fusion and framing data select both the generator and its elementary angle.

## Minimal local selection

On the resolved two-channel space, impose three requirements on a Hermitian
local read: it is traceless, diagonal in the fusion-channel basis, and odd
under exchange of the two channels.  The resulting real Pauli-coefficient
system has rank three and nullity one.  Thus its only nonzero solution is
`Z`, up to sign and normalization.  Applying the same local rule to geometry
and to the retained right-regular `M_2` selects

```text
Q = Z_geometry tensor Z_right
```

up to the orientation sign.

For Fibonacci anyons, one elementary framed crossing has eigenvalues
`exp(-4 pi i/5)` and `exp(3 pi i/5)`.  After removing the physically irrelevant
common phase and choosing the least absolute representative, its `SU(2)` part
is

```text
diag(exp(+3 pi i/10), exp(-3 pi i/10)).
```

The elementary interaction is therefore selected as

```text
V = exp(i (3 pi/10) Z_geometry tensor Z_right),
chi = 3 pi/10.
```

The phase-stripped crossing residual is `1.110e-16`.  Expressed in the derived
seven-dimensional tube basis, this event has support on five tubes, and its
right-regular action agrees with the selected unitary at `4.473e-15`.

## Alternative-log test

Insert the selected event before the alternative two-event and three-event
Fibonacci pentagon logs.  The relative-holonomy residual is `2.289e-16`, and
one fixed reconciliation channel closes the full operator basis at
`1.669e-16`.  Thus selection has not damaged path covariance.

The selected event gives:

```text
geometry -> tube trace-distance response    0.951057
tube -> geometry trace-distance response    0.951057
geometry--tube entanglement entropy          0.929977 bits
```

Coarse graining multiplies the retained coherence by
`|cos(2 chi)| = 0.309016994375` per cycle.  Starting from `0.5`, the coherence
is `0.1545085` after one cycle, `0.001408905` after five, and
`3.970029e-6` after ten.

## Two-patch causal relay

Couple one geometry mediator successively to retained memories `A` and `B`.
An unframed real `F` relay is conjugation-blind and carries no detectable
signal (`1.388e-16`).  Replacing it by the framed braid `B = F R F` gives

```text
A -> B trace-distance signal    0.8359254
B -> A backward signal          1.110e-16.
```

The simple relay transports a charge signal but leaves no `A--B` negativity.
An exhaustive search through words of length at most seven in the derived
gate alphabet `{GA, GB, F, B}` finds that the shortest word leaving genuine
memory--memory entanglement after the mediator is discarded has length five:

```text
GA GB B GB GA
```

Its `A--B` negativity is `0.3880552`; no shorter word in this alphabet is
entangling.

## Scope

This is a selection result within the minimal local ansatz: one elementary
framed crossing, a Hermitian channel-diagonal read, and oddness under channel
exchange.  It does not prove uniqueness among higher braid powers,
non-diagonal multi-tube interactions, or larger local memories.  Nor does it
yet select how frequently these events occur in a causal network.  It removes
the fitted coupling angle and exhibits both one-way signal propagation and
mediated quantum entanglement using only locally derived Fibonacci gates.

## Reproduce

```text
python working/fusion_tube_interaction_selection.py
```
