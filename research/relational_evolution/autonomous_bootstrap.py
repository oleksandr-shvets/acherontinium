"""Meta-rewrite bootstrap of the fixed relational Turing interpreter."""

from __future__ import annotations

from dataclasses import replace

from .model import Environment, MetaRule, Node, SystemState, _matches, successors
from .turing import TMTransition, TuringMachine
from .universal_interpreter import (
    decode_tape,
    encode_program_and_input,
    interpreter_rules,
)


def install_interpreter(state: SystemState, env: Environment, max_nodes: int = 4096):
    """Start with no object rules; meta-rules install the fixed interpreter."""
    rules = interpreter_rules()
    boot = Node("bootstrap", "boot")
    meta_rules = tuple(
        MetaRule(
            name=f"install:{rule.name}",
            trigger_state="boot",
            action="add_rule",
            rule=rule,
        )
        for rule in rules
    )
    seed = SystemState.create(
        (*state.nodes, boot), state.relations, rules=(), meta_rules=meta_rules
    )
    env = replace(
        env,
        allowed_states=env.allowed_states | {"boot"},
        max_nodes=max_nodes,
        max_relations=max(2 * max_nodes, len(seed.relations) + 16),
    )

    current = seed
    installed: list[str] = []
    while True:
        meta_successors = [
            (child, name)
            for child, name, is_meta, _, _ in successors(current, env)
            if is_meta
        ]
        if not meta_successors:
            break
        child, name = sorted(meta_successors, key=lambda item: item[1])[0]
        current = child
        installed.append(name)
    if len(current.rules) != len(rules):
        raise RuntimeError("Bootstrap stopped before installing every interpreter rule")
    return current, env, tuple(installed)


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
    booted, env, installed = install_interpreter(initial, env)
    final, trace, halted = run_interpreter(booted, env)
    return initial, booted, final, installed, trace, halted


if __name__ == "__main__":
    initial, booted, final, installed, trace, halted = demo()
    print(f"Object rules before bootstrap: {len(initial.rules)}")
    print(f"Meta-rules installed: {len(installed)}")
    print(f"Interpreter rules after bootstrap: {len(booted.rules)}")
    print(f"TM steps executed: {len(trace)}")
    print(f"Before: {decode_tape(initial)}")
    print(f"After:  {decode_tape(final)}")
    print(f"Halted: {halted}")
