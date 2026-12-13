# UARS Relational Normal Forms (RNF)

## Relational Normalization as a Foundation for Emergent Physical Structures

**Status:** Research proposal / early-stage theoretical framework  
**Project:** Acherontinium
**Related research direction:** UARS Relational Gravity (URG)

---

## 1. Abstract

Relational Normal Forms (RNF) is a proposed mathematical framework for identifying the irreducible structural information contained in a relational system.

The central idea is that a relational structure may have multiple representations that differ in their internal encoding, labeling, or redundant information while preserving the same underlying relational organization.

RNF aims to define a canonical or normalized representation that preserves the relevant structural invariants while eliminating representational redundancy.

Within the **Universal Atemporal Relational Substrate (UARS)** hypothesis, this approach may provide a mathematical foundation for investigating how physical properties emerge from an underlying relational substrate.

The research question is:

> Can the observable structure of physical reality be derived from the invariant relational content of a more fundamental, non-temporal substrate?

RNF does not currently establish such a derivation. It proposes a formal research path through which the question can be investigated.

Potential applications include:

- Representation-independent physical observables.
- Emergent temporal ordering.
- Emergent dimensionality.
- Relational locality.
- Structural universality.
- A relational foundation for emergent geometry and gravity.

---

## 2. Conceptual Motivation

Most mathematical and computational systems require a representation.

The same underlying structure may be represented through different:

- Labels.
- Coordinate systems.
- Graph encodings.
- Data structures.
- Internal decompositions.
- Redundant relations.
- Computational descriptions.

Some differences are purely representational. Others change the actual structure.

RNF attempts to distinguish these cases.

Consider two relational structures:

\[
\mathcal R_1 \neq \mathcal R_2
\]

Their representations may differ, while their underlying relational organizations remain equivalent:

\[
\mathcal R_1 \sim \mathcal R_2
\]

A normalization operation would map equivalent representations to the same normalized form:

\[
N(\mathcal R_1)=N(\mathcal R_2)
\]

The important question is how to define the equivalence relation \(\sim\) without referring circularly to the physical predictions we eventually want to derive.

This distinction is essential.

If equivalence is defined merely as "producing the same physical predictions," then the invariance of those predictions becomes tautological rather than a meaningful result.

RNF must therefore begin with independently specified structural equivalence.

---

## 3. Formal Definition

### 3.1 Relational structure

As an initial abstraction, define a relational structure as:

\[
\mathcal R=(V,E,A)
\]

where:

- \(V\) is a set of elements.
- \(E\) is a collection of relations between elements.
- \(A\) represents optional attributes or structural annotations.

This definition is intentionally general.

Depending on the investigated system, relations may be:

- Binary or n-ary.
- Directed or undirected.
- Typed or untyped.
- Symmetric or asymmetric.
- Static or transformation-dependent.

The definition does not assume that the elements represent spatial points, physical particles, events, or objects.

Those interpretations would require additional structure.

### 3.2 Structural equivalence

Define an equivalence relation:

\[
\sim \;\subseteq\; \mathcal R\times\mathcal R
\]

such that:

\[
\mathcal R_1\sim\mathcal R_2
\]

means that the two structures represent the same relational organization under a specified class of admissible transformations.

Possible transformations include:

- Element relabeling.
- Graph isomorphisms.
- Changes of internal representation.
- Elimination of explicitly designated redundant structures.
- Admissible transformations of the relational encoding.

The admissible transformation class must be specified for each RNF model.

A crucial distinction:

**Graph isomorphism is not the same as arbitrary structural equivalence.**

Isomorphism preserves the complete relational structure up to relabeling. More general equivalence relations may identify structures that differ in ways considered representationally irrelevant.

The broader the equivalence relation, the more demanding the proof that normalization preserves the information needed by the theory.

### 3.3 Normalization operator

Define:

\[
N:\mathfrak R\rightarrow\mathfrak R^*
\]

where:

- \(\mathfrak R\) is the space of admissible relational structures.
- \(\mathfrak R^*\) is the space of normalized structures.

The intended properties are described below.

---

## 4. Desired Properties of RNF

### 4.1 Invariant preservation

For every relevant structural invariant \(I\):

\[
I(\mathcal R)=I(N(\mathcal R))
\]

The invariants must be explicitly defined.

Examples may include:

- Connectivity.
- Relational incidence.
- Adjacency patterns.
- Directed reachability.
- Structural symmetries.
- Topological properties.

Not every property needs to be preserved by every possible RNF.

The preservation requirements depend on the intended physical or mathematical interpretation.

### 4.2 Idempotence

A normalized structure should remain normalized:

\[
N(N(\mathcal R))=N(\mathcal R)
\]

This is the standard idempotence requirement for a normalization operator.

### 4.3 Representation independence

If two structures are equivalent:

\[
\mathcal R_1\sim\mathcal R_2
\]

then ideally:

\[
N(\mathcal R_1)=N(\mathcal R_2)
\]

This property would make RNF a canonical representative of an equivalence class.

However, canonical forms are not guaranteed to exist for arbitrary structures or arbitrary equivalence relations.

Their existence and computability must be established for the chosen class of relational systems.

### 4.4 Structural minimality

The normalized representation should avoid information that is redundant under the chosen equivalence relation.

This does not mean minimizing the number of nodes or relations at any cost.

A minimal representation must preserve every structural distinction that the theory considers meaningful.

### 4.5 Information preservation

RNF must distinguish between:

1. Representational redundancy.
2. Physically or mathematically meaningful information.

Removing the first is the purpose of normalization.

Removing the second would change the structure rather than normalize its representation.

---

## 5. Three Different Levels of Normalization

A major research requirement is to avoid treating all forms of normalization as equivalent.

### RNF-S: Structural Normalization

Purpose:

Find a canonical representation of a structure under explicitly defined structural equivalence.

Examples:

- Canonical graph labeling.
- Normalization under isomorphism.
- Elimination of redundant encodings.

This is the most conservative and mathematically accessible starting point.

### RNF-G: Gauge or Representational Normalization

Purpose:

Identify descriptions that differ only through admissible representational or gauge transformations.

The central question is:

Which transformations change the description without changing the underlying relational state?

This level is potentially relevant to the relationship between UARS and physical gauge theories.

However, gauge equivalence must be defined mathematically rather than assumed.

### RNF-O: Ontological Normalization

Purpose:

Identify the minimal invariant relational structure sufficient to define the identity and behavior of a system.

This is the strongest interpretation.

It suggests that the physically relevant identity of a system may be associated with its irreducible relational structure rather than with any particular representation.

RNF-O is an ontological hypothesis, not a consequence of ordinary graph normalization.

It requires independent justification.

**Recommended research strategy:** Develop RNF-S first, investigate RNF-G second, and treat RNF-O as a separate theoretical hypothesis.

---

## 6. RNF Within UARS

UARS proposes an underlying relational substrate that does not initially assume physical space, metric geometry, or physical time.

The distinction between computational ordering and physical time is fundamental.

A structural dependency between two configurations does not automatically represent temporal evolution.

Within this framework, RNF could provide a normalization layer between the underlying relational substrate and the structures from which physical descriptions emerge.

A proposed architecture is:

\[
\boxed{
\text{UARS Core}
\rightarrow
\text{RNF}
\rightarrow
\text{Emergence Mapping}
\rightarrow
\text{Physical Models}
}
\]

More formally:

\[
\mathcal U
\xrightarrow{N}
\mathcal U^*
\xrightarrow{F}
\mathcal P
\]

where:

- \(\mathcal U\) is an admissible UARS substrate configuration.
- \(N\) is the relational normalization operation.
- \(\mathcal U^*\) is the normalized relational structure.
- \(F\) is an emergence mapping.
- \(\mathcal P\) represents an emergent physical description.

The mapping \(F\) is not yet defined.

It is one of the central open problems.

RNF alone does not produce physical space, time, gravity, or matter.

It provides a possible mathematical foundation for investigating whether these structures can be derived from invariant relational information.

---

## 7. Potential Theoretical Predictions

The following are research hypotheses, not established predictions of UARS.

Each requires a sufficiently formal substrate model and an explicit emergence mechanism.

### H1. Representation Independence of Physical Observables

**Hypothesis:**

Physical observables depend on the normalized relational structure rather than on the particular representation of the substrate.

If:

\[
N(\mathcal R_1)=N(\mathcal R_2)
\]

then:

\[
O(F(N(\mathcal R_1)))
=
O(F(N(\mathcal R_2)))
\]

for every observable \(O\) defined by the emergence model.

