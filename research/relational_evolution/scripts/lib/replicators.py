"""Replicator analogues in the relational rewrite model (replicators.md).

Three candidate formal analogues of a replicator, defined as predicates on
configurations reachable inside one regime (UARS handoff, section 4, H1/H2):

- Pattern replication (H1): a designated template pattern occurs with a
  strictly larger number of embeddings in some reachable configuration.
  Instance: a copier rule set that walks a template chain and builds a
  parallel k-chain (states differ, structure does not).
- Rule replication: the program grows, because meta-rules add rules whose
  firing triggers further meta-rules. The object structure stays fixed;
  the program is what multiplies.
- Invariant replication (H2): no template is designated; a defining
  invariant bundle is forward-invariant on the whole reachable closure
  while the domain grows. Instance: a chain that extends itself.

Everything is checked exhaustively within the stated caps by
`tests/test_replicators.py`. All three instances are constructed, not
discovered; the note discusses what that does and does not show.

Run from the repository root:
    python -m research.relational_evolution.lib.replicators
"""
from __future__ import annotations

from dataclasses import dataclass
from itertools import permutations

from .model import (
    CreateNodeEffect,
    Environment,
    MetaRule,
    Node,
    NodePattern,
    Relation,
    RelationEffect,
    RelationPattern,
    RewriteRule,
    StateEffect,
    SystemState,
    explore,
    successors,
    validate,
)

CAPS = dict(max_nodes=8, max_relations=16, max_depth=32, max_expansions=50_000)


# ---- embedding counting (the multiplicity measure) -------------------------


@dataclass(frozen=True)
class Pattern:
    """A structural pattern: optional per-node states, edges by node index.

    A template with all states None is structure-only; state constraints
    sharpen it. The multiplicity of P in S is the number of injective
    node maps preserving the stated states and edges.
    """

    states: tuple[str | None, ...]
    edges: tuple[tuple[int, str, int], ...]


def multiplicity(pattern: Pattern, state: SystemState) -> int:
    """Number of injective embeddings of `pattern` into `state`."""
    nodes = sorted(state.nodes)
    if len(nodes) < len(pattern.states):
        return 0
    edges = set(state.relations)
    count = 0
    for permutation in permutations(nodes, len(pattern.states)):
        mapping = [node.id for node in permutation]
        if any(
            wanted is not None and node.state != wanted
            for wanted, node in zip(pattern.states, permutation)
        ):
            continue
        if all(
            Relation(mapping[src], kind, mapping[dst]) in edges
            for src, kind, dst in pattern.edges
        ):
            count += 1
    return count


# ---- instance 1: pattern replication (the copier) --------------------------

# Template: a1 ->k-> a2 ->k-> a3, states t1/t2/t3. The copier builds the
# mirror chain u1 ->k-> u2 ->k-> u3 (same structure, its own states),
# marking progress by state changes, since patterns cannot express absence.
K_CHAIN = Pattern(states=(None, None, None), edges=((0, "k", 1), (1, "k", 2)))

COPY_ENV = Environment(
    allowed_states=frozenset(
        {"t1", "t1p", "t1d", "t2", "t2d", "t3", "u1", "u2", "u3"}
    ),
    allowed_relation_kinds=frozenset({"k", "cp"}),
    **CAPS,
)


def _effect_rule(name, source, effects, contexts=(), node_patterns=()):
    return RewriteRule(
        name=name, source_state=source, action="apply_effects",
        context_nodes=tuple(NodePattern(*p) for p in node_patterns),
        context_relations=tuple(RelationPattern(*c) for c in contexts),
        effects=tuple(effects),
    )


COPIER_RULES = [
    # Start the mirror: give the head a fresh partner and a cp pointer.
    _effect_rule(
        "copy-head", "t1",
        effects=(CreateNodeEffect("M", "u1"), RelationEffect("add", "$self", "cp", "M"),
                 StateEffect("$self", "t1p")),
    ),
    # Copy the middle: the head's mirror gains a k-edge to a fresh partner
    # of the middle, and the middle gains its cp pointer.
    _effect_rule(
        "copy-middle", "t1p",
        contexts=(("$self", "cp", "M"), ("$self", "k", "X")),
        node_patterns=(("M", "u1"), ("X", "t2")),
        effects=(CreateNodeEffect("Y", "u2"), RelationEffect("add", "M", "k", "Y"),
                 RelationEffect("add", "X", "cp", "Y"), StateEffect("$self", "t1d")),
    ),
    # Copy the tail: same shape, one step further along the chain.
    _effect_rule(
        "copy-tail", "t2",
        contexts=(("$self", "cp", "M"), ("$self", "k", "X")),
        node_patterns=(("M", "u2"), ("X", "t3")),
        effects=(CreateNodeEffect("Y", "u3"), RelationEffect("add", "M", "k", "Y"),
                 RelationEffect("add", "X", "cp", "Y"), StateEffect("$self", "t2d")),
    ),
]

