# Minimal decorated-CST quantum-causal model with cosmological state

## Status

This is the smallest integrated model family supported by the project's
certified interfaces.  It contains causal growth, durable conserved
decoration, local quantum instruments, higher comparison maps, and an explicit
cosmological state.  One variant also has positive state-sensitive diagonal
backreaction and a non-gelling active frontier.

It is **not yet a continuum quantum-gravity model**.  A normalized,
gauge-invariant completed-boundary functional now compares two nonisomorphic
internal causets on the certified support tower.  The quantum comparison
package is not extended to all causets, inequivalent final boundary conditions
have no derived common comparison proposition, and no continuum metric or
Einstein limit is known.

The accurate description is:

> a decorated quantum-causal process toy model with finite completed-region
> quantum geometry, a cosmological state, and an optional semiclassical
> backreaction law.

## 1. Model signature

Write the family schematically as

```text
M[G; geometry law; comparison package; bridge data; Omega].
```

The entries have different logical status.

| datum | minimal choice | status |
|---|---|---|
| causal geometry law | CSG couplings `t_n`; optionally `t_n=s^n` | model input; `s` is not selected |
| decoration group | `G=F3^2` | conditionally minimal after odd orientation-sensitive symplectic assumptions |
| comparison package | rectangular instruments, Weyl interchanger, associator | derived on certified finite supports |
| winding class | `k=0` or reflection pair `k=+/-1` | coherent superselection/bridge choice; faithful winding chooses nonzero pair |
| cosmological state | `Omega` | positive state input subject to projective and positivity constraints |
| bounded-backreaction data | active width `K`, exclusive handles, survival scale `q0` | optional effective model inputs |

`F3^2`, the active-handle frontier, and faithful winding are not consequences
of bare CST.  They are visible assumptions, each with a tested role.

## 2. Finite state at a causal stem

At a finite unlabelled stem `C`, use

```text
Sigma_C=(C,a,q,h,A,S,H_C,R).
```

The registers are:

| register | meaning |
|---|---|
| `C` | finite causal stem; natural labels are presentations, not observables |
| `a` | immutable decorations on Hasse edges |
| `q=B_+a` | public unsigned incidence read |
| `h` | oriented relative-chain, cut-flux, and closed-cycle memory |
| `A` | active ownership/eligibility handles in the retirement variant |
| `S` | immutable retired/sink ledger |
| `H_C` | changing quantum boundary and payload space |
| `R` | durable orthogonal instrument/history records |

The public incidence register and cycle memory are different reads of the
edge-first archive.  They must not be identified:

```text
q in Im(B_+)             public reachable sector;
h in relative/closed H1  provenance and Wilson memory.
```

Changing one edge shifts both public endpoint registers with the same sign.
Opposite-sign neutral changes and isolated vertex shifts generally leave the
reachable state space.

## 3. Shared local laws

Every legal operation obeys the following contracts.

### Causal append

A microscopic birth appends one new maximal event with a past-closed
precursor.  Birth index and the order chosen between incomparable births are
not observables unless written into a durable record.

### Immutable edge ledger

Only new Hasse-edge records are appended.  Old edges, retired blocks, and
their cycle data are never deleted.  Retirement changes future eligibility,
not past existence.

Relative event records add by

```text
(E_i,z_i,k_i) boxplus (E_j,z_j,k_j)
  =(E_i disjoint-union E_j,z_i+z_j,k_i+k_j).
```

Completed exposed boundaries satisfy the appropriate zero-total cut relation;
disconnected interfaces retain reduced-`H0` data and triple overlaps obey
Čech descent.

### Register-aware locality

A local instrument acts only on its intrinsic causal/read closure, tensors the
identity on unread ancestry, and writes its outcome to an explicit retained
record.  Disjoint decorated transactions commute branch by branch.  Operations
sharing a physical handle or nonneutral cut read are causally related, not
spectators.

### Quantum comparison

Boundary spaces change with growth, so evolution is rectangular rather than a
fixed-space endomorphism.  On the certified support category:

```text
independent-birth square  -> Weyl interchanger;
overlapping triple        -> nontrivial conjugate associator;
fourfold overlap          -> exact pentagon.
```

This is the finite causal-growth 2-functor structure presently established.
Its extension to every causet is open.

## 4. Two geometry-law variants

The shared registers do not yet determine one unique geometry kernel.  Two
honest variants are available.

### Variant A: passive decorated CSG

Choose CSG couplings `t_n`.  For precursor size `varpi` with `m` maxima,

```text
lambda(varpi,m)
  = sum_(j=m)^varpi binomial(varpi-m,j-m) t_j.
```

The transitive-percolation ray `t_j=s^j` gives

```text
P(C -> C+x)=p^m(1-p)^(|C|-varpi),
p=s/(1+s).
```

The quantum/archive sector is transported locally, but the unread geometry
marginal remains this classical law.  This is the cleanest decorated-CST
quantum-history model, but it has no derived geometry backreaction.

### Variant B: bounded retirement dynamics

Maintain `K` exclusive active block handles.  Choose an unordered active pair
at constant rate.  Its common-future transaction has two outcomes:

```text
survive: combine the pair, return it active, append one singleton;
retire:  move the combined block to the immutable sink, append two singletons.
```

Both branches retain active width `K` and preserve exactly

```text
active mass + sink mass = initial mass + appended singleton mass.
```

All disjoint branch-resolved cylinders close.  A positive retirement floor
gives a strict Foster--Lyapunov drift and a non-gelling active frontier.

This is an alternative coarse effective dynamics.  No theorem identifies it
with a CSG coupling sequence, so it must not be described as a derived
modification of ordinary CSG.

## 5. Cosmological state

`Omega` is the positive boundary/evaluation state.  Its presently certified
restrictions are:

| sector | state datum |
|---|---|
| parallel-top incidence records | symmetry-invariant de Finetti mixing measure `Lambda` on `Prob(F3^2)` |
| one-cycle marginal | `p=(t,(1-t)/2,(1-t)/2)` |
| finite payload carrier | invariant orbit masses `mu` |
| alternative history presentations | positive record/coherence coordinate `tau` |
| orientation | weights on the reflection-conjugate doublet |

