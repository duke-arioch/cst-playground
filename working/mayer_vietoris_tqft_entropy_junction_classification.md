# Mayer--Vietoris seam / TQFT entropy junction classification

## Verdict

There is an exact, useful junction, but it is narrower than an equality with
topological entanglement entropy:

```text
one F3 Mayer--Vietoris seam trit
        = ln(3)
        = gamma[D(Z3)].
```

Thus a seam of dimension `s` carries `s` units of the candidate pointed
`D(Z3)` topological constant.  This is an exact group-matched edge-mode
dictionary.  It does not yet make the CST seam entropy itself the physical
topological entanglement entropy.

## Three observables kept separate

1. The CST quantity is the conditional information lost by forgetting the
   Mayer--Vietoris seam:

   ```text
   S_seam = s ln(3),
   s = c(U intersection V)-c(U)-c(V)+c(G).
   ```

2. For a gapped two-dimensional topological phase, the universal constant is
   `gamma=ln(D)`, after removing boundary-local terms.  The pointed center
   `D(Z3)` has nine one-dimensional sectors, total quantum dimension `D=3`,
   and hence `gamma=ln(3)`.

3. As a finite edge-mode control, put the uniform pure-gauge state

   ```text
   |Psi_G> = |im(delta_G)|^(-1/2) sum_{a in im(delta_G)} |a>
   ```

   on the union graph.  Across an edge split `A|A^c`, its exact entropy is

   ```text
   S_A = [rank(delta_A)+rank(delta_Ac)-rank(delta_G)] ln(3).
   ```

   This is a well-defined extended-edge entanglement observable, but the graph
   alone is not a two-dimensional gapped TV ground state and no area-law
   subtraction has occurred.

## Decisive controls

For the `C4` cover by two paths, the overlap has two components and `s=1`.
The flat-state Schmidt spectrum is `(1/3,1/3,1/3)`, so

```text
S_seam = S_edge = gamma[D(Z3)] = ln(3).
```

This equality alone is not evidence: every term can inherit the same group
order.

For the connected-overlap `K(2,4)` cover, `s=0`, but the direct flat-state
Schmidt spectrum is again `(1/3,1/3,1/3)`.  Therefore

```text
S_seam = 0,
S_edge = ln(3).
```

This falsifies the naive identity `S_seam=S_edge`.

The exhaustive four-vertex census checks all `12,769` ordered covers.  The
two quantities agree in `10,495` cases and differ in `2,274`.  More precisely,
the observed exponents obey

```text
S_edge/ln(3) = s + excess,
excess in {0,1,2,3},
```

with nonnegative excess throughout the census.  The seam is therefore the
candidate topological/overlap contribution; raw entanglement also contains
cut-local data.

## Category controls

The one-trit unit matches the group-matched pointed center exactly:

| candidate | total quantum dimension | `gamma` | residual from `ln(3)` |
|---|---:|---:|---:|
| `D(Z3)` | `3` | `ln(3)` | `0` |
| `D(Z3^2)` | `9` | `ln(9)` | `ln(3)` |
| doubled Fibonacci TV | `1+phi^2` | `ln(1+phi^2)` | `0.18731849` |

For every tested prime `p=2,3,5,7`, one `Fp` seam unit `ln(p)` equals
`gamma[D(Zp)]`.  This demonstrates the finite-group structural identity, but
also shows why the numerical match cannot by itself select a physical
category.

## What is and is not established

Established:

- the Mayer--Vietoris seam is a topological, basis-independent edge-mode
  count;
- its information unit is exactly the pointed-center topological unit for the
  same finite group;
- raw gauge-state entanglement contains additional cut-local information;
- the `D(Z3^2)` and Fibonacci constants are not the one-trit CST unit.

Not established:

- a physical CST-to-`D(Z3)` center functor;
- a two-dimensional gapped ground state on a thickened causet boundary;
- an area-law cancellation or Kitaev--Preskill/Levin--Wen subtraction;
- equality between the residual physical TEE and `s ln(3)`.

The correct next junction is therefore concrete: thicken the graph covers to
two-dimensional cell regions, construct the pointed-TV vacuum state with the
already certified boundary functor, and test whether a regulator-independent
entropy subtraction removes the nonnegative cut excess and leaves exactly
`s ln(3)`.

Primary definitions: [Kitaev--Preskill](https://arxiv.org/abs/hep-th/0510092)
and [Levin--Wen](https://arxiv.org/abs/cond-mat/0510613).  The need to specify
an extended boundary Hilbert space in gauge theory is discussed by
[Buividovich--Polikarpov](https://arxiv.org/abs/0811.3824).

