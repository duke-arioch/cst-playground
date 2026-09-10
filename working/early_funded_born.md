# Seeded Born sampling with exact coherent replay

## Result

Seeded Born sampling is implemented on the unchanged
[exact coherent engine](early_funded_demo.md). It chooses classical event
outcomes from their current Born probabilities, retains all native split
alternatives, records the random draws, and verifies both selection and state
updates on replay. The old scripted example and all certified law sources
are preserved.

The first bounded batch uses every seed from 0 through 7, with at most 24
committed events and 4,096 coherent terms. All eight runs stop at the term
limit before contact, after 5–8 committed events. All eight are retained as
**censored runs**, not failed contacts. This batch demonstrates reproducible
sampling and its present computational limit; it cannot estimate a contact
rate or completion-time mean.

Open the [seed 0 step-through](early_funded_born_batch/seed-0/index.html), or
inspect the [complete batch summary](early_funded_born_batch/summary.json).
The viewer uses the earlier template with seed and censoring labels. Its
displayed cuts come from Python replay; no quantum calculation is delegated
to JavaScript. The sampler's updated pages have not received a new browser
rendering check. The user reported the earlier viewer looked good.

## Run and replay

From the repository root in PowerShell:

```powershell
# New output directory required; nothing is overwritten.
& 'C:/Users/matth/AppData/Local/Programs/Python/Python311/python.exe' working/early_funded_born.py sample --seed 0 --max-events 24 --max-terms 4096 --output working/my_born_seed0

# Replay the shipped sample, including every pseudorandom draw.
& 'C:/Users/matth/AppData/Local/Programs/Python/Python311/python.exe' working/early_funded_born.py replay working/early_funded_born_batch/seed-0/events.jsonl

# Inspect a committed event, its alternatives and random-draw audit.
& 'C:/Users/matth/AppData/Local/Programs/Python/Python311/python.exe' working/early_funded_born.py replay working/early_funded_born_batch/seed-0/events.jsonl --step 3

# Repeat a consecutive-seed batch into another new directory.
& 'C:/Users/matth/AppData/Local/Programs/Python/Python311/python.exe' working/early_funded_born.py batch --seed-start 0 --runs 8 --max-events 24 --max-terms 4096 --output working/my_born_batch

# Both old and new regression suites.
& 'C:/Users/matth/AppData/Local/Programs/Python/Python311/python.exe' -m unittest discover -s working -p 'test_early_funded*.py' -v
```

The [sampler](early_funded_born.py) needs only the standard library and
existing repository files. Each sample directory contains an append-only
`events.jsonl`, replay-derived `index.html`, full coherent `final_quantum.json`,
and `summary.json`. The batch summary includes every requested seed and its
termination reason. No automatic seed search or rejection of disappointing
trajectories is performed.

## Exact outcome selection

The current engine computes every candidate's Born probability as its scalar
coefficient multiplied by the quantum effect's expectation in the current
conditional pure state. For the supplied coherent input, the initial six
routed source outcomes have probabilities 50/384, 50/384, 71/384, 71/384,
71/384 and 71/384 when sorted by the sampler's canonical event descriptor.
The first two are source F outcomes; the others are routed source Ki outcomes.
Using the scalar coefficients alone would give the wrong distribution.

The sampler:

1. Sorts fully versioned candidate descriptors by canonical JSON.
2. Converts the exact rational probabilities into integer interval lengths
   using the least common multiple of their denominators.
3. Draws an integer ticket uniformly below that denominator by bit rejection.
4. Selects its half-open interval and applies that classical event with the
   existing exact engine.

For denominator D, it requests k=ceil(log2 D) pseudorandom bits and rejects
tickets at least D. It does not reduce them modulo D or round probabilities
to a floating-point grid. With ideal uniform bits this gives exactly uniform
accepted tickets, hence exactly the rational Born distribution. A test
enumerates all 384 initial tickets and recovers each interval's exact mass;
another retains an outcome of probability 1/(2^100+1).

The reproducible bit stream is a specified SHA-256 counter construction:
block n hashes the ASCII bytes of `early-funded-born-v1:<seed>:<n>`. A request
consumes enough whole blocks and uses their leading k bits, discarding the
unused trailing bits. The seed is an integer from 0 through 2^256−1, and the
counter starts at zero. A singleton distribution consumes no blocks.
This is a deterministic pseudorandom implementation, not physical quantum
randomness, a cryptographic claim, or a proof that a finite seed set realizes
exact frequencies. Exactness refers to probability arithmetic and ticket
allocation, conditional on uniform bits.

Every draw records the algorithm version, counter before/after, bit width,
all rejected and accepted integer tickets, selected interval/index, and the
Born-menu digest. Large integers are stored as decimal strings. The algorithm
and source hashes are pinned; the sampler does not depend on a platform's
floating-point weighted-choice implementation.

## What is sampled, and what is not

Classical event kind, native inputs, source output route and permission route
are sampled as the existing outcome-resolved instrument specifies. The
resulting conditional quantum state is updated and normalized exactly.

The nine charge alternatives inside S are **not** sampled. Every one remains
in the same coherent pure state, along with all native record factors and
the fixed positive-root amplitude convention. No diagonalization, record
tracing, branch pruning or replacement by a single classical charge assignment
occurs. The supplied initial state and parameters remain those of the old
demonstrator; arbitrary phases and mixed initial states are still outside
this implementation.

