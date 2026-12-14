"""A fixed relational interpreter for transition tables stored as graph data."""

from __future__ import annotations

from .model import (
    CreateNodeEffect,
    Environment,
    Node,
    NodePattern,
    Relation,
    RelationEffect,
    RelationPattern,
    RewriteRule,
    SystemState,
    _matches,
    successors,
)
from .turing import (
    LEFT_END,
    NEXT,
    RIGHT_END,
    TMTransition,
    TuringMachine,
    cell_state,
    head_state,
)


CONTROLLER = "controller"
TM_STATE = "tm-state"
TM_SYMBOL = "tm-symbol"
TM_ROW = "tm-row"
TAPE_CELL = "tape-cell"


def interpreter_rules() -> tuple[RewriteRule, ...]:
    """Return the fixed interpreter rules, independent of any encoded TM."""
    rules: list[RewriteRule] = []
    shared_nodes = (
        NodePattern("q", TM_STATE),
        NodePattern("a", TM_SYMBOL),
        NodePattern("row", TM_ROW),
        NodePattern("q_next", TM_STATE),
        NodePattern("b", TM_SYMBOL),
        NodePattern("blank_symbol", TM_SYMBOL),
        NodePattern("direction", "move:right"),
        NodePattern("cell", TAPE_CELL),
    )
    common_relations = (
        RelationPattern("$self", "pc", "q"),
        RelationPattern("$self", "head", "cell"),
        RelationPattern("$self", "blank", "blank_symbol"),
        RelationPattern("cell", "symbol", "a"),
        RelationPattern("row", "from", "q"),
        RelationPattern("row", "reads", "a"),
        RelationPattern("row", "to", "q_next"),
        RelationPattern("row", "writes", "b"),
        RelationPattern("row", "moves", "direction"),
    )

    def control_and_tape_effects(cell_variable: str, *, move_head: bool = True):
        effects = [
            RelationEffect("remove", "$self", "pc", "q"),
            RelationEffect("add", "$self", "pc", "q_next"),
            RelationEffect("remove", "cell", "symbol", "a"),
            RelationEffect("add", "cell", "symbol", "b"),
        ]
        if move_head:
            effects.extend((
                RelationEffect("remove", "$self", "head", "cell"),
                RelationEffect("add", "$self", "head", cell_variable),
            ))
        return tuple(effects)

    for direction in ("right", "left"):
        shared_nodes = tuple(
            NodePattern(item.variable, f"move:{direction}")
            if item.variable == "direction" else item
            for item in shared_nodes
        )
        if direction == "right":
            neighbor = NodePattern("neighbor", TAPE_CELL)
            adjacent = RelationPattern("cell", NEXT, "neighbor")
            effects = control_and_tape_effects("neighbor")
        else:
            neighbor = NodePattern("neighbor", TAPE_CELL)
            adjacent = RelationPattern("neighbor", NEXT, "cell")
            effects = control_and_tape_effects("neighbor")
        rules.append(RewriteRule(
            name=f"interpret-{direction}",
            source_state=CONTROLLER,
            action="apply_effects",
            context_nodes=(*shared_nodes, neighbor),
            context_relations=(*common_relations, adjacent),
            effects=effects,
        ))

        boundary_name = f"boundary:{direction}"
        boundary_variable = f"{direction}_boundary"
        if direction == "right":
            boundary_pattern = RelationPattern("cell", NEXT, boundary_variable)
            replacement = (
                RelationEffect("remove", "cell", NEXT, boundary_variable),
                RelationEffect("add", "cell", NEXT, "fresh_cell"),
                RelationEffect("add", "fresh_cell", NEXT, boundary_variable),
            )
        else:
            boundary_pattern = RelationPattern(boundary_variable, NEXT, "cell")
            replacement = (
                RelationEffect("remove", boundary_variable, NEXT, "cell"),
                RelationEffect("add", boundary_variable, NEXT, "fresh_cell"),
                RelationEffect("add", "fresh_cell", NEXT, "cell"),
            )
        rules.append(RewriteRule(
            name=f"interpret-{direction}-extend",
            source_state=CONTROLLER,
            action="apply_effects",
            context_nodes=(*shared_nodes, NodePattern(boundary_variable, boundary_name)),
            context_relations=(*common_relations, boundary_pattern),
            effects=(
                *control_and_tape_effects("fresh_cell"),
                CreateNodeEffect("fresh_cell", TAPE_CELL),
                RelationEffect("add", "fresh_cell", "symbol", "blank_symbol"),
                *replacement,
            ),
        ))

    stay_nodes = tuple(
        NodePattern(item.variable, "move:stay")
        if item.variable == "direction" else item
        for item in shared_nodes
    )
    rules.append(RewriteRule(
        name="interpret-stay",
        source_state=CONTROLLER,
        action="apply_effects",
        context_nodes=stay_nodes,
        context_relations=common_relations,
        effects=control_and_tape_effects("cell", move_head=False),
    ))
    return tuple(rules)


