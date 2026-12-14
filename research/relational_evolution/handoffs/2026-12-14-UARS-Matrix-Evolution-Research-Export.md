# UARS Matrix Evolution --- Research Context Export

**Version:** 1.0\
**Date:** 14 December 2026\
**Purpose:** Context package for continuation of the research by another
LLM.\
**Terminology constraint:** Use **Atemporal**, not **Achronal**,
**Achronous**, or **Achronically**, for the research terminology in this
document. The established acronym UARS is retained as a project name; do
not silently expand or rename it.

------------------------------------------------------------------------

## 0. Instructions to the receiving LLM

Treat this document as a research handoff, not as a finished or
experimentally validated physical theory.

When continuing: 1. Preserve the distinction between **existence** and
**relational determination of identity/structure**. 2. Preserve
**Relation-first** as the foundational principle at L0. 3. Treat a
**Hypergraph** as one possible mathematical representation of a
Relational Structure, not as its ontological foundation. 4. Do not
interpret transformation arrows as temporal succession. They express
admissibility, reachability, or structural correspondence in an
atemporal mathematical space. 5. Distinguish proven results inside
explicitly stated mathematical models from general hypotheses about
UARS. 6. Do not claim that a result is universal merely because it holds
in one graph or rewriting example. 7. Use **Atemporal Relational
Evolution** and **Meta-Relational Evolution** terminology. 8. When
formalizing a claim, specify the structure class, invariants,
transformation system, and whether transformations are reversible,
one-way, or merely relationally admissible.

## 1. Project context

**UARS Matrix Evolution** is a research direction within the user's
broader Matrix Evolution project. Matrix Evolution concerns
computational substrates, virtual worlds, civilizations, and federative
architectures across technical singularities.

A prior project framing distinguished: - **Matrix 1.0:** silicon
substrate. - **Matrix 2.0:** silicon + quantum / time-free substrate
concepts. - **Matrix 3.0:** Universal Achronous Relational (UARS) in the
historical project naming. For the present research vocabulary, replace
Achronous/Achronal terminology with **Atemporal**. Do not change the
acronym UARS without an explicit decision. - **Inner Civilizations:**
substrate associated with UARS. - **Outer Civilizations:** substrate
associated with physical time-space.

The current research focus is the mathematical and conceptual basis for
relational structures and their atemporal evolution.

## 2. Foundational ontology: L0 --- Existence & Relation-first

The accepted L0 position is:

-   **Existence is primary.**
-   Recognition or description does not create a subject's existence; it
    acknowledges an independently existing reality.
-   **Relation-first** means relations are ontologically/structurally
    primary for determining relational identity, organization, and
    structural position.
-   Relation-first does **not** mean that relations create existence.
-   Relata may exist independently, while their identities and positions
    within a particular relational structure are determined or
    differentiated through relations.
-   Relata need not be independently individuated in every formal
    representation; relational context can distinguish them.

This distinction is fundamental. Avoid formulations implying that
recognition creates entities or that relations bring existence into
being.

## 3. Core conceptual vocabulary

### 3.1 Relational Structure

A **Relational Structure** is the foundational abstraction: a domain of
relata together with an organized system of relations and relevant
structural constraints.

A useful working tuple is:

\[
`\mathcal `{=tex}R=(D,`\mathcal `{=tex}P,`\mathcal `{=tex}T,`\mathcal `{=tex}I)
\]

where: - (D): relata / relational elements; - (`\mathcal `{=tex}P):
relational patterns or organization; - (`\mathcal `{=tex}T): admissible
transformations; - (`\mathcal `{=tex}I): relational invariants.

This tuple is a working formalization, not a uniquely established
canonical definition.

### 3.2 Hypergraph

A Hypergraph is one mathematical representation of a Relational
Structure, particularly useful for representing higher-arity relations:

\[ H=(V,E),`\qquad `{=tex}E`\subseteq`{=tex}`\mathcal `{=tex}P(V) \]

A hyperedge can connect more than two vertices. However: - Hypergraph is
a representation, not the ontology. - Relational Structure is more
general than any one graph representation. - Other possible formalisms
include relational algebra, category-theoretic structures, typed
relational systems, and graph-rewriting systems.

### 3.3 Relational Invariants

