# Regroup: the regenerative-plus-exchange mechanism and its remaining choices

## Where we are

We have a **conditional all-depth example of repeated charge-sensitive causal
growth with optional carrier exchange**, under a supplied local quantum
instrument and restricted-support architecture. We have not derived that
architecture, its preferred rates, or a continuum universe from bare CST.

The central progress is compatibility: renewal, changing delivered quantum
states, retained records, and cross-component exchange can coexist with the
specified normalization and independent-order conditions. The recent
[switch-off certificate](regenerative_continuous_exchange_switch_off.md) also
shows that exchange is not forced to have a positive minimum strength on the
original connected component.

**Important clarification: zero exchange is not zero interaction.** The
charge-sensitive core Ki/F profile remains nonconstant throughout that path,
including its zero-exchange endpoint. The preceding report's table has been
clarified to say "cross-component exchange floor," not a floor for every form
of charge-sensitive dynamics.

This document consolidates the current mechanism and specifies the next
test. It does not install a new model. The accompanying
[audit](support_regenerative_mechanism_audit.py) and
[results](support_regenerative_mechanism_audit.json) check provenance, rerun
native/support identities, and verify this distinction with exact arithmetic.

## 1. What one birth does

At a marked boundary, distinguish three sorts of data:

- The existing causal archive and the current owner versions of live carriers.
- The live quantum state, possibly correlated with retained records.
- The supplied role/routing data and the occurrence law using that data.

The existing quantum framework supplies an exclusive-event CP instrument.
For an allowed event a its branch map and physical probability are

```text
J_a(rho) = s_a Phi_a(rho),
P(a | rho, boundary) = s_a Tr[F_a rho_inputs],
F_a = Phi_a^*(I),     Tr(F_a)/dim(inputs) = 1.
```

Phi is trace-normalized in this sense; it need not be trace-preserving.
The scalar s is not generally the event's physical probability. Born/CP
probability rules are part of the imported quantum framework, not a conclusion
derived from bare order theory in this construction.

| Step | What happens | What it affects next |
|---|---|---|
| Candidate selection | The support, scalar weights and delivered state jointly determine event probabilities | Which causal append occurs |
| Native operation | Consume specified live versions; create a new event, fresh records and live outputs | Causal order, state and provenance |
| Routing | Assign the resulting carriers to the supplied future roles | Which future rules can act on them |
| Continue | Recompute the structural interface and use the same supplied local profile where assigned | Further state-conditioned growth |

This is an iterative process description, not a causal loop. The archive only
grows. A return of the finite interface does not restore an old event or erase
the difference between histories.

Events can be understood as operations rather than points in a pre-existing
space. That reading is compatible with this model. It does not, by itself,
explain why the resulting causal order should resemble spacetime.

## 2. The native resources and the return mechanism

The current carrier space is the charge-only regular space for `Z3 x Z3`.
Its representative native maps use positive amplitudes and retain fresh edge
records. These are particular admissible maps, not uniquely selected maps.

| Native signature | Live inputs -> live outputs | Role in this benchmark |
|---|---|---|
| T | One -> one | Advance an owner version and record the carried charge |
| S | One -> two | Supply a coherent charge-conserving split |
| Ki | Two incomparable-owner inputs -> two co-owned outputs | Core alternative, or unfiltered cross-role exchange event |
| F | Two incomparable-owner inputs -> one output | Fuse the delivered total; later S supplies a fresh pair |
| Kc | Two co-owned inputs -> two outputs | Native but excluded from the certified law's positive support |

For each map, the outgoing **live** total equals the consumed live total.
Unconsumed carriers are unchanged, so the total live charge is conserved.
Fresh edge characters match the relevant parent charges. Records are not extra
particles whose charges should be added again to that live total. This is also
not an identification with the earlier unsigned-incidence decoration contract.

Each distinguished component contains one or two carriers. Its supplied
return support permits singleton S; either T at a co-owned pair; only T of
the lower owner at a comparable pair; and joins at an incomparable pair.
Only the core has the complementary Ki/F choice; the spectator has F alone.

The basic core return routes, suppressing spectator insertions, are

```text
incomparable pair -> Ki -> co-owned pair -> two arm advances -> fresh incomparable pair
incomparable pair -> F  -> singleton -> S -> co-owned pair -> two arm advances -> fresh incomparable pair.
```

This explains renewal constructively. Its almost-sure recurrence is a separate
theorem requiring a faithful finite interface, the appropriate recurrent
support classes, and uniformly positive physical effects. In the exchanged
law these prerequisites are certified, not inferred from a few repeated runs.

The live width is at most four; the archive is unbounded. That is enough for
this recurrent benchmark, not evidence of extensive spatial degrees of freedom.

## 3. Two different meanings of coupling

### A. Charge-sensitive structural choice

On each assigned core pair the retained profiles are

```text
F_Ki = I + epsilon M,     F_F = I - 2 epsilon M,
epsilon = 1/4,
M(q,z) = g(q)g(z),       g(0)=1, g(nonzero)=-1/8.
```

