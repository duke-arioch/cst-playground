# Decorated causal-separator memory audit

## Question

After separating raw natural-label serialization from physical separator
memory, how large is the **joint** predictive state when order histories and
the conserved `Z3^4` decoration record are included together?

## Construction

The left observable history is

```text
(h0,h1,h2, ABC relative order),
```

and the right history is

```text
(h1,h2,h3, BCD relative order).
```

The global four-decoration joint and its positive order blocks define a
`162 x 162` cross-Hankel matrix. It is block diagonal in the shared public
separator label `(h1,h2) in Z3^2`.

## Result

At archive scales `0.10`, `0.57`, and `2.00`:

```text
decoration support size                 27
unconditioned joint predictive rank     52
neutral separator block rank             4
each other separator block rank          6
sum over nine separator blocks          52
largest discarded singular value      roundoff zero.
```

The exact rank pattern is

```text
[4,6,6,6,6,6,6,6,6].
```

It is independent of archive scale because changing the positive sector
weights rescales supported blocks without changing their ranks.

## Interpretation

There are two distinct memory questions:

1. If the shared decoration is hidden and must be carried coherently inside
   one unconditional state, the tested predictive dimension is 52. A fixed
   nine-dimensional state is insufficient.
2. Under register-aware `L2` locality, `(h1,h2)` is a legitimate conditioned
   public boundary record. The hidden predictive fiber selected by that record
   has dimension at most six.

Thus the natural object is not one fixed `M9`, but a bundle

```text
nine public boundary keys  ->  predictive fibers of rank 4 or 6.
```

This mirrors an event-sourced database without making the database literal:
the immutable causal log can be large, the boundary key is public, and the
materialized causal state needed for the next local update remains small.

The result also prevents another category mistake. The previously selected
functorial character `M9` and the rank-six order-predictive fiber are different
registers. Equal or smaller dimensions do not identify them. A joint
intertwining growth map must still be constructed.

## Decision

```text
one unconditional joint M9                    FAIL (rank 52)
public-key-conditioned hidden rank <= 9        PASS (maximum 6)
fixed serial MPO interpretation                REJECTED
fibered causal-state interpretation            SUPPORTED
functorial transition maps between fibers      NOT YET CONSTRUCTED
unique global dynamics                         NOT SELECTED
```

The next gate is to factor each separator block into its minimal predictive
fiber and verify that legal births induce path-independent maps between these
fibers while transporting the public `Z3^2` key by incidence flow. That is the
correct finite toy version of “typed causal activities produce spacetime.”

Reproduction:

```text
python working/decorated_separator_memory_audit.py
```
