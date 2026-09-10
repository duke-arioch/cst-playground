# Charged delivery: a complete finite transport, join and optional-read test

## Outcome

The representation-explicit charged alternative now has a complete short
protocol, not just isolated admissible maps. **19/19 checks pass.** Both arm
orders agree, every stage respects the independent vertex gauges, all complete
maps preserve reference information, and no old edge or record is overwritten.

Two joins on the same prescribed causet have different later capabilities:

- A **compact join** keeps the relative-charge information in edge history.
  Its later live output cannot reveal that information.
- A **retaining join** keeps both live outputs and transports them to the
  later reader. That reader can recover the charge label without touching
  the old diamond edges.

This is a conditional benchmark using supplied charged systems, a source
state, zero-phase representative maps and a fixed event pattern. It is not
an adopted cosmology, a selected event law or a geometry-generation result.

## 1. The declared process and input controls

The prescribed dependency pattern is

```text
        u
       / \
      s   x -- z
       \ /
        v
```

All arrows point away from s toward z. The five Hasse edges are su,sv,ux,vx,xz.
The event z combines continuation of the delivered live systems with an
optional pointer interaction. Switching the read off does not remove z or
change the graph. This granularity and these five occurrences are fixture
choices, not five fundamental event species or a derived support law.

At s provide two regular G=F3^2 charged carriers A,B, dimension nine each.
The neutral subspace has basis |q,-q>, q in the character group. Because the
two carriers are co-located, every vector in this subspace is invariant under
the source vertex gauge. The preparation is a boundary input, not a simulated
creation event. Three density operators on this nine-dimensional code are
compared:

```text
coherent:   |psi> = (1/3) sum_q |q,-q>
incoherent: (1/9) sum_q |q,-q><q,-q|
trivial:    |0,0><0,0|.
```

All three are neutral and physical under the specified source gauge. They
are not equivalent states. Equal phases in the coherent source are a choice;
neither neutrality nor charge conservation selects them.

The script additionally checks every basis input |q,r> of the full
81-dimensional source and an arbitrary complex reference entangled with the
neutral code. Nonneutral columns test the full intertwiner domain; the three
physical state controls lie in the neutral sector.

## 2. Actual sequential maps, with no shared-past query

Use the [vertex signature representatives](vertex_intertwiner_signature_classification.md).
Each arm consumes its own live carrier at s and creates its new edge and
successor-owned output:

```text
T_A: |q>_s -> |q>_(su,F) |q>_u
T_B: |r>_s -> |r>_(sv,F) |r>_v.
```

F indicates the native edge Fourier basis. The two maps act on independent
input factors; the resulting u,v events are incomparable. Running them in
either order gives exactly the same named edge, live-system and record
outputs. Entanglement between A and B does not spoil interchange.

At x the compact join consumes both arriving carriers and produces

```text
J_compact |q,r>_(u,v) = |q>_(ux,F) |r>_(vx,F) |q+r>_x.
```

The retaining join instead produces

```text
J_keep |q,r>_(u,v) = |q>_(ux,F) |r>_(vx,F) |q,r>_x.
```

They are distinct output signatures, not two names for the same channel.
Both are isometries. Independent parent gauges fix the new edge characters
q,r, and the live output has total character q+r at x in both cases.

At z, transport the one compact output or continue the retained pair. In
either case the new xz edge has character q+r. The retained-pair continuation
uses the one-parent signature whose ninefold multiplicity was necessary in
the preceding gate. No extra carrier is created to repair that continuation.

For the neutral code the two complete no-read maps therefore have form

```text
compact: |q,-q> -> |Phi_q>_diamond |0>_(xz,F) |0>_z
keep:    |q,-q> -> |Phi_q>_diamond |0>_(xz,F) |q,-q>_z

|Phi_q> = |q,-q,q,-q>_(su,sv,ux,vx; F).
```

