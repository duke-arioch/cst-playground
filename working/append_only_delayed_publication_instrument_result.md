# Delayed-publication CP instrument: result

## Question

Can the append-like model retain coherent cut control while growth is unresolved,
and produce an ordinary classical append log only when information is actually
published, without breaking normalization, sewing, relabelling symmetry, or
spectator independence?

## Construction

The test turns the previous informal dephasing discussion into explicit finite
quantum instruments on the 81 closed marked histories

\[
(k_0,k_1,k_2)\in(\mathbb F_3^2)^3,\qquad k_0+k_1+k_2=0.
\]

It uses:

1. coherent append isometries for the first two cut values;
2. an aggregate-controlled closing isometry fixing the third value;
3. delayed copy isometries \(|h\rangle\mapsto|h\rangle|f(h)\rangle\);
4. the associated CP publication channel
   \(\mathcal D_f(\rho)=\sum_a P_a\rho P_a\);
5. a normalized two-outcome terminal instrument whose selected branch is the
   Hesse comparison effect.

The publication maps include no record, final aggregate only, each single event,
each pair of events, the alternating quotient \(d=k_0-k_1\), and the complete
append log.

## Exact gates

All gates pass:

- coherent branching and closing maps are isometries;
- all six birth orders prepare the same closed state;
- every publication instrument is CP and trace preserving;
- diagonal publication channels commute and their copy orders sew after reader
  relabelling;
- two event records already determine the complete log on the closed ledger;
- the single-event and event-pair families transform covariantly under all six
  \(S_3\) relabellings;
- the quotient, aggregate, and full-log channels are invariant under the required
  relabellings;
- the Hesse effect is \(S_3\)-invariant;
- unread spectators tensor with the identity;
- the terminal Hesse instrument is CP normalized.

The largest floating residual is \(1.78\times10^{-15}\); the combinatorial
partition identities are exact.

## Decisive numerical witness

For the coherent zero-quotient fiber,

\[
p(\text{Hesse})=\frac13
\]

before the append history is published, while

\[
p(\text{Hesse}\mid\text{full log first})=\frac1{27}.
\]

The order/complementarity witness is therefore

\[
\frac13-\frac1{27}=\frac8{27}.
\]

For the symmetric coherent closed state, destructive interference gives Hesse
probability zero (to numerical precision); complete-log publication changes it to
\(1/27\). A single event record already reduces purity to \(1/9\), while any two
event records completely distinguish the 81 closed histories and are equivalent
to full-log dephasing.

Publishing the quotient \(d\), by contrast, leaves a state already confined to a
single quotient fiber coherent. Thus the relevant distinction is not simply
"quantum versus classical": it is which function of the append history becomes
public.

## Interpretation

This gives a consistent operational version of the emerging architecture:

- append events update a durable incidence ledger;
- unresolved compatible updates can remain coherent;
- publication is a physical CP instrument, not an assumed background audit log;
- once the microhistory is actually broadcast, its alternatives become classical;
- a Hesse-type coherent read and a complete which-history read are complementary.

So an append-like event need not be a directly observed spacetime point. It can be
an elementary update whose public records are later, basis-dependent reads of the
ledger. The model does **not** permit both a complete classical microhistory and an
undiminished Hesse interference record. That restriction is a positive structural
result rather than a failure of the construction.

## What is not established

The instrument choice remains free: nothing in CST tested so far selects whether
the public record is the full append log, the alternating quotient, or a Hesse
outcome. Nor does this three-top marked-core calculation prove Bell causality for
arbitrary ambient causal sets. The current result is therefore a locally complete
instrument, not yet a fundamental dynamics.

## Next gate

Embed this delayed-publication core in the smallest connected spectator causet and
evaluate the full register-aware Bell-causality ratios. The pass condition is that
the ratio for two competing local appends is unchanged by an unread connected
spectator, for every ledger state and publication choice. This is stronger than
the identity-spectator factorization proved here and is the next place the proposed
architecture can genuinely fail.

## Reproduction

Run:

```powershell
python working/append_only_delayed_publication_instrument.py
```

The script exhausts all histories, all six top relabellings, all publication
pairs, and all birth orders.