On the parallel-top family,

```text
P_N = integral mu_row^tensor N dLambda(mu_row).
```

Consequently `Lambda` stores persistent relational correlations as well as the
one-row marginal.  Projectivity and covariance classify this state space but
do not select a point.

The separately certified restrictions have not yet been assembled into one
all-causet projective `Omega`.  A tensor product supplies a valid finite-
register realization, but that additional factorization deletes allowed
cross-register correlations.

## 6. Exact law/state compatibility cone

Let

```text
r=x/q=(1-t)/(2t).
```

Bracket-independent fusion makes the survival factor a positive coboundary

```text
c(g,h)=a(g)a(h)/a(g+h).
```

With charge conjugation and neutral law scale `q0`, take

```text
a=(q0,r q0,r q0).
```

The distinct survival values are therefore

```text
(q0,r q0,r^2 q0).
```

Strictly positive survival and retirement require exactly

```text
0<t<1,
0<q0<min(1,r^-2).
```

For a fixed law scale this becomes

```text
t > sqrt(q0)/(2+sqrt(q0)).
```

This is the model's law/state compatibility cone.  Positivity narrows the
cosmological state family but does not choose one state.  Conversely, scaling
`q0` separately for each `Omega` admits every interior ratio, but makes the
survival timescale state-dependent.

### 6.1 The generic equality face is not critical

The equality `r^2 q0=1` removes the **minimum one-step** retirement bound, but
does not make retirement vanish.  On the exact representative face
`q0=1/4,t=1/5`, the survival values are `(1/4,1/2,1)`.  The sole
zero-retirement pair is `(1,2)`, and its forced survival update is

```text
(1,2) -> (0,b).
```

Thus the exceptional pair destroys itself rather than forming an absorbing
sector.  Exact unordered charge chains through `K=20` remain irreducible,
aperiodic, and positive-retirement under independent, perfectly equal, and
perfectly conjugate two-newborn laws sharing the same one-body marginal.  At
`K=12` the spectral gap is `0.184374` on the face versus `0.182842` at
`t=0.21`; there is no boundary-specific gap collapse.  The independent-input
one-step retirement is exactly `43/100`.

The generic equality face is therefore a **zero-retirement-channel face** or
**loss-of-uniform-ellipticity face**, not a derived critical surface.  Only its
closure endpoint `(q0,t)=(1,1/3)` makes every retirement probability vanish
and recovers the already-certified gelling process.  Endpoint scaling may be
studied, but gelation is not yet a spacetime continuum limit.  The exact
certificate is `support_law_state_cone_boundary_gate_result.md`.

## 7. Probabilities and records

A local instrument `{K_r}` gives

```text
Pr(r|Omega)=Tr(K_r Omega K_r^dagger).
```

The archive instrument is CPTP and retains arbitrary spectator correlations.
Fine histories with different durable records are orthogonal and have a
normalized classical probability measure.

On completed certified regions the durable state contains the positive segment

```text
K_tau=(1-tau)diag(pi)+tau|Omega_pi><Omega_pi|.
```

The later cross-context theorem fixes the comparison phase to zero, and the
resolved-newborn construction lifts it to a covariant raw coisometry.  For the
four marked sectors, the complete cap instrument

```text
E_yes=Q^*Q,
E_no=I-Q^*Q
```

gives strongly positive kernels whose unread sum is exactly the classical CSG
diagonal.  After coarse-graining the marked sectors to two nonisomorphic
three-birth shapes, the selected cross entry is `3 tau/16`.  Thus normalized
interference between distinct **internal** causal geometries ending at one
physical boundary is derived on this finite tower.  Retaining every fine
geometry record still removes it, and no comparison between inequivalent
final boundary conditions is implied.

## 8. Universal and state-dependent predictions

The stable classification is:

### Derived within the stated scope

- public records remain in the incidence image;
- disjoint decorated transactions refoliate exactly;
- archives and cycle memories are never deleted by retirement;
- regional fusion survival has the coboundary form;
- a positive retirement floor prevents active-front gelation;
- the finite Weyl/associator comparison package closes;
- the phase-zero raw comparison produces a normalized completed-boundary
  off-diagonal `3 tau/16` between nonisomorphic internal causets;
- the generic law/state equality face is nonabsorbing on all tested finite
  widths and newborn-correlation controls;
- parallel-top projective states have a de Finetti classification;
- no certified kinematic or transfer principle selects `x/q`.

### Determined only after `Omega` and compatible law inputs are supplied

- `p0`, `x/q`, and decorated retirement contrast;
- correlations between multiple cycles;
- history interference visibility `tau`;
- payload orbit frequencies `mu`;
- orientation-sector weights;
- long-run state-sensitive statistics of the bounded active frontier.

### Conditional benchmarks or bridge theories

- maximum record entropy/counting metric gives `p0=1/3` and `x/q=1`;
- faithful winding gives the unoriented `k=+/-1` theory;
- transitive percolation gives the displayed one-parameter CSG law;
- fresh branch independence gives the diamond convolution attractor.

### Not predicted

- one all-causet state jointly realizing all certified marginals;
- an all-causet natural completed-boundary comparison functor;
- a common physical proposition comparing inequivalent final boundary
  conditions;
- a unique CSG coupling or survival scale;
- continuum dimension, metric, Lorentzian manifoldlikeness, or Einstein
  dynamics.

The machine-readable dependency and falsifier ledger is generated by
`support_law_state_toy_model_synthesis_gate.py`.

## 9. Relation to the S&S obstruction

The construction escapes the fixed-space assumptions behind the S&S no-go
because:

- boundary Hilbert spaces grow with the causal boundary;
- legal maps are rectangular instruments/coisometries;
- conserved archives create nontrivial fibres and superselection data;
- alternative append orders are related by explicit higher comparison maps;
- evaluation depends on a boundary state rather than a fixed endomorphism
  trace.

This proves that decorated growth can consistently evade that obstruction.  It
does not prove that the resulting theory is quantum gravity.

## 10. Next decisive construction

