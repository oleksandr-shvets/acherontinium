"""Small finite rewrite model for relational computational systems.

Node identifiers are representational labels. RNF canonicalization quotients
only by their permutation; rule names remain semantic references for now.
"""

from __future__ import annotations

from dataclasses import dataclass, field, replace
from itertools import permutations
import json
from typing import Iterable, Literal, Union


Action = Literal["set_state", "add_node", "add_relation", "remove_relation", "apply_effects"]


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
class NodePattern:
    variable: str
    state: str | None


@dataclass(frozen=True, order=True)
class RelationPattern:
    source: str
    kind: str
    target: str


@dataclass(frozen=True, order=True)
class StateEffect:
    variable: str
    state: str


@dataclass(frozen=True, order=True)
class CreateNodeEffect:
    variable: str
    state: str


@dataclass(frozen=True, order=True)
class RelationEffect:
    action: Literal["add", "remove"]
    source: str
    kind: str
    target: str


RuleEffect = Union[StateEffect, CreateNodeEffect, RelationEffect]


@dataclass(frozen=True, order=True)
class RewriteRule:
    name: str
    source_state: str
    action: Action
    target_state: str | None = None
    relation_kind: str | None = None
    context_nodes: tuple[NodePattern, ...] = ()
    context_relations: tuple[RelationPattern, ...] = ()
    relation_source_variable: str = "$self"
    relation_target_variable: str | None = None
    effects: tuple[RuleEffect, ...] = ()


@dataclass(frozen=True, order=True)
class MetaRule:
    name: str
    trigger_state: str
    action: Literal["add_rule", "remove_rule", "construct_rule"]
    rule: RewriteRule | None = None
    rule_name: str | None = None
    descriptor_id: str | None = None


def encode_rule_description(rule: RewriteRule, root_id: str) -> tuple[tuple[Node, ...], tuple[Relation, ...]]:
    """Encode a RewriteRule as a root node linked to a typed JSON payload node.

    This is a lossless serialization baseline. The payload is stored in a node
    state (not its identifier), so node relabeling preserves its semantics.
    """
    effects: list[dict[str, str]] = []
    for effect in rule.effects:
        if isinstance(effect, StateEffect):
            effects.append({"type": "state", "variable": effect.variable, "state": effect.state})
        elif isinstance(effect, CreateNodeEffect):
            effects.append({"type": "create", "variable": effect.variable, "state": effect.state})
        elif isinstance(effect, RelationEffect):
            effects.append({
                "type": "relation", "action": effect.action, "source": effect.source,
                "kind": effect.kind, "target": effect.target,
            })
        else:
            raise TypeError(f"Unsupported rule effect: {type(effect).__name__}")
    data = {
        "name": rule.name,
        "source_state": rule.source_state,
        "action": rule.action,
        "target_state": rule.target_state,
        "relation_kind": rule.relation_kind,
        "context_nodes": [[item.variable, item.state] for item in rule.context_nodes],
        "context_relations": [[item.source, item.kind, item.target] for item in rule.context_relations],
        "relation_source_variable": rule.relation_source_variable,
        "relation_target_variable": rule.relation_target_variable,
        "effects": effects,
    }
    payload = json.dumps(data, sort_keys=True, separators=(",", ":"))
    payload_id = f"{root_id}:payload"
    return (
        (Node(root_id, "rule-description"), Node(payload_id, f"rule-description-payload:{payload}")),
        (Relation(root_id, "describes-rule", payload_id),),
    )