**Potential significance:**

This could provide a mathematical criterion for distinguishing physical properties from representational artifacts.

**What must be demonstrated:**

- A non-circular equivalence relation.
- A well-defined normalization procedure.
- An emergence map.
- A proof of observable invariance.

### H2. Emergent Temporal Ordering

**Hypothesis:**

Physical temporal ordering may emerge from a subset of structural dependencies in the normalized relational substrate.

A possible mathematical starting point is a partial order:

\[
a\prec b
\]

satisfying:

- Irreflexivity.
- Transitivity.
- Asymmetry.

A partial order can encode an ordering structure without initially assuming a physical clock.

However:

\[
\text{Structural order}\neq\text{Physical time}
\]

Additional conditions are required to establish that such an ordering reproduces physical temporal behavior.

**Potential research direction:**

Investigate whether physical causal order can be reconstructed from normalized relational dependencies.

This is particularly relevant to comparisons with causal set theory.

### H3. Emergent Dimensionality

**Hypothesis:**

Effective dimensionality may be a property of the normalized relational structure rather than a primitive property of the substrate.

One candidate diagnostic is spectral dimension:

\[
d_s(\sigma)
=
-2\frac{d\ln P(\sigma)}{d\ln\sigma}
\]

where \(P(\sigma)\) is a suitable return probability associated with a diffusion process on the relational structure.

A scale-dependent spectral dimension could indicate that the effective dimensionality of an emergent structure changes with scale.

**Potential significance:**

- Investigating whether four-dimensional spacetime can emerge from a more general relational substrate.
- Exploring scale-dependent dimensionality.
- Comparing normalized relational structures with known approaches to quantum gravity.

**Important limitation:**

Spectral dimension is a structural diagnostic. It is not automatically equivalent to the physical dimension of space or spacetime.

A diffusion operator and its physical interpretation must be derived or justified.

### H4. Emergent Conservation Laws

**Hypothesis:**

Some conservation laws may arise from symmetries of the normalized relational structure and its dynamics.

A possible research question is:

Can substrate-level invariants induce symmetries in an effective physical description?

The relationship to Noether's theorem is important.

However, the existence of an invariant alone does not establish a physical conservation law.

A suitable dynamical structure, symmetry, and action or equivalent formalism are required.

**Potential significance:**

This may help investigate why certain physical quantities are conserved and under what conditions those conservation laws can emerge.

### H5. Emergent Locality

**Hypothesis:**

Physical locality may emerge from relational proximity.

One possible starting point is a relational distance:

\[
d_R(a,b)
\]

which could be constructed from shortest paths, weighted relations, or another structural measure.

An effective neighborhood could then be defined as:

\[
\mathcal N_r(a)
=
\{b\mid d_R(a,b)\leq r\}
\]

**Potential significance:**

- Deriving effective spatial neighborhoods.
- Investigating the emergence of local interactions.
- Studying the relationship between connectivity and effective geometry.

**Important limitation:**

Graph distance is not automatically physical distance.

The emergence model must establish why the chosen relational distance corresponds to measurable spatial separation.

### H6. Relational Universality

**Hypothesis:**

Different microscopic substrate configurations may produce the same normalized relational structure and therefore the same effective macroscopic physics.

A proposed principle is:

**Relational Universality Principle (RUP)**

> All admissible substrate configurations belonging to the same RNF equivalence class produce identical physical observables under a specified emergence model.

Formally:

\[
\mathcal R_1\sim\mathcal R_2
\Rightarrow
\mathcal O(\mathcal R_1)=\mathcal O(\mathcal R_2)
\]

This is a proposed principle, not an established property of UARS.

It could provide a framework for investigating whether different microscopic realizations belong to the same effective physical universality class.

A stronger version would investigate whether different normalized structures can also converge toward the same macroscopic behavior under a suitable coarse-graining procedure.

That would require an explicit renormalization or coarse-graining framework.

---

## 8. Connection to UARS Relational Gravity (URG)

URG investigates whether gravitational phenomena can be described through relational structures and emergent causal propagation.

RNF could provide a mathematical foundation for identifying which substrate-level relational properties are relevant to emergent geometry.

A proposed architecture is:

\[
\mathcal R
\xrightarrow{N}
\mathcal R^*
\xrightarrow{C}
\mathcal C
\xrightarrow{G}
g_{\mu\nu}^{\mathrm{eff}}
\]

