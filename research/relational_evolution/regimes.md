# Regimes, meta-invariants, and one bounded instance of meta-evolutionary branching

**Status:** research note, draft of 14 December 2026; section 7 added the
same day after the encoding experiment.
**Scope:** formalizes the transformation category, regime equivalence, and
the three candidate meta-invariants of the UARS handoff inside the concrete
model of `scripts/lib/model.py`, proves one bounded instance of
Meta-Evolutionary Branching (MEB) by exhaustive check, and then tests that
instance against structural encodings — where it fails. Code:
`scripts/lib/regimes.py`, `scripts/lib/encoding.py`; checks:
`scripts/tests/test_regimes.py`, `scripts/tests/test_encoding.py`.

Epistemic status: everything here is relative to the finite engine of
`scripts/lib/model.py`, to the chosen translation class, and to explicit size bounds. No
claim is made about physical reality, other rewriting formalisms, or
unbounded systems. "Proved" below means "proved for the stated bounded class,
by an exhaustive computation that the test suite reruns".

## 1. What this note adds

The handoff (UARS Matrix Evolution research export, sections 9–14) lists four
open tasks: formalize the transformation category; define regime equivalence;
formalize the candidate meta-invariants; prove MEB under a nontrivial
transformation class. Earlier notes in this directory settled the
object-level questions (Turing encodings, meta-rewriting reachability,
compression critique) but did not touch regimes. This note does, using the
existing engine instead of a new formalism.

The L0 constraints carry over unchanged: existence is not created by
relations; rewrite arrows express admissibility, not temporal succession;
"evolution" vocabulary is formal analogy only.

## 2. Regimes in the concrete model

A **structural regime** is the concrete counterpart of the handoff's
$Q=(\Sigma,\Phi)$:

- the signature $\Sigma$ is an `Environment`: the allowed node states, the
  allowed relation kinds, and the resource caps;
- the axioms $\Phi$ are the engine's `validate`: exactly the states that
  pass `validate(state, env)` are members of the regime.

So the class of a regime is
$K_Q = \{ S : \mathrm{validate}(S, Q) \}$, and $S \models Q$ means
`validate(S, Q)`. This is narrower than the handoff's general notion (no
quantified axioms, no higher-arity relations), but it is explicit and
machine-checked, which is the point of grounding the definitions.

The relation kinds of the engine play the role that arity plays in the
handoff's binary-versus-hyperrelational example: a rule pattern names kinds
explicitly and cannot quantify over them (this limitation of the matcher is
stated and used in `scripts/lib/nested.py`). Unlike arity, however, kinds are *mergeable
and splittable* by a translation, which is what the MEB instance below
exploits.

## 3. The transformation category

Fix a regime $Q$. The **intra-regime transformation category** $\mathbf{C}_Q$
has:

- objects: the states in $K_Q$;
- morphisms $S \to S'$: finite admissible derivations from $S$ to $S'$, i.e.
  finite sequences of one-rule (or one-meta-rule) steps, each step produced
  by `successors` and each intermediate state in $K_Q$;
- composition: concatenation of derivations; identities: the empty
  derivation.

Facts about $\mathbf{C}_Q$ in this engine:

1. **Composition and identities are well defined** because `successors`
   generates only valid states: forward invariance of $K_Q$,
   $S \in K_Q \Rightarrow T(S) \in K_Q$, is a checked property of the engine,
   not an assumption (`scripts/tests/test_regimes.py::test_forward_invariance`).
2. **Morphisms are not invertible in general.** The demo exploration of
   `scripts/lib/model.py` contains directed cycles and dead ends but no claim of
   reversibility; the relation $\rightsquigarrow^*_Q$ is a preorder, not an
   equivalence. Mutual reachability $\sim_Q$ (its symmetrization) is the
   equivalence used for branches, as in the handoff.
3. The category is **finite per regime** because the caps bound nodes and
   relations; reachability is decidable by exhaustive exploration at these
   bounds. This finiteness is a laboratory property, not a theoretical one.

