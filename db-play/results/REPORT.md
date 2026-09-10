# db-play results

Every database was loaded from its SQLite file with no knowledge of how it was generated.
Junction tables collapse into edges. Timestamped rows become events of the influence causet.

## Graph geometries

d_growth is biased low by 0.2-0.4 at these sizes (selfcheck.py). d_spectral is the post-peak plateau; '-' means no plateau held for 0.7 decades, the expander signature. Vertex link S1 means locally a 2-manifold.

| db | graph | nodes | edges | diameter | d_growth (iqr, radii) | d_spectral (decades) | Ollivier-Ricci | dominant vertex link | expected |
|---|---|---|---|---|---|---|---|---|---|
| sensor_mesh | reference_graph | 1400/1400 | 2080 | 16 | 2.84 (0.40, 6) | - | -0.29 | ball 88% @2 | sensors: 2-manifold with boundary; readings causet: 2+1 = 3 |
| sensor_mesh | static_skeleton | 350/350 | 1030 | 14 | 1.66 (0.19, 4) | 1.82 (0.7) | -0.07 | S1 93% @1 | sensors: 2-manifold with boundary; readings causet: 2+1 = 3 |
| sensor_mesh | hasse_graph | 1050/1050 | 3200 | 16 | 2.20 (0.31, 5) | - | - | other 95% @1 | sensors: 2-manifold with boundary; readings causet: 2+1 = 3 |
| sprinkle2d | reference_graph | 700/700 | 3476 | 6 | 2.94 (0.21, 3) | - | -0.73 | other 100% @1 | causet: 2 (Minkowski diamond) |
| sprinkle2d | hasse_graph | 700/700 | 3476 | 6 | 2.94 (0.21, 3) | - | - | other 100% @1 | causet: 2 (Minkowski diamond) |
| sprinkle3d | reference_graph | 699/700 | 9115 | 5 | - (-, 0) | - | -0.38 | too_big 100% @2 | causet: 3 (Minkowski diamond) |
| sprinkle3d | hasse_graph | 699/700 | 9115 | 5 | - (-, 0) | - | - | too_big 100% @2 | causet: 3 (Minkowski diamond) |
| shop | reference_graph | 1443/1550 | 2716 | 12 | 2.72 (1.59, 3) | - | -0.76 | other 61% @1 | unknown (no planted geometry) |
| shop | hasse_graph | 900/900 | 1222 | 22 | 2.03 (0.21, 7) | - | - | ball 90% @2 | unknown (no planted geometry) |
| commits | reference_graph | 912/912 | 1882 | 5 | 3.67 (0.22, 3) | - | -0.82 | too_big 100% @2 | unknown; 8 braided branches suggest 1 < d < 2 at small scale |
| commits | hasse_graph | 900/900 | 1509 | 68 | 1.74 (0.17, 10) | 0.84 (1.4) | - | other 86% @1 | unknown; 8 braided branches suggest 1 < d < 2 at small scale |
| random_refs | reference_graph | 800/800 | 2392 | 6 | 2.93 (0.15, 3) | - | -1.13 | other 100% @1 | no manifold; expander-like, dimension diverges |
| random_refs | hasse_graph | 800/800 | 2248 | 7 | 2.86 (0.16, 3) | - | - | other 100% @1 | no manifold; expander-like, dimension diverges |

## Influence causets

d_MM is the Myrheim-Meyer estimate over sampled intervals (>= 16 elements), d_midpoint the midpoint-scaling estimate, d_chain from longest-chain scaling h ~ N^(1/d). The flow column is d_MM by interval size; a plateau is the manifold signal, and small intervals always read low.

| db | events | relations | ordering fraction | d_MM (iqr) | d_midpoint | d_chain | plateau | flow by interval size | height | links/relations | N_0..N_3 | S_BD2/N | S_BD4/N |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| sensor_mesh | 1050 | 22215 | 0.040 | 2.01 (0.29) | 2.09 | 3.39 | - | 6-12:1.49 12-24:1.87 24-48:2.23 | 8 | 0.144 | [3200, 3042, 3177, 2693] | 0.88 | -6.31 |
| sprinkle2d | 700 | 129173 | 0.528 | 1.92 (0.15) | 1.92 | 1.92 | 1.96 | 6-12:1.47 12-24:1.68 24-48:1.86 48-96:1.90 96-192:1.96 192-400:1.97 400-1000:1.95 | 53 | 0.027 | [3476, 2900, 2668, 2430] | 0.03 | 0.18 |
| sprinkle3d | 700 | 61118 | 0.250 | 2.66 (0.37) | 2.75 | 3.07 | 2.94 | 6-12:1.81 12-24:2.28 24-48:2.62 48-96:2.77 96-192:2.86 192-400:2.94 400-1000:2.94 | 15 | 0.149 | [9115, 4911, 3438, 2867] | -13.61 | 8.66 |
| shop | 900 | 345687 | 0.854 | 1.19 (0.06) | 1.12 | 1.17 | 1.18 | 6-12:1.00 12-24:1.08 24-48:1.17 48-96:1.25 96-192:1.24 192-400:1.19 400-1000:1.17 | 418 | 0.004 | [1222, 1448, 1557, 1585] | 2.52 | 0.87 |
| commits | 900 | 393152 | 0.972 | 1.14 (0.20) | 1.10 | 1.35 | 1.11 | 6-12:1.08 12-24:1.53 24-48:1.60 48-96:1.45 96-192:1.25 192-400:1.14 400-1000:1.07 | 269 | 0.004 | [1509, 2030, 2261, 2143] | 3.29 | -2.49 |
| random_refs | 800 | 23703 | 0.074 | 1.92 (0.29) | 1.85 | 2.25 | - | 6-12:1.00 12-24:1.61 24-48:2.26 | 14 | 0.095 | [2248, 3490, 4007, 3804] | 5.62 | -7.59 |

