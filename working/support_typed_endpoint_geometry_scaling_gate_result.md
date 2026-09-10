# D41 typed-endpoint geometry scaling gate

## Verdict

A durable endpoint-type contrast validates as a large-N, two-scale repair of the scalar-TP interval profile.

Every row is independently retuned to the four-dimensional ordering
fraction. Negative delta interval-TV means improvement over scalar TP.

| N | model | p0 | d_MM | TV40 | delta40 (95% CI) | link40 residual | TV80 | delta80 (95% CI) | link80 residual |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 512 | scalar_TP | 0.0107227 | 4.021 | 0.0773 | +0.0000 [+0.0000,+0.0000] | -0.0594 | 0.1608 | +0.0000 [+0.0000,+0.0000] | -0.1251 |
| 512 | Haar_strong_assortative | 0.0116602 | 4.008 | 0.0952 | +0.0179 [-0.0076,+0.0424] | -0.0835 | 0.1864 | +0.0256 [+0.0075,+0.0441] | -0.1631 |
| 512 | biased_strong_assortative | 0.0110742 | 3.997 | 0.1155 | +0.0382 [+0.0126,+0.0644] | -0.1095 | 0.1964 | +0.0356 [+0.0113,+0.0617] | -0.1900 |
| 1024 | scalar_TP | 0.0063867 | 3.998 | 0.0394 | +0.0000 [+0.0000,+0.0000] | +0.0099 | 0.0918 | +0.0000 [+0.0000,+0.0000] | -0.0434 |
| 1024 | Haar_strong_assortative | 0.0067383 | 4.031 | 0.0441 | +0.0047 [-0.0078,+0.0157] | -0.0112 | 0.1018 | +0.0101 [-0.0029,+0.0250] | -0.0581 |
| 1024 | biased_strong_assortative | 0.0065039 | 3.998 | 0.0540 | +0.0146 [-0.0014,+0.0315] | -0.0459 | 0.1276 | +0.0359 [+0.0202,+0.0521] | -0.1159 |
| 2048 | scalar_TP | 0.0036914 | 3.977 | 0.0477 | +0.0000 [+0.0000,+0.0000] | +0.0422 | 0.0840 | +0.0000 [+0.0000,+0.0000] | +0.0421 |
| 2048 | Haar_strong_assortative | 0.0039258 | 3.967 | 0.0468 | -0.0009 [-0.0120,+0.0055] | +0.0422 | 0.0668 | -0.0172 [-0.0275,-0.0040] | +0.0070 |
| 2048 | biased_strong_assortative | 0.0036914 | 3.962 | 0.0267 | -0.0210 [-0.0329,-0.0094] | +0.0133 | 0.0645 | -0.0195 [-0.0318,-0.0022] | -0.0416 |
| 4096 | scalar_TP | 0.0020508 | 4.054 | 0.1002 | +0.0000 [+0.0000,+0.0000] | +0.1002 | 0.1158 | +0.0000 [+0.0000,+0.0000] | +0.1158 |
| 4096 | Haar_strong_assortative | 0.0021680 | 4.003 | 0.0786 | -0.0216 [-0.0441,+0.0016] | +0.0786 | 0.0968 | -0.0190 [-0.0335,-0.0069] | +0.0827 |
| 4096 | biased_strong_assortative | 0.0020508 | 4.040 | 0.0333 | -0.0668 [-0.0814,-0.0437] | +0.0333 | 0.0661 | -0.0497 [-0.0664,-0.0351] | +0.0433 |

## Interpretation rule

At N=2048 and 4096, both m=40 and m=80 upper 95% bootstrap bounds on delta interval-TV must be below minus the independent Minkowski split-reference noise.

A sign crossing by itself is not enough: the full interval profile,
both observation sizes, and trial-level uncertainty must agree.

## Scope

This is scaling evidence for a retuned finite RG family. It does not
derive the running endpoint kernel, prove a continuum limit, or close
the incidence/provenance-to-endpoint-type bridge.

## Reproduction

```text
python working/support_typed_endpoint_geometry_scaling_gate.py
```
