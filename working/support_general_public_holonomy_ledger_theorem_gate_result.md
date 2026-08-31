# General public-holonomy ledger theorem gate: result

## Decision

**PASS, with a structural correction to the proposed cosheaf language.**

For a newborn event with `d` new Hasse edges meeting `s` parent components,
the cycle-rank jump is exactly

\[
r=d-s.
\]

Restriction `H^1(child)->H^1(parent)` is surjective and every fiber contains
`3^r` classes. The birth therefore contributes exactly `r` trits of extension
capacity, but these trits are an affine torsor, not a canonical ordered tensor
factor.

## Exhaustive finite certificate

- `33,866` one-vertex births through five parent vertices: zero rank-formula
  failures and zero restriction/kernel failures.
- `16,932` two-spacelike-birth squares through four parent vertices: zero
  final-graph/refoliation failures and zero rank-additivity failures.
- `12,769` ordered covers formed from every labeled subgraph on four vertices:
  zero Mayer–Vietoris exact-sequence failures.
- `3,658` of those covers have a positive seam space, so the correction is not
  a rare or contrived corner case.
- Every `GL(r,3)` basis change for `r=1,2,3` was checked (`2`, `48`, and
  `11,232` matrices). Controlled publication is covariant; only the zero
  vector is fixed in every chart.
- For `r=1,2,3`, the controlled copy is isometric, tracing it dephases exactly,
  and the conjugate Fourier Haar defect is zero.
- The connected acyclic spectator splitting and `E tensor I` probability
  reduction pass on 32 entangled controls.

## The important negative

Ordinary local `H^1` records are **not** a cosheaf on arbitrary graph covers.
The smallest witness is a four-cycle split into two paths. Both paths have
trivial `H^1`; their overlap consists of two disconnected vertices; their
union has one cycle. Thus:

```text
local compatible-record fiber dimension = 0
global H^1 dimension                 = 1
missing Mayer–Vietoris seam dimension = 1
```

The general gluing theorem is

\[
0\to S_{UV}\to H^1(G)
\to H^1(U)\times_{H^1(U\cap V)}H^1(V)\to0,
\]

where

\[
\dim S_{UV}=c(U\cap V)-c(U)-c(V)+c(G).
\]

The earlier `K(2,4)` result remains exactly correct because its theta overlap
has zero seam: both the global record and the compatible local fiber product
have dimension three and cardinality 27.

## Interpretation

The refoliation-safe public object is the full intrinsic cohomology class with
its restriction maps. A minimal per-birth implementation can use a local
`r`-trit chart, but that chart must transform with the geometry and cannot be
treated as a permanently named factor. On disconnected overlaps, the ledger
must retain seam data; equivalently one should use a derived Čech/chain ledger.

This classifies the form and minimum memory of any closure-publication law. It
does not derive the law itself from CST dynamics. That physical bridge remains
conditional.

## Premortem audit

| Check | Status | Note |
|---|---|---|
| 1. Analytical test first | CLEAN | Rank jump and overlap behavior follow from exact graph-cohomology sequences. |
| 2. Observable well-defined | CLEAN | The observable is the abstract `H^1` class/fiber, not a chosen cycle coordinate. |
| 3. Smuggled assumptions | CLEAN | Publication remains explicitly conditional; only its possible form is classified. |
| 4. Physical vs artifact | CLEAN | Birth orders, graph charts, and all declared covers are exhausted. |
| 5. Effect size | CLEAN | Capacity is exactly `3^r`; missing seam data loses exactly a factor `3^s`. |
| 6. Simplest alternative | CLEAN | The naive cosheaf is rejected by the two-path four-cycle witness. |
| 7. Falsifiability | CLEAN | The gate names rank, restriction, covariance, refoliation, seam, and Bell failures. |

## Reproduction

```powershell
python working\support_general_public_holonomy_ledger_theorem_gate.py
```

- Proof: `general_public_holonomy_ledger_theorem.md`
- Machine ledger: `support_general_public_holonomy_ledger_theorem_gate.json`

