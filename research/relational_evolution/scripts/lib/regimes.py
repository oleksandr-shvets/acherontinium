"""Bounded instance of Meta-Evolutionary Branching (regimes.md, section 6).

A regime is an `Environment`: allowed node states, allowed relation kinds,
and resource caps. A translation between regime inhabitants is a node
bijection plus arbitrary maps on the used node states and used relation
kinds, applied to the structure and the rule set. A translation is
admissible when the translated state validates in the target regime, and
faithful when the reachability transition graph (RNF classes as nodes,
admissible one-step rewrites as edges, rule names forgotten) is isomorphic
to the original's.

The MEB pair of the note is mutually inaccessible under this translation
class; two stripped witnesses are translatable. Everything here is checked
exhaustively at the stated bounds by `tests/test_regimes.py`.

Run from the repository root:
    python -m research.relational_evolution.lib.regimes
"""
from __future__ import annotations

from dataclasses import replace
from itertools import permutations

from .model import (
    Environment,
    MetaRule,
    Node,
    NodePattern,
    Relation,
    RelationEffect,
    RelationPattern,
    RewriteRule,
    StateEffect,
    CreateNodeEffect,
    SystemState,
    explore,
    successors,
    validate,
)

CAPS = dict(max_nodes=8, max_relations=32, max_depth=64, max_expansions=200_000)

# The two regimes of regimes.md, section 6.1: neither signature injects
# into the other, so every translation must merge somewhere.
Q_KS = Environment(
    allowed_states=frozenset({"a", "c", "d"}),
    allowed_relation_kinds=frozenset({"r", "s"}),
    **CAPS,
)
Q_SS = Environment(
    allowed_states=frozenset({"a", "c", "d", "e"}),
    allowed_relation_kinds=frozenset({"t"}),
    **CAPS,
)


def _rule(name, source, target, contexts=(), patterns=()):
    return RewriteRule(
        name=name, source_state=source, action="set_state", target_state=target,
        context_nodes=tuple(NodePattern(*p) for p in patterns),
        context_relations=tuple(RelationPattern(*c) for c in contexts),
    )


def ks_inhabitant() -> SystemState:
    """Three nodes, edges u->r->x and v->s->x, states a/a/c (section 6.2)."""
    return SystemState.create(
        nodes=[Node("u", "a"), Node("v", "a"), Node("x", "c")],
        relations=[Relation("u", "r", "x"), Relation("v", "s", "x")],
        rules=[
            _rule("act-r", "a", "c", contexts=[("$self", "r", "X")], patterns=[("X", "c")]),
            _rule("act-s", "a", "d", contexts=[("$self", "s", "X")], patterns=[("X", "c")]),
            _rule("bounce", "d", "a"),
        ],
    )


def ss_inhabitant() -> SystemState:
    """Three nodes, edges u->t->x and v->t->x, states a/d/e (section 6.2)."""
    return SystemState.create(
        nodes=[Node("u", "a"), Node("v", "d"), Node("x", "e")],
        relations=[Relation("u", "t", "x"), Relation("v", "t", "x")],
        rules=[
            _rule("advance", "a", "c", contexts=[("$self", "t", "X")], patterns=[("X", "e")]),
            _rule("return", "c", "a"),
            _rule("release", "d", "a"),
            _rule("consume", "e", "d"),
        ],
    )


def ks_witness() -> SystemState:
    """Stripped Q_KS inhabitant: one kind, two states; faithfully translatable."""
    return SystemState.create(
        nodes=[Node("u", "a"), Node("x", "c")],
        relations=[Relation("u", "r", "x")],
        rules=[_rule("act-r", "a", "c", contexts=[("$self", "r", "X")], patterns=[("X", "c")])],
    )


def ss_witness() -> SystemState:
    """Stripped Q_SS inhabitant: two states; faithfully translatable into Q_KS."""
    return SystemState.create(
        nodes=[Node("u", "a"), Node("x", "c")],
        relations=[Relation("u", "t", "x")],
        rules=[_rule("advance", "a", "c", contexts=[("$self", "t", "X")], patterns=[("X", "c")])],
    )


# ---- meta-invariant predicates (regimes.md, section 5) ---------------------


def automorphisms(state: SystemState) -> int:
    """Node permutations preserving node states and relations-with-kinds.

    Rules and meta-rules carry no node identifiers, so the configuration's
    automorphism group is the automorphism group of the labelled graph.
    """
    nodes = sorted(state.nodes)
    edges = set(state.relations)
    count = 0
    for permutation in permutations(nodes):
        mapping = {old.id: new.id for old, new in zip(nodes, permutation)}
        if any(
            node.state != next(n for n in nodes if n.id == mapping[node.id]).state
            for node in nodes
        ):
            continue
        if all(
            Relation(mapping[e.source], e.kind, mapping[e.target]) in edges
            for e in edges
        ) and len(edges) == len({
            (mapping[e.source], e.kind, mapping[e.target]) for e in edges
        }):
            count += 1
    return count


