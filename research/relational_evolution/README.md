# Atemporal Evolution of Relation Substrate

**Status:** Research model and experimental-environment specification (v0.1)
**Project:** Acherontinium / Relational Normal Forms
**Epistemic status:** Formal-computational proposal. This model does not establish that UARS exists or that its rewrite steps are physical events.

## 1. Purpose

This research direction asks how a computational system represented relationally can generate and modify its own organization under explicit structural constraints, without an external controller specifying each next state or a single target configuration.

The first objective is modest: define a finite, inspectable state space and an experimental environment in which evolutionary behavior can be reproduced and compared. Physical time, spacetime, life, agency, and UARS ontology are not assumed by the simulator.

## 2. Working definition of autonomy

For this project, a system is **autonomously evolving** when:

1. Its current relational state and internal rule set generate candidate successor states.
2. At least some transitions can modify the rule set that generates later candidates (meta-rewriting).
3. The environment constrains admissibility and resources but does not prescribe a unique target state or a complete transition sequence.
4. The system can persist, branch, or terminate according to internally generated transitions and explicit viability conditions.

This is an operational definition for the model. It does not imply consciousness, intention, or ontological independence.

## 3. Minimal formal model

Represent a system configuration as:

\[
X=(V,R,\sigma,\Pi,b),
\]

where:

- \(V\) is a finite set of elements;
- \(R\) is a set of typed, directed or undirected relations over \(V\), including optional n-ary relations in later versions;
- \(\sigma:V\rightarrow S\) assigns local symbolic states from a finite alphabet \(S\);
- \(\Pi\) is the system's rewrite program: a finite set of local rules and meta-rules;
- \(b\) is an optional finite resource account used by the experimental environment.

The relational computational system is \(\mathfrak S=(X,\Rightarrow)\), where \(X\Rightarrow X'\) holds when an enabled rule in \(\Pi\) transforms \(X\) into \(X'\). A rule may inspect a bounded relational neighborhood and then add, remove, or retype nodes, relations, or local states. A meta-rule may add, remove, or modify a rule in \(\Pi\), subject to the same admission checks as other changes.

For the initial model, all sets are finite and every rule has a finite, explicit description. This makes successor generation inspectable. Turing completeness is a separate property to investigate; it is not built into the definition.

## 4. Evolution without a primitive clock

The mathematical model is a directed transition graph whose vertices are configurations and whose edges are admissible rewrites. It need not carry a physical time coordinate.

An implementation may enumerate or sample paths through this graph using a generation counter, work queue, or event scheduler. These are simulation procedures used to explore the model. They are not interpreted as evidence that UARS has a fundamental time or that a rewrite edge is a physical event.

This separates three notions:

- **Rewrite relation:** formal admissibility of \(X\Rightarrow X'\).
- **Exploration order:** the simulator's procedure for visiting configurations.
- **Physical temporal order:** a possible emergent interpretation, outside the initial model.

The more precise target—an autonomous system with Turing-equivalent input/output power and no time coordinate in its formal signature—is defined in [Atemporal Turing-Equivalent Apex](atemporal_turing_apex.md). That note distinguishes rewrites within a system from autonomous evolution between system descriptions, and states the proof obligations for the proposed apex.

## 5. Experimental environment

An environment is a parameterized constraint system:

\[
\mathcal E=(A,B,D,Q),
\]

where:

- \(A\) specifies admissibility constraints, such as maximum degree, allowed relation types, or forbidden motifs;
- \(B\) specifies resource rules, such as a finite rewrite budget or costs for structural changes;
- \(D\) specifies optional perturbations, such as deleting a relation or changing a local state;
- \(Q\) specifies observable quantities recorded for analysis.

The environment may reject a candidate that violates hard constraints. It may apply perturbations according to a declared protocol. It must not silently add a target graph or reward function that makes the desired outcome inevitable.

Environment settings are experimental assumptions, not intrinsic UARS laws. Each run records the full environment configuration and random seed, if sampling is used.

## 6. Candidate generation and retention

At a given configuration \(X\), the environment can enumerate all enabled rewrites or sample a declared subset. Candidate successors pass through the following stages:

1. **Generate:** apply enabled object-level and meta-level rules.
2. **Validate:** enforce syntax, typing, resource, and hard environment constraints.
3. **Normalize for comparison:** map candidates to RNF equivalence classes under a declared equivalence relation.
4. **Retain or branch:** preserve all admissible successors for exhaustive exploration, or use a declared sampling/retention policy for bounded runs.
5. **Record:** store parent relation, applied rule, changed substructure, resource use, and RNF class.

The default scientific baseline should retain every admissible successor in small systems. If a run prunes branches, the pruning policy is part of the experimental model and must be reported.

## 7. RNF interface

RNF is used first as an identity and comparison layer, not as an evolution rule. The baseline equivalence \(\sim_0\) is typed relational isomorphism: two configurations are equivalent when a bijection between their elements preserves local states, relation types, directions, and the rewrite program's structure.

The quotient map is:

\[
q:X\rightarrow [X]_{\sim_0}.
\]

Resource accounts and environment-specific history are excluded from this baseline structural equivalence unless an experiment explicitly includes them. This prevents bookkeeping choices from silently changing structural identity.

Broader RNF relations—such as treating selected substructures as redundant—must be introduced as separate model variants with their own preservation claims. They must not be conflated with isomorphism.

The model should check whether the transition relation respects the chosen equivalence. If \(X_1\sim_0 X_2\), compare their successor classes. A quotient transition system is well-defined only when equivalent representatives have compatible successor classes under the declared semantics. If this fails, record the failure; do not force a canonical answer by construction.

## 8. Selection without a single imposed goal

The initial environment should distinguish hard viability from descriptive measures.

**Hard viability** may include well-formedness, resource bounds, and continued availability of at least one admissible transition. These conditions determine whether a branch remains in the active population.

**Descriptive measures** may include:

- number of distinct successors modulo RNF;
- reachable RNF classes within a bounded exploration depth;
- structural diversity and symmetry;
- rule-set size and rate of meta-rule change;
- persistence under a specified perturbation protocol;
- resource use per distinct successor;
- computational task performance for a separately specified task suite.

These measures should initially be reported as a vector, not collapsed into one scalar fitness. If a later experiment uses weighted selection, its weights are explicit hypotheses and are varied in sensitivity analysis.

## 9. What counts as evolution?

The project separates several phenomena that can look similar in a simulation:

- **State change:** local values or relations change while the rule set remains fixed.
- **Structural evolution:** the relation graph or hypergraph changes.
- **Program evolution:** rules are added, removed, or modified.
- **Population evolution:** multiple branches or systems reproduce, merge, compete, or disappear.
- **Environmental adaptation:** a system's persistence or measured behavior changes under a specified environment.

The minimal model includes state change, structural evolution, and program evolution. Population processes are a later extension; they should not be required to demonstrate autonomous rule modification.

## 10. Initial experiments

### E0 — RNF baseline

Generate small typed relational structures, apply only node relabelings as representational transformations, and verify that isomorphic configurations map to the same comparison class. Measure collisions separately from proven equivalence.

### E1 — Fixed-rule relational evolution

Use a fixed local rewrite set. Explore the complete reachable transition graph for small initial systems. Record branching, terminal configurations, cycles, and RNF-class counts.

### E2 — Meta-rule evolution

Enable a bounded set of meta-rules that can modify local rewrite programs. Compare trajectories and reachable class counts with E1 under matched initial structures and resource budgets.

### E3 — Perturbation and persistence

Apply declared local perturbations and measure return to the same RNF class, transition to another class, or termination. Do not interpret persistence as a universal fitness measure; it is a result under a selected perturbation protocol.

### E4 — Computation capacity

Define finite input/output tasks and resource bounds. Test whether evolved rule systems solve the tasks. Claims of computational universality require a formal construction or proof, not success on a finite benchmark.

## 11. Reproducibility record

Each run should store:

- model and rule-language version;
- initial configuration and its RNF description;
- environment constraints and resource settings;
- candidate enumeration and branch-retention policy;
- perturbation protocol and random seed;
- exploration bound and termination condition;
- all observed configurations or a lossless transition log;
- metric definitions and resulting measurements.

## 12. Scope and limits

This environment is a laboratory for formal relational systems. It can test whether particular rewrite models produce branching, self-modification, persistence, or computational behavior. It cannot by itself establish that these systems instantiate UARS, derive physical time or spacetime, or represent biological evolution.

The simulator's step count is an implementation detail. No physical temporal interpretation follows without an independent emergence map and empirical correspondence.

## 13. Development sequence

1. Freeze the finite relational data model and rule syntax.
2. Specify typed isomorphism for RNF-S and a small worked example.
3. Implement deterministic successor generation and exhaustive exploration for tiny systems.
4. Add meta-rules and bounded resources.
5. Add perturbations, metrics, and run serialization.
6. Compare fixed-rule and self-modifying systems under matched conditions.
7. Only then investigate broader RNF equivalence, population dynamics, or links to L1 emergence.

The first deliverable should be a small reproducible environment, not a claim of general autonomous intelligence or physical emergence.

## 14. Reference implementation

`scripts/lib/model.py` provides the first executable slice of this environment using only the Python standard library. It implements finite node states, directed typed relations, local state/relation rewrites, rule-adding/removing meta-rules, hard size/type constraints, exact node-relabeling canonicalization, and bounded exhaustive exploration.

Rewrite rules can require a left-hand-side context pattern: node-state constraints plus typed relations between named variables (`$self` denotes the focal node). Relation edits on the right-hand side can target those matched variables, so they affect the exact bound pair rather than every node with a matching state label. Each recorded transition includes its pattern match, changed/added/removed nodes, added/removed relations, and any program change. The demo includes a state change enabled only by a matching `marks` relation.

`Exploration` retains one representative per discovered RNF class. `check_rnf_congruence` checks every node renaming of one small configuration; `check_exploration_congruence` applies that check to all retained representatives and verifies that canonical RNF keys and successor classes are preserved. The exhaustive permutation checks are intended for small structures, like the current exact canonicalizer.

RNF canonicalization alpha-renames local variables in rule patterns and effects. Rule and meta-rule names remain semantic identifiers, since meta-rules can refer to them by name.

Atomic multi-effect right-hand sides can update several matched node states, create nodes, and add or remove relations. [Relational Turing tape encoding](turing_encoding.md) specifies both the machine-specific compiler and a fixed table interpreter, proves exact one-step simulation and its finite-run corollary, and states the bootstrap reachability conditions. `scripts/lib/turing.py` generates machine-specific rules and demonstrates right-boundary extension.

`scripts/lib/universal_interpreter.py` uses five fixed relational rules to read a finite Turing transition table stored as graph data, including left/right boundary extension. Its rule set is independent of the encoded machine.

### The five fixed interpreter rules

Each rule starts at the unique `controller`. Its shared pattern follows `pc` to the current machine state `q`, `head` to the current tape cell, and `blank` to the blank-symbol node. The cell's `symbol` edge gives the scanned symbol `a`. A transition-row node must match both `from(q)` and `reads(a)` and supplies `to(q_next)`, `writes(b)`, and a move direction. The rule atomically updates these pointers and relations:

| Rule | Additional match condition | Atomic effect |
| --- | --- | --- |
| `interpret-right` | Direction is right; `next(cell, neighbor)` reaches another tape cell. | Set `pc` to `q_next`, replace the current cell's symbol with `b`, and move `head` to `neighbor`. |
| `interpret-right-extend` | Direction is right; `next(cell, right-boundary)` reaches the right sentinel. | Set `pc` to `q_next`, write `b`, create a blank cell, insert it before the sentinel, and move `head` to it. |
| `interpret-left` | Direction is left; `next(neighbor, cell)` comes from another tape cell. | Set `pc` to `q_next`, replace the current cell's symbol with `b`, and move `head` to `neighbor`. |
| `interpret-left-extend` | Direction is left; `next(left-boundary, cell)` comes from the left sentinel. | Set `pc` to `q_next`, write `b`, create a blank cell, insert it after the sentinel, and move `head` to it. |
| `interpret-stay` | Direction is stay. | Set `pc` to `q_next` and replace the current cell's symbol with `b`; leave `head` on the same cell. |

The two extension rules splice the new cell between the current boundary-adjacent cell and its sentinel. On a valid deterministic table, one row and one direction match; the chain determines whether a move uses an interior or extension rule. The five bootstrap meta-rules that install these object-level rules are separate from this list.

`scripts/autonomous_bootstrap.py` starts with a data-only state and uses five internal meta-rules to install that interpreter, then executes the stored table. In its graph-description mode, each meta-rule points to a rule description in the graph; the generic `construct_rule` action decodes the description and adds the validated rule. `BootstrapCertificate` checks every edge in the displayed path and the exact final rule set. The descriptions currently contain a lossless JSON copy of each target rule, so this is a constructor/serialization baseline, not spontaneous discovery or compression.

Run the built-in demonstration from the repository root:

```sh
python3 -m research.relational_evolution.scripts.lib.model
python3 -m research.relational_evolution.scripts.lib.turing
python3 -m research.relational_evolution.scripts.lib.universal_interpreter
python3 -m research.relational_evolution.scripts.autonomous_bootstrap
```

RNF canonicalization uses color refinement plus individualization for node labels and a typed incidence graph for alpha-renaming local rule variables; it sorts left-hand node/relation conditions because they form conjunctions. The implementation keeps an eight-node default limit. Highly symmetric graphs or pattern-incidence graphs can still require substantial branching. Rule names are retained as semantic program references; alpha-renaming rule identifiers is not yet part of the equivalence relation. The current executable slice does not yet implement perturbation schedules, persistence across serialized runs, n-ary relations, or population-level reproduction.

## 15. Research notes

- [turing_encoding.md](turing_encoding.md): the one-rewrite-per-step Turing encoding, its simulation proofs, and the reachability/bootstrap theorems with their limitations.
- [emergence_note.md](emergence_note.md): why reachability and compression are not evidence of emergence, with controls run against our own constructions.
- [related_work.md](related_work.md): closest prior work and the random-seed meta-rule experiment.
- [regimes.md](regimes.md): structural regimes, the transformation category, the candidate meta-invariants as explicit predicates, one exhaustively checked instance of Meta-Evolutionary Branching — its collapse under structural encodings, and the state-budget conjecture tested on a generated regime family (`scripts/lib/regimes.py`, `scripts/lib/encoding.py`, `scripts/lib/state_conjecture.py`, `scripts/tests/test_regimes.py`, `scripts/tests/test_encoding.py`, `scripts/tests/test_conjecture.py`).
- [replicators.md](replicators.md): pattern, rule, and invariant replication as explicit predicates on reachable configurations, with one constructed, exhaustively checked instance of each (`scripts/lib/replicators.py`, `scripts/tests/test_replicators.py`).
- [handoffs/2026-12-14-UARS-Matrix-Evolution-Research-Export.md](handoffs/2026-12-14-UARS-Matrix-Evolution-Research-Export.md): the UARS Matrix Evolution context package (v1.0) that this research line continues; its terminology constraints (Atemporal, relation-first, atemporal reading of transformation arrows) are binding for the notes above.
