# The selection theorem: why Fibonacci

**Script:** `working/category_selection.py` (numpy only, 8 checks, ~2 s).
**Status:** narrowing-programme experiment 5 (the selection fork), building on
`decoration_selection_prescan.py`. NOT in the suite.

## The theorem

**Fibonacci is the minimal decoration category for a growth universe that is
probabilistically lawful, keeps time, and accumulates a history.**

Three criteria, each grounded in an earlier machine-verified arm:

- **SOUND** (lawful probabilities): doubled growth is self-protecting for
  (pseudo)unitary input (TV = |RT|², chiral-arm result); d < 0 input forces an
  indefinite kernel with no conserved ghost parity (chiral no-go). Flag:
  all quantum dimensions positive. *Excludes Lee–Yang.*
- **CLOCK** (arrow-capable phase clock): complex doubled spins
  (clock experiment + prescan correction). *Excludes untwisted Z2/Klein.*
- **EXPAND** (Hilbert growth under matter creation, entropy rate
  log FPdim > 0): abelian fusion is deterministic and never expands
  (expansion experiment). *Excludes every pointed category, twisted or not —
  the semion buys a clock (doubled spins {1, i, −i, 1}) but no expansion.*

At rank 2 the candidate list is complete (classification of rank-2 fusion
categories — **literature input, Ostrik 2003, not machine-verified**): Vec_Z2,
twisted Vec_Z2 (semion), Fibonacci, Lee–Yang. Exactly one passes all three:

| cat | SOUND | CLOCK | EXPAND |
|---|---|---|---|
| Vec_Z2 | ✓ | ✗ | ✗ |
| semion | ✓ | ✓ | ✗ |
| Lee–Yang | ✗ | ✓ | ✓ |
| **Fibonacci** | ✓ | ✓ | ✓ |

Higher-rank passers exist — Ising passes all three at rank 3, with slower
entropy rate (log √2 < log φ) — but none below rank 3. Abelian candidates of
any rank (Z3, Z4, …) have clocks and conjugation parities but never a history.

## Division of labor with the causet arm

The drafting arm's Z3-vs-Z4 stage-4 scan selects the *charge lattice* (clock
period, ghost parity, kernel locality); this theorem says no such scan can
select *matter* — expansion requires non-abelian fusion, minimally Fibonacci.
The two levels compose: abelian decorations as the charge sector of a
Fibonacci-like matter category is the natural unified picture.

## Honesty ledger

- The rank-2 exhaustion rests on the cited classification; everything else in
  the table is computed in-script or in the prescan.
- "SOUND" is a criterion distilled from the Krein arm's theorems, not itself a
  single theorem; the LY exclusion is as strong as the chiral no-go's scope
  (irreducible braid dynamics, no conserved parity, negative decoherent
  measures).
- Minimality is by simple-object count (rank). Other minimality orderings
  (e.g. by FPdim of the category) give the same verdict here but were not
  scanned exhaustively beyond the listed candidates.
