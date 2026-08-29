# Minimal decorated-CST quantum-causal model with cosmological state

## Status

This is the smallest integrated model family supported by the project's
certified interfaces.  It contains causal growth, durable conserved
decoration, local quantum instruments, higher comparison maps, and an explicit
cosmological state.  One variant also has positive state-sensitive diagonal
backreaction and a non-gelling active frontier.

It is **not yet a quantum-gravity model**.  A normalized, gauge-invariant
decoherence functional with interference between distinct final unlabeled
geometries has not been constructed, the quantum comparison package is not
extended to all causets, and no continuum metric or Einstein limit is known.

The accurate description is:

> a decorated quantum-causal process toy model with a cosmological state and
> an optional semiclassical backreaction law.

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

## 7. Probabilities and records

A local instrument `{K_r}` gives

```text
Pr(r|Omega)=Tr(K_r Omega K_r^dagger).
```

The archive instrument is CPTP and retains arbitrary spectator correlations.
Fine histories with different durable records are orthogonal and have a
normalized classical probability measure.

On completed certified regions, deliberately erasing which-history records
permits the positive segment

```text
K_tau=(1-tau)diag(pi)+tau|Omega_pi><Omega_pi|.
```

This produces controlled history interference.  It does not yet give a
canonical normalized quantum measure between distinct final geometries:
retaining records removes that interference, while coherent erasure at the
tested microscopic point lacks parameter-free normalization and Kraus-gauge
invariance.

## 8. Universal and state-dependent predictions

The stable classification is:

### Derived within the stated scope

- public records remain in the incidence image;
- disjoint decorated transactions refoliate exactly;
- archives and cycle memories are never deleted by retirement;
- regional fusion survival has the coboundary form;
- a positive retirement floor prevents active-front gelation;
- the finite Weyl/associator comparison package closes;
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
- parameter-free normalized interference between distinct final geometries;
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

Selector searches are finished for the diagonal incidence state.  The next
foundational gate is the open item that separates quantum causal matter from
quantum geometry:

> Extend the finite comparison package to the smallest closed family
> containing two distinct final unlabeled geometries, construct the complete
> trace-preserving decoherence functional with every syndrome/record branch,
> and test whether a gauge-invariant off-diagonal geometry term survives.

A pass would be the first honest finite quantum sequential-growth model in the
program.  A structural zero would classify the present architecture as
quantum topological/process matter on a classical causal geometry.

## Machine certificates

- `support_law_state_toy_model_synthesis_gate.py`
- `support_law_state_toy_model_synthesis_gate.json`
- `support_law_state_toy_model_synthesis_gate_result.md`
- `support_parallel_top_projective_limit_state_gate.py`
- `support_canonical_reflection_transfer_selection_gate.py`
