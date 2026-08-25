# Hesse descent through the triple-cover Čech quotient

## Verdict

A terminal Hesse comparison **can** descend through the symmetric triple-cover
ledger without choosing a preferred top, pair, or spanning tree.

The successful read is not the obvious product of two Hesse comparisons.  It
uses a characteristic-three quotient that exists only because the three
top-boundary records satisfy

\[
k_0+k_1+k_2=0,
\qquad k_i\in K=\mathbb F_3^2.
\]

Define

\[
d(k_0,k_1,k_2)=k_0-k_1.
\]

In characteristic three,

\[
k_0-k_1=k_1-k_2=k_2-k_0.
\]

Consequently every even top permutation fixes (d), while every odd
permutation sends (d\mapsto-d).  The Hesse frame has an exact qutrit-parity
intertwiner for this inversion.  Therefore

\[
\boxed{
Q_{\rm terminal}
=R_{\rm Hesse}\,A_d:
\ell^2(W)\longrightarrow\mathbb C^3
}
\]

is a sharp coisometry whose pulled-back effect is invariant under the full
(S_3) symmetry of the three incomparable tops.

Here

\[
W=\{(k_0,k_1,k_2)\in K^3:\sum_i k_i=0\}
\]

is the 81-state closed triple-cover ledger, and (A_d) coherently folds each
nine-element fiber of (d) to one (K)-label.

## The marked construction fails

Choosing (k_0,k_1) as independent coordinates and (k_2=-k_0-k_1) suggests

\[
R_{\rm Hesse}\otimes R_{\rm Hesse}:
\mathbb C^{81}\to\mathbb C^9.
\]

This is a valid coisometry, but it remembers which top was declared dependent.
Its exact audit gives

| diagnostic | result |
|---|---:|
| coisometry residual | (2.22\times10^{-16}) |
| maximum (S_3) intertwining defect | (0.190941) |
| maximum effect-invariance defect | (0.096225) |
| worst best-output unitarity defect | (0.875) |

Only the identity and the exchange of the two explicitly retained factors
pass.  Permutations involving the dependent top fail.  Thus a spanning-tree
factorization is a coordinate convenience, not an unlabeled physical read.

## The unmarked alternating quotient

The alternating map has kernel

\[
\ker d=\{(t,t,t):t\in K\}.
\]

This diagonal common mode really lies in the closed ledger because

\[
t+t+t=3t=0
\]

over (mathbb F_3).  It has nine values.  Each of the nine quotient labels
therefore has exactly nine preimages.

Define the normalized fold

\[
A_d|k_0,k_1,k_2\rangle
=\frac13|d(k_0,k_1,k_2)\rangle.
\]

Then

\[
A_dA_d^\dagger=I_9.
\]

Every diagonal translation

\[
(k_0,k_1,k_2)\mapsto(k_0+t,k_1+t,k_2+t)
\]

is coherently quotiented with zero residual.  This is a terminal comparison;
the underlying durable edge log is not deleted.

## Full top covariance

All six top permutations were exhausted.  Their exact boundary action is

\[
U_\sigma=
\begin{cases}
I_3,&\sigma\text{ even},\\
-\Pi,&\sigma\text{ odd},
\end{cases}
\]

where (Pi|j\rangle=|-j\rangle) is qutrit parity.  The minus sign follows from
the parity of the chosen Hesse fiducial and is a harmless output phase.

The intertwining law

\[
Q_{\rm terminal}P_\sigma=U_\sigma Q_{\rm terminal}
\]

holds with maximum residual

```text
9.31e-17.
```

The physical effect is strictly unlabeled:

\[
P_\sigma^\dagger Q^\dagger QP_\sigma=Q^\dagger Q
\]

with maximum residual (2.48\times10^{-17}).

This is covariance, not hidden top marking.  Even permutations act trivially
on the quotient and odd permutations act through an explicitly retained
orientation doublet.

## Hesse phase and chart covariance

On normalized coherent quotient fibers, the pulled-back effect is exactly the
original Hesse effect:

| diagnostic | result |
|---|---:|
| fold coisometry residual | (3.33\times10^{-16}) |
| terminal Hesse coisometry residual | (4.44\times10^{-16}) |
| fiber-effect residual | (8.78\times10^{-17}) |
| Bargmann phase | (pi/3) |
| Bargmann magnitude | (1/216) |

All 48 changes of basis in (GL(2,\mathbb F_3)) were also exhausted.  When the
Hesse frame is transported with the displayed decoration chart, the physical
read is unchanged with residual zero.

CST and incidence have therefore supplied:

- the 81-state closed domain;
- its canonical diagonal common-mode sector;
- the nine-state alternating quotient; and
- the full (S_3) transformation law of that quotient.

They still have **not** selected the Hesse fiducial within the nine-state
register.  That remains additional quantum boundary structure.

## Why characteristic three matters

This descent is not generic finite-group bookkeeping.  For the zero-sum
three-top representation (V_p) over (mathbb F_p), the exact scan finds

| coefficient field | (dim\operatorname{Hom}_{S_3}(V_p,\mathrm{sign})) |
|---:|---:|
| (mathbb F_2) | 0 |
| (mathbb F_3) | 1 |
| (mathbb F_5) | 0 |
| (mathbb F_7) | 0 |

Only characteristic three has the required alternating quotient.  In module
language, the zero-sum top representation becomes indecomposable: it contains
the diagonal trivial submodule and has a one-dimensional sign quotient.
Tensoring that quotient with the two-dimensional decoration space produces the
canonical (K=\mathbb F_3^2) read register.

This is the first non-circular structural reason encountered in the project
for characteristic three:

> Three automorphic causal alternatives plus a top-symmetric rank-two terminal
> comparison single out characteristic three among the tested prime fields.

That is selection pressure, not yet a derivation of the decoration group.  It
depends on the three-top causal motif and on asking for this particular kind of
terminal comparison.

## Relation to the earlier sharp obstruction

This result does not contradict the duplicate-top theorem that rejected a
universal sharp Hesse extension with exact parent pullback.

That theorem simultaneously required:

- preservation of a previously selected parent Hesse projector;
- sharp child comparison; and
- exchange symmetry between old and new tops.

The present append-only construction does not identify an old Hesse sector and
does not require exact inheritance of an earlier boundary read.  It retains
all event records during growth and applies a new, symmetric comparison only
at the terminal boundary.  It also coherently quotients the diagonal common
mode rather than asserting that every final (H_1) direction must remain
visible to this one observable.

Thus the two results delimit different architectures:

```text
repeated sharp backreaction with parent inheritance:  forbidden
append-only memory + terminal symmetric quotient:      allowed
```

## Premortem ledger

| check | status | note |
|---|---|---|
| analytical test first | CLEAN | The (S_3)-module map and coisometry identities decide the gate. |
| observable well-defined | CLEAN | Pulled-back effect invariance and output intertwining are coordinate-independent. |
| smuggled assumption | CLEAN WITH SCOPE | The Hesse fiducial remains explicitly additional structure. |
| algorithm artifact | CLEAN | All 81 histories, six permutations, 48 charts, and four fields were exhausted. |
| effect size | CLEAN | The full aggregate-fiber (pi/3) phase survives. |
| simplest alternative | CLEAN | Modular (S_3) representation theory explains the result. |
| falsifiability | CLEAN | Any nonzero symmetry residual or incorrect fiber kernel would reject descent. |

## Next gate

The success may be a special coincidence of three tops and characteristic
three.  The next discriminating test is the automorphic (m)-top family:

1. form (W_m=\{(k_1,\ldots,k_m):\sum_i k_i=0\});
2. classify top-symmetric quotients of (W_m) under (S_m);
3. test (m=4,5) over coefficient characteristics dividing and not dividing
   (m); and
4. determine whether any quotient still supports a nontrivial Weyl/Hesse-like
   comparison without a preferred top.

If only (m=3,p=3) works, the Hesse mechanism is tied to a specific causal
motif.  If a characteristic/top-count pattern persists, we will have found a
general modular rule connecting causal multiplicity to decoration algebra.

## Reproduction

```powershell
python working/append_only_hesse_cech_descent_gate.py
```

The complete certificate is
`working/append_only_hesse_cech_descent_gate.json`.
