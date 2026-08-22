# Read-local retained-record instrument

## Construction

Split the current interface into a qutrit `L` genuinely read by the newborn
event and an unread ancestral qutrit `S`. For each of nine cycle outcomes, the
Stinespring map applies `sqrt(E_R(lambda))` to `L`, the identity to `S`, writes
an orthogonal outcome record, and appends the purified neutral newborn/shield
pair from the combined census.

This is a pure enlarged evolution, not a reset or global remeasurement.

## Exact gates

Across `lambda=0,0.1,...,1`:

```text
worst isometry residual              8.88e-16
worst pulled-effect residual         2.69e-16
outcome-record orthogonality         0
archive bimodule/intertwiner defect  0
archive probability dependence      3.89e-16
```

The legitimate local response grows from zero at `lambda=0` to `1/3` at
`lambda=1`, while varying the archive state has no effect. The instrument
therefore retains backreaction precisely where Bell causality allows it.

This proves existence, not uniqueness or minimal dimension. `lambda` remains
a free local sharpness parameter.

## Reproduction

```text
python working/read_local_retained_record_instrument.py
```

Machine-readable output is in `read_local_retained_record_instrument.json`.