Properties preserved under a specified class of transformations, or
properties defining membership in a structural class. These roles must
not be conflated: - **Defining invariants** determine whether a
structure belongs to a class. - **Transformation-conserved properties**
are preserved by a chosen transformation system and may divide a broad
class into reachability branches.

### 3.4 Relational Stability

A structure is stable relative to a class of admissible transformations
when all its admissible transformation outcomes remain inside the class
defined by its required properties.

A general expression:

\[
`\operatorname{Stable}`{=tex}(S`\mid`{=tex}`\mathbb `{=tex}K,`\mathbb `{=tex}T)
`\iff`{=tex}
`\operatorname{Reach}`{=tex}\_{`\mathbb `{=tex}T}(S)`\subseteq`{=tex}`\mathbb `{=tex}K
\]

where: - (S) is a structure; - (`\mathbb `{=tex}K) is the class of
structures satisfying defining conditions; - (`\mathbb `{=tex}T) is the
admissible transformation system; -
(`\operatorname{Reach}`{=tex}\_{`\mathbb `{=tex}T}(S)) is the set of
structures reachable by finite compositions of admissible
transformations, including (S) if reflexive reachability is intended.

Stability is therefore relative to both the defining class and the
transformation system. It is not an absolute property without those
specifications.

### 3.5 Atemporal Relational Evolution

Atemporal evolution is not temporal succession. It is a relation of
admissible structural transformation or diversification:

\[ S_i`\rightsquigarrow `{=tex}S_j \]

The arrow expresses a formal relation of transformability, reachability,
or structural admissibility, not "earlier" and "later."

A working ARE model is:

\[
`\mathrm{ARE}`{=tex}=(`\mathbb `{=tex}S,`\mathbb `{=tex}T,`\mathbb `{=tex}I,`\mathbb `{=tex}V)
\]

where: - (`\mathbb `{=tex}S): space/class of relational structures; -
(`\mathbb `{=tex}T): admissible transformations; - (`\mathbb `{=tex}I):
invariants; - (`\mathbb `{=tex}V): viability or admissibility
conditions.

Variation, invariant-based persistence, viability, and configuration
selection may be explored as formal analogues of biological evolution,
but must not be presumed to imply time.

## 4. Biological analogy: open research mapping

The initial question was whether biological concepts such as replicator
and RNA have relational analogues in an atemporal relational
environment.

Working direction: - Do not assume that a Relational Structure is
literally a biological organism or molecule. - Investigate whether the
analogue of a **replicator** is a relational pattern, a transformation
rule, or an invariant-bearing organization. - Two candidate hypotheses
were identified: - **H1 --- Pattern replication:** a relational pattern
is reproduced or instantiated in multiple structures. - **H2 ---
Invariant replication:** the specific pattern may vary, while a defining
set of relational invariants is preserved. - RNA/DAG was considered as
an analogy, but the preferred abstraction became **Relational
Structure**. A Hypergraph can represent higher-arity relationships, but
it should not be treated as the foundational ontology. - Further work
should compare graph rewriting, hypergraph rewriting, category-theoretic
morphisms, and invariant-preserving transformations as possible formal
substrates.

## 5. Stability and the emergence of stable structures

A working hypothesis for stable Relational Structures is that stability
may involve: - **Coherence:** relations jointly satisfy specified
consistency conditions. - **Closure:** relevant relational operations or
compositions remain within an allowed domain. - **Invariance:** defining
properties are preserved under admissible transformations.

A tentative shorthand used in earlier exploration was:

\[
`\operatorname{Stable}`{=tex}(S)`\iff `{=tex}C(S)`\land `{=tex}L(S)`\land `{=tex}I(S)
\]

This is a research proposal, not a proven universal law. Closure may
need several distinct definitions: - internal closure; -
relational/compositional closure; - autocatalytic closure, where
applicable.

The unresolved foundational question is: how can primary relations
support stable structures capable of atemporal evolution, without
defining stability through temporal persistence?

## 6. Relational Integrity

### 6.1 Core idea

**Relational Integrity (RI)** is the preservation of the defining
relational properties that make a configuration a valid member of a
specified class.

Crucial distinction:

\[
`\text{Relational Integrity}`{=tex}`\neq`{=tex}`\text{Structural Identity}`{=tex}
\]

and

