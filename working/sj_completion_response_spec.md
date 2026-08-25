# State-first completion response: minimal specification

## Question

Can a quantum state on a causal-set field algebra distinguish the two exact
completion cylinders without putting a feedback coefficient into the growth
law by hand?

The root geometry is the four-event `K2,2` causet

```text
0,1 < 2,3.
```

The two persistent supports from the exact transaction law are

```text
S_- = {0,1,2}   (mask 7):  the new event is linked only to marked maximum 2,
S_+ = {0,1,2,3} (mask 15): the new event is linked to both maxima 2 and 3.
```

Support `{0,1,3}` (mask 11) is the exchange-covariance control for `S_-`.

## Algebra and state

For a finite causet `C`, let `R_C` be a real retarded kernel supported on the
strict causal relation.  Define

```text
Delta_C = R_C^T - R_C,
H_C     = i Delta_C,
W_C     = Pos(H_C).
```

`W_C` is the finite Sorkin--Johnston covariance.  It is positive semidefinite
and obeys

```text
W_C - W_C^T = i Delta_C.
```

The calculation does **not** claim that causal order uniquely selects `R_C`.
It audits two small covariant families, with the link coefficient fixed to one:

```text
interval family: R(k)  = L + k (C-L),        0 <= k <= 2,
path family:     R(mu) = C + mu C^2,        -1 <= mu <= 1,
```

where `C` is the strict causal matrix and `L` its transitive reduction.  These
families test sensitivity to long relations and path multiplicity.  They are
modelling inputs, not consequences of CST.

## Observable

On the old four-event boundary use the normalized completion-odd mode

```text
o = (0,0,1,-1)/sqrt(2).
```

The response to support `S` is

```text
a_S = o^* ( W_child(S)|_old - W_parent ) o.
```

This is invariant under relabellings preserving the marked completion; under
exchange `2 <-> 3`, `o` changes sign but `a_S` does not.  It measures a state
change on the unchanged old algebra: the old commutator itself must remain
unchanged.

## Analytical prediction

For the parent and `S_+` child, vertices 2 and 3 have identical causal
neighbourhoods.  Therefore

```text
Delta_parent o = 0,
Delta_+ o      = 0,
W_parent o     = 0,
W_+ o          = 0,
```

and `a_+ = 0` exactly.

For `S_-`, the new event is linked to 2 but not 3.  Every kernel in the stated
families has nonzero link coefficient, so `Delta_- o != 0`.  Since
`W = (|i Delta| + i Delta)/2`, its real quadratic form gives

```text
o^* W_- o = (1/2) o^* |i Delta_-| o > 0.
```

Thus `a_- > 0` is a symmetry-protected zero/nonzero response.  Its magnitude
is not predicted without selecting the propagator normalization and dynamics.

## Gates

1. `W` is positive and satisfies the commutator identity.
2. The old commutator is unchanged by either birth.
3. `a_+ = 0` and `a_- > 0` throughout both kernel families.
4. Support 11 is the permutation image of support 7.
5. Adding a disconnected spectator leaves the response unchanged.
6. No claim is made that the response already supplies a growth probability.

## Premortem

| Check | Status | Note |
|---|---|---|
| Analytical test first | CLEAN | The zero/nonzero result is proved on five events before scanning. |
| Observable well-defined | CLEAN | The odd-mode variance is permutation-covariant and sign-independent. |
| Smuggled assumptions | FLAG/CONTAINED | The retarded kernel is explicit input and is varied over two families. |
| Physical vs algorithmic | CLEAN | The calculation is deterministic spectral algebra, with no sampler. |
| Effect size | CLEAN | Both absolute activation and its kernel range are reported. |
| Simplest alternative | FLAG/CONTROLLED | Old causal relations and their commutator do not change; only the global state restriction does. |
| Falsifiability | CLEAN | A nonzero `a_+`, zero `a_-`, covariance failure, or positivity failure rejects the construction. |

The two flags forbid interpreting a pass as a unique fundamental law.  They do
not prevent testing the structural zero/nonzero selector.
