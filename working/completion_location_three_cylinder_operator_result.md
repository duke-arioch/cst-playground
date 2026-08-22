# The second completion supplies a third cylinder and permits an M3 archive

## Intrinsic three-channel read

Restoring both public completion registers of the `K2,2` archive produces the
root read ledger

```text
support 7    reads completion 2 only
support 11   reads completion 3 only
support 15   reads both completions
supports 0,1,2,3 read neither.
```

These are three different growth outcomes, not two copies of one register.
All three old ideals remain valid precursor ideals under every future maximal
birth.  Their read types are exchanged intrinsically by swapping the two
completion events.

## Operator triangle

Let `q_7,q_11,q_15` be their root probabilities.  Completion symmetry gives
`q_7=q_11`.  For arbitrary Hermitian archive operators `A,B`, define

```text
K_7  =  A/q_7
K_11 =  B/q_11
K_15 = -(A+B)/q_15.
```

The operator-valued completeness equation has two independent directions.
For every later CSG parent `X`, Bell causality gives

```text
p_X(7)K_7 + p_X(11)K_11 + p_X(15)K_15
= (Z_4/Z_X)[A+B-(A+B)]
= 0.
```

Thus the three-channel construction is complete at every stage and for every
positive CSG law.  It also works for the uniform-over-ideals control because
the three literal cylinders have equal probability there.

## Noncommuting Weyl-qutrit realization

On the already available qutrit Weyl carrier, take

```text
P|k> = |-k>
A = (Z+Z^dagger)/2 + (X-X^dagger)/(2i)
B = P A P
C = -(A+B).
```

`P` is an exact involution implementing completion exchange: it swaps `A,B`
and fixes `C`.  The audit gives

```text
operator-triangle residual                 0
completion-exchange covariance residual   0
||[A,B]||_F                                3
generated complex algebra dimension       9 = dim(M3).
```

Hence the three intrinsic cylinders can couple to a genuinely irreducible,
noncommutative qutrit archive.

For every scalar baseline, the effects

```text
E_S = p_S [I + epsilon K_S]
```

have a nonzero symmetric positivity interval.  At half of the certified bound,
all effects are strictly positive, sum to the identity, their positive square
roots form a complete Lueder instrument, and the active effects do not commute.

| baseline | certified `|epsilon|` bound | tested minimum eigenvalue |
|---|---:|---:|
| uniform | `0.07143` | `0.07143` |
| percolation `t=1/2` | `0.05556` | `0.04938` |
| percolation `t=1` | `0.12500` | `0.06250` |
| percolation `t=2` | `0.17083` | `0.01235` |
| generic `1,2,3,5,7,11,13` | `0.18507` | `0.01852` |
| generic `3,1,4,1,5,9,2` | `0.13750` | `0.02500` |

## Selection control

The same completion-exchange involution also admits

```text
A_0=diag(1,-1,0),
B_0=P A_0 P,
C_0=-(A_0+B_0).
```

These operators commute and generate only a three-dimensional diagonal
algebra.  Nevertheless, they pass the same operator completeness, exchange
covariance, strict positivity and Lueder-completeness tests for every baseline.

Therefore

```text
third intrinsic Bell-local cylinder                       FOUND
two-dimensional operator solution space                   FOUND
positive noncommutative M3 realization                    FOUND
noncommutativity selected by cylinder geometry alone      NO.
```

## Interpretation

This is real progress over the two-channel no-go.  CST supplies exactly the
minimal additional outcome needed for noncommutative archive dynamics; no
extra geometric statistic or external clock was introduced.  The old qutrit
Weyl carrier can realize the result faithfully and positively at every growth
stage.

But existence is not derivation.  Completion incidence and Bell-local
normalization fix the operator triangle, not the angle between its two free
directions.  A commuting triangle remains admissible.

## Next gate

The appropriate selector is already present elsewhere in the project: the
support-intersection cocycle and incidence-flow archive transport independently
produce transverse Weyl directions.  Couple the three-cylinder triangle to
that fixed transport and impose the existing functorial/interchanger squares.

The precommitted decision is:

- if commuting and Weyl triangles both sew, quantum structure remains a
  boundary choice;
- if the commuting control fails while a transverse Weyl pair passes, the
  combined CST archive selects noncommutativity;
- if both fail, the three-cylinder merge is incompatible with the established
  archive dynamics.

Machine-readable output:
`completion_location_three_cylinder_operator_gate.json`.

