"""Sequential k-tape interpreter: a fixed rule set, independent of k.

The transition table is graph data: a trie over the symbols read on tapes
0..k-1, ending in a chain of per-tape actions. One machine step takes 3k+1
rewrites: begin, k reads, then (move, advance) on each tape.

Run from the repository root:
    python -m research.relational_evolution.sequential
"""
import lzma
import random
import zlib

from .constructor import CANONICAL, LABELS, adj, description, retarget
from .ktape import MOVE_LABEL, STATES, SYMBOLS, construct_k, decode, random_run
from .model import (CreateNodeEffect, Environment, Node, NodePattern, Relation,
                    RelationEffect, RelationPattern, RewriteRule, SystemState, successors)
from .turing import LEFT_END, NEXT, RIGHT_END
from .universal_interpreter import CONTROLLER, TAPE_CELL, TM_STATE, TM_SYMBOL

TRIE, BRANCH, ACTION = "tm:trie", "tm:branch", "tm:action"
TAPE, END, IDLE = "tm:tape", "tm:end", "tm:idle"


def rule(name, nodes, relations, effects):
    return RewriteRule(
        name=name, source_state=CONTROLLER, action="apply_effects",
        context_nodes=tuple(NodePattern(*n) for n in nodes),
        context_relations=tuple(RelationPattern(*r) for r in relations),
        effects=tuple(effects))


def add(*edge):
    return RelationEffect("add", *edge)


def remove(*edge):
    return RelationEffect("remove", *edge)


def sequential_rules():
    begin = rule(
        "begin",
        [("idle", IDLE), ("q", TM_STATE), ("n", TRIE), ("t", TAPE)],
        [("$self", "idle", "idle"), ("$self", "pc", "q"), ("q", "root", "n"),
         ("$self", "first", "t")],
        [remove("$self", "idle", "idle"), add("$self", "reading", "t"),
         add("$self", "at", "n")])

    read_nodes = [("t", TAPE), ("n", TRIE), ("cell", TAPE_CELL), ("a", TM_SYMBOL),
                  ("branch", BRANCH)]
    read_edges = [("$self", "reading", "t"), ("$self", "at", "n"), ("t", "head", "cell"),
                  ("cell", "symbol", "a"), ("branch", "at", "n"), ("branch", "on", "a")]
    read_next = rule(
        "read-next",
        read_nodes + [("m", TRIE), ("t2", TAPE)],
        read_edges + [("branch", "child", "m"), ("t", "next_tape", "t2")],
        [*retarget("$self", "reading", "t", "t2"), *retarget("$self", "at", "n", "m")])
    read_last = rule(
        "read-last",
        read_nodes + [("leaf", TRIE), ("end", END), ("q", TM_STATE), ("q_next", TM_STATE),
                      ("act", ACTION), ("first", TAPE)],
        read_edges + [("branch", "child", "leaf"), ("t", "next_tape", "end"),
                      ("$self", "pc", "q"), ("leaf", "next_state", "q_next"),
                      ("leaf", "action", "act"), ("$self", "first", "first")],
        [remove("$self", "reading", "t"), remove("$self", "at", "n"),
         add("$self", "writing", "first"), add("$self", "doing", "act"),
         *retarget("$self", "pc", "q", "q_next")])

    rules = [begin, read_next, read_last]
    base_nodes = [("t", TAPE), ("act", ACTION), ("cell", TAPE_CELL), ("a", TM_SYMBOL),
                  ("b", TM_SYMBOL), ("blank_symbol", TM_SYMBOL)]
    base_edges = [("$self", "writing", "t"), ("$self", "doing", "act"),
                  ("t", "head", "cell"), ("cell", "symbol", "a"), ("act", "write", "b"),
                  ("$self", "blank", "blank_symbol")]
    for label, offset in zip(LABELS, CANONICAL):
        for extend in ([False] if offset == "." else [False, True]):
            nodes = base_nodes + [("direction", f"move:{label}")]
            edges = base_edges + [("act", "moves", "direction")]
            effects = [remove("$self", "writing", "t"), add("$self", "moved", "t"),
                       *retarget("cell", "symbol", "a", "b")]
            if offset != "." and not extend:
                nodes.append(("neighbor", TAPE_CELL))
                edges.append(adj(offset, "cell", "neighbor"))
                effects += retarget("t", "head", "cell", "neighbor")
            elif offset != ".":
                side = "right" if offset == ">" else "left"
                nodes.append(("end", f"boundary:{side}"))
                edges.append(adj(offset, "cell", "end"))
                effects += [*retarget("t", "head", "cell", "fresh"),
                            CreateNodeEffect("fresh", TAPE_CELL),
                            add("fresh", "symbol", "blank_symbol"),
                            remove(*adj(offset, "cell", "end")),
                            add(*adj(offset, "cell", "fresh")),
                            add(*adj(offset, "fresh", "end"))]
            name = f"move-{label}" + ("-extend" if extend else "")
            rules.append(rule(name, nodes, edges, effects))

    rules.append(rule(
        "advance-next",
        [("t", TAPE), ("t2", TAPE), ("act", ACTION), ("act2", ACTION)],
        [("$self", "moved", "t"), ("t", "next_tape", "t2"), ("$self", "doing", "act"),
         ("act", "then", "act2")],
        [remove("$self", "moved", "t"), add("$self", "writing", "t2"),
         *retarget("$self", "doing", "act", "act2")]))
    rules.append(rule(
        "advance-last",
        [("t", TAPE), ("end", END), ("act", ACTION), ("idle", IDLE)],
        [("$self", "moved", "t"), ("t", "next_tape", "end"), ("$self", "doing", "act")],
        [remove("$self", "moved", "t"), remove("$self", "doing", "act"),
         add("$self", "idle", "idle")]))
    return tuple(rules)


