# The seam cocycle is quantized but not selected

## Verdict

The complete local classification gives a sharp stopping result:

```text
local sharp seam advance              imposed by crown geometry
unitarity                              passes
C3 chart covariance                   passes
charge/holonomy character gluing      passes
reflection conjugation                passes
spectator locality                     passes
oriented gauge classes                k = 0,1,2
continuous freedom                    none
unoriented choices                    trivial or nontrivial
current CST selects nontrivial        no
```

Thus our desired Wilson winding is the unique nontrivial seam class up to orientation, but the present CST axioms do not exclude the trivial class.

## General local seam transport

A sharp crown advance takes counter state \(q\) to \(q+1\). The most general local unitary preserving that deterministic support is

\[
W_m|q\rangle=\omega^{m r_q}|q+1\rangle,
\qquad r_q\in\mathbb Z_3,
\]

where \(m=c\cdot h\) is the Wilson-character residue. Allowing an arbitrary circulant unitary would add quantum mixing not present in the causal seam geometry; the classification is explicitly restricted to the sharp advance.

The three link exponents form

\[
r=(r_0,r_1,r_2)\in\mathbb Z_3^3.
\]

A diagonal frame change with exponents \(d_q\) acts by

\[
r_q\longmapsto r_q+d_{q+1}-d_q.
\]

It can move the phase between links but cannot alter

\[
k=r_0+r_1+r_2\pmod3.
\]

After one closed three-step winding,

\[
W_m^3=\omega^{km}I.
\]

Therefore \(k\) is the complete chart-gauge invariant.

## Exhaustive classification

The 27 local link-character assignments split into exactly three gauge orbits:

| \(k\) | canonical representative \(r\) | closed phase | interpretation |
|---:|---|---|---|
| 0 | \((0,0,0)\) | \(1\) | trivial seam |
| 1 | \((0,0,1)\) | \(\omega^m\) | desired Wilson winding |
| 2 | \((0,0,2)\) | \(\omega^{-m}\) | reflected/conjugate winding |

Each orbit contains nine link placements. All operators are unitary and obey the closed formula to residual below \(2.5\times10^{-15}\).

A broader control began with all \(3^9=19{,}683\) cube-root phase tables \(e(m,q)\):

| constraint | survivors |
|---|---:|
| none | 19,683 |
| closed normalization and gluing | 2,187 |
| local linkwise character gluing | 27 |
| diagonal-gauge classes | 3 |

The 2,187 weak survivors divide equally among \(k=0,1,2\). Strengthening gluing from the closed product to every local link removes representatives, not invariant classes.

## Why an elementary rephasing does not remove \(k\)

One might try to multiply each elementary step by a sector-dependent ninth root and set \(W_m^3=1\). That is not compatible with the character-gluing law. A gluing-compatible rephasing is itself a character,

\[
\lambda_m=\omega^{\ell m},
\]

and hence \(\lambda_m^3=1\). It cannot change \(k\). The exhaustive rephasing residual is below \(2.5\times10^{-15}\).

This matters: the closed phase is a relative phase across Wilson sectors, not an unobservable common phase of one isolated state.

## Reflection leaves one binary choice

The orientation doublet for class \(k\) is

\[
T_k(m)=\operatorname{diag}(\omega^{km},\omega^{-km}).
\]

Reflection swaps the two entries and sends \(T_k\mapsto T_k^\dagger\). Consequently \(k=1\) and \(k=2\) are the same nontrivial unoriented theory with opposite orientation conventions.

The true residual ambiguity is therefore not three-way and not continuous. It is binary:

```text
k=0       closed causal winding ignores Wilson holonomy;
k=+/-1    closed causal winding faithfully detects it.
```

Locality, reflection and gluing permit both.

## Optional selector 1: faithful Wilson response

Requiring the closed winding to distinguish every nonzero residue means the map

\[
m\longmapsto km
\]

must be injective. This removes \(k=0\) and leaves the unique conjugate pair \(k=\pm1\).

This is economical and operationally clear: if edge decorations are a connection, a nontrivial Wilson loop should be readable by a winding. But the existence of the earlier Wilson instrument does not prove that the crown seam must couple to it. “Faithful Wilson winding” remains a bridge principle, not a theorem of locality or conservation.

## Optional selector 2: ribbon balancing

For the candidate \(D(\mathbb Z_3^2)\) dictionary, take mutual monodromy

\[
B((c,h),(c',h'))
=\omega^{c\cdot h'+c'\cdot h}.
\]

The balancing equation is

\[
T_k(x+y)=T_k(x)T_k(y)B(x,y).
\]

All \(81^2=6{,}561\) equations were checked for each \(k\):

| \(k\) | violations |
|---:|---:|
| 0 | 4,320 |
| 1 | 0 |
| 2 | 4,320 |

Thus candidate ribbon balancing selects \(k=1\) exactly.

This is not yet a derivation. The full mutual-braiding operator has not been measured from CST cylinders, and identifying the seam winding with a ribbon twist is precisely the bridge under examination. Imposing balancing now would assume the desired categorical completion.

## Relation to the earlier center ambiguity

The existing twisted-center audit found three full-top extensions with spins \(1,\omega,\omega^2\), and the full-top growth-loop gate proved that current CST support data do not select among them. The seam classification has the same threefold extension shape.

They should not yet be identified as the same label. What the comparison establishes is a shared structural limitation: the causal/support algebra determines the qutrit and its covariance, but not its ribbon extension.

## Conclusion

The wrap-cocycle problem has narrowed as far as the present axioms can narrow it:

\[
\boxed{\text{trivial winding}\quad\text{or}\quad\text{unique faithful winding up to orientation}.}
\]

No adjustable real parameter remains. This is a much better endpoint than an arbitrary coupling, but it is still a genuine choice.

The next justified test is a linked-pair CST cylinder that attempts to derive the candidate mutual monodromy without using the quantum-double dictionary. If that succeeds, the balancing identity fixes \(k=1\). If it does not, this line should stop and the toy model should state one explicit bridge postulate:

> A closed causal winding faithfully reads the conserved Wilson character.

## Premortem ledger

| Check | Status | Note |
|---|---|---|
| Analytical test first | CLEAN | The invariant and three classes follow analytically and were exhaustively enumerated. |
| Observable well-defined | CLEAN | \(k\) is the chart-gauge-invariant relative phase of the closed winding. |
| Smuggled assumption | CLEAN | Faithfulness and ribbon balancing are optional selectors, not inherited laws. |
| Algorithm artifact | CLEAN | No simulation, optimization, or birth ordering appears. |
| Effect size | CLEAN | This is an exact discrete classification. |
| Simplest alternative | CLEAN | The trivial class was retained and is the decisive control. |
| Falsifiability | CLEAN | A fourth gauge class or a base axiom excluding \(k=0\) would overturn the conclusion. |

## Reproduction

```powershell
python working/crown_seam_transport_classification.py
```

The full certificate is `working/crown_seam_transport_classification.json`.