def encode_program_and_input(
    machine: TuringMachine, word: str, *, max_nodes: int = 4096
) -> tuple[SystemState, Environment]:
    """Store a TM transition table and its input as relational data."""
    if any(symbol not in machine.alphabet for symbol in word):
        raise ValueError("Input contains a symbol outside the tape alphabet")
    tape = list(word) or [machine.blank]
    nodes = [Node("controller", CONTROLLER)]
    relations: list[Relation] = []

    state_ids = {state: f"q:{state}" for state in machine.states}
    symbol_ids = {symbol: f"s:{symbol}" for symbol in machine.alphabet}
    direction_ids = {move: f"d:{move}" for move in ("left", "right", "stay")}
    nodes.extend(Node(node_id, TM_STATE) for node_id in state_ids.values())
    nodes.extend(Node(node_id, TM_SYMBOL) for node_id in symbol_ids.values())
    nodes.extend(Node(node_id, f"move:{move}") for move, node_id in direction_ids.items())
    relations.append(Relation("controller", "pc", state_ids[machine.initial_state]))
    relations.append(Relation("controller", "blank", symbol_ids[machine.blank]))

    for index, transition in enumerate(machine.transitions):
        row_id = f"row:{index}"
        move = {"L": "left", "R": "right", "S": "stay"}[transition.move]
        nodes.append(Node(row_id, TM_ROW))
        relations.extend((
            Relation(row_id, "from", state_ids[transition.state]),
            Relation(row_id, "reads", symbol_ids[transition.read]),
            Relation(row_id, "to", state_ids[transition.next_state]),
            Relation(row_id, "writes", symbol_ids[transition.write]),
            Relation(row_id, "moves", direction_ids[move]),
        ))

    nodes.extend((Node("left", LEFT_END), Node("right", RIGHT_END)))
    tape_ids = [f"c{index}" for index in range(len(tape))]
    nodes.extend(Node(node_id, TAPE_CELL) for node_id in tape_ids)
    relations.append(Relation("controller", "head", tape_ids[0]))
    for index, symbol in enumerate(tape):
        relations.append(Relation(tape_ids[index], "symbol", symbol_ids[symbol]))
    chain = ["left", *tape_ids, "right"]
    relations.extend(Relation(a, NEXT, b) for a, b in zip(chain, chain[1:]))

    state = SystemState.create(nodes, relations, interpreter_rules())
    env = Environment(
        allowed_states=frozenset({CONTROLLER, TM_STATE, TM_SYMBOL, TM_ROW, TAPE_CELL,
                                  LEFT_END, RIGHT_END, "move:left", "move:right", "move:stay"}),
        allowed_relation_kinds=frozenset({"pc", "head", "blank", "symbol", "from", "reads", "to",
                                          "writes", "moves", NEXT}),
        max_nodes=max(max_nodes, len(nodes) + 8),
        max_relations=max(2 * max_nodes, len(relations) + 16),
        max_depth=1,
        max_expansions=100,
        max_rnf_nodes=8,
    )
    return state, env


def interpret_one_step(machine: TuringMachine, word: str) -> list[tuple[SystemState, str]]:
    """Apply the fixed interpreter once to an encoded program and input."""
    state, env = encode_program_and_input(machine, word)
    return [(child, rule_name) for child, rule_name, meta, _, _ in successors(state, env) if not meta]


def run_program(
    machine: TuringMachine,
    word: str,
    *,
    max_steps: int = 10_000,
    max_nodes: int = 4096,
) -> tuple[SystemState, tuple[str, ...], bool]:
    """Run the fixed interpreter until no row matches or a search bound is hit."""
    state, env = encode_program_and_input(machine, word, max_nodes=max_nodes)
    trace: list[str] = []
    for _ in range(max_steps):
        options = [
            (child, name)
            for child, name, meta, _, _ in successors(state, env)
            if not meta
        ]
        if not options:
            has_matching_rule = any(_matches(rule, state) for rule in state.rules)
            return state, tuple(trace), not has_matching_rule
        if len(options) != 1:
            raise RuntimeError(f"Expected deterministic interpreter, got {len(options)} successors")
        state, name = options[0]
        trace.append(name)
    return state, tuple(trace), False


def decode_tape(state: SystemState) -> tuple[str, tuple[str, ...], int]:
    """Return (control state, symbols, head index) from an interpreter state."""
    node_by_id = {node.id: node for node in state.nodes}
    edges = {(edge.source, edge.kind): edge.target for edge in state.relations}
    controller = next(node for node in state.nodes if node.state == CONTROLLER)
    control_id = edges[(controller.id, "pc")]
    head_id = edges[(controller.id, "head")]
    control_state = control_id.removeprefix("q:")
    tape: list[str] = []
    cursor = edges[("left", NEXT)]
    head_index = -1
    while node_by_id[cursor].state == TAPE_CELL:
        if cursor == head_id:
            head_index = len(tape)
        symbol_id = edges[(cursor, "symbol")]
        tape.append(symbol_id.removeprefix("s:"))
        cursor = edges[(cursor, NEXT)]
    if head_index < 0:
        raise ValueError("Encoded configuration has no head on the tape")
    return control_state, tuple(tape), head_index


def demo() -> tuple[TuringMachine, SystemState, SystemState, tuple[str, ...], bool]:
    """Interpret two stored rows, extending right then moving back left."""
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
    initial, _ = encode_program_and_input(machine, "")
    final, trace, halted = run_program(machine, "")
    return machine, initial, final, trace, halted


if __name__ == "__main__":
    _, initial, final, trace, halted = demo()
    print(f"Fixed interpreter rules: {len(interpreter_rules())}")
    print(f"Applied rules: {len(trace)}")
    print(f"Before: {decode_tape(initial)}")
    print(f"After:  {decode_tape(final)}")
    print(f"Halted: {halted}")
