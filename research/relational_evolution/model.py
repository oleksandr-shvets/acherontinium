"""Small finite rewrite model for relational computational systems.

Node identifiers are representational labels. RNF canonicalization quotients
only by their permutation; rule names remain semantic references for now.
"""

from __future__ import annotations

from dataclasses import dataclass, replace
from itertools import permutations
from typing import Iterable, Literal


Action = Literal["set_state", "add_node", "add_relation", "remove_relation"]


@dataclass(frozen=True, order=True)
class Node:
    id: str
    state: str


@dataclass(frozen=True, order=True)
class Relation:
    source: str
    kind: str
    target: str


@dataclass(frozen=True, order=True)
class RewriteRule:
    name: str
    source_state: str
    action: Action
    target_state: str | None = None
    relation_kind: str | None = None


@dataclass(frozen=True, order=True)
class MetaRule:
    name: str
    trigger_state: str
    action: Literal["add_rule", "remove_rule"]
    rule: RewriteRule | None = None
    rule_name: str | None = None


@dataclass(frozen=True)
class SystemState:
    nodes: tuple[Node, ...]
    relations: tuple[Relation, ...] = ()
    rules: tuple[RewriteRule, ...] = ()
    meta_rules: tuple[MetaRule, ...] = ()

    @classmethod
    def create(
        cls,
        nodes: Iterable[Node],
        relations: Iterable[Relation] = (),
        rules: Iterable[RewriteRule] = (),
        meta_rules: Iterable[MetaRule] = (),
    ) -> "SystemState":
        return cls(
            tuple(sorted(nodes)),
            tuple(sorted(set(relations))),
            tuple(sorted(set(rules))),
            tuple(sorted(set(meta_rules))),
        )


@dataclass(frozen=True)
class Environment:
    allowed_states: frozenset[str]
    allowed_relation_kinds: frozenset[str]
    max_nodes: int = 8
    max_relations: int = 32
    max_depth: int = 8
    max_expansions: int = 10_000
    max_rnf_nodes: int = 8


@dataclass(frozen=True)
class Transition:
    parent_rnf: str
    child_rnf: str
    rule_name: str
    meta: bool
    depth: int


@dataclass
class Exploration:
    rnf_classes: set[str]
    transitions: list[Transition]
    expansions: int
    truncated: bool


def validate(state: SystemState, env: Environment) -> bool:
    ids = [node.id for node in state.nodes]
    if len(ids) != len(set(ids)) or len(ids) > env.max_nodes:
        return False
    if len(state.relations) > env.max_relations:
        return False
    node_ids = set(ids)
    if any(node.state not in env.allowed_states for node in state.nodes):
        return False
    if any(
        edge.source not in node_ids
        or edge.target not in node_ids
        or edge.kind not in env.allowed_relation_kinds
        for edge in state.relations
    ):
        return False
    if len({rule.name for rule in state.rules}) != len(state.rules):
        return False
    if len({rule.name for rule in state.meta_rules}) != len(state.meta_rules):
        return False
    for rule in state.rules:
        if rule.source_state not in env.allowed_states:
            return False
        if rule.action in ("set_state", "add_node") and rule.target_state not in env.allowed_states:
            return False
        if rule.action in ("add_relation", "remove_relation") and rule.relation_kind not in env.allowed_relation_kinds:
            return False
        if rule.action in ("add_relation", "remove_relation") and rule.target_state not in env.allowed_states:
            return False
    for meta in state.meta_rules:
        if meta.trigger_state not in env.allowed_states:
            return False
        if meta.action == "add_rule" and meta.rule is None:
            return False
        if meta.action == "remove_rule" and meta.rule_name is None:
            return False
    return True


def successors(state: SystemState, env: Environment) -> list[tuple[SystemState, str, bool]]:
    """Generate every valid one-rule successor in deterministic order."""
    found: dict[tuple[str, bool, str], tuple[SystemState, str, bool]] = {}
    nodes = {node.id: node for node in state.nodes}
    relations = set(state.relations)

    for rule in state.rules:
        for node in state.nodes:
            if node.state != rule.source_state:
                continue
            if rule.action == "set_state":
                updated = [
                    replace(item, state=rule.target_state) if item.id == node.id else item
                    for item in state.nodes
                ]
                candidate = SystemState.create(updated, relations, state.rules, state.meta_rules)
                if validate(candidate, env):
                    found[(canonicalize(candidate, env.max_rnf_nodes), False, rule.name)] = (candidate, rule.name, False)
            elif rule.action == "add_node":
                node_ids = {item.id for item in state.nodes}
                fresh_id = next(f"n{index}" for index in range(len(node_ids) + 1) if f"n{index}" not in node_ids)
                candidate = SystemState.create(
                    (*state.nodes, Node(fresh_id, rule.target_state or "")),
                    relations,
                    state.rules,
                    state.meta_rules,
                )
                if validate(candidate, env):
                    found[(canonicalize(candidate, env.max_rnf_nodes), False, rule.name)] = (candidate, rule.name, False)
            elif rule.action == "add_relation":
                for target in state.nodes:
                    if target.state != rule.target_state:
                        continue
                    edge = Relation(node.id, rule.relation_kind or "", target.id)
                    if edge in relations:
                        continue
                    candidate = SystemState.create(
                        nodes.values(), relations | {edge}, state.rules, state.meta_rules
                    )
                    if validate(candidate, env):
                        found[(canonicalize(candidate, env.max_rnf_nodes), False, rule.name)] = (candidate, rule.name, False)
            elif rule.action == "remove_relation":
                removable = {
                    edge for edge in relations
                    if edge.source == node.id
                    and edge.kind == rule.relation_kind
                    and nodes[edge.target].state == rule.target_state
                }
                if removable:
                    candidate = SystemState.create(
                        nodes.values(), relations - removable, state.rules, state.meta_rules
                    )
                    if validate(candidate, env):
                        found[(canonicalize(candidate, env.max_rnf_nodes), False, rule.name)] = (candidate, rule.name, False)

    present = {node.state for node in state.nodes}
    rule_names = {rule.name for rule in state.rules}
    for meta in state.meta_rules:
        if meta.trigger_state not in present:
            continue
        if meta.action == "add_rule" and meta.rule is not None and meta.rule.name not in rule_names:
            candidate = SystemState.create(
                state.nodes, state.relations, (*state.rules, meta.rule), state.meta_rules
            )
        elif meta.action == "remove_rule" and meta.rule_name in rule_names:
            candidate = SystemState.create(
                state.nodes,
                state.relations,
                (rule for rule in state.rules if rule.name != meta.rule_name),
                state.meta_rules,
            )
        else:
            continue
        if validate(candidate, env):
            found[(canonicalize(candidate, env.max_rnf_nodes), True, meta.name)] = (candidate, meta.name, True)

    return [found[key] for key in sorted(found)]


