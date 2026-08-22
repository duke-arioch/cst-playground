# Intrinsic qualitative-support automaton

## Verdict

- The intrinsic one-step formula disagrees with exhaustive ideal enumeration on **0** causets.
- One-step types: **5**.
- Two-step types per stage 4--8: **6, 6, 6, 6, 6**.
- Exact type sets identical at every stage: **True**.
- Closed-form structural names disagree with support types on **0** causets.
- Six-type qualitative quotient closes on stages 4->8: **True**.
- The same quotient closes with canonical precursor multiplicities: **False**.
- Closure census: **2442** parent rows, **43118** canonical edges, **54686** precursor moves.

## One-step intrinsic types

- **Q1**: isolated, one-parent shallow, multi-parent shallow
- **Q2**: isolated, one-parent shallow, multi-parent shallow, one-parent deep
- **Q3**: isolated, one-parent shallow, multi-parent shallow, one-parent deep, multi-parent deep
- **Q4**: isolated, one-parent shallow, one-parent deep
- **Q5**: isolated, one-parent shallow, one-parent deep, multi-parent deep

## Stage census

| stage | causets | Q counts | T counts |
|---:|---:|---|---|
| 4 | 16 | Q1:1, Q2:2, Q3:8, Q4:1, Q5:4 | T1:1, T2:1, T3:1, T4:8, T5:1, T6:4 |
| 5 | 63 | Q1:1, Q2:3, Q3:43, Q4:1, Q5:15 | T1:1, T2:1, T3:2, T4:43, T5:1, T6:15 |
| 6 | 318 | Q1:1, Q2:4, Q3:250, Q4:1, Q5:62 | T1:1, T2:1, T3:3, T4:250, T5:1, T6:62 |
| 7 | 2045 | Q1:1, Q2:5, Q3:1721, Q4:1, Q5:317 | T1:1, T2:1, T3:4, T4:1721, T5:1, T6:317 |
| 8 | 16999 | Q1:1, Q2:6, Q3:14947, Q4:1, Q5:2044 | T1:1, T2:1, T3:5, T4:14947, T5:1, T6:2044 |

## Two-step types

- **T1 -- antichain** (own Q1): isolated -> Q1; one-parent shallow -> Q3; multi-parent shallow -> Q2; multi-parent shallow -> Q3
- **T2 -- one-top cone over an antichain** (own Q2): isolated -> Q3; one-parent shallow -> Q3; multi-parent shallow -> Q3; one-parent deep -> Q2
- **T3 -- antichain feeding a chain of length at least two** (own Q2): isolated -> Q3; one-parent shallow -> Q3; multi-parent shallow -> Q3; one-parent deep -> Q2; one-parent deep -> Q3
- **T4 -- multi-root mixed order** (own Q3): isolated -> Q3; one-parent shallow -> Q3; multi-parent shallow -> Q3; one-parent deep -> Q3; multi-parent deep -> Q3
- **T5 -- chain** (own Q4): isolated -> Q3; one-parent shallow -> Q5; one-parent deep -> Q4; one-parent deep -> Q5
- **T6 -- rooted non-chain** (own Q5): isolated -> Q3; one-parent shallow -> Q5; one-parent deep -> Q5; multi-parent deep -> Q5

## Candidate quotient transition table

- **T1**: isolated -> T1; one-parent shallow -> T4; multi-parent shallow -> T2; multi-parent shallow -> T4
  Multiplicity-sensitive rows inside this type: 4.
- **T2**: isolated -> T4; one-parent shallow -> T4; multi-parent shallow -> T4; one-parent deep -> T3
  Multiplicity-sensitive rows inside this type: 4.
- **T3**: isolated -> T4; one-parent shallow -> T4; multi-parent shallow -> T4; one-parent deep -> T3; one-parent deep -> T4
  Multiplicity-sensitive rows inside this type: 10.
- **T4**: isolated -> T4; one-parent shallow -> T4; multi-parent shallow -> T4; one-parent deep -> T4; multi-parent deep -> T4
  Multiplicity-sensitive rows inside this type: 214.
- **T5**: isolated -> T4; one-parent shallow -> T6; one-parent deep -> T5; one-parent deep -> T6
  Multiplicity-sensitive rows inside this type: 4.
- **T6**: isolated -> T4; one-parent shallow -> T6; one-parent deep -> T6; multi-parent deep -> T6
  Multiplicity-sensitive rows inside this type: 54.

## Interpretation

The Q labels are exact availability classes, not fitted states.  The T labels are exact two-step support rows into Q.  A closed T table would therefore be a stage-independent qualitative automaton.  Failure of multiplicity closure means that such an automaton is only a finite control layer: the full causet must still carry geometric counting data.