Operator normalization requires `s_Ki=2*s_F` for these nonzero complementary
profiles. It does not select M, epsilon, or the number 2 independently of that
profile choice. Assigning the identical profile to newly delivered pairs is
also supplied law data; spectator consistency alone does not identify all
different input versions.

At the equal-share zero-exchange endpoint, the initial scalar core weights
are 1/3 for Ki and 1/6 for F. The audit compares live core inputs `(0,0)` and
`(q,-q)` for nonzero q. Both have total charge zero, but

```text
P(Ki | 0,0)    = 5/12,
P(Ki | q,-q)   = 257/768,
difference     = 21/256.
```

The total probability of a core decision, Ki or F, is still 1/2 for every
input. Thus charge changes **which structural core outcome occurs**, without
changing this aggregate share. The calculation uses the full input-domain
contract, not a claim that every internal observer can prepare those states
or that this contrast persists at late times in every preparation.

### B. Cross-component delivery

Exchange X is the existing unfiltered Ki on a supplied cross-role pair. Its
native map preserves each individual live charge and writes new records. The
selected carriers then trade component membership. This is not an extra
charge-changing SWAP gate.

It matters because the future core and spectator have different rules: moving
a carrier into the core changes which charges enter a later core filter. The
operator action and routing must both be stated; calling routing a harmless
relabeling would conceal a physical modeling choice.

The switch-off parameter t controls a path through occurrence laws while
epsilon remains 1/4. It is not the same parameter as profile strength. The
audit's epsilon=0 comparison removes the immediate selection contrast as an
algebraic control; it does not certify a new two-parameter interacting family.

## 4. What is chosen, what is constrained, and what is established

"Derived" below always means derived **under the named contracts**. A
consistent consequence of a supplied architecture is not a derivation of
the architecture from CST.

| Ingredient or claim | Status | Evidence / remaining qualification |
|---|---|---|
| Causal appends, consumed versions, named outputs | Inherited kinematic contract | The current native signature framework is retained |
| Local, full-domain CP maps and exclusive event records | Supplied quantum/access contract | Not derived here from order alone |
| Normalization and full disjoint CP-square equality | Imposed consistency requirements | These are not the previously rejected universal spectator-odds axiom |
| Scalar/shape normal form and centered-effect balance | Conditional theorem | [Joint normal form](joint_instrument_normal_form.md) |
| `Z3 x Z3`, representative split amplitudes and backaction phases | Supplied choices | Native conservation and column/gauge identities checked; uniqueness not proved |
| Core profile and its repeated assignment | Supplied choices | Positivity and compatibility constrain the choices, but do not select them |
| Ratio `s_Ki/s_F=2` | Forced given the retained profiles | Change the profile family and this particular ratio need not follow |
| Two asymmetric roles, one/two carriers each | Supplied architecture | Not species or spatial regions derived from causal order |
| Restricted positive menu and four-carrier bound | Supplied support | Other native legal operations are zeros, not fundamental prohibitions |
| First slot in each role as exchange partner | Supplied routing | Not shown necessary; distinguish from ordinary renaming covariance |
| Permanent carrier partition | Not necessary in this example | Certified exchange changes memberships while retaining role types |
| Finite structural interface for support updates | Proven sufficient for this support | Owner-relation update closes exactly |
| Scalar coefficients depend only on that interface | Supplied Markov ansatz | Closure of support does not force all laws to ignore the archive |
| Positive joint law and recurrent exchange | Certified existence | [Joint law](joint_regenerative_exchange_law.md), with uniform-effect recurrence |
| Three independent scheduling coordinates | Certified locally | [Coordinate audit](regenerative_operational_coordinates.md); no global classification |
| Arbitrarily weak exchange connected to the original law | Certified | [Switch-off arc](regenerative_continuous_exchange_switch_off.md) |
| Initial marked boundary, state/sector weights, observer access | Not selected | Full-archive descriptions and internal access questions remain distinct |
| Stationary exchanged state, preferred geometry, continuum/QG | Not established | The old autonomous-core return distribution is not imported into the exchanged model |

The free-data list is therefore larger than "one cosmological state." That
may describe an aspiration or a different construction elsewhere in the
programme, but this branch still supplies support, profiles, routing and law
parameters in addition to its initial state.

## 5. Records, observers, and the older conservation programme

There is no external observer choosing the next event in this construction.
The CP instrument produces event and edge records; later operations use the
inputs their contract delivers. Tracing records to compute a reduced live
state can produce dephasing without deleting anything from the full state.

This does not derive an observer trigger or prove that every event is an
observer in the same sense. TP recording operations, charge-sensitive selection
filters and an internal agent's access to records are different notions.
Operational coordinates defined using marked records do not automatically
become measurements available to a specific internal observer.

