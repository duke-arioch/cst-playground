# Bell-local star backreaction: classification and numerical gate

## Question

Can the conserved Hasse-edge decoration sector backreact on classical
sequential growth through the newborn's Bell-local star mode, repair the
transitive-percolation interval profile, and retain the continuum relation
`q=p(1-theta)=Theta(1/N)`?

## Exact classification

Write the transitive-percolation CSG weight for a precursor of cardinality
`varpi` with `m` maximal elements as `lambda_s(varpi,m)`. A direct realized-star
multiplier would have the form

```text
w(varpi,m)=F_m lambda_s(varpi,m).
```

If this is another CSG law, the diagonal cells force `t'_m=F_m s^m`. The first
off-diagonal cell, `varpi=m+1`, then forces

```text
s^(m+1)(F_(m+1)-F_m)=0.
```

For nondegenerate `s>0`, `F_m` is constant. In particular, a factor such as
`1+g c^m` is forbidden. This is stronger than a failed fit: the most direct
decoration-to-geometry coupling violates Bell/CSG before parameters are chosen.

The minimal positive survivor inserts the archive character at the latent CSG
coupling index:

```text
t_k=s^k[(1-gamma)+gamma c^k]
   =(1-gamma)s^k+gamma(sc)^k.
```

It is a two-atom moment sequence. Exact enumeration through stage seven checks
2,450 CSG sum rules and 54,723 births with zero mismatches. At stage `n`, its
transition law is sampled exactly by choosing atom `s_j` with probability
proportional to `mu_j(1+s_j)^n`, followed by an ordinary TP birth at
`p_j=s_j/(1+s_j)`. The endpoints `gamma=0,1`, and the coincident-atom case
`c=1`, are ordinary transitive percolation.

This survivor is Bell-legal and incidence conservation is untouched when the
conditional Hasse-edge decoration kernels remain normalized. It is, however,
a new nonextremal public model; a coherent archive purification has not been
proved.

## Numerical screen

At `N=1024`, the screen imposed rather than fitted

```text
q=p(1-theta)=C/N,
```

with `C in {0.5,1,1.5,2}` and
`gamma in {0,0.25,0.5,0.75,1}`. For each cell, the upper atom probability was
retuned to the four-dimensional Myrheim ordering fraction. Random thinnings to
40 and 80 elements were compared with 4D Minkowski intervals using height,
width, small-order distributions and interval abundances.

The nominal best interior cell was `C=2,gamma=1/2`, but its mean interval TV was
`0.06023`, compared with a mean ordinary-TP baseline of `0.06270`. The apparent
improvement was only `0.00247`; endpoint spread was `0.00326`, and the
Minkowski-versus-Minkowski split-sample scale was `0.01517`. It therefore failed
the prespecified gate.

A tighter two-seed validation compared that cell with both TP endpoints. The
interior improvement over the endpoint mean was `-0.00006` and `+0.00150` in
the two replicates, for a mean of `+0.00072`. Its sign was not reproducible and
it was more than an order of magnitude below reference noise. The nominal
improvement is not physical evidence.

## Conclusion

The direct star multiplier is analytically excluded. The minimal Bell-legal
latent-index coupling is mathematically consistent but does not repair the
interval-profile defect. Thus `q~1/N` survives as a decoration-density law,
not yet as a source term selecting the geometry.

The likely reason is structural. A two-atom moment law only mixes
stage-dependent random-graph-order kernels; it introduces no configuration-
sensitive mechanism that can specifically suppress excess links or build the
missing interval interiors at fixed ordering fraction.

The next discriminating gate should therefore test the geometry family before
adding more archive parameters: optimize a small positive set of genuinely
non-geometric CSG ratios `t_k` against ordering fraction and interval
abundances, with Bell causality exact by construction. If no finite positive
CSG deformation improves the interval profile reproducibly, classical CSG is
the obstruction and the backreaction must enter through a coherent/quantum
measure or a revised locality premise. If one does improve it, its coupling
pattern becomes a concrete target for derivation from the conserved incidence
sector.

## Reproducibility

- `star_backreaction_bell_classification.py/json`: exact Bell classification.
- `archive_moment_csg_screen.py/json`: 20-cell screen and controls.
- `archive_moment_csg_focused_validation.py/json`: independent focused check.