The previous proposed gate has passed in its physically meaningful form:
nonisomorphic internal geometries interfere when they end at one completed
physical boundary, while every complementary record branch restores the
classical unread law.  Asking for interference between inequivalent terminal
universes without specifying a common future proposition is not a stronger
observable; it is an undefined comparison.

The remaining extension problem is therefore functorial rather than another
two-by-two interference test:

> Extend `Q_raw` and the completed-region instruments from the certified
> support tower to an all-causet family, with consistent restrictions,
> overlapping-region contextuality, durable state transport, and spectator
> locality.

The sharp overlapping caps are incompatible, while compatible unsharp joint
reads exist without a selected resolution.  The complete 216-state decorated
union carrier removes the carrier loophole: its incidence and associator
actions commute exactly with the cap folds, so decoration selects neither
measurement order nor unsharpness `eta`.

The first genuine cyclic overlap has now passed constructively.  Three caps
on the `720 x 216` carrier admit an `S3`-covariant branch-resolved global
instrument at effective strength `eta=0.565069...`; every smaller-region
instrument is a literal coarse-graining. But locally legal laws cannot be
chosen independently without limit. The exact canonical-law threshold is the
degree-eight algebraic number `eta_c=0.819630042192...`, strictly below the
pairwise maximum `eta=0.847604...` by `0.027974193801`. Thus pairwise
compatibility does not imply cyclic compatibility, and retaining a shared
scheduler/context record is sufficient but not uniquely selected.

The first higher-descent square is now also classified. On the eleven-event
carrier with four omit-one regions, the maximal `(A,B,C)` and `(A,B,D)` triple
POVMs agree on their literal shared `AB` effects but have no common four-cap
parent. A balanced PSD witness in the `AB=++` branch has objective
`-0.000323257`. Their standalone Lüders `AB` channels differ by `0.283537`.
A durable pair scheduler repairs global descent at effective
`eta=0.433771745`, but replaces the maximal triple laws with weaker coherent
restrictions.

The optimal symmetric repair is now tightly classified. Requiring one
`S4`-covariant parent to reproduce all six canonical pair laws, while
optimizing the complete six-dimensional higher-correlation commutant, gives

\[
 0.847015537132\leq\eta_4<0.847025537132.
\]

A strictly positive lower construction and a balanced PSD dual at the upper
point certify the bracket. On this seven-position carrier the finite sequence
is therefore `eta2=0.867543491135 > eta3=0.847041446561 > eta4`. The
three-to-four loss is only `1.59e-5` to `2.59e-5`; the scheduler's much lower
value was a construction cost, not the optimal contextuality cost.

The five-cap same-carrier control strengthens that conclusion. On one
eight-position carrier, with every lower context recomputed inside the same
five-ray geometry, the complete `S5` commutant gives

\[
 \eta_2=0.882923885360\ldots>
 \eta_3>\eta_4>\eta_5,
\]

with certified intervals

```text
eta3 in [0.867248360, 0.867248510)
eta4 in [0.867230020, 0.867230080)
eta5 in [0.867229720, 0.867229840).
```

The triple-to-quadruple loss is about `1.84e-5`, while the
quadruple-to-quintuple loss is only `1.8e-7` to `3.6e-7`. This is evidence for
rapid saturation at nonzero resolution, not a proof of a positive all-depth
limit.

The attempted all-`n` continuation then found the missing consistency
condition. At `n=10`, the complete Hamming-orbit parent family has positive
solutions at `eta=0.5` and `eta=0.9`, while a strictly PSD balanced dual
excludes `eta=0.8` with objective `-0.0162585`. Thus the pointwise canonical
pair laws are re-entrant: `eta` is not one monotone resolution coordinate.
Independent blurring of the `0.9` parent to single strength `0.8` differs from
the canonical `0.8` pair law by an exact two-ray-span term. The all-depth law
must therefore be chosen at high resolution first and its lower resolutions
defined by stochastic postprocessing; independent re-maximization at each
`eta` is not a coherent scale family.

That constructive replacement now passes on the complete ten-cap parent.
Independent binary postprocessing produces positive `eta=0.8` and `0.6`
parents, composes as an exact stochastic semigroup to `1.11e-16`, and commutes
with retained-context restriction to `3.33e-16`. Thus fixed-carrier
projectivity is solved. Between the native `n+1` and `n` carriers, the minimal
`S_n`-equivariant unital CP comparison maps retained rays with exact scale
`alpha_n^2=1-1/(n+3)^2`. An asymmetric bit channel repairs all singles, but
the pair square remains nonzero at every finite size tested. Its Frobenius
defect decreases monotonically through `n=220`, with tail fit `n^-1.942484`.
This is numerical evidence for inverse-square asymptotic descent, not an exact
finite functor or an analytic limit theorem.

The next gate upgraded both qualifications. The independent defect has the
exact invariant decomposition

\[
 \Delta C_n=d_+(n)P_+ + d_-(n)P_-,\qquad d_{\perp}(n)=0,
\]

with symbolic limits

\[
 n^2d_+(n)\to {e^2(2E-1)\over E},\qquad
 n^2d_-(n)\to -{3e^2\over E}.
\]

Thus inverse-square decay is an analytic theorem for the stated minimal
independent comparison. More importantly, it is repairable at the certified
`10 -> 9` transition. A strictly positive, permutation-covariant correlated
count kernel cancels the pair defect while preserving every single. Its full
conditional moment hierarchy through order nine makes every retained marginal
spectator-independent below `7.9e-15`; the corrected quantum parent remains
strictly positive. A control kernel with the same singles, pairs, positivity,
and covariance but without hierarchy constraints fails triple spectator
locality by `0.0305`, confirming that the projective condition is substantive.

The open issue has consequently narrowed again: prove a controlled asymptotic
native-carrier functor by choosing such correlated corrections compatibly at
every depth and proving the `10 -> 9 -> 8` composition square, then intertwine
it with enlargement of the full causet overlap complex. It is no longer open
whether one finite changing-carrier step can be positive, covariant, and
spectator-local.

