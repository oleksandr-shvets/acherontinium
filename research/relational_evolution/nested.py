"""One atomic step for any number of tapes, using a universally quantified rule.

The scheme is a kernel plus five cases:

    Kernel:  match controller, state q, a table row from q.    Retarget pc.
    forall tape t: exactly one of
        right | right-extend | left | left-extend | stay
    matched against the row's entry for t.

The step exists only if every tape is covered. The kernel and the matches of
all tapes are applied as one update, so there are no intermediate graphs.
Tape indices are nodes, not parts of relation names as in ktape.py: a pattern
cannot quantify over relation kinds.

The quantifier is not part of model.py; `successors_of` implements it on top of
the engine's matcher and effect application.

Run from the repository root:
    python -m research.relational_evolution.nested
"""
import inspect
import lzma
import random
import zlib
from dataclasses import replace

from .constructor import CANONICAL, LABELS, adj, description, retarget
from .ktape import MOVE_LABEL, STATES, SYMBOLS, construct_k, decode, random_run
from .model import (CreateNodeEffect, Environment, Node, NodePattern, Relation,
                    RelationEffect, RelationPattern, RewriteRule, SystemState,
                    _apply_effects, _matches)
from .sequential import sequential_rules
from .turing import LEFT_END, NEXT, RIGHT_END
from .universal_interpreter import CONTROLLER, TAPE_CELL, TM_ROW, TM_STATE, TM_SYMBOL

TAPE, ENTRY = "tm:tape", "tm:entry"


def rule(name, nodes, relations, effects):
    return RewriteRule(
        name=name, source_state=CONTROLLER, action="apply_effects",
        context_nodes=tuple(NodePattern(*n) for n in nodes),
        context_relations=tuple(RelationPattern(*r) for r in relations),
        effects=tuple(effects))


KERNEL = rule(
    "kernel",
    [("q", TM_STATE), ("row", TM_ROW), ("q_next", TM_STATE)],
    [("$self", "pc", "q"), ("row", "from", "q"), ("row", "to", "q_next")],
    retarget("$self", "pc", "q", "q_next"))


def case(label, offset, extend=False):
    """What happens on one tape t; `row` is shared with the kernel."""
    nodes = [("row", TM_ROW), ("t", TAPE), ("e", ENTRY), ("cell", TAPE_CELL),
             ("a", TM_SYMBOL), ("b", TM_SYMBOL), ("direction", f"move:{label}")]
    relations = [("$self", "tape", "t"), ("t", "head", "cell"), ("cell", "symbol", "a"),
                 ("row", "entry", "e"), ("e", "for", "t"), ("e", "reads", "a"),
                 ("e", "writes", "b"), ("e", "moves", "direction")]
    effects = list(retarget("cell", "symbol", "a", "b"))
    name = label
    if offset != "." and not extend:
        nodes.append(("neighbor", TAPE_CELL))
        relations.append(adj(offset, "cell", "neighbor"))
        effects += retarget("t", "head", "cell", "neighbor")
    elif offset != ".":
        side = "right" if offset == ">" else "left"
        nodes += [("end", f"boundary:{side}"), ("blank_symbol", TM_SYMBOL)]
        relations += [adj(offset, "cell", "end"), ("$self", "blank", "blank_symbol")]
        adds = [adj(offset, "cell", "fresh"), adj(offset, "fresh", "end")]
        effects += [*retarget("t", "head", "cell", "fresh"),
                    CreateNodeEffect("fresh", TAPE_CELL),
                    RelationEffect("add", "fresh", "symbol", "blank_symbol"),
                    RelationEffect("remove", *adj(offset, "cell", "end")),
                    *(RelationEffect("add", *edge) for edge in adds)]
        name += "-extend"
    return rule(name, nodes, relations, effects)


CASES = tuple(case(label, offset, extend)
              for label, offset in zip(LABELS, CANONICAL)
              for extend in ((False,) if offset == "." else (False, True)))


def renamed(effect, suffix):
    new = lambda v: v if v == "$self" else v + suffix
    if isinstance(effect, CreateNodeEffect):
        return CreateNodeEffect(new(effect.variable), effect.state)
    return RelationEffect(effect.action, new(effect.source), effect.kind, new(effect.target))


def successors_of(state, env, kernel=KERNEL, cases=CASES):
    """All results of the quantified scheme: for-all tapes, exactly one case."""
    tapes = sorted(e.target for e in state.relations if e.kind == "tape")
    found = [(c, b) for c in cases for b in _matches(c, state)]
    results = []
    for base in _matches(kernel, state):
        binding, effects = dict(base), list(kernel.effects)
        for index, t in enumerate(tapes):
            hits = [(c, b) for c, b in found
                    if b["t"] == t and b["row"] == base["row"] and b["$self"] == base["$self"]]
            if len(hits) != 1:
                assert not hits, "a tape matched more than one case"
                break
            (chosen, local), suffix = hits[0], f".{index}"
            binding.update({v + suffix: n for v, n in local.items() if v != "$self"})
            effects += [renamed(e, suffix) for e in chosen.effects]
        else:
            child = _apply_effects(replace(kernel, effects=tuple(effects)), state, binding, env)
            assert child is not None, "combined update was rejected"
            results.append(child)
    return results