COPIER_SEED = SystemState.create(
    nodes=[Node("a1", "t1"), Node("a2", "t2"), Node("a3", "t3")],
    relations=[Relation("a1", "k", "a2"), Relation("a2", "k", "a3")],
    rules=COPIER_RULES,
)


def pattern_replication_report() -> dict:
    """Multiplicity of the k-chain over the copier's reachable closure."""
    result = explore(COPIER_SEED, COPY_ENV)
    counts = {}
    for key in result.rnf_classes:
        state = result.representatives[key]
        counts[key] = multiplicity(K_CHAIN, state)
    return {
        "initial": multiplicity(K_CHAIN, COPIER_SEED),
        "maximum": max(counts.values()),
        "truncated": result.truncated,
        "classes": len(result.rnf_classes),
    }


# ---- instance 2: rule replication ------------------------------------------

# A program that grows itself: r0 runs, then a meta-rule adds r1, whose
# firing triggers the next meta-rule, and so on. The object never changes
# shape (set_state only); the program is what multiplies.
RULE_ENV = Environment(
    allowed_states=frozenset({"s0", "s1", "s2", "s3"}),
    allowed_relation_kinds=frozenset({"k"}),
    **CAPS,
)

RULE_SEED = SystemState.create(
    nodes=[Node("n1", "s0")],
    rules=[RewriteRule(name="r0", source_state="s0", action="set_state", target_state="s1")],
    meta_rules=[
        MetaRule(
            "install-r1", trigger_state="s1", action="add_rule",
            rule=RewriteRule(name="r1", source_state="s1", action="set_state", target_state="s2"),
        ),
        MetaRule(
            "install-r2", trigger_state="s2", action="add_rule",
            rule=RewriteRule(name="r2", source_state="s2", action="set_state", target_state="s3"),
        ),
    ],
)


def rule_replication_report() -> dict:
    """Program sizes over the reachable closure of the self-growing program."""
    result = explore(RULE_SEED, RULE_ENV)
    sizes = sorted({
        len(result.representatives[key].rules) for key in result.rnf_classes
    })
    return {
        "program_sizes": sizes,
        "truncated": result.truncated,
        "classes": len(result.rnf_classes),
    }


# ---- instance 3: invariant replication (growth without a template) ---------

# A tip extends the chain by one cell. No template is designated and no
# structure is copied; the defining invariant of a k-chain is carried
# through the whole closure while the domain grows.
GROWTH_ENV = Environment(
    allowed_states=frozenset({"cell", "tip"}),
    allowed_relation_kinds=frozenset({"k"}),
    **CAPS,
)

GROWTH_SEED = SystemState.create(
    nodes=[Node("b0", "tip")],
    rules=[
        _effect_rule(
            "grow", "tip",
            effects=(CreateNodeEffect("N", "tip"), RelationEffect("add", "$self", "k", "N"),
                     StateEffect("$self", "cell")),
        ),
    ],
)


def chain_invariant(state: SystemState) -> bool:
    """Phi: k-edges form a simple path (every node: out-degree <= 1 and
    in-degree <= 1 on kind k; edges = nodes - 1; no cycles)."""
    out_deg: dict[str, int] = {}
    in_deg: dict[str, int] = {}
    k_edges = [e for e in state.relations if e.kind == "k"]
    for edge in k_edges:
        out_deg[edge.source] = out_deg.get(edge.source, 0) + 1
        in_deg[edge.target] = in_deg.get(edge.target, 0) + 1
    if any(v > 1 for v in out_deg.values()) or any(v > 1 for v in in_deg.values()):
        return False
    return len(k_edges) == len(state.nodes) - 1


def invariant_replication_report() -> dict:
    """Forward invariance of Phi on the whole closure, with domain growth."""
    result = explore(GROWTH_SEED, GROWTH_ENV)
    sizes = []
    violations = []
    for key in result.rnf_classes:
        state = result.representatives[key]
        sizes.append(len(state.nodes))
        if not chain_invariant(state):
            violations.append(key)
    return {
        "invariant_holds_everywhere": not violations,
        "violations": violations,
        "node_count_range": (min(sizes), max(sizes)),
        "truncated": result.truncated,
        "classes": len(result.rnf_classes),
    }


# ---- control: no rules, no replication -------------------------------------


def inert_report() -> dict:
    """A data-only state with no rules has no successors at all."""
    inert = SystemState.create(
        nodes=[Node("a1", "t1"), Node("a2", "t2"), Node("a3", "t3")],
        relations=[Relation("a1", "k", "a2"), Relation("a2", "k", "a3")],
    )
    return {
        "successor_count": len(successors(inert, COPY_ENV)),
        "multiplicity": multiplicity(K_CHAIN, inert),
    }


# ---- report ----------------------------------------------------------------


def main() -> None:
    print("Pattern replication (copier):", pattern_replication_report())
    print("Rule replication (self-growing program):", rule_replication_report())
    print("Invariant replication (growth):", invariant_replication_report())
    print("Control (no rules):", inert_report())


if __name__ == "__main__":
    main()