def consistency(state: SystemState, env: Environment) -> bool:
    """Consistency(Q, S) := validate(S, Q)."""
    return validate(state, env)


def individuation(state: SystemState) -> bool:
    """Individuation(S) := the configuration's automorphism group is trivial."""
    return automorphisms(state) == 1


def composability(state: SystemState, env: Environment) -> bool:
    """Composability(Q, S) := every enabled one-step rewrite stays in K_Q.

    For this engine this is a theorem rather than an assumption; the
    predicate is stated so that it can be re-examined under other
    transformation systems.
    """
    return all(validate(next_state, env) for next_state, *_ in successors(state, env))


def meta_invariants(state: SystemState, env: Environment) -> dict[str, bool]:
    return {
        "consistency": consistency(state, env),
        "individuation": individuation(state),
        "composability": composability(state, env),
    }


# ---- behavior graphs and isomorphism ---------------------------------------


def behavior(state: SystemState, env: Environment) -> tuple[frozenset[str], frozenset[tuple[str, str]]]:
    """Reachability transition graph: RNF classes as nodes, rewrites as edges."""
    result = explore(state, env)
    edges = frozenset((t.parent_rnf, t.child_rnf) for t in result.transitions)
    return frozenset(result.rnf_classes), edges


def _graphs_isomorphic(nodes1, edges1, nodes2, edges2) -> bool:
    if len(nodes1) != len(nodes2) or len(edges1) != len(edges2):
        return False
    out1 = {n: sum(1 for e in edges1 if e[0] == n) for n in nodes1}
    out2 = {n: sum(1 for e in edges2 if e[0] == n) for n in nodes2}
    in1 = {n: sum(1 for e in edges1 if e[1] == n) for n in nodes1}
    in2 = {n: sum(1 for e in edges2 if e[1] == n) for n in nodes2}
    if sorted(out1.values()) != sorted(out2.values()) or sorted(in1.values()) != sorted(in2.values()):
        return False
    nodes2 = list(nodes2)

    def backtrack(mapping: dict[str, str], remaining: tuple[str, ...]) -> bool:
        if not remaining:
            return True
        node, rest = remaining[0], remaining[1:]
        for candidate in nodes2:
            if candidate in mapping.values():
                continue
            if out1[node] != out2[candidate] or in1[node] != in2[candidate]:
                continue
            trial = {**mapping, node: candidate}
            if any(
                (trial[source], trial[target]) not in {(a, b) for a, b in edges2}
                for source, target in edges1
                if source in trial and target in trial
            ):
                continue
            if backtrack(trial, rest):
                return True
        return False

    return backtrack({}, tuple(nodes1))


def graphs_isomorphic(graph1, graph2) -> bool:
    classes1, edges1 = graph1
    classes2, edges2 = graph2
    if classes1 == classes2 and edges1 == edges2:
        return True
    return _graphs_isomorphic(sorted(classes1), edges1, sorted(classes2), edges2)


# ---- translations (regimes.md, section 6.3) --------------------------------


def translate(
    state: SystemState,
    env_to: Environment,
    node_map: dict[str, str],
    state_map: dict[str, str],
    kind_map: dict[str, str],
) -> SystemState:
    """Apply a translation to the structure and the rule set."""
    nodes = [replace(n, id=node_map[n.id], state=state_map[n.state]) for n in state.nodes]
    relations = [
        Relation(node_map[e.source], kind_map[e.kind], node_map[e.target])
        for e in state.relations
    ]
    rules = [_translate_rule(rule, node_map, state_map, kind_map) for rule in state.rules]
    meta_rules = [_translate_meta(meta, state_map) for meta in state.meta_rules]
    return SystemState.create(nodes, relations, rules, meta_rules)


def _translate_rule(rule: RewriteRule, node_map, state_map, kind_map) -> RewriteRule:
    if rule.relation_kind is not None and rule.relation_kind not in kind_map:
        raise ValueError(f"Rule {rule.name} uses unmapped relation kind {rule.relation_kind}")
    for pattern in rule.context_relations:
        if pattern.kind not in kind_map:
            raise ValueError(f"Rule {rule.name} uses unmapped relation kind {pattern.kind}")
    for effect in rule.effects:
        if isinstance(effect, RelationEffect) and effect.kind not in kind_map:
            raise ValueError(f"Rule {rule.name} edits unmapped relation kind {effect.kind}")
    return RewriteRule(
        name=rule.name,
        source_state=state_map[rule.source_state],
        action=rule.action,
        target_state=state_map[rule.target_state] if rule.target_state is not None else None,
        relation_kind=kind_map[rule.relation_kind] if rule.relation_kind is not None else None,
        context_nodes=tuple(
            NodePattern(p.variable, state_map[p.state] if p.state is not None else None)
            for p in rule.context_nodes
        ),
        context_relations=tuple(
            RelationPattern(node_map.get(p.source, p.source), kind_map[p.kind],
                            node_map.get(p.target, p.target))
            for p in rule.context_relations
        ),
        relation_source_variable=rule.relation_source_variable,
        relation_target_variable=rule.relation_target_variable,
        effects=tuple(
            StateEffect(e.variable, state_map[e.state])
            if isinstance(e, StateEffect)
            else CreateNodeEffect(e.variable, state_map[e.state])
            if isinstance(e, CreateNodeEffect)
            else RelationEffect(e.action, node_map.get(e.source, e.source),
                                kind_map[e.kind], node_map.get(e.target, e.target))
            for e in rule.effects
        ),
    )


