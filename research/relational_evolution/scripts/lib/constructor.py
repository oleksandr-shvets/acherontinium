"""Constructor grammar for the relational Turing interpreter.

    seed    ::= offset offset offset        # table labels: right, left, stay
    offset  ::= ">" | "<" | "."

    K(seed)        = union of Rules(label, offset) over the three labels
    Rules(d, ".")  = { Rule(d, Stay) }
    Rules(d, o)    = { Rule(d, Step(o)), Rule(d, Extend(o)) }
    Rule(d, m)     = Match(d) ; Retarget(pc) ; Retarget(symbol) ; m
    Stay           = nothing
    Step(o)        = Match adj_o(cell, neighbor) ; Retarget(head, neighbor)
    Extend(o)      = Match adj_o(cell, end_o) ; Retarget(head, fresh) ;
                     Create(fresh, blank) ; Splice(o)
    adj_>(x, y) = next(x, y)        adj_<(x, y) = next(y, x)

Run from the repository root:
    python -m research.relational_evolution.lib.constructor
"""
import inspect
import json
import lzma
from itertools import product

from .model import (CreateNodeEffect, NodePattern, RelationEffect, RelationPattern,
                    RewriteRule, SystemState, encode_rule_description, successors)
from .turing import NEXT, TMTransition, TuringMachine
from .universal_interpreter import (CONTROLLER, TAPE_CELL, TM_ROW, TM_STATE, TM_SYMBOL,
                                    decode_tape, encode_program_and_input, interpreter_rules)

LABELS = ("right", "left", "stay")
OFFSETS = (">", "<", ".")
CANONICAL = "><."


def retarget(source, kind, old, new):
    return (RelationEffect("remove", source, kind, old),
            RelationEffect("add", source, kind, new))


def match(label):
    nodes = tuple(NodePattern(v, s) for v, s in (
        ("q", TM_STATE), ("a", TM_SYMBOL), ("row", TM_ROW), ("q_next", TM_STATE),
        ("b", TM_SYMBOL), ("blank_symbol", TM_SYMBOL), ("direction", f"move:{label}"),
        ("cell", TAPE_CELL)))
    relations = tuple(RelationPattern(*r) for r in (
        ("$self", "pc", "q"), ("$self", "head", "cell"), ("$self", "blank", "blank_symbol"),
        ("cell", "symbol", "a"), ("row", "from", "q"), ("row", "reads", "a"),
        ("row", "to", "q_next"), ("row", "writes", "b"), ("row", "moves", "direction")))
    return nodes, relations


def adj(offset, x, y):
    return (x, NEXT, y) if offset == ">" else (y, NEXT, x)


def rule(label, offset, extend=False):
    nodes, relations = match(label)
    effects = (*retarget("$self", "pc", "q", "q_next"),
               *retarget("cell", "symbol", "a", "b"))
    name = f"interpret-{label}"
    if offset != "." and not extend:
        nodes += (NodePattern("neighbor", TAPE_CELL),)
        relations += (RelationPattern(*adj(offset, "cell", "neighbor")),)
        effects += retarget("$self", "head", "cell", "neighbor")
    elif offset != ".":
        side = "right" if offset == ">" else "left"
        end = f"{side}_boundary"
        nodes += (NodePattern(end, f"boundary:{side}"),)
        relations += (RelationPattern(*adj(offset, "cell", end)),)
        adds = [adj(offset, "cell", "fresh_cell"), adj(offset, "fresh_cell", end)]
        if offset == "<":
            adds.reverse()                      # canonical order: left to right
        effects += (*retarget("$self", "head", "cell", "fresh_cell"),
                    CreateNodeEffect("fresh_cell", TAPE_CELL),
                    RelationEffect("add", "fresh_cell", "symbol", "blank_symbol"),
                    RelationEffect("remove", *adj(offset, "cell", end)),
                    *(RelationEffect("add", *edge) for edge in adds))
        name += "-extend"
    return RewriteRule(name=name, source_state=CONTROLLER, action="apply_effects",
                       context_nodes=nodes, context_relations=relations, effects=effects)


