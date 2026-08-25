# Register-aware local Hesse read cores

## Verdict

The bounded local-support architecture passes its minimal gate, after one important correction:

\[
\boxed{\text{neutral external spectators tensor out}}
\]

but

\[
\boxed{\text{nonneutral external cycle flow is cut-boundary data, not a spectator}.}
\]

With the effect transported over that cut-flux register, the construction has:

- exact (S_3) covariance of marked read-core effects;
- exact neutral-spectator factorization;
- exact register-aware spectator ratios;
- positive normalized CP completions; and
- the local Hesse Bargmann phase (pi/3).

The remaining freedom is dynamical rather than kinematical: locality, covariance and positivity do not select the relative rate of different precursor/read-core shapes.

## A single-event local rule

For a marked transition precursor (I), define (m_{\rm local}(I)) as the number of theta-top branches contained in that precursor whose common ancestors are also contained in it.

This uses one transition's own precursor. It does not depend on:

- which competing transition is used in a Bell ratio;
- the ambient growth stage; or
- identical top branches lying outside the precursor.

On the three-top causet, the exact counts are

```text
no top in precursor       0
any marked singleton      1
any marked pair           2
all three tops             3
```

For (m_{\rm local}\geq1), the proposed visibility is

\[
\eta=\frac1{\sqrt{m_{\rm local}}}.
\]

There is no Hesse comparison sector when the read core contains no theta top.

## Marked effects are covariant, not invariant

A growth effect attached to the precursor containing top (4) is a different marked event from the corresponding effects containing tops (5) or (6). Causal permutations need not leave each matrix fixed; they must permute the marked family.

For singleton cores, the three effects satisfy

```text
S3 covariance residual            0
external neutral tensor residual  0
rank of each effect               243 / 729
```

Their orbit sum has maximum eigenvalue (3). Scaling each by (1/3) and adding the positive complement gives an exact covariant POVM.

This corrects the global-boundary test, where an unmarked physical effect really did have to be invariant. The two contexts should not be conflated:

- **unmarked boundary observable:** invariant under its stabilizer;
- **marked growth event:** transported to the correspondingly marked event.

## Why the naive pair tensor fails

For a pair core containing tops (4,5), the first attempt was

\[
F_{45}^{\rm local}\otimes I_6.
\]

It fails invariance under the internal swap (4\leftrightarrow5):

```text
naive tensor internal-swap defect    0.117851
```

The reason is structural. The full cycle coordinates are ((g,h,k)), where (k) compares the marked pair with external top (6). The internal swap acts as

\[
(g,h,k)\longmapsto(g,g-h-k,k).
\]

It shears the external coordinate into the pair coordinate. Therefore the global cycle space does not canonically factor into “pair cycles tensor spectator cycles.”

This would be a fatal Bell violation if every (k) represented an unread spectator. It does not.

## Register-aware correction

A globally neutral (k\neq0) cycle uses edges incident on both the marked pair and external top. After restricting to the marked precursor, the external edges are cut and (k) becomes boundary flux on the shared middle vertices. It is therefore a read register of the restricted problem.

For each fixed cut flux (k\in\mathbb Z_3^2), transport the local pair effect by the affine chart change

\[
h\longmapsto h+k.
\]

The flux-dependent swap

\[
T_k(g,h)=(g,g-h-k)
\]

is conjugate to the neutral swap (T_0) by this translation. The blockwise transported effect consequently has

```text
chart-transport residual             0
block-spectrum residual              4.44e-16
internal pair-swap residual          0
S3 marked-pair covariance residual   0
```

On the genuinely unread neutral sector (k=0), its pullback is exactly the previously certified two-top effect:

```text
neutral external-spectator residual  0
parent Hesse pullback residual        5.55e-17
```

This is the correct register-aware statement. Arbitrary decorated external tops do not tensor out; only external data absent from the cut-boundary read does.

## CP instruments and local phase

The three marked pair-core effects form an (S_3) orbit. Their sum has maximum eigenvalue

```text
2.535183758488
```

so the common scale

```text
0.394448724536
```

plus a positive complement gives an exact covariant POVM. The complement's minimum eigenvalue is positive to numerical precision.

The local pair core retains

\[
\eta=\frac1{\sqrt2},
\qquad
\arg\mathcal B=\frac\pi3.
\]

Public incidence sectors remain block diagonal with commutator zero.

## Bell-spectator control

For a genuinely external neutral spectator, both a local effect and its local complement extend by the same identity. Across twelve random spectator states, the maximum ratio defect is

```text
1.67e-16.
```

Thus the order-one ratio failure of the global (m)-dependent CP flow is absent. The repair is not a normalization trick: the external neutral register never enters the local effect.

Nonzero cut flux may change the transported matrix, but it is explicitly part of the transition's boundary read and is therefore outside the register-aware spectator equivalence class.

## The remaining dynamics freedom

The singleton-core and pair-core orbit instruments are each positive, normalized and covariant. For every

\[
0\leq\lambda\leq1,
\]

their convex mixture

\[
\lambda\,\mathcal I_{\rm singleton}
+(1-\lambda)\,\mathcal I_{\rm pair}
\]

is again a valid covariant CP instrument. All eleven tested mixture values pass.

Therefore

\[
\boxed{\text{locality and positivity do not select relative core-shape rates}.}
\]

This resembles the familiar freedom of classical sequential-growth couplings: Bell causality constrains factorization and ratios across spectators, but it does not by itself choose the abundance of every precursor shape.

The Hesse construction supplies the quantum operator attached to a read core. It does not supply the complete probability law governing how often each kind of read core is born.

## Premortem ledger

| check | status | note |
|---|---|---|
| analytical test first | CLEAN | Singleton and pair orbits on the exact three-top causet decide the gate. |
| observable well-defined | CLEAN | Every effect is indexed by one precursor/read core. |
| smuggled assumption | **CAUGHT** | Arbitrary decorated external cycles were incorrectly treated as tensor spectators; their restricted cut flux is readable. |
| algorithm artifact | CLEAN | (S_3) transports marked effects; natural birth labels do not enter. |
| effect size | CLEAN | The pair core retains (eta=1/\sqrt2) and phase (pi/3). |
| simplest alternative | CLEAN | Neutral spectators tensor out; nonneutral cases are explicitly registered rather than discarded. |
| falsifiability | CLEAN | Failure of arbitrary-causet overlap sewing or a neutral-spectator ratio would reject the architecture. |

## Decision

The gate establishes a coherent local architecture on the tested theta cores:

\[
\boxed{\text{marked precursor core}
\;\to\;
\text{register-aware charted Hesse instrument}.}
\]

It does not establish:

- a canonical Hesse core on every causal set;
- sewing between arbitrary overlapping core shapes;
- a unique relative weight for different core types; or
- continuum gravitational dynamics.

Those limitations define the regroup rather than another immediate parameter scan.

## Reproduction

```powershell
python working/hesse_local_read_core_gate.py
```

The complete certificate is `working/hesse_local_read_core_gate.json`.
