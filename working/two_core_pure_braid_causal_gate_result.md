# Pure-braid causal history reads linking but does not select it

## Verdict

The two-core gate gives a clean, partly positive result:

> A genuine two-core braid history contains exactly the missing mutual-linking datum, but ordinary temporal cohomology and the present abelian incidence ledger erase it.

The stronger nonabelian peripheral longitude recovers the three possibilities exactly,

\[
L_0=\begin{pmatrix}0&0\\0&0\end{pmatrix},\qquad
L_+=\begin{pmatrix}0&1\\1&0\end{pmatrix},\qquad
L_-=\begin{pmatrix}0&-1\\-1&0\end{pmatrix}.
\]

However, the unlinked history remains just as local, causal, reversible, and endpoint-compatible as the two linked histories. Causal consistency can therefore **read** a braid that occurred; it does not **select** nonzero braiding.

## The analytical obstruction

For two ordered timelike cores,

\[
B_2\cong\mathbb Z,\qquad P_2\cong2\mathbb Z.
\]

Let `sigma` be the local half-twist. A pure winding is `sigma^(2n)`. Its Artin action is an automorphism of the punctured-slice fundamental group

\[
\pi_1=F(x_1,x_2).
\]

Every pure braid conjugates each meridian rather than changing its abelian class. Consequently,

\[
(\sigma^{2n})_*\big|_{H_1}=I
\]

for every `n`. This is true integrally, not merely modulo three.

Therefore no construction using only relative time and first-homology monodromy can distinguish the unlinked history from the Hopf histories. This exact fact replaced the planned large triangulation before it could obscure the issue.

## What does detect the braid

The Artin automorphism has the form

\[
\phi_n(x_i)=c_i x_i c_i^{-1}.
\]

The conjugator is ambiguous under `c_i -> c_i x_i^k`. Requiring its own-meridian exponent to vanish fixes that freedom and produces the normalized peripheral longitude. Its exponent on the *other* meridian is the mutual linking number.

The machine census for `n=-3,...,+3` verifies exactly:

```text
fiber H1 action             identity for every n
longitude off-diagonal      n
longitude diagonal          0
composition violations      0
reflection violations       0
```

Thus composition adds linking and reflection sends `n -> -n`. Modulo three, `n=0,+1,-1` give residues `0,1,2`.

## The decisive equal-cost control

We compared three two-move histories:

| history | local word | endpoint permutation | linking |
|---|---|---:|---:|
| canceling control | `sigma sigma^-1` | identity | 0 |
| positive full twist | `sigma sigma` | identity | +1 |
| negative full twist | `sigma^-1 sigma^-1` | identity | -1 |

All three have:

- two locally admissible moves;
- the same abstract causal poset, a two-event chain;
- the same pure endpoint labels;
- identity action on ordinary `H1`;
- an available inverse history.

Only the signed, path-ordered operation record distinguishes them. The zero-linking control therefore survives every current local and boundary constraint.

## Consequence for decorated CST

This identifies a precise information boundary in the present architecture.

The incidence conservation law records an abelian endpoint sector. Pure braiding lives in the kernel of that abelianization. It is provenance rather than final state: a path-sensitive operation log, not another function of the conserved vertex charges.

In the database analogy, the current incidence state resembles a converged materialized view. The braid is contained in the ordered transaction log. The histories `insert/delete`, `insert/insert`, and `delete/delete` can have comparable endpoint bookkeeping while retaining different path information. Erasing the log erases the braid.

The minimal detecting structure can be described equivalently as:

1. the nonabelian Artin action;
2. the normalized peripheral longitude;
3. a signed crossing/transgression ledger.

This does not require nonabelian charge labels. An abelian quantum-double sector may still obtain braiding from a path-sensitive charge–flux crossing record. What must be noncommutative is the transport/history composition before the final abelian read.

## What is now ruled out

Mutual Wilson winding cannot be derived from any combination of:

- individual timelike-core relative classes;
- ordinary `H1` monodromy;
- endpoint incidence charges;
- locality and reversibility alone;
- the unadorned causal order of the two exchange events.

These data are identical for the linked and canceling controls.

## Research conclusion and next gate

The geometry search is complete at the level of ordinary homology. The remaining constructive question is narrower:

> Do the already-derived oriented crown and frame data canonically assign the signed local crossing cocycle, or would such a ledger be a genuinely new decoration?

That is now the correct next gate. If the orientation doublet supplies the sign functorially under local gluing, path-sensitive braid memory can enter decorated growth without a new fitted coupling. If it does not, faithful Wilson winding must remain an explicit discrete bridge principle or a choice between distinct ribbon completions.

## Premortem ledger

| Check | Status | Note |
|---|---|---|
| Analytical test first | FLAG RESOLVED | Pure braids act trivially on fiber `H1`; this was proved before a large triangulation. |
| Observable well-defined | CLEAN | Self-meridian normalization removes the conjugator ambiguity. |
| Smuggled assumptions | CLEAN | Winding is treated as input history, never as a consequence of causal order. |
| Algorithm artifact | CLEAN | Exact free-group reduction; no sampling or move-selection algorithm. |
| Effect size | CLEAN | Linking residues are exact `0,+1,-1`. |
| Simplest alternative | SURVIVES | The equal-length canceling history obeys all present constraints. |
| Falsifiability | CLEAN | An existing growth axiom excluding the canceling word would reverse the selection verdict. |

## Reproduction

```powershell
python working/two_core_pure_braid_causal_gate.py
```

The complete certificate is `working/two_core_pure_braid_causal_gate.json`.
