"""Relational encoding and rewrite compiler for deterministic Turing machines.

The tape is a finite chain between explicit left/right boundary nodes. The
machine head and control state are encoded in the state label of its current
cell. Moving across a boundary creates a fresh blank cell atomically.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Literal

from .model import (
    CreateNodeEffect,
    Environment,
    Exploration,
    Node,
    NodePattern,
    Relation,
    RelationEffect,
    RelationPattern,
    RewriteRule,
    StateEffect,
    SystemState,
    explore,
)


Move = Literal["L", "R", "S"]
NEXT = "next"
LEFT_END = "boundary:left"
RIGHT_END = "boundary:right"


@dataclass(frozen=True, order=True)
class TMTransition:
    state: str
    read: str
    next_state: str
    write: str
    move: Move


@dataclass(frozen=True)
class TuringMachine:
    states: frozenset[str]
    alphabet: frozenset[str]
    blank: str
    initial_state: str
    halting_states: frozenset[str]
    transitions: tuple[TMTransition, ...]

    def __post_init__(self) -> None:
        if self.blank not in self.alphabet:
            raise ValueError("Blank symbol must belong to the tape alphabet")
        if self.initial_state not in self.states or not self.halting_states <= self.states:
            raise ValueError("Initial and halting states must belong to the state set")
        keys = [(t.state, t.read) for t in self.transitions]
        if len(keys) != len(set(keys)):
            raise ValueError("Deterministic machine has duplicate transition keys")
        for transition in self.transitions:
            if transition.state not in self.states or transition.next_state not in self.states:
                raise ValueError("Transition references an undeclared state")
            if transition.read not in self.alphabet or transition.write not in self.alphabet:
                raise ValueError("Transition references an undeclared tape symbol")
            if transition.state in self.halting_states:
                raise ValueError("Halting states cannot have outgoing transitions")


def cell_state(symbol: str) -> str:
    return f"cell:{symbol}"


def head_state(state: str, symbol: str) -> str:
    return f"head:{state}:{symbol}"


def _rule_name(transition: TMTransition, suffix: str) -> str:
    return f"tm:{transition.state}:{transition.read}:{transition.move}:{suffix}"


def compile_rules(machine: TuringMachine) -> tuple[RewriteRule, ...]:
    """Compile each TM transition into local, atomic relational rewrites."""
    rules: list[RewriteRule] = []
    for transition in machine.transitions:
        focal_state = head_state(transition.state, transition.read)
        if transition.move == "S":
            rules.append(RewriteRule(
                name=_rule_name(transition, "stay"),
                source_state=focal_state,
                action="apply_effects",
                effects=(StateEffect("$self", head_state(transition.next_state, transition.write)),),
            ))
            continue

        for symbol in sorted(machine.alphabet):
            neighbor_state = cell_state(symbol)
            new_head_state = head_state(transition.next_state, symbol)
            if transition.move == "R":
                rules.append(RewriteRule(
                    name=_rule_name(transition, f"right-over-{symbol}"),
                    source_state=focal_state,
                    action="apply_effects",
                    context_nodes=(NodePattern("neighbor", neighbor_state),),
                    context_relations=(RelationPattern("$self", NEXT, "neighbor"),),
                    effects=(
                        StateEffect("$self", cell_state(transition.write)),
                        StateEffect("neighbor", new_head_state),
                    ),
                ))
                boundary_binding = "right_boundary"
                boundary_relation = RelationPattern("$self", NEXT, boundary_binding)
                boundary_state = RIGHT_END
                effects = (
                    StateEffect("$self", cell_state(transition.write)),
                    CreateNodeEffect("fresh_head", head_state(transition.next_state, machine.blank)),
                    RelationEffect("remove", "$self", NEXT, boundary_binding),
                    RelationEffect("add", "$self", NEXT, "fresh_head"),
                    RelationEffect("add", "fresh_head", NEXT, boundary_binding),
                )
            else:
                rules.append(RewriteRule(
                    name=_rule_name(transition, f"left-over-{symbol}"),
                    source_state=focal_state,
                    action="apply_effects",
                    context_nodes=(NodePattern("neighbor", neighbor_state),),
                    context_relations=(RelationPattern("neighbor", NEXT, "$self"),),
                    effects=(
                        StateEffect("$self", cell_state(transition.write)),
                        StateEffect("neighbor", new_head_state),
                    ),
                ))
                boundary_binding = "left_boundary"
                boundary_relation = RelationPattern(boundary_binding, NEXT, "$self")
                boundary_state = LEFT_END
                effects = (
                    StateEffect("$self", cell_state(transition.write)),
                    CreateNodeEffect("fresh_head", head_state(transition.next_state, machine.blank)),
                    RelationEffect("remove", boundary_binding, NEXT, "$self"),
                    RelationEffect("add", boundary_binding, NEXT, "fresh_head"),
                    RelationEffect("add", "fresh_head", NEXT, "$self"),
                )
            rules.append(RewriteRule(
                name=_rule_name(transition, f"extend-{transition.move}"),
                source_state=focal_state,
                action="apply_effects",
                context_nodes=(NodePattern(boundary_binding, boundary_state),),
                context_relations=(boundary_relation,),
                effects=effects,
            ))
    return tuple(rules)


def encode_input(machine: TuringMachine, word: str) -> SystemState:
    """Encode the initial configuration with sentinels around finite tape."""
    if any(symbol not in machine.alphabet for symbol in word):
        raise ValueError("Input contains a symbol outside the tape alphabet")
    tape = list(word) or [machine.blank]
    nodes = [Node("left", LEFT_END)]
    for index, symbol in enumerate(tape):
        label = head_state(machine.initial_state, symbol) if index == 0 else cell_state(symbol)
        nodes.append(Node(f"c{index}", label))
    nodes.append(Node("right", RIGHT_END))
    relations = [Relation(nodes[index].id, NEXT, nodes[index + 1].id) for index in range(len(nodes) - 1)]
    return SystemState.create(nodes, relations, compile_rules(machine))


def machine_environment(machine: TuringMachine, *, max_nodes: int = 8, max_depth: int = 16) -> Environment:
    states = {LEFT_END, RIGHT_END}
    states.update(cell_state(symbol) for symbol in machine.alphabet)
    states.update(
        head_state(state, symbol)
        for state in machine.states
        for symbol in machine.alphabet
    )
    return Environment(
        allowed_states=frozenset(states),
        allowed_relation_kinds=frozenset({NEXT}),
        max_nodes=max_nodes,
        max_relations=max_nodes + 1,
        max_depth=max_depth,
        max_expansions=10_000,
        max_rnf_nodes=max_nodes,
    )


def one_step_demo() -> tuple[Exploration, TuringMachine]:
    """A one-transition machine that writes 1 and extends the tape rightward."""
    machine = TuringMachine(
        states=frozenset({"start", "halt"}),
        alphabet=frozenset({"0", "1", "blank"}),
        blank="blank",
        initial_state="start",
        halting_states=frozenset({"halt"}),
        transitions=(TMTransition("start", "blank", "halt", "1", "R"),),
    )
    initial = encode_input(machine, "")
    result = explore(initial, machine_environment(machine, max_depth=4))
    return result, machine


if __name__ == "__main__":
    result, _ = one_step_demo()
    print(f"Turing encoding RNF classes: {len(result.rnf_classes)}")
    print(f"Turing encoding transitions: {len(result.transitions)}")
    print(f"Expansions: {result.expansions}")
    print(f"Truncated: {result.truncated}")
