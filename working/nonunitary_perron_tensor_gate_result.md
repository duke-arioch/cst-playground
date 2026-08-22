# Nonunitary Perron-tensor gate

## Minimal ansatz

Assign one finite-dimensional pure tensor `T_g` to each archive label and keep
the already-certified projective multiplication law

```text
T_g T_h = sigma(g,h) T_(g+h).
```

The tensor is allowed to be strongly nonunitary in the Euclidean metric. Its
positive left/right objects must be selected intrinsically by the transfer,
not supplied as external boundary reads.

For the irreducible qutrit block, every candidate has the form

```text
T_g = H W_g H^-1.
```

The intrinsic pair is

```text
L=(H^-1)^dagger H^-1,
R=H H^dagger/3.
```

## Exact theorem

This is not limited to dimension three. For any projective representation of
a finite group with unit-modulus multiplier,

```text
G=sum_g T_g^dagger T_g
```

is positive and obeys `T_h^dagger G T_h=G`. Hence every such representation
is unitarizable. The nondegenerate twisted `Z3^2` group algebra is `M3`, so its
irreducible block is precisely the Weyl qutrit; higher finite-dimensional exact
representations are sums of the same unitarizable structure.

With the intrinsic metric,

```text
Tr[L T_alpha R T_beta^dagger]
 = Tr[W_alpha W_beta^dagger]/3.
```

All nonunitary similarity data cancel from every cylinder Gram entry.

## Machine audit

Four unrelated transforms were tested, including a condition-number-`20.04`
tensor with Euclidean unitarity defect `164.12`.

```text
worst Perron residual                       1.03e-14
worst intrinsic event-probability residual  ~1e-16
worst two-event kernel/Weyl residual         2.90e-15
```

The left and right Perron fixed spaces are one-dimensional in every test. The
full two-event kernels remain strongly positive and identical to the unitary
Weyl reference.

Using the Euclidean metric instead creates apparent probability shifts as
large as `2.2544`. This is the falsifying control: a large “backreaction” can
be manufactured solely by refusing to transform the physical metric along
with the tensor.

## Verdict

```text
nonunitary pure projective tensor             EXISTS
intrinsic positive Perron pair                EXISTS, UNIQUE IN IRREDUCIBLE BLOCK
physical dependence on nonunitary similarity EXACTLY NONE
Euclidean apparent backreaction               GAUGE ARTIFACT
horizon-three decoration obstruction          UNCHANGED
exact pure-projective tensor route             CLOSED IN ALL FINITE DIMENSIONS.
```

To escape this theorem, the next tensor must cease to be a pure projective
representation. It needs at least one of:

- multiple coherent tensors/Kraus legs per public label;
- genuine dependence on causal context; or
- a new intertwiner/associator law replacing exact projective multiplication.

Each is new dynamics. The first resembles the already-built outcome-resolved
CP archive but must use coherent cylinder contraction rather than an
orthogonal retained record; the ordinary CP version is already known to be
classical on fine histories and incompatible with the constructive
quantum-measure hierarchy.

## Premortem effect

The premortem converted what could have been a large nonunitary parameter fit
into an exact unitarizability test. It also forced the Euclidean metric to be
kept only as a gauge-artifact control.

