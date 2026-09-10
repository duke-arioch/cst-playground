# Obligation-funded recovery gives finite-mean contact

## Result

A nonshrinking recovery allowance attached to each complementary permission
repairs the [shrinking-budget liveness failure](custody_readiness_liveness_obstruction.md).
The new declared encounter law has complete probability rows and an analytical
uniform bound implying almost-sure contact with finite expected native-event
count. Its finite independent-order regression also passes.

For the illustrative allocation

`ordinary activity b = 1/2, recovery r = 1/4, waiting/contact c = 1/4`,

every active cut has probability at least 1/1024 of contacting within the next
three events. Consequently the expected remaining event count is at most
3,072. This is a conservative upper bound on a mean, not a hard deadline or
an estimated typical completion time.

All 12 checks pass, covering 2,241 rows, 83,901 independent-order squares, and
2,217 active-cut recovery probes. This establishes the present gate, not an
all-depth quantum covariance certificate, a preparation graft, or physical
spatial transport. The recovery allocation is a new supplied modelling rule,
not something derived from the native charge algebra.

## The new activity rule

Choose r > 0, c > 0, and r+c < 1, and define b = 1-r-c. The prepared boundary,
two site labels, routing, native quantum maps, unique permissions, and
[custody read/write protocol](custody_readiness_completion.md) are unchanged.
No new native event type or extra causal edge is introduced.

While the obligation is active:

| Event | Scalar coefficient |
| --- | --- |
| Unmarked S on a carrier of budget m | b m |
| Each routing outcome of marked S on budget m | b m/2 + r/4 |
| Each holder's T wait, when contact is not ready | c/2 |
| Ki contact, when ready | 2c/3 |
| F contact, when ready | c/3 |

Each permission carries recovery allowance r/2. A marked split transfers that
whole allowance to the one child that inherits its permission; it does not
divide the allowance between both descendants or duplicate the permission.
The carrier's ordinary budget still halves. Thus shrinking carrier budgets
no longer make either holder's split activity vanish.

The r/4 addition remains present at **every active cut, including ready
cuts**. A holder's ordinary split therefore does not acquire a new guard
depending on the other holder's readiness. The addition only changes the
coefficient of an existing routed S event. It is not a new quantum charge,
physical energy, or separate funding-event record. The coherent native charge
map and the existing classical permission-routing record remain intact.

The inherited access rules still apply: marked S writes its own custody;
crossing S additionally writes both occupancy cells; colocated waits read the
other custody version; contact writes both custody records. Writers include
completed readers in the full causal order. Readiness is evaluated with those
edges included.

## Normalization and releasing the reserve

The ordinary split contributions sum to bI. The two fixed permission
allowances sum to rI. At a not-ready cut the two waits contribute cI. At a
ready cut, the unchanged native profiles satisfy

`(2/3) E_Ki + (1/3) E_F = I`,

so the contact alternatives also contribute cI. Every active row therefore
has effect `(b+r+c)I = I`.

Contact consumes both permissions and releases the **entire** reserve r+c
into ordinary output budgets. If the input holder budgets are m_A and m_C,
the total contact-output budget is

`r+c+b(m_A+m_C)`.

Ki divides this total equally between its two outputs; F assigns it to its
single output. Every nonparticipant's new ordinary budget is b m. All later
events in this one-shot sector are ordinary splits, with budgets summing to
one. In particular a nonparticipant split has the same coefficient b m on
either side of contact, which is necessary for its independent-order square.

## Two negative controls

These are rejected alternatives, not part of the positive candidate.

**Switch off recovery when ready.** One can remove the r addition from S at
ready cuts and give it to contact instead, keeping rows normalized. But with
the declared support, another holder's split can change that S coefficient.
At b = 1/2 and r = c = 1/4, after C's first crossing, the two independent
staying-split orders have coefficients 1/256 and 3/256. This conditional
funding rule fails order consistency. Fixing its support would require a
different construction; row normalization alone does not fix it.

**Release only c at contact.** Keeping the old c-only output-budget update
changes a nonparticipant's split coefficient at contact. In the checked
witness, Ki followed by an unmarked split has coefficient 1/32, whereas the
reverse has 1/48. Releasing r+c makes the coefficients agree. The recovery
allowance cannot disappear from the activity bookkeeping when consumed.

## Uniform recovery argument

At every finite active cut, each specified marked S routing outcome has
probability at least r/4, regardless of its carrier budget. The contact bundle
has probability c at every ready cut, for every normalized conditional charge
state, including states entangled with retained records.