The first composition square now passes. The inherited `9 -> 8` kernel has
strict count-cell floor `0.00305264`, Frechet slack `0.114418`, and spectator
residual below `2.45e-15`. The two-step `10 -> 9 -> 8` output agrees with its
direct composite to `2.05e-16`. More importantly, deleting the two discarded
caps in the opposite order gives the same complete eight-cap parent to
`4.51e-17`. The common output is strictly positive, covariant, and has
positive complete marginals on all 255 nonempty contexts. Thus the observer
law contained a genuine finite changing-carrier functor segment. At this
stage, a uniform recursive section for all `n` and a principle selecting its
sharpness schedule and higher conditional moments remained open.

The segment now extends once more to seven caps: the `8 -> 7` count-cell floor
is `0.00458657`, the seven-cap parent has minimum effect eigenvalue
`0.00202114`, and the direct three-step and alternate deletion paths agree
below `1.9e-16`.

But the all-depth schedule question has a sharp negative answer under the old
native-reference condition. If every target carrier is re-anchored to an
independently canonical native pair law, the elementary conditional bound
`z_pp<=1` forces

\[
 r_n\leq1-{k_{\rm crit}\over n}+o(n^{-1}),\qquad
 k_{\rm crit}={(1+s)(h+s)\over2h}>0.
\]

Hence the resolution product vanishes. This `1/n` loss is already pairwise;
the full moment LP reaches arbitrarily close to its ceiling.

The escape is to remove native re-anchoring, which is an extra cross-scale
stationarity condition rather than a consequence of descent. If every lower
law is its higher law's actual image, independent binary channels with

\[
 r_n=1-{2\over(n+3)^2}
\]

are positive, local, covariant, and composable for every single strength in
`[0,1]`. Their infinite resolution factor is `0.6930217034`. This solves the
classical descent layer conditionally.

The formerly missing positive parent tower now has a closed solution on the
symmetric equiangular carrier family. If `P_i^(n)` are its cap rays, then for
any fixed `0<lambda<=1`

\[
 F_i^{(n)}=\lambda {n+2\over n+3}P_i^{(n)},\qquad
 F_0^{(n)}=I-\sum_iF_i^{(n)}
\]

is a positive covariant POVM for every `n>=3`. Its null spectrum is exactly
`1-lambda` on the standard sector and `1-3lambda/(n+3)` on the trivial sector.
Under the native coisometry every retained outcome descends exactly, while a
deleted outcome merges into `F_0`; multi-deletion order is therefore
projective by construction.

Binary cap observables are classical context reads of this durable frame
record. Their resolution is

\[
 \eta_n={t_n\over2-t_n},\qquad
 t_n=\lambda {n+2\over n+3},\qquad
 \eta_\infty={\lambda\over2-\lambda}>0.
\]

At `lambda=1`, the infinite adjacent-resolution product is exactly `5/7`.
Thus an all-depth positive effect/record tower exists; the earlier zero-limit
theorem applies only to re-anchoring each scale to a separately canonical
binary pair law. The remaining O2 problem is narrower: construct compatible
CP state-update instruments and extend this special carrier tower to
arbitrary causets. The choice of the frame law and `lambda` remains bridge
data, not a prediction of bare CST.

The first CP-instrument lift gate then separates effect descent from dynamical
naturality. All retained rank-one cap operations possess a common all-deletion
measure/prepare lift on the `4 -> 3` square, but the square-root/Lüders choice
does not. At the maximal `lambda=1` boundary the null effect is also rank one,
so every possible branch operation is classified by a post-measurement state.
The complete 116-variable all-deletion system has full rank and irreducible
residual `0.0596252`, although one distinguished deletion closes below
`5.8e-15`. The obstruction is therefore specifically the simultaneous
deleted-cap/null merge, not CP existence or the retained branches.

For `lambda<1`, a three-parameter full Choi scan found no positive null channel
down to `lambda=0.001`, but this lacks a dual certificate and remains numerical
evidence. The derived conclusion is narrower and architecturally useful: the
maximal observer cannot be a strict same-carrier natural instrument. Its
dynamical lift must either retain deletion provenance in the archive/history
carrier and use higher interchangers, or abandon refoliation covariance by
selecting a preferred deletion.

The provenance-retaining construction takes the first option and closes it.
For a path `p:m->n`, the coherent frame dilation `W_m C_p^*` retains the
original high outcome and the entire high carrier in the quantum archive;
only its public record is coarse-grained. Every public block has Gram operator
exactly `F_k^(n)`, so polar/Stinespring uniqueness supplies an isometric
interchanger to the canonical target dilation. Both `5 -> 3` orders and all
six `6 -> 3` deletion orders obey the interchanger cocycle on the physical
Stinespring image below `3.8e-15`.

Thus CP existence and refoliation coherence are now derived for every finite
path on the equiangular archive tower. This is an existence theorem, not a
new selector: square-root dilation and complement unitaries are gauge choices,
and `lambda` remains free. O2 has narrowed to integrating this archive lift
with the complete decorated-causet growth 2-functor and extending it beyond
the symmetric carrier family.

The subsequent mixed-coherence gate prevents that last phrase from being
overread. The archive lift and the Weyl/associator package commute exactly on
their present tensor factors, but that is external-product coherence, not an
interaction. Full `S_n` naturality gives a two-dimensional carrier commutant;
requiring preservation of every individual frame effect reduces it to
scalars, and the cap-outcome centralizer is trivial. Therefore no nontrivial
Weyl action on the frame observer is already supplied by the current axioms.

An oriented three-cap frame does admit a `Z3` rotation, but a single oriented
sector fails reflection covariance. The named bridge has now been tested on
the reflection-conjugate orientation doublet:

```text
M(a)=diag(omega^a C^a,omega^-a C^-a).
```

It succeeds nontrivially. Reflection and cap-effect covariance close below
`1.0e-15`; the bridge/cap commutator has norm `0.734847`; and an
orientation-averaged effect still changes by `0.728115`. Both ordinary Weyl
hexagons close below `7.1e-16`.

