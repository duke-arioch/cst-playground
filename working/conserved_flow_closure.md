# Conserved-flow closure precheck

The initially proposed neutral vertex flow

```text
(q_i,q_j) -> (q_i+g,q_j-g)
```

does conserve the naïve sum of vertex charges, but it is not a motion in the
reachable decorated CST sectors.  Its closure fraction is exactly zero at
stages 2, 3 and 4.

The growth law stores an unoriented edge decoration with the same sign at both
endpoint registers.  Changing one edge decoration therefore induces the
incidence flow

```text
(q_i,q_j) -> (q_i+g,q_j+g).
```

That flow is exactly closed on every tested reachable sector:

| stage | tested moves | neutral closure | incidence closure |
|---:|---:|---:|---:|
| 2 | `72` | `0%` | `100%` |
| 3 | `2,808` | `0%` | `100%` |
| 4 | `121,032` | `0%` | `100%` |

The incidence flow changes the sum of vertex registers by `2g`; that sum was
never the conserved quantity of this growth engine.  The correct conservation
statement is that the registers remain in the image of the edge-to-vertex
incidence map.  Equivalently, the motion is a local change of an underlying
edge decoration.

The corrected incidence heat-kernel fit has now been run.  Free heat, including
the accumulated-time rule `t_n=(n-1)t`, fails the sealed stage-4 and coherence
gates.  The incidence rule remains the correct kinematic skeleton, but its rates
must be conditioned on growth events whose consumption supports overlap the
shifted edge.  See `incidence_flow_heat_kernel_result.md`.

## Reproduction

```powershell
python working/conserved_flow_closure.py
```