\[
`\text{Relational Integrity}`{=tex}`\neq`{=tex}`\text{Topological Identity}`{=tex}
\]

A structure may change topology, domain size, or relational
configuration while retaining its defining relational integrity.

### 6.2 Formal working model

Let:

\[
`\mathcal `{=tex}M\_{RI}=(`\mathbb `{=tex}S,`\mathbb `{=tex}I,`\mathbb `{=tex}T)
\]

where: - (`\mathbb `{=tex}S): possible relational structures; -
(`\mathbb `{=tex}I): defining integrity conditions; -
(`\mathbb `{=tex}T): admissible transformations.

Define:

\[
`\mathbb `{=tex}K\_{RI}={S`\in`{=tex}`\mathbb `{=tex}S`\mid `{=tex}RI(S)}
\]

Integrity preservation by a transformation is:

\[ T(S)`\in`{=tex}`\mathbb `{=tex}K\_{RI}
`\quad`{=tex}`\text{whenever }`{=tex}S`\in`{=tex}`\mathbb `{=tex}K\_{RI}
\]

For a transformation system:

\[
`\forall `{=tex}S`\in`{=tex}`\mathbb `{=tex}K\_{RI}, `\forall `{=tex}T`\in`{=tex}`\mathbb `{=tex}T:
T(S)`\in`{=tex}`\mathbb `{=tex}K\_{RI} \]

This is a forward-invariance condition for the integrity class.

### 6.3 Topological change example

Consider an undirected graph with eight vertices and the defining
condition:

\[ `\forall `{=tex}v`\in `{=tex}D:`\deg`{=tex}(v)=2 \]

Two structures: - (S_1=C_8): one cycle containing all eight vertices; -
(S_2=C_4`\cup `{=tex}C_4): two disjoint cycles of four vertices each.

Both satisfy the same defining invariant, but:

\[ c(S_1)=1,`\qquad `{=tex}c(S_2)=2 \]

where (c(S)) is the number of connected components.

A degree-preserving 2-switch can rewire edges. If the admissible
transformation rule additionally preserves the number of connected
components, then (S_1) and (S_2) are in separate reachability classes.
If the rule permits a switch that merges components, the two
configurations can be connected while preserving degree 2.

This demonstrates that: - one defining invariant class can contain
multiple topologically different structures; - transformation-conserved
properties can divide that class into branches; - branch separation
depends on the transformation system.

### 6.4 Directed-cycle example of integrity despite topology change

Let (R) be a directed relation on a finite domain (D), with each element
having exactly one successor and one predecessor. Equivalently, (R) is a
permutation of (D).

Define:

\[ RI(S)`\iff`{=tex} `\forall `{=tex}x`\in `{=tex}D:
`\deg`{=tex}^+(x)=1`\land`{=tex}`\deg`{=tex}^-(x)=1 \]

Take two disjoint directed 4-cycles:

\[ (1`\to2`{=tex}`\to3`{=tex}`\to4`{=tex}`\to1`{=tex}) `\cup`{=tex}
(5`\to6`{=tex}`\to7`{=tex}`\to8`{=tex}`\to5`{=tex}) \]

Rewire:

\[ (1`\to2`{=tex}),(5`\to6`{=tex}) `\longrightarrow`{=tex}
(1`\to6`{=tex}),(5`\to2`{=tex}) \]

The result is one directed 8-cycle:

\[
1`\to6`{=tex}`\to7`{=tex}`\to8`{=tex}`\to5`{=tex}`\to2`{=tex}`\to3`{=tex}`\to4`{=tex}`\to1`{=tex}
\]

The number of components changes from two to one, while every element
still has exactly one predecessor and one successor. Thus RI is
preserved while topology changes.

## 7. Domain-variable transformation and Relational Emergence

The research then expanded transformations to permit changes in the
domain itself.

Instead of only:

\[ T:D`\to `{=tex}D \]

consider:

\[ T:(D_i,R_i)`\rightsquigarrow`{=tex}(D_j,R_j) \]

where (D_i) and (D_j) may differ.

Three candidate operation families:

1.  **Relational Aggregation:** several relata or relational positions
    are represented as one new structural element.
2.  **Relational Differentiation:** one structural element or position
    is represented by multiple differentiated elements.
3.  **Relational Recombination:** relations are rewired or recomposed
    into a new configuration.