def decode_rule_description(state: "SystemState", root_id: str) -> RewriteRule:
    """Decode one well-formed rule-description subgraph or raise ValueError."""
    nodes = {node.id: node for node in state.nodes}
    if root_id not in nodes or nodes[root_id].state != "rule-description":
        raise ValueError("Missing rule-description root")
    targets = [
        edge.target for edge in state.relations
        if edge.source == root_id and edge.kind == "describes-rule"
    ]
    if len(targets) != 1 or targets[0] not in nodes:
        raise ValueError("Rule-description root must link to exactly one payload")
    prefix = "rule-description-payload:"
    payload_state = nodes[targets[0]].state
    if not payload_state.startswith(prefix):
        raise ValueError("Rule-description payload has the wrong node type")
    try:
        data = json.loads(payload_state[len(prefix):])
        if set(data) != {
            "name", "source_state", "action", "target_state", "relation_kind",
            "context_nodes", "context_relations", "relation_source_variable",
            "relation_target_variable", "effects",
        }:
            raise ValueError("Unexpected rule-description fields")
        string_fields = (
            "name", "source_state", "action", "relation_source_variable",
        )
        if any(not isinstance(data[field], str) for field in string_fields):
            raise ValueError("Rule-description scalar fields must be strings")
        if data["target_state"] is not None and not isinstance(data["target_state"], str):
            raise ValueError("target_state must be a string or null")
        if data["relation_kind"] is not None and not isinstance(data["relation_kind"], str):
            raise ValueError("relation_kind must be a string or null")
        if data["relation_target_variable"] is not None and not isinstance(data["relation_target_variable"], str):
            raise ValueError("relation_target_variable must be a string or null")
        if data["action"] not in {"set_state", "add_node", "add_relation", "remove_relation", "apply_effects"}:
            raise ValueError("Unknown rewrite action")
        if not isinstance(data["context_nodes"], list) or not isinstance(data["context_relations"], list) or not isinstance(data["effects"], list):
            raise ValueError("Rule pattern and effect fields must be lists")
        for item in data["context_nodes"]:
            if not isinstance(item, list) or len(item) != 2 or not isinstance(item[0], str):
                raise ValueError("Malformed node pattern")
            if item[1] is not None and not isinstance(item[1], str):
                raise ValueError("Node pattern state must be a string or null")
        for item in data["context_relations"]:
            if not isinstance(item, list) or len(item) != 3 or not all(isinstance(value, str) for value in item):
                raise ValueError("Malformed relation pattern")
        context_nodes = tuple(NodePattern(variable, label) for variable, label in data["context_nodes"])
        context_relations = tuple(RelationPattern(source, kind, target) for source, kind, target in data["context_relations"])
        effects: list[RuleEffect] = []
        for item in data["effects"]:
            if item["type"] == "state" and set(item) == {"type", "variable", "state"}:
                if not isinstance(item["variable"], str) or not isinstance(item["state"], str):
                    raise ValueError("Malformed state effect")
                effects.append(StateEffect(item["variable"], item["state"]))
            elif item["type"] == "create" and set(item) == {"type", "variable", "state"}:
                if not isinstance(item["variable"], str) or not isinstance(item["state"], str):
                    raise ValueError("Malformed node-creation effect")
                effects.append(CreateNodeEffect(item["variable"], item["state"]))
            elif item["type"] == "relation" and set(item) == {"type", "action", "source", "kind", "target"}:
                if item["action"] not in {"add", "remove"} or not all(
                    isinstance(item[field], str) for field in ("source", "kind", "target")
                ):
                    raise ValueError("Malformed relation effect")
                effects.append(RelationEffect(item["action"], item["source"], item["kind"], item["target"]))
            else:
                raise ValueError("Malformed rule effect")
        return RewriteRule(
            name=data["name"], source_state=data["source_state"], action=data["action"],
            target_state=data["target_state"], relation_kind=data["relation_kind"],
            context_nodes=context_nodes, context_relations=context_relations,
            relation_source_variable=data["relation_source_variable"],
            relation_target_variable=data["relation_target_variable"], effects=tuple(effects),
        )
    except (KeyError, TypeError, json.JSONDecodeError) as error:
        raise ValueError("Malformed rule-description payload") from error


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
    matched_nodes: tuple[tuple[str, str], ...] = ()
    changed_nodes: tuple[tuple[str, str, str], ...] = ()
    added_nodes: tuple[Node, ...] = ()
    removed_nodes: tuple[Node, ...] = ()
    added_relations: tuple[Relation, ...] = ()
    removed_relations: tuple[Relation, ...] = ()
    program_change: str | None = None


