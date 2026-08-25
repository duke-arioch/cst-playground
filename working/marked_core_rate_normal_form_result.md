# Marked-core scalar rate normal form

## Verdict

On a complete parent-by-read comparison web, the finite exact test verifies the
scalar normal form

\[
a_e(X)=g(X)\,f([R_X(e)]).
\]

Register-aware ratio Bell causality removes spectator dependence from relative
rates, but it leaves one positive coupling for each marked read-core class.  A
common parent factor (g(X)) cancels after conditional normalization.

For 5 spectator-related parents and 4 read classes, the
exact Bell matrix has rank 12 and nullity 8.  This equals
(5+4-1), precisely the dimension of parent potentials
plus read-class potentials modulo one shared gauge.  After quotienting the
parent gauge, 3 independent read-rate ratios remain.

## Hesse consequence

The existing singleton/pair certificate supplies two normalized, covariant CP
instruments.  Both endpoints are positive, so convexity proves that every

\[
\lambda\,\mathcal I_{\rm singleton}
+(1-\lambda)\,\mathcal I_{\rm pair},
\qquad 0\leq\lambda\leq1,
\]

is CP and normalized.  The eleven numerical checkpoints span the full interval;
their smallest complement eigenvalue is -4.582e-16.  The neutral
spectator-ratio residual remains
1.665e-16.

Thus Bell causality, covariance, incidence preservation, CP, and normalization
do **not** choose the singleton/pair abundance.  The surviving (\lambda) is a
real dynamical coupling, not a flaw in the Hesse operator construction.

## Independent decorated-web controls

The pre-existing full decorated event-web scripts were rerun as a separate
control.  `bc_normalform.py` passes: on its finite Z4 web, all 1,159 event
weights have Bell-null dimension 467, exactly the parent-gauge plus 421-read-
class dimension.  Bell comparisons against the gregarious event already force
that result.

The stronger attempted reduction in `bc_moduli.py` is rejected: after imposing
covariance, its Bell-compatible marginal has dimension 306, while the proposed
small product ansatz (stage + precursor topology + per-link decoration + one
register coboundary) has rank only 17.  The gap is far too large to be a rank-
tolerance effect.  Therefore (f(r)) must presently be treated as a general
read-class coupling, not assumed to factor into a few microscopic constants.

## Scope

This is a theorem about scalar occurrence rates once the operator-valued core
instruments are fixed and the available Bell rectangles generate the comparison
web's cycle space.  It does not classify those internal CP maps.  A sparse web
can retain untested cycle holonomies.  The only currently identified constraint
that could remove those holonomies or further reduce the rate cone without
adding phenomenological input is nontrivial overlap sewing between different
core shapes on arbitrary causal sets.

## Reproduction

```powershell
python working/marked_core_rate_normal_form.py
```