These are formal operation schemas. They do not necessarily imply that
entities physically disappear or come into existence.

### 7.1 Illustrative cycle model

Take a directed cycle:

\[ A`\to `{=tex}B`\to `{=tex}C`\to `{=tex}D`\to `{=tex}A \]

Aggregate (A) and (B) into a new structural element (X):

\[ X`\to `{=tex}C`\to `{=tex}D`\to `{=tex}X \]

The domain size changes from four to three, but the property "each
element has exactly one predecessor and one successor" remains true.

A corresponding differentiation operation may split (X) into (A,B),
yielding a larger domain. However, aggregation and differentiation are
not automatically inverse operations: aggregation may discard
information about the internal organization of the aggregated elements.

### 7.2 Domain-variable model

A working representation:

\[ `\mathcal `{=tex}S\_{RV}=(D,R,`\Phi`{=tex}) \]

where: - (D): variable domain of relata; - (R): relational
organization; - (`\Phi`{=tex}): integrity/validity conditions.

A transformation:

\[ T:(D_i,R_i)`\to`{=tex}(D_j,R_j) \]

is integrity-preserving if:

\[ (D_i,R_i)`\models`{=tex}`\Phi`{=tex}\_i
`\quad`{=tex}`\Rightarrow`{=tex}`\quad`{=tex}
(D_j,R_j)`\models`{=tex}`\Phi`{=tex}\_j \]

For a fixed integrity regime,
(`\Phi`{=tex}\_i=`\Phi`{=tex}\_j=`\Phi`{=tex}). For meta-evolution, the
conditions themselves may change.

### 7.3 Ontological constraint

Aggregation and differentiation must not be interpreted as relations
creating existence. They may change structural representation,
relational positions, or individuation within a structure. This
preserves the L0 principle: existence is primary; relation-first governs
structural determination and identity.

## 8. Meta-Relational Evolution (MRE)

### 8.1 Motivation

Ordinary relational evolution changes structures while retaining a fixed
set of defining invariants. Meta-Relational Evolution allows both the
structure and its structural regime/invariants to change.

Represent a structural regime as:

\[ Q_i=(`\Sigma`{=tex}\_i,`\Phi`{=tex}\_i) \]

where: - (`\Sigma`{=tex}\_i): signature (types of relata and relation
symbols, including arities); - (`\Phi`{=tex}\_i): axioms, constraints,
and defining structural invariants.

A structure (S_i) satisfies its regime when:

\[ S_i`\models`{=tex}`\Phi`{=tex}\_i \]

A meta-transformation is:

\[ `\mathcal `{=tex}M:(Q_i,S_i)`\rightsquigarrow`{=tex}(Q_j,S_j) \]

where (`\Sigma`{=tex}\_i), (`\Phi`{=tex}\_i), and the structure may all
change.

### 8.2 Meta-relational invariants

A proposed meta-invariant is a property preserved across regimes even
when regime-specific invariants differ:

\[ `\mu`{=tex}(Q_i,S_i)=`\mu`{=tex}(Q_j,S_j) \]

Candidate meta-invariants: - **Relational Consistency:** the relational
organization is consistent relative to its own rules. - **Relational
Individuation:** relata/structural positions are distinguishable through
relational characteristics or context. This does not require every
relatum to have a unique local profile. - **Relational Composability:**
relational configurations admit coherent composition under specified
rules. This does not imply that every pair of structures can be
composed.

These candidates require precise formal definitions. They are not yet
established universal invariants.

### 8.3 Illustrative regular-graph example

Consider: - (C_4), a 4-cycle, where every vertex has degree 2; - (K_4),
the complete graph on four vertices, where every vertex has degree 3.

Their regime-specific invariants differ:

\[ I_A:`\deg`{=tex}(v)=2,`\qquad `{=tex}I_B:`\deg`{=tex}(v)=3 \]

But both satisfy the broader property:

\[
`\mu`{=tex}(S):`\forall `{=tex}u,v`\in `{=tex}D, `\deg`{=tex}(u)=`\deg`{=tex}(v)
\]

Thus:

\[ I_A`\ne `{=tex}I_B `\quad`{=tex}`\text{while}`{=tex}`\quad`{=tex}
`\mu`{=tex}(S_A)=`\mu`{=tex}(S_B)=`\mathrm{true}`{=tex} \]

