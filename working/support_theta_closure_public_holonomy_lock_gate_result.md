# Eventwise versus delayed theta-closure holonomy lock

## Verdict

The proposed identification cannot be imposed birth by birth on the existing
public Weyl instrument.  It can be implemented consistently as a **new delayed
publication law at intrinsic cycle closure**, but overlapping closures require
a growing fiber-product record rather than the old fixed nine-valued `H`.

The result is therefore:

```text
strict local lock to existing H dynamics        FAIL
isolated intrinsic theta-closure copy           PASS
connected-spectator/refoliation covariance      PASS
one fixed H9 across overlapping theta charts    FAIL
closure-indexed homology fiber-product ledger   PASS on K(2,4)
```

## Why the eventwise square fails

The five-event theta causet grows as

```text
        top
      /  |  \
     1   2   3
      \  |  /
       bottom
```

Before the final top is appended, its Hasse graph is a tree.  Hence every
prefix has cycle rank zero and `h=0`.  The final top creates two independent
cycles at once.

Because the candidate map `h=B H` is invertible, imposing it at every prefix
would force the accumulated public record and every new increment to be zero.
But the certified interior Weyl leaf at `scale=0.23, lambda=0.31` has all nine
outcomes in its support:

| quantity | value |
|---|---:|
| smallest outcome probability | `0.0228295997` |
| zero-increment probability | `0.2876741339` |
| nonzero-increment probability | `0.7123258661` |

Thus the eventwise square fails structurally, with order-one probability.  A
different natural birth order cannot repair it because all six orders remain
trees until the same final closure.

## Minimal delayed construction

At the final top, the completed `K(2,3)` theta has

\[
H_1(\Theta;\mathbb F_3)=\mathbb F_3^2.
\]

In the canonical theta basis, its six contragredient path actions are literally
the same matrices as the public-`H` actions.  The delayed copy is therefore

\[
W|h\rangle=|h\rangle|H=h\rangle,
\]

or its charge conjugate.  It has:

- zero isometry residual;
- zero `S3` covariance residual;
- zero disjoint-reader copy-order failures;
- exact agreement across all six middle-birth orders;
- exact dephasing after one public copy is traced;
- zero connected boundary-neutral spectator residual.

The unpublished coherent control has Fourier Haar defect `8/9`; after delayed
publication the defect is exactly zero.

This is a valid constructive bridge, but it is not the existing full-support
Weyl leaf instrument.  It is a new sharp controlled copy triggered by an
intrinsic topology-changing event.

## The overlap obstruction

The first nontrivial overlap is `K(2,4)`, with global holonomy

\[
(a,b,c)\in\mathbb F_3^3.
\]

Its two theta charts read

\[
(a,b),\qquad(b,c).
\]

Consequently:

| record census | count |
|---|---:|
| apparently independent local pairs | `81` |
| compatible fiber-product pairs | `27` |
| incompatible pairs | `54` |
| sectors where one `H in F3^2` equals both chart records | `3/27` |

One fixed nine-valued record therefore covers only `1/9` of the global
holonomy sectors and loses `8/9`.  This is not a poor choice of basis: the two
local reads jointly reconstruct all three global coordinates, so their public
record must have at least 27 values.

The correct overlap construction is the already-predicted fiber product:

```text
local theta records (a,b) and (b,c)
        -> identify the shared b
        -> global public record (a,b,c) in F3^3
```

Copying the two compatible chart records to disjoint readers has zero order
failures.  What fails is only the attempt to compress the global record back
into one fixed `F3^2` register.

## Programme consequence

The discrete bridge has now been constructed as far as the finite geometry
allows, and its price is explicit:

```text
append-only edge/incidence archive remains coherent
        -> an intrinsic closure creates new H1 coordinates
        -> copy those coordinates into a closure-indexed public ledger
        -> glue overlapping public records by homology fiber products
        -> tracing an actual reader dephases the published coordinates
        -> conjugate provenance statistics are Haar
```

This looks more like a cosheaf of public records than one permanent global
qutrit ledger.  It fits the chain/Čech architecture already derived, but the
law saying “publish every newly completed holonomy coordinate” remains an
additional dynamics.  The current growth axioms neither select nor forbid it.

## Premortem audit

| Check | Status | Note |
|---|---|---|
| Analytical test first | CLEAN | Tree rank zero versus final theta rank two decides the local square. |
| Observable well-defined | CLEAN | Cycle rank, public support, copy covariance, and the overlap fiber product are intrinsic. |
| Smuggled assumptions | CLEAN | The delayed copy is explicitly classified as a new closure law. |
| Physical vs artifact | CLEAN | All six branch orders and exact causal symmetries are used. |
| Effect size | CLEAN | Local violation is `0.7123`; one-register overlap loss is `8/9`. |
| Simplest alternative | CLEAN | Public `H` remains an independent ledger until holonomy is explicitly copied. |
| Falsifiability | CLEAN | Zero-only leaf support, failed closure covariance, Bell leakage, or a nine-value globalization would reject the result. |

## Reproducibility

- Script: `support_theta_closure_public_holonomy_lock_gate.py`
- Machine ledger: `support_theta_closure_public_holonomy_lock_gate.json`

