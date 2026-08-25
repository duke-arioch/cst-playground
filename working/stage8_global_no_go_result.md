# Global stage-8 no-go for the quadratic one-mode branch

## Decision

The stage-8 quadratic reader-current branch is globally inconsistent with
nonlinear sewing. No choice of the surviving stage-7 coordinate and no choice
of any of the 281 new stage-8 linear-extension coordinates can repair it.

This no-go applies to the present uniform-baseline, single commuting archive
mode, linear-factor ansatz. It does not rule out decorated causal-set growth or
conserved archive backreaction in general.

## Exact obstruction

The nonlinear Jacobian quotient has rank one beyond the linear-extension rows.
Equation 66,897 has zero derivative in the entire 282-dimensional affine
quotient but a nonzero right-hand side. Its intrinsic data are

```text
parent mask                              8826666620
support A                                         79
support B                                         95
elementary symmetric sewing component              2
base residual                                     -1.
```

The full residual—not merely its derivative—was then restricted to the entire
affine stage-8 linear-extension space. The resulting polynomial is

```text
O(a, x_1, ..., x_281) = -1.
```

Its exact census is

```text
constant terms           1
linear terms             0
quadratic terms          0
cubic terms              0
active free variables    0.
```

Hence every candidate linear extension violates this second elementary
symmetric sewing coefficient identically. The earlier exact `0=1` witness is
not a local-coordinate artifact: disconnected finite solutions are ruled out.

## Scope

The assumptions used are

1. the rooted `K2,2` durable qutrit archive;
2. the uniform scalar growth baseline;
3. register-aware intrinsic read classes;
4. one commuting Hermitian archive mode `H`;
5. unnormalized local factors linear in the coupling,
   `W_s = w_s (I + epsilon f_s H)`;
6. normalized read locality, Bell ratios, and exact sequential/general
   covariance through stage 8.

Under these assumptions the attractive stage-6/7 delayed reader-current mode
is a finite-horizon solution, not an all-depth dynamics.

## What survives

The broader decorated-CST lesson survives intact:

- durable conserved registers change what counts as a Bell spectator;
- legitimate conserved flow is incidence-image flow, not naive vertex charge;
- joint archive reads can produce genuine positive geometry backreaction over
  multiple horizons;
- persistence is a powerful selection principle.

What fails is the attempt to encode the complete response in one scalar
coefficient multiplying one operator at first order in `epsilon`.

## Minimal new direction

The obstruction occurs specifically in elementary symmetric component two—the
coefficient associated with second order in the local factors. This points to
a targeted repair rather than another broad scan:

```text
W_s = w_s [I + epsilon f_s H + epsilon^2 g_s H^2].
```

The scalar part must not be removed: for `K=H^2-cI`, the identity and `H^2`
components separately retain the old obstruction. The algebra-closed `H^2`
channel, or tied scalar and traceless channels reconstructing it, is minimal.
The new intrinsic coefficient `g_s` can supply precisely the missing
second-order sewing data while leaving the successful first-order
reader-current law `f_s` intact.

That gate passes exactly: all five order-two sources enter the intrinsic
Bell/read-local response image, and an exact rational solution has zero
residual on 131,792 equations. This does not yet establish orders three
through six. See `stage8_second_order_h2_channel_result.md`.