@dataclass
class Exploration:
    rnf_classes: set[str]
    transitions: list[Transition]
    expansions: int
    truncated: bool
    representatives: dict[str, SystemState] = field(default_factory=dict)
    environment: Environment | None = None


@dataclass(frozen=True)
class RnfCongruenceResult:
    relabelings_checked: int
    canonical_form_preserved: bool
    successor_classes_preserved: bool
    mismatches: tuple[str, ...]

    @property
    def holds(self) -> bool:
        return self.canonical_form_preserved and self.successor_classes_preserved


@dataclass(frozen=True)
class ExplorationCongruenceResult:
    classes_checked: int
    relabelings_checked: int
    violations: tuple[tuple[str, tuple[str, ...]], ...]

    @property
    def holds(self) -> bool:
        return not self.violations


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
        if rule.action not in {"set_state", "add_node", "add_relation", "remove_relation", "apply_effects"}:
            return False
        if rule.source_state not in env.allowed_states:
            return False
        if rule.action in ("set_state", "add_node") and rule.target_state not in env.allowed_states:
            return False
        if rule.action in ("add_relation", "remove_relation") and rule.relation_kind not in env.allowed_relation_kinds:
            return False
        if (
            rule.action in ("add_relation", "remove_relation")
            and rule.relation_target_variable is None
            and rule.target_state not in env.allowed_states
        ):
            return False
        variables = {"$self"}
        variables.update(pattern.variable for pattern in rule.context_nodes)
        for pattern in rule.context_relations:
            variables.add(pattern.source)
            variables.add(pattern.target)
            if pattern.kind not in env.allowed_relation_kinds:
                return False
        if any(
            pattern.state is not None and pattern.state not in env.allowed_states
            for pattern in rule.context_nodes
        ):
            return False
        if any(pattern.variable not in variables for pattern in rule.context_nodes):
            return False
        if any(
            endpoint not in variables
            for pattern in rule.context_relations
            for endpoint in (pattern.source, pattern.target)
        ):
            return False
        if rule.action in ("add_relation", "remove_relation"):
            if rule.relation_source_variable not in variables:
                return False
            if rule.relation_target_variable is not None and rule.relation_target_variable not in variables:
                return False
        if (rule.action == "apply_effects") != bool(rule.effects):
            return False
        created_variables = [effect.variable for effect in rule.effects if isinstance(effect, CreateNodeEffect)]
        if len(created_variables) != len(set(created_variables)) or set(created_variables) & variables:
            return False
        effect_variables = variables | set(created_variables)
        state_targets = [effect.variable for effect in rule.effects if isinstance(effect, StateEffect)]
        if len(state_targets) != len(set(state_targets)):
            return False
        relation_edits = [
            (effect.action, effect.source, effect.kind, effect.target)
            for effect in rule.effects if isinstance(effect, RelationEffect)
        ]
        if len(relation_edits) != len(set(relation_edits)):
            return False
        if any(
            ("add" if action == "remove" else "remove", source, kind, target) in relation_edits
            for action, source, kind, target in relation_edits
        ):
            return False
        for effect in rule.effects:
            if isinstance(effect, (StateEffect, CreateNodeEffect)):
                if not isinstance(effect.variable, str) or not isinstance(effect.state, str):
                    return False
                if effect.state not in env.allowed_states:
                    return False
                if isinstance(effect, StateEffect) and effect.variable not in effect_variables:
                    return False
            elif isinstance(effect, RelationEffect):
                if effect.action not in {"add", "remove"} or not all(
                    isinstance(value, str)
                    for value in (effect.source, effect.kind, effect.target)
                ):
                    return False
                if effect.kind not in env.allowed_relation_kinds:
                    return False
                if effect.source not in effect_variables or effect.target not in effect_variables:
                    return False
    for meta in state.meta_rules:
        if meta.trigger_state not in env.allowed_states:
            return False
        if meta.action == "add_rule":
            if meta.rule is None or meta.rule_name is not None or meta.descriptor_id is not None:
                return False
        elif meta.action == "remove_rule":
            if meta.rule_name is None or meta.rule is not None or meta.descriptor_id is not None:
                return False
        elif meta.action == "construct_rule":
            if meta.descriptor_id is None or meta.rule is not None or meta.rule_name is not None:
                return False
            try:
                decode_rule_description(state, meta.descriptor_id)
            except ValueError:
                return False
        else:
            return False
    return True


