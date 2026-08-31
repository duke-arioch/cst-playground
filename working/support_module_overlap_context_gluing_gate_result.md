# Overlapping module-context gluing gate

## Verdict

**STRICT CONTEXT GLUING FAILS, BUT COHERENT HIGHER DESCENT EXISTS FOR THE
ENTIRE SYMMETRIC CAP TOWER.**

The retained oriented triples do not form an ordinary sheaf of instruments.
Their forced shared-pair maps have nontrivial triangle holonomy.  That
holonomy is nevertheless confined to hidden/complement archive data, is
represented covariantly on the orientation/module doublet, and satisfies the
tetrahedral higher-coherence identity.

Thus the provenance-resolved observer is naturally a pseudofunctor/Čech
two-object rather than a strict context-independent bundle.

## Forced overlap maps

For two triple contexts sharing two caps, the public-label map is unique: fix
the shared pair and swap the two nonshared high labels.  In local triple
coordinates this gives a permutation in `S3` and hence:

- an induced `GL(2,F3)` transformation of the partial-support coordinates;
- a cap-frame permutation;
- for orientation reversal, an orientation-sector swap and the compensated
  `Z^2` reflection of the module orbit.

The compensation is required to intertwine the phase-carrying history action.
It is not an adjustable fit.

## Exhaustive audit

All triple contexts and shared-pair overlap cells were enumerated through six
caps:

| quantity | count |
|---|---:|
| triple contexts | `4+10+20=34` |
| context triangles | `154` |
| four-context cliques | `36` |
| nontrivial triangle holonomies | `84/154` |

| check | maximum residual |
|---|---:|
| transition unitarity/inverse | `1.35e-15` |
| public-effect covariance | `6.66e-16` |
| history-action intertwining | `1.27e-15` |
| module-associator intertwining | `1.11e-16` |
| bulk-associator intertwining | `1.11e-16` |
| triangle operator representation | `1.35e-15` |
| holonomy on literal common public effects | `8.88e-16` |
| tetrahedron coherence | `9.99e-16` |

All ten classification gates pass.

The 84 nonidentity holonomies are the strict-gluing negative control.  They
typically permute cap data outside the common intersection.  Every cap effect
actually common to all charts in the triangle—and the null effect—is fixed.
The higher interchanger therefore changes presentation/provenance without
changing the shared proposition.

## Why this extends to every `n`

This is not a numerical extrapolation from `n<=6`.

1. The six local chart permutations and their `GL(2,F3)`/archive lifts form an
   exact representation; all 36 multiplication pairs close.
2. A shared-pair edge uses at most four cap labels.
3. A triangle of pairwise-overlapping triples uses at most five labels.
4. A four-context coherence clique uses at most six labels.

Those bounds were independently enumerated in the `n=7` context complex as
`4,5,6`.  Any larger tower adds spectator labels fixed by the local maps.
Since tetrahedral coherence is the pseudofunctor coherence condition, the
local construction extends to the context complex of all triple subsets for
every finite `n`.

## What has and has not been achieved

Achieved conditionally:

- a nonfactorizing observer/history module action;
- complete null and deletion instruments;
- all-`n` overlap gluing on the symmetric cap tower;
- exact higher coherence despite nontrivial context holonomy.

Still open:

- selecting the `Z3` module quotient or a state on the context/archive field;
- transporting the construction from abstract symmetric cap sets to arbitrary
  completed regions and nonisomorphic causet fillings;
- coupling this observer pseudofunctor back into a selected quantum geometry
  growth law.

The next minimal bridge is therefore geometric rather than purely
categorical: identify the abstract triple-context nerve intrinsically inside
an arbitrary completed causet and check that its overlap maps are independent
of presentation and filling.

## Premortem conclusion

Strict gluing was tested and genuinely failed; the failure was not renamed a
pass.  The higher interchangers are forced products of the unique shared-label
maps, their action on common public observables was checked, and every local
coherence-cell type was exhausted.  The all-`n` statement follows from the
finite union bound plus an exact representation theorem.

Reproduction:

```text
python working/support_module_overlap_context_gluing_gate.py
```

