# The causal access core is an open subsystem, not an autonomous Markov state

## Question

Does the 117-component dependency-closed access core carry an autonomous
growth law after the surrounding unread causet geometry is discarded?

For each of the 49 nonterminal canonical marked causets, the scalar baseline
probabilities were aggregated by target access-core component.  Two exact
notions were tested:

```text
strong lumpability     includes unread self/no-op probability
jump lumpability       conditions on the next readable core update.
```

If only the first failed, unread geometry would merely control a waiting time.
Failure of the jump chain means it also changes which core updates occur.

## Result

Both notions fail for every one of the six baselines.  The access-core-only
partition has 16 blocks among the nonterminal states; three contain multiple
states and supply 345 exact pair comparisons.  None of those three blocks is
strongly or jump-chain lumpable.

Natural environment augmentations do not repair the projection:

| proposed state | blocks | nontrivial blocks | compared pairs | strong passes | jump passes |
|---|---:|---:|---:|---:|---:|
| access core | 16 | 3 | 345 | 0 | 0 |
| core + raw stage | 20 | 4 | 228 | 0 | 0 |
| core + unread populations | 25 | 6 | 103 | 0 | 0 |
| core + small causal-shell tuple | 47 | 1 | 3 | 0 | 0 |

The coverage columns matter: the last failure is not a vacuous singleton
partition.  Three distinct states still share the same detailed tested shell
profile, and their transition measures differ.

For the uniform baseline, a same-core, same-stage pair already has jump-chain
total variation `1/2`.  Even the residual pair sharing the local causal-shell
profile has jump variation `1/4`.  The witnesses assign nonzero probability to
different target components, so the obstruction is target availability and
relative update weight, not only normalization or waiting time.

The same pass/fail ledger occurs for uniform support, three
transitive-percolation controls and two generic positive CSG laws.

## Minimal probabilistic refinement

Starting from the access-core partition, exact strong and jump-chain partition
refinement stabilizes after two iterations.  In both cases it gives

```text
nonterminal states                         49
refined nonterminal blocks                 49
access components split                    16
largest number of subblocks in one core    27.
```

Thus no two nonterminal causets remain dynamically equivalent at this horizon.
The finite boundary may over-resolve terminal distinctions, but the direct
same-stage witnesses reject autonomy before that refinement is invoked.

## Interpretation

The access core remains physically meaningful: it is the exact state on which
read-local archive potentials may vary.  It is not a sufficient state for the
growth dynamics.  Unread surrounding geometry determines which dependencies
can be incorporated into the next readable operation and therefore changes
the distribution of target access cores.

The database analogy is sharpened rather than rejected:

```text
access core        dependency-compacted archive log
unread geometry    environment / available dependency graph
readable birth     transaction consuming part of that environment
full causet        complete Markov state.
```

This does not restore the S&S inertness result.  Nonzero register-aware
backreaction remains kinematically and harmonically consistent on the full
decorated causet.  What fails is the stronger hope that its read-local subsystem
can be evolved without the rest of the causet.

## Next direction

Further state lumping is not justified: the exact refinement has already
returned the full nonterminal causet state.  The useful next compression target
is the transition law rather than the state.

Classify each readable birth as an **access-core update morphism**: source core,
precursor intersection with that core, retained unread dependencies, and target
core.  Then test whether the archive response factors into a universal operator
depending on this morphism while the scalar CSG weight carries the surrounding
geometry.  Such a factorization could compress the proliferating causal
coefficients without incorrectly demanding autonomous core dynamics.

Machine-readable output:
`completion_location_access_core_lumpability_gate.json`.