But the bridge does not survive the existing type-III support associator.
Both mixed quasi-monoidal hexagons have the exact order-one residual
`sqrt(3)` over all `27^3` label triples. The two orientation sectors carry
alternating-tricharacter exponents `1` and `2`, so reflection doubling
conjugates rather than cancels the obstruction. This rules out the simplest
commuting cyclic braided integration, not all interacting completions.

The module-action gate supplies the append-like completion on the certified
support family. With `G=Z3^3`, choose the three-state orbit
`X=G/ker(g_F)`. Its stabilizer sees the type-III cocycle as pointwise trivial,
and the explicit module associator

```text
mu_j(q;g,h)=-q(g1 h2-g2 h1)+j beta(g,h) mod 3
```

closes all 118,098 orientation/module/history pentagons exactly. Action,
antiunitary reflection, module-reflection, and cap covariance pass below
`1.4e-15`; the cap commutator remains `0.734847`; and the previous oriented
bridge is recovered below `6.5e-16`. Setting the module associator to identity
restores the `sqrt(3)` defect, so this is a genuine interacting completion,
not the old external product.

The price is one orthogonal `Z3` module/provenance register retained in the
durable archive. The same-carrier commutant theorem says it cannot be hidden on
the frame carrier while preserving every cap effect. All thirteen rank-three
quotients are cohomologically admissible and five have pointwise-trivial
restriction, so the chosen full-charge quotient is simple and bridge-compatible
but not uniquely selected.

The null-complete instrument gate extends this structure through the actual
frame measurement. Public effects are `I_X tensor F_k`; the public read forgets
`X`, while the archive retains all three module labels even for outcome zero.
Across every retained triple and all 432 deletion paths from four through six
caps, isometry, effect, history-action, module-associator, public-record, and
deletion covariance pass below `5.6e-15`. A path deleting `r` caps leaves
exactly `3(1+r)` orthogonal hidden sectors inside public null.

Provenance is necessary, not optional bookkeeping. One arbitrary linear
four-cap action cannot descend to all four oriented triples, even after each
target independently chooses its orientation and cube-root phase and even
when the action may mix the joint module/carrier space. The optimal relative
residual is `0.594088526`. Thus the model is pseudonatural on retained context
blocks, not strict on a compressed carrier.

The overlapping-context gate resolves the symmetric all-`n` gluing problem,
but as higher descent rather than strict descent. In the complete `n=4,5,6`
context complexes, 84 of 154 triangle cells have nonidentity forced holonomy.
Every such holonomy nevertheless fixes the literal common public effects and
null branch below `8.9e-16`, while the triangle interchangers satisfy the
nonabelian Cech tetrahedron identity below `1.0e-15`. The universal chart maps
form the exact `S3` representation, and edge, triangle, and four-context cells
use at most four, five, and six cap labels. Those finite union bounds promote
the local coherence result to every finite symmetric cap tower; this is not an
extrapolation from three census sizes.

There is now a concrete intrinsic candidate on arbitrary finite causets. Let
the future boundary be the maximal antichain and take the intersection nerve
of its causal shadows. This uses only the partial order, is relabeling
covariant, and makes the universal module pseudofunctor restrict exactly to
every extracted triple-context subcomplex. The maximum tested residual is
`1.515e-15`.

The filling controls state the price precisely. Two nonisomorphic six-event
fillings with the same bare four-cap boundary have four versus two triple
contexts, so bare-boundary filling independence is false. A different pair of
nonisomorphic six-event fillings has the same complete shadow nerve and
identical module descent fingerprints. Thus

```text
P -> Q_shadow(P) -> module pseudofunctor
```

is exact, but choosing `Q_shadow` as the physical boundary quotient is a
conditional bridge rather than a CST theorem.

The decorated fixed-nerve gate shows that this plain quotient is still too
coarse. Two nonisomorphic seven-event fillings have the same complete
`Q_shadow`, ten Hasse edges, boundary-incidence fiber size `729`, and
`H1(F3)=F3^4`. A boundary-invisible automorphism acts trivially on the nerve
but reduces the fixed cycle dimension from four to one in the second filling.
The complete `128 x 16` natural intertwiner system has nullity one, maximum
rank one, and zero invertible comparisons. Hence the plain nerve cannot be
both filling-independent and faithful to the immutable cycle archive.

The minimal replacement is a stacky boundary object retaining the isotropy
groupoid and its incidence/cycle representation:

```text
Q_stack(P) = (Q_shadow(P), boundary-invisible isotropy action).
```

On the matched pair this stack is now explicit. The two transformation
groupoids have invariant Hilbert dimensions `81` and `42` and crossed-product
center dimensions `81` and `45`, so they are not Morita equivalent. Yet the
all-lifts equations select a unique projective rank-one common quotient
`F3^4 -> F3`. Its 27-label fibers lift coisometrically to one common qutrit,
with exact translation and boundary covariance.

What remains is precisely a state: every comparison

```text
[sqrt(w) Q_433, exp(-i phi) sqrt(1-w) Q_442],  0<=w<=1,
```

is positive, complete, and covariant. For two fillings `phi` is branch gauge;
the positive weight `w` is not selected. O2 is now global extension of this
stacky functor and selection of its evaluation/context state. The result is a
coherent Cech-2/pseudofunctor structure, not a strict sheaf on one compressed
carrier.

The first three-filling extension passes a weaker and more informative global
descent condition. A third pairwise-nonisomorphic seven-event filling keeps
the same complete shadow nerve, ten edges, and four-dimensional cycle space.
The two unique rank-one legs through the `4-4-2` filling select the same
projective coordinate. The direct `4-3-3` leg has intertwiner nullity four and
maximum rank two, but nine projective maps induce the selected quotient. Thus
the common qutrit glues even though pairwise comparison maps are not all
unique.

On this triangle the gauge-invariant phase is
`Theta=theta_AB+theta_BC+theta_CA`. Pairwise positive comparisons permit any
`Theta`, but one global filling-evaluation state forces `Theta=0`; the
`2pi/3` control has obstruction residual `sqrt(3)`. Nonzero filling holonomy
would therefore be additional Cech-2/evaluation data. The laws currently
derive flat descent, while the positive filling weights remain cosmological
state data and extension to an arbitrary filling groupoid remains open.

