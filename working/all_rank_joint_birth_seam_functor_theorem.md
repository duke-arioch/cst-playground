# All-rank joint-birth functor with seam retention

## Verdict

The rank-two theta joint birth globalizes to every finite `F3` holonomy
restriction.  What globalizes is a **family conditional on a projectively
compatible positive state `Omega` and flat phase data**, not a state selected
by causal-set growth.

For a surjective restriction

```text
f : H_child -> H_parent
```

with `r = dim ker(f)`, the intrinsic new pointer is the affine fiber
`f^{-1}(x)`, of cardinality `3^r`.  Given conditional probabilities
`p_f(y|x)` and phases `theta_f(y,x)`, the birth map is

```text
V_f |x> = sum_{f(y)=x} sqrt(p_f(y|x)) exp(i theta_f(y,x))
          |y> |x,y>.
```

The orthogonal fiber label makes `V_f` an isometry exactly when
`sum_y p_f(y|x)=1`.  No choice of a basis or section of `ker(f)` is needed.

## Composition theorem

For consecutive restrictions `H_2 -> H_1 -> H_0`, a positive projective
weight `Omega` disintegrates as

```text
p_21(z|y) p_10(y|x) = Omega_2(z) / Omega_0(x)
```

whenever `z -> y -> x`.  Hence sequential joint births equal the direct
birth after the canonical archive interchanger.  A final class determines
both intermediate restrictions, so alternative spacelike birth orders have
canonically bijective path archives even when their intermediate rank jumps
differ.

Uniform counting weights are the special case
`p_f(y|x)=3^{-r}`.  They compose, but they are **not forced**: the gate's
explicit nonuniform positive `Omega` composes to machine precision.  Likewise,
phases derived from endpoint potentials telescope, while a nonflat
`2 pi/3` path phase produces an order-one obstruction.  Thus refoliation
constrains phases to flat/interchanger data but does not eliminate all phase
or state freedom.

## Mayer-Vietoris seam theorem

For a cover `G=U union V`, compatible local classes can fail to determine a
global class.  The missing dimension is

```text
s = c(U intersection V) - c(U) - c(V) + c(G).
```

Retaining `s` independent seam coordinates completes the local restriction
map to an injection.  Under uniform conditional counting, the information
lost when the seam is discarded is exactly

```text
S_seam = s ln(3).
```

This is an exact conditional seam/edge-mode entropy.  It is
topological-entanglement-shaped, but it is not yet topological entanglement
entropy: no area-law subtraction, physical ground state, or TQFT comparison
identity has been established.

The four-cycle cover with disconnected overlap has `s=1` and seam entropy
`ln(3)`.  The connected-overlap `K(2,4)` control has `s=0` and zero seam
entropy.

## Scope

The algebraic construction holds for all finite surjective `H^1`
restrictions over `F3`.  The finite gate exhaustively corroborates it on the
existing four-vertex birth and cover census.  A neutral tensor spectator
commutes exactly with the birth isometry.

This theorem upgrades closure publication from an isolated rank-two model to
a coherent all-rank candidate functor.  It does **not** derive:

- why publication occurs;
- which positive projective `Omega` supplies the amplitudes;
- which flat phase sector is physical; or
- a continuum/TQFT interpretation of the seam entropy.

Reproduction:

```text
python working/support_all_rank_joint_birth_seam_functor_gate.py
```

