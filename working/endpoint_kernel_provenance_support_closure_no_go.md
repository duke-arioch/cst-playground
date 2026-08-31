# Endpoint-kernel provenance support-closure no-go

## Statement

Consider the certified `A3 -> A4 -> A5 -> A6` provenance tower in which each
new cap is spacelike to the previous caps and has the same three-event causal
precursor.  Let its named newborn trits be `t_i in F3`, with Haar prior, and
apply a nonconstant symmetric equality/difference endpoint kernel `p(t_i,t_j)`.

Three facts hold.

1. The newborn type is invariant under every anchor-chart interchanger, and
   the raw no-peer-link cylinder weight

   ```text
   product_i mu(t_i) product_(i<j)[1-p(t_i,t_j)]
   ```

   is independent of all six peer birth orders.
2. Each peer birth admits the permutation-covariant incidence refinement

   ```text
   t=g0+g1+g2 mod 3,
   ```

   with nine edge-label triples per `t`; disjoint refinements commute and
   marginalize exactly to the endpoint cylinder.
3. The fixed peer tower is not closed under the kernel.  Every positive
   `p(t_i,t_j)` also assigns weight to a linked-cap birth.  That birth has a
   different Hasse support and cycle rank.  Conditioning the process to remain
   in the peer tower violates DGC at the third peer unless the kernel is
   constant.

Thus the existing fixed-support provenance tower cannot by itself realize a
normalized nontrivial endpoint-kernel growth law.  The minimal successor is a
geometry-indexed provenance functor containing both linked and peer fibers,
not a scalar renormalization of the peer cylinder.

## Proof of chart safety

In an anchor chart,

```text
J_a(x,t)=(x with x_a -> x_a-t, new coordinate t).
```

Changing anchors reexpresses `(x,t)` while preserving the target vector.
The target's named newborn coordinate is always `t`, so every interchanger
preserves it.  The interchangers obey their existing cocycle.  Therefore a
symmetric function of retained named newborn types is chart-safe even though
the full `E_m x F3` tensor splitting is nonsplit.

## Proof of the normalization obstruction

Write

```text
q_same=1-p_same,
q_different=1-p_different.
```

With Haar newborn types, the allowed peer mass after one previous type is
independent of that type:

```text
Z_1=(q_same+2q_different)/3.
```

After two previous types it depends on their equality class:

```text
Z_equal     =(q_same^2+2q_different^2)/3,
Z_different =(2q_same q_different+q_different^2)/3.
```

Their difference is

```text
Z_equal-Z_different=(q_same-q_different)^2/3.
```

For three named types containing two equal and one different value, one birth
order encounters `Z_equal` at its third step and another encounters
`Z_different`.  The unnormalized numerators are identical, but locally
normalized path products differ.  DGC therefore forces
`q_same=q_different`, which removes the decoration dependence.  The theorem
does not reject the full endpoint-kernel law: summing both linked and peer
outcomes restores unit normalization without these conditional denominators.

## Why the omitted outcomes need a different carrier

With three interior events and two peer caps, the Hasse graph has six edges,
five vertices, and cycle rank two.  If the later cap selects the earlier cap,
the three interior-to-newborn relations become transitive; the Hasse graph has
the three old interior-to-cap edges plus one cap-to-cap edge, hence four edges
and cycle rank zero.  The augmentation/duplicate-cycle provenance fiber used
by the peer tower cannot be reused unchanged.

For the certified kernel `p_same=3/4`, `p_different=1/4`, the complete
three-peer cylinder has mass `109/576`; the missing linked sector has mass
`467/576`.  Restricted normalization fails on 162 audited state/order cases,
with maximum exact defect `4/665`.  The constant-kernel control passes.

## Fourier-state meaning

The conditional holonomy/provenance Fourier theorem supplies a Haar prior for
the newborn trit.  Conditioning on a type-zero predecessor remaining unlinked
changes it to

```text
(1/7,3/7,3/7).
```

This is legitimate state/geometry correlation.  It does not contradict the
Haar prior: linked plus unlinked outcomes recover that prior.  Discarding the
linked branch is precisely the operation that creates the support and DGC
problem.

## Scope

This is a no-go for realizing the nonconstant kernel **inside the current
fixed duplicate-cap support family**.  It is not a no-go for the all-depth
abstract marked-causet theorem, the conserved incidence archive, or a future
geometry-fibered quantum growth functor.

Machine certificate:
`support_endpoint_kernel_provenance_tower_realization_gate.py` and its
JSON/result artifacts.
