# What selects the TV coherent family after the T6 correction?

The non-stationary theorem shows that exact growing consistency alone is
abundant.  The E1 construction supplies a natural Turaev--Viro coherent
family, but its current verification does not yet identify what selects that
family among all coherent extensions.  `fusion_selection_exponents.py`
tests one small part of this question.

## Local exponent family

Let

- \(p_s\) be the exponent of \(d_a\) attached to each boundary label in the
  interface state vector;
- \(p_e\) be the exponent of \(d_a\) attached to each edge consumed from the
  interface by a tetrahedron event;
- \(q\) give the factor \(D_2^{-q}\) for each interface vertex buried by the
  event.

The E1 half-density convention is

\[
 (p_s,p_e,q)=\left(\tfrac12,\tfrac12,\tfrac12\right).
\]

For a rank-one kernel \(K=|w\rangle\langle w|\), consistency is equivalent to

\[
 T^T w_{\rm after}=\alpha w_{\rm before},
 \qquad \lambda=\alpha^2.
\]

## What the existing E1 checks establish

Checks 8a and 8b use two different **3-to-1 vertex-burying shells**.  On
those two shells, every tested matched pair \(p_s=p_e\) passes.  Mismatching
the event and kernel exponents fails.  Therefore those checks establish the
correctness of half density inside their stated shell family, but do not
select \(p=1/2\) from the matched family.

The vertex exponent changes only the overall rate:

\[
 \lambda(q)=D_2^{-2q}
\]

on both tested burying shells.  Thus the convention
\(\lambda=D_2^{-1}\) selects \(q=1/2\), while shape consistency does not.

## Adding the missing boundary move types

The same append-only E1 log contains representatives of all three boundary
Pachner move types:

1. a 1-to-3 tetrahedron birth;
2. a 2-to-2 tetrahedron birth;
3. the two checked 3-to-1 shells.

On the grid

\[
 p_s,p_e\in\{-1,-\tfrac12,0,\tfrac12,1,\tfrac32,2\},
\]

the only pair satisfying the rank-one pullback recursion for **all four
representative moves** is

\[
 p_s=p_e=1.
\]

The measured normalized shape residuals are:

| move | half edges \((1/2,1/2)\) | full edges \((1,1)\) |
|---|---:|---:|
| 1-to-3 | \(3.125\times10^{-2}\) | \(4.30\times10^{-16}\) |
| 2-to-2 | \(1.518\times10^{-1}\) | \(3.96\times10^{-16}\) |
| 3-to-1 vertex swap | \(4.84\times10^{-16}\) | \(3.77\times10^{-16}\) |
| 3-to-1 pillow return | \(4.84\times10^{-16}\) | \(4.71\times10^{-16}\) |

With full edge density and \(q=1/2\), the corresponding raw rates are

\[
 \lambda_{1\to3}=D_2^2=13.090169943749,
 \qquad
 \lambda_{2\to2}=1,
 \qquad
 \lambda_{3\to1}=D_2^{-1}=0.276393202250.
\]

Per-map normalization can of course absorb these rates.

## Interpretation and scope

This result does **not** yet prove a continuous uniqueness theorem; it is a
pinned finite grid in a two-exponent power-law family.  It does establish a
scope distinction that the write-up must make:

- if "consistency" refers only to the chosen vertex-burying coarse-graining
  shells, the half-density checks are exact but do not select the edge
  exponent;
- if it refers to pullback consistency under every append-one-tetrahedron
  boundary move with the same rank-one interface kernel, half density fails
  the 1-to-3 and 2-to-2 representatives, while full edge density passes.

The pointed anchors cannot expose this distinction because every simple
quantum dimension equals one: changing \(p_s,p_e\) changes nothing in
`Vec_Z2` or `Vec_Klein`.

Before E1 is described as an "all-stage" solution, the allowed family of
coarse-graining maps must therefore be stated explicitly.  If only
vertex-burying shells define the stage restriction, the current claim can be
retained with that scope.  If all elementary boundary moves define stage
maps, the kernel/event density convention needs revision.

