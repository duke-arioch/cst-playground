# Backreaction-origin normal form and causal-cycle-capacity theorem

## Status

This document contains two results with different epistemic status:

- `D51 derived_contract`: an exhaustive normal form for diagonal geometry
  backreaction in any finite-dimensional quantum instrument;
- `C53 conditional_extension`: a minimal causal-cycle-capacity model,
  conditional on one explicitly new resource/state axiom.

Neither result assumes or adopts CSG.

## 1. Finite-instrument normal form

Let a current carrier have density operator `rho`, and let the possible
classical geometry outcomes be `D`. Every quantum instrument is a family of
completely positive maps `Phi_D` satisfying

`sum_D Phi_D` trace preserving.

Define its effects

`E_D = Phi_D^dagger(I)`.

Then

`E_D >= 0`, `sum_D E_D=I`, and `p(D|rho)=Tr(rho E_D)`.

This exhausts finite diagonal state-to-geometry response. The internal Kraus
representation and any decoration outcome `x` refine `Phi_D`, but after those
outcomes are summed they affect the geometry marginal only through `E_D`.

### State-blindness theorem

`p(D|rho)` is independent of `rho` for every density operator if and only if

`E_D = k_D I`.

The forward implication is immediate. Conversely, if every pure-state
expectation of the Hermitian operator `E_D` equals `k_D`, polarization gives
`E_D=k_D I`.

Therefore a conditionally trace-preserving decoration fibre with

`sum_x E_(D,x)=k_D I`

preserves the supplied geometry marginal `k_D`. This is the operator version
of D49's mean-one result and D50's unit-Haar-fibre result.

### Support theorem

A branch is absent for every input state exactly when `E_D=0`. It is absent
for a particular state `rho` exactly when the support of `rho` lies in
`ker(E_D)`.

Thus nontrivial geometry backreaction inside the instrument formalism must
enter through at least one of:

1. a primitive non-scalar law effect `E_D`;
2. a state or resource whose support meets different effect kernels;
3. a future/boundary effect changing the conditioned process;
4. coherent comparison of geometry branches before they become classical;
5. failure of locally valid data to admit a global extension.

The list is exhaustive within finite-dimensional instrument dynamics. It is
not claimed to classify theories outside that framework.

## 2. What D46--D50 have eliminated

- D46: covariance, projectivity, conservation, and hard-constraint MaxCal do
  not select an update, clock, or branch law.
- D47: tensoring the conserved fibre onto a base amplitude law selects and
  repairs nothing in that law.
- D48: positive endpoint-consistent changes are harmonic/Doob data; finite
  cap repairs are boundary dependent.
- D49: compressed newborn-increment harmonic functions are constant, while
  archive martingales are alternative-law likelihood ratios and preserve
  geometry when conditionally normalized.
- D50: every legal undecorated append has a nonempty `9^k` decorated fibre of
  normalized Haar mass one.

Together these close the scalar normalized-fibre routes. They do not close a
state-dependent access mechanism with genuine effect kernels.

## 3. Minimal access candidate

For an append with precursor ideal `I`, let:

- `k(I)` be the number of maximal elements of `I`, equivalently the number of
  new Hasse edges into the newborn;
- `c(I)` be the number of connected components of the induced Hasse graph on
  `I`, with `c(empty)=0`.

Define the causal-cycle cost

`ell(C,I)=k(I)-c(I)`.

### Topological meaning

For nonempty `I`, its `c` components become connected through the new apex.
Adding one vertex and `k` edges changes the first Betti number of that causal
cone by

`Delta beta_1 = k-c = ell(C,I)`.

Every component contains a maximal element, so `ell>=0`. For the empty
precursor, `ell=0`.

This counts cycles closed inside the event's own causal past, rather than
cycles that exist only through spacelike external structure. It is therefore
insensitive to disjoint spectators.

## 4. Durable additive resource

For a finite causet `C`, define

`L(C)=sum_(v in C) ell(past(v))`.

Each summand is determined by the isomorphism type of the principal past of
`v`. Hence `L` is an intrinsic causet observable, not a birth-step coordinate.
Under an append `C -> D`,

`L(D)=L(C)+ell(C,I)`.

Introduce a nonnegative capacity register `R` and a finite initial value `B`
with conservation law

`R(C)+L(C)=B`.

The support rule is

`C is accessible iff L(C)<=B`.

This is an inhomogeneous sector fixed by a cosmological-state datum. Unlike
the homogeneous incidence constraint, it has no universal zero-resource
extension once the budget is exhausted.

## 5. Covariance, projectivity, and locality

The capacity support is:

- **isomorphism covariant**, because `L` is a sum of principal-past graph
  invariants;
- **parent closed**, because deleting a maximal event subtracts its
  nonnegative cost;
- **refoliation invariant**, because two independent births do not occur in
  one another's past and their two intrinsic costs simply add;
- **spectator local**, because an event outside `I` cannot alter the induced
  Hasse graph on the downset `I`.

Consequently every natural labelling of an allowed finite causet is allowed,
and every natural labelling of a forbidden endpoint is forbidden. This is a
support-level DGC statement; no transition probabilities have been chosen.

The exact census finds zero failures across 3,645 independent-birth squares.

## 6. Finite census

The full natural-labelled causet counts for event numbers zero through six
are

`1, 1, 2, 7, 40, 357, 4824`.

At six events, the numbers accessible under finite budgets are:

| budget `B` | accessible | excluded |
|---:|---:|---:|
| 0 | 3941 | 883 |
| 1 | 4682 | 142 |
| 2 | 4813 | 11 |
| 3 | 4823 | 1 |

Across all 5,231 appends, the local cost histogram is:

| `ell` | appends |
|---:|---:|
| 0 | 4550 |
| 1 | 618 |
| 2 | 62 |
| 3 | 1 |

This establishes a nontrivial exact support effect. It says nothing yet about
large-size scaling or manifoldlikeness.

## 7. Why the result is conditional

The construction has one virtue: it does not disguise a branch weight as
fibre counting. It makes a new physical object explicit—a locally consumed,
durably conserved capacity.

But neither CST nor the existing `F3^2` incidence archive derives:

- that causal-cycle creation consumes a resource;
- that the resource is finite;
- the initial value `B`.

Those are new model/state inputs. The gate proves that they are mutually
consistent with the established append, locality, and refoliation contracts.
It does not prove that nature chooses them.

Nor does the support rule specify:

- why an append occurs;
- a holding time;
- probabilities or amplitudes among accessible children;
- publication;
- a continuum limit.

## 8. Falsifiers and next decision

The conditional construction fails if `ell` becomes negative, depends on a
spacelike spectator, changes under refoliation, or produces a non-parent-
closed support family. None occurs.

The physical hypothesis should be rejected if no independent reason can be
found for a finite causal-cycle resource, or if its large-size support has no
promising geometric scaling. The next appropriate test is therefore not to
add weights. It is to classify the `B=0,1,...` support geometrically—ordering
fraction, interval abundance, height/width, dimension estimators, and the
asymptotic prevalence of bounded `L`—against vanilla CST. That test can tell
us whether this access principle points toward extended geometry or merely
selects another pathological sparse family.

## Reproducibility

Run:

`python working/support_backreaction_origin_cycle_capacity_gate.py`

Machine-readable output:
`support_backreaction_origin_cycle_capacity_gate.json`.

Human-readable certificate:
`support_backreaction_origin_cycle_capacity_gate_result.md`.