where:

- \(\mathcal R\) is the underlying relational structure.
- \(N\) is relational normalization.
- \(\mathcal R^*\) is the normalized structure.
- \(C\) identifies an emergent causal structure.
- \(G\) reconstructs an effective metric.
- \(g_{\mu\nu}^{\mathrm{eff}}\) is the resulting effective spacetime metric.

The central research question becomes:

> Can the effective spacetime geometry be reconstructed from invariant properties of a normalized relational substrate?

A candidate consistency condition is:

\[
N(\mathcal R_1)=N(\mathcal R_2)
\Rightarrow
g_{\mu\nu}^{\mathrm{eff}}(\mathcal R_1)
\simeq
g_{\mu\nu}^{\mathrm{eff}}(\mathcal R_2)
\]

Here, \(\simeq\) must be defined appropriately.

It might mean equality up to coordinate transformations, or equivalence under a more general physical identification.

This condition would connect RNF to the central URG question of how effective spacetime geometry emerges.

It does not yet solve the gravitational field equations or demonstrate agreement with General Relativity.

### A particularly interesting possibility

If effective geometry depends only on normalized relational invariants, then microscopic representational differences may be physically unobservable.

This would provide a principled distinction between:

- Substrate-level structure.
- Emergent causal structure.
- Effective spacetime geometry.
- Coordinate-dependent descriptions.

Such a separation may be useful when investigating whether physical spacetime is fundamental or emergent.

---

## 9. Relationship to Existing Research

RNF should be developed in dialogue with existing mathematical and physical frameworks.

### 9.1 Category Theory

Category theory provides tools for describing structures through objects, morphisms, equivalence, and universal properties.

Relevant concepts include:

- Isomorphisms.
- Equivalences of categories.
- Quotient constructions.
- Factorization systems.
- Universal properties.
- Canonical constructions.

A categorical formulation may eventually provide a more general foundation for RNF than graph normalization alone.

### 9.2 Causal Set Theory

Causal set theory provides an important comparison.

Its central structure is a locally finite partially ordered set.

The order encodes causal relations, while cardinality is related to spacetime volume in the continuum approximation.

This makes causal set theory particularly relevant to H2 and URG.

However, UARS should not simply reproduce causal set theory.

A key difference in the proposed UARS research program is that the underlying substrate is not assumed to possess physical causal order from the outset.

The possibility that causal order itself emerges remains open.

### 9.3 Relational Quantum Mechanics

Relational approaches to quantum mechanics investigate the role of relations, observers, reference systems, and relational observables.

These approaches may help clarify how physically meaningful quantities can be defined without treating every description as absolute.

They are relevant to the interpretation of relational invariance and the construction of observables.

### 9.4 Relational Observables and Quantum Reference Frames

Research on relational observables and quantum reference frames provides mathematical tools for studying how physical descriptions change when the reference system changes.

This is relevant to RNF-G.

The research should investigate whether a normalized relational description can separate physical content from reference-frame-dependent representation.

### 9.5 Renormalization and Universality

Renormalization theory provides a useful comparison for H6.

Different microscopic systems can exhibit the same macroscopic behavior.

RNF may provide a structural way to identify equivalent microscopic descriptions, while renormalization investigates how structures evolve under scale transformations.

These ideas should remain distinct:

- RNF identifies equivalence under a specified structural relation.
- Coarse-graining changes the level of description.
- Renormalization studies the behavior of effective theories across scales.

A future UARS framework may need all three.

---

## 10. What Remains Unproven

The following questions are fundamental research obligations.

### Mathematical questions

1. What is the precise mathematical definition of a UARS relational structure?
2. Which transformations are admissible?
3. How is structural equivalence defined?
4. Does a canonical normal form exist for the chosen structure class?
5. Is normalization computable?
6. Does normalization terminate?
7. Is the result unique?
8. Which invariants must be preserved?
9. Can RNF be formulated categorically?
10. Can RNF be extended to infinite or dynamically generated relational structures?

### Ontological questions

1. Is the normalized relational structure sufficient to define the identity of a system?
2. Is there an irreducible relational structure underlying physical reality?
3. Does physical existence require any primitive temporal ordering?
4. Can physical causality emerge from an initially achronous substrate?
5. Is physical spacetime an emergent representation of normalized relational information?

