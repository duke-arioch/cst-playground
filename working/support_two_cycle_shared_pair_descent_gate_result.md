# Two-cycle shared-pair descent gate

## Verdict

**MAXIMAL LOCAL TRIPLE LAWS FAIL HIGHER DESCENT; A WEAKER GLOBAL SCHEDULER
PASSES.**

The smallest physical carrier containing two three-cap cycles with a literal
shared pair has been constructed. The two maximal triple POVMs agree exactly
on their shared pair effects, but they cannot be restrictions of one four-cap
POVM. Thus compatible local contextual nets do not automatically glue one
dimension higher.

This is not an obstruction to every observer functor. A shared durable pair
scheduler gives an explicit covariant four-cap instrument at lower effective
resolution.

## Physical carrier

Start with one root, three middle events, four full-support tops `A,B,C,D`,
and the three partial tops `P,Q,R`. The resulting causet has

```text
vertices                       11
cover edges                    21
cycle rank                     11
natural top orders             7! = 5040
```

The four completed regions omit `A`, `B`, `C`, and `D`, respectively. All are
past closed. The cycles `(A,B,C)` and `(A,B,D)` therefore share the **same**
regions `A,B`; they are not separately relabeled copies.

The natural incidence carrier extends to

```text
M3^4 x M2^3,
dimension 648,
affine dimension 4*2+3 = 11 = dim H1.
```

The cap-order carrier reduces exactly from 5040 dimensions to

\[
 \mathbf1\oplus(\mathbb R^6\otimes\mathbb R^4),
\]

of dimension 25. The four standard cap rays have mutual overlap `-1/6`.
Decoration tensors with the identity throughout this gate.

## Local thresholds

Every pair separately admits the seven-position canonical law through

\[
 \eta_{\rm pair}={6\over1+\sqrt{35}}
 =0.867543491135\ldots .
\]

Optimizing the three-cap parent gives

\[
 \eta_3=0.847041446561\ldots .
\]

Both threshold parents are positive and complete. Swapping `C` and `D`
conjugates one cycle into the other to residual `4.44e-16`.

## Weak versus strong shared-pair descent

The two parents have identical four-outcome `AB` effects:

```text
maximum shared-effect residual = 2.22e-16.
```

Their standalone Lüders realizations do not agree after the third outcome is
forgotten:

```text
AB superoperator difference              0.2835367433
output trace-distance witness             0.1254434817
probability difference                    2.65e-16
```

So weak effect descent passes while local-collapse descent fails. The
difference is purely in the retained quantum state, not the shared outcome
probability.

## Four-cap obstruction

A global four-cap effect `G_abcd` would, inside each fixed `AB=ab` branch,
jointly refine the binary `C` and `D` decompositions. For `AB=++`, this is the
four-matrix feasibility problem

\[
 X\ge0,\quad E-X\ge0,\quad F-X\ge0,\quad H-E-F+X\ge0.
\]

Its optimized common positivity margin is

```text
-0.0003232731277.
```

The negative margin is not used by itself. The gate constructs positive dual
operators `Y1,...,Y4` satisfying

\[
 Y_1-Y_2-Y_3+Y_4=0
\]

with

```text
balance residual                 2.03e-14
trace-normalization residual     4.44e-16
minimum dual eigenvalue         -4.27e-17
Farkas objective                -0.0003232568243
```

The balanced PSD witness with negative objective excludes every `X`.
Consequently the two maximal triple POVMs have no four-cap parent even though
their shared pair effects coincide exactly.

## Scheduler repair

Choose one of the six cap pairs uniformly, retain that scheduler branch,
apply its canonical compatible instrument just below `eta_pair`, and
fair-sample the other two output bits. This gives an `S4`-covariant global
instrument with

```text
effective cap strength               0.433771744568
minimum effect eigenvalue            0.000699823473
completeness residual                2.22e-16
single-marginal residual             1.11e-16
S4 covariance residual               1.39e-16
instrument completeness residual     2.22e-16
```

The repair does not reproduce the standalone maximal triple parents. It
replaces them with restrictions of one weaker global law.

## Interpretation

This establishes a finite **resolution-versus-descent tradeoff**:

```text
pairwise legal resolution             0.867543...
isolated triple resolution            0.847041...
two maximal triples glued globally    impossible
explicit four-cap scheduler           0.433772...
```

The last number is a constructive lower bound, not the optimal four-cap
resolution. The result does not yet establish a monotone scaling law with
region number. It does show that a fundamental observer functor cannot assign
each completed overlap its independently maximal local instrument. Resolution
or correlation structure must depend coherently on the larger overlap
complex.

## Premortem audit

| check | status | note |
|---|---|---|
| Analytical test first | CLEAN | Four-cap feasibility factorizes into binary refinement problems inside each shared `AB` branch. |
| Observable well-defined | CLEAN | The cycles share literal completed regions and one common carrier. |
| Smuggled assumptions | CLEAN | Seven-position canonical correlations and standalone Lüders updates are explicitly declared observer-law choices. |
| Physical vs artifact | CLEAN | The no-go uses a balanced PSD Farkas witness, not projection failure. |
| Effect size | CLEAN | The state-update mismatch is `0.2835`; the smaller effect obstruction is separately certified. |
| Simplest alternative | CLEAN | A shared scheduler control proves that higher descent itself is possible. |
| Falsifiability | CLEAN | A four-cap parent of the two threshold triples or failure of the dual balance would refute the classification. |

## Reproduction

```text
python working/support_two_cycle_shared_pair_descent_gate.py
```

All 20 machine gates pass.