The full maps send distinct input basis states to distinct unit output
columns. This proves isometry for arbitrary superpositions and references,
not merely agreement of charge probabilities. The script constructs these
columns by sequential named-resource operations rather than assigning only
the final formula. It also checks the resulting poset with the native Hasse
routine. Every stage's net character at s equals the original q+r, with
zero mismatch at each new vertex; all stages are singlets for neutral input.

No old edge factor is an input to either join or to z. Older factors are
identities, though the full joint state develops correlations with fresh
outputs. Native incidence remains the derived view q_vertex=B_plus a, not
these Fourier character labels. There is no incidence publication operation
or naive vertex-charge-sum claim in this protocol.

## 3. What the later event can actually read

At z only the delivered live outputs and its fresh xz factor are granted
access. On the neutral code, that fresh factor is |0>_F in both protocols.

For the compact protocol the entire granted interface is identical for all
nine q values. Thus **no channel on that interface** can reconstruct the
original relative-charge label. Reading the delivered compact charge simply
reports total zero. It is not a successful read of q, and assigning a random
uniform record would not make it one.

For the retaining protocol the nine delivered basis states |q,-q> are
orthogonal. The optional pointer is a neutral ten-level system: one blank
state distinct from the nine labeled outcomes. A coherent controlled copy
writes q from live carrier A and leaves both carriers intact. The operator
commutes with the vertex gauge, because its charge projectors do. It does
not read the old edge archive. Selecting the A label is a specified read
choice; no unique detector or distinguished arm is derived.

In the no-read setting the pointer remains blank. In the read setting the
pointer is retained. Each setting is a complete isometry, and the associated
nine outcome effects sum to identity on the full source space. No outcome is
postselected. A coherent pointer copy is not an assumption of objective
collapse: its diagonal read algebra supplies the outcome probabilities, while
the complete pointer and correlations are kept. Tracing the pointer below is
only a diagnostic reduced channel, not deleting a physical record.

For a general source code density matrix rho, the late retaining reader sees
the classical probabilities rho_qq. It does **not** receive the entire source
qudit coherently: the old archive is already correlated with q. In particular,
the coherent and incoherent source controls have the same late record
histogram. This distinguishes delivery of a charge label from delivery of
arbitrary quantum information.

## 4. The archive retains a measurable coherence distinction

Ignoring only the final live carriers in a diagnostic comparison gives

```text
rho_diamond(compact) = sum_(q,r) rho_qr |Phi_q><Phi_r|
rho_diamond(keep)    = sum_q rho_qq |Phi_q><Phi_q|.
```

Both complete outputs preserve the input state. The difference concerns
where its correlations reside, not destruction of global information.

Let h=a_su-a_sv+a_ux-a_vx be the original native loop-label observable. The
Phi_q states are its Fourier-conjugate basis. The equal-phase coherent source
therefore makes the compact diamond exactly |h=0>. Retaining a distinguishing
live charge system removes the off-diagonal terms from the reduced archive.

| Supplied source | Compact archive purity | Compact P(h=0) | Retaining archive purity | Retaining P(h=0) |
|---|---:|---:|---:|---:|
| Equal-phase coherent neutral pair | 1 | 1 | 1/9 | 1/9 |
| Incoherent uniform neutral mixture | 1/9 | 1/9 | 1/9 | 1/9 |
| Trivial pair | 1 | 1/9 | 1 | 1/9 |

For the trivial pair all five edges remain coherent Haar, which has uniform
loop-label probabilities. The contrast is not simply zero versus nonzero
total charge: every row is neutral. It depends on the source coherence and
the join's retained information.

Here "flat" means only h=0 for this one finite gauge loop. It does not mean
flat spacetime, selected topology, curvature dynamics or an emergent metric.
Moreover h is a **global archive diagnostic**, not an observable delivered to
z. The local reader's q label is not the loop h label. The earlier obstruction
to publishing h from insufficient local inputs has not been evaded.