**Regime-change morphisms** form a second layer over the disjoint union of
the $\mathbf{C}_Q$. A regime-change morphism
$\theta\colon (Q_1, S_1) \to (Q_2, S_2)$ is a **translation**: an injective
map on nodes, a map on node states, and a map on relation kinds, applied
simultaneously to the structure, the rule set, and the meta-rule set of
$S_1$, such that the translated state is in $K_{Q_2}$. Note the structural
asymmetry that does the work below: the state map and the kind map are
**functions**, so a translation can merge two states or kinds into one but
cannot split one into two.

Translations are not required to preserve behavior. Those that do are called
**faithful**:

> $\theta$ is faithful when the reachability transition graph of $S_1$ under
> $Q_1$ (nodes: RNF classes; edges: admissible one-step rewrites, meta-steps
> included, rule names forgotten) is isomorphic to that of the translated
> state under $Q_2$.

Faithfulness is the concrete surrogate for the handoff's "preserves
semantics"; it is deliberately stronger than validity of the translated
state, and weaker than ontological equivalence. Translations that ignore
behavior are called **nominal**.

The standard category-theoretic machinery for graph transformation —
adhesive categories and the double-pushout approach [10, 11] of
[related_work.md](related_work.md), with multi-amalgamation [5] and nested
rules [6] for rule schemes — is the natural home for a treatment of regime
change beyond the function-translation class used here. This note does not
use that machinery: it works with the concrete engine and checks
faithfulness by enumeration rather than axiomatizing it.

## 4. Regime equivalence, concretely

The handoff asks to distinguish isomorphism, representation equivalence, and
definitional equivalence. In this model the usable rungs are:

| Rung | Concrete content |
| --- | --- |
| Isomorphism | equal RNF canonical forms (`canonicalize`), i.e. equal up to node permutation |
| Behavioral equivalence | isomorphic reachability transition graphs as above |
| Faithful translatability | a faithful translation exists in one direction |
| Faithful inter-translatability | faithful translations exist in both directions (the concrete $\sim^*_{\mathbb T}$) |
| Definitional equivalence | **not modeled here**; no claim is made |

Faithful inter-translatability is the concrete reading of the handoff's
mutual reachability $Q_i \sim^*_{\mathbb T} Q_j$ when the objects are pairs
$(Q, S)$. Isomorphism implies behavioral equivalence (the RNF is a
canonical form under permutation and `check_rnf_congruence` verifies the
congruence), and behavioral equivalence is implied by faithful translation
by construction. The converses are false; nothing here needs them.

## 5. The candidate meta-invariants as explicit predicates

The handoff proposes Relational Consistency, Relational Individuation, and
Relational Composability as meta-invariants and asks for explicit
predicates. Here they are, as predicates on a pair $(Q, S)$ with
$S \models Q$:

1. **Consistency**$(Q, S)$ $\;:\iff\;$ `validate(S, Q)`.
   Well-formedness relative to the regime's own signature and rules.
2. **Individuation**$(S)$ $\;:\iff\;$ exactly one node permutation of $S$
   preserves the node states, relations, rule sets, and meta-rule sets —
   that is, the automorphism group of the full configuration is trivial, so
   every node is distinguished by its relational context. This is the
   strictest reading of the handoff's "distinguishable through relational
   characteristics or context"; the handoff explicitly notes that weaker
   readings (distinguishability of *some* positions) are also admissible.
   Brute-force checkable at the sizes used here.
3. **Composability**$(Q, S)$ $\;:\iff\;$ the rule set is forward-closed: for
   every enabled rule and every match, the resulting state is again in
   $K_Q$. For this engine this is a theorem (fact 1 of section 3), so as a
   predicate it is verified rather than assumed — but it is stated as a
   predicate because under a *different* transformation system (for example,
   one allowing arbitrary rule-text edits as first-class steps) it would
   become a real assumption.

All three are preserved by faithful translations, again by construction:
consistency because the translated state is validated in the target regime;
individuation because a faithful translation is injective on nodes and the
behavior graph it preserves separates the nodes that the configuration
separates; composability because the translated rules' matches correspond
one-to-one to the originals. These preservation facts hold for the defined
translation class and are not claimed beyond it.