Random draws, seeds and normalized selection probabilities belong in scheduler
diagnostics, not intrinsic records. Same-seed replay reproduces one scheduler
history. It does not assert that the same pseudorandom seed produces the same
path after arbitrary causal linearization changes. The earlier theorem
compares corresponding fully specified independent histories and their
operators, not seed-to-path assignments.

## Stopping without biasing the event menu

Termination has three explicit reasons:

| Reason | Meaning | Censored? |
| --- | --- | --- |
| `contact` | Both permissions have been consumed | No |
| `event_limit` | The configured committed-event count was reached | Yes |
| `term_limit` | The sampled next event exceeds the exact-state capacity | Yes |

At a term limit, the chosen event is logged as **attempted but not committed**.
The exact state and committed-event count stay unchanged. There is no redraw,
removal of expensive candidates, or renormalization onto cheaper events.
The failed attempt's random draw and projected expansion are retained in the
stop record. At an event limit, no next ticket is drawn. Contact is checked
first, so contact on the last permitted event is correctly reported as contact.

In this retained-record model each S multiplies the term count by nine, while
T, Ki and F preserve it. Starting from two terms, successive S events give
18, 162, 1,458 and 13,122 terms. The fourth S therefore cannot fit the default
4,096-term limit. The forecast is checked against actual exact expansions
in regression; no approximation is introduced by predicting this stop.

Replay recomputes the menu, bit stream, candidate choice, classical and quantum
updates, and stop condition from the pinned sources and header. It rejects
resealed false draw records or false completion records, not just broken hash
chains. Missing stop records require explicit `--prefix` inspection; partially
written JSONL lines and data after a stop record are rejected. A valid censored
stop is a successfully verified run, so the CLI returns success for it.

The stored `committed_prefix_born_probability` excludes the uncommitted
overflow attempt. It is not the probability of the entire censored log
including its random-bit audit. Hash chains detect corruption; they are not
signatures or guarantees against rewriting an entire valid history.

## First consecutive-seed batch

| Seed | Committed events | Terms retained | Stop |
| --- | ---: | ---: | --- |
| [0](early_funded_born_batch/seed-0/index.html) | 7 | 1,458 | Term limit |
| [1](early_funded_born_batch/seed-1/index.html) | 5 | 1,458 | Term limit |
| [2](early_funded_born_batch/seed-2/index.html) | 5 | 1,458 | Term limit |
| [3](early_funded_born_batch/seed-3/index.html) | 7 | 1,458 | Term limit |
| [4](early_funded_born_batch/seed-4/index.html) | 7 | 1,458 | Term limit |
| [5](early_funded_born_batch/seed-5/index.html) | 5 | 1,458 | Term limit |
| [6](early_funded_born_batch/seed-6/index.html) | 8 | 1,458 | Term limit |
| [7](early_funded_born_batch/seed-7/index.html) | 7 | 1,458 | Term limit |

There are zero observed contacts and eight computationally censored outcomes.
The eventual contact outcomes remain unknown from these traces. Term-limit
censoring depends on the trajectory; treating it as a failed contact or
averaging only completed histories would distort the result. No completion
rate or completion-time estimate is reported.

## Verification and premortem

The [22 sampler regressions](test_early_funded_born.py) cover exact ticket
coverage, tiny probabilities, rejection, multi-block bit order, canonical
candidate ordering, byte-identical same-seed runs, seeded replay, atomic
overflow without redraw, event/contact termination, tampered draws/seeds/
sources/stops, incomplete logs, no overwrites, retained batch censoring,
coherent expansion counts and the archived scripted CLI. The earlier 16
engine/replay regressions are also retained.

| Ordered premortem check | Status | Finding |
| --- | --- | --- |
| 1. Analytical first | CLEAN | Rational interval lengths and rejection establish the sampler's ideal-bit distribution without a Monte Carlo accuracy claim |
| 2. Observable defined | CLEAN | Committed classical histories, conditional coherent states and computational stop reasons are distinct |
| 3. Explicit assumptions | CLEAN | Initial state, law parameters, deterministic bit-stream algorithm and capacity limits are supplied choices |
| 4. Physical versus artifact | CLEAN | No next-event redraw at capacity; RNG counters and cut numbers are external diagnostics |
| 5. Scale | FLAG, bounded | All eight pilot trajectories hit capacity; this batch cannot support a contact-rate or mean-time claim |
| 6. Simplest explanation | CLEAN | Ninefold coherent expansion explains the stops; no dynamical obstruction is inferred |
| 7. Falsifiability | CLEAN | Wrong ticket masses, replay mismatches, lost coherent terms or unreported censoring reject the implementation |

The premortem prevented a biased retry policy and statistical overinterpretation
of censored runs. The documentation keeps those limits visible alongside the
working sampler. The flag does not require changing the certified law; it
limits what this implementation can presently measure.

## Next gate

The next useful step is an **exact compressed quantum representation**, tested
against this explicit retained-record expansion on small histories. It must
preserve native records, Born probabilities and conditional coherent maps;
replacing them with a classical charge sample would be a different model.
First establish equivalence and replay on bounded examples, then attempt
longer seeded batches. Simply raising the cap buys only a few more S events.
No compression, large statistical run, permission renewal or new physical
mechanism is implemented in this turn.