### Physical questions

1. Can dimensionality be derived from relational invariants?
2. Can effective metric geometry be reconstructed?
3. Can physical time be derived rather than assumed?
4. Can known conservation laws be recovered?
5. Can General Relativity be recovered in the appropriate limit?
6. Can quantum behavior be derived or consistently incorporated?
7. Does the framework produce any experimentally distinguishable predictions?

Until these questions are answered, RNF should be treated as a proposed mathematical research direction rather than a completed physical theory.

---

## 11. Proposed Research Roadmap

### RNF-01: Formal Relational Structure

**Objective:** Define the mathematical substrate on which RNF operates.

Tasks:

- Define relational structures.
- Define admissible transformations.
- Define structural equivalence.
- Distinguish isomorphism from broader equivalence.
- Establish the relevant invariants.

Deliverable:

`RNF_FORMAL_MODEL.md`

### RNF-02: Normalization Theory

**Objective:** Construct a valid normalization operator.

Tasks:

- Define normalization rules.
- Investigate termination.
- Investigate confluence.
- Establish idempotence.
- Investigate canonicality.
- Identify computational complexity.

Deliverable:

`RNF_NORMALIZATION.md`

### RNF-03: Invariant Analysis

**Objective:** Identify the structural properties that survive normalization.

Tasks:

- Classify relational invariants.
- Distinguish local and global invariants.
- Investigate symmetry preservation.
- Investigate information loss.
- Define structural equivalence classes.

Deliverable:

`RNF_INVARIANTS.md`

### RNF-04: Emergence Mapping

**Objective:** Investigate how normalized relational structures can generate higher-level structures.

Tasks:

- Define candidate emergence mappings.
- Investigate structural ordering.
- Explore relational distance.
- Investigate spectral dimension.
- Explore causal reconstruction.

Deliverable:

`RNF_EMERGENCE.md`

### RNF-05: Physical Correspondence

**Objective:** Establish whether RNF can support a physically meaningful model.

Tasks:

- Define physical observables.
- Investigate effective geometry.
- Connect to URG.
- Test consistency with General Relativity.
- Identify possible deviations from established physics.

Deliverable:

`RNF_PHYSICAL_CORRESPONDENCE.md`

### RNF-06: Predictions and Falsifiability

**Objective:** Derive quantitative predictions.

Tasks:

- Define a complete dynamical or probabilistic model.
- Derive observable quantities.
- Identify parameter ranges.
- Compare with existing experimental constraints.
- Identify possible distinguishing experiments.

Deliverable:

`RNF_PREDICTIONS.md`

---

## 12. Initial Research Experiments

Before attempting a physical theory, RNF should be tested on small mathematical structures.

### Experiment A: Graph Isomorphism Normalization

Generate different labeled representations of the same graph.

Verify:

\[
\mathcal R_1\simeq\mathcal R_2
\Rightarrow
N(\mathcal R_1)=N(\mathcal R_2)
\]

This tests representation independence under relabeling.

### Experiment B: Redundancy Elimination

Construct relational structures containing explicitly designated redundant representations.

Investigate whether normalization removes redundancy without changing the selected invariants.

The definition of redundancy must be independent of the desired result.

### Experiment C: Normalization Stability

Apply normalization repeatedly:

\[
\mathcal R_1=N(\mathcal R)
\]

\[
\mathcal R_2=N(\mathcal R_1)
\]

Verify:

\[
\mathcal R_1=\mathcal R_2
\]

This tests idempotence.

### Experiment D: Relational Universality

Construct multiple microscopic structures and investigate whether they map to the same normalized form.

Then investigate whether they share the same derived structural observables.

This is a first mathematical test of the proposed Relational Universality Principle.

### Experiment E: Emergent Structural Dimension

Apply suitable diffusion operators to normalized graphs.

Calculate spectral dimension across different scales.

Investigate whether the resulting dimensional behavior is stable under admissible representational transformations.

This experiment tests a structural diagnostic, not physical spacetime dimensionality.

---

## 13. The Most Interesting Potential Prediction

One of the most interesting possibilities is that the microscopic representation of reality may be fundamentally non-unique.

Different substrate configurations could represent the same irreducible relational structure.

If the emergence mapping depends only on that structure, then these configurations would be physically indistinguishable.

