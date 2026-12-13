# Relational Encoding of a Turing Tape

**Status:** One-step simulation construction (v0.1)
**Scope:** Deterministic, single-tape Turing machines with left/right/stay moves

## 1. Relational configuration

Let a machine have finite state set (Q), tape alphabet (Gamma), blank symbol (square), transition function (delta), initial state (q_0), and halting states (F).

A finite represented tape is a directed chain:

\[
L\_\mathrm{end}\;\to\;c_0\;\to\;\cdots\;\to\;c_n\;\to\;R\_\mathrm{end}.
\]

The edge label is `next`. The endpoint nodes have fixed states `boundary:left` and `boundary:right`. A non-head cell containing (a\in\Gamma) has state `cell:a`. The unique head cell has state `head:q:a`, encoding both the machine state (q) and the scanned symbol (a).

The finite chain represents a finite interval of a two-way infinite blank tape. Crossing an endpoint creates a new blank cell between the head and that endpoint. The initial input is a finite chain with the head on its first cell; an empty input is represented by one blank cell.

## 2. Compiling one machine transition

Suppose:

\[
\delta(q,a)=(q',b,R).
\]

For each tape symbol (c\in\Gamma), the internal-right rule matches:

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
2. creates a node `fresh_head` with state `head:q':square`;
3. replaces `next($self, right_boundary)` with the two edges `next($self, fresh_head)` and `next(fresh_head, right_boundary)`.

The left-boundary rule is symmetric. The implementation in `turing.py` generates these rules from a finite transition table.

## 3. Simulation relation and proof sketch

Write (E(C)) for the relational encoding of a machine configuration (C). Call a relational state **valid** when it has exactly two boundary nodes, one finite `next`-chain between them, cell labels from the machine alphabet, and exactly one head label.

For every valid (C) and its one-step successor (C'), the generated rules satisfy:

\[
C\to_M C'\quad\Longleftrightarrow\quad E(C)\to_R E(C')
\]

up to renaming the relational node identifiers.

### Completeness

The unique head label identifies (q) and (a). If (delta(q,a)) moves toward an existing cell, exactly the rule for that direction and that cell's symbol pattern matches. Its state effects write (b), place the new head and state (q') on the adjacent cell, and preserve the chain. If the adjacent node is a boundary, the boundary rule inserts a blank cell and produces the same tape that the Turing step would see beyond the finite represented interval.

### Soundness

Every generated rule has a left-hand pattern requiring a head label `head:q:a`, so only the unique head can initiate a machine step. Its rule is generated from (delta(q,a)). The neighbor pattern distinguishes each possible tape symbol from the endpoint case. The right-hand effects alter only the matched cell, adjacent cell, and (at a boundary) one fresh blank cell. Thus the result is exactly the encoding of the machine's prescribed successor; no other tape cell or transition is changed.

### Halting and outputs

No rules are generated for halting states, so an encoded halting configuration has no machine-step successor. Tape symbols are decoded by reading the chain and ignoring the boundary markers and the `head:q:` prefix. A concrete task must separately specify which finite tape region constitutes its output.

## 4. What the implementation establishes

Run the small boundary-extension example with:

```sh
python3 -m research.relational_evolution.turing
```

It starts on a blank cell, writes `1`, moves right across the represented boundary, and enters a halting state. The bounded explorer finds two relational classes and one transition.

The compiler is machine-specific: it places the finite transition table into the relational rule set. This demonstrates that the rule language can encode and simulate any finite Turing-machine transition table, given the construction above. A fixed universal relational machine that interprets an encoded transition table, and the matching upper-bound proof for the full language, are further steps before claiming a single Turing-equivalent autonomous system.

No temporal variable is used. A machine step and a relational rewrite are paired by a binary relation; a run is a finite path in that relation.