def canonicalize(state: SystemState, max_nodes: int = 8) -> str:
    """Exact canonical encoding under node relabeling (factorial, small systems only)."""
    if len(state.nodes) > max_nodes:
        raise ValueError(f"RNF-S exact canonicalization limited to {max_nodes} nodes")
    ordered_nodes = tuple(sorted(state.nodes))
    best: tuple | None = None
    for ordering in permutations(ordered_nodes):
        labels = {node.id: index for index, node in enumerate(ordering)}
        node_part = tuple(node.state for node in ordering)
        relation_part = tuple(sorted(
            (labels[e.source], e.kind, labels[e.target]) for e in state.relations
        ))
        rule_part = tuple(sorted(
            (r.name, r.source_state, r.action, r.target_state, r.relation_kind)
            for r in state.rules
        ))
        meta_part = tuple(sorted(
            (
                m.name, m.trigger_state, m.action, m.rule_name,
                None if m.rule is None else (
                    m.rule.name, m.rule.source_state, m.rule.action,
                    m.rule.target_state, m.rule.relation_kind,
                ),
            )
            for m in state.meta_rules
        ))
        candidate = (node_part, relation_part, rule_part, meta_part)
        if best is None or candidate < best:
            best = candidate
    return repr(best)


def explore(initial: SystemState, env: Environment) -> Exploration:
    """Exhaustively explore reachable RNF classes up to max_depth/expansions."""
    if not validate(initial, env):
        raise ValueError("Initial system violates environment constraints")
    initial_key = canonicalize(initial, env.max_rnf_nodes)
    queue: list[tuple[SystemState, int]] = [(initial, 0)]
    seen_depth = {initial_key: 0}
    transitions: list[Transition] = []
    expansions = 0
    truncated = False
    cursor = 0

    while cursor < len(queue):
        if expansions >= env.max_expansions:
            truncated = True
            break
        state, depth = queue[cursor]
        cursor += 1
        if depth >= env.max_depth:
            continue
        expansions += 1
        parent_key = canonicalize(state, env.max_rnf_nodes)
        for child, rule_name, is_meta in successors(state, env):
            child_key = canonicalize(child, env.max_rnf_nodes)
            transitions.append(Transition(parent_key, child_key, rule_name, is_meta, depth + 1))
            if child_key not in seen_depth:
                seen_depth[child_key] = depth + 1
                queue.append((child, depth + 1))

    return Exploration(set(seen_depth), transitions, expansions, truncated)


def demo() -> Exploration:
    """Branching, cyclic demo with rule self-modification and graph rewrites."""
    seed = SystemState.create(
        nodes=[Node("alpha", "seed"), Node("beta", "anchor")],
        rules=[
            RewriteRule("seed-to-left", "seed", "set_state", "left"),
            RewriteRule("seed-to-right", "seed", "set_state", "right"),
            RewriteRule("left-to-seed", "left", "set_state", "seed"),
            RewriteRule("right-to-seed", "right", "set_state", "seed"),
            RewriteRule("grown-to-seed", "grown", "set_state", "seed"),
            RewriteRule("left-link-anchor", "left", "add_relation", "anchor", "marks"),
            RewriteRule("left-unlink-anchor", "left", "remove_relation", "anchor", "marks"),
        ],
        meta_rules=[
            MetaRule(
                "activate-growth",
                trigger_state="anchor",
                action="add_rule",
                rule=RewriteRule("seed-to-grown", "seed", "set_state", "grown"),
            )
        ],
    )
    env = Environment(
        allowed_states=frozenset({"seed", "left", "right", "grown", "anchor"}),
        allowed_relation_kinds=frozenset({"marks"}),
        max_depth=64,
        max_expansions=1_000_000,
    )
    return explore(seed, env)


if __name__ == "__main__":
    result = demo()
    print(f"RNF classes: {len(result.rnf_classes)}")
    print(f"Transitions: {len(result.transitions)}")
    print(f"Expansions: {result.expansions}")
    print(f"Truncated: {result.truncated}")