# ---- encoding and checks -----------------------------------------------------

def encode(table, k):
    nodes = [Node("controller", CONTROLLER)]
    nodes += [Node(f"q:{q}", TM_STATE) for q in STATES]
    nodes += [Node(f"s:{a}", TM_SYMBOL) for a in SYMBOLS]
    nodes += [Node(f"d:{m}", f"move:{m}") for m in LABELS]
    edges = [Relation("controller", "pc", "q:s"), Relation("controller", "blank", "s:_")]
    for i in range(k):
        t, left, cell, right = f"t{i}", f"left{i}", f"c{i}", f"right{i}"
        nodes += [Node(t, TAPE), Node(left, LEFT_END), Node(cell, TAPE_CELL),
                  Node(right, RIGHT_END)]
        edges += [Relation("controller", "tape", t), Relation(t, "head", cell),
                  Relation(cell, "symbol", "s:_"), Relation(left, NEXT, cell),
                  Relation(cell, NEXT, right)]
    for n, ((q, read), (q_next, write, move)) in enumerate(table.items()):
        row = f"row:{n}"
        nodes.append(Node(row, TM_ROW))
        edges += [Relation(row, "from", f"q:{q}"), Relation(row, "to", f"q:{q_next}")]
        for i in range(k):
            entry = f"e:{n}:{i}"
            nodes.append(Node(entry, ENTRY))
            edges += [Relation(row, "entry", entry), Relation(entry, "for", f"t{i}"),
                      Relation(entry, "reads", f"s:{read[i]}"),
                      Relation(entry, "writes", f"s:{write[i]}"),
                      Relation(entry, "moves", f"d:{MOVE_LABEL[move[i]]}")]
    env = Environment(
        allowed_states=frozenset({x.state for x in nodes} | {TM_ROW, ENTRY, TAPE_CELL}),
        allowed_relation_kinds=frozenset({e.kind for e in edges} | {"from", "to", "entry",
                                         "for", "reads", "writes", "moves", NEXT}),
        max_nodes=1024, max_relations=4096, max_depth=1, max_expansions=100, max_rnf_nodes=8)
    return nodes, edges, env


def view(state, k):
    """Rename head edges so that ktape.decode can read the graph."""
    tag = (lambda i: "") if k == 1 else str
    out = type("View", (), {})()
    out.relations = [r for r in state.relations if r.kind != "head"] + [
        Relation("controller", "head" + tag(int(r.source[1:])), r.target)
        for r in state.relations if r.kind == "head"]
    return out


def check(rng, k, steps=6):
    table, expected, count = random_run(rng, CANONICAL, k, steps)
    nodes, edges, env = encode(table, k)
    current = SystemState.create(nodes, edges)
    for _ in range(count):
        options = successors_of(current, env)
        assert len(options) == 1, f"expected one successor, got {len(options)}"
        current = options[0]
    if expected[0] == "halt":
        assert not successors_of(current, env)
    assert decode(view(current, k), k) == expected, (k, table)


PACKERS = {"lzma": lambda b: len(lzma.compress(b, preset=9 | lzma.PRESET_EXTREME)),
           "zlib": lambda b: len(zlib.compress(b, 9))}


def sizes():
    """Compressed sizes of the scheme, the quantifier code and the alternatives."""
    scheme = description((KERNEL, *CASES))
    code = (inspect.getsource(renamed) + inspect.getsource(successors_of)).encode()
    objects = {"nested scheme (6 rules)": scheme, "quantifier code": code,
               "scheme + quantifier code": scheme + code,
               "sequential rules": description(sequential_rules()),
               "atomic rules, k=1": description(construct_k(CANONICAL, 1)),
               "atomic rules, k=3": description(construct_k(CANONICAL, 3))}
    return {name: (len(data), {p: f(data) for p, f in PACKERS.items()})
            for name, data in objects.items()}


def main():
    rng = random.Random(1)
    for k, runs in ((1, 100), (2, 100), (3, 100), (4, 50), (6, 20), (10, 5)):
        for _ in range(runs):
            check(rng, k)
        print(f"k={k}: {runs} random runs passed; one rewrite per machine step")
    print("Sizes in bytes (raw, lzma, zlib):")
    for name, (raw, packed) in sizes().items():
        print(f"  {name:26s} {raw:7d} {packed['lzma']:5d} {packed['zlib']:5d}")


if __name__ == "__main__":
    main()
