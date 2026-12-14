"""Structural encodings between regimes (regimes.md, section 7).

Extends the translation class of `regimes.py` — relabelings and alphabet
maps — with **gadget encodings**: for each source relation kind, every edge
of that kind is either retyped (depth 0) or replaced by a two-edge chain
through a fresh marker node of a chosen state (depth 1, the standard
auxiliary-node encoding). Rule patterns and effects are translated by the
same gadget, so the translation is uniform per kind, which is what makes
the translated rules sound: a pattern for a depth-1 kind matches exactly
the gadget images of that kind's edges.

Gadget depth 1 is only offered to kinds whose rules never *remove*
relations (markers could not be deleted; the engine has no node removal).
Both MEB inhabitants only change node states, so the restriction is inert
here.

The module answers one question for each direction of the MEB pair: does
some structural encoding remain faithful (isomorphic reachability graphs)?
Everything is enumerated exhaustively within the stated bounds and rerun
by `scripts/tests/test_encoding.py`.

Run from the repository root:
    python -m research.relational_evolution.scripts.lib.encoding
"""
from __future__ import annotations

from dataclasses import dataclass
from itertools import product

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
    validate,
)
from .regimes import (
    Q_KS,
    Q_SS,
    graphs_isomorphic,
    ks_inhabitant,
    ss_inhabitant,
    behavior,
)


@dataclass(frozen=True)
class Gadget:
    """How one source relation kind is encoded in the target regime."""

    kind: str
    depth: int  # 0: retype the edge; 1: route it through a marker node
    target_kind: str
    marker_state: str | None = None  # required when depth == 1

    def __post_init__(self):
        if self.depth not in (0, 1):
            raise ValueError("Gadget depth must be 0 or 1")
        if self.depth == 1 and self.marker_state is None:
            raise ValueError("Depth-1 gadgets need a marker state")


def structural_translations(state: SystemState, env_to: Environment, removable_kinds: set[str]):
    """All (state_map, gadget_map) combinations for `state` into `env_to`.

    Node maps are fixed to the identity: behavior is invariant under node
    relabeling (checked in `regimes.py` tests), so bijections add nothing.
    """
    states_used = sorted({
        node.state for node in state.nodes}
        | {rule.source_state for rule in state.rules}
        | {rule.target_state for rule in state.rules if rule.target_state is not None}
        | {p.state for rule in state.rules for p in rule.context_nodes if p.state is not None}
        | {e.state for rule in state.rules for e in rule.effects
           if isinstance(e, (StateEffect, CreateNodeEffect))}
        | {meta.trigger_state for meta in state.meta_rules})
    kinds_used = sorted({edge.kind for edge in state.relations} | {
        kind for rule in state.rules
        for kind in [rule.relation_kind] if rule.relation_kind
    } | {p.kind for rule in state.rules for p in rule.context_relations}
        | {e.kind for rule in state.rules for e in rule.effects
           if isinstance(e, RelationEffect)})
    target_states = sorted(env_to.allowed_states)
    target_kinds = sorted(env_to.allowed_relation_kinds)
    for state_values in product(target_states, repeat=len(states_used)):
        state_map = dict(zip(states_used, state_values))
        gadget_options = []
        for kind in kinds_used:
            options = [Gadget(kind, 0, tk) for tk in target_kinds]
            if kind in removable_kinds or not _removes_kind(state, kind):
                options += [
                    Gadget(kind, 1, tk, ms)
                    for tk in target_kinds for ms in target_states
                ]
            gadget_options.append(options)
        for gadgets in product(*gadget_options):
            yield state_map, dict(zip(kinds_used, gadgets))


def _removes_kind(state: SystemState, kind: str) -> bool:
    return any(
        isinstance(e, RelationEffect) and e.action == "remove" and e.kind == kind
        for rule in state.rules for e in rule.effects
    )


def translate_structural(
    state: SystemState,
    env_to: Environment,
    state_map: dict[str, str],
    gadget_map: dict[str, Gadget],
) -> SystemState:
    """Apply a gadget encoding to the structure and the rule set."""
    nodes = [Node(n.id, state_map[n.state]) for n in state.nodes]
    relations = []
    marker_id = 0
    for edge in state.relations:
        gadget = gadget_map[edge.kind]
        if gadget.depth == 0:
            relations.append(Relation(edge.source, gadget.target_kind, edge.target))
        else:
            marker = f"m{marker_id}:{edge.source}->{edge.target}"
            marker_id += 1
            nodes.append(Node(marker, gadget.marker_state))
            relations.append(Relation(edge.source, gadget.target_kind, marker))
            relations.append(Relation(marker, gadget.target_kind, edge.target))
    rules = [_translate_rule(rule, state_map, gadget_map) for rule in state.rules]
    meta_rules = [
        MetaRule(
            name=meta.name,
            trigger_state=state_map[meta.trigger_state],
            action=meta.action,
            rule=_translate_rule(meta.rule, state_map, gadget_map) if meta.rule else None,
            rule_name=meta.rule_name,
            descriptor_id=meta.descriptor_id,
        )
        for meta in state.meta_rules
    ]
    return SystemState.create(nodes, relations, rules, meta_rules)


