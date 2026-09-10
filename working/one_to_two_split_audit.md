# One-to-two split audit

## Outcome and status

A one-to-two charged-carrier output is compatible with the existing boundary
charge contract. It need not clone, reset, or discard the input. But neither
charge matching nor the tested strong symmetries select its coefficients,
entanglement, or occurrence. **19 diagnostics pass; no split is adopted into
the growth menu.**

The preceding [menu audit](enabled_operation_menu_audit.md) found width at
most two because it supplied two live lines and no operation that increased
their number. Here a prescribed split-and-transport witness reaches width
three. That removes a resource restriction in an alternative signature; it
does not derive geometry or a growth law.

## Signature and analytic classification

Use the existing character group G = F3^2, with all nine characters present
once in a regular carrier R. A carrier at u has character t. One birth x
creates the native edge u->x and two outgoing R carriers at x. Old factors
are identities. With the inherited edge phase k.(phi_u-phi_x), covariance
requires k=t and a+b=t. Consequently every closed isometry of this signature
has the form

```text
S |t>_u = |t>_(ux, Fourier) sum_a c_t(a) |a,t-a>_x,
sum_a |c_t(a)|^2 = 1 for each t.
```

Distinct t columns are orthogonal, so there are no further cross-t isometry
conditions. This is a conditional classification of the declared input,
edge and output representations, using the
[vertex signature result](vertex_intertwiner_signature_classification.md).
It is not a classification of all possible event signatures.

Three representatives were checked:

| Map | Coefficient c_t(a) | Output exchange | All 48 GL(2,3) relabelings |
|---|---|---|---|
| Uniform | 1/3 | Respected | Respected |
| Equal-half | delta(a,2t) | Respected | Respected |
| Directed route | delta(a,t) | Not respected | Respected |

The equal-half output is (2t,2t), whose sum is t modulo three. Simply outputting
(t,t) fails the newborn charge equation for all eight nonzero t. Fixing this
classical-label mismatch does not make arbitrary-state cloning possible.

Even imposing strict ordinary output exchange and simultaneous GL(2,3)
permutation covariance leaves five coefficient classes:

- At t=0: a=0, or a nonzero, with multiplicities 1 and 8.
- At t nonzero: a in {0,t}, a=2t, or a outside span(t), with multiplicities
  2, 1 and 6 per t.

Thus the remaining coefficients obey two normalizations,

```text
|c_zero|^2 + 8 |c_neutral_nonzero|^2 = 1,
2 |c_end|^2 + |c_mid|^2 + 6 |c_offline|^2 = 1.
```

These symmetries do not determine a unique map. This uses fixed permutation
actions, not projective exchange phases or a derivation of particle statistics.

## Information is preserved globally, not copied into each child

All three complete maps are isometries. Numerical isometry residual is at
most 3.34e-16; recovery with a reference has residual below 6.21e-17.
For the uniform map define

```text
|psi_t> = (1/3) sum_a |a,t-a>.
Tr_edge(S rho S*) = sum_t rho[t,t] |psi_t><psi_t|.
```

Each child alone is I_9/9 for every input rho. Cross-total input coherence
survives in the joint edge-plus-live state, not the reduced live pair. The
arbitrary-density and reference tests audit the full linear channel; they do
not assert that an arbitrary charged source state is itself an admissible
closed-universe preparation.

For the gauge-neutral input |0>, the uniform split produces the maximally
entangled neutral pair (1/3) sum_a |a,-a>. Each child has purity 1/9. The
equally symmetric equal-half map instead gives |0,0>, with child purity one.
**Entanglement is an allowed, operationally different choice, not a consequence
of symmetry alone.** Full input purity, including mixed-input purity, is
preserved by S; no old register has been reset.

After compact fusion of a fixed-total-zero pair, its relative label resides
in old edges and the remaining live carrier is always |0>. Splitting that
carrier yields the same new pair for every old relative label. It restores
two-live arity, not the archived information. The corresponding diagnostic
checks identical split outputs for identical post-fusion live inputs; it is
not a new full-circuit simulation of fusion followed by splitting. The
post-fusion premise is inherited from the
[charged delivery protocol](charged_delivery_protocol.md).

## Capacity is an explicit resource

| Output signature | Input live dimension | Output live dimension | Fresh native edge dimension |
|---|---:|---:|---:|
| Two regular G carriers | 9 | 81 | 9 |
| Two fixed complementary character-line carriers | 9 | 3 x 3 = 9 | 9 |

