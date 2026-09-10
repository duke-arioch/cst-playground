# db-play: discrete geometry from database tables

A throwaway instrument for one question: if you hand me a SQLite file and nothing else,
can I find a dimension and decide whether the records form something manifold-like?

Everything lives in this folder. Nothing outside it is touched.

## Run it

```bash
python run_all.py          # generates data/*.db, analyzes them, writes results/REPORT.md
python selfcheck.py        # planted-geometry checks for every estimator
python analyze.py data/shop.db --tau 10   # any SQLite file works
```

Needs numpy, scipy, matplotlib.

## Three ways a database becomes geometry

Rows are points. The schema says which points are near each other. The schema is silent
about *how* they are near, so we build three different objects and measure all of them.

1. **Reference graph.** One node per row, one edge per foreign-key reference. A junction
   table (two or more foreign keys, no timestamp) collapses into direct edges between the
   rows it joins, so `order_items` becomes order-product edges and `neighbors` becomes
   sensor-sensor edges. The **static skeleton** is the same graph with all timestamped rows
   removed: the "space" without the "events".
2. **Influence causet.** Timestamped rows are events. Two events are adjacent when a path
   of at most three hops joins them through static rows only (two readings of the same
   sensor, two orders by the same customer, two orders sharing a product). Event `e`
   precedes `f` when a chain of adjacent events runs from `e` to `f` and every hop takes at
   least `tau` time. `tau` is the one knob: how fast information moves through the schema.
   The transitive closure is a causal set.
3. **Value cloud.** The rows of one table as points in feature space, Gower distance on
   the non-key columns.

## Measures

Graph measures run on the largest component.

| measure | what it estimates | reads as |
|---|---|---|
| growth dimension | ball volume `V(r) ~ r^d`, per-node fit, median and IQR | d of a lattice; biased low by 0.2-0.4 below ~1000 nodes |
| spectral dimension | heat-kernel return probability `P(t) ~ t^(-d/2)` | plateau value and how many decades it holds; expanders have no plateau |
| Ollivier-Ricci curvature | `1 - W1(m_x, m_y)/d(x,y)` on sampled edges | 0 on a grid, negative on trees and expanders |
| vertex-link homology | Betti numbers of each vertex link in the clique complex | a closed d-manifold has every link an S^(d-1); links are computed exactly over GF(2) |
| Myrheim-Meyer `d_MM` | ordering fraction of sampled Alexandrov intervals | dimension of the Minkowski space this order could be a sprinkling of |
| midpoint scaling | halve an interval by height, volume drops by `2^d` | independent second causet estimator |
| chain scaling `d_chain` | longest chain `h ~ N^(1/d)` across intervals of many sizes | shape-free third estimator |
| dimension flow | `d_MM` as a function of interval size | the manifold signal: a plateau; shallow or random orders never settle |
| interval abundances, BD action | `N_k` and the 2d/4d Benincasa-Dowker actions | reported, not used in verdicts |
| correlation and local-PCA dimension | for value clouds | usual intrinsic-dimension estimators |

`selfcheck.py` verifies each of these on a planted geometry (Minkowski sprinklings in
2, 3, 4 dimensions against the closed-form ordering fraction, a grid, a Delaunay mesh, a
cycle, an octahedron, a tree).

## Databases

| db | schema | planted truth |
|---|---|---|
| sensor_mesh | sensors on a Delaunay mesh of the unit square, `neighbors` junction table, Poisson-timed `readings` | sensors: 2-manifold with boundary; readings: a 2+1 light cone with speed one hop per `tau` |
| sprinkle2d, sprinkle3d | `events(ts)` and a `links(cause, effect)` table holding only the Hasse links of a sprinkling into a causal diamond | causet dimension 2 and 3 |
| shop | customers, products, orders(created_at), order_items | none |
| commits | authors, commits(ts), commit_parents: 8 branches, a cross-branch merge every 9 commits | none; a braid |
| random_refs | things(ts) referencing three random other things | the anti-manifold |

## What came out

Full tables are in `results/REPORT.md`; per-database numbers in `results/*.json`.

**The planted causets are recovered from the tables alone.** The 2d sprinkling reads
`d_MM = 1.96` at the plateau with midpoint and chain estimators at 1.92. The 3d sprinkling
plateaus at 2.94. Small intervals always read low (1.5 for 2d intervals of 6-12
elements), so a single-number Myrheim-Meyer estimate is not enough; the plateau is.

**The static skeleton finds the space; the reference graph does not.** With readings
attached, the sensor graph's vertex links are cones, not circles. Strip the timestamped
rows and 93% of the vertex links are circles, the rest are the boundary: a 2-manifold
with boundary, exactly as planted. Its Ollivier-Ricci curvature is -0.07 (flat) against
-0.7 to -1.1 for the shop, commit, and random reference graphs.