If the cut is already ready, choose contact immediately. Otherwise choose
the following two splits and then contact:

- If separated, let A's holder cross into C's site, then let C's holder stay.
- If colocated, let A's holder stay, then let C's holder stay.

After these two splits the holders are colocated. Their new owners are
incomparable: the first split does not read the second holder's custody, so
it does not enter that record's reader frontier. The second staying split
does not consult occupancy, so it does not read any occupancy version written
by the first crossing. All its causal dependencies therefore precede the
first new event. The first event cannot depend on the later new event either.
Existing reader histories are included; they do not change this argument.

Native Ki/F is now legal. Both splits remain offered even if the first one
already made the cut ready, because recovery funding is not switched off at
readiness. Summing the final Ki/F alternatives gives a probability at least

`epsilon = c(r/4)^2 = c r^2/16`

of contact within three events from every active cut. The argument holds for
arbitrary finite histories, not just the states reached in the regression.
The scripted recovery probes check the same construction against the actual
state-update implementation.

Let T denote the number of native events until contact, including contact.
The uniform conditional bound gives

`P(T > 3n) <= (1-epsilon)^n`,

and hence

`P(T < infinity) = 1; E[T] <= 3/epsilon = 48/(c r^2)`.

This iteration does not assume independent blocks of events. The same bound
holds conditionally after every surviving block, which is sufficient. It
counts all intervening events, including unmarked splits and waits. No
physical time unit is inferred.

| r | c | b | Three-event success lower bound | Mean event-count upper bound |
| --- | --- | --- | --- | ---: |
| 1/4 | 1/4 | 1/2 | 1/1024 | 3,072 |
| 1/2 | 1/4 | 1/4 | 1/256 | 768 |
| 1/8 | 1/2 | 3/8 | 1/2048 | 6,144 |

These are illustrative allocations, not an optimization or a selected
physical parameter. As r tends to zero the bound diverges, consistent with
the earlier positive-probability noncontact result at zero recovery funding.

## Verification and reproduction

From the repository root in PowerShell:

```powershell
& 'C:/Users/matth/AppData/Local/Programs/Python/Python311/python.exe' working/support_obligation_funded_recovery.py
```

The [script](support_obligation_funded_recovery.py) produces the
[certificate](support_obligation_funded_recovery.json). It checks the small
positive and negative witnesses before running the finite census.

The census examines the initial boundary and three successor levels at each
of the three parameter allocations above: 2,241 rows, 22,914 edges, 83,901
independent squares, and 408 legal contact edges. Every independent square
checks persistence of the same event instances, exact rational coefficient
products, and the full decorated successor state up to exchange of new event
labels. Every active fixture receives the recovery-path probe, for 2,217
probes with length at most three.

The native quantum-map and retained-record audit is rerun, and the contact
effect identity is checked on all 81 input charge pairs. These are not a new
exhaustive quantum-history comparison or an all-depth covariance certificate.
The normalization identity and liveness proof above are analytical statements
about the declared sequential law; the independent-order regression has the
finite scope stated here.

Source hashes preserve the prior custody candidate and liveness obstruction.
The old obstruction is not contradicted: it concerned a different law with
no fixed recovery allowance. The new script does not modify that law.

## Premortem and remaining work

| Check | Status | Finding |
| --- | --- | --- |
| 1. Analytical test first | CLEAN | Small normalization/order controls and the uniform recovery path precede the census |
| 2. Observable well-defined | CLEAN | T counts native events until contact, not physical time or a geometric distance |
| 3. Smuggled assumptions | CLEAN | Fixed permission-owned recovery activity is explicitly a new supplied rule |
| 4. Physical versus artifact | CLEAN | The liveness proof is conditional at every cut, not a scheduler timeout or Monte Carlo result |
| 5. Effect size | CLEAN | The 3,072 bound is labelled as a conservative mean bound, not a deadline or typical time |
| 6. Simplest alternative | CLEAN | A persistent activity floor prevents starvation; no new physical force is invoked |
| 7. Falsifiability | CLEAN | A recovery-path failure, deficient row, or inconsistent independent square would reject this candidate |

All seven checks are clean for these scoped claims. The next gate is an
all-depth independent-order argument, including the full retained quantum
records, for the declared supported event classes. Only after that should
this terminal encounter construction be tested against the earlier
preparation mechanism. Neither a preparation graft nor adoption into the
runnable baseline is performed here.

The two permissions still authorize one atomic contact and are then consumed.
This is not a reusable semaphore: no permission replenishment, derived
geometry, physical transport protocol, or unrestricted interacting universe
has been established.
