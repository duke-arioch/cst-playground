# Handoff: the marked-core regroup

We froze the current proposal instead of adding another mechanism.

## Candidate architecture

A transition reads a **marked precursor core plus its cut-boundary incidence
register**.  Neutral external data is a true spectator and tensors out;
nonneutral external cycle flow becomes boundary data and induces chart transport.
Each core type carries a covariant normalized CP instrument.  The tested
singleton/pair theta cores carry the Hesse instruments, including the local
\(\pi/3\) Bargmann phase.

The provisional axioms are covariance, incidence-sector preservation,
register-aware locality, CP/normalization, durable records, overlap sewing,
register-aware ratio Bell causality, and stochastic consistency.

## New theorem and exact test

Once the operator instrument for each read-core type is fixed, scalar ratio Bell
causality has the normal form below whenever the comparison web is connected and
its Bell rectangles generate the cycle space:

\[
a_e(X)=g(X)f([R_X(e)]).
\]

The parent factor \(g(X)\) cancels under conditional normalization.  Bell
causality therefore removes spectator dependence but leaves relative core-type
couplings.

An exact rational-rank census on a complete finite comparison web with five
parents and four read types gives Bell
rank \(12\), nullity \(8=5+4-1\), exactly the parent-plus-read normal-form
dimension.  Modding out the parent gauge leaves three relative read rates.

Two older finite decorated-web controls were rerun.  `bc_normalform.py` again
passes its exact finite shadow: Bell-null dimension \(467\) equals the
parent-gauge plus full-read-class dimension.  But the more restrictive product
ansatz in `bc_moduli.py` fails decisively: the covariant Bell space has dimension
\(306\), versus rank \(17\) for stage + precursor + link-decoration + register-
coboundary factors.  So we cannot honestly compress \(f(r)\) to a few constants
without a new argument.

For the actual Hesse singleton/pair instruments, both endpoints are normalized
CP instruments, so convexity certifies the entire mixture interval
\(0\leq\lambda\leq1\).  The earlier eleven-point numerical scan is consistent
with this analytic statement.  Thus the singleton/pair rate is genuinely
unselected by locality, covariance, incidence conservation, Bell causality, CP,
or per-parent normalization.

## Interpretation

This is progress, but not unique dynamics.  The Hesse work supplies local
quantum operators; it does not determine how abundant each core type is.  That
is analogous to the surviving coupling freedom in classical sequential growth.

The next nonredundant gate is **arbitrary-causet overlap sewing**: enumerate
core-changing growth diamonds, convert path consistency into equations on
\(f(r)\), and measure the dimension of the positive solution cone.

- Cone collapses to one ray: relative dynamics is selected.
- Cone has positive dimension: couplings are genuine theory parameters unless a
  new physical principle or continuum fixed point selects them.
- No positive solution: the marked-core architecture fails globally.

Important scope limits: the scalar theorem assumes the core CP instruments are
already fixed, and the finite rank certificate is comparison-complete rather
than an arbitrary-causet overlap census.  Bell causality does not classify the
instruments' internal operator form.