A **meta-invariant set** $\mathbb M$ is a set of such predicates. Two
regime-inhabitant pairs $(Q_1, S_1)$, $(Q_2, S_2)$ *share* $\mathbb M$ when
both satisfy every predicate in it.

## 6. The bounded MEB instance

### 6.0 A negative preliminary: injective signatures are translatable

The first construction tried here failed, and the failure is a small lemma
worth recording. Let $Q_1$ have a single relation kind $\{t\}$ and let
$Q_2$ have kinds $\{r, s\}$, with the state alphabets of $Q_1$ contained in
that of $Q_2$. Then **every** inhabitant of $Q_1$ whose behavior is
preserved by some injective state map is faithfully translatable into
$Q_2$: map $t$ to $r$ (or to $s$), map states injectively, and the
translated rules match exactly where the originals did, because the
matcher binds patterns per kind and the translated edges are exactly the
images of the originals. Mutually inaccessible regime pairs therefore need
signatures that force a merge in **both** directions. The construction
below achieves this by a signature-dimensionality mismatch: one regime is
richer in relation kinds, the other in node states. (In the direction with
the kind merge there is one caveat: the matcher allows two same-kind
patterns to bind the *same* edge, which is exactly what makes the merged
rules fire more often than the originals — the strict behavior growth used
below.)

### 6.1 The two regimes

- $Q_{\mathrm{ks}}$ ("more kinds"): relation kinds $\{r, s\}$, node states
  $\{a, c, d\}$, small caps.
- $Q_{\mathrm{ss}}$ ("more states"): relation kinds $\{t\}$, node states
  $\{a, c, d, e\}$, same caps.

Neither signature injects into the other: a translation
$Q_{\mathrm{ks}} \to Q_{\mathrm{ss}}$ must merge the two kinds (only one
target kind exists), and a translation
$Q_{\mathrm{ss}} \to Q_{\mathrm{ks}}$ must merge two of the four states if
its inhabitant uses all of them. Both merges are forced by the signatures,
not prohibited by the transformation system.

### 6.2 The two inhabitants

- $S_{\mathrm{ks}}$ (in $K_{Q_{\mathrm{ks}}}$): three nodes $u, v, x$ with
  states $a, a, c$ and edges $u \to^r x$, $v \to^s x$. Rules:
  - `act-r`: a node in state $a$ with an outgoing $r$-edge to a node in
    state $c$ becomes $c$;
  - `act-s`: a node in state $a$ with an outgoing $s$-edge to a node in
    state $c$ becomes $d$;
  - `bounce`: a node in state $d$ becomes $a$.
- $S_{\mathrm{ss}}$ (in $K_{Q_{\mathrm{ss}}}$): three nodes $u, v, x$ with
  states $a, d, e$ and edges $u \to^t x$, $v \to^t x$. Rules:
  - `advance`: a node in state $a$ with an outgoing $t$-edge to a node in
    state $e$ becomes $c$;
  - `return`: a node in state $c$ becomes $a$;
  - `release`: a node in state $d$ becomes $a$;
  - `consume`: a node in state $e$ becomes $d$.

Both use every state of their regime and (for $S_{\mathrm{ks}}$) both kinds
of theirs; all four states of $S_{\mathrm{ss}}$ are behaviorally load-
bearing (`advance` keys on $e$ in its context, `consume` and `return` and
`release` give $e, c, d$ distinct dynamics). Both inhabitants have trivial
configuration automorphism groups (the initial states assign three
distinct roles), so both satisfy Individuation at its strictest reading;
both are consistent and composable. They share
$\mathbb M$ = {Consistency, Individuation, Composability}.

### 6.3 The claim (MEB, bounded)

Let $\mathbb T$ be the class of translations between these two regimes: a
bijection on nodes (behavior is invariant under node relabeling — verified
separately, see below), an arbitrary map from the used node states into
the target regime's states, and an arbitrary map from the used relation
kinds into the target regime's kinds, applied to the structure and the
rule set. (Both inhabitants are meta-rule-free; translating meta-rules is
out of scope here.) A translation is **admissible** when the translated
state validates in the target regime, and **faithful** when in addition
the reachability transition graph of the translated state (RNF classes as
nodes, admissible one-step rewrites as edges, rule names forgotten) is
isomorphic to that of the original. Then:

1. **No faithful translation exists in either direction** between
   $(Q_{\mathrm{ks}}, S_{\mathrm{ks}})$ and
   $(Q_{\mathrm{ss}}, S_{\mathrm{ss}})$, although both share
   $\mathbb M$. Checked by enumerating *every* translation in $\mathbb T$
   at the stated bounds — 384 admissible translations in the
   $Q_{\mathrm{ks}} \to Q_{\mathrm{ss}}$ direction (64 state maps, 1 kind
   map, 6 node bijections) and 972 in the reverse (81 state maps, 2 kind
   maps, 6 node bijections) — and testing faithfulness of each
   (`scripts/lib/regimes.py`, rerun by the test suite).
2. **Where the obstructions come from.** In the direction
   $Q_{\mathrm{ks}} \to Q_{\mathrm{ss}}$ the kind merge is forced. With an
   injective state map, the translated `act-r` and `act-s` become two
   rules over the single kind $t$ whose contexts and effects remain
   distinct, and both now match every $a$-node with a $t$-edge: the
   initial configuration gains four one-step successors instead of two,
   so the transition graphs cannot be isomorphic. Merging $c$ with $d$
   instead collapses `act-s` onto `act-r` and disables the `bounce`
   dynamics that the original's $d$-state carries; every other state merge
   collides rule sources or effects with sources. In the direction
   $Q_{\mathrm{ss}} \to Q_{\mathrm{ks}}$ the state merge is forced (four
   behaviorally load-bearing states into three), and each of the possible
   merges was checked to change the transition graph — typically by
   turning a state-changing rule into a same-state self-transition or by
   giving one rule two firing roles. The enumeration confirms all of this
   rather than assuming it; the per-merge analysis above is the reading,
   not the proof.
3. **The separation is relative to $\mathbb T$**, in both directions of
   the handoff's dependence triangle:
   - *Transformation dependence*: under nominal (non-faithful)
     translations the two pairs are connected trivially — retype every
     relation and merge states however needed; validity suffices. The
     branch exists only because faithfulness is demanded.
   - *Witness control*: the checker is not vacuous. A stripped inhabitant
     of $Q_{\mathrm{ks}}$ that uses one kind and two states is faithfully
     translatable into $Q_{\mathrm{ss}}$, and a stripped inhabitant of
     $Q_{\mathrm{ss}}$ using two states is faithfully translatable into
     $Q_{\mathrm{ks}}$ — both found by the same enumeration
     (`test_regimes.py::test_witness_translations_exist`). The MEB pair's
     inaccessibility is a property of the pair, not of the checker.
   - *Representation caveat*: $\mathbb T$ contains only relabelings and
     alphabet maps. It does **not** contain structural translations such
     as auxiliary-node incidence encodings. The handoff's §9.2 caveat
     applies in full: whether some structural encoding of the two-kind
     behavior inside the one-kind regime (or of the four-state dynamics
     inside the three-state alphabet) is faithful is exactly the
     encoding-invariance question (handoff task 5). Section 7 answers it
     for this pair, by extending the translation class and re-running the
     enumeration: the answer is yes in one direction, so the MEB instance
     does not survive representation change.

### 6.4 What this does and does not establish

Established (within the stated model, bounds, and translation class):

- The four handoff tasks have concrete, machine-checked counterparts.
- A nontrivial MEB instance exists: shared meta-invariants, mutually
  inaccessible under a transformation system that is nontrivial (it
  contains all relabelings and alphabet maps, and it connects the witness
  control pair).
- The three candidate meta-invariants can be made explicit predicates, and
  two of them are theorems of this engine at these bounds.
- **The instance does not survive representation change**: under the
  extended translation class with structural encodings (section 7), the
  pair becomes one-directionally translatable and the mutual
  inaccessibility fails.

Not established:

- That the meta-invariant set $\mathbb M$ is universal, or that these
  predicates are the right formalizations of the handoff's candidates
  (individuation in particular is formalized here at its strictest
  reading).
