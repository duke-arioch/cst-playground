# Composition assessment: a typed component, not yet a universal growth primitive

## Decision and scope

Freeze the 58-interface benchmark. Its positive-law certificate and all its
old probabilities remain unchanged. This work package asks what composition
is possible, rather than continuing its one-step response calculations.

Three results answer different parts of that question:

| Composition question | Result | Price or limit |
| --- | --- | --- |
| Can independent copies coexist? | Yes, by an ordinary tensor-product instrument construction | Keep module identities and a supplied scheduler; no inter-module interaction is added |
| Does the known outside-boundary failure prohibit an extension preserving the old law? | No: an exact boundary-entry extension exists for every old positive law | Additional forced support exclusion; one optional entry-exchange probability; only the specified boundary class is covered |
| Can core/spectator data simply be erased from the current interface? | No, if the same event instrument must work for all input states | Those roles affect operators, not just names; reconstructing or retaining them is different from erasing them |

The conclusion is neither a universal no-go nor a universal construction.
The benchmark is a consistent **typed component** with a repairable boundary
obstruction. What is missing is a general law of context formation and
interaction: which carriers belong together, which instrument type applies,
how new contexts are formed, and what support is compatible across them.
Those are not supplied by a moment-closure calculation or by larger samples
of this component.

The new boundary construction is a conditional extension, not silently adopted
fundamental dynamics. No numerical optimizer, rate fit, new decoration group,
or altered charge profile was used. The complete audit passes 26 named checks.

## 1. One connected description of the current process

The current state description has three parts:

```text
marked causal archive + live owners + role/partner partition
                              |
live quantum state, possibly correlated with durable records
                              |
supported event instrument: J_a(rho) = p_a Phi_a(rho)
                              |
new causal event + output carriers + new records + updated partition
```

Each live carrier has a charge space for Z3 x Z3. The native T, S, Ki and F
maps advance, split, retain a pair, or fuse its total, respectively. They
conserve the outgoing live total, with untouched carriers unchanged. Edge
records retain provenance; their charges are not added again to the live
total. The present contract is not an automatic identification with every
earlier incidence or fusion construction.

The core and spectator each have one or two carriers. Their return menus
depend on the owner relation. Only the core gets the complementary filtered
Ki/F choice. Cross-role Ki keeps the charges on their carriers but exchanges
their memberships, thereby changing which future instrument receives them.
At most four carriers are live in one component; its archive is unbounded.

The p_a coefficients depend on a finite owner/role interface under a supplied
Markov ansatz. The chosen native maps have fixed quantum shapes; full-row
normalization and disjoint-order comparisons constrain the coefficients.
The old proof establishes a local five-parameter family of strictly positive
laws. Along a specified fine history, normalized quantum outputs do not depend
on those scalar coefficients; coarse mixtures and history probabilities do.

Records occur inside the process, not through an external observer choosing
events. But record formation, selection by a filter, decoherence in a reduced
state, and a particular observer's access are distinct. No universal observer
trigger or operational access to the whole archive is derived here.

For the existing proofs, see [positive law](guarded_exchange_positive_law.md),
[operational normal form](guarded_exchange_operational_normal_form.md), and
[fresh-decision scope](guarded_exchange_fresh_decision_identity.md).
These are linked dependencies, not a claim of a new audit of the full research
history. In particular, this charge-only assembly is not a new proof of an
all-causet S&S escape, a continuum limit, or quantum gravity.

## 2. Independent composition is possible, but does not solve interaction

Take any finite number N of disjoint copies, each on a boundary in its own
certified component. Preserve their module identities, internal roles and
archives. Choose positive constants lambda_i with sum_i lambda_i=1. These
constants are supplied occurrence shares, not a derived physical clock.

For an event a in module i define the global instrument branch by

```text
J_(i,a) = lambda_i (J_a^(i) tensor identity_on_other_modules).
```

Each module's complete instrument is trace-preserving. Therefore the sum of
global branch effects is (sum_i lambda_i) I = I, even for states entangled
between modules. Events from different modules act on disjoint factors, so
their two orders agree with coefficient lambda_i lambda_j. Two disjoint events
in the same module inherit its old square multiplied by lambda_i squared.
The marked causal endpoints also agree up to the existing birth relabeling.

This proves finite-history composition for arbitrarily many modules by the
same argument, not by checking N=2, then N=3, and so on. The module scheduler
has state-independent probabilities lambda_i. Every module is selected
infinitely often almost surely, so its existing uniform-positive recurrence
argument continues in its subsequence of selected events.

This elementary construction is not claimed as a novel tensor-product theorem.
It identifies a valid baseline. It keeps the partition, adds scheduler data,
and forbids inter-module operations. More modules supply more live factors,
but do not produce interacting geometry, an intrinsic distance, or a mechanism
for creating the modules themselves. Correlations in a supplied initial state
are not a substitute for a derived inter-module growth law.