def _translate_rule(rule: RewriteRule, state_map, gadget_map) -> RewriteRule:
    context_nodes = [
        (p.variable, state_map[p.state] if p.state is not None else None)
        for p in rule.context_nodes
    ]
    context_relations: list[tuple[str, str, str]] = []
    extra_nodes: list[tuple[str, str]] = []
    effects: list = []
    used = {p.variable for p in rule.context_nodes} | {"$self"}
    used |= {p.source for p in rule.context_relations} | {p.target for p in rule.context_relations}
    used |= {e.variable for e in rule.effects if hasattr(e, "variable")}
    used |= {e.source for e in rule.effects if isinstance(e, RelationEffect)}
    used |= {e.target for e in rule.effects if isinstance(e, RelationEffect)}
    gadget_index = 0

    def fresh():
        nonlocal gadget_index
        name = f"g{gadget_index}"
        gadget_index += 1
        while name in used:
            name = f"g{gadget_index}"
            gadget_index += 1
        used.add(name)
        return name

    for p in rule.context_relations:
        gadget = gadget_map[p.kind]
        if gadget.depth == 0:
            context_relations.append((p.source, gadget.target_kind, p.target))
        else:
            marker = fresh()
            context_relations.append((p.source, gadget.target_kind, marker))
            context_relations.append((marker, gadget.target_kind, p.target))
            extra_nodes.append((marker, gadget.marker_state))
    for e in rule.effects:
        if isinstance(e, (StateEffect, CreateNodeEffect)):
            effects.append(type(e)(e.variable, state_map[e.state]))
        else:
            gadget = gadget_map[e.kind]
            if gadget.depth == 0:
                effects.append(RelationEffect(e.action, e.source, gadget.target_kind, e.target))
            elif e.action == "add":
                marker = fresh()
                effects.append(CreateNodeEffect(marker, gadget.marker_state))
                effects.append(RelationEffect("add", e.source, gadget.target_kind, marker))
                effects.append(RelationEffect("add", marker, gadget.target_kind, e.target))
            else:
                raise ValueError("Depth-1 gadgets cannot encode relation removal")
    return RewriteRule(
        name=rule.name,
        source_state=state_map[rule.source_state],
        action=rule.action,
        target_state=state_map[rule.target_state] if rule.target_state is not None else None,
        relation_kind=gadget_map[rule.relation_kind].target_kind if rule.relation_kind else None,
        relation_source_variable=rule.relation_source_variable,
        relation_target_variable=rule.relation_target_variable,
        context_nodes=tuple(
            [NodePattern(*p) for p in context_nodes] + [NodePattern(*p) for p in extra_nodes]
        ),
        context_relations=tuple(RelationPattern(*r) for r in context_relations),
        effects=tuple(effects),
    )


def search_structural(state: SystemState, env_from: Environment, env_to: Environment) -> dict:
    """Enumerate every structural encoding; report admissible and faithful."""
    original = behavior(state, env_from)
    admissible = 0
    faithful = []
    for state_map, gadget_map in structural_translations(state, env_to, set()):
        translated = translate_structural(state, env_to, state_map, gadget_map)
        if not validate(translated, env_to):
            continue
        admissible += 1
        if graphs_isomorphic(original, behavior(translated, env_to)):
            faithful.append((state_map, gadget_map))
    return {"admissible": admissible, "faithful": faithful}


def describe(translation) -> str:
    state_map, gadget_map = translation
    gadgets = ", ".join(
        f"{kind}->{g.target_kind}" if g.depth == 0
        else f"{kind}->{g.target_kind}+marker({g.marker_state})"
        for kind, g in sorted(gadget_map.items())
    )
    return f"states{{{', '.join(f'{k}={v}' for k, v in sorted(state_map.items()))}}}; {gadgets}"


def main() -> None:
    for name, state, env_from, env_to in [
        ("(Q_ks, S_ks) -> Q_ss", ks_inhabitant(), Q_KS, Q_SS),
        ("(Q_ss, S_ss) -> Q_ks", ss_inhabitant(), Q_SS, Q_KS),
    ]:
        result = search_structural(state, env_from, env_to)
        print(f"{name}: {result['admissible']} admissible structural encodings, "
              f"{len(result['faithful'])} faithful")
        for translation in result["faithful"][:3]:
            print(f"  e.g. {describe(translation)}")


if __name__ == "__main__":
    main()