def construct(seed):
    if len(seed) != len(LABELS) or any(o not in OFFSETS for o in seed):
        raise ValueError(f"Malformed seed: {seed!r}")
    rules = []
    for label, offset in zip(LABELS, seed):
        rules.append(rule(label, offset))
        if offset != ".":
            rules.append(rule(label, offset, extend=True))
    return tuple(rules)


# ---- checks --------------------------------------------------------------

def test_machines():
    """All single-row machines plus two multi-step ones."""
    states, symbols = frozenset({"s", "t", "halt"}), frozenset({"0", "1", "_"})
    make = lambda *rows: TuringMachine(states, symbols, "_", "s", frozenset({"halt"}), rows)
    for write, move in product(sorted(symbols), "RLS"):
        yield make(TMTransition("s", "_", "halt", write, move))
    for first, second in (("R", "L"), ("L", "R")):
        yield make(TMTransition("s", "_", "t", "1", first),
                   TMTransition("t", "_", "halt", "0", second))


def reference(machine, seed, steps=8):
    """Independent semantics: labels R, L, S move by the seed's offsets."""
    tape, head, state = {0: "_"}, 0, "s"
    rows = {(t.state, t.read): t for t in machine.transitions}
    lo = hi = 0
    for _ in range(steps):
        row = rows.get((state, tape.get(head, "_")))
        if row is None:
            break
        tape[head], state = row.write, row.next_state
        head += {">": 1, "<": -1, ".": 0}[seed["RLS".index(row.move)]]
        lo, hi = min(lo, head), max(hi, head)
    return state, tuple(tape.get(i, "_") for i in range(lo, hi + 1)), head - lo


def run(machine, rules, steps=8):
    data, env = encode_program_and_input(machine, "")
    current = SystemState.create(data.nodes, data.relations, rules)
    for _ in range(steps):
        options = [child for child, _, meta, _, _ in successors(current, env) if not meta]
        if not options:
            break
        assert len(options) == 1, "nondeterministic"
        current = options[0]
    return decode_tape(current)


def description(rules):
    payloads = []
    for r in sorted(rules):
        nodes, _ = encode_rule_description(r, "r")
        payloads.append(nodes[1].state.split(":", 1)[1])
    return "".join(payloads).encode()


def main():
    assert set(construct(CANONICAL)) == set(interpreter_rules())
    print("K('><.') equals interpreter_rules(): True")

    seeds = ["".join(s) for s in product(OFFSETS, repeat=3)]
    machines = list(test_machines())
    for seed in seeds:
        rules = construct(seed)
        for machine in machines:
            assert run(machine, rules) == reference(machine, seed), (seed, machine)
    print(f"Simulation checks passed: {len(seeds)} seeds x {len(machines)} machines")

    source = "".join(inspect.getsource(f) for f in (retarget, match, adj, rule, construct))
    size = lambda b: len(lzma.compress(b, preset=9 | lzma.PRESET_EXTREME))
    one = description(construct(CANONICAL))
    family = b"".join(description(construct(s)) for s in seeds)
    k = size(source.encode())
    print("Sizes in bytes (raw / lzma):")
    print(f"  constructor source      {len(source.encode()):7d} / {k}")
    print(f"  one rule set            {len(one):7d} / {size(one)}")
    print(f"  all {len(seeds)} rule sets        {len(family):7d} / {size(family)}")
    print(f"  seeds for the family    {len(seeds)} x 6 bits = {len(seeds) * 6 // 8 + 1} bytes")
    print(f"One target: constructor + seed smaller? {k + 1 < size(one)}")
    print(f"Family:     constructor + seeds smaller? {k + 21 < size(family)}")


if __name__ == "__main__":
    main()
