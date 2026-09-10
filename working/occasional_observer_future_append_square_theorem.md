# Occasional observers and future-directed geometry response

## Assembly scope clarification

The finite response families below retain a declared anchor context `j`.
Their covariance does not locate that context in every outcome precursor:
on the unlinked branch `g` can read `o` but cannot read `x` from its own past.
A strictly newborn-local implementation therefore needs an inherited anchor
pointer; a regional implementation must name a read region containing `x`.
The source leaves that interface, and the next-parent context update, open.
The [one-successor audit](c64_successor_interface_audit.md) reproduces the
existing dilation, verifies same-context sibling reuse, and shows why blind
descendant reuse fails when `x<g` has already settled the link question.
These scope limits do not change the finite matrix identities below.

## Statement

Let the intrinsic `K_(2,6)` context carrier be

```text
H_C = span{|T> : T is a four-subset of the six top events}.
```

Suppose an event publishes the sharp support context with hazard `p`, using

```text
K_no = sqrt(1-p) I,
K_T  = sqrt(p) |T><T|.
```

Then the following hold on the first causally legal future-append cell.

1. **Serial record causality.** A durable record produced by event `o` cannot
   condition a spacelike event merely because one linear extension happens to
   generate `o` first. In a serial publication-then-feedback mechanism, the
   record is available only to descendants of `o`. This does not rule out a
   single joint completed-region instrument that correlates a read and a
   geometry outcome in the same update; C52 already licenses that distinct
   mechanism.
2. **Actual append-square consistency.** Append a full-past observer `o` and a
   spacelike anchor `x` with precursor `{a,b,t_j}` in either order. Both orders
   reach the same endpoint. A later event `g` above `o` may consistently choose
   between `x<g` and `x` incomparable with `g`; those final causets differ by
   one intrinsic causal relation.
3. **Passive nonresponse.** Every geometry effect diagonal in the support basis
   has expectation independent of `p`.
4. **Coherent response law.** Put

   ```text
   |u_in>  = uniform superposition of T with j in T,
   |u_out> = uniform superposition of T with j not in T,
   E_j     = I/2 + epsilon(|u_in><u_out|+|u_out><u_in|),
   ```

   where `|epsilon|<=1/2`. For every input state `rho`, observation multiplies
   the off-diagonal contribution to `Tr(rho E_j)` by exactly `1-p`.
5. **Published-record response law.** A descendant kernel with link
   probabilities `q_no`, `q_in`, and `q_out`, distinguished by no publication,
   `j in T`, and `j not in T`, is positive and normalized whenever those three
   numbers lie in `[0,1]`. It is covariant because membership is preserved by
   simultaneous permutation of `j` and `T`. On the uniform carrier its link
   probability is

   ```text
   q(p) = (1-p) q_no + p[(2/3)q_in+(1/3)q_out].
   ```
6. **No observer-rate geometry law.** The sign and magnitude of the geometry
   response are not fixed by `p`. Admissible coherent and record-mediated laws
   can give opposite derivatives with respect to `p`.

All statements except the existence of the two displayed response families
are consequences of serial record causality, the published instrument,
positivity, and covariance. The values of `p`, `epsilon`, `q_no`, `q_in`, and
`q_out`, the eligibility predicate, the locality tier, and the choice between
response mechanisms remain law or state inputs.

## Proof

For serial record causality, the record algebra output by `o` can be an input
only to a later operation in `o`'s causal future. Allowing the spacelike anchor
to use that record in the `o`-then-`x` linear extension, while the
`x`-then-`o` extension has no such input, gives unequal products around the
independent-birth square. The explicit control has conditional defect `0.4`.
This argument does not apply to a single joint birth/read instrument, which has
no intermediate record and must instead pass its own regional Bell and
refoliation gates.

For the append square, the observer has the full eight-event parent as its
precursor, while the anchor has `{a,b,t_j}`. Neither contains the other new
event. Appending them in either order therefore produces the same named
relation. The later precursor is the whole original parent plus `o`, with `x`
optionally included. Down-set closure is preserved, and including `x` adds
exactly the relation `x<g`.

The unread observation channel is

```text
Phi_p(rho)=(1-p)rho+p Delta(rho).
```

For diagonal `D`, `Delta(D)=D`, hence

```text
Tr[D Phi_p(rho)] = Tr[D rho].
```

The bridge part of `E_j` is purely off diagonal in the support basis, so

```text
Tr[E_j Phi_p(rho)]
  = 1/2 + (1-p) epsilon Tr[rho(|u_in><u_out|+h.c.)].
```

The bridge operator has eigenvalues `+1,-1,0`, proving positivity of `E_j` and
`I-E_j` for `|epsilon|<=1/2`.

The classical feedback formula follows by total probability. Exactly ten of
the fifteen four-subsets contain a fixed `j`, giving weights `2/3` and `1/3`.
Both the coherent effect family and the membership predicate intertwine all
`S6` permutations. The anchor event is what turns `j in T` into a relational
invariant rather than a preferred label.

Finally, with the certified witness

```text
epsilon=0.4,
q_no=0.4,
q_in=0.8,
q_out=0.2,
```

the uniform coherent state gives shifts

```text
coherent response:       -0.377123617,
published-record response: +0.200000000
```

between `p=0` and `p=1`. Since both families are positive, normalized,
covariant, pure under retained-record dilation, and refoliation-consistent, no
sign can be attributed to observation itself.

## Interpretation

An event can be an observer without being an external agent: it is an update
that reads a causally available algebra and leaves a usable record. Once that
record is a separate durable fact, its later geometric consequences are
carried forward through descendants. A geometry/read correlation created in
the same update belongs instead to a joint instrument and should not be
described as later record feedback.

This yields a clean separation:

```text
eligibility/hazard       decides whether a read occurs,
publication instrument  decides what becomes a durable fact,
future response law      decides whether and how geometry uses it.
```

The separation is a restriction, not a full dynamics. It rules out both the
linear-extension artifact in which a spacelike event reads a not-yet-causal
record and the shortcut in which “more observers” is assumed to imply a
particular geometry. It also gives the first actual causet square on which
occasional observation and later topology response coexist consistently.

## Certificate

The executable certificate is
`support_occasional_observer_future_append_square_gate.py`. It checks all 720
top permutations, both observer/anchor birth orders, both final geometry
branches, all hazard values, positivity, normalization, pure dilations,
branchwise refoliation, passive nonresponse, exact response formulas, the
premature-read counterexample, and the explicit non-exclusion of a same-update
joint instrument. All 18 registered tests pass.