def _matches(rule: RewriteRule, state: SystemState) -> list[dict[str, str]]:
    """Return bindings for the rule's relational left-hand-side pattern."""
    matches: list[dict[str, str]] = []
    for focal in state.nodes:
        if focal.state != rule.source_state:
            continue
        bindings = [{"$self": focal.id}]
        for pattern in rule.context_relations:
            next_bindings: list[dict[str, str]] = []
            for binding in bindings:
                for edge in state.relations:
                    if edge.kind != pattern.kind:
                        continue
                    candidate = dict(binding)
                    consistent = True
                    for variable, node_id in ((pattern.source, edge.source), (pattern.target, edge.target)):
                        if variable in candidate and candidate[variable] != node_id:
                            consistent = False
                            break
                        candidate[variable] = node_id
                    if consistent:
                        next_bindings.append(candidate)
            bindings = next_bindings
            if not bindings:
                break
        for pattern in rule.context_nodes:
            next_bindings = []
            for binding in bindings:
                if pattern.variable in binding:
                    matched_node = next(
                        node for node in state.nodes if node.id == binding[pattern.variable]
                    )
                    if pattern.state is None or matched_node.state == pattern.state:
                        next_bindings.append(binding)
                else:
                    for matched_node in state.nodes:
                        if pattern.state is None or matched_node.state == pattern.state:
                            candidate = dict(binding)
                            candidate[pattern.variable] = matched_node.id
                            next_bindings.append(candidate)
            bindings = next_bindings
        for binding in bindings:
            nodes = {node.id: node for node in state.nodes}
            if all(
                pattern.variable in binding
                and (pattern.state is None or nodes[binding[pattern.variable]].state == pattern.state)
                for pattern in rule.context_nodes
            ):
                matches.append(binding)
    unique = {tuple(sorted(binding.items())): binding for binding in matches}
    return [unique[key] for key in sorted(unique)]


def _apply_effects(
    rule: RewriteRule,
    state: SystemState,
    binding: dict[str, str],
    env: Environment,
) -> SystemState | None:
    """Apply a rule's RHS as one atomic update over its matched variables."""
    node_map = {node.id: node for node in state.nodes}
    relations = set(state.relations)
    extended = dict(binding)

    for effect in rule.effects:
        if isinstance(effect, CreateNodeEffect):
            fresh_id = next(
                f"n{index}"
                for index in range(len(node_map) + 1)
                if f"n{index}" not in node_map
            )
            node_map[fresh_id] = Node(fresh_id, effect.state)
            extended[effect.variable] = fresh_id

    for effect in rule.effects:
        if isinstance(effect, StateEffect):
            node_id = extended[effect.variable]
            node_map[node_id] = replace(node_map[node_id], state=effect.state)
        elif isinstance(effect, RelationEffect):
            relation = Relation(extended[effect.source], effect.kind, extended[effect.target])
            if effect.action == "add":
                if relation in relations:
                    return None
                relations.add(relation)
            else:
                if relation not in relations:
                    return None
                relations.remove(relation)

    candidate = SystemState.create(node_map.values(), relations, state.rules, state.meta_rules)
    return candidate if validate(candidate, env) else None