The fixed-support object census is in fact complete. An analytical
degree/coverage argument and independent enumeration find 16 raw support
multisets and exactly three relabeling classes of sizes `4,6,6`, precisely the
three triangle fillings. All six ordered pairs admit quotient-compatible
maps; all 74 compatible two-step paths and 108 loops agree on the common
qutrit.

Most lift choices are incoherent. Only `9/40` and `27/40` natural maps on the
two directed `4-3-3` legs preserve the anchored quotient, and only `56/74`
arbitrary path composites equal a direct normalized lift. But after the four
unique directed edges are fixed, exactly one of the `9*27=243` global direct-
lift sections closes all six distinct-object triangles. Cross-context
coherence therefore uniquely selects the comparison law at this finite
support. Larger support classes, noninvertible endomorphism completion, and
the unselected two-simplex of evaluation weights remain open.

The split-idempotent completion is obstructed over the bare conservation
field. The selected maps factor algebraically as `L_ij=s_j q_i`, but an
equivariant `F3` section exists only for the fillings with automorphism orders
four and eight. The duplicate filling has group order twelve, divisible by
characteristic three, and exhaustive search of all 81 section vectors finds
zero equivariant splittings. Hence there is no natural common retract in the
bare modular archive category.

On the complex 81-label Hilbert carriers, the existing orthonormal counting
structure supplies `Q_i^dagger`. The resulting rank-three projectors and
cross-filling partial isometries satisfy every triangle, relative-inverse,
Karoubi-sandwich, and automorphism covariance identity below `1.4e-17`. The
common physical qutrit retract is therefore a Hilbert-linearized result. The
counting metric, its stability on larger fillings, and the evaluation-weight
two-simplex remain explicit bridge/state data.

The field-characteristic scan gives a nontrivial decoration selector on this
support. Reconstructing every representation over `F2,F3,F5,F7` shows that
`F2` destroys unique rank-one anchoring; `F5/F7` preserve one coherent
shared-boundary section but its duplicate-filling coordinate is not a
full-isotropy character; only `F3` creates the global one-dimensional quotient.
Characteristic three also makes that quotient nonsplit, after which complex
Hilbert linearization restores the natural retract. Thus the same resonance
both selects `Z3` and makes the Hilbert bridge necessary in the finite model.
Larger supports, composite rings, and derivation of the complex metric remain
open.

The isotropy-matched scan shows that the qutrit is not isolated, and the exact
augmentation-module reduction now determines the family law. For generalized
supports with `m+1` caps, overlap selects comparison rank `m-2`. In odd
characteristic away from `p|(m-1)`, the kernel descends under full `S_m`
exactly when `p|m`; the quotient is then nonsplit. Thus the original
`m=3,F3` qutrit and `m=5,F5` 125-state retract are joined by the decisive
even/composite control `m=6,F3`, whose quotient dimension is four and whose
complex retract dimension is `3^4=81`. The selector is modular divisibility,
not literal `p=m` or odd support size.

This is an exact representation theorem for the declared support family, not
a derivation of that family from bare CST. Characteristic two, the singular
`p|(m-1)` locus, other support types, and derivation of the complex counting
metric remain open.

The quotient family is not autonomous under append. Canonical raw-archive
zero-extension is strictly associative, but the constant line discarded in
`W3=A3/<1>` becomes a nonzero relative class in `W6`; therefore no
deterministic `W3 -> W6` map commutes with archive growth. Uniform completion
over new labels repairs representative independence but not composition:
sequential `3 -> 6 -> 9` and direct `3 -> 9` have overlap squared exactly
`1/3`, differing by one `F3` bridge/provenance register. Accordingly `W_m` is
a contextual completed-interface read, not sufficient Markov state. The
durable archive must remain the compositional source of truth.

Within this comparison channel the minimal future-sufficient state is
`E_m=A_m`, the symmetric-sum quotient of the larger duplicate archive. Every
delayed `W_M` read after zero-extension is injective on `E_m`, so no smaller
compression can suffice: `|E_m|=3|W_m|`, exactly one additional provenance
trit. Its append maps and counting-Hilbert isometries compose strictly. The
trit is nonsplit—causal isotropy acts on `(public,provenance)` by an exact
skew-product cocycle with nonzero stabilizer holonomy—so it cannot be removed
as an independent spectator. This is minimality for the declared comparison
family, not permission to discard the full edge archive.

The comparison state has a branch-complete one-event realization on the
`m=3 -> 4 -> 5 -> 6` chain. Every step is a legal maximal birth adding three
Hasse edges and one `E_m` trit. At the resonant first step an independent
newborn tensor factor is impossible—the required `S3` fixed-point character
is `(3,3,1)`—so the tower is pseudonatural. Anchor charts give bijective
Hilbert steps with skew isotropy, and chart interchangers obey a strict
cocycle. All six spacelike birth orders give the same `E6` state for all 243
branch inputs; reverse deletion and spectators are exact. `E4/E5` therefore
carry provenance between public `W3/W6` interfaces. The coherent chart policy
and growth amplitudes remain unselected bridge data.

The newborn-amplitude classification makes that freedom precise. Exact
old-state recovery and strict standard `S3` covariance for a preparation from
`E3` alone allow only the zero provenance branch. Nontrivial birth must use a
joint state on the skew-product input already carried by the pseudonatural
tower. If fresh product branch preparation is separately assumed, all six
birth orders force the stage amplitudes onto one common projective ray
`[alpha] in CP2`, but do not select the ray. Freshness is not a consequence of
register-aware Bell locality: births with a common precursor may carry any
symmetric correlated amplitude in `Sym^3(C^3)`, dimension ten, while leaving
disjoint spectators untouched. Charge conjugation reduces probabilities only
to `(r,(1-r)/2,(1-r)/2)`; Haar `r=1/3` is still a conditional entropy/counting
choice. The remaining amplitude is therefore cosmological state data, not a
derived decoration-growth coupling.

