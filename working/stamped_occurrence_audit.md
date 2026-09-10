# Stamped occurrence audit

## Outcome

The declared stamp can carry provenance, but it has not supplied a consistent
occurrence law. Three restricted probability constructions remain obstructed;
a genuinely stamp-sensitive finite-terminal construction normalizes and
respects independent order, but fails agreement between terminal cuts and
the isolated-spectator odds test.

**Status:** scoped negative results and exact finite controls. There is no
general nonexistence result here for a continuation depending on birth grade,
full active ownership pattern and unbounded stamps. No occurrence rule or
additional resource is adopted.

This follows [charged provenance composition](charged_provenance_composition.md).
That result established conditional quantum maps and delivery, not selection
probabilities. The present audit concerns scalar probabilities on diagonal
stamp inputs; it does not classify general coherent quantum instruments.

## Setup and assumptions

Keep the uncapped T/S/Kc/Ki/F menu from the preceding occurrence audit.
T transports one carrier; S splits it; K retains a pair at a new common
owner; F fuses an incomparable pair. Stamps are unchanged at T/K, copied
to both S children, and updated at F by `1 + max(k,l)`.

For fixed positive primitive weights, a positive continuation must obey

```text
H_n(x) = sum over enabled a of w(a) H_(n+1)(a x)
p_n(a | x) = w(a) H_(n+1)(a x) / H_n(x).
```

These are requirements within the chosen scalar continuation construction,
not a derivation of that construction from CST. Restricting H to a summary
means that distinct reachable states with that summary must share its value.
Fixed primitive weights, strict positivity, uncapped support and the selected
spectator criterion remain explicit assumptions.

## Classification

| Proposed construction | Result | Scope of obstruction |
|---|---|---|
| Stamp-local primitive weights, divided by the current menu sum | Independent S/T order fails | Positive symmetric weights depending only on operation type and consumed stamps |
| H depending on grade and the live stamp multiset | Recursion conflicts between owner contexts | Fixed positive primitive weights; owner relations forgotten |
| `H_n = lambda^(-n) phi(active pattern, stamps)` | No finite positive constant lambda | Uncapped support and fixed positive transport weight at stamp zero |
| Finite continuation with terminal `2^(sum of live stamps)` | Positive, normalized and independent-order consistent at a fixed terminal cut | Different terminal cuts disagree; isolated spectator changes local odds |
| General `H_n(full active ownership pattern, unbounded stamps)` | Unresolved | Not rejected by the preceding restricted results |

### 1. Copying a stamp does not repair menu normalization

Split a zero-stamp carrier into a co-located pair. Compare splitting its
first child and transporting its second child, in either order. Every stamp
in this square remains zero. With unit weights the initial menu has five
choices; the menus after S and T have seven and four choices respectively.
The two complete path probabilities are exactly `1/35` and `1/20`.

More generally, write the positive type weights at the shared stamp k as
tau(k), sigma(k), and kappa_c(k,k). The two orders have the same numerator,
but the post-S normalizer exceeds the post-T normalizer by
`tau(k) + sigma(k) + kappa_c(k,k) > 0`. Since S copies k, merely making these
weights stamp-dependent cannot change this argument. Configuration-dependent
weights are outside this rejection.

### 2. A stamp multiset omits necessary owner information

From the co-located zero pair, take either Kc or a single T. The resulting
states have the same birth grade and stamp multiset `(0,0)`, but their owners
are respectively co-located and comparable. Their T and S successor
multisets agree. Only the former admits an additional Kc successor.

Consequently their proposed identical recursion values differ by the strictly
positive term `kappa_c H_(n+1)((0,0))`. Arbitrary grade dependence does not
repair this loss of owner information. The script checks the successor
multiset difference exactly, rather than fitting a candidate H.

### 3. A stationary stamped profile still sees unbounded branching

Repeated splits followed by transports produce N incomparable carriers,
all with stamp zero. Each of their N transport choices preserves the active
ownership pattern and stamps. The stationary eigenfunction equation therefore
requires `lambda >= N tau(0)` for every N. A finite constant lambda is
impossible. The script checks witnesses for N=1 through 8; the arbitrary-N
construction is the analytic argument. This does not reject a genuinely
grade-dependent profile.

