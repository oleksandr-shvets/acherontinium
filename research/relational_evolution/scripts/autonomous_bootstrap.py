"""Meta-rewrite bootstrap of the fixed relational Turing interpreter."""

from __future__ import annotations

from dataclasses import dataclass, replace

from .lib.model import (
    Environment,
    MetaRule,
    Node,
    SystemState,
    _matches,
    decode_rule_description,
    encode_rule_description,
    successors,
)
from .lib.turing import TMTransition, TuringMachine
from .lib.universal_interpreter import (
    decode_tape,
    encode_program_and_input,
    interpreter_rules,
)


@dataclass(frozen=True)
class BootstrapCertificate:
    rule_stages: tuple[tuple[str, ...], ...]
    meta_steps: tuple[str, ...]
    data_preserved: bool
    target_installed: bool


def install_interpreter(
    state: SystemState,
    env: Environment,
    max_nodes: int = 4096,
    *,
    graph_descriptions: bool = False,
) -> tuple[SystemState, Environment, BootstrapCertificate]:
    """Install the fixed interpreter from a data-only state and certify the path.

    With graph_descriptions=True, meta-rules contain only descriptor roots;
    the rule bodies are decoded from the seed graph by the generic constructor.
    """
    if state.rules or state.meta_rules:
        raise ValueError("Bootstrap input must contain data only, with no active rules")
    if any(node.id == "bootstrap" for node in state.nodes):
        raise ValueError("Bootstrap input already uses the reserved node id 'bootstrap'")
    rules = interpreter_rules()
    boot = Node("bootstrap", "boot")
    descriptor_nodes: list[Node] = []
    descriptor_relations = []
    meta_rules = []
    for index, rule in enumerate(rules):
        if graph_descriptions:
            root = f"rule-description:{index}"
            nodes, relations = encode_rule_description(rule, root)
            descriptor_nodes.extend(nodes)
            descriptor_relations.extend(relations)
            meta_rules.append(MetaRule(
                name=f"construct:{rule.name}", trigger_state="boot",
                action="construct_rule", descriptor_id=root,
            ))
        else:
            meta_rules.append(MetaRule(
                name=f"install:{rule.name}", trigger_state="boot",
                action="add_rule", rule=rule,
            ))
    meta_rules = tuple(meta_rules)
    existing_ids = {node.id for node in state.nodes}
    collisions = existing_ids & {node.id for node in descriptor_nodes}
    if collisions:
        raise ValueError(f"Bootstrap descriptor ids collide with input nodes: {sorted(collisions)}")
    seed = SystemState.create(
        (*state.nodes, *descriptor_nodes, boot),
        (*state.relations, *descriptor_relations), rules=(), meta_rules=meta_rules
    )
    descriptor_states = {node.state for node in descriptor_nodes}
    env = replace(
        env,
        allowed_states=env.allowed_states | {"boot"} | descriptor_states,
        allowed_relation_kinds=env.allowed_relation_kinds | {"describes-rule"},
        max_nodes=max_nodes,
        max_relations=max(2 * max_nodes, len(seed.relations) + 16),
    )

    current = seed
    installed: list[str] = []
    rule_stages = [tuple()]
    data_preserved = True
    while True:
        meta_successors = [
            (child, name)
            for child, name, is_meta, _, _ in successors(current, env)
            if is_meta
        ]
        if not meta_successors:
            break
        child, name = sorted(meta_successors, key=lambda item: item[1])[0]
        before_names = {rule.name for rule in current.rules}
        after_names = {rule.name for rule in child.rules}
        added = after_names - before_names
        removed = before_names - after_names
        if len(added) != 1 or removed:
            raise RuntimeError("Each bootstrap meta-step must add exactly one rule")
        if child.nodes != current.nodes or child.relations != current.relations:
            data_preserved = False
            raise RuntimeError("Bootstrap meta-step unexpectedly changed program data or tape")
        if child.meta_rules != current.meta_rules:
            raise RuntimeError("Bootstrap meta-step unexpectedly changed the meta-program")
        expected_meta = next(meta for meta in current.meta_rules if meta.name == name)
        expected = (
            expected_meta.rule if expected_meta.rule is not None
            else decode_rule_description(current, expected_meta.descriptor_id or "")
        )
        if expected.name not in added or child.rules != tuple(sorted((*current.rules, expected))):
            raise RuntimeError("Bootstrap step installed a rule other than its declared payload")
        current = child
        installed.append(name)
        rule_stages.append(tuple(sorted(after_names)))
    if len(current.rules) != len(rules):
        raise RuntimeError("Bootstrap stopped before installing every interpreter rule")
    if len(installed) != len(rules) or len(rule_stages) != len(rules) + 1:
        raise RuntimeError("Bootstrap trace does not contain exactly one step per target rule")
    target_installed = set(current.rules) == set(rules)
    if not target_installed:
        raise RuntimeError("Installed rule set differs from the fixed interpreter")
    certificate = BootstrapCertificate(
        tuple(rule_stages), tuple(installed), data_preserved, target_installed
    )
    return current, env, certificate


def run_interpreter(state: SystemState, env, max_steps: int = 10_000):
    """Run the installed interpreter; return state, rule trace, halt flag."""
    trace: list[str] = []
    current = state
    for _ in range(max_steps):
        options = [
            (child, name)
            for child, name, is_meta, _, _ in successors(current, env)
            if not is_meta
        ]
        if not options:
            has_matching_rule = any(_matches(rule, current) for rule in current.rules)
            return current, tuple(trace), not has_matching_rule
        if len(options) != 1:
            raise RuntimeError(f"Expected deterministic interpreter, got {len(options)} successors")
        current, name = options[0]
        trace.append(name)
    return current, tuple(trace), False


def demo():
    machine = TuringMachine(
        states=frozenset({"start", "middle", "halt"}),
        alphabet=frozenset({"0", "1", "blank"}),
        blank="blank",
        initial_state="start",
        halting_states=frozenset({"halt"}),
        transitions=(
            TMTransition("start", "blank", "middle", "1", "R"),
            TMTransition("middle", "blank", "halt", "0", "L"),
        ),
    )
    encoded_program, env = encode_program_and_input(machine, "")
    initial = SystemState.create(encoded_program.nodes, encoded_program.relations)
    booted, env, certificate = install_interpreter(
        initial, env, graph_descriptions=True
    )
    final, trace, halted = run_interpreter(booted, env)
    return initial, booted, final, certificate, trace, halted


if __name__ == "__main__":
    initial, booted, final, certificate, trace, halted = demo()
    print(f"Object rules before bootstrap: {len(initial.rules)}")
    print(f"Meta-rules installed: {len(certificate.meta_steps)}")
    print(f"Interpreter rules after bootstrap: {len(booted.rules)}")
    print(f"Rule counts by stage: {[len(stage) for stage in certificate.rule_stages]}")
    print(f"Program/tape preserved during bootstrap: {certificate.data_preserved}")
    print(f"Target rule set installed exactly: {certificate.target_installed}")
    print(f"TM steps executed: {len(trace)}")
    print(f"Before: {decode_tape(initial)}")
    print(f"After:  {decode_tape(final)}")
    print(f"Halted: {halted}")
