# Intrinsic physical-algebra leakage result

## Candidate algebras

The exact `S3` stabilizer of the `Z3 x Z3` clock character acts on every
reachable decorated CST stage. No operator was fitted to transfer data. Four
intrinsic linear `*`-algebras were tested:

```text
geometry center     scalar projector for every causet geometry
global S3           global image of C[S3]
universal 7         global C[S3] plus the edgeless-vacuum projector
geometry x S3       a separate C[S3] image in every geometry block
```

The universal-seven candidate is especially constrained. The `S3` group
algebra has Wedderburn form `C + C + M2`; the unique edgeless/vacuum projector
adds one central scalar, giving a fixed `C^3 + M2` dimension seven. This
independently matches the successful fusion tube algebra's dimension and
incorporates the neutral/vacuum distinction found throughout the CST fits.

## Complete-basis test

For every Hilbert--Schmidt orthonormal matrix unit in the child algebra, the
exact pullback was projected onto the parent algebra. The reported leakage is

```text
||(1-P_phys) T^dag A_phys T|| / ||T^dag A_phys T||.
```

There were no fit parameters.

| algebra | `3 -> 2` leakage | sealed `4 -> 3` leakage | held-out maximum basis leakage | held-out identity leakage |
|---|---:|---:|---:|---:|
| geometry center | `0.4052` | `0.8300` | `0.8926` | `0.7385` |
| global `S3` | `0.2272` | `0.7843` | `0.7922` | `0.7853` |
| universal seven | `0.1753` | `0.7782` | `0.7869` | `0.7827` |
| geometry x `S3` | `0.3468` | `0.8387` | `0.9073` | `0.7276` |

The universal-seven algebra is the best intrinsic candidate on the training
pullback, so the dimension match is not empty. But it fails decisively out of
sample. Even the identity image lies mostly outside it.

This is not caused by broken symmetry. Exact growth intertwines the `S3`
actions to residuals `0`, `0`, and `2.78e-17`. Standard-isotypic ranks are
`4`, `104`, and `3122` at stages 2--4, and the standard projectors are idempotent
to `1.11e-16`. The protected representation is abundant; it is not dynamically
isolated.

## Left-versus-right algebra clarification

The tested `C[S3]` image is the left symmetry algebra. In a decomposition

```text
H = direct sum_lambda V_lambda tensor M_lambda,
```

it acts on `V_lambda`. A noiseless subsystem protected against left action
lives in the commuting multiplicity algebra `End(M_lambda)`. This is exactly
the successful fusion mechanism: causal/framed holonomy acts on the left tube
index while quantum information survives on the canonical right tube index.

The abelian CST decoration has growing standard multiplicities, but neither
incidence conservation nor `S3` symmetry chooses a canonical two-dimensional
right factor inside them. Selecting one from the pullback would be a fitted
subspace, not a physical algebra derived from the model. Therefore this test
does not prove that no conceivable quotient exists; it proves that the present
CST decoration does not intrinsically provide the required noiseless right
algebra.

## Regrouped model

The motivated enlargement is now explicit: decorate CST growth events by the
actual fusion/tube label rather than trying to extract a tube algebra from an
abelian charge register. The minimal combined event has

```text
causet attachment / Hasse support
Z3 x Z3 incidence charge and clock
Fibonacci fusion channel / tube left-right indices.
```

Disjoint CST events must commute. Overlapping events recouple by the already
verified Fibonacci `F` data. After a causal diamond, the known universal tube
conditional expectation removes geometry and the left tube index while
retaining `C^3 + M2` on the right. The first test should be finite and exact:

1. enumerate the two-event CST diamonds;
2. attach the smallest Fibonacci tube patch to each overlapping event;
3. compare the two growth orders before and after the tube expectation;
4. require exact path independence after expectation, causal-cone locality, and
   full right-`M2` retention;
5. keep the `Z3 x Z3` clock action factorized and verify its conjugate branches.

This would be the first model in the project where causal order, conserved
clock, nonabelian recoupling and a protected quantum observable algebra are all
present in the same growth event. It is an enlargement, but every added piece
has been independently selected by a failure or positive theorem rather than by
fit freedom.

## Reproduction

```powershell
python working/physical_algebra_leakage.py
```
