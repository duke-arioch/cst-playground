# A universal relative access-port operator compresses the response law

## Question

Although the dependency-closed access core is not an autonomous Markov state,
can the archive response still factor into a universal operator attached to a
local core-update morphism, with the scalar CST law carrying the surrounding
geometry?

Two architectures were tested:

```text
additive coefficient   F_e = p_e I + epsilon u_mu A
relative operator      F_e = p_e [I + epsilon u_mu A].
```

For each morphism class `mu`, every occurrence was required to share the same
`u_mu`.  Exact conditional completeness, component-potential integrability and
the original `(+1,-1)` seed response were imposed for all readable transitions
through stage six.

## Canonical update data

There are 282 readable transition occurrences and 143 distinct absolute
source-core/target-core edges.  For every occurrence:

```text
source-core embeddings                 1
target-core embeddings                 1
compatible source-to-target inclusion  1.
```

Thus precursor/core intersections and retained unread dependencies define an
unambiguous update morphism; no embedding choice enters the classification.

The smallest predeclared dictionary is the **logical access port**.  It records

- whether the precursor contains the marked and other completion events;
- the increase in dependency-core size;
- how many unread dependencies are retained;
- how the precursor intersects the old access core;
- the archive-relative categories of that intersection and the retained
  dependencies.

It does not contain the absolute source core, the absolute target core, the CSG
precursor pair `(rho,m)`, or the full environmental shell.

## Architecture decision

The additive convention fails for every compressed dictionary.  It even fails
when `u` is indexed by the absolute source-core/target-core edge.  Only the
282-variable transition-identity control passes, recovering the expected 66
physical response directions.

The reason is parent normalization: occurrences of the same core edge may have
different normalized scalar probabilities `p_e`.  Their additive coefficients
therefore cannot be universal.

The relative convention passes for every morphism dictionary and all six
baselines:

| morphism dictionary | classes | remaining `u` dimensions |
|---|---:|---:|
| logical access port | 28 | 8 for symmetric controls; 6 for generic CSG |
| port plus `(rho,m)` | 36 | 10 |
| causal dependency morphism | 93 | 28 |
| source-aware morphism | 141 | 65 |
| absolute core-edge control | 143 | 66 |
| transition identity | 282 | 66 |

The smallest dictionary compresses 282 response occurrences to 28 port types,
and compresses the 66 occurrence-level response freedoms to six for a generic
positive CSG law.

## Interpretation

Normalization has selected the viable architecture:

```text
F_e = p_e [I + epsilon u_mu(e) A],
sum_e p_e u_mu(e) = 0.
```

The scalar CST probability contains parent normalization and environmental
geometry.  The dimensionless operator `u_mu A` depends only on the logical
access port: how the growth event reads the core and which causal dependencies
its update retains.

At the original parent this reproduces the read-incidence instrument because
`u_mu=g_e/p_e`; the fixed physical baseline determines those seed port values.
The six baselines in the scan are alternative laws, so equality of numerical
`u` values between different baselines was not assumed.

This is a genuine compression result and a modification of the earlier picture:
the fundamental decoration does not add a baseline-independent probability
increment.  It supplies a relative operator-valued modulation of the scalar
growth probability.

It still does not finish the dynamics.  Once the seed is fixed, six generic or
eight symmetric port-coupling directions remain.  Overall amplitude and sign
also remain physical choices until positivity/state conditions are imposed.

## Next gate

Systematically ablate the fields of the 28-class logical-port signature and
find the minimal sufficient interface.  This will determine which distinctions
are genuinely required—completion inclusion, dependency retention, core
intersection, or archive-relative category.

After that minimal interface is fixed, expose an exact basis for the remaining
six-dimensional generic coefficient space and apply composition, positivity
and state/boundary conditions to those six directions rather than returning to
hundreds of transition coefficients.

Machine-readable output:
`completion_location_access_morphism_factorization_gate.json`.