## A stamp-sensitive finite control

Use unit primitive weights and terminal value `f(x)=2^(sum of live stamps)`.
Define h with r births remaining by `h_0=f` and `h_r(x)=sum_a h_(r-1)(a x)`.
The resulting ratios give positive normalized rows. Over four births from
one source the history counts are `1, 2, 7, 34, 249`; all 48 tested
independent squares agree, including stamp outputs and causal relabeling.

The terminal choice actually affects fusion. At a reachable incomparable
zero-stamp pair the first-fusion probabilities are:

| Births remaining to the chosen terminal cut | First-fusion probability |
|---|---:|
| 1 | 2/7 |
| 2 | 2/17 |
| 3 | 34/447 |

The flat one-step terminal gives 1/6, so this is not a stamp-blind repeat of
the old control. Explicitly summing the second step of the two-birth law
retains first-fusion probability 2/17, not 2/7. Each fixed-horizon law is
consistent with its own marginals; reapplying the same terminal prescription
at different horizons does not produce one projectively consistent family.

For the spectator control, add a separate deterministic one-choice transport
chain, with no cross-sector joins, shared capacity cap or stamp dependence.
At a single zero-stamp source with two total births remaining, local S/T
odds change from `5/2` to `2`. This fails the chosen spectator criterion for
the globally fixed-total-birth ensemble. It is not by itself a theorem about
physical-time dynamics or every possible notion of causal locality.

## What this changes, and what to do next

The earlier delivery result stands. A supplied stamp and retained fusion
environment can coherently deliver the specified provenance. That fact does
not select or normalize an all-depth law for when the operations occur.

Do not add another decoration merely to address these failures. The next
question should target the remaining mathematical gap directly: does a
strictly positive, ownership-sensitive, grade-dependent continuation exist
on this unbounded stamped interface, and can it meet the spectator condition?
First audit whether the previous return-based obstruction can extend to
nonrecurrent stamps; if it cannot, identify that exact missing bound before
attempting an explicit construction. Another finite-terminal normalization
pass would not answer this question.

This recommendation retains the current candidate only as a test fixture.
Changing primitive weights, support, normalization convention or accessible
memory would be a separately declared model change, not a repair already
licensed by this result.

## Premortem

| Check, in order | Status | Finding |
|---|---|---|
| Analytic first | CLEAN | Positive normalizer difference, owner-context mismatch and N-transport bound precede enumeration. |
| Observable | CLEAN | Actual event probabilities, prefix marginals and local odds are compared. |
| Assumptions | FLAG for promotion | Scalar continuation, fixed weights, strict positivity, uncapped menu and spectator criterion are conditional choices. |
| Algorithm artifact | CLEAN | Exact fractions; explicit prefix marginal; isolated spectator has no cross joins. |
| Scale | CLEAN | Four-birth checks support only their finite identities; arbitrary-N reasoning is stated separately. |
| Alternative explanation | CLEAN | A finite terminal state biases futures without supplying a common infinite law. |
| Falsifier | CLEAN | A positive full ownership-sensitive solution with cut and spectator consistency would overcome the remaining gap without contradicting these restricted negatives. |

The assumption flag prevents adoption or a universal no-go claim. This is
not a new geometric, continuum, cosmological or quantum-gravity prediction.

## Reproduction

Run `python working/support_stamped_occurrence_gate.py`.
[Script](support_stamped_occurrence_gate.py),
[certificate](support_stamped_occurrence_gate.json): 11 checks pass.
The certificate records upstream source hashes and checks the stored charged
composition certificate; this run does not independently rerun its matrix
calculations. Upstream menu and stamp-update implementations are inherited.

## Follow-up: the nonrecurrent endpoint question

[Stamped return capacity](stamped_return_capacity.md) proves the sharp bound
that a return to one stamp j can have no earlier live front larger than 2^j.
The old fixed-endpoint recurrence proof therefore does not extend directly.
Its surviving dwell inequality instead requires R_j(n)>=2^j tau, hence
p(T|one,j)<=2^-j for any all-depth continuation of the stated form.
Seventeen diagnostics check the finite ingredients and a ratio-satisfying
trial that nevertheless fails normalization. Existence and spectator
consistency of the general ownership-sensitive law remain open.