Formally:

\[
N(\mathcal R_1)=N(\mathcal R_2)
\]

and:

\[
F(N(\mathcal R_1))=F(N(\mathcal R_2))
\]

This would mean that physical reality is insensitive to certain microscopic representational differences.

However, this is not yet an experimentally testable prediction.

To become one, UARS must specify:

1. Which microscopic configurations are admissible.
2. Which configurations are equivalent.
3. How physical observables are derived.
4. Whether the equivalence classes carry probabilities or dynamical weights.
5. Whether any measurable phenomenon distinguishes RNF from existing theories.

A second promising direction is **universality under admissible local rewrites**.

If different microscopic relational structures converge to the same macroscopic behavior under a well-defined rewriting or coarse-graining process, UARS could potentially explain why very different microscopic realizations produce the same effective physical laws.

This would connect RNF with renormalization and universality.

---

## 14. Proposed Foundational Principle

The following is a proposed principle for investigation:

> Physical reality may be determined not by the quantity or representation of relational information, but by the irreducible invariant structure preserved under relational normalization.

A more conservative mathematical formulation is:

> A physical emergence model should depend only on explicitly defined invariant properties of the normalized relational substrate.

The second formulation is a methodological requirement.

The first is a stronger ontological hypothesis.

They should not be treated as equivalent.

---

## 15. Conclusion

Relational Normal Forms may provide a useful mathematical bridge between the abstract UARS substrate and emergent physical structures.

Its immediate value is not that it already predicts new physical phenomena.

Its value is that it introduces a precise research question:

**What is the irreducible relational information from which an effective physical description can be constructed?**

The first objective is to develop a mathematically rigorous normalization framework.

Only after establishing structural equivalence, normalization properties, and an emergence mapping should the research move toward physical predictions.

If successful, RNF could become a foundational component of UARS and a mathematical interface between:

- The achronous relational substrate.
- Emergent causal structure.
- Effective geometry.
- UARS Relational Gravity.
- Potentially emergent physical laws.

The long-term ambition is to investigate whether physical reality can be reconstructed from invariant relational structure without assuming physical spacetime as a primitive.

---

## 16. Selected References

The following works provide relevant mathematical and physical context. They do not establish RNF or UARS; they are starting points for comparison.

1. **Surya, S. (2019).** *The causal set approach to quantum gravity.* Living Reviews in Relativity.  
   https://doi.org/10.1007/s41114-019-0023-1

2. **Bombelli, L., Lee, J., Meyer, D., & Sorkin, R. D. (1987).** *Space-Time as a Causal Set.* Physical Review Letters, 59, 521–524.  
   https://doi.org/10.1103/PhysRevLett.59.521

3. **Chataignier, L. (2021).** *Relational observables, reference frames, and conditional probabilities.* Physical Review D, 103, 026013.  
   https://doi.org/10.1103/PhysRevD.103.026013

4. **Höhn, P. A., Smith, A., & Lock, M. P. E. (2021).** *The Trinity of Relational Quantum Dynamics.* Physical Review D, 104, 066001.  
   https://doi.org/10.1103/PhysRevD.104.066001

5. **Rovelli, C. (1996).** *Relational Quantum Mechanics.* International Journal of Theoretical Physics, 35, 1637–1678.  
   https://doi.org/10.1007/BF02302261

6. **Gutiérrez, J. (2024).** *Normal Forms for Connectedness in Categories.*  
   Relevant to categorical approaches to normal forms and structural equivalence.

---

## 17. Terminology

| Term | Meaning |
|---|---|
| UARS | Universal Atemporal Relational Substrate |
| URG | UARS Relational Gravity |
| RNF | Relational Normal Forms |
| RNF-S | Structural Normalization |
| RNF-G | Gauge or Representational Normalization |
| RNF-O | Ontological Normalization |
| RUP | Relational Universality Principle |
| Relational structure | A mathematical system defined by elements and relations |
| Structural equivalence | Equivalence under a specified class of admissible transformations |
| Normalization | Mapping a structure to a normalized representation |
| Emergence mapping | Mapping from normalized relational structures to higher-level descriptions |

---

**Research status:** Exploratory. The definitions, principles, and hypotheses in this document are proposals for formal investigation. No claim is made that RNF has already derived spacetime, gravity, quantum mechanics, or experimentally verified predictions.