- Anything about inhabitants whose rules create or remove relations or
  nodes (the pair's rules only change node states), about inhabitants
  carrying meta-rules, about unbounded regimes, or about regime changes
  that alter the resource caps mid-derivation.
- Encoding invariance beyond this pair: section 7 answers handoff task 5
  for one instance, negatively for branch survival; whether *any* two
  invariant-sharing regimes remain mutually inaccessible under the
  extended class is open.
- That MEB is impossible in general, or representation-independent when
  it does occur (independence levels B and C).

## 7. Encoding invariance: the branch is not representation-independent

Section 6 left the handoff's §9.2 caveat open: the translation class
contained only relabelings and alphabet maps, so the mutual inaccessibility
could have been an artifact of that restriction. This section extends the
class with **structural encodings** and re-runs the same exhaustive
procedure (`scripts/lib/encoding.py`, rerun by
`scripts/tests/test_encoding.py`).

### 7.1 The gadget class

For each source relation kind, a translation fixes a **gadget**:

- **depth 0**: every edge of the kind is retyped to a chosen target kind —
  the alphabet-map case of section 6;
- **depth 1**: every edge $u \to^k v$ is replaced by $u \to^{t} m \to^{t} v$
  through a fresh **marker node** $m$ in a chosen state of the target
  regime — the standard auxiliary-node encoding.

The gadget is uniform per kind, which is what makes the translated rules
sound: a depth-1 pattern $(A, k, B)$ translates to the two patterns
$(A, t, M), (M, t, B)$ plus the node condition on $M$, and this pattern
matches exactly the gadget images of the kind's edges. Rule effects
translate by the same gadget (an added edge creates its marker; a removed
edge would need to delete it, so depth-1 gadgets are offered only to kinds
whose rules never remove relations — inert here, since both inhabitants
only change node states). Node maps stay fixed at the identity (behavior
is relabeling-invariant), so the full search space per direction is:
state maps × per-kind gadget choices.

### 7.2 The result, by enumeration

| Direction | Admissible encodings | Faithful | Verdict |
| --- | --- | --- | --- |
| $(Q_{\mathrm{ks}}, S_{\mathrm{ks}}) \to Q_{\mathrm{ss}}$ | 1600 | **192** | branch collapses |
| $(Q_{\mathrm{ss}}, S_{\mathrm{ss}}) \to Q_{\mathrm{ks}}$ | 648 | 0 | stays blocked |

The minimal faithful encoding in the first direction is small: map states
identically, retype $r$-edges directly to $t$, and route $s$-edges through
a marker in state $e$ — the one state the inhabitants never use. The
marker carries the distinction that the kind used to carry: `act-r`
matches $t$-edges to $c$-nodes directly, `act-s` matches $t$-paths through
$e$-markers, and neither matches the other's gadgets, so the reachability
graph is isomorphic to the original despite the changed representation.
192 of the 1600 admissible encodings are faithful, so this is not a
needle hidden in the search space.

In the reverse direction the forced state merge (four behaviorally
load-bearing states into three) blocks every encoding, structural ones
included. No gadget can avoid it: markers consume states but cannot
unmerge two states that the state map must collapse.

### 7.3 What follows

1. **Handoff task 5, answered for this pair, negatively for branch
   survival.** The mutual inaccessibility of section 6 was an artifact of
   the restricted translation class. Under structural encodings the pair
   is one-directionally translatable, so it is no longer an MEB instance.
   This is the concrete confirmation of the handoff's own suspicion
   (§9.2): a representation change *can* be faithful, and here one is.
2. **An asymmetry survives.** One direction of the branch remains blocked
   under every encoding tried. Reading at the time of section 6: what
   resists encoding is *state-cardinality pressure* — an inhabitant whose
   behavior loads more states than the target regime provides cannot be
   encoded, because gadgets add nodes and edges but the state map stays a
   function. Kinds, by contrast, are encodable away by markers. Section
   7.4 tests this on a generated regime family and *refines* it: the
   budget that matters is the target's **total** state count, inert
   states included, because a state map can conscript an inert state into
   behavior.
3. **Method.** The faithfulness question is settled by enumeration, not
   by intuition: the encoding that collapses the branch is the kind of
   construction the restricted class was silently excluding, and the
   blocked direction stays blocked for a reason (the state-merge
   pigeonhole) that only the enumeration makes visible at these bounds.

The consequence for the UARS program is the same methodological one as in
section 6, one level stronger: branching claims are relative not only to
the transformation system and the equivalence demanded of translations,
but to the *representational resources* (here: fresh marker nodes and
states) that translations may use. MEB, if it exists at all, must be
proved against translation classes that already include structural
encodings — a class in which this instance fails.

### 7.4 Testing the state-budget conjecture on a regime family

Section 7.3 conjectured that inaccessibility under the structural class
lives in the state dimension: kinds are encodable away by markers, states
are not, because the state map stays a function. Its first formulation —
*faithful encoding exists iff the source's behaviorally loaded states fit
into the target's* — is **false**, and the way it fails is instructive.

The test family (`scripts/lib/state_conjecture.py`, rerun by
`scripts/tests/test_conjecture.py`): regime Q(m, n) has m relation kinds
and n cycle states plus one inert anchor state; inhabitant I(m, n) is a
drive node whose state cycles through all n states, each transition gated
by its own kind, so every cycle state is behaviorally load-bearing. For
every ordered pair the full structural search of section 7 runs. With
m = 1 on both sides, n_src, n_tgt ∈ {2, 3, 4}:

| faithful encodings | n_tgt = 2 | n_tgt = 3 | n_tgt = 4 |
| --- | --- | --- | --- |
| **n_src = 2** | 72 | 240 | 600 |
| **n_src = 3** | **72** | 480 | 1800 |
| **n_src = 4** | **0** | **480** | 3600 |

Two cells break the first formulation, both in the same direction: (3 → 2)
and (4 → 3) are faithfully translatable despite the target having fewer
*cycle* states. The mechanism, read off the smallest witness of (3 → 2)
(`states{s0=a, s1=s0, s2=s1}`, depth-0 gadgets): the state map puts one
source phase onto the target's **inert anchor state**, and the cycle runs
through it — the anchor node stays behaviorally inert (it has no outgoing
edges, so no rule ever fires on it), but its state now participates in the
drive node's cycle. An inert state is a spare register.

The refined conjecture, supported on all nine pairs of the matrix, on the
kind matrix (n = 2, m_src, m_tgt ∈ {1, 2}: kinds never block), and on the
combined pairs:

> A faithful structural encoding exists iff the source's loaded-state
> count is at most the target's **total** state count, inert states
> included: n_src ≤ |states(Q_tgt)|.

This subsumes the MEB pair's blocking (section 7.2): S_ss loads 4 states
and Q_ks has 3 in total, so no encoding — structural or not — can fit it;
S_ks loads 3 into Q_ss's total of 4, with the kind dimension absorbed by
markers. It also corrects the section 7.2 reading: the block is not
"load-bearing states into load-bearing states" but a budget statement
about the target regime as a whole.

Status: a conjecture with one supporting family, not a theorem. What is
shown is that the naive per-node formulation is false and that the total-
budget formulation survives every pair tried at these bounds. Open: a
proof (or a counterexample family) for the budget statement; whether
inhabitants whose dynamics cannot be cyclically conscripted (no inert
states to sacrifice on the source side) obey the stricter naive bound;
and the same question for meta-rule-carrying inhabitants.

## 8. Relation to the earlier notes

`turing_encoding.md` and `emergence_note.md` work at the object level of a
single regime and show that reachability and compression under-derive
emergence claims. This note works one level up and shows the mirror-image
result for regimes: *inaccessibility* between regimes is also
system-relative — it is produced by the equivalence demanded of
translations, not by the structures alone. Together the two notes support a
single methodological conclusion for the UARS program: both emergence and
branching claims must be stated relative to an explicit transformation
system and an explicit equivalence, and the interesting mathematical
question is their robustness under enlargements of both — which is
handoff task 5 and independence level B, and remains open.