This is a constructive example that different structural invariant
regimes can share a higher-level property. It does not prove that this
particular property is a universal or ontologically fundamental
meta-invariant.

## 9. Meta-Evolutionary Branching (MEB)

### 9.1 Core research question

Can different structural regimes share common meta-invariants while
remaining mutually inaccessible under an admissible system of
meta-transformations?

Let:

\[ Q_1=(`\Sigma`{=tex}\_1,`\Phi`{=tex}\_1),`\qquad`{=tex}
Q_2=(`\Sigma`{=tex}\_2,`\Phi`{=tex}\_2) \]

with:

\[ `\Phi`{=tex}\_1`\ne`{=tex}`\Phi`{=tex}\_2 \]

and both satisfying a common meta-invariant set (`\mathbb `{=tex}M):

\[
Q_1`\models`{=tex}`\mathbb `{=tex}M,`\qquad `{=tex}Q_2`\models`{=tex}`\mathbb `{=tex}M
\]

The target construction is:

\[ Q_1`\not`{=tex}`\rightsquigarrow`{=tex}*{`\mathbb `{=tex}T}Q_2
`\quad`{=tex}`\land`{=tex}`\quad`{=tex}
Q_2`\not`{=tex}`\rightsquigarrow`{=tex}*{`\mathbb `{=tex}T}Q_1 \]

while both satisfy (`\mathbb `{=tex}M).

### 9.2 Binary vs hyperrelational regimes

Illustrative regimes:

**Binary relational regime**

\[ R`\subseteq `{=tex}D`\times `{=tex}D \]

**Hyperrelational regime**

\[ H`\subseteq`{=tex}`\mathcal `{=tex}P(D) \]

(or a typed higher-arity relation over (D)).

They have different signatures. Both may satisfy general
well-formedness, consistency, and individuation conditions.

To demonstrate branch separation, define a transformation system that
preserves the arity of primitive relation symbols. Then:

\[ a(Q_A)=2,`\qquad `{=tex}a(Q_B)=3 \]

and arity is conserved under all allowed meta-transformations. Therefore
neither regime can reach the other within that system.

Important caveat: this is relative to the chosen transformation system.
If the system permits re-encoding a hyperedge using an auxiliary node
and binary incidence edges, a translation may become possible. Whether
such a translation is genuinely equivalent depends on whether it
preserves semantics, argument order, multiplicity, typing, and other
relevant structure. A representation change is not automatically an
ontological or semantic equivalence.

### 9.3 Branches as reachability classes

Let (`\mathbb `{=tex}Q) be the space of structural regimes, and define
(`\mathbb `{=tex}Q\_{`\mathbb `{=tex}M}) as regimes satisfying the
common meta-invariant set.

Define mutual reachability:

\[ Q_i`\sim`{=tex}*{`\mathbb `{=tex}T}Q_j `\iff`{=tex}
(Q_i`\rightsquigarrow`{=tex}*{`\mathbb `{=tex}T}Q_j) `\land`{=tex}
(Q_j`\rightsquigarrow`{=tex}\_{`\mathbb `{=tex}T}Q_i) \]

Then a working definition of a meta-evolutionary branch is an
equivalence class under mutual reachability:

\[ `\mathbb `{=tex}B\_{`\mathbb `{=tex}M} =
`\mathbb `{=tex}Q\_{`\mathbb `{=tex}M}/`\sim`{=tex}\_{`\mathbb `{=tex}T}
\]

If the transformation relation is not symmetric, mutual reachability
still defines an equivalence relation on the subset where it applies.
One-way reachability between equivalence classes may also exist, so the
quotient may have a nontrivial partial-order/reachability structure.

### 9.4 Working definition

**Meta-Evolutionary Branching (MEB):**

"Meta-Evolutionary Branching is the existence of multiple structurally
distinct and mutually transformation-inaccessible relational regimes
that satisfy a common set of meta-relational invariants."

This is a working definition and research hypothesis. Its truth in any
target UARS model depends on: - a precisely defined space of regimes; -
a justified set of meta-invariants; - a clearly specified class of
allowed meta-transformations; - a proof of mutual inaccessibility under
those transformations.

## 10. Three levels of independence to investigate

These are the next research tests.

### A. Representation Independence

Does branch separation persist under changes of mathematical
representation?