## 3. The outside-boundary failure is an incomplete guard, not a final no-go

The old negative control has roles {A,B} and {C,D}. Among distinct live owners,
only B<C; all other pairs are incomparable. Write X for cross-role native Ki.

The old owner guard excludes X(A,C): unselected B is below C but not A, so that
exchange would activate a disjoint, previously forbidden transport of B.
It allows X(B,D). But after X(B,D), X(A,C) becomes allowed. Thus one order
of two disjoint exchanges has zero support and the other has positive support.

The old conclusion remains correct: **that guard alone is not universally
sufficient**. The stronger conclusion that no extension can preserve the
benchmark does not follow.

### This owner diagram is realizable by native operations

Begin with two co-owned root outputs. Split each once, advance both outputs
of the first split, and advance just one output of the second split. Name
the first pair A,D and the second B,C. Their live owner relations are exactly
the negative control's diagram. The script constructs this native genealogy
and replays the extension on it, not just on the compressed owner fixture.

Assigning roles {A,B},{C,D} across those two sibling pairs is still supplied
boundary data. This genealogy does not assert that the original benchmark's
routing can reach that assignment from its original seed.

### The support constraints give two forced zeros and one optional exchange

Keep the native maps, crossed membership update, mandatory return operations,
full factor-disjoint square contract and the old 58-interface law. At the
outside source V:

- X(A,C) is zero by the transport argument.
- X(B,D) must also be zero: its successor lies in the frozen component where
  the disjoint X(A,C) is positive, so allowing it reproduces the failed square.
- X(A,D) can be present. Its untouched complement B,C has comparable owners,
  so it does not supply the offending disjoint binary exchange. The complete
  native square audit also checks the zero unary operations, not just joins.

Call the successor of X(A,D) W. Both W's within-role pairs are incomparable;
its other cross exchanges are forced zero by the retained transport guard.
Its within-role events all enter the old component. The within-role events
at V also enter the old component directly.

The calculation constructs the closed syntactic envelope of the original
boundary and the outside boundary: 64 interfaces. It expresses all support
squares, routing/shape restrictions, mandatory returns and frozen support as
Boolean clauses. Of 204 action-orbit variables, unit propagation fixes 203;
the sole remaining variable is X(A,D) at V. Both settings satisfy every one
of the 1,172 clauses. This is an exact support classification in the specified
finite extension problem, not a SAT search that merely found one witness.

Taking the optional exchange positive leaves 60 reachable interfaces: the
old 58 plus V and W. All 2,214 native comparisons pass, with 178 positive and
2,036 zero squares. The old component remains successor-closed and unchanged.

## 4. A boundary-admission identity supplies the probabilities exactly

Support consistency is not the end of the test. New probabilities must also
match the unchanged old law. At V or W, let b be the new core F coefficient,
2b the core Ki coefficient, and s the spectator F coefficient.

Let h_K and h_F be the *old* spectator-F coefficients after the new core Ki
and F, respectively. Let k be the *old* core-F coefficient after the new
spectator F. The two disjoint square equations are

```text
2b h_K = s (2k)
 b h_F = s k.
```

For positive mandatory core events, compatibility requires h_K=h_F=h.
This is the boundary-admission condition: both core routes must expose the
same spectator continuation coefficient. Once it holds, b h=s k.

It is not assumed or enforced by adjusting old rates. The old positive-square
equations already imply both equalities required here. In the saved variable
indices they are p95=p103 at V and p110=p112 at W. Exact augmented-log row-span
tests prove them for **every positive solution of the old equations**, not
just its numerically located witness.

Let theta be the physical probability of the unfiltered entry exchange
X(A,D). For every supplied 0<theta<1, complete normalization uniquely gives:

| New context | Core F coefficient b | Spectator F coefficient s | Extra branch |
| --- | --- | --- | --- |
| V | (1-theta) p114 / (3p114+p95) | (1-theta) p95 / (3p114+p95) | X(A,D) with coefficient theta |
| W | p123 / (3p123+p110) | p110 / (3p123+p110) | None |

The core Ki coefficient is twice b in each row. All entries are strictly
positive in this open domain because the old coefficients are positive.
The denominators never vanish. All new scalar squares are verified symbolically;
the 162 new core-effect columns verify operator normalization. Native CP
shapes, charge conservation and column orthogonality are rerun as dependencies.
Thus this is a conditional full instrument extension, not just a support pass.

No particular theta is selected. Theta=0 removes the optional exchange and
allows direct entry; theta=1 would remove mandatory return branches and is
outside this positive-support class. This construction adds boundary-entry
law freedom; it must not be described as reducing everything to one free state.

