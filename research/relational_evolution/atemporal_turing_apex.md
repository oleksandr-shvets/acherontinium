# Atemporal Turing-Equivalent Apex

**Status:** Formal target with a programmed-seed reachability construction (v0.3)
**Scope:** Relational computation and evolution of system descriptions
**Epistemic status:** A construction program, not a result that UARS exists or that computation is physically realized.

## 1. Target in one sentence

Define a class of autonomously generated relational systems whose full mathematical description contains no time coordinate, while one system in the class has exactly the input/output power of a universal Turing machine.

"No time parameter" means that the base signature contains no $t$, duration, rate, clock, or time-indexed state $C(t)$. It does not mean that every dependency must be unordered: computation still needs a formal precedence relation between configurations. That relation is not assigned a physical or ontological time interpretation.

## 2. Three different levels

Keep these objects separate:

1. **Configuration:** a finite typed relational structure $C$, including local symbols and, when mutable, its active rule set.
2. **Computation relation inside one system:** $C\rightsquigarrow_{\mathfrak S}C'$, when a rule belonging to system $\mathfrak S$ licenses the structural dependency from $C$ to $C'$.
3. **Evolution relation between systems:** $\mathfrak S\Rrightarrow\mathfrak S'$, when an autonomous meta-rewrite changes a system description, such as its relation schema, rule language, or internal program.

The computation relation describes computational capability; the evolution relation describes change in the organization of systems. Neither is a time coordinate, and one must not infer that a system is reached merely because it is higher in a capability ordering.

## 3. Minimal formal signature

Represent a system descriptor as:

\[
\mathfrak S=(\mathcal C,\Pi,\rightsquigarrow,\mathcal I,\mathsf{Enc},\mathsf{Dec}),
\]

where:

- \(\mathcal C\) is a class of finite relational configurations; their size is not globally capped in the theoretical model;
- \(\Pi\) is a finite, effectively specified rule schema, or a rule set stored as part of each configuration;
- \(\rightsquigarrow\subseteq\mathcal C\times\mathcal C\) is the admissible rewrite relation induced by the rules and fixed structural constraints;
- \(\mathcal I\) is the set of invariants and well-formedness conditions;
- \(\mathsf{Enc}\) and \(\mathsf{Dec}\) are effective input and output encodings.

For a self-modifying system, write a configuration as $C=(V,R,\sigma,\Pi_C)$, with $\Pi_C$ itself represented relationally. A meta-rule can then alter $\Pi_C$ through the same general rewrite relation. The complete successor relation must be derivable from the current configuration, its internal rules, and declared fixed constraints; no oracle or externally supplied next-state schedule is allowed.

The base notation is:

\[
C\rightsquigarrow_{\mathfrak S}C',\qquad
C\rightsquigarrow_{\mathfrak S}^{*}C'.
\]

The second expression means that a finite rewrite derivation connects the configurations. A derivation is a mathematical witness of reachability, not a clock reading. Its length can be studied as a complexity measure in a separate analysis, but is not part of the atemporal ontology.

## 4. What “autonomous” means here

Use two explicit predicates rather than treating autonomy as a synonym for computational power:

- **Closed successor generation:** the system's own configuration and internal rules determine its complete set of admissible successors. A scheduler may explore that set in software, but it does not define the system's formal behavior.
- **Strong autonomy (meta-evolution):** some admissible rewrites change the rules or schema that generate later rewrites.

Strong autonomy is a research target for the evolution model. It is not a consequence of Turing completeness: a fixed universal machine can be Turing-complete without rewriting its own program. The desired apex must satisfy both properties if it is to be an autonomously evolving Turing-equivalent system.

Nondeterministic branching is allowed at the structural level. For a function-computing claim, however, the input/output semantics must be explicit: each input has at most one observable output, and an output exists exactly when a finite derivation reaches a valid output configuration. This avoids treating a lucky branch as a computed function.

## 5. Turing equivalence without a time coordinate

Fix effective finite encodings of natural-number inputs and outputs. Let \(\mathrm{PF}(\mathfrak S)\) be the partial functions computed by \(\mathfrak S\) under the input/output convention above. Define:

\[
\mathfrak S\equiv_T\quad\Longleftrightarrow\quad
\mathrm{PF}(\mathfrak S)=\mathrm{PartialRec},
\]

where \(\mathrm{PartialRec}\) is the class of partial recursive functions.

This definition uses finite reachability and effective encodings. It does not require a global variable $t$, elapsed duration, a physical clock, or a function $C(t)$. It does retain formal precedence between rewrites. If even that precedence were forbidden, the standard notion of Turing-equivalent computation would no longer be specified: a Turing machine is defined by configuration dependencies.

To establish \(\mathfrak S\equiv_T\), prove both directions:

1. **Lower bound:** compile a universal Turing machine into the relational rule language, preserving encoded input, reachable output, and halting.
2. **Upper bound:** show that every rule application and every finite relational configuration is effectively checkable, so a Turing machine can enumerate the system's finite derivations and reproduce its observable input/output behavior. No oracle, noncomputable rule choice, or unbounded external resource is available.

