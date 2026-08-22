# Full-top loop gate: CST does not select the hidden center label

## Question

The full-flux qutrit has three extensions in the completed center,

```text
D_(F,m),    m=0,1,2,
theta=1,omega,omega^2,
```

but their restrictions to the CST support algebra are identical.  Can legal
parallel-top growth or causal relabelling determine `m` without adding a new
rule?

## What a legal growth loop is

Sequential growth is directed and never removes an event, so it has no literal
closed history.  Its coherence loops compare two orders for adding the same
incomparable births.  For `n` named parallel full tops, these paths form the
Boolean `n`-cube:

```text
vertex S       = set of tops already born,
edge (S,i)     = birth of i,
square (S,i,j) = commuting birth diamond.
```

A scalar edge connection `a(S,i) in Z3` is flat when its sum around every
square vanishes.

## Exact cohomology result

Every flat edge phase on a Boolean cube is vertex-gauge exact.  Analytically,
define the vertex potential by integrating from the empty set.  Any two paths
differ by adjacent exchanges, and each exchange is precisely one flat square,
so the potential is path independent.  Therefore

```text
H^1(Boolean growth cube; Z3)=0
```

for every number of parallel births.

The finite matrices were checked through six tops:

| births | vertices | edges | diamonds | `dim H1` |
|---:|---:|---:|---:|---:|
| 2 | 4 | 4 | 1 | 0 |
| 3 | 8 | 12 | 6 | 0 |
| 4 | 16 | 32 | 24 | 0 |
| 5 | 32 | 80 | 80 | 0 |
| 6 | 64 | 192 | 240 | 0 |

All `2!,3!,...,6!` birth orders close for each of the three scalar labels.
Thus no gauge-invariant `Z3` holonomy is available to measure `m`.

## Inheritance cannot see an embedding phase

The functorial full-top birth map is

```text
J_t = I_(3^(t-1)) tensor |+>.
```

Replacing it by `omega^m J_t` changes neither its isometry nor any inherited
observable:

```text
(omega^m J_t)^* E (omega^m J_t) = J_t^* E J_t.
```

This was audited for ancestral dimensions `1,3,9,27`; the largest numerical
residual was `1.78e-15`.  Exact POVM inheritance therefore cannot select the
phase.

## Why strict top swapping does not rescue the selection

The parallel-top relabelling group is `S_t`.  A genuine `Z3` scalar character
would assign exponents `x_i` to adjacent transpositions.  The relation
`s_i^2=e` gives

```text
2 x_i = 0 mod 3,
```

so every `x_i=0`.  The machine relation matrices have zero character nullity
for `S_2` through `S_6`.

It is tempting to identify a raw swap `omega^m P` with the topological spin.
For `m=1,2` its square differs from identity by `sqrt(3)`.  But the rephasing

```text
omega^(-m) (omega^m P) = P
```

restores the strict involution and changes conjugated observables only below
`1.2e-16`.  This is a symmetry-operator phase convention, not a
gauge-invariant ribbon twist.  Equating the two would be a new axiom.

## Direct center control

For both orientation sectors and every `m=0,1,2`:

- the restriction of `D_(F,m)` to support is identical;
- `beta_F(F,F)=1`;
- `Pi_(F,m)(F)^3=I` below `1.25e-15`;
- every operator-valued center hexagon already passes.

Hence all three labels survive the only intrinsic `Z3` full-flux relation.

## Verdict

Existing decorated CST growth **does not select `m`**.  The hidden central
label is genuine additional superselection data relative to the present
decoration law.  A claim that CST derives `m=0` from strict relabelling would
confuse a removable global symmetry phase with topological spin.

This is a useful stopping result rather than a failure.  The categorical line
has reached a sharp boundary:

1. CST forces the support Weyl qutrit and the nontrivial associator;
2. the center supplies a complete consistent non-pointed quantum theory;
3. current CST data determine the qutrit algebra but not its ribbon extension.

## Minimal optional selector

There is one natural additional postulate:

> **Causal transparency:** an undecorated full-top birth is a local
> vacuum-condensable excitation, so its completed sector must have trivial
> twist and lie on a symmetric causal boundary.

This postulate uniquely selects `m=0`.  Only `D_(F,0)` has twist one, and it is
the qutrit generator of the self-centralizing Heisenberg Lagrangian sector.
The `m=1,2` extensions have nontrivial cube-root spins and fail the transparency
condition.

That selector is economical and compatible with the CST interpretation, but
it is an added bridge principle, not a consequence of order plus the current
conservation law.

## Recommended conclusion for this line

Further unconstrained `F/R` enlargement is unlikely to narrow the theory:
the complete center already proves consistency and necessarily contains all
three labels.  The productive choice is now explicit:

- adopt causal transparency and obtain the neutral Heisenberg boundary toy
  model; or
- retain all three labels and seek a dynamical/orientation mechanism that
  chooses or mixes their superselection sectors.

Machine source and certificate:

- `full_top_central_label_gate.py`
- `full_top_central_label_gate.json`

