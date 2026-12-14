# Three replicator analogues in a relational rewrite system: pattern, rule, and invariant replication

**Status:** research note, draft of 14 December 2026.
**Scope:** formalizes the handoff's replicator question (UARS Matrix
Evolution export, section 4, hypotheses H1 and H2) as explicit predicates
inside the concrete model of `scripts/lib/model.py`, and demonstrates one exhaustively
checked instance of each of three candidate analogues. Code:
`scripts/lib/replicators.py`; checks: `scripts/tests/test_replicators.py`.

Epistemic status: the analogues are *constructed* — each instance carries
its own mechanism in the seed. Nothing here shows that replication arises
spontaneously, that a universal replicator analogue exists, or that the
candidates are the right reading of biological replication. The
multiplicity comparisons are between configurations reachable in the
rewrite graph; no time coordinate is involved, per the L0 constraints.

## 1. The question, made precise

The handoff asks whether "replicator" has a relational analogue, with two
hypotheses: **H1** — a relational pattern is reproduced or instantiated in
multiple structures; **H2** — the specific pattern varies while a defining
set of relational invariants is preserved. Fixing one regime $Q$ and
writing $m_P(S)$ for the number of injective embeddings of a pattern $P$
into a configuration $S$, the two hypotheses become checkable predicates,
and a third candidate — suggested by this project's own meta-rewriting
machinery — completes the picture:

1. **Pattern replication (H1).** $P$ is *replicated from $S$ under $Q$*
   when some $S'$ reachable from $S$ has $m_P(S') > m_P(S)$. The pattern
   may be **sharpened** (its node states constrained) or
   **structure-only** (states unconstrained); the choice matters and is
   part of the claim, exactly as the choice of equivalence was part of the
   branching claim in [regimes.md](regimes.md).
2. **Rule replication.** The program $\Pi$ strictly grows along a
   derivation through meta-rule steps — rules produced by rules. The
   object structure may stay fixed; what multiplies is the program.
3. **Invariant replication (H2).** No template is designated. A defining
   invariant bundle $\Phi$ is forward-invariant on the *entire* reachable
   closure while the domain grows: patterns vary, the invariant is
   carried.

The three are not mutually exclusive, and the interesting boundary between
1 and 3 is sharp in the model: a growing chain raises the multiplicity of
*some* structure-only patterns (longer chains contain more short paths),
but nothing in it is a copy of a designated template — there is none.

## 2. The three instances

All three are exhaustively checked within the stated caps; the test suite
reruns every check.

| Instance | Mechanism in the seed | Checked claim |
| --- | --- | --- |
| Pattern replication | three copier rules walk a template chain $a_1 \to^k a_2 \to^k a_3$ and build a mirror chain $u_1 \to^k u_2 \to^k u_3$, marking progress by state changes since patterns cannot express absence | $m_P$ goes from 1 (seed) to 2 (closure maximum) for the structure-only two-edge $k$-path; the sharpened template keeps multiplicity 1 and the mirror states a different sharpened pattern |
| Rule replication | rule $r_0$ moves a node into a trigger state; a meta-rule installs $r_1$; $r_1$'s firing triggers the next meta-rule | reachable program sizes are exactly $\{1, 2, 3\}$; the object graph never changes shape (only `set_state`) |
| Invariant replication | one rule extends a chain at its tip, creating a cell and a new tip | $\Phi$ ("$k$-edges form a simple path": out- and in-degree $\le 1$, edges $=$ nodes $- 1$, acyclic) holds in every reachable configuration while the node count grows from 1 to the cap |

Controls:

- **Inert control:** the same seed with no rules has no successors;
  multiplicity never changes. Replication here is a property of the
  transformation system, not of the data — the same caution
  [emergence_note.md](emergence_note.md) applies to reachability.
- **Non-vacuity of $\Phi$:** a branched two-edge $k$-graph violates the
  invariant, so the forward-invariance check is not trivially true.

## 3. Where the information lives

The three instances distribute the von Neumann roles differently, which is
why none of them subsumes the others:

| | Constructor | Description | Copied description? |
| --- | --- | --- | --- |
| Pattern replication | the copier rule set | the template itself (its own description) | yes — the mirror is a structural copy |
| Rule replication | the meta-rules | the rule bodies they carry | yes — each added rule is a copy of a body held in the seed |
| Invariant replication | the growth rule | none | no — nothing is copied; the invariant is conserved by construction |

In the copier, the template doubles as uninterpreted data and as the
description its copy instantiates, in the manner of von Neumann's universal
constructor architecture. Rule replication is the same architecture one
level up, and is already present in this project's bootstrap
([turing_encoding.md](turing_encoding.md)): meta-rules carry rule bodies,
and in graph-description mode the generic `construct_rule` action decodes
descriptions stored in the graph — a constructor/serialization baseline,
not spontaneous discovery.

Closest prior work (surveyed at abstract level; see
[related_work.md](related_work.md)): von Neumann's theory of
self-reproducing automata for the constructor/description split, and
Tomita and Murata's self-description constructions on graph-rewriting
automata for self-replication of linear graph structures by rewriting. The
difference here is not the constructions — theirs are stronger — but the
predicate-level separation of the three analogue roles inside one
explicit, exhaustively checked rewrite model, and the atemporal reading:
replication is a relation between reachable configurations, not an event
in time.

## 4. What this does and does not establish

Established (within the model, caps, and pattern choices stated):

- H1 and H2 from the handoff, plus rule replication, each have at least
  one concrete, machine-checked instance in the same engine.
- The pattern/invariant boundary is sharp enough to state as predicates:
  designated template + multiplicity growth versus no template +
  forward-invariant defining bundle.
- Replication, like branching in [regimes.md](regimes.md), is relative to
  choices made explicit: the pattern (sharpened or not) and the
  transformation system. The inert control shows the data alone carries
  none of it.

Not established:

- That any replicator analogue arises spontaneously: every instance was
  written into its seed. The open reachability question — whether a
  less-informed seed can derive a replicating or interpreting mechanism —
  is the same one stated in [atemporal_turing_apex.md](atemporal_turing_apex.md)
  and remains open after this note.
- That a universal replicator analogue exists, or that any of the three is
  the "right" formalization of biological replication.
- That the analogues relate to actual biology or physics.
- Aggregation-side domain change: the engine cannot delete nodes, so the
  shrink-and-merge operations of the handoff's Relational Aggregation are
  not expressible here; domain change in this note is growth only
  (handoff task 6).

## 5. Relation to the earlier notes

[emergence_note.md](emergence_note.md) showed that reachability and
compression under-derive emergence claims; this note applies the same
discipline to the replicator vocabulary: each analogue is stated as a
checkable predicate, each instance is constructed and controlled, and the
gap between "a replicator can be built in the model" and "a replicator
would be discovered by the model" is kept visible. [regimes.md](regimes.md)
made the relativity of branching claims explicit; the sharpened-versus-
structure-only choice in pattern replication is the same kind of
relativity, now for the replicator question.