The first signature adds a factor nine of live Hilbert-space capacity, apart
from the native edge. An explicit realization of the uniform map is:

1. Ordinary charged transport: |t> -> |t>_edge |t>_live.
2. Append a new nine-dimensional neutral multiplicity register in |+>.
3. Apply the charge-preserving bijection (t,a) -> (a,t-a).

The new register is nine copies of the trivial representation, not the
single neutral basis vector inside a regular representation. Its capacity
and pure preparation are supplied. This realization has no discarded
environment and does not reuse an old register by erasing it. The image of S
still has dimension nine: extra output capacity is not extra independent
source information. No energy cost, rate, vacuum selection or source-creation
law has been derived.

There is also a lower-capacity factorization:

```text
|(i,j)> -> |(i,j)>_edge |i>_horizontal |j>_vertical.
```

Its children each have dimension three and carry fixed complementary
character lines. It is an isometry with the right total charge and no increase
in total live dimension. However, these are not two regular G carriers: the
chosen line types are not preserved by the full GL(2,3) action. The same
regular-to-regular-pair operation cannot simply be repeated on either child.
Thus increasing carrier count does not universally require increasing total
live dimension. Requiring each child type to contain vacuum and nonzero
characters and be invariant under all GL(2,3) relabelings is an additional
condition; under it, each support contains all nine characters.

## A limited geometry witness

Begin with two regular carriers A,B at s. Split A at x, leaving two live
children there. Transport B to v and the two children separately to u,w.
The Hasse edges are

```text
s->x, s->v, x->u, x->w.
```

The three events v,u,w form an antichain. All 729 assignments of source
charges t,other and split charge a obey the boundary charge equations, with
edge charges t,other,a,t-a. A split is one newborn with one incoming edge
and two outgoing live carriers, not an instantaneous creation of two events.

This is a single prescribed support, not a branching census or autonomous
process. The width-three result exposes the prior two-line assumption; it
does not imply spatial dimension three. The native unoriented incidence
definition remains unchanged. Character conservation here must not be
confused with conservation of a naive sum of vertex incidence registers.

## Premortem and next decision

| Check, in order | Assessment |
|---|---|
| Analytic before simulation | CLEAN: boundary matching gives the full conditional isometry form. |
| Observable | CLEAN: child density matrices and full-reference recovery; geometry only a prescribed witness. |
| Hidden assumptions | FLAG for adoption: output types, extra capacity, coefficient state and occurrence remain supplied. |
| Algorithm artifact | CLEAN within scope: all 48 relabelings, exact finite orbits and all 729 routing assignments; floating-point channel checks supplement the formulas. |
| Scale | FLAG for extrapolation: one support and one birth signature; no continuum or autonomous-growth inference. |
| Simplest explanation | Capacity expansion plus a chosen charge-preserving embedding suffices; no new physical principle required by the result. |
| Falsifier | A nonisometric column, unmatched boundary character, failed claimed symmetry, or hidden loss of reference information would reject the claimed construction. |

These flags block promotion, not the explicitly exploratory signature audit.
The next useful test is composition with established transport and join maps,
including disjoint-operation squares and a complete resource ledger. Do not
equate differently nested split histories merely because their live charges
match: native historical edges and endpoint contracts must also match.
Coefficient selection and occurrence weights remain separate questions; the
previous uniform-menu path-weight failure has not been repaired here.

## Reproduction and evidence limits

Run `python working/support_one_to_two_split_gate.py`.
[Script](support_one_to_two_split_gate.py),
[certificate](support_one_to_two_split_gate.json).

The script computes all three maps, the symmetry orbits, partial traces,
reference recovery, explicit dilation, typed factorization and charge-flow
witness. It checks and hashes the upstream menu and signature certificates;
it does not comprehensively rerun their original protocols. Analytic claims
above explain why the numerical diagnostics generalize to arbitrary input
states within the declared signature. No new prediction ID, mandatory
observation, autonomous growth mechanism or quantum-gravity claim is added.

Follow-up: [split composition](split_composition_audit.md) now passes 18
diagnostics, including complete independent-order maps and split/rejoin loops.
Composition preserves the coefficient freedom; it can transfer those
coefficients into globally observable archive coherence without selecting
an occurrence law.
