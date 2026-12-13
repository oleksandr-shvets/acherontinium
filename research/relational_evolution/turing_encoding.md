# Relational Encoding of a Turing Tape

**Status:** One-step simulation construction (v0.1)
**Scope:** Deterministic, single-tape Turing machines with left/right/stay moves

## 1. Relational configuration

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

## 3. Simulation relation and proof sketch

Write $E(C)$ for the relational encoding of a machine configuration $C$. Call a relational state **valid** when it has exactly two boundary nodes, one finite `next`-chain between them, cell labels from the machine alphabet, and exactly one head label.

For every valid $C$ and its one-step successor $C'$, the generated rules satisfy:

\[
C\to_M C'\quad\Longleftrightarrow\quad E(C)\to_R E(C')
\]

up to renaming the relational node identifiers.

### Completeness

The unique head label identifies $q$ and $a$. If $\delta(q,a)$ moves toward an existing cell, exactly the rule for that direction and that cell's symbol pattern matches. Its state effects write $b$, place the new head and state $q'$ on the adjacent cell, and preserve the chain. If the adjacent node is a boundary, the boundary rule inserts a blank cell and produces the same tape that the Turing step would see beyond the finite represented interval.

### Soundness

Every generated rule has a left-hand pattern requiring a head label `head:q:a`, so only the unique head can initiate a machine step. Its rule is generated from $\delta(q,a)$. The neighbor pattern distinguishes each possible tape symbol from the endpoint case. The right-hand effects alter only the matched cell, adjacent cell, and (at a boundary) one fresh blank cell. Thus the result is exactly the encoding of the machine's prescribed successor; no other tape cell or transition is changed.

### Halting and outputs

No rules are generated for halting states, so an encoded halting configuration has no machine-step successor. Tape symbols are decoded by reading the chain and ignoring the boundary markers and the `head:q:` prefix. A concrete task must separately specify which finite tape region constitutes its output.

## 4. What the implementation establishes

Run the small boundary-extension example with:

```sh
python3 -m research.relational_evolution.turing
```

It starts on a blank cell, writes `1`, moves right across the represented boundary, and enters a halting state. The bounded explorer finds two relational classes and one transition.

The compiler is machine-specific: it places the finite transition table into the relational rule set. This demonstrates that the rule language can encode and simulate any finite Turing-machine transition table, given the construction above. `universal_interpreter.py` adds a second construction: five fixed relational rules read the transition table as graph data and execute it without compiling machine-specific rules. Section 5 gives the matching computability upper bound under explicit assumptions.

The fixed interpreter is supplied with an encoded finite transition table and input. Its five rewrite rules are fixed independently of that table. Its reference runner still has configurable finite node and step budgets; the mathematical construction allows arbitrarily large finite configurations for each finite computation. The interpreter does not rewrite its own five-rule program, so it does not establish strong autonomy or autonomous reachability of the apex.

`autonomous_bootstrap.py` adds a constructive reachability example. Its seed has the encoded machine table and input, a `boot` marker, no object-level rules, and five meta-rules. Each meta-rule adds one of the five fixed interpreter rules. After five meta-rewrites, the resulting system executes the table. The target rules are explicitly stored in the seed's meta-program; the example proves reachability for this chosen seed, not spontaneous discovery or a generic route from every weaker system.

### Fixed-interpreter correspondence

Each transition-table row is a node (r) linked to its input state (q), read symbol (a), output state (q'), write symbol (b), and direction. The controller points to its current state and tape head; the head cell points to its current symbol. The fixed rules bind this row by matching the controller's state and scanned symbol against the row's `from` and `reads` relations.

For a deterministic encoded table, at most one row matches the current state/symbol pair. The direction relation selects one of the fixed right, left, or stay rules. That rule updates the controller's state pointer, the current cell's symbol pointer, and the head pointer. At a represented boundary, its companion rule creates a blank cell and reconnects the chain. Thus each interpreter transition corresponds to one transition of the table encoded in the input graph. The two-row demo exercises both right-boundary extension and a subsequent left move.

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