def _translate_meta(meta: MetaRule, state_map) -> MetaRule:
    """Meta-rules of the inhabitants in this note carry no rule payloads."""
    return replace(meta, trigger_state=state_map[meta.trigger_state])


def translations(state: SystemState, env_to: Environment):
    """All translations of `state` into `env_to` at the stated bounds.

    Node maps are bijections onto the node identifiers of `state`; behavior
    is invariant under relabeling, so this covers the injective node maps.
    State and kind maps range over all functions into the target signature.
    """
    ids = [node.id for node in state.nodes]
    states_used = sorted({
        node.state for node in state.nodes}
        | {rule.source_state for rule in state.rules}
        | {rule.target_state for rule in state.rules if rule.target_state is not None}
        | {p.state for rule in state.rules for p in rule.context_nodes if p.state is not None}
        | {e.state for rule in state.rules for e in rule.effects
           if isinstance(e, (StateEffect, CreateNodeEffect))}
        | {meta.trigger_state for meta in state.meta_rules})
    kinds_used = sorted({
        kind for rule in state.rules
        for kind in ([rule.relation_kind] if rule.relation_kind else [])
        + [p.kind for p in rule.context_relations]
        + [e.kind for e in rule.effects if isinstance(e, RelationEffect)]
    } | {edge.kind for edge in state.relations})
    for node_permutation in permutations(ids):
        node_map = dict(zip(ids, node_permutation))
        for kind_map in _functions(kinds_used, sorted(env_to.allowed_relation_kinds)):
            for state_map in _functions(states_used, sorted(env_to.allowed_states)):
                yield node_map, state_map, kind_map


def _functions(domain, codomain):
    if not domain:
        yield {}
        return
    from itertools import product
    for values in product(codomain, repeat=len(domain)):
        yield dict(zip(domain, values))


def search_faithful(state: SystemState, env_from: Environment, env_to: Environment) -> dict:
    """Enumerate every translation; classify admissible and faithful ones."""
    original = behavior(state, env_from)
    admissible = 0
    faithful = []
    for node_map, state_map, kind_map in translations(state, env_to):
        try:
            translated = translate(state, env_to, node_map, state_map, kind_map)
        except ValueError:
            continue
        if not validate(translated, env_to):
            continue
        admissible += 1
        if graphs_isomorphic(original, behavior(translated, env_to)):
            faithful.append((node_map, state_map, kind_map))
    return {"tried": "all", "admissible": admissible, "faithful": faithful}


# ---- report ----------------------------------------------------------------


def _report(name: str, state: SystemState, env: Environment) -> None:
    invariants = meta_invariants(state, env)
    classes, edges = behavior(state, env)
    print(f"{name}:")
    print(f"  meta-invariants: {invariants}")
    print(f"  behavior: {len(classes)} classes, {len(edges)} transition edges")


def main() -> None:
    pair = [
        ("(Q_ks, S_ks)", ks_inhabitant(), Q_KS),
        ("(Q_ss, S_ss)", ss_inhabitant(), Q_SS),
    ]
    for name, state, env in pair:
        _report(name, state, env)
    print()
    for source_name, source, source_env, target_name, target_env in [
        ("(Q_ks, S_ks)", ks_inhabitant(), Q_KS, "Q_ss", Q_SS),
        ("(Q_ss, S_ss)", ss_inhabitant(), Q_SS, "Q_ks", Q_KS),
        ("(Q_ks, witness)", ks_witness(), Q_KS, "Q_ss", Q_SS),
        ("(Q_ss, witness)", ss_witness(), Q_SS, "Q_ks", Q_KS),
    ]:
        result = search_faithful(source, source_env, target_env)
        verdict = "faithful translation exists" if result["faithful"] else "no faithful translation"
        print(
            f"{source_name} -> {target_name}: {result['admissible']} admissible translations, "
            f"{len(result['faithful'])} faithful -> {verdict}"
        )


if __name__ == "__main__":
    main()
