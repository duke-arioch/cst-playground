# The unique transaction law is a Bell-causal two-cylinder contrast

## Exact coefficient solution

Solving the 12 minimal-port coefficients exactly gives a much sparser answer
than a generic function of the transaction coordinates.  Let

```text
b = precursor contains the other completion
d = increase in dependency-closed access-core size
i = precursor/source-core intersection size.
```

Only two classes are active:

```text
u(b,d,i) = q_-^{-1} 1[(b,d,i)=(0,1,3)]
           - q_+^{-1} 1[(b,d,i)=(1,1,4)],
```

where `q_-` and `q_+` are the scalar probabilities of those two moves at the
four-event root.  The other ten coefficients vanish exactly.

| scalar baseline | `u(0,1,3)` | `u(1,1,4)` |
|---|---:|---:|
| uniform | `7` | `-7` |
| transitive percolation `t=1/2` | `9/2` | `-9` |
| transitive percolation `t=1` | `4` | `-4` |
| transitive percolation `t=2` | `9/2` | `-9/4` |
| generic `1,2,3,5,7,11,13` | `54/13` | `-27/10` |
| generic `3,1,4,1,5,9,2` | `4` | `-40/11` |

Every entry is exactly the signed seed response `(+1,-1)` divided by its root
probability.  The six coefficient tables span only two baseline-dependent
directions.

A common polynomial search was deliberately attempted and rejected.  Even
allowing all Boolean-in-`b` cubic monomials requires 12 monomials to reproduce
the 12 realized points.  That is interpolation, not a closed law.  The sparse
indicator expression above is the actual simplification.

## One-birth-farther gate

Extending from parent stage six to parent stage seven gives

```text
canonical states by event count       1, 6, 42, 347, 3533
unread-quotient components                         1097
readable transition occurrences                    3635
minimal port classes                                 20
new port classes                                      8.
```

All embeddings remain unique.  Every new class receives coefficient zero.
The two-indicator solution satisfies every exact equation and is the unique
solution for uniform growth, all three analytically extended
transitive-percolation laws, and both sampled continuations of each finite
generic CSG prefix.

The next generic coupling `t_7` is not fixed by the supplied seven-entry
generic sequences.  It was not guessed.  For each prefix, `t_7=1` and `t_7=17`
were tested.  The unnormalized completeness residual is linear in `t_7`, so
its exact vanishing at two distinct values proves existence of the indicator
solution for every `t_7`.  Uniqueness was checked at the two samples and is
generic apart from possible exceptional roots.

## It is not a boundary-only artifact

Each active port occurs exactly once in every canonical parent:

| parent stage | parents | `(0,1,3)` occurrences | `(1,1,4)` occurrences |
|---:|---:|---:|---:|
| 4 | 1 | 1 | 1 |
| 5 | 6 | 6 | 6 |
| 6 | 42 | 42 | 42 |
| 7 | 347 | 347 | 347 |

Across all 792 active occurrences, their precursor supports are literally

```text
S_- = 7  = the old ideal containing the marked completion only
S_+ = 15 = the old ideal containing both completions.
```

Neither ever contains a newborn event.  They are spectator extensions of the
two original moves, not effects confined to the initial boundary.

## Why the cancellation works

An old ideal remains an ideal under sequential growth because later events are
born maximal and never become ancestors of old events.  For a CSG law, the
unnormalized weight `W(S)` of a precursor depends only on its intrinsic
`(rho,m)` data.  Hence `W(S_-)` and `W(S_+)` remain fixed in every future
parent `X`, while the normalization changes:

```text
p_X(S_-) = W(S_-)/Z_X,
p_X(S_+) = W(S_+)/Z_X.
```

At the root, `q_±=W(S_±)/Z_4`.  Therefore

```text
p_X(S_-) q_-^{-1} - p_X(S_+) q_+^{-1}
= Z_4/Z_X - Z_4/Z_X
= 0.
```

This proves relative completeness of the literal two-cylinder law at every
future stage for any positive CSG couplings.  It is Bell causal in exactly the
relevant sense: spectators change the common normalization but not the odds or
the intrinsic operator attached to either cylinder.

The finite census additionally proves through eight-event children that the
minimal transaction coordinates `(b,d,i)` identify precisely these two
cylinders.  The all-stage audit subsequently found that a proof also needs the
marked-completion guard `c=1`.  That guard is constant on the finite census and
changes no classes or coefficients, but it prevents a hypothetical later
incidence-span read without the marked completion from entering an active
class.  The guarded `(c,b,d,i)` identification and the normalization
cancellation are both all-stage.

## What this means for the project

This is a genuine closed CST law, but a narrower one than a general
geometry-sensitive backreaction.  The full decorated causet remains the Markov
environment.  The archive couples to a conserved contrast between two
persistent growth cylinders:

```text
F_e = p_e [I + epsilon u_e A],

u_e = +q_-^{-1} on S_-
      -q_+^{-1} on S_+
       0 otherwise.
```

It explains why the extension is unique and why extra port classes are forced
to zero.  It also sharpens the remaining physical question.  A fixed operator
`A` driven by a zero-mean cylinder contrast may be a genuine archive martingale,
or it may be only a classical score/coboundary dressed in quantum notation.
That distinction—not another coefficient search—is now the crux.

## Next gate

The guarded all-stage lemma and predictable quadratic variation have now been
evaluated.  Strictly positive CSG laws give finite nonzero limiting variance,
so the response freezes into a nondegenerate boundary variable.  Two-channel
operator completeness also forces the archive generators to be proportional
and commuting.  The next structural gate is therefore a third intrinsic
Bell-local cylinder channel, or a derived state-dependent archive transport.

Machine-readable output: `completion_location_transaction_law_gate.json`.