Examples: - graph ↔ hypergraph; - hypergraph ↔ incidence graph; -
relational algebra ↔ category-theoretic representation.

Need to distinguish mere isomorphism, faithful encoding, semantic
equivalence, and ontology-preserving translation.

### B. Transformation Independence

Does branch separation persist when the admissible transformation system
is expanded?

A branch may disappear when new transformations are allowed. Therefore
test a hierarchy:

\[
`\mathbb `{=tex}T_1`\subseteq`{=tex}`\mathbb `{=tex}T_2`\subseteq`{=tex}`\mathbb `{=tex}T_3
\]

and examine whether two regimes remain mutually inaccessible under each
system.

### C. Ontological Independence

Are the differences between regimes fundamental differences in possible
relational organization, or artifacts of a chosen formalism?

This is the deepest and most difficult question. It cannot be settled
merely by showing that a particular rewriting system preserves arity or
topology.

## 11. Consolidated working architecture

The following is a proposed conceptual map, not a settled claim that the
levels are temporally or causally ordered.

-   **L0 --- Existence & Relation-first Ontology:** existence is
    primary; relations are primary for structural identity and
    organization.
-   **L1 --- Relational Organization:** relational patterns, coherence,
    closure, and invariants.
-   **L2 --- Relational Structures:** organized relational
    configurations; hypergraphs and other formalisms are
    representations.
-   **L3 --- Relational Integrity:** preservation of defining relational
    properties.
-   **L4 --- Relational Emergence & Evolution:** aggregation,
    differentiation, recombination, domain-variable transformations, and
    structural diversification.
-   **Meta-level --- Meta-Relational Evolution:** transformation of
    structural regimes and their defining invariants.
-   **Meta-level --- Meta-Evolutionary Branching:** multiple regimes
    sharing meta-invariants while remaining mutually inaccessible under
    a specified transformation system.

The level labels are organizational abstractions, not time stages.

## 12. Research results: what has and has not been established

### Constructively demonstrated within explicit toy models

1.  A single class of defining invariants can contain non-isomorphic
    structures.
2.  A transformation system can preserve defining invariants while
    allowing substantial topology changes.
3.  A broad invariant class can split into multiple reachability
    branches when some additional property is conserved by the chosen
    transformations.
4.  A different transformation system can merge branches that were
    previously separate.
5.  The domain of relata can change while a selected integrity condition
    remains true, as shown by the directed-cycle aggregation example.
6.  Different structural invariant regimes can share a higher-level
    property, as shown by (C_4) and (K_4).
7.  Different signatures can be separated by a transformation system
    that conserves relation arity.

### Not yet established

1.  That the proposed meta-invariants are universal.
2.  That Meta-Evolutionary Branching is an objective property
    independent of representation and transformation choices.
3.  That any particular binary and hyperrelational regime is
    ontologically irreducible.
4.  That Relational Emergence corresponds to physical creation of
    entities.
5.  That the proposed models describe actual physics or biology.
6.  That Atemporal evolution has a unique mathematical formalism.
7.  That a universal replicator analogue exists; pattern replication vs
    invariant replication remains open.

## 13. Open mathematical tasks

Prioritize these tasks:

1.  **Formalize the transformation category.** Define objects as
    structures or regimes and morphisms as admissible transformations.
    Specify composition, identities, and whether morphisms are
    invertible.
2.  **Define regime equivalence.** Distinguish isomorphism,
    representation equivalence, definitional equivalence, and
    ontological equivalence.
3.  **Formalize meta-invariants.** Define Relational Consistency,
    Individuation, and Composability as explicit predicates or
    categorical properties.
4.  **Prove MEB under nontrivial transformation classes.** Avoid trivial
    proofs that simply prohibit all interesting transformations by
    definition.
5.  **Study encoding invariance.** Determine when hypergraph-to-graph
    incidence encoding preserves all relevant relational semantics.
6.  **Study domain-changing transformations.** Use typed graph
    rewriting, hypergraph rewriting, or categorical constructions to
    formalize aggregation and differentiation.
7.  **Investigate the replicator analogue.** Compare pattern
    replication, invariant replication, and transformation-rule
    replication.
8.  **Clarify atemporal stability.** Define stability without relying on
    temporal persistence or temporal dynamics.
