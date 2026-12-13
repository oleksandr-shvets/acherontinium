# Relational Encoding of a Turing Tape

**Status:** Exact simulation and bootstrap reachability theorems (v0.3)
**Scope:** Deterministic, single-tape Turing machines with left/right/stay moves

## 1. Machine-specific encoding

This section describes the compact representation used by the compiler in turing.py. It is distinct from the data representation used by the fixed five-rule interpreter in Section 3.

Let a machine have finite state set $Q$, tape alphabet $\Gamma$, blank symbol $\square$, transition function $\delta$, initial state $q_0$, and halting states $F$.

A finite represented tape is a directed chain:

\[
L\_\mathrm{end}\;\to\;c_0\;\to\;\cdots\;\to\;c_n\;\to\;R\_\mathrm{end}.
\]

The edge label is `next`. The endpoint nodes have fixed states `boundary:left` and `boundary:right`. A non-head cell containing $a\in\Gamma$ has state `cell:a`. The unique head cell has state `head:q:a`, encoding both the machine state $q$ and the scanned symbol $a$.

The finite chain represents a finite interval of a two-way infinite blank tape. Crossing an endpoint creates a new blank cell between the head and that endpoint. The initial input is a finite chain with the head on its first cell; an empty input is represented by one blank cell.

## 2. Compiling one machine transition

Suppose:

\[
\delta(q,a)=(q',b,R).
\]

For each tape symbol $c\in\Gamma$, the internal-right rule matches:

```text
$self : head:q:a
neighbor : cell:c
next($self, neighbor)
```

and atomically applies:

```text
state($self)   := cell:b
state(neighbor):= head:q':c
```

The left-moving rule matches `next(neighbor, $self)` and updates the two cells symmetrically. A stay move updates `$self` to `head:q':b`.

At the right boundary, the rule matches `next($self, right_boundary)` and atomically:

1. changes `$self` to `cell:b`;
2. creates a node `fresh_head` with state `head:q':blank`;
3. replaces `next($self, right_boundary)` with the two edges `next($self, fresh_head)` and `next(fresh_head, right_boundary)`.

The left-boundary rule is symmetric. The implementation in `turing.py` generates these rules from a finite transition table.

## 3. Fixed-interpreter encoding and simulation theorem

Let \(M=(Q,\Gamma,\square,q_0,F,\delta)\) be a deterministic single-tape machine, where \(\delta:(Q\setminus F)\times\Gamma\rightharpoonup Q\times\Gamma\times\{L,R,S\}\) is a partial function. A machine configuration is \(C=(q,\tau,h)\), with \(q\in Q\), \(h\in\mathbb{Z}\), and \(\tau:\mathbb{Z}\to\Gamma\) equal to \(\square\) except at finitely many positions. Its defined successor for \(\delta(q,\tau(h))=(q',b,d)\) is \(C'=(q',\tau',h')\), where \(\tau'(h)=b\), \(\tau'(i)=\tau(i)\) for \(i\ne h\), and \(h'=h+1\), \(h-1\), or \(h\) for \(d=R,L,S\), respectively.

The fixed interpreter represents \(C\) together with a finite interval \(I=[\ell,r]\subseteq\mathbb{Z}\) containing \(h\) and every nonblank position of \(\tau\). The data graph has:

- exactly one node for each machine state, tape symbol, and move direction;
- exactly one transition-row node for each defined value of \(\delta\), with exactly one from, reads, to, writes, and moves edge to the corresponding value nodes;
- one controller with exactly one pc edge to \(q\), one head edge to cell \(h\), and one blank edge to \(\square\);
- one cell node for each position in \(I\), each with exactly one symbol edge to its tape symbol;
- exactly two boundary nodes and a single next chain from the left boundary, through the cells in interval order, to the right boundary, with no other next edges.

The graph contains no additional data nodes or relations beyond those specified, except for the reserved boot marker in the bootstrap construction. Every cell outside \(I\) is interpreted as blank. Its active object-level rule set is exactly the five fixed interpreter rules returned by interpreter_rules(); in the bootstrapped state, the five add-rule meta-rules are also present but all are disabled once those payloads are installed. Call such a complete system state a **valid encoding** \(E_M(C,I)\). Node identifiers are immaterial; isomorphisms preserve node types, relation labels, and the relational roles of program data. This interval parameter matters: the same infinite tape configuration may have more than one valid finite interval representation.

### Theorem 1 — exact one-step correspondence

For every valid encoding \(E_M(C,I)\):

1. If \(\delta(q,\tau(h))\) is undefined, the fixed relational interpreter has no successor.
2. If \(\delta(q,\tau(h))=(q',b,d)\) is defined, the interpreter has exactly one successor up to node renaming. It is a valid encoding \(E_M(C',I')\) of the prescribed machine successor, where \(I'=I\) unless the head crosses a boundary of \(I\), in which case \(I'\) extends \(I\) by one blank position in that direction.

Thus every interpreter rewrite from a valid encoding decodes to one machine step, and every defined machine step is realized by one interpreter rewrite. This theorem concerns the fixed five-rule table interpreter, not only the machine-specific compiler.

**Proof.** Let \(x\) be the unique cell selected by the controller's head edge, \(q\) the node selected by pc, and \(a\) the unique symbol selected from \(x\). By validity, the transition table has exactly one row with from \(q\) and reads \(a\) if \(\delta(q,a)\) is defined, and no such row otherwise. A matching interpreter rule must contain this controller, cell, state, symbol, and row because its left-hand pattern requires all of those edges. Therefore no rule matches when the transition is undefined. When defined, the row fixes unique nodes for \(q'\), \(b\), and \(d\).

If \(d=S\), only interpret-stay has a matching direction node. If \(d=R\), the chain has exactly one outgoing next edge from \(x\): it targets either the next cell or the right boundary. In the first case exactly interpret-right matches; in the second exactly interpret-right-extend matches. For \(d=L\), the unique incoming chain edge gives the symmetric two cases and selects exactly one of interpret-left and interpret-left-extend. The move-direction node is unique, so none of the other direction rules can also match.

The selected rule changes the controller's pc edge to \(q'\), changes \(x\)'s symbol edge to \(b\), and moves the controller's head edge to the adjacent cell. For an interior move the target cell already represents the adjacent tape position. At a boundary the extension rule creates exactly one fresh cell, connects it between \(x\) and the boundary, gives it the blank symbol, and points the head to it. In each case the chain, symbol, and controller invariants are preserved; decoding the result gives exactly \((q',\tau',h')\) above. All right-hand-side effects are fixed by the unique match, and the only nondeterministic choice is the identifier of a fresh cell. Any two such identifiers are related by node renaming. This proves existence, uniqueness up to isomorphism, soundness, and completeness for one step.

### Corollary 1 — all finite runs, halting, and outputs

Fix any valid initial encoding \(E_M(C_0,I_0)\). For every finite run \(C_0\to_M C_1\to_M\cdots\to_M C_n\), there is exactly one interpreter path of length \(n\), modulo fresh-node renaming at each step, whose final graph decodes to \(C_n\). Conversely, every interpreter path from this encoding decodes step by step to a machine run. This follows by induction: Theorem 1 supplies the unique next rewrite and preserves validity at each induction step. A configuration with undefined \(\delta(q,\tau(h))\), including every halting state, has no interpreter successor. Tape output is read along the ordered cell chain; a task must specify its output window or end marker.

The theorem assumes the unbounded finite-configuration semantics. The executable environment's node/relation budgets may reject a valid machine successor when a budget is exhausted; that is simulator truncation, not a counterexample to the theorem.

## 4. What the implementation establishes

Run the small boundary-extension example with:

```sh
python3 -m research.relational_evolution.turing
```

It starts on a blank cell, writes `1`, moves right across the represented boundary, and enters a halting state. The bounded explorer finds two relational classes and one transition.

The compiler is machine-specific: it places the finite transition table into the relational rule set. This demonstrates that the rule language can encode and simulate any finite Turing-machine transition table, given the construction above. `universal_interpreter.py` adds a second construction: five fixed relational rules read the transition table as graph data and execute it without compiling machine-specific rules. Section 5 gives the matching computability upper bound under explicit assumptions.

The fixed interpreter is supplied with an encoded finite transition table and input. Its five rewrite rules are fixed independently of that table. Its reference runner still has configurable finite node and step budgets; the mathematical construction allows arbitrarily large finite configurations for each finite computation. The interpreter does not rewrite its own five-rule program, so it does not establish strong autonomy by itself.

`autonomous_bootstrap.py` adds a constructive reachability example, formalized below. Its seed has the encoded machine table and input, a `boot` marker, no object-level rules, and five meta-rules. Each meta-rule adds one of the five fixed interpreter rules. The target rules are explicitly stored in the seed's meta-program; this is a programmed bootstrap, not spontaneous discovery.

### Fixed-interpreter correspondence

Each transition-table row is a node (r) linked to its input state (q), read symbol (a), output state (q'), write symbol (b), and direction. The controller points to its current state and tape head; the head cell points to its current symbol. The fixed rules bind this row by matching the controller's state and scanned symbol against the row's `from` and `reads` relations.

For a deterministic encoded table, at most one row matches the current state/symbol pair. The direction relation selects one of the fixed right, left, or stay rules. That rule updates the controller's state pointer, the current cell's symbol pointer, and the head pointer. At a represented boundary, its companion rule creates a blank cell and reconnects the chain. Theorem 1 gives the full case analysis. The two-row demo exercises right-boundary extension followed by a left move.

### Bootstrap reachability theorem

Let $R=\{\rho_1,\ldots,\rho_5\}$ be the fixed interpreter rules and $\mathcal M=\{\mu_1,\ldots,\mu_5\}$ the corresponding meta-rules. The data graph $D$ contains the encoded machine table, input tape, controller, and one boot marker. For each subset $A\subseteq R$, define $B_A=(D,A,\mathcal M)$: the graph $D$ and meta-program $\mathcal M$ are unchanged, while $A$ is the active object-level rule set. The seed is $B_{\varnothing}$, so it contains no object-level rules.

For any $A\subsetneq R$, choose $\rho_i\in R\setminus A$. Its meta-rule $\mu_i$ is enabled because boot remains present; the operational add_rule action is enabled because $\rho_i$ is absent. Applying $\mu_i$ changes only the object-level rule set, yielding exactly $B_{A\cup\{\rho_i\}}$. Thus every edge adds one distinct rule and preserves all program, input, and tape data and all meta-rules. By induction on $|R\setminus A|$, every $B_A$ reaches $B_R$ in exactly $|R\setminus A|$ meta-steps. In particular, $B_{\varnothing}\to^*B_R$ in five steps. Any permutation of the five additions is a valid path, and all such paths end in the same $B_R$ because set additions commute. At $B_R$ no add-rule meta-rule is enabled, since all payloads are already installed.

Theorem 1 applies to the unchanged data graph D once the state reaches B_R. The installed rules then affect later reachability: the demo executes the two encoded transitions and reaches halt with tape ('1','0'). This is strong autonomy in the project's operational sense: enabled internal rewrites change the active program, and that program licenses later computation. The seed already contains every target rule body inside its meta-rules, so this establishes a programmed bootstrap from a specific seed, not spontaneous discovery, a seed-independent principle, or derivation of the meta-program from simpler laws. The lexicographic order in the reference runner is only an exploration schedule; it does not remove the other paths from the formal successor graph.

The implementation returns a BootstrapCertificate recording the rule names at each stage, the chosen meta-step names, whether data stayed fixed, and whether the final rule set equals R. It checks each selected edge for a one-rule addition, unchanged nodes/relations/meta-rules, and the declared payload. The certificate validates the displayed execution path; the subset argument above proves reachability for every installation order.

### A stronger bootstrap claim and its measurement

The current theorem proves reachability, not how much information the seed contributes. A finite path can always be hard-coded into a seed, so reachability alone is too weak to establish emergence. For the next comparison, fix a concrete serialization of rule sets and measure description length in that serialization. Call a construction a **compressed bootstrap relative to that encoding** only if:

1. the target interpreter rules are not carried as add-rule payloads in the seed;
2. the same fixed constructor/meta-rule library is used across the target family and is not modified per target;
3. the seed plus that library generates the target rule set through enabled internal rewrites; and
4. the serialized target-specific seed description is shorter than the target rule-set description, with the encoding and counted fields reported.

This is an encoding-relative research criterion, not an invariant notion of information or a proof of spontaneous origin. A stronger algorithmic-information claim would require a fixed reference universal description language and conditional complexity; that quantity is not computable in general. The present bootstrap fails condition 1 by design, so it should be used as a reachability baseline. The next meaningful experiment is to implement one fixed relational constructor and search for compact seeds that cause it to build the interpreter, then prove the constructor's output and bound the seed description.

### Constructor interface to implement

The current `MetaRule` can only add a `RewriteRule` object already stored in its `rule` field. It cannot construct a rule from graph data, so changing only the seed would not yet exercise a constructor. The next model extension needs a fixed constructor action that takes a root identifier for a finite relational rule description and returns the corresponding `RewriteRule`. The description must encode the rule name and source state, action parameters, node and relation patterns, and ordered effects (including fresh-node declarations). Literal values and local variables must be distinguishable, and malformed or incomplete descriptions must be rejected without changing the active rule set.

The constructor is sound when every accepted description produces exactly the rule whose fields it encodes; it is total on the declared well-formed description grammar; and its meta-transition changes only the active rule set. A follow-up proof should show that the generated rules preserve the Turing-encoding invariant and simulate the declared transition table. Only after this interface works should we compare the seed-description length against the generated rule-set length. A graph that merely stores a field-for-field copy of the five rules is a serialization baseline, not evidence of compression.

No temporal variable is used. A machine step and a relational rewrite are paired by a binary relation; a run is a finite path in that relation.

## 5. Upper bound for effective rewrite systems

Consider a relational rewrite system with a finite effective description. Assume:

1. every configuration is a finite relational structure with a finite encoding;
2. each configuration contains only finitely many finite rewrite rules;
3. pattern matching, right-hand-side effects, and admissibility checks are computable;
4. no rule consults an oracle or an uncomputable external choice.

For a given finite configuration, a finite left-hand pattern has only finitely many matches: each pattern variable maps to one of the finitely many nodes. Each match produces a computable, finite set of candidate updates. Therefore the successor relation is effectively enumerable (and finitely branching for this rule language).

A Turing machine can enumerate all finite rewrite derivations from an encoded input configuration by breadth-first search. It checks each reached configuration for a valid output. Thus the input/output graph defined by finite reachability is recursively enumerable. Under the model's functional-output convention—at most one observable output per input—the partial input/output function is partial recursive: the search returns that unique output when one is reachable and does not return when no output is reachable.

This proves an upper bound for the stated effective rule language, including finite rule-set changes, provided generated rule descriptions and their validation remain computable. Combined with the fixed table interpreter, it gives matching lower and upper bounds for Turing-computable partial input/output functions, under the unbounded finite-configuration semantics stated above.

This establishes a fixed universal relational interpreter at the computational level. The separate bootstrap example shows one specified meta-evolution path to it. A seed-independent emergence principle or a derivation of the bootstrap meta-program remains open.

### Simulator bounds versus the mathematical model

The current `Environment` imposes finite `max_nodes` and `max_relations` limits, which restrict the configurations a run may contain. These are useful experimental cutoffs, but a machine with fixed structural caps is not the unbounded tape model used in the proof. The `max_depth` and `max_expansions` values limit search; they can truncate an exploration without changing the underlying rewrite relation. Exact RNF canonicalization also has a node-count limit in the implementation. Remove or abstract these implementation bounds before using the executable explorer for unbounded universality claims.

The enumerator's breadth-first layers are metalevel bookkeeping. The mathematical model itself uses only $C\to_R C'$ and finite reachability $C\to_R^* C'$; neither introduces a physical time coordinate. The standard Turing-machine presentation likewise describes configurations and a one-step relation: [UC Davis, Theory of Computation notes](https://web.cs.ucdavis.edu/~doty/ecs120slides/08a_TuringMachines-deck.html).