**Reference graphs of real schemas are expanders.** Shop, commits, random refs and even
the Hasse diagrams of sprinklings have diameter 5-7 at 700-1500 nodes, no growth regime,
no spectral plateau, strongly negative curvature. Foreign keys alone do not make a
space; hubs (a popular product, a busy customer) make every row a few hops from every
other. Dimension lives in the causet, not in the join graph.

**A commerce database is one-dimensional.** With `tau = 0`, orders that share a customer
or a product are almost totally ordered by time: ordering fraction 0.85, `d_MM` plateau
1.18, height 418 out of 900 events. Time dominates because products are hubs. The commit
DAG is the same story (plateau 1.11) with one twist: at interval sizes of 12-48 elements
`d_MM` rises to 1.6, the eight braided branches, before falling back to 1 at scales larger
than the braid.

**Dimension depends on the signal speed.** Raising `tau` on the shop thins the order:
`d_MM` climbs from 1.2 (tau = 0) through 1.65 (10 days) to 2.4 (30 days) and 3.4 (60 days).
Past 30 days the causet is only 6-12 events deep, so those last numbers are small-interval
readings, not a plateau. The honest statement is that the effective dimension of a record
set is a function of how fast influence propagates through its schema, and there is no
schema-intrinsic answer.

**The recorded light cone is not the light cone.** The sensor readings were planted as a
2+1 causet, and the recorded causet reads only 2.0-2.2 with no plateau. The experiment in
`experiments/sensor_cone.py` explains it: the influence rule relates two readings only when
a chain of actual readings carries the signal, and that keeps 45% of the relations of the
ideal cone (the rule "f is after e whenever the signal could have arrived"). On the same
readings the ideal cone plateaus at 2.95 and a Poisson sprinkling into the same slab at
2.92. The recorded causet's `d_MM` keeps rising with interval size (2.56 at 192-400
elements in the denser variant), so it is approaching 3 from below, as a first-passage
cone should: the thinned interior looks chain-like at small scales and Minkowski-like only
coarsely. A database witnesses the signals that were logged, not the ones that could have
been.

**Random references are refused a dimension, for the right reason.** Two estimators agree
at 1.9 on the random-reference causet, which would have passed a naive test. Its dimension
flow never plateaus (1.0, 1.6, 2.3 and then no larger intervals exist at height 14). A
random order is too shallow to have a dimension, and the flow says so.

## Caveats

- Growth dimension is biased low at these sizes (1.6-1.7 on planted 2d graphs of 400-900
  nodes). The Delaunay reference converges to 1.96 at 1000 nodes.
- The spectral plateau detector under-reads by ~0.2 and needs about a decade of plateau to
  be trusted; at 350 nodes the mesh holds one for 0.7 decades.
- Vertex-link homology is exact but only meaningful when the clique complex is the
  intended triangulation. On a square grid it is not (plaquettes are holes), on a Delaunay
  mesh it is.
- The influence rule (three hops through static rows, one hop per `tau`) is a choice.
  Other choices give other causets. The rule is the physics you impose on the schema.
- All timestamps are taken as-is; `tau` is in the same units.

## Point it at a real database

`analyze.py` reads any SQLite file. Foreign keys come from `PRAGMA foreign_key_list`,
with a `<thing>_id -> things.id` fallback. A column named like `ts`, `created_at`, `date`,
or declared with a DATE/TIME type is the timestamp. ISO strings and epoch numbers both
work. Expect the reference graph to be an expander and the causet to be near 1 at
`tau = 0`; the sweep over `tau` is where a real schema's structure shows.

## Files

`schema.py` loads a database into a row graph. `geometries.py` builds the graph, causet and
cloud. `measures_graph.py`, `measures_causet.py`, `measures_cloud.py` and `topology.py`
hold the estimators. `make_dbs.py` plants the databases. `analyze.py` is the CLI,
`run_all.py` the full pipeline and report writer, `selfcheck.py` the estimator checks,
`experiments/sensor_cone.py` the recorded-versus-ideal comparison.

## Working backwards (later sessions)

`fixedpoint/` tests whether a growth law is a thinning fixed point, thin(Law_N) = Law_{N/k}
on non-pairwise order observables, with the repo's own generators; `fixedpoint/PREMORTEMS.md`
holds the premortem log for every consequential step. `coarse/` computes the decoherence
functional of coarse (vertex-deleted) sectors of the decorated Rideout-Sorkin process with
the repo's exact engine; results and reading in `coarse/RESULTS.md`.