There is nevertheless a canonical-looking bridge between the old state arm
and this amplitude freedom. The conserved holonomy row `X=F3^2` and
`E3=A3` are not equivariantly identical label modules: no linear label
bijection exists. Instead they possess an essentially unique invariant
perfect pairing. Its 18 matrix presentations reduce modulo constant-functional
gauge to two nonzero scalar choices, exchanged by charge conjugation, and its
counting-Hilbert Fourier transform is unitary and equivariant.

Consequently, if the cosmological state is diagonal in the conserved-holonomy
basis and this Fourier evaluation extends to the `E4` dual, provenance and
newborn Born probabilities are forced to Haar. The state parameter does not
disappear: different holonomy laws become different provenance coherences and
purities. A delta dual state and the uniform dual state have the same uniform
provenance diagonal but purities `1` and `1/9`; the same one-cycle marginal
also permits iid and common-latent extensions differing by `5/8` in a
two-cycle equality read. Thus one global `Omega` can contain both data, but
its coherent all-causet Fourier extension and relative phases remain open.

The dual bridge extends naturally across every certified one-event step. For
`E_m=A_m`, character evaluation forces
`E_m^*=F3^m/<(1,...,1)>`; the dual of an anchor append is not chosen but is
the pullback `([y_old],y_new-y_anchor)`. Through `m=6`, every anchor has exact
pairing factorization, unitary Fourier naturality, contragredient skew
symmetry, and cocycle-coherent chart interchangers. All six birth orders give
the same `E3^* x (F3^*)^3` endpoint, with exact pairing factorization on all
`243 x 243` endpoint labels.

This supplies a finite state-restriction theorem. For an arbitrary correlated
dual-diagonal distribution, dual marginalization is exactly the primal
partial trace. Every newborn provenance measurement is Haar, while its
reduced density matrix stores the dual marginal as coherence and eigenvalues.
Three orthogonal pure Fourier rays and the maximally mixed qutrit therefore
share the same Born probabilities. Haar is selected only at the probability
level and only conditional on dual diagonality plus counting-Hilbert
evaluation; a global coherent `Omega` is still open.

Durable memory does not remove that final condition. Conservation and
immutable identity transport preserve character coherences, while a coherent
orthogonal record copy `|g> -> |g>|g>` preserves global purity and can be
uncomputed. Diagonality appears only after tracing, publishing, or phase
twirling the record. Moreover, the clock and shift generate full `M3` with
scalar center, so imposing a record-sector superselection would remove the
very Fourier comparison read used above and is an additional algebra choice.

Accordingly, identical holonomy record probabilities can yield delta or Haar
provenance probabilities before a read. The exact operational prediction is
narrower and cleaner: actually read/dephase the holonomy record and then make
the conjugate provenance read; its outcomes are Haar. The unmeasured universe
still requires a coherent cosmological state rather than an automatically
diagonal one.

The completed-region cap does not automatically supply that read. The earlier
boundary functional was proved pointwise in `h` and assembled with a classical
record prior, leaving coherent `h,h'` blocks unspecified. For all 60 certified
cap effects, all nine `F3^2` records, and all 48 `GL(2,3)` charts, the same
pointwise blocks admit both a positive coherent Gram completion and a positive
dephased direct-sum completion. They have the same cap POVM. Equivalently, the
cap Lüders instrument acts as `sqrt(E_a) tensor I_h` and leaves archive
coherence intact; appending the projectors `|h><h|` is a separate publication
instrument. That publication map gives exact dephasing and exact Haar Fourier
statistics. Thus the remaining input is not dual diagonality of the universe,
but the intrinsic rule saying when a completed boundary makes a durable record
public.

The pre-existing internal-observer public record `H in F3^2` is the minimal
candidate for that publication. Its actual `S3` module is equivalent to the
regional holonomy module: among all 81 linear maps there are only the zero map
and two invertible intertwiners `B,-B`, with
`B=[[1,1],[0,1]]`. They preserve addition and transport the Fourier pairing
exactly, so nonzero identification is unique up to charge conjugation.

But this does not yet identify the physical variables. A locked uniform law
`h=B H` and an independent uniform law are both `S3` invariant, stable under
additive block composition, and have identical uniform marginals. Their mutual
informations are `log2(9)` and zero. This leaves a discrete identification
question, but the dynamical gate rules out its strict eventwise realization.
On every tree prefix of the five-event theta, `h=0`, whereas the existing
public Weyl leaf has all nine outcomes in support and nonzero-increment
probability `0.7123258661`; an invertible `h=B H` lock would force `H=0`.

A different minimal construction does pass. At the intrinsic top birth where
the theta's two cycles first close, the controlled copy
`|h>|0> -> |h>|H=h>` is isometric, exactly refoliation covariant, compatible
with disjoint readers, and neutral to a connected boundary-neutral spectator.
Tracing an actual reader dephases the published holonomy and gives exact Haar
conjugate statistics. This is a new delayed closure-copy law, not the old
full-support Weyl leaf instrument.

The first overlap fixes the record geometry. In `K(2,4)`, two local theta
records `(a,b)` and `(b,c)` glue into the 27-value fiber product `(a,b,c)`;
one fixed nine-value `H` represents only 3 of those 27 sectors. A global
publication law must therefore maintain a growing, closure-indexed public
holonomy ledger.

The general graph theorem now classifies that ledger. If a birth adds `d`
Hasse edges meeting `s` parent components, its rank jump is `r=d-s`.
Restriction `H^1(child)->H^1(parent)` is surjective with `3^r`-element
fibers, so exactly `r` trits of new capacity are needed. Those trits form an
affine torsor, not a canonically named tensor factor; the refoliation-safe
record is the full abstract `H^1` class with its restriction maps.

Ordinary local `H^1` is not a cosheaf on arbitrary covers. Disconnected
overlaps contribute a Mayer--Vietoris seam space of dimension
`c(U intersection V)-c(U)-c(V)+c(G)`. The `K(2,4)` overlap has zero seam, so
its 27-value fiber product remains exact; a four-cycle split into two paths
has one missing seam trit. Globalization therefore uses full `H^1` or an
equivalent derived Cech/chain ledger containing the seam data. This form and
minimum capacity are derived; the closure-copy publication dynamics remain
conditional.

