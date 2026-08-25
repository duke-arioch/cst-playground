# Append-only gluing across disconnected overlaps

## Verdict

The disconnected-overlap gate passes, and it supplies the term missing from
the connected-overlap model:

\[
\boxed{
\text{local cycle memory }H_1
\;\oplus\;
\text{interface cut memory }\widetilde H_0
\longrightarrow
\text{global cycle memory }H_1 .
}
\]

For the tested family, the Mayer--Vietoris connecting map is an exact
isomorphism

\[
\delta:H_1(X;\mathbb F_3)
\overset{\sim}{\longrightarrow}
\widetilde H_0(F\cap P;\mathbb F_3).
\]

Thus the proposed cut-flux record is not an extra fitted variable or an
arbitrary complement.  It is the incidence boundary of a relative chain at an
intermediate stage, and it becomes a closed global cycle when the second
incomparable birth is appended.

## The causal family

Start with (c) mutually unrelated minimal events.  Append either of two
incomparable maximal events, each above all (c) minima.  Call their one-birth
cores (F) and (P).

- Each of (F) and (P) is a star tree, so each has (H_1=0).
- Their intersection is the (c) isolated minima, so
  (dim\widetilde H_0(F\cap P)=c-1).
- Their union is the Hasse graph (K_{c,2}), so
  (dim H_1(F\cup P)=c-1).

The exact census over (mathbb F_3) is:

| interface components (c) | local (H_1(F)\oplus H_1(P)) | cut rank | final cycle rank | (H_1)-only records | cut-completed records |
|---:|---:|---:|---:|---:|---:|
| 2 | 0 | 1 | 1 | 1 / 3 | 3 / 3 |
| 3 | 0 | 2 | 2 | 1 / 9 | 9 / 9 |
| 4 | 0 | 3 | 3 | 1 / 27 | 27 / 27 |

The (H_1)-only ledger therefore misses every nonzero final cycle.  Adding
the reduced-(H_0) record completes the final cycle space exactly in all three
cases.

## How the cut record becomes a cycle

Choose a zero-sum interface chain (k\in\widetilde H_0(F\cap P)).  Incidence
determines unique relative chains (x_F) and (x_P) in the two trees such that

\[
\partial x_F=k,
\qquad
\partial x_P=-k.
\]

Their union is closed:

\[
z(k)=x_F+x_P,
\qquad
\partial z(k)=0.
\]

Conversely, taking the boundary of the (F)-part of a final cycle recovers
(k).  On every tested component count,

\[
\delta(z(k))=k
\]

with zero residual.  This is the graph Mayer--Vietoris connecting map written
directly in Hasse-edge coordinates.

This also sharpens the meaning of durable memory.  At the one-birth stage the
record need not yet be a closed cycle: it is a **relative chain with a public
cut boundary**.  The second birth contributes the opposite boundary and
promotes the retained record to absolute (H_1).

## Order independence and covariance

Every cut record was propagated along both birth orders.  The final Hasse-edge
records agree exactly:

```text
growth-order residual       0
final-incidence residual    0
cut-recovery residual       0
```

All causal relabelings were also exhausted: arbitrary permutations of the
minimal events and exchange of the two incomparable tops.  There were 4, 12,
and 48 such relabelings for (c=2,3,4), respectively, all with zero covariance
residual.  Exchanging the two tops reverses both the cut orientation and the
final cycle, as exactness requires.

For (c=2), both nonzero cut-basis rescalings pass.  For (c=3), all

\[
|GL(2,\mathbb F_3)|=48
\]

cut-chart changes preserve the same nine final edge records.

## New connection to the Hesse register

The (c=3) interface has

\[
\widetilde H_0(F\cap P;\mathbb F_3)\cong\mathbb F_3^2.
\]

This is exactly the nine-element register used by the Hesse comparison.  Here
the register is not assumed to be shared by the two growth branches: the
incidence-derived connecting map embeds its nine values as nine explicit
six-edge cycles in the final causet.

Applying the Hesse quotient only after that promotion gives:

| diagnostic | result |
|---|---:|
| cut-to-edge isometry residual | 0 |
| Hesse coisometry residual | (6.21\times10^{-17}) |
| maximum residual over all 48 transported charts | 0 |
| Bargmann phase | (pi/3) |
| Bargmann magnitude | (1/216) |

This is a better structural origin for a rank-two quantum memory than simply
postulating a common (mathbb Z_3^2) chart: a three-component causal cut
naturally has two independent relative connectivity charges.

It does **not** derive the Hesse frame.  A marked cut basis was used to display
the qutrit comparison, and all 48 basis changes were checked by transporting
the frame covariantly.  CST supplies the register and its gluing map here; the
choice of Hesse fiducial remains additional quantum structure.

## What has now changed in the candidate architecture

The durable record should no longer be described only as accumulated cycle
flow.  The tested form is a relative homological ledger:

```text
intermediate stage:
    edge-chain record + its public incidence on the current cut

gluing:
    opposite cut incidences cancel under incomparable appends

completed region:
    the same durable record descends to an absolute H1 cycle

boundary observation:
    a transported quantum comparison may read the completed cycle sector
```

This is compatible with the database-log picture: a retained operation can be
locally open, carrying unresolved dependencies at its boundary, and become a
closed conserved transaction only after later compatible records arrive.
Nothing is overwritten and no repeated quantum measurement drives growth.

## Scope

This is an exact kinematic gluing result, not a dynamics.  It establishes:

- the missing cut-memory sector and its dimension;
- its canonical incidence relation to final cycle memory;
- commutation of the two edge-disjoint incomparable appends; and
- compatibility of the rank-two case with a terminal Hesse read.

It does not yet establish:

- a construction on arbitrary causal-set covers;
- associativity for three or more overlapping growth regions;
- Bell-causal scalar occurrence rates;
- selection of (mathbb Z_3), the Hesse frame, or a continuum limit.

## Premortem ledger

| check | status | note |
|---|---|---|
| analytical test first | CLEAN | Exact finite-field incidence and connecting maps decide the claim. |
| observable well-defined | CLEAN | Public cut incidence and final edge cycles precede coordinate choices. |
| smuggled assumption | CLEAN WITH SCOPE | Supports are causally marked; the Hesse frame is explicitly not claimed as derived. |
| algorithm artifact | CLEAN | All records and causal relabelings are exhausted. |
| effect size | CLEAN | (H_1)-only coverage is exactly (3^{-(c-1)}); completion is exact. |
| simplest alternative | CLEAN | The mechanism is Mayer--Vietoris exactness, not emergent dynamics. |
| falsifiability | CLEAN | Failure to span final (H_1) or commute under the two appends would reject it. |

## Next gate

The natural next test is no longer another pairwise example.  It is a
triple-cover associativity cube:

1. express the memory as relative homology, or equivalently a cellular
   cosheaf of edge and cut records;
2. glue three overlapping growth regions in every parenthesization and birth
   order; and
3. require the resulting final edge-chain map to agree without a chosen
   complement.

Passing that gate would upgrade the present pairwise Mayer--Vietoris mechanism
into the beginning of a general append-only causet memory functor.

## Reproduction

```powershell
python working/append_only_disconnected_overlap_gate.py
```

The complete machine-readable certificate is
`working/append_only_disconnected_overlap_gate.json`.