Every path from V or W enters the old component within at most two events.
The inherited recurrence theorem then applies to the delivered state there.
The extension is therefore a transient boundary admission, not a new growing
network of interacting modules. The 60-state count is incidental to the
admission argument, not the next rung of a depth ladder.

## 5. The role partition cannot be erased without changing the process

Consider a frozen interface with four distinct, mutually incomparable live
owners. Both role assignments core={A,B}, spectator={C,D} and the reversed
assignment are valid in the frozen component. Keep the same owner diagram,
charge factors and native event F(A,B), but try to forget which pair is core.

With the first assignment, the trace-normalized F effect is I-M_AB/2.
With the reversed assignment it is I. Their values on neutral core inputs are:

| Input to F(A,B) | Core F effect | Spectator F effect |
| --- | --- | --- |
| (0,0) | 1/2 | 1 |
| (q,-q), q nonzero | 127/128 | 1 |

Suppose positive scalar coefficients could make these the same branch effect
for every input state. The first row would require s=b/2 and the second
s=127b/128. They contradict each other for b>0. Hence the full event instrument
cannot descend to a role-blind **current** owner/charge interface while retaining
these shapes and all input states.

This is an obstruction to a specific forgetting map, not a theorem that the
roles must be fundamental particles or externally assigned observers. They
could be explicit dynamical types, durable inherited context, or information
reconstructible from a larger history. A distribution over hidden roles is
also a different, generally history-dependent construction. None is equivalent
to deleting the data while keeping the same current-interface process.

The role partition has two jobs: identify which carriers form a component,
and identify which instrument type that component receives. Both remain
supplied. Within-role carrier permutations are already harmless; exchanging
the two different role types is not that symmetry.

## 6. What this changes in the programme

The old obstruction is narrowed constructively. We should no longer cite it
as evidence that any extension preserving the old law is impossible. It proves
failure of one proposed support formula, and a more restrictive extension
now repairs that specific boundary with all old rates intact.

At the same time, the main architectural assumption has become explicit:
**typed partner contexts determine which operations exist and which quantum
effects apply**. Charge conservation alone does not define those contexts.
Normalization constrains their instruments; it does not create the partition
or choose the profiles. Independent tensor composition preserves the contexts;
it does not derive their formation or interconnection.

The appropriate research decision is therefore:

1. Retain the benchmark as a certified conditional component and stop its
   incremental response-statistic programme.
2. Treat role/partner context as explicit provisional model data, not a gauge
   label and not yet a derived species interpretation.
3. Make the next architectural milestone a single composable law for forming
   and connecting such contexts on its declared boundary class. Its domain,
   probabilities and full CP comparisons must be specified together. More
   boundary examples alone are not that theorem.

This assessment does not adopt a new general context-formation rule. Choosing
one would be a substantive model change requiring a physical rationale.
The unresolved bridge is now named; it is not disguised as another moment
calculation. Geometry remains downstream of it, with no guarantee that this
architecture will produce a useful continuum or gravitational sector.

## 7. Premortem, limits and reproduction

The seven checks concern the restricted work package, not the rejected
interpretation that every passing benchmark calculation advances QG.

| Check | Status | Reason |
| --- | --- | --- |
| Analytical test first | CLEAN | Support clauses, two matching equations and nonproportional effects settle the claims without simulations |
| Observable/target defined | CLEAN | Independent composition, boundary admission and forgetting roles are distinct mathematical requests |
| Hidden assumptions | CLEAN | Frozen profiles, positive mandatory returns, typed partition, scheduler and theta are explicit |
| Algorithm artifact | CLEAN | Native genealogy and full square replays check the quotient; Boolean conclusions have complete satisfying assignments |
| Scale | CLEAN | Exact finite-boundary and arbitrary-finite-module statements; no continuum or physical effect-size extrapolation |
| Simplest explanation | CLEAN | A missing support exclusion explains the old failure; operator dependence explains nonerasable roles |
| Falsifiability | CLEAN | An unmatched new square, absent old coefficient equality, or proportional role effects would overturn the corresponding result |

All seven are clean at this scope. This does not authorize silently adopting
the conditional extension as the programme's universal law.

[Script](support_guarded_composition_audit.py) and
[exact output](support_guarded_composition_audit.json) contain 26 checks,
source hashes, the Boolean census, the new formulas, native genealogy and
role-effect witnesses. The old 19-check positive-law certificate is rerun.
The independent-module theorem is an analytical tensor-factor argument; its
scalar identities are tested, not represented as a proof-assistant verification
of arbitrary tensor categories or of all upstream quantum constructions.

Run from the project root, with the existing Python dependencies, without -O:

```powershell
& 'C:/Users/matth/AppData/Local/Programs/Python/Python311/python.exe' working/support_guarded_composition_audit.py
```

No old certified script, result, probability table, state preparation or
physical model is overwritten. The JSON is a new extension certificate, not
replacement data for the frozen benchmark.