def encode(table, k):
    nodes = [Node("controller", CONTROLLER), Node("idle", IDLE), Node("end", END)]
    nodes += [Node(f"q:{q}", TM_STATE) for q in STATES]
    nodes += [Node(f"s:{a}", TM_SYMBOL) for a in SYMBOLS]
    nodes += [Node(f"d:{m}", f"move:{m}") for m in LABELS]
    edges = [Relation("controller", "pc", "q:s"), Relation("controller", "blank", "s:_"),
             Relation("controller", "idle", "idle"), Relation("controller", "first", "t0")]
    for i in range(k):
        t, left, cell, right = f"t{i}", f"left{i}", f"c{i}", f"right{i}"
        nodes += [Node(t, TAPE), Node(left, LEFT_END), Node(cell, TAPE_CELL),
                  Node(right, RIGHT_END)]
        edges += [Relation(t, "next_tape", f"t{i + 1}" if i + 1 < k else "end"),
                  Relation(t, "head", cell), Relation(cell, "symbol", "s:_"),
                  Relation(left, NEXT, cell), Relation(cell, NEXT, right)]

    tries = {}

    def trie(q, prefix):
        key = (q, prefix)
        if key not in tries:
            name = tries[key] = f"n:{len(tries)}"
            nodes.append(Node(name, TRIE))
            if not prefix:
                edges.append(Relation(f"q:{q}", "root", name))
            else:
                parent, branch = trie(q, prefix[:-1]), f"b:{name}"
                nodes.append(Node(branch, BRANCH))
                edges.extend([Relation(branch, "at", parent),
                              Relation(branch, "on", f"s:{prefix[-1]}"),
                              Relation(branch, "child", name)])
        return tries[key]

    for n, ((q, read), (q_next, write, move)) in enumerate(table.items()):
        leaf = trie(q, read)
        edges.append(Relation(leaf, "next_state", f"q:{q_next}"))
        for i in range(k):
            act = f"x:{n}:{i}"
            nodes.append(Node(act, ACTION))
            edges += [Relation(act, "write", f"s:{write[i]}"),
                      Relation(act, "moves", f"d:{MOVE_LABEL[move[i]]}"),
                      Relation(leaf, "action", act) if i == 0
                      else Relation(f"x:{n}:{i - 1}", "then", act)]

    kinds = {e.kind for e in edges} | {NEXT, "reading", "at", "writing", "doing", "moved", "then"}
    env = Environment(
        allowed_states=frozenset({x.state for x in nodes} | {TAPE_CELL, TRIE, BRANCH, ACTION}),
        allowed_relation_kinds=frozenset(kinds), max_nodes=1024, max_relations=4096,
        max_depth=1, max_expansions=100, max_rnf_nodes=8)
    return nodes, edges, env


def successor_list(current, env):
    return [(c, name) for c, name, meta, _, _ in successors(current, env) if not meta]


def check(rng, rules, k, fired, steps=6):
    table, expected, count = random_run(rng, CANONICAL, k, steps)
    nodes, edges, env = encode(table, k)
    current = SystemState.create(nodes, edges, rules)
    for micro in range((3 * k + 1) * count):
        options = successor_list(current, env)
        assert len(options) == 1, f"expected one successor, got {len(options)}"
        current, name = options[0]
        fired.add(name)
        idle = any(r.kind == "idle" for r in current.relations)
        assert idle == ((micro + 1) % (3 * k + 1) == 0), "step boundary mismatch"
    if expected[0] == "halt":
        assert not successor_list(current, env)
    # ktape.decode expects the controller to own the head edges.
    tag = (lambda i: "") if k == 1 else str
    view = type("View", (), {})()
    view.relations = [r for r in current.relations if r.kind != "head"] + [
        Relation("controller", "head" + tag(int(r.source[1:])), r.target)
        for r in current.relations if r.kind == "head"]
    assert decode(view, k) == expected, (k, table)


def main():
    rules, fired = sequential_rules(), set()
    rng = random.Random(1)
    for k, runs in ((1, 100), (2, 100), (3, 100), (4, 50), (6, 20)):
        for _ in range(runs):
            check(rng, rules, k, fired)
        print(f"k={k}: {runs} random runs passed; {3 * k + 1} rewrites per machine step")
    print(f"Rules: {len(rules)} for every k; exercised {len(fired)}/{len(rules)}")

    packers = {"lzma": lambda b: len(lzma.compress(b, preset=9 | lzma.PRESET_EXTREME)),
               "zlib": lambda b: len(zlib.compress(b, 9))}
    mine = description(rules)
    print(f"Sequential rule set: raw {len(mine)}, "
          + ", ".join(f"{n} {f(mine)}" for n, f in packers.items()))
    for k in (1, 2, 3):
        atomic = description(construct_k(CANONICAL, k))
        print(f"Atomic k={k} rule set: raw {len(atomic)}, "
              + ", ".join(f"{n} {f(atomic)}" for n, f in packers.items()))


if __name__ == "__main__":
    main()