Conditional on a sharp faithful public record existing, its mechanism is now
classified. Nondemolition gives `V|h>=|h>|phi_h>` and perfect pointer
distinguishability forces the pointer states to be orthogonal. Tracing the
pointer therefore uniquely gives `H^1`-basis dephasing. At minimum memory the
pure dilation is controlled copy up to pointer coordinates and sector phases;
strict affine record covariance removes nonconstant phases. Given the old
public record, a rank-`r` extension needs exactly `r` fresh pointer trits.

This does not select the trigger. Probability-level Bell locality permits an
outcome-dependent spectator unitary with the same local effects, so local
implementation uniqueness requires channel-level spectator locality. The
identity/no-record channel is natural, nondemolition, and channel-local while
preserving all coherence. Hence the sharp-publication channel is forced **if a
public fact exists**, but current CST dynamics still do not force that fact to
exist.

The first direct trigger test now checks the existing dynamics rather than
another axiom. On the six-event common future with genuine Wilson memory, all
four positive bare-CSG families and the existing public-Weyl leaf produce new
fragment states independent of `h`. One or two disjoint future fragments have
zero trace distance and zero Holevo information about the nine holonomies,
and the source retains off-diagonal `1/9` exactly.

Descendants whose causal past contains the original cycle can query `h`, but
their alleged fragments overlap on that same source and are not redundant
copies. The free Wilson cap response produces `0.0531631` nats in one binary
record and can asymptotically distinguish only zero from nonzero, with ceiling
`0.3488321 < ln 9`; its coupling is not selected and repeated iid caps are not
a certified nested dynamics. Existing append dynamics therefore realize the
coherent/no-publication regime. The sharp closure-copy trigger remains an
additional law or cosmological state/boundary condition.

The finite negative is now promoted to an all-depth theorem. The complete
bare append/archive map acts as `I_h tensor Phi`, and this class is closed
under finite composition, adaptive public histories, mixtures, and disjoint
refoliations. From a cut with no `h` record outside the source, every newly
created disjoint fragment therefore has zero information about `h`, and the
reduced `h` state cannot dephase. Prior correlations may be transported and a
region may share the original source, but neither is new record genesis.

The condition is deliberately stronger than equality of visible CSG
probabilities. A controlled hidden qutrit phase leaves one coarse geometry
outcome certain for every `h` while depositing `ln 3` nats in its environment
and fully dephasing the source. Hence full channel factorization, including
hidden archives and phases, is load-bearing. The current bare CSG/public-leaf
construction satisfies it, so no deeper scan of the unchanged dynamics can
find publication. The remaining alternatives are an explicitly `h`-dependent
law, an `h`-correlated cosmological boundary state, or shared source access;
only the first is dynamical creation of a new public fact.

## Machine certificates

- `support_law_state_toy_model_synthesis_gate.py`
- `support_law_state_toy_model_synthesis_gate.json`
- `support_law_state_toy_model_synthesis_gate_result.md`
- `support_parallel_top_projective_limit_state_gate.py`
- `support_canonical_reflection_transfer_selection_gate.py`
- `support_boundary_Q_cross_context_gate.py`
- `support_raw_boundary_Q_lift_gate.py`
- `support_endpoint_crossing_decoherence_gate.py`
- `support_law_state_cone_boundary_gate.py`
- `support_decorated_union_carrier_observer_fork_gate.py`
- `support_three_cap_contextual_net_gate.py`
- `support_three_cap_exact_threshold_gate.py`
- `support_two_cycle_shared_pair_descent_gate.py`
- `support_s4_four_cap_optimal_resolution_gate.py`
- `support_s5_same_carrier_resolution_profile_gate.py`
- `support_canonical_pair_reentrant_compatibility_gate.py`
- `support_postprocessed_projective_descent_gate.py`
- `support_correlated_native_carrier_repair_gate.py`
- `support_successive_native_carrier_composition_gate.py`
- `support_recursive_resolution_obstruction_gate.py`
- `support_frame_povm_projective_tower_gate.py`
- `support_frame_povm_cp_instrument_lift_gate.py`
- `support_frame_povm_null_channel_cp_feasibility_gate.py`
- `support_frame_povm_provenance_archive_lift_gate.py`
- `support_frame_weyl_mixed_coherence_gate.py`
- `support_oriented_doublet_frame_weyl_bridge_gate.py`
- `support_oriented_doublet_module_action_gate.py`
- `support_module_frame_instrument_null_deletion_gate.py`
- `support_module_overlap_context_gluing_gate.py`
- `support_intrinsic_causal_shadow_context_gate.py`
- `support_fixed_shadow_decorated_filling_comparison_gate.py`
- `support_stacky_shadow_invariant_sector_gate.py`
- `support_three_filling_stack_triangle_gate.py`
- `support_fixed_shadow_filling_groupoid_census_gate.py`
- `support_common_qutrit_karoubi_retract_gate.py`
- `support_decoration_characteristic_isotropy_resonance_gate.py`
- `support_isotropy_matched_characteristic_family_gate.py`
- `support_isotropy_divisibility_representation_theorem_gate.py`
- `support_modular_quotient_append_composition_gate.py`
- `support_minimal_provenance_augmented_growth_state_gate.py`
- `support_one_event_provenance_growth_tower_gate.py`
- `support_one_event_branch_amplitude_classification_gate.py`
- `support_holonomy_provenance_fourier_omega_bridge_gate.py`
- `support_one_event_fourier_dual_tower_gate.py`
- `support_dual_diagonality_record_superselection_gate.py`
- `support_completed_cap_holonomy_read_gate.py`
- `support_internal_public_holonomy_identification_gate.py`
- `support_theta_closure_public_holonomy_lock_gate.py`
- `support_general_public_holonomy_ledger_theorem_gate.py`
- `general_public_holonomy_ledger_theorem.md`
- `support_public_holonomy_publication_uniqueness_gate.py`
- `public_holonomy_publication_uniqueness_theorem.md`
- `support_existing_growth_holonomy_redundant_record_trigger_gate.py`
- `support_h_blind_append_no_publication_theorem_gate.py`
- `h_blind_append_no_publication_theorem.md`
