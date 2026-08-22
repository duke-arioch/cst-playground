# Legal second-top growth: result

## Question

Start from the completed three-branch theta causet and append a second maximal
future element above the same three middle elements. Unlike the previously
rejected `K_(2,3) -> K_(2,4)` move, this is legal sequential growth: no new
event is inserted into an existing event's past.

Does covariance plus exact inheritance of the old theta instrument determine
the new cycle-memory carrier?

## Geometry and static memory

The old undirected Hasse graph is `K_(2,3)` and the new one is `K_(3,3)`. The
new top is incomparable with the old top, and

```text
dim H1: 2 -> 4  over Z3.
```

The causal automorphism group is `S3 x S2`: `S3` permutes the three middle
events and `S2` exchanges the two tops. All 12 automorphisms induce distinct
matrices on `H1`.

At a fixed `K_(3,3)` geometry, the six off-diagonal products of the two theta
character triangles form a faithful affine character carrier. It has affine
rank four and scalar joint commutant. An exhaustive classification of all 81
valid affine lifts of the group generators finds no covariant five-point union
with affine rank four. Thus `M6` is the static minimum **within the
diagonal-character/permutation class**.

## Growth-inheritance gate

Static minimality is not enough. The completed theta theory already has a
physical `M3` phase-frame POVM, so a legal growth map must recover that POVM as
an exact marginal.

The full space of `S3`-equivariant isometries `M3 -> M6` has three real
parameters after irrelevant overall phase is removed: one trivial channel and
two copies of the standard channel. A deterministic global optimization over
this complete family, followed by an independent least-squares solve, gives

```text
best maximum matrix-entry residual = 0.055555555568  ~= 1/18
least-squares residual norm         = 0.408248290464  ~= 1/sqrt(6)
embedding isometry residual         = 1.11e-15
```

The failure is therefore in POVM inheritance, not normalization. This expands
and corrects the preliminary top-swap-even scan; a single growth history need
not itself be top-swap invariant.

## Passing construction

The full product of the two theta triangles is `M3 tensor M3 = M9`. Embed the
old memory as the first qutrit and initialize the newborn-top factor in the
uniform state. The swapped embedding represents the alternative history in
which the top labels are exchanged.

For `lambda = 0, 1/4, 1/2, 3/4, 1`, the rectangular Kraus family is isometric
to at worst `2.22e-15`, and its old-top marginal equals the original theta POVM
to at worst `1.25e-16`. The tensor-factor calculation makes the marginal
identity algebraic for the whole affine `lambda` family; the five rows are its
numerical audit.

## What is new

This cleanly separates two notions of minimality:

- **Static minimality:** the smallest carrier realizing the symmetry and
  holonomy of one completed causet (`M6` here).
- **Growth-compatible minimality:** a carrier that also admits natural
  embeddings from its causal stems while preserving their physical
  instruments.

They need not agree. In this example the static minimum fails the ancestry
condition, while `M9` passes. The natural object is therefore not an isolated
minimal representation attached to each causet, but a compatible family of
representations and rectangular maps over the CST growth order. This is the
first legal model in the funnel where causal ancestry itself removes a
symmetry-allowed memory compression.

That is a better version of the proposed CST connection: decorated growth is
not merely carrying a conserved holonomy sector. It is enforcing **functorial
memory**--new causal structure may enlarge the memory, but it must retain the
observable theory of every stem. Such dimension-changing rectangular maps are
also precisely outside the fixed-support setting on which the S&S no-go acts.

## Subsequent minimality classification

The follow-up affine-orbit census closes the `M7/M8` loophole. Neither
dimension has a full-rank covariant character carrier. The census also found a
second inequivalent `M6` carrier; both `M6` classes have newborn-character
fibers of size at most two, producing an exact operator-norm obstruction
`2/9 < 1/3` to inheritance of the theta endpoint.

Together with the passing product construction, this proves `M9` minimal in
the diagonal-character/permutation class. Non-character carriers and selection
of `lambda` remain open. See `intermediate_memory_feasibility_result.md` for
the census and spectral certificate.

Reproduce with:

```text
python working/second_top_growth.py
```