For the lower bound, a direct construction can encode a tape as a chain of cell nodes, the scanned cell as a head marker, the control state as a node label, and the transition table as finite local rewrite rules. Tape extension creates a blank cell when the head reaches a represented boundary. A simulation proof must show that each encoded machine configuration corresponds to a relational configuration and that the rewrite relation preserves the machine's output and halting behavior.

## 6. Capability hierarchy and the “apex”

Compare systems by a simulation preorder, not by elapsed time. Write
$\mathfrak S\preceq_{\mathrm{sim}}\mathfrak T$ when an effective encoding into $\mathfrak T$ preserves the observable input/output behavior of $\mathfrak S$. This relation is reflexive and transitive, but need not be total: systems can differ in locality, reversibility, resource use, or structural organization while having incomparable implementations.

Within the universe of systems with finite effective descriptions and no oracle, the proposed computational ceiling is the Turing-equivalence class:

\[
[\mathfrak T]_{\equiv_T}
=\{\mathfrak S:\mathfrak S\equiv_T\}.
\]

This “apex” is an equivalence class of systems, not a unique final machine, a maximum in every structural measure, or an attractor that evolution must reach. Hypercomputational or oracle systems are outside this universe by definition. A concrete programmed-seed construction now proves reachability of a fixed universal relational interpreter from a data-only seed with no object-level rules: [encoding, simulation, and bootstrap proof](turing_encoding.md). The seed's meta-rules already contain all five target rule bodies, so generic emergence from less informative principles remains open.

The model therefore has two distinct structures:

- a **generation graph** $(\mathbf{Sys},\Rrightarrow)$, describing which system descriptions can generate which others;
- a **capability preorder** $(\mathbf{Sys},\preceq_{\mathrm{sim}})$, describing which systems can simulate which computations.

Do not identify an edge in the generation graph with an increase in capability. Evolution may preserve, reduce, or increase computational power.

## 7. Proof obligations for this project

The following claims are independent and should be demonstrated separately:

1. **Well-defined rules:** finite relational patterns induce an effective successor relation.
2. **Autonomous closure:** all candidate successors are generated internally; no environment silently selects a target or supplies a schedule.
3. **Meta-evolution:** at least one rule can change the encoded rule set, and the changed rules affect later reachability.
4. **Turing lower bound:** an explicit relational encoding simulates a universal Turing machine.
5. **Turing upper bound:** every finite derivation can be effectively enumerated, ruling out power above partial recursive computation.
6. **Atemporal signature:** the formal definitions contain no $t$, duration, or physical-clock variable; any implementation counter is clearly marked as exploration bookkeeping.
7. **Seed reachability:** the cited bootstrap theorem proves this for one explicit seed and a preloaded meta-program. Turing completeness of a rule language alone does not show that a weaker or less informed seed discovers a universal program; that broader emergence claim remains open.

## 8. Consequence for the finite reference simulator

The current Python model has explicit caps on node count, exploration depth, and expansions. Those caps make runs inspectable but prevent the implementation from serving as a proof of unbounded Turing completeness. Treat them as laboratory cutoffs. The theoretical model needs unboundedly extensible finite configurations and an effective rule schema; a future implementation can test bounded fragments and compare them with the proof.

The simulator may use a queue, loop counter, or search depth to explore a finite portion of the graph. These belong to the metalevel algorithm. They must not be reintroduced as a fundamental $t$ in the system definition.

## 9. Immediate construction program

1. The fixed-interpreter encoding and exact one-step/all-finite-run simulation proof are given in [turing_encoding.md](turing_encoding.md); the machine-specific compiler encoding is documented separately there.
2. The upper-bound assumptions and effective derivation-enumeration argument are stated in [turing_encoding.md](turing_encoding.md).
3. A programmed meta-rule bootstrap from a data-only seed installs the five interpreter rules and then executes the encoded table; the installation proof and its limitations are stated in [turing_encoding.md](turing_encoding.md).
4. The remaining reachability question is whether a less-informed seed can derive the meta-program or the universal interpreter without carrying their rule bodies in advance.

The first theorem should be the equivalence of one encoded Turing configuration step and one relational rewrite (or a bounded finite rewrite derivation). Claims about physical time, spacetime, or UARS realization are outside this theorem.

## References

- A transition system is commonly presented as a configuration set with a binary transition relation, with reachability given by the relation's reflexive transitive closure: [Regular Model Checking for Systems with Effectively Regular Reachability Relation](https://drops.dagstuhl.de/storage/00lipics/lipics-vol345-mfcs2025/html/LIPIcs.MFCS.2025.45/LIPIcs.MFCS.2025.45.html).
- A classical construction relates Turing-machine transitions to individual rewrites in a rewriting system: [Finiteness results on rewriting systems](https://numdam.org/item/ITA_1981__15_4_373_0.pdf#page=8).