Likewise, this assembly does not silently reunify every earlier decoration,
incidence-flow, holonomy, boundary-state or fusion construction. Bridges between
those contracts still need their own identifications and proofs. The present
local charge conservation and recurrence certificates do not alone establish
a general escape from every hypothesis of the S&S no-go result.

## 6. The next necessity test: remove the preferred slot, not the whole model

**Question:** Can the two-role regenerative architecture support positive
exchange without designating one carrier in each role as the preferred partner?

This is a test of an optional architecture choice, not a new requirement that
fundamental physics must satisfy our proposed symmetry. It keeps the core and
spectator distinct and holds the native maps, profile and nonexchange return
support fixed. It changes only the proposed exchange menu/routing:

1. Treat membership within each role as unordered for selection purposes.
2. At a context, include native Ki exchange for **every** incomparable-owner
   pair with one carrier in each role.
3. For each such event, move exactly those two carriers into the opposite roles;
   leave all other memberships unchanged. Keep Kc excluded.
4. Retain all event records and require the same independent-order comparisons.

Deterministic ordering may still be used for storage and canonicalization; it
must not select a privileged physical carrier. Rates need not be equal for
pairs with different owner-relation contexts. Equivariance is not blanket
equiprobability.

### Stage A: support and routing only

Before solving any probabilities, build the faithful interface for this new
support. Do not assume it still has 64 states. Audit every native disjoint
square, including legal zeros, the actual marked endpoint, role membership
at the endpoint, and transport of any positive charged CP shape.

If one order is positive while the other is zero, no strictly positive weights
on that declared support can repair the square. A single native witness is
decisive. Stop and report it; do not tune a rate or fit a late-time quantity.
Exhausting an implementation budget without closure is inconclusive.

Passing this stage licenses a subsequent joint scalar/CP feasibility problem,
not a completed growth law. At that stage all newly declared exchanges must
really be positive; the no-exchange solution is not a passing interacting
witness. Any later existence result needs a certificate, not a residual cutoff.

### The interpretations are pre-registered

| Outcome | What it would establish | What it would not establish |
|---|---|---|
| Support square or routed endpoint fails | This all-eligible-pairs completion conflicts with the unchanged return support | Preferred slots are necessary in every possible model |
| Support passes, law unresolved | Removing the slot has no detected support-level obstruction | Positive normalized covariant probabilities exist |
| Full positive law and recurrence certified | Preferred-slot selection is unnecessary in this enlarged benchmark | Core/spectator roles, profiles or a four-carrier bound are derived |
| Certified weight obstruction after support passes | The specified positive completion is impossible under its stated equations | Every unordered-role or archive-dependent construction is impossible |

The fail condition has an intentionally limited scope. A different symmetric
subsupport or different return architecture could still work. We will not
respond to a failure by silently changing those choices within the same test.

### Two shortcuts to avoid

Merely forgetting the slot in the *current* law cannot answer the existence
question: at the initial boundary it permits X(A,C), while X(B,C) is zero.
Showing that this already-asymmetric law remembers its slot is not a theorem
that every compatible law must do so.

Nor should we average local menu probabilities and assume covariance survives:
two-step compositions contain cross terms. Choosing a complete routed law
randomly at the initial boundary is a different construction, with a latent
label whose conditional distribution can depend on the archive. Such a mixture
does not automatically give an interface-Markov law with the slot eliminated.

## 7. Audit, premortem and stopping point

The consolidation audit passes 11 named checks. It rereads cited results and
checks their recorded source hashes, checks the saved continuation certificate's
source hashes, regenerates the current 64-state support and its 2,421 native
squares, reruns native column/gauge/effect identities, and checks the exact
zero-exchange endpoint and nonzero charge-selection contrast. This is not a
fresh independent audit of all upstream mathematical proofs, nor another
replay of the continuation tubes. No old certified script was edited.

The premortem below applies to the **proposed support test**, not to adoption
of its menu as fundamental physics. All seven checks are clean at that scope.

| Check | Problem found? | Reason |
|---|---|---|
| Analytical first | NO / CLEAN | Native support squares precede any weight solver or simulation |
| Observable | NO / CLEAN | The target is support/endpoint consistency, not an ambiguous geometry statistic |
| Hidden assumptions | NO / CLEAN | Unordered selection and all-eligible pairs are declared experimental choices |
| Algorithm artifact | NO / CLEAN | Actual owner updates and label-identified endpoints must agree, not merely a guessed quotient |
| Scale | NO / CLEAN | Existence/obstruction under a fixed menu; no effect-size or continuum extrapolation |
| Simpler explanation | NO / CLEAN | A failed return-support interaction wins over any claim of a deep symmetry no-go |
| Falsifiability | NO / CLEAN | A one-sided native square or mismatched routed endpoint rejects this support candidate |

**Stopping point for this turn:** consolidation and the exact distinction audit
are complete. The preferred-slot-removal candidate is specified but has not
been run or adopted. This is the next bounded test, not another parameter scan.

Reproduce the consolidation audit from the project root with
`python working/support_regenerative_mechanism_audit.py` (without `-O`).
