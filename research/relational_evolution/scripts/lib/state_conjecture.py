"""The state-budget conjecture on a generated regime family.

Tests the refined conjecture of regimes.md, section 7.4: under the
structural translation class (relabelings, alphabet maps, gadget
encodings), a faithful encoding exists iff the source's loaded-state
count fits into the target's *total* state budget, inert states
included:

    faithful exists  iff  n_src <= |states(Q_tgt)| = n_tgt + 1.

The naive per-cycle-state form (n_src <= n_tgt) is false: a state map can
conscript the target's inert anchor state into behavior, so (m=1, n=3)
-> (n=2) and (m=1, n=4) -> (n=3) are faithfully translatable. The
kind dimension never blocks: kinds are absorbed by markers.

The family: regime Q(m, n) has kinds k0..k(m-1) and states s0..s(n-1) plus
one inert anchor state. Inhabitant I(m, n): a drive node connected to one
anchor per kind, and one rule per state -- a node in state s_i with an
outgoing k_(i mod m)-edge to the anchor advances to s_((i+1) mod n). The
drive node's state cycles through all n states, so every state is
behaviorally load-bearing; the kinds gate the rules.

For every ordered pair (Q(m_src, n_src) -> Q(m_tgt, n_tgt)) the module runs
the exhaustive structural search of `encoding.py` and reports the counts.
Run from the repository root:

    python -m research.relational_evolution.scripts.lib.state_conjecture
"""
from __future__ import annotations

from .encoding import search_structural
from .model import (
    Environment,
    Node,
    NodePattern,
    Relation,
    RelationPattern,
    RewriteRule,
    SystemState,
)

CAPS = dict(max_nodes=8, max_relations=16, max_depth=32, max_expansions=50_000)

ANCHOR = "a"


def make_regime(m: int, n: int) -> Environment:
    return Environment(
        allowed_states=frozenset({f"s{i}" for i in range(n)} | {ANCHOR}),
        allowed_relation_kinds=frozenset({f"k{j}" for j in range(m)}),
        **CAPS,
    )


def make_inhabitant(m: int, n: int) -> SystemState:
    """Drive node cycling through s0..s(n-1), gated by m kinds."""
    nodes = [Node("c", "s0")] + [Node(f"a{j}", ANCHOR) for j in range(m)]
    relations = [Relation("c", f"k{j}", f"a{j}") for j in range(m)]
    rules = [
        RewriteRule(
            name=f"advance-{i}",
            source_state=f"s{i}",
            action="set_state",
            target_state=f"s{(i + 1) % n}",
            context_nodes=(NodePattern("A", ANCHOR),),
            context_relations=(RelationPattern("$self", f"k{i % m}", "A"),),
        )
        for i in range(n)
    ]
    return SystemState.create(nodes, relations, rules)


def run_pair(m_src: int, n_src: int, m_tgt: int, n_tgt: int) -> dict:
    state = make_inhabitant(m_src, n_src)
    result = search_structural(state, make_regime(m_src, n_src), make_regime(m_tgt, n_tgt))
    return {
        "m_src": m_src, "n_src": n_src, "m_tgt": m_tgt, "n_tgt": n_tgt,
        "admissible": result["admissible"], "faithful": len(result["faithful"]),
    }


def run_state_matrix(ns=(2, 3, 4)) -> list[dict]:
    """The state dimension: m_src = m_tgt = 1, n varies on both sides."""
    return [run_pair(1, n_src, 1, n_tgt) for n_src in ns for n_tgt in ns]


def run_kind_matrix(ns=2) -> list[dict]:
    """The kind dimension: n_src = n_tgt = ns, m varies on both sides."""
    return [run_pair(m_src, ns, m_tgt, ns) for m_src in (1, 2) for m_tgt in (1, 2)]


def run_combined() -> list[dict]:
    """Both dimensions at once: state pressure versus gadget-absorbed kinds."""
    return [
        run_pair(2, 4, 1, 2),   # states overfull, kinds must merge
        run_pair(2, 2, 1, 4),   # states fit, kinds must merge
        run_pair(1, 4, 2, 2),   # states overfull, target kinds richer
    ]


def main() -> None:
    def table(rows, title):
        print(title)
        for r in rows:
            verdict = "faithful" if r["faithful"] else "blocked"
            print(f"  m{r['m_src']}n{r['n_src']} -> m{r['m_tgt']}n{r['n_tgt']}: "
                  f"{r['admissible']:5d} admissible, {r['faithful']:4d} faithful -> {verdict}")

    table(run_state_matrix(), "State dimension (m=1 on both sides):")
    table(run_kind_matrix(), "Kind dimension (n=2 on both sides):")
    table(run_combined(), "Combined:")


if __name__ == "__main__":
    main()