def successors(state: SystemState, env: Environment) -> list[tuple[SystemState, str, bool, tuple[tuple[str, str], ...], str | None]]:
    """Generate every valid one-rule successor in deterministic order."""
    found: dict[tuple[str, bool, str, tuple[tuple[str, str], ...]], tuple[SystemState, str, bool, tuple[tuple[str, str], ...], str | None]] = {}
    nodes = {node.id: node for node in state.nodes}
    relations = set(state.relations)

    for rule in state.rules:
        for binding in _matches(rule, state):
            node = nodes[binding["$self"]]
            matched = tuple(sorted(binding.items()))
            if rule.action == "set_state":
                updated = [
                    replace(item, state=rule.target_state) if item.id == node.id else item
                    for item in state.nodes
                ]
                candidate = SystemState.create(updated, relations, state.rules, state.meta_rules)
                if validate(candidate, env):
                    key = (repr(candidate), False, rule.name, matched)
                    found[key] = (candidate, rule.name, False, matched, None)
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
                    key = (repr(candidate), False, rule.name, matched)
                    found[key] = (candidate, rule.name, False, matched, None)
            elif rule.action == "add_relation":
                if rule.relation_target_variable is not None:
                    targets = [nodes[binding[rule.relation_target_variable]]]
                else:
                    targets = [target for target in state.nodes if target.state == rule.target_state]
                for target in targets:
                    edge = Relation(
                        binding[rule.relation_source_variable],
                        rule.relation_kind or "",
                        target.id,
                    )
                    if edge in relations:
                        continue
                    candidate = SystemState.create(
                        nodes.values(), relations | {edge}, state.rules, state.meta_rules
                    )
                    if validate(candidate, env):
                        key = (repr(candidate), False, rule.name, matched)
                        found[key] = (candidate, rule.name, False, matched, None)
            elif rule.action == "remove_relation":
                if rule.relation_target_variable is not None:
                    exact = Relation(
                        binding[rule.relation_source_variable],
                        rule.relation_kind or "",
                        binding[rule.relation_target_variable],
                    )
                    removable = {exact} if exact in relations else set()
                else:
                    removable = {
                        edge for edge in relations
                        if edge.source == binding[rule.relation_source_variable]
                        and edge.kind == rule.relation_kind
                        and nodes[edge.target].state == rule.target_state
                    }
                if removable:
                    candidate = SystemState.create(
                        nodes.values(), relations - removable, state.rules, state.meta_rules
                    )
                    if validate(candidate, env):
                        key = (repr(candidate), False, rule.name, matched)
                        found[key] = (candidate, rule.name, False, matched, None)
            elif rule.action == "apply_effects":
                candidate = _apply_effects(rule, state, binding, env)
                if candidate is not None:
                    key = (repr(candidate), False, rule.name, matched)
                    found[key] = (candidate, rule.name, False, matched, None)

    present = {node.state for node in state.nodes}
    rule_names = {rule.name for rule in state.rules}
    for meta in state.meta_rules:
        if meta.trigger_state not in present:
            continue
        addition: RewriteRule | None = None
        if meta.action == "add_rule" and meta.rule is not None:
            addition = meta.rule
        elif meta.action == "construct_rule" and meta.descriptor_id is not None:
            try:
                addition = decode_rule_description(state, meta.descriptor_id)
            except ValueError:
                continue
        if addition is not None and addition.name not in rule_names:
            candidate = SystemState.create(
                state.nodes, state.relations, (*state.rules, addition), state.meta_rules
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
            change = (
                f"add rule {addition.name}" if addition is not None
                else f"remove rule {meta.rule_name}"
            )
            key = (repr(candidate), True, meta.name, ())
            found[key] = (candidate, meta.name, True, (), change)

    return [found[key] for key in sorted(found)]


def canonicalize(state: SystemState, max_nodes: int = 8) -> str:
    """Exact canonical form using color refinement and individualization."""
    if len(state.nodes) > max_nodes:
        raise ValueError(f"RNF-S exact canonicalization limited to {max_nodes} nodes")
    ordered_nodes = tuple(sorted(state.nodes))

    def rule_key(rule: RewriteRule) -> tuple:
        names = {"$self", rule.relation_source_variable}
        if rule.relation_target_variable is not None:
            names.add(rule.relation_target_variable)
        for pattern in rule.context_nodes:
            names.add(pattern.variable)
        for pattern in rule.context_relations:
            names.update((pattern.source, pattern.target))
        for effect in rule.effects:
            if isinstance(effect, (StateEffect, CreateNodeEffect)):
                names.add(effect.variable)
            else:
                names.update((effect.source, effect.target))
        created = {
            effect.variable for effect in rule.effects
            if isinstance(effect, CreateNodeEffect)
        }
        variable_ids = {name: f"var:{index}" for index, name in enumerate(sorted(names))}
        incidence_nodes = [
            Node(
                variable_ids[name],
                "variable:self" if name == "$self"
                else "variable:fresh" if name in created
                else "variable",
            )
            for name in names
        ]
        incidence_relations: list[Relation] = []
        constraint_index = 0

        def constraint(label: str, ports: tuple[tuple[str, str], ...]) -> None:
            nonlocal constraint_index
            node_id = f"constraint:{constraint_index}"
            constraint_index += 1
            incidence_nodes.append(Node(node_id, label))
            incidence_relations.extend(
                Relation(node_id, port, variable_ids[variable])
                for port, variable in ports
            )

        for pattern in rule.context_nodes:
            constraint(f"lhs-node:{pattern.state!r}", (("variable", pattern.variable),))
        for pattern in rule.context_relations:
            constraint(
                f"lhs-relation:{pattern.kind}",
                (("source", pattern.source), ("target", pattern.target)),
            )
        constraint("rhs-action-source", (("variable", rule.relation_source_variable),))
        if rule.relation_target_variable is not None:
            constraint("rhs-action-target", (("variable", rule.relation_target_variable),))
        for index, effect in enumerate(rule.effects):
            if isinstance(effect, StateEffect):
                constraint(f"rhs-state:{index}:{effect.state}", (("variable", effect.variable),))
            elif isinstance(effect, CreateNodeEffect):
                constraint(f"rhs-create:{index}:{effect.state}", (("creates", effect.variable),))
            else:
                constraint(
                    f"rhs-relation:{index}:{effect.action}:{effect.kind}",
                    (("source", effect.source), ("target", effect.target)),
                )

        variable_graph = SystemState.create(incidence_nodes, incidence_relations)
        variable_form = canonicalize(variable_graph, max_nodes=max(8, len(incidence_nodes)))
        return (
            rule.name, rule.source_state, rule.action, rule.target_state, rule.relation_kind,
            variable_form,
        )

    def meta_rule_key(meta: MetaRule) -> tuple:
        return (
            meta.name, meta.trigger_state, meta.action, meta.rule_name,
            None if meta.rule is None else rule_key(meta.rule),
        )

    rule_part = tuple(sorted(rule_key(rule) for rule in state.rules))
    meta_part = tuple(sorted(meta_rule_key(meta) for meta in state.meta_rules))

    node_index = {node.id: index for index, node in enumerate(ordered_nodes)}
    node_states = tuple(node.state for node in ordered_nodes)
    relation_set = set(state.relations)
    outgoing: list[list[tuple[str, int]]] = [[] for _ in ordered_nodes]
    incoming: list[list[tuple[str, int]]] = [[] for _ in ordered_nodes]
    for edge in state.relations:
        source = node_index[edge.source]
        target = node_index[edge.target]
        outgoing[source].append((edge.kind, target))
        incoming[target].append((edge.kind, source))

    state_colors = {name: index for index, name in enumerate(sorted(set(node_states)))}
    initial_colors = tuple(state_colors[name] for name in node_states)

    def refine(colors: tuple[int, ...]) -> tuple[int, ...]:
        while True:
            signatures = tuple(
                (
                    colors[index],
                    tuple(sorted((kind, colors[neighbor]) for kind, neighbor in outgoing[index])),
                    tuple(sorted((kind, colors[neighbor]) for kind, neighbor in incoming[index])),
                )
                for index in range(len(ordered_nodes))
            )
            palette = {signature: color for color, signature in enumerate(sorted(set(signatures)))}
            refined = tuple(palette[signature] for signature in signatures)
            if refined == colors:
                return colors
            colors = refined

    def is_transposition_automorphism(left: int, right: int) -> bool:
        if node_states[left] != node_states[right]:
            return False
        left_id, right_id = ordered_nodes[left].id, ordered_nodes[right].id
        swap = {left_id: right_id, right_id: left_id}
        swapped = {
            Relation(swap.get(edge.source, edge.source), edge.kind, swap.get(edge.target, edge.target))
            for edge in relation_set
        }
        return swapped == relation_set

    best_graph: tuple | None = None

    def search(colors: tuple[int, ...]) -> None:
        nonlocal best_graph
        colors = refine(colors)
        groups: dict[int, list[int]] = {}
        for index, color in enumerate(colors):
            groups.setdefault(color, []).append(index)
        ambiguous = [(color, group) for color, group in groups.items() if len(group) > 1]
        if not ambiguous:
            ordering = sorted(range(len(colors)), key=lambda index: colors[index])
            labels = {ordered_nodes[index].id: label for label, index in enumerate(ordering)}
            candidate = (
                tuple(node_states[index] for index in ordering),
                tuple(sorted((labels[e.source], e.kind, labels[e.target]) for e in state.relations)),
            )
            if best_graph is None or candidate < best_graph:
                best_graph = candidate
            return

        _, group = min(ambiguous, key=lambda item: (len(item[1]), item[0]))
        representatives: list[int] = []
        next_color = max(colors, default=-1) + 1
        for index in group:
            if any(is_transposition_automorphism(index, prior) for prior in representatives):
                continue
            representatives.append(index)
            individualized = list(colors)
            individualized[index] = next_color
            search(tuple(individualized))

    search(initial_colors)
    if best_graph is None:
        best_graph = ((), ())
    return repr((best_graph[0], best_graph[1], rule_part, meta_part))


def check_rnf_congruence(state: SystemState, env: Environment) -> RnfCongruenceResult:
    """Check that every node renaming preserves the RNF key and quotient edges."""
    if not validate(state, env):
        raise ValueError("Cannot check RNF congruence for an invalid configuration")
    ids = tuple(node.id for node in state.nodes)
    reference_key = canonicalize(state, env.max_rnf_nodes)

    def successor_classes(configuration: SystemState) -> frozenset[tuple[str, str, bool, str | None]]:
        return frozenset(
            (
                canonicalize(child, env.max_rnf_nodes),
                rule_name,
                is_meta,
                program_change,
            )
            for child, rule_name, is_meta, _, program_change in successors(configuration, env)
        )

    reference_edges = successor_classes(state)
    canonical_ok = True
    successors_ok = True
    mismatches: list[str] = []
    checked = 0
    for permutation in permutations(ids):
        rename = dict(zip(ids, permutation))
        relabeled = SystemState.create(
            (Node(rename[node.id], node.state) for node in state.nodes),
            (Relation(rename[edge.source], edge.kind, rename[edge.target]) for edge in state.relations),
            state.rules,
            state.meta_rules,
        )
        checked += 1
        relabeled_key = canonicalize(relabeled, env.max_rnf_nodes)
        if relabeled_key != reference_key:
            canonical_ok = False
            mismatches.append(f"renaming {rename!r} changed the RNF key")
        relabeled_edges = successor_classes(relabeled)
        if relabeled_edges != reference_edges:
            successors_ok = False
            mismatches.append(f"renaming {rename!r} changed successor classes")
    return RnfCongruenceResult(checked, canonical_ok, successors_ok, tuple(mismatches))


def check_exploration_congruence(
    exploration: Exploration, env: Environment | None = None
) -> ExplorationCongruenceResult:
    """Run the node-renaming congruence check on every explored RNF representative."""
    env = env or exploration.environment
    if env is None:
        raise ValueError("An environment is required for RNF congruence checking")
    violations: list[tuple[str, tuple[str, ...]]] = []
    relabelings_checked = 0
    for key, representative in exploration.representatives.items():
        result = check_rnf_congruence(representative, env)
        relabelings_checked += result.relabelings_checked
        if not result.holds:
            violations.append((key, result.mismatches))
    return ExplorationCongruenceResult(
        classes_checked=len(exploration.representatives),
        relabelings_checked=relabelings_checked,
        violations=tuple(violations),
    )


def explore(initial: SystemState, env: Environment) -> Exploration:
    """Exhaustively explore reachable RNF classes up to max_depth/expansions."""
    if not validate(initial, env):
        raise ValueError("Initial system violates environment constraints")
    initial_key = canonicalize(initial, env.max_rnf_nodes)
    queue: list[tuple[SystemState, int]] = [(initial, 0)]
    seen_depth = {initial_key: 0}
    representatives = {initial_key: initial}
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
        for child, rule_name, is_meta, matched, program_change in successors(state, env):
            child_key = canonicalize(child, env.max_rnf_nodes)
            before_nodes = {node.id: node.state for node in state.nodes}
            after_nodes = {node.id: node.state for node in child.nodes}
            before_objects = {node.id: node for node in state.nodes}
            after_objects = {node.id: node for node in child.nodes}
            changed = tuple(sorted(
                (node_id, before_nodes[node_id], after_nodes[node_id])
                for node_id in before_nodes.keys() & after_nodes.keys()
                if before_nodes[node_id] != after_nodes[node_id]
            ))
            added = tuple(sorted(set(child.relations) - set(state.relations)))
            removed = tuple(sorted(set(state.relations) - set(child.relations)))
            transitions.append(Transition(
                parent_key, child_key, rule_name, is_meta, depth + 1,
                matched,
                changed,
                tuple(after_objects[node_id] for node_id in sorted(after_objects.keys() - before_objects.keys())),
                tuple(before_objects[node_id] for node_id in sorted(before_objects.keys() - after_objects.keys())),
                added,
                removed,
                program_change,
            ))
            if child_key not in seen_depth:
                seen_depth[child_key] = depth + 1
                representatives[child_key] = child
                queue.append((child, depth + 1))

    return Exploration(set(seen_depth), transitions, expansions, truncated, representatives, env)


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
            RewriteRule(
                "marked-left-to-linked",
                "left",
                "set_state",
                "linked",
                context_nodes=(NodePattern("anchor", "anchor"),),
                context_relations=(RelationPattern("$self", "marks", "anchor"),),
            ),
            RewriteRule("linked-to-left", "linked", "set_state", "left"),
            RewriteRule(
                "left-link-anchor", "left", "add_relation", relation_kind="marks",
                context_nodes=(NodePattern("anchor", "anchor"),),
                relation_target_variable="anchor",
            ),
            RewriteRule(
                "left-unlink-anchor", "left", "remove_relation", relation_kind="marks",
                context_nodes=(NodePattern("anchor", "anchor"),),
                context_relations=(RelationPattern("$self", "marks", "anchor"),),
                relation_target_variable="anchor",
            ),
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
        allowed_states=frozenset({"seed", "left", "right", "grown", "linked", "anchor"}),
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
    congruence = check_exploration_congruence(result)
    print(f"RNF relabeling checks: {congruence.relabelings_checked}")
    print(f"RNF congruence holds: {congruence.holds}")
