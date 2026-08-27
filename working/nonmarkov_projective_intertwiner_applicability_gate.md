# Projective-intertwiner applicability gate

## Verdict

**FAIL: the certified support cocycle does not canonically act on the present
D3/D4 history spaces.**

The non-Markov construction starts from the five-event chain/V carrier.  Its
Hasse graph has 4 edges, width
2, and automorphism group order
1.  The certified
support-associator carrier has 6
Hasse edges, width 3, and
automorphism group order
6.  There are
0 causal isomorphisms between them.

Most decisively, the current carrier has
0 three-element
antichains.  The certified cocycle requires a distinguished antichain
`(m0,m1,m2)` so that births can be typed as full support `F` or pair supports
`P,Q,R`.  No such support frame can be read from this carrier.  The D3/D4
history records also contain precursor ideals but no `Z3^3` support charge,
orientation sector, or cocycle-register field.

Although 14641 of the
132283 four-birth histories have pairwise independent new
events, this does not manufacture the missing three-middle support frame.
Assigning `F,P,Q,R` labels would therefore be a new decoration choice rather
than an action induced by the certified cocycle.

## Cylinder-phase obstruction

For conditional probabilities `q(a|h)`, a phase-dressed spectrum-preserving
lift has

```text
H4[(h,a),(k,b)] = q(a|h) q(b|k)
                  exp(i(phi(a,h)-phi(b,k))) H3[h,k].
```

Its coherent cylinder image is multiplied by

```text
s(h) conjugate(s(k)),  s(h)=sum_a q(a|h) exp(i phi(a,h)).
```

Because the positive `q(a|h)` sum to one, `|s(h)|=1` only when every phase in
that child fiber is equal.  Exact recovery of the connected `H3` support then
makes the remaining parent phases trivial.  Thus a nonconstant cocycle phase
cannot preserve the current cylinder law.  The claim that unit-modulus phases
cancel would apply to a partial trace, not to this coherent cylinder sum.

## Consequence

Projective matrices `U3` and `U4` are not defined by the existing data, so the
equations `C U4 = U3 C` and `U4 V = V U3` cannot yet be posed without adding a
new decoration.  Schur multiplicity counting at this point would classify an
assumed representation rather than derive one.

This does not reject projective refoliation in a decorated extension.  It says
that such an extension must first specify a canonical support/register functor
from these append histories to the certified cocycle carrier and must either
retain the register under coarse-graining or explicitly change the cylinder
map.  Both are new physical structure.