Choosing different initial phases or allowed intertwiner phases generally
changes the compact holonomy distribution. Its sharpness is not imposed by
gauge symmetry alone. The construction realizes coherent state transfer into
the archive, not dynamical vacuum selection.

## 5. Optional publication and reference accounting

For the coherent source, keeping the entire pointer gives complete-state
purity one in both protocols. Ignoring the retaining protocol's pointer
dephases the remaining complete output in q and gives purity 1/9. The compact
pointer records only zero, so ignoring it has no such effect. The incoherent
source already lacks those off-diagonal terms; the trivial source has no
variable q to record.

In both protocols the old archive marginal is unchanged by the optional read
at z. In the retaining case it was already diagonal after restricting to the
archive alone. This is a concrete example of the distinction between a new
record of an already available label and the earlier distribution of quantum
information across archive and live systems.

An arbitrary complex reference/source input is recovered exactly by the
left inverse of each complete endpoint isometry, with or without the
coherent pointer. That inverse is a mathematical global certificate, not an
operation available to the final local observer. No retained carrier, pointer,
environment or provenance output is omitted from the complete comparison.

## 6. Premortem and programme position

| Check | Status | Finding |
|---|---|---|
| 1. Analytic first | CLEAN | Endpoint basis formulas and complementary-label overlaps predict the outcome before simulation |
| 2. Observable | CLEAN | Late charge records are separated from global archive holonomy and coherence |
| 3. Assumptions | CLEAN for benchmark | Source states, charged carriers, graph, phases and optional-read setting are supplied |
| 4. Algorithm artifact | CLEAN | Both arm orders agree on all 81 input columns and four protocol/read settings |
| 5. Scale | CLEAN | Exact finite purity and probability contrasts; no large-scale inference |
| 6. Simplest explanation | CLEAN | Retained distinguishing information explains reduced-archive dephasing; no new collapse or geometry mechanism claimed |
| 7. Falsifier | CLEAN | A gauge mismatch, order-dependent column, lost complete reference or late read without delivered distinguishability would reject the protocol |

The premortem required the incoherent and trivial controls, the delivery
restriction at z, and the distinction between pointer retention and tracing.
Documentation follows the operational specification's type/access/output
contracts rather than merging this alternative with the neutral benchmark.

This is a useful consolidation point: the charged alternative now connects
source state, live transport, native archive and an optional internal reader
in one finite example. It is stronger than an isolated allowable matrix, but
still weaker than an autonomous process selecting or sustaining its own
events. It supplies neither the source's preparation law nor the probability
of choosing a compact versus retaining join.

If continued, the next bounded test should be **reuse rather than a larger
geometry census**: can retained outputs support a second cycle without a
fresh source or a hidden reset? Any local mixing of the neutral multiplicity
space must be declared as an additional operation, with identity as a
control. That would separate persistence of the original label from genuinely
new correlations. This proposal is not executed or adopted here.

No new prediction ID, growth selector, charged cosmology or geometry claim
is added to the programme.

## Reproduction

Run `python working/support_charged_delivery_protocol_gate.py`.
[Script](support_charged_delivery_protocol_gate.py) and
[certificate](support_charged_delivery_protocol_gate.json).

There are 81 input columns for each of four protocol/read settings; the
reverse independent-arm order is also checked. Source certificates and
imported code are hashed. Sparse exact basis maps avoid exponentially large
dense state tensors; reduced-code matrices use the exact Gram factors from
the traced output labels. Zero residuals are obtained for the arm square,
archive optional-read comparison and reference recovery; displayed probability
roundoff is below 4e-16. Upstream suites are not comprehensively rerun.

Follow-up: [retained-pair reuse](retained_pair_reuse.md) continues the retained
outputs through a second cycle, with identity, Fourier and symmetry-compatible
unitary mixing controls. It adds no charged source or replacement live pair;
the mixing operation remains a supplied benchmark choice.