## Sensor mesh: recorded chain vs ideal light cone vs sprinkling

Same mesh (200 sensors, 8 readings each, tau=0.05, light speed 0.73, slab height T=1.20). The recorded causet only relates two readings when a chain of *actual* readings carries the signal; the ideal cone relates them whenever the signal *could* have arrived.

| causet | relations | ordering fraction | d_MM | d_midpoint | d_chain | plateau | flow | height |
|---|---|---|---|---|---|---|---|---|
| recorded | 344772 | 0.270 | 2.06 | 2.07 | 2.92 | - | 6-12:1.24 12-24:1.57 24-48:1.87 48-96:2.09 96-192:2.38 192-400:2.56 | 20 |
| ideal | 768328 | 0.601 | 2.77 | 2.91 | 2.87 | - | 6-12:1.73 12-24:2.27 24-48:2.68 48-96:2.84 96-192:2.93 192-400:2.95 400-1000:2.65 | 30 |
| sprinkle | 311073 | 0.243 | 2.61 | 2.70 | 2.95 | 2.86 | 6-12:1.79 12-24:2.26 24-48:2.51 48-96:2.67 96-192:2.81 192-400:2.92 | 18 |

The recorded causet keeps 45% of the ideal relations.

## Value clouds (rows of one table as points)

| db | table | rows | columns | d_correlation | d_local_pca | d_growth (kNN graph) | d_spectral (kNN graph) |
|---|---|---|---|---|---|---|---|
| sensor_mesh | sensors | 350 | x, y, kind | 3.14 | 2.00 | 1.04 | 1.18 |
| shop | customers | 250 | age, lat, lon, name, segment | 4.70 | 3.00 | - | 2.46 |
| shop | products | 400 | price, weight, sku, category | 6.00 | 2.00 | 1.36 | 1.32 |
| random_refs | things | 800 | weight, colour | 1.21 | 1.00 | 0.95 | 0.93 |

## Signal latency sweep

The influence causet needs a hop to take at least tau. Larger tau thins the order.

### sensor_mesh

| tau | relations | ordering fraction | d_MM | d_midpoint | height |
|---|---|---|---|---|---|
| 0.0 | 89744 | 0.163 | 1.47 | 1.44 | 35 |
| 0.02 | 45184 | 0.082 | 1.75 | 1.77 | 15 |
| 0.05 | 22215 | 0.040 | 2.01 | 2.09 | 8 |
| 0.1 | 10061 | 0.018 | 1.82 | 2.00 | 5 |
| 0.2 | 3266 | 0.006 | - | - | 3 |
| 0.4 | 158 | 0.000 | - | - | 2 |

### shop

| tau | relations | ordering fraction | d_MM | d_midpoint | height |
|---|---|---|---|---|---|
| 0.0 | 345687 | 0.854 | 1.19 | 1.12 | 418 |
| 1 | 340792 | 0.842 | 1.25 | 1.16 | 194 |
| 3 | 331834 | 0.820 | 1.34 | 1.24 | 96 |
| 10 | 304516 | 0.753 | 1.65 | 1.55 | 34 |
| 30 | 237312 | 0.587 | 2.39 | 2.70 | 12 |
| 60 | 158480 | 0.392 | 3.43 | 4.52 | 6 |

## Verdicts

### sensor_mesh

```
sensors(350 rows) fks: -
neighbors(1030 rows) [junction] fks: b->sensors.id, a->sensors.id
readings(1050 rows) ts=ts fks: sensor_id->sensors.id
```
- **reference_graph**: d_growth=2.84 (iqr 0.40, 6 radii); no spectral plateau (peak 3.1, expander-like); Ollivier-Ricci=-0.29; vertex links do not look like spheres -> not locally manifold
- **static_skeleton**: d_growth=1.66 (iqr 0.19, 4 radii); d_spectral=1.82 (plateau 0.7 decades); Ollivier-Ricci=-0.07; vertex links 93% S1 at scale 1 -> locally a 2-manifold
- **influence_causet**: d_MM=2.01 (iqr 0.29); d_midpoint=2.09; d_chain=3.39; height=8, links/relations=0.144; d_MM by interval size [6-12:1.49 12-24:1.87 24-48:2.23] never plateaus (still 2.23 at the largest, height 8) -> too shallow or too random to have a dimension
- **hasse_graph**: d_growth=2.20 (iqr 0.31, 5 radii); no spectral plateau (peak 3.4, expander-like); vertex links do not look like spheres -> not locally manifold

