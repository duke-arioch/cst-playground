# The minimal cylinder law is a nontrivial but Abelian boundary martingale

## All-stage identification: one guard is required

The finite census showed that the three varying transaction coordinates

```text
b = other completion included
d = dependency-core increase
i = source-core intersection size
```

select precisely the two old ideals `7` and `15`.  The attempt to promote that
statement directly to an all-stage theorem exposed one missing logical guard:

```text
c = marked completion lies in the precursor.
```

`c` was true for every readable occurrence in the finite census, so including
it changes neither the 12/20 class counts nor any coefficient.  It is still
needed in the theorem, because a future incidence-span read might omit the
marked completion while sharing `(b,d,i)`.

With `c=1`, the proof is immediate from the `K2,2` archive and dependency
closure:

1. Completion `2` brings its ancestors `0,1` into every ideal.
2. `b=0,i=3` fixes the source-core part to `{0,1,2}`.
3. `b=1,i=4` fixes it to `{0,1,2,3}`.
4. `d=1` means no retained dependency, excluding precursor events outside the
   source core.

Thus the guarded ports force supports `7` and `15` at every stage.  The honest
minimal interface is three varying coordinates plus a Boolean domain guard.

## Exact martingale

Let `W_-` and `W_+` be the fixed unnormalized CSG weights of supports `7` and
`15`, and let

```text
Z_n = lambda(n,0) = sum_k C(n,k) t_k.
```

The cylinder increment is

```text
Delta M = +Z_4/W_-  on support 7
          -Z_4/W_+  on support 15
           0        otherwise.
```

Since `p_n(S_±)=W_±/Z_n`, its conditional mean is zero at every parent.
The predictable variance rate is shape-independent:

```text
E[(Delta M_n)^2 | history]
= Z_4^2 (1/W_- + 1/W_+) / lambda(n,0).
```

The CSG normalization identity was machine-checked on all 49 canonical parents
through stage six for each of the five CSG controls.

## Does the martingale persist or freeze?

Its limiting variance is

```text
Var(M_infinity)
= Z_4^2 (1/W_- + 1/W_+)
  sum_{n=4}^infinity 1/lambda(n,0).
```

For transitive percolation, `t_k=t^k` and `lambda(n,0)=(1+t)^n`, giving

```text
Var(M_infinity) = (1+t)^4/t^3.
```

| `t` | stage-4 variance | through parent stage 7 | remaining tail | limiting variance |
|---:|---:|---:|---:|---:|
| `1/2` | `27/2` | `65/2` | `8` | `81/2` |
| `1` | `8` | `15` | `1` | `16` |
| `2` | `27/4` | `10` | `1/8` | `81/8` |

More generally, if any nonnegative coupling `t_k>0` with `k>=2`, then
`lambda(n,0)` grows at least as `C(n,k)t_k`, and the variance series converges.
Every strictly positive CSG law therefore produces an `L2`-bounded martingale
with a finite, nonzero limiting variance.  It does not disappear, but its new
bulk fluctuations become summable: the archive freezes into a nondegenerate
boundary random variable.

The exceptional slow-growth cases are classified cleanly.  With only `t_0`
and `t_1>0`, the variance diverges logarithmically; with only `t_0`, it diverges
linearly.

## Noncommutativity gate

Allow the two active archive increments to be arbitrary operators `K_-` and
`K_+`.  Exact conditional completeness requires

```text
p_- K_- + p_+ K_+ = 0.
```

Both probabilities are positive, so

```text
K_+ = -(p_-/p_+) K_-.
```

Bell causality makes this ratio spectator-independent.  Therefore

```text
[K_-,K_+] = 0.
```

The result is not a limitation of the chosen qutrit matrix or a failed
parameter search.  Two active channels plus operator completeness have only
one operator direction.  The unique extension remains in `span{I,A}` and is
an Abelian process.

## Conclusion

The minimal construction is real and mathematically clean:

```text
decorated CST escape from scalar inertness       YES
Bell-causal conserved archive observable         YES
nontrivial limiting boundary memory              YES
persistent bulk fluctuation for positive CSG     NO
noncommutative quantum dynamics                  NO.
```

It is best understood as a classical martingale recorded in an archive, not
yet as quantum gravity.  This is useful narrowing rather than failure: the
precise obstruction is now two-channel operator completeness.

## Next structural gate

Noncommutativity requires at least a two-dimensional operator solution space.
The minimal honest possibilities are:

1. activate a third Bell-local cylinder channel, allowing
   `p_1K_1+p_2K_2+p_3K_3=0` with two independent, potentially noncommuting
   operators; or
2. derive a state-dependent transport that conjugates the single generator
   along the archive, rather than postulating an external frame.

The first option has now been tested.  Restoring the symmetric second completion
register supplies support `11`, giving the intrinsic read triangle `7,11,15`.
Its operator nullspace is two-dimensional and admits a positive,
exchange-covariant Weyl-qutrit realization generating `M3`.  A commuting
control passes the same cylinder gates, however, so noncommutativity is
permitted rather than selected.  The next test must couple this triangle to the
independently derived support-Weyl transport and its interchanger squares.

Machine-readable output: `completion_location_cylinder_martingale_gate.json`.
