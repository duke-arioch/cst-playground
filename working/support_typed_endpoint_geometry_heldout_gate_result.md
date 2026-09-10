# Held-out D41 endpoint-type geometry validation

## Verdict

HELD-OUT PASS: the biased strong D41 endpoint kernel reproducibly repairs the large-N interval profile at matched ordering density.

The candidate and scalar control were independently retuned with fresh
seeds. The Minkowski reference was regenerated independently. Negative
delta interval-TV favors the decorated candidate.

| N | m | TP TV | candidate TV | delta (95% bootstrap CI) | reference noise | TP link residual | candidate link residual |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 2048 | 40 | 0.0645 | 0.0318 | -0.0327 [-0.0421,-0.0208] | 0.0016 | +0.0645 | -0.0052 |
| 2048 | 80 | 0.0880 | 0.0697 | -0.0183 [-0.0268,-0.0084] | 0.0053 | +0.0466 | -0.0435 |
| 4096 | 40 | 0.0860 | 0.0362 | -0.0498 [-0.0595,-0.0346] | 0.0016 | +0.0860 | +0.0333 |
| 4096 | 80 | 0.1158 | 0.0564 | -0.0595 [-0.0704,-0.0496] | 0.0053 | +0.1158 | +0.0284 |

## Ordering-density control

- N=2048: candidate minus TP realized ordering fraction `+0.00249`
- N=4096: candidate minus TP realized ordering fraction `+0.00040`

## Decision rule

PASS iff every final ordering mean and every candidate-control ordering difference is within 0.005 of its target, and at N=2048 and 4096 for m=40 and 80 the upper 95% bootstrap bound on delta interval-TV is below minus the independently regenerated Minkowski split-reference TV.

## Scope

This validates a finite scaling signal in the abstract D41 marked-CST
family. It does not select the type state or contrast, derive their
running, prove convergence, or identify the durable type with the
incidence/provenance archive on all causets.

## Reproduction

```text
python working/support_typed_endpoint_geometry_heldout_gate.py
```