### sprinkle2d

```
events(700 rows) ts=ts fks: -
links(3476 rows) [junction] fks: effect_id->events.id, cause_id->events.id
```
- **reference_graph**: no growth regime (diameter 6, small-world); no spectral plateau (peak 5.4, expander-like); Ollivier-Ricci=-0.73; vertex links do not look like spheres -> not locally manifold
- **influence_causet**: d_MM=1.92 (iqr 0.15); d_midpoint=1.92; d_chain=1.92; height=53, links/relations=0.027; d_MM plateaus at 1.96 [6-12:1.47 12-24:1.68 24-48:1.86 48-96:1.90 96-192:1.96 192-400:1.97 400-1000:1.95] and midpoint/chain agree -> consistent with a 2.0-dim manifold-like order
- **hasse_graph**: no growth regime (diameter 6, small-world); no spectral plateau (peak 5.4, expander-like); vertex links do not look like spheres -> not locally manifold

### sprinkle3d

```
events(700 rows) ts=ts fks: -
links(9115 rows) [junction] fks: effect_id->events.id, cause_id->events.id
```
- **reference_graph**: no growth regime (diameter 5, small-world); no spectral plateau (peak 7.2, expander-like); Ollivier-Ricci=-0.38; vertex links do not look like spheres -> not locally manifold
- **influence_causet**: d_MM=2.66 (iqr 0.37); d_midpoint=2.75; d_chain=3.07; height=15, links/relations=0.149; d_MM plateaus at 2.94 [6-12:1.81 12-24:2.28 24-48:2.62 48-96:2.77 96-192:2.86 192-400:2.94 400-1000:2.94] and midpoint/chain agree -> consistent with a 2.9-dim manifold-like order
- **hasse_graph**: no growth regime (diameter 5, small-world); no spectral plateau (peak 7.2, expander-like); vertex links do not look like spheres -> not locally manifold

### shop

```
customers(250 rows) fks: -
products(400 rows) fks: -
orders(900 rows) ts=created_at fks: customer_id->customers.id
order_items(1816 rows) [junction] fks: product_id->products.id, order_id->orders.id
```
- **reference_graph**: no growth regime (diameter 12, small-world); no spectral plateau (peak 4.7, expander-like); Ollivier-Ricci=-0.76; vertex links do not look like spheres -> not locally manifold
- **influence_causet**: d_MM=1.19 (iqr 0.06); d_midpoint=1.12; d_chain=1.17; height=418, links/relations=0.004; d_MM plateaus at 1.18 [6-12:1.00 12-24:1.08 24-48:1.17 48-96:1.25 96-192:1.24 192-400:1.19 400-1000:1.17] and midpoint/chain agree -> consistent with a 1.2-dim manifold-like order
- **hasse_graph**: d_growth=2.03 (iqr 0.21, 7 radii); no spectral plateau (peak 3.1, expander-like); vertex links do not look like spheres -> not locally manifold

### commits

```
authors(12 rows) fks: -
commits(900 rows) ts=ts fks: author_id->authors.id
commit_parents(982 rows) [junction] fks: parent_id->commits.id, child_id->commits.id
```
- **reference_graph**: no growth regime (diameter 5, small-world); no spectral plateau (peak 6.0, expander-like); Ollivier-Ricci=-0.82; vertex links do not look like spheres -> not locally manifold
- **influence_causet**: d_MM=1.14 (iqr 0.20); d_midpoint=1.10; d_chain=1.35; height=269, links/relations=0.004; d_MM plateaus at 1.11 [6-12:1.08 12-24:1.53 24-48:1.60 48-96:1.45 96-192:1.25 192-400:1.14 400-1000:1.07] and midpoint/chain agree -> consistent with a 1.1-dim manifold-like order
- **hasse_graph**: d_growth=1.74 (iqr 0.17, 10 radii); d_spectral=0.84 (plateau 1.4 decades); vertex links do not look like spheres -> not locally manifold

### random_refs

```
things(800 rows) ts=ts fks: -
refs(2398 rows) [junction] fks: dst_id->things.id, src_id->things.id
```
- **reference_graph**: no growth regime (diameter 6, small-world); no spectral plateau (peak 5.8, expander-like); Ollivier-Ricci=-1.13; vertex links do not look like spheres -> not locally manifold
- **influence_causet**: d_MM=1.92 (iqr 0.29); d_midpoint=1.85; d_chain=2.25; height=14, links/relations=0.095; d_MM by interval size [6-12:1.00 12-24:1.61 24-48:2.26] never plateaus (still 2.26 at the largest, height 14) -> too shallow or too random to have a dimension
- **hasse_graph**: no growth regime (diameter 7, small-world); no spectral plateau (peak 5.7, expander-like); vertex links do not look like spheres -> not locally manifold

![graph dimensions](graph_dimensions.png)

![tau sweep](tau_sweep.png)