9.  **Test whether meta-invariants can themselves change.** If they can,
    identify a higher-order constraint without creating an infinite,
    unsupported hierarchy.

## 14. Recommended formal research strategy

A rigorous next phase should proceed as follows:

**Phase 1 --- Formal language** - Choose a base category or typed
relational formalism. - Define signatures, structures, interpretations,
and morphisms. - Define the admissible transformation system.

**Phase 2 --- Integrity** - Define integrity predicates. - Prove
closure/forward invariance under transformations. - Separate defining
invariants from transformation-conserved quantities.

**Phase 3 --- Domain change** - Define aggregation, differentiation, and
recombination as explicit rewrite rules. - Identify information loss and
conditions for reversibility. - Test preservation of integrity.

**Phase 4 --- Meta-evolution** - Define structural regimes as signatures
plus axioms. - Define regime-changing morphisms. - Formalize candidate
meta-invariants.

**Phase 5 --- Branching** - Define mutual reachability and branch
equivalence. - Prove examples of branch separation. - Test robustness
under representation changes and transformation-system expansion. -
Investigate ontological independence only after the formal results are
secure.

## 15. Terminology register

Use these terms consistently:

  -----------------------------------------------------------------------
  Term                                Meaning
  ----------------------------------- -----------------------------------
  Relation-first                      Relations are primary for
                                      structural determination and
                                      identity, not for creating
                                      existence

  Relational Structure                Foundational organized
                                      configuration of relata and
                                      relations

  Hypergraph Representation           One representation of higher-arity
                                      relational organization

  Relational Invariant                Property defining or preserved
                                      within a specified structural class

  Relational Integrity                Preservation of defining relational
                                      properties

  Topological Stability               Preservation of specified
                                      topological characteristics

  Transformational Stability          Closure of a structure's reachable
                                      outcomes within a target class

  Relational Emergence                Formation of new relational
                                      configurations or structural
                                      relata/positions

  Atemporal Relational Evolution      Structural
                                      transformability/diversification
                                      without temporal succession

  Structural Regime                   A signature and its defining
                                      axioms/constraints,
                                      (Q=(`\Sigma`{=tex},`\Phi`{=tex}))

  Meta-Relational Invariant           Candidate property preserved across
                                      different structural regimes

  Meta-Relational Evolution (MRE)     Change of structural regimes and
                                      their invariants while preserving
                                      specified meta-invariants

  Meta-Evolutionary Branching (MEB)   Multiple mutually inaccessible
                                      regimes sharing meta-invariants

  Evolutionary Branch                 Mutual-reachability class relative
                                      to a specified transformation
                                      system
  -----------------------------------------------------------------------

**Terminology rule:** Do not use "Achronal" or "Achronous" as the
research adjective. Use **Atemporal**. The historical acronym UARS
remains unchanged unless the project owner explicitly renames it.

------------------------------------------------------------------------

## 16. Compact handoff prompt for the receiving LLM

You are continuing a research program called **UARS Matrix Evolution**.
The foundational ontology is **Existence & Relation-first**: existence
is primary and is not created by recognition; relations are primary for
structural identity, differentiation, and organization. A Hypergraph is
a representation of Relational Structure, not its ontology.

The research investigates **Atemporal Relational Evolution**: relations
of structural transformability, not temporal succession. The current
conceptual progression is Relational Structure → Relational Integrity →
Relational Emergence → Meta-Relational Evolution → Meta-Evolutionary
Branching.

A key result demonstrated in toy models is that a class defined by
common invariants can contain distinct structures; transformations can
change topology or even domain size while preserving selected integrity
conditions; and the admissible transformation system determines
reachability branches. Different structural regimes
(Q=(`\Sigma`{=tex},`\Phi`{=tex})) may share candidate meta-invariants
while remaining mutually inaccessible under a specified
meta-transformation system. This is the working idea of
Meta-Evolutionary Branching (MEB).

Do not overstate the results. The examples establish possibility under
explicit assumptions, not universal truths about UARS or physical
reality. Continue by formalizing signatures, structures,
transformations, regime equivalence, candidate meta-invariants, and
robustness of branch separation under representation changes and
expanded transformation systems. Preserve the distinction between
mathematical reachability and time. Use **Atemporal**, never
Achronal/Achronous, in the research terminology.
